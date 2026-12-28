"""Deterministic personal evidence agent; recommendations are advisory only."""
import json
from pathlib import Path


ACTIONS = {
    'workflow_success_not_test_coverage': ('Review evidence', 'Inspect the successful run and independently verify required tests and release checks.'),
    'workflow_needs_attention': ('Investigate workflow', 'Read the failed or interrupted run and resolve its actual failure before release.'),
    'pending': ('Wait for workflow', 'Recheck after the default-branch workflow finishes.'),
    'unknown_no_default_branch_run': ('Find missing evidence', 'Locate a default-branch workflow or run the documented validations.'),
    'unknown_conclusion': ('Investigate unknown', 'Inspect the workflow conclusion; do not treat it as a pass.'),
}


def advise(report):
    status = report['workflow_evidence']
    title, next_step = ACTIONS.get(status, ACTIONS['unknown_conclusion'])
    return {'decision': title, 'next_step': next_step, 'can_claim_release_ready': False,
            'source': report.get('latest_run_url'), 'evidence_as_of': report['as_of'],
            'scope': report['repo']}


if __name__ == '__main__':
    report = json.loads(Path(__file__).with_name('live-evidence.json').read_text(encoding='utf-8-sig'))
    print(json.dumps(advise(report), indent=2))
