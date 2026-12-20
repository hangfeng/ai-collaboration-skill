"""Offline decision helper. Only the coordinator supplies review and feedback."""
import argparse
import json
import sys


def decide(row, expected_id, rev, limit=3, review=None, feedback=''):
    if (not isinstance(row, dict) or not expected_id.strip() or rev < 1
            or limit < 1 or rev > limit):
        return {'action': 'stop', 'reason': 'invalid input or budget'}
    if (row.get('id') != expected_id or type(row.get('rev')) is not int
            or row['rev'] != rev):
        return {'action': 'reread', 'id': expected_id}
    status = row.get('status')
    if status in ('queued', 'running'):
        return {'action': 'poll', 'id': expected_id}
    if status != 'done':
        return {'action': 'stop', 'reason': 'not completed'}
    if not isinstance(row.get('answer'), str) or not row['answer'].strip():
        return {'action': 'stop', 'reason': 'missing evidence'}
    if review == 'pass':
        return {'action': 'report', 'id': expected_id, 'rev': rev}
    if review != 'fail':
        return {'action': 'review'}
    if rev >= limit or not feedback.strip():
        return {'action': 'stop', 'reason': 'limit or missing feedback'}
    return {'action': 'revise', 'id': expected_id, 'rev': rev, 'task': feedback}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('expected_id')
    parser.add_argument('rev', type=int)
    parser.add_argument('--limit', type=int, default=3)
    parser.add_argument('--review', choices=['pass', 'fail'])
    parser.add_argument('--feedback', default='')
    args = parser.parse_args()
    try:
        result = decide(json.load(sys.stdin), **vars(args))
    except (ValueError, RecursionError):
        parser.error('Expected one JSON object on stdin')
    print(json.dumps(result, ensure_ascii=False))
