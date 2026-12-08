import unittest
from browser_plan.mod import plan_actions
class T(unittest.TestCase):
    def test_p(self): self.assertEqual(len(plan_actions("find jobs")), 2)
