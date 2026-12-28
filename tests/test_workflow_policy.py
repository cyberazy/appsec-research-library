"""Regression checks for the repository's workflow conventions, run by verify."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def audit(source):
    errors = []
    for line in source.splitlines():
        # Check the block-style declarations used by this project's workflows.
        step = re.match(r"""^\s*(?:-\s*)?uses:\s*['"]?([^'"\s]+)""", line)
        if step:
            ref = step[1]
            if not ref.startswith('./') and not re.fullmatch(r'[^@]+@[0-9a-f]{40}', ref):
                errors.append('unpinned action')
        if re.search(r'\bpull_request_target\b', line.split('#', 1)[0]):
            errors.append('privileged PR trigger')
        if re.match(r"""^\s*permissions:\s*['"]?write-all\b""", line):
            errors.append('blanket write permissions')
    return errors


class WorkflowPolicyTests(unittest.TestCase):
    def test_workflows(self):
        paths = list((ROOT / '.github/workflows').glob('*.y*ml'))
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(path=path.name):
                self.assertEqual(audit(path.read_text(encoding='utf-8')), [])

    def test_policy_examples(self):
        self.assertEqual(audit('  - uses: actions/checkout@v7'), ['unpinned action'])
        self.assertEqual(audit('    uses: "./local"'), [])
        self.assertEqual(audit('on: [pull_request_target]'), ['privileged PR trigger'])
        self.assertEqual(audit('permissions: write-all'), ['blanket write permissions'])
        self.assertEqual(audit('on: pull_request  # no pull_request_target'), [])
