"""即時API(standard)＋ローカル保存＋git pushでColab（永続フォルダ指定）が使えること。GitHubなしの疑似remoteで検証。"""
import os, subprocess, tempfile, unittest
from functools import partial
from pathlib import Path
from unittest.mock import patch


class _Resp:
    def model_dump(self, **k):
        return {"id": "resp_1", "status": "completed", "model": "m",
                "output": [{"type": "message", "content": [{"type": "output_text", "text": "{\"x\":1}"}]}],
                "usage": {"input_tokens": 10, "output_tokens": 5}}


class _Client:
    def __init__(self, **k):
        self.responses = self
    def create(self, **k):
        return _Resp()
    def with_options(self, **k):
        return self


class StandardLocalColabTests(unittest.TestCase):
    def test_standard_mode_runs_with_local_storage_and_pushes_in_one_sync(self):
        from main_experiment.common import phase1_runtime as R, local_storage as L
        from main_experiment.common.validation import select_config_profile
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d); bare = tmp / "remote.git"
            git = lambda *a, **k: subprocess.check_output(["git", *a], stderr=subprocess.STDOUT, **k)
            git("init", "-q", "--bare", "-b", "main", str(bare))
            work = tmp / "w"; git("init", "-q", "-b", "main", str(work))
            (work / "README.md").write_text("x")
            git("-C", str(work), "add", ".")
            git("-C", str(work), "-c", "user.name=a", "-c", "user.email=a@b", "commit", "-qm", "i")
            git("-C", str(work), "push", "-q", str(bare), "main")
            env = {"COLAB_RELEASE_TAG": "x", "THESIS_STATE_DIR": str(tmp / "state")}
            select_config_profile("v0100")
            kwargs = dict(run_id="v0100-colab-c100-002", code_commit="a" * 40, step="01_concept_candidates",
                          mode="standard", model_size="0.5B", resume=None,
                          scope={"categories": [["c01", "x", 20]], "target_concepts": 25}, api_budget=5,
                          max_active_batches=10, queue_limit=200000, external_tokens=40000, confirmed_idle=True,
                          ledger_dir=tmp / "state", github_token="t", api_key="k", run_mode="main",
                          exclusive_standard=True, allow_transport_upgrade=False,
                          storage_mode="sqlite-git-v1", confirm_single_writer=True)
            with patch.dict(os.environ, env), patch.object(R, "LocalStorage", partial(L.LocalStorage, remote=str(bare))), \
                    patch("openai.OpenAI", _Client):
                p = R.open_phase(**kwargs)
                p.api.prepare("job-1", "01_concept_candidates",
                              [{"custom_id": "r1", "prompt": "hello", "max_output_tokens": 50, "input_upper": 100}], mode="standard")
                self.assertEqual(p.api.submit("job-1")["status"], "collected")
                self.assertGreater(p.cp.storage.pending_count(), 0)
                self.assertTrue(p.cp.storage.sync(force=True))
                self.assertEqual(p.cp.storage.pending_count(), 0)
            files = git("-C", str(bare), "ls-tree", "-r", "--name-only", "main", text=True)
            self.assertIn("main_experiment/runs/v0100-colab-c100-002/checkpoints/api-job-1-0003/job.json", files)

    def test_colab_without_persistent_state_dir_is_still_refused(self):
        from main_experiment.common import phase1_runtime as R
        from main_experiment.common.validation import select_config_profile
        select_config_profile("v0100")
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ, {"COLAB_RELEASE_TAG": "x"}), patch("openai.OpenAI", _Client):
            os.environ.pop("THESIS_STATE_DIR", None)
            with self.assertRaisesRegex(RuntimeError, "永続"):
                R.open_phase(run_id="v0100-colab-c100-002", code_commit="a" * 40, step="01_concept_candidates",
                             mode="standard", model_size="0.5B", resume=None,
                             scope={"categories": [["c01", "x", 20]], "target_concepts": 25}, api_budget=5,
                             max_active_batches=10, queue_limit=200000, external_tokens=40000, confirmed_idle=True,
                             ledger_dir=Path(d), github_token="t", api_key="k", run_mode="main", exclusive_standard=True,
                             allow_transport_upgrade=False, storage_mode="sqlite-git-v1", confirm_single_writer=True)


if __name__ == "__main__":
    unittest.main()
