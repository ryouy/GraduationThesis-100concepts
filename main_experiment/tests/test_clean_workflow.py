"""Static regression checks for the clean numbered Colab workflow."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NB = ROOT / "notebooks" / "reproducible_colab"


class CleanWorkflowTests(unittest.TestCase):
    def test_exact_numbered_notebooks(self):
        self.assertEqual(sorted(p.name for p in NB.glob("*.ipynb")),
                         [f"{i:02d}.ipynb" for i in range(1, 10)])

    def test_phase_split_and_distance_source(self):
        a = json.loads((NB / "01.ipynb").read_text(encoding="utf-8"))
        b = json.loads((NB / "02.ipynb").read_text(encoding="utf-8"))
        a_src = "\n".join("".join(c.get("source", [])) for c in a["cells"])
        b_src = "\n".join("".join(c.get("source", [])) for c in b["cells"])
        self.assertIn('STEPS=["01"]', a_src)
        self.assertIn('STEPS=["02"]', b_src)
        self.assertIn('dxy', a_src)
        self.assertIn('xy_distance_policy', a_src)
        self.assertNotIn('X–Yの意味的距離をY選定に追加する仕様は未決定', b_src)
        self.assertIn("01_concept_candidates", b_src)

    def test_xy_policy_valid(self):
        spec = json.loads((ROOT / "config_v0100" / "experiment.json").read_text(encoding="utf-8"))
        p = spec["xy_distance_policy"]
        self.assertTrue(0 <= p["min_distance"] <= p["target_distance"] <= p["max_distance"] <= 2)
        self.assertEqual(p["embedding_model"], "sentence-transformers/all-mpnet-base-v2")

    def test_multimodel_generation_and_comparison(self):
        nb = json.loads((NB / "08.ipynb").read_text(encoding="utf-8"))
        text = "\n".join("".join(c.get("source", [])) for c in nb["cells"])
        for model in ("Qwen/Qwen2.5-0.5B-Instruct",
                      "Qwen/Qwen2.5-1.5B-Instruct",
                      "Qwen/Qwen2.5-3B-Instruct"):
            self.assertIn(model, text)
        for field in ("comparison_group", "comparison_run_ids", "model_revision",
                      "source_inputs_sha256", "generation_contract"):
            self.assertIn(field, text)
        self.assertIn('RUN["run_id"]', text)


if __name__ == "__main__":
    unittest.main()
