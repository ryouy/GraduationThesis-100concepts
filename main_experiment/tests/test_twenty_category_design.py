"""Regression checks for 20 categories x 5 formal pair slots and ranked fallbacks."""
import unittest
from main_experiment.common.validation import select_config_profile, config, concept_scale
from main_experiment.common.phase1_concepts import scope_plan


class TwentyCategoryDesignTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        select_config_profile("v0100")

    def test_target_and_ranked_fallback_counts(self):
        spec=config("experiment")
        scale=concept_scale()
        self.assertEqual(len(spec["categories"]), 20)
        self.assertEqual(len(set(spec["categories"])), 20)
        self.assertEqual(spec["target_concepts"], 100)
        self.assertEqual(scale["categories"], 20)
        self.assertEqual(scale["initial_x_per_category"], 10)
        self.assertEqual(scale["x_total"], 200)
        self.assertEqual(scale["pairs_per_category"], 10)
        self.assertEqual(scale["selected_per_category"], 5)
        self.assertEqual(scale["categories"] * scale["selected_per_category"], 100)

    def test_full_scope_and_distributed_partial_scope(self):
        full=scope_plan(200,100)
        self.assertEqual(len(full),20)
        self.assertEqual([n for _,_,n in full],[10]*20)
        self.assertEqual(len({cid for cid,_,_ in full}),20)
        partial=scope_plan(23,100)
        self.assertEqual(len(partial),20)
        self.assertEqual(sum(n for _,_,n in partial),23)
        self.assertEqual([n for _,_,n in partial[:3]],[2,2,2])
        with self.assertRaises(ValueError):
            scope_plan(201,100)

if __name__=="__main__":
    unittest.main()
