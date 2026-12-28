import unittest
from agent import advise

class AgentTests(unittest.TestCase):
    def test_success_not_release_readiness(self):
        r=advise({'workflow_evidence':'workflow_success_not_test_coverage','as_of':'fixture','repo':'fixture','latest_run_url':'https://example.test/run'})
        self.assertFalse(r['can_claim_release_ready']);self.assertEqual(r['decision'],'Review evidence')
    def test_pending_and_failure(self):
        for status,title in [('pending','Wait for workflow'),('workflow_needs_attention','Investigate workflow'),('unknown_no_default_branch_run','Find missing evidence')]:
            with self.subTest(status=status):
                r=advise({'workflow_evidence':status,'as_of':'fixture','repo':'fixture'});self.assertEqual(r['decision'],title); self.assertFalse(r['can_claim_release_ready'])

if __name__=='__main__':unittest.main()
