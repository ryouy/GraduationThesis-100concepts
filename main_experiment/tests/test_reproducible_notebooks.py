"""Static validation of the current nine numbered Colab notebooks (no GPU or API)."""
import ast
import json
import re
import unittest
from pathlib import Path

NOTEBOOK_DIR = Path(__file__).resolve().parents[1] / "notebooks" / "reproducible_colab"
NOTEBOOK_NAMES = [f"{i:02d}.ipynb" for i in range(1, 10)]


def code_cells(book):
    return ["".join(c.get("source", [])) for c in book["cells"] if c["cell_type"] == "code"]


class ReproducibleNotebookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.books = {p.name: json.loads(p.read_text(encoding="utf-8"))
                     for p in NOTEBOOK_DIR.glob("*.ipynb")}

    def test_one_notebook_per_number(self):
        self.assertEqual(sorted(self.books), NOTEBOOK_NAMES)

    def test_all_code_cells_parse(self):
        for name, book in self.books.items():
            for i, src in enumerate(code_cells(book)):
                safe = "\n".join("pass" if line.lstrip().startswith(("!", "%"))
                                 else line for line in src.splitlines())
                try:
                    ast.parse(safe)
                except SyntaxError as exc:
                    self.fail(f"{name} code cell {i}: {exc}")

    def test_paid_actions_default_to_off(self):
        paid = {"RUN_NOW", "ALLOW_PAID", "ALLOW_GITHUB_WRITE", "execute",
                "save", "publish", "formal_execute", "formal_save", "COMPARE_NOW"}
        for name, book in self.books.items():
            for src in code_cells(book):
                for line in src.splitlines():
                    m = re.match(r"^(\w+)\s*=\s*(True|False)\s*#@param", line)
                    if m and m.group(1) in paid:
                        self.assertEqual(m.group(2), "False", (name, line))

    def test_split_has_separate_step_lists(self):
        a = "\n".join(code_cells(self.books["01.ipynb"]))
        b = "\n".join(code_cells(self.books["02.ipynb"]))
        self.assertIn('STEPS=["01"]', a)
        self.assertIn('STEPS=["02"]', b)
        self.assertIn("xy_distance_policy", a)
        self.assertIn('"01_concept_candidates"', b)
        self.assertIn("human_audit", b)

    def test_multi_model_is_pinned_and_comparable(self):
        src = "\n".join(code_cells(self.books["08.ipynb"]))
        for model in ("Qwen/Qwen2.5-0.5B-Instruct", "Qwen/Qwen2.5-1.5B-Instruct",
                      "Qwen/Qwen2.5-3B-Instruct"):
            self.assertIn(model, src)
        self.assertIn("model_revision", src)
        self.assertIn("comparison_group", src)
        self.assertIn("comparison_run_ids", src)
        self.assertIn("generation_contract", src)

    def test_readme_points_to_current_nine(self):
        readme = (NOTEBOOK_DIR.parents[2] / "README.md").read_text(encoding="utf-8")
        for name in NOTEBOOK_NAMES:
            self.assertIn("reproducible_colab/" + name, readme)


if __name__ == "__main__":
    unittest.main()
