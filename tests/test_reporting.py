"""Offline checks for the statistics and link-audit commands."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts import links, stats


class ReportingTests(unittest.TestCase):
    def test_statistics_with_and_without_researchers(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(stats, 'DATA', Path(folder)):
            root = Path(folder)
            (root / 'entries.csv').write_text(
                'author,date,annotated,theme,category,type,source_url\n'
                'Alex,2026-03-01,yes,web,index,paper,https://example.org/a\n',
                encoding='utf-8',
            )
            output = io.StringIO()
            with redirect_stdout(output):
                stats.main()
            self.assertIn('annotated: 1', output.getvalue())
            self.assertNotIn('Researcher perspective', output.getvalue())
            (root / 'researchers.csv').write_text('handle\nalex\n', encoding='utf-8')
            (root / 'researcher_techniques.csv').write_text(
                'handle,date,theme,category,type,summary,in_library,source_url\n'
                'alex,,web,index,paper,Text,yes,https://example.org/a\n'
                'alex,2026-02-01,web,index,post,,no,https://example.org/b\n',
                encoding='utf-8',
            )
            output = io.StringIO()
            with redirect_stdout(output):
                stats.main()
            text = output.getvalue()
            self.assertIn('researchers also cited as library authors: 1', text)
            self.assertIn('combined distinct sources: 2', text)
            self.assertIn('unknown', text)
            self.assertIn('items with own-words summary: 1', text)

    @patch('scripts.links.http.client.HTTPSConnection')
    def test_head_request_preserves_query_and_closes(self, connect):
        conn = connect.return_value
        conn.getresponse.return_value.status = 204
        self.assertEqual(links.status('https://github.com/x?q=1#heading'), 204)
        self.assertEqual(conn.request.call_args.args, ('HEAD', '/x?q=1'))
        conn.close.assert_called_once()
        conn.reset_mock()
        conn.request.side_effect = OSError('offline')
        with self.assertRaises(OSError):
            links.status('https://github.com/')
        conn.close.assert_called_once()

    @patch('scripts.links.status', side_effect=[200, OSError(), 410])
    def test_documentation_audit_distinguishes_transient_errors(self, request):
        with tempfile.TemporaryDirectory() as folder, patch.object(links, 'ROOT', Path(folder)):
            (Path(folder) / 'README.md').write_text(
                '[a](https://github.com/a) [again](https://github.com/a#top) '
                '[b](https://github.com/b) [c](https://github.com/c) '
                '[external](https://example.org/)',
                encoding='utf-8',
            )
            output = io.StringIO()
            with patch('sys.argv', ['links.py', '--online']), redirect_stdout(output):
                with self.assertRaisesRegex(SystemExit, '410 https://github.com/c'):
                    links.main()
            self.assertEqual(request.call_count, 3)
            self.assertIn('unreachable https://github.com/b', output.getvalue())
