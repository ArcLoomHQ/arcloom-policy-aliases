import unittest

from arcloom_policy_aliases import alias_search


class SearchTests(unittest.TestCase):
    def test_search_policy(self):
        self.assertIn("[returns#1]", alias_search("Can I return this?"))
        self.assertIsNone(alias_search("Pay by check?"))
        self.assertIn("[returns#1]", alias_search("Can I get a refund?"))
