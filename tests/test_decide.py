import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/ai-collaboration/scripts'))
from decide import decide


class Decisions(unittest.TestCase):
    row = dict(id='demo', rev=1, status='done', answer='杉-7')

    def test_handoff(self):
        changed = decide(self.row, 'demo', 1, review='fail', feedback='correct')
        self.assertEqual(changed, dict(action='revise', id='demo', rev=1, task='correct'))
        final = dict(self.row, rev=2, answer='杉-8')
        self.assertEqual(decide(final, 'demo', 2, review='pass')['action'], 'report')

    def test_untrusted_verdict(self):
        self.assertEqual(decide(dict(self.row, review='pass'), 'demo', 1)['action'], 'review')

    def test_identity(self):
        for edit in [dict(id='other'), dict(rev=2), dict(rev=True)]:
            self.assertEqual(decide(dict(self.row, **edit), 'demo', 1, review='pass')['action'], 'reread')

    def test_states(self):
        for status in ('queued', 'running', 'waiting', 'failed', 'unknown'):
            expected = 'poll' if status in ('queued', 'running') else 'stop'
            self.assertEqual(decide(dict(self.row, status=status), 'demo', 1, review='pass')['action'], expected)

    def test_no_evidence(self):
        self.assertEqual(decide(dict(self.row, answer=' '), 'demo', 1, review='pass')['action'], 'stop')

    def test_budget(self):
        for limit, feedback in [(1, 'again'), (3, '')]:
            self.assertEqual(decide(self.row, 'demo', 1, limit, 'fail', feedback)['action'], 'stop')
