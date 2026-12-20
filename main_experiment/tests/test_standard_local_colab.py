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


class _ApiToBare:
    """GitHub API(commit_batch)の代役: ファイルをworkリポジトリに書いてbareへpushするだけ（テスト用）。"""
    calls = []
    def __init__(self, repo, token, limiter, branch="main"):
        self.work, self.bare = self.__class__.work, self.__class__.bare
    def _git(self, *a):
        return subprocess.check_output(["git", "-C", str(self.work), "-c", "user.name=a", "-c", "user.email=a@b", *a], stderr=subprocess.STDOUT, text=True)
    def head(self, **k):
        return self._git("rev-parse", "HEAD").strip()
    def commit_batch(self, files, *, expected_head, message, reserve=True):
        self.__class__.calls.append((len(files), message))
        self._git("pull", "-q", str(self.bare), "main")
        for path, data in files.items():
            target = Path(self.work) / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        self._git("add", "-A"); self._git("commit", "-qm", message); self._git("push", "-q", str(self.bare), "main")
        return self.head()


class StandardLocalColabTests(unittest.TestCase):
    def test_standard_mode_pushes_every_request_and_resumes_after_losing_local_state(self):
        import shutil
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
            select_config_profile("v0100")
            def kwargs(state, **extra):
                return dict(run_id="v0100-colab-c100-002", code_commit="a" * 40, step="01_concept_candidates",
                            mode="standard", model_size="0.5B", resume=None,
                            scope={"categories": [["c01", "x", 20]], "target_concepts": 25}, api_budget=5,
                            max_active_batches=10, queue_limit=200000, external_tokens=40000, confirmed_idle=True,
                            ledger_dir=state, github_token="t", api_key="k", run_mode="main",
                            exclusive_standard=True, allow_transport_upgrade=False,
                            storage_mode="sqlite-git-v1", confirm_single_writer=True, **extra)
            _ApiToBare.work, _ApiToBare.bare, _ApiToBare.calls = work, bare, []
            storage = partial(L.LocalStorage, remote=str(bare))
            with patch.dict(os.environ, {"COLAB_RELEASE_TAG": "x"}), patch.object(R, "LocalStorage", storage), \
                    patch.object(R, "GitHubStorage", _ApiToBare), patch("openai.OpenAI", _Client):
                p = R.open_phase(**kwargs(tmp / "state"))
                p.api.prepare("job-1", "01_concept_candidates",
                              [{"custom_id": "r1", "prompt": "hello", "max_output_tokens": 50, "input_upper": 100}], mode="standard")
                self.assertEqual(p.api.submit("job-1")["status"], "collected")
                self.assertGreater(p.cp.storage.pending_count(), 0)    # 送信後も、まだローカルに貯めているだけ
                n = len(_ApiToBare.calls)
                self.assertTrue(p.cp.storage.sync(force=True))          # ある程度貯まったらGitHub APIで1コミット
                self.assertEqual(len(_ApiToBare.calls), n + 1)
                self.assertEqual(p.cp.storage.statistics()["native_git_pushes"], 0)  # git pushは使わない
                shutil.rmtree(tmp / "state")                              # Colab runtime lost
                with self.assertRaisesRegex(Exception, "別端末"):
                    R.open_phase(**{**kwargs(tmp / "state2"), "resume": True})
                shutil.rmtree(tmp / "state2", ignore_errors=True)
                q = R.open_phase(**{**kwargs(tmp / "state3"), "resume": True}, takeover=True)
                self.assertEqual(q.api.jobs["job-1"]["status"], "collected")
            files = git("-C", str(bare), "ls-tree", "-r", "--name-only", "main", text=True)
            self.assertIn("main_experiment/runs/v0100-colab-c100-002/checkpoints/api-job-1-0003/job.json", files)

    def test_colab_local_storage_is_refused_for_batch_mode(self):
        from main_experiment.common import phase1_runtime as R
        from main_experiment.common.validation import select_config_profile
        select_config_profile("v0100")
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ, {"COLAB_RELEASE_TAG": "x"}), patch("openai.OpenAI", _Client):
            with self.assertRaisesRegex(RuntimeError, "即時API"):
                R.open_phase(run_id="v0100-colab-c100-003", code_commit="a" * 40, step="01_concept_candidates",
                             mode="batch", model_size="0.5B", resume=None,
                             scope={"categories": [["c01", "x", 20]], "target_concepts": 25}, api_budget=5,
                             max_active_batches=10, queue_limit=200000, external_tokens=40000, confirmed_idle=True,
                             ledger_dir=Path(d), github_token="t", api_key="k", run_mode="main", exclusive_standard=False,
                             allow_transport_upgrade=False, storage_mode="sqlite-git-v1", confirm_single_writer=True)


if __name__ == "__main__":
    unittest.main()
