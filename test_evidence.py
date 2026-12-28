import unittest
from evidence import summarize
from connector import collect

META={'full_name':'luxedigitalnest/bittensor-observer','default_branch':'main','private':False}
ISSUES=[{'state':'open'},{'state':'open','pull_request':{}},{'state':'closed'}]

class EvidenceTests(unittest.TestCase):
    def test_no_run(self):
        r=summarize(META,ISSUES,{'workflow_runs':[]},'fixture')
        self.assertEqual((r['open_issues_sample'],r['open_prs_sample']),(1,1))
        self.assertEqual(r['workflow_evidence'],'unknown_no_default_branch_run')
    def test_other_branch_cannot_override_failure(self):
        runs={'workflow_runs':[{'head_branch':'feature','status':'completed','conclusion':'success','created_at':'2027-01-01'}, {'head_branch':'main','status':'completed','conclusion':'failure','created_at':'2026-12-28'}]}
        self.assertEqual(summarize(META,ISSUES,runs,'fixture')['workflow_evidence'],'workflow_needs_attention')
    def test_pending(self):
        r=summarize(META,[],{'workflow_runs':[{'head_branch':'main','status':'in_progress','conclusion':None}]},'fixture')
        self.assertEqual(r['workflow_evidence'],'pending')
    def test_private_guard(self):
        with self.assertRaises(ValueError): summarize(dict(META,private=True),[],{'workflow_runs':[]},'fixture')
    def test_fixture_connector_read_paths(self):
        called=[]
        def get(path):
            called.append(path)
            if path.endswith('/bittensor-observer'): return META
            if '/issues?' in path: return ISSUES
            return {'workflow_runs':[]}
        collect('luxedigitalnest/bittensor-observer',get)
        self.assertEqual(called,['/repos/luxedigitalnest/bittensor-observer','/repos/luxedigitalnest/bittensor-observer/issues?state=open&per_page=30','/repos/luxedigitalnest/bittensor-observer/actions/runs?per_page=20'])
    def test_no_other_owner_or_path(self):
        for name in ['other/repo','luxedigitalnest/../secret','luxedigitalnest/..','luxedigitalnest/cloud9-draft-ledger']:
            with self.assertRaises(ValueError):collect(name,lambda _:self.fail('No connector should be called'))

if __name__=='__main__':unittest.main()
