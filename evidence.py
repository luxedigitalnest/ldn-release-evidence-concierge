"""Read-only evidence summary for a selected repository; never mutates GitHub."""
from datetime import datetime, timezone


def summarize(repo, issues, runs, observed_at):
    """Unknown and failed runs stay distinct; do not infer test coverage."""
    if not isinstance(repo, dict) or not repo.get('full_name') or not repo.get('default_branch'):
        raise ValueError('Missing repository identity')
    if repo.get('private') is not False:
        raise ValueError('Only explicitly public repositories are allowed')
    if not isinstance(issues, list) or not isinstance(runs, dict) or not isinstance(runs.get('workflow_runs'), list):
        raise ValueError('Incomplete evidence response')
    open_issues = [r for r in issues if r.get('state') == 'open' and 'pull_request' not in r]
    open_prs = [r for r in issues if r.get('state') == 'open' and 'pull_request' in r]
    branch = repo['default_branch']
    candidates = [r for r in runs['workflow_runs'] if r.get('head_branch') == branch]
    candidates.sort(key=lambda r:r.get('created_at') or '', reverse=True)
    latest = candidates[0] if candidates else None
    if latest is None:
        status = 'unknown_no_default_branch_run'
    elif latest.get('status') != 'completed':
        status = 'pending'
    elif latest.get('conclusion') == 'success':
        status = 'workflow_success_not_test_coverage'
    elif latest.get('conclusion') in ['failure', 'timed_out', 'cancelled', 'action_required']:
        status = 'workflow_needs_attention'
    else:
        status = 'unknown_conclusion'
    return {'repo':repo['full_name'],'branch':branch,'as_of':observed_at,
            'open_issues_sample':len(open_issues),'open_prs_sample':len(open_prs),
            'sample_size':len(issues),'workflow_evidence':status,
            'latest_run_url':latest.get('html_url') if latest else None,
            'latest_run_time':latest.get('created_at') if latest else None,
            'limitations':['Only first response page; counts are samples.',
                           'Workflow result is not proof of test coverage or release readiness.',
                           'No writes, comments, commits or approvals were made.']}


def now():
    return datetime.now(timezone.utc).isoformat()
