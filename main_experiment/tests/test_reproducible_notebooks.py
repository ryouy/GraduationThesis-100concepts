"""Static checks for notebooks/reproducible_colab (no Colab, GPU or network needed)."""
import ast
import json
import re
import unittest
from pathlib import Path

NOTEBOOKS = sorted((Path(__file__).resolve().parents[1] / "notebooks" / "reproducible_colab").glob("*.ipynb"))
NUMBERS = re.compile(r"(?<![0-9a-zA-Z.])(38|1900|9500|912|3648)(?![0-9a-zA-Z])")
OLD_REPO = re.compile(r"ryouy/GraduationThesis(?!-100concepts)")
OLD_RUN = re.compile(
    r"v0100-(?:bg-main-001|cpu04-bdb\w+|phase05-colab-0ec\w+|cue06-local-dbf\w+|"
    r"cue07-override-freeze-20261218|cue065-round01-001|phase05-confirm-repro-001)"
    r"|v011-0[89]-main-20261218|v011-1[0-2]-\w+-20261(?:218|219)")
PAID_SWITCH = re.compile(
    r"^(RUN_NOW|ALLOW_PAID|ALLOW_GITHUB_WRITE|PUBLISH|RUN_AI|USE_GOOGLE_DRIVE|PERSIST_DEMO_TO_DRIVE|"
    r"execute|save|publish|execute_api|persist_cache|formal_execute|formal_save|test)$")


def cells(nb):
    return [("".join(c["source"]), c["cell_type"]) for c in nb["cells"]]


class ReproducibleNotebookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.books = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in NOTEBOOKS}

    def test_twelve_steps_with_05_split(self):
        names = [n.split("_")[0] for n in self.books]
        self.assertEqual(names, ["01", "03", "04", "05a", "05b"] + [f"{i:02d}" for i in range(6, 13)])

    def test_param_lines_have_no_trailing_comment(self):
        # Colab only renders a checkbox/dropdown when #@param ends the line; a trailing "# note" turns it into a plain text box.
        bad = re.compile(r"#@param\s*(\{[^\n]*?\}|\[[^\n]*?\])\s*#")
        for name, nb in self.books.items():
            for src, kind in cells(nb):
                if kind == "code":
                    for line in src.splitlines():
                        self.assertIsNone(bad.search(line), f"{name}: {line}")

    def test_code_cells_compile(self):
        for name, nb in self.books.items():
            for i, (src, kind) in enumerate(cells(nb)):
                if kind == "code":
                    code = "\n".join("pass" if l.lstrip().startswith(("!", "%")) else l for l in src.splitlines())
                    try:
                        ast.parse(code)
                    except SyntaxError as exc:  # pragma: no cover - message only
                        self.fail(f"{name} cell {i}: {exc}")

    def test_settings_are_colab_forms_not_hand_edited_literals(self):
        for name, nb in self.books.items():
            forms = [s for s, k in cells(nb) if k == "code" and "#@param" in s]
            self.assertTrue(forms, name)
            for src in forms:
                for line in src.splitlines():
                    m = re.match(r"^(\w+)\s*=\s*(True|False)\b", line)
                    if m and PAID_SWITCH.match(m.group(1)):
                        self.assertIn("#@param", line, f"{name}: {m.group(1)} must be a form field")

    def test_paid_and_write_switches_default_off(self):
        for name, nb in self.books.items():
            for src, kind in cells(nb):
                if kind != "code":
                    continue
                for line in src.splitlines():
                    m = re.match(r"^(\w+)\s*=\s*True\s*#@param", line)
                    if m:
                        self.assertNotRegex(m.group(1), PAID_SWITCH, f"{name}: {m.group(1)} defaults to ON")

    def test_no_legacy_repository_runs_or_fixed_counts(self):
        for name, nb in self.books.items():
            for i, (src, kind) in enumerate(cells(nb)):
                if kind == "code":
                    for line in src.replace(",", "").splitlines():
                        if line.strip().startswith("#"):
                            continue
                        self.assertIsNone(NUMBERS.search(line), f"{name} cell {i}: fixed count in {line.strip()[:90]!r}")
                    if not (name.startswith("03_") and 'SOURCE_RUN_02!="v0100-bg-main-001"' in src):
                        self.assertIsNone(OLD_RUN.search(src), f"{name} cell {i}: legacy run id")
                if name.startswith("11_") and kind == "code":
                    continue  # reads the historical v4 pilot from the original public repository on purpose
                if not (name.startswith(("01_", "02_")) and kind == "markdown"):
                    self.assertIsNone(OLD_REPO.search(src), f"{name} cell {i}: original repository")

    def test_code_pins_are_resolved(self):
        for name, nb in self.books.items():
            for src, _ in cells(nb):
                self.assertNotIn("@@", src, name)


class SavingAndMergeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.books = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in NOTEBOOKS}

    def test_12_can_save_results_to_github_in_batches(self):
        nb = json.loads((NOTEBOOKS[0].parent / "12_statistical_analysis.ipynb").read_text(encoding="utf-8"))
        text = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
        self.assertRegex(text, r"(?m)^save_to_github = False #@param")
        self.assertIn("commit_batch(", text)
        self.assertIn("RateLimiter(", text)
        self.assertIn("SAVE_MANIFEST.json", text)

    def test_01_02_are_merged_with_a_step_selector(self):
        nb = json.loads((NOTEBOOKS[0].parent / "01_02_concept_and_probe_texts.ipynb").read_text(encoding="utf-8"))
        text = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
        self.assertIn('STEP = "01→02 続けて実行" #@param ["01→02 続けて実行"', text)
        self.assertIn("for step_id in STEPS:", text)
        self.assertNotIn('"--once"', text)

    def test_01_02_notebook_cli_options_are_accepted_by_the_pinned_parser(self):
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from main_experiment.run_v0100_phase1 import parser
        nb = json.loads((NOTEBOOKS[0].parent / "01_02_concept_and_probe_texts.ipynb").read_text(encoding="utf-8"))
        text = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
        block = re.search(r"opts=\[(.*?)\]\n\s+if step_id", text, re.S).group(1)
        for step in ("01", "02"):
            env = {"step_id": step, "RUN_ID": "v0100-colab-c100-001", "BUDGET": 5}
            opts = eval("[" + block + "]", env)
            if step == "02":
                opts += ["--text-mode", "explore"]
            args = parser().parse_args(opts)
            self.assertEqual((args.mode, args.storage, args.step), ("standard", "github", step))
            self.assertFalse(args.once)

    def test_form_params_are_contiguous_within_groups(self):
        # A #@markdown line between two fields forces a new row in Colab; descriptions go above the field group.
        for name, nb in self.books.items():
            for src, kind in cells(nb):
                if kind == "code" and 'display-mode: "form"' in src and "#@param" in src:
                    lines = src.splitlines()
                    for a, b, c in zip(lines, lines[1:], lines[2:]):
                        is_param = lambda l: "#@param" in l and not l.startswith("#")
                        self.assertFalse(is_param(a) and b.startswith("#@markdown - **") and is_param(c), f"{name}: {b}")

    def test_readme_colab_links_are_commit_pinned(self):
        readme = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")
        links = re.findall(r"colab\.research\.google\.com/github/[^)]+", readme)
        self.assertEqual(len(links), 12)
        for link in links:
            self.assertRegex(link, r"/blob/[0-9a-f]{40}/")
            self.assertTrue(Path(__file__).resolve().parents[1].joinpath("notebooks/reproducible_colab", link.rsplit("/", 1)[1]).is_file(), link)


if __name__ == "__main__":
    unittest.main()
