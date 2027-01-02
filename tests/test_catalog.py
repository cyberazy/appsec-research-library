import csv
import json
import re
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from scripts import catalog, links


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def table(self, name, lines):
        path = self.root / (name + '.csv')
        with path.open('w', newline='', encoding='utf8') as stream:
            writer = csv.writer(stream)
            writer.writerow(catalog.FIELDS[name].split())
            writer.writerows(lines)
        return list(catalog.read_table(self.root, name))

    def test_bad_rows(self):
        row = ['topic', 'group', '2026-01-02', 'A', 'paper', 'Title', 'https://example.org', '', 'no']
        self.assertEqual(len(self.table('entries', [row])), 1)
        for bad in [
            row[:-1],
            row + ['more'],
            row[:2] + ['2025-02-29'] + row[3:],
            row[:-1] + ['true'],
            row[:6] + ['file:///tmp/x'] + row[7:],
            row,
        ]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.table('entries', [row, bad])

    def test_header(self):
        (self.root / 'entries.csv').write_text('date,title\n', encoding='utf8')
        with self.assertRaisesRegex(ValueError, 'header'):
            list(catalog.read_table(self.root, 'entries'))

    def test_reference_consistency(self):
        for name in catalog.FIELDS:
            (self.root / (name + '.csv')).write_bytes((catalog.ROOT / 'data' / (name + '.csv')).read_bytes())
        path = self.root / 'researchers.csv'
        with path.open(encoding='utf8') as f:
            rows = list(csv.reader(f))
        rows[1][4] = '999999'
        self.table('researchers', rows[1:])
        with self.assertRaisesRegex(ValueError, 'counts'):
            catalog.validate(self.root)

    def test_safe_urls(self):
        for url in ['javascript:alert(1)', '//example.org', 'https://[', 'https://a@b', 'https://a b']:
            self.assertFalse(catalog.valid_url(url))
        for url in ['https://localhost/', 'https://github.com.invalid', 'http://github.com']:
            with self.assertRaises(ValueError):
                links.status(url)

    def test_links(self):
        md = self.root / 'doc.md'
        md.write_text('# About us\n[good](#about-us)\n[bad](missing.md)\n[out](../doc.md)')
        self.assertEqual(len(links.inspect(self.root)[0]), 2)

    def test_dedup(self):
        row = dict(title='A & B_{x}', author='A', date='2026-01-01', source_url='https://example.org')
        result = catalog.citations([row, dict(row, title='Second')])
        self.assertEqual(len(result), 1)
        self.assertIn(r'A \& B\_\textbraceleft{}x\textbraceright{}', catalog.bib(result[0]))

    def test_citation_key_survives_metadata_corrections(self):
        row = dict(title='Draft', author='A', date='2026-01-01', source_url='https://example.org/a')
        (original,) = catalog.citations([row])
        corrected = dict(row, title='Final', author='B', date='2026-01-02')
        (updated,) = catalog.citations([corrected])

        self.assertEqual(updated['id'], original['id'])
        for field in ('title', 'author', 'date'):
            self.assertEqual(updated[field], corrected[field])

        (other,) = catalog.citations([dict(corrected, source_url='https://example.org/b')])
        self.assertNotEqual(other['id'], updated['id'])

    def test_unbalanced_title(self):
        escaped = catalog.bib_escape("A { B")
        self.assertEqual(escaped.count('{'), escaped.count('}'))

    def test_bib_url_braces(self):
        braced = dict(
            id='appsec0000000000000001',
            title='Synthetic Braces',
            author='Example Author',
            date='2026-01-01',
            url='https://example.org/items/{id}?q=a%20b&tag={v}',
        )
        ordinary = dict(
            id='appsec0000000000000002',
            title='Ordinary URL',
            author='Example Author',
            date='2026-01-02',
            url='https://example.org/articles/plain?page=2',
        )
        self.assertIn(
            '  url = {https://example.org/items/%7Bid%7D?q=a%20b&tag=%7Bv%7D},',
            catalog.bib(braced).splitlines(),
        )
        self.assertIn(
            '  url = {https://example.org/articles/plain?page=2},',
            catalog.bib(ordinary).splitlines(),
        )

    def test_citations_csv_escaping_and_unicode(self):
        rows = [
            dict(
                id='appsec0000000000000001',
                title='Café, "quoted"\nline 2',
                author='@handle',
                date='2026-01-02',
                url='https://example.org/a',
            ),
            dict(
                id='appsec0000000000000002',
                title='=SUM(1,2)',
                author='  +author',
                date='2026-01-01',
                url='https://example.org/b',
            ),
        ]
        csv_path = self.root / 'citations.csv'
        catalog.write_citations_csv(csv_path, rows)
        with csv_path.open(encoding='utf-8', newline='') as stream:
            parsed = list(csv.reader(stream))
        self.assertEqual(parsed[0], ['id', 'title', 'author', 'date', 'url'])
        self.assertEqual(
            parsed[1:],
            [
                [
                    'appsec0000000000000001',
                    'Café, "quoted"\nline 2',
                    "'@handle",
                    '2026-01-02',
                    'https://example.org/a',
                ],
                ['appsec0000000000000002', "'=SUM(1,2)", "'  +author", '2026-01-01', 'https://example.org/b'],
            ],
        )

    def test_outputs(self):
        catalog.build(self.root)
        rows = json.loads((self.root / 'citations.json').read_text(encoding='utf8'))
        stats = json.loads((self.root / 'stats.json').read_text(encoding='utf8'))
        with (catalog.ROOT / 'data/entries.csv').open(encoding='utf8') as f:
            urls = {r['source_url'] for r in csv.DictReader(f)}
        self.assertEqual(urls, {r['url'] for r in rows})
        self.assertEqual(len(rows), len({r['id'] for r in rows}))
        self.assertEqual(len(rows), sum(stats['years'].values()))
        with (self.root / 'citations.csv').open(encoding='utf-8', newline='') as f:
            csv_rows = list(csv.DictReader(f))
        self.assertEqual(len(csv_rows), len(rows))
        self.assertEqual([r['id'] for r in csv_rows], [r['id'] for r in rows])
        bib_text = (self.root / 'citations.bib').read_text(encoding='utf8')
        self.assertEqual(len(rows), bib_text.count('@misc{'))
        bib_keys = re.findall(r'^@misc\{([^,]+),', bib_text, flags=re.MULTILINE)
        self.assertEqual(Counter(r['id'] for r in rows), Counter(bib_keys))
        before = {f.name: f.read_bytes() for f in self.root.iterdir()}
        catalog.build(self.root)
        self.assertEqual(before, {f.name: f.read_bytes() for f in self.root.iterdir()})
