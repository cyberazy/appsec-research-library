"""Validate the three source tables and build a static citation catalogue."""

import csv
import hashlib
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {
    'entries': 'category theme date author type title source_url writeup_urls annotated',
    'researchers': 'handle profile_url focus posts_reviewed techniques_indexed first_item last_item top_categories',
    'researcher_techniques': 'handle category theme date type title summary source_url other_urls in_library',
}
# Non-public or malformed illustrative strings in the initial corpus. Never open these as links.
PLACEHOLDERS = {
    'https://[whitelisted-site',
    'https://target[',
    'http://127.0.0.1:9876',
    r'https://lol.com\.theirsite.com/test',
}


def valid_url(value):
    try:
        parts = urlsplit(value)
        return bool(
            parts.scheme in ('http', 'https')
            and parts.hostname
            and value.lower().startswith(('http://', 'https://'))
            and parts.username is None
            and parts.port in (None, 80, 443)
            and not re.search(r'[\s\\\x00-\x1f\x7f]', value)
        )
    except ValueError:
        return False


def read_table(folder, name):
    with (folder / (name + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS[name].split():
            raise ValueError(f'{name}: unexpected header')
        seen = set()
        for row in reader:
            where = f'{name}.csv:{reader.line_num}'
            optional = {'writeup_urls', 'other_urls'}
            if name == 'researcher_techniques':
                optional.update(('date', 'summary'))
            if None in row or any(v is None or (not v.strip() and k not in optional) for k, v in row.items()):
                raise ValueError(f'{where}: missing value or wrong column count')
            for k, v in row.items():
                if k in ('date', 'first_item', 'last_item') and v:
                    try:
                        normalized = date.fromisoformat(v).isoformat()
                    except ValueError:
                        normalized = None
                    if v != normalized:
                        raise ValueError(f'{where}: invalid {k}')
                if k in ('annotated', 'in_library') and v not in ('yes', 'no'):
                    raise ValueError(f'{where}: invalid {k}')
                if k in ('techniques_indexed', 'posts_reviewed') and not v.isdecimal():
                    raise ValueError(f'{where}: invalid count')
                if k.endswith('_url') and not valid_url(v):
                    raise ValueError(f'{where}: invalid {k}')
                if k.endswith('_urls'):
                    for url in v.split():
                        if k == 'other_urls' and url in PLACEHOLDERS:
                            print(f'{where}: known placeholder omitted', file=sys.stderr)
                        elif not valid_url(url):
                            raise ValueError(f'{where}: invalid {k}')
            key = tuple(row.values())
            if key in seen:
                raise ValueError(f'{where}: duplicate row')
            seen.add(key)
            yield row
        if not seen:
            raise ValueError(f'{name}: empty table')


def validate(folder=ROOT / 'data'):
    entries, people, items = [list(read_table(folder, n)) for n in FIELDS]
    sources = {r['source_url'] for r in entries}
    handles = {r['handle'] for r in people}
    if len(handles) != len(people):
        raise ValueError('duplicate researcher')
    by_handle = defaultdict(list)
    for r in items:
        if r['handle'] not in handles:
            raise ValueError('unknown researcher: ' + r['handle'])
        if (r['source_url'] in sources) != (r['in_library'] == 'yes'):
            raise ValueError('incorrect in_library flag for ' + r['handle'])
        by_handle[r['handle']].append(r['date'])
    for p in people:
        dates = by_handle[p['handle']]
        known = sorted(filter(None, dates))
        if (
            len(dates) != int(p['techniques_indexed'])
            or not known
            or (known[0], known[-1]) != (p['first_item'], p['last_item'])
        ):
            raise ValueError('check counts and dates for ' + p['handle'])
    return entries, people, items


def citations(entries):
    # A source may be indexed under multiple categories.
    records = {}
    for r in entries:
        url = r['source_url']
        key = 'appsec' + hashlib.sha256(url.encode()).hexdigest()[:16]
        records.setdefault(key, dict(id=key, title=r['title'], author=r['author'], date=r['date'], url=url))
    return sorted(records.values(), key=lambda r: (r['date'], r['id']), reverse=True)


def bib_escape(value):
    special = {
        '{': r'\textbraceleft{}',
        '}': r'\textbraceright{}',
        '\\': r'\textbackslash{}',
        '~': r'\textasciitilde{}',
        '^': r'\textasciicircum{}',
    }
    return ''.join(special.get(c, '\\' + c if c in '#$%&_' else c) for c in value)


def bib(record):
    fields = {
        'author': '{' + bib_escape(record['author']) + '}',
        'title': '{' + bib_escape(record['title']) + '}',
        'year': record['date'][:4],
        'url': record['url'].replace('{', '%7B').replace('}', '%7D'),
    }
    lines = [f'@misc{{{record["id"]},']
    lines.extend(f'  {k} = {{{v}}},' for k, v in fields.items())
    return '\n'.join(lines + ['}', ''])


CSV_FIELDS = ('id', 'title', 'author', 'date', 'url')


def csv_cell(value):
    if value.startswith(('=', '+', '-', '@', '\t', '\r')) or value.lstrip().startswith(('=', '+', '-', '@')):
        return "'" + value
    return value


def write_citations_csv(path, rows):
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(CSV_FIELDS)
        for row in rows:
            writer.writerow(csv_cell(row[field]) for field in CSV_FIELDS)


def build(out):
    entries, people, items = validate()
    rows = citations(entries)
    stats = dict(
        entries=len(entries),
        sources=len(rows),
        researchers=len(people),
        indexed=len(items),
        authors=len({r['author'] for r in rows}),
        years=dict(sorted(Counter(r['date'][:4] for r in rows).items())),
    )
    out.mkdir(exist_ok=True, parents=True)
    for name in ('index.html', 'style.css', 'app.js'):
        shutil.copyfile(ROOT / 'site' / name, out / name)
    for name, value in [('citations', rows), ('stats', stats)]:
        (out / (name + '.json')).write_text(
            json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n'
        )
    (out / 'citations.bib').write_text('\n'.join(map(bib, rows)), encoding='utf-8', newline='\n')
    write_citations_csv(out / 'citations.csv', rows)
    shutil.copyfile(ROOT / 'LICENSE', out / 'LICENSE.txt')
    print(json.dumps(stats))


if __name__ == '__main__':
    build(ROOT / 'dist')
