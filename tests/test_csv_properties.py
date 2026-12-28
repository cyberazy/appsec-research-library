"""Deterministic generated CSV examples for the offline catalogue reader."""

import csv
import random
import tempfile
import unittest
from pathlib import Path

from scripts.catalog import FIELDS, read_table


class CsvProperties(unittest.TestCase):
    def test_round_trip_and_column_counts(self):
        rng = random.Random(20261228)
        alphabet = 'Ru, "é\t\n\r{}&\\_کتاب😊'
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / 'entries.csv'
            for case in range(300):
                title = 'T' + ''.join(rng.choices(alphabet, k=rng.randrange(100)))
                row = [
                    'topic',
                    'group',
                    '2026-01-02',
                    'Author',
                    'paper',
                    title,
                    'https://example.org/',
                    '',
                    'yes',
                ]
                with self.subTest(case=case):
                    with path.open('w', encoding='utf-8-sig', newline='') as stream:
                        writer = csv.writer(stream)
                        writer.writerow(FIELDS['entries'].split())
                        writer.writerow(row)
                        writer.writerow(row[:-1] if case % 2 else row + ['extra'])
                    entries = read_table(root, 'entries')
                    self.assertEqual(list(next(entries).values()), row)
                    with self.assertRaisesRegex(ValueError, 'wrong column count'):
                        next(entries)
