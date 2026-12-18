import unittest

def safe_counts(values, min_n=5):
    return all(int(v) == 0 or int(v) >= min_n for v in values)

class TestPublicDisclosure(unittest.TestCase):
    def test_public_demographic_cells_meet_threshold(self):
        self.assertTrue(safe_counts([9,34,11,9,7]))
        self.assertTrue(safe_counts([22,18,9,8,7,9]))
    def test_small_cells_are_not_public(self):
        self.assertFalse(safe_counts([64,40,24,18,2]))
        self.assertFalse(safe_counts([79,3]))
    def test_scenario_aggregate(self):
        secure = sum([79,77,79,78])
        total = 82*4
        self.assertEqual(secure,313)
        self.assertEqual(total,328)
        self.assertEqual(round(100*secure/total,1),95.4)
    def test_participant_distribution(self):
        self.assertEqual(76+6,82)
        self.assertEqual(round(100*76/82,1),92.7)

if __name__ == '__main__':
    unittest.main()
