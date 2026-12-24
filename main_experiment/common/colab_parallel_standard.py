"""Colab-only operational transport: configurable 10-300 concurrent Standard API network calls.

The pinned research code/config and request IDs remain unchanged. All checkpoint,
rate, budget and journal operations run on the caller thread. Only responses.create
is executed in worker threads. Never retry an ambiguous paid POST.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed

from .batch_api_client import _rows, _dump, _jsonl, COLLECTED
from .standard_limit import StandardLimitError
from .rate_limit import RateLimitError
from .validation import sha256

DEFAULT_WORKERS = 10
MIN_WORKERS = 10
MAX_WORKERS = 300
POLICY = "colab-standard-parallel-network-v3"


def install(phase_module, *, workers=DEFAULT_WORKERS):
    """Install operational override; no mutation of frozen research source."""
    if type(workers) is not int or not MIN_WORKERS <= workers <= MAX_WORKERS or workers % 10:
        raise ValueError("Standard API並列数は10〜300の10刻みで指定してください")
    phase_type = phase_module.Phase1
    original = getattr(phase_type, "_parallel_original_dispatch", phase_type.dispatch)

    def parallel_dispatch(self, *, submit=True):
        if self.mode != "standard" or getattr(self, "saved_only", False):
            return original(self, submit=submit)
        if not submit or self.blocked:
            return {"blocked": list(self.blocked), "queue": self.scheduler.snapshot()}
        if self.scheduler.snapshot()["ambiguous_ids"]:
            return {"blocked": ["API結果不明。管理画面との照合が必要"]}

        # Never make new paid requests while an earlier paid intent is unresolved.
        if any(j["mode"] == "standard" and j["status"] == "submitting"
               for j in self.api.jobs.values()):
            raise RuntimeError("未確定Standard API送信があります。自動再送を禁止します")

        prepared = [(jid, j) for jid, j in self.api.jobs.items()
                    if j["step_id"] == self.step and j["mode"] == "standard"
                    and j["status"] == "prepared"]
        reqs = [r for _, r in sorted(self.wanted.items())
                if r["custom_id"] not in self.index]

        actions = {"standard_completed": [], "standard_wait_seconds": 0,
                   "route": "standard", "parallel_workers": workers}
        items = [(jid, sum(v["input"] + v["output"] for v in j["bounds"].values()), None)
                 for jid, j in prepared]
        items += [("std-" + sha256(r["custom_id"].encode())[:24],
                   r["input_upper"] + r["max_output_tokens"], r) for r in reqs]

        import time
        from concurrent.futures import wait, FIRST_COMPLETED
        started=time.monotonic()
        inflight={}
        sent=0
        unknown=[]
        failures=[]
        preparation_error=None
        planned=min(len(items),workers)
        last_report=started
        def report(stage):
            nonlocal last_report
            now=time.monotonic()
            print(f"[API {stage}] 今回対象={planned} / 投入={sent} / "
                  f"応答待ち={len(inflight)} / 保存成功={len(actions['standard_completed'])} / "
                  f"失敗={len(failures)} / 結果不明={len(unknown)} / "
                  f"経過={now-started:.1f}秒 / 待機制限={actions['standard_wait_seconds']}秒",
                  flush=True)
            last_report=now
        def call_provider(body):
            return _dump(self.api.client.responses.create(**body))
        def collect(done):
            for future in done:
                jid,cid=inflight.pop(future)
                try:
                    data=future.result()
                    outcome="ok"
                except Exception as exc:
                    outcome=("rate_limit" if getattr(exc,"status_code",None)==429 else "unknown")
                    data=str(type(exc).__name__)
                if outcome=="unknown":
                    unknown.append(jid)
                    continue
                job=self.api._job(jid)
                if outcome=="rate_limit":
                    raw=_jsonl([{"custom_id":cid,"response":None,
                                 "error":{"code":"rate_limit_rejected"}}])
                    job=self.api._finish(job,b"",raw)
                else:
                    raw=_jsonl([{"custom_id":cid,
                                 "response":{"status_code":200,"body":data},"error":None}])
                    job=self.api._finish(job,raw,b"")
                if job["status"]!=COLLECTED or not job.get("successful_ids"):
                    failures.append(jid)
                else:
                    actions["standard_completed"].append(jid)
        report("開始")
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for jid,tokens,req in items[:workers]:
                # Drain completed responses before making another paid intent.
                collect([f for f in inflight if f.done()])
                if unknown or failures:
                    break
                if sent==0 or time.monotonic()-last_report>=10:
                    report("予約・保存中")
                try:
                    delay = max(self.cp.storage.limiter.wait_seconds(60),
                                self.api.standard_limiter.wait_seconds(tokens))
                    if delay:
                        actions["standard_wait_seconds"] = delay
                        break
                    try:
                        self.cp.storage.limiter.require_capacity(60)
                        self.api.standard_limiter.require_capacity(tokens)
                    except (RateLimitError, StandardLimitError):
                        actions["standard_wait_seconds"] = max(
                            1, self.cp.storage.limiter.wait_seconds(60),
                            self.api.standard_limiter.wait_seconds(tokens))
                        break
        
                    if req is not None:
                        self.api.prepare(jid, self.step, [req], mode="standard")
                    job = self.api._job(jid)
                    if job["status"] != "prepared":
                        raise RuntimeError("並列投入対象の状態がpreparedではありません: " + jid)
                    self.api._ensure_capacity()
                    saved = _rows(self.api._read_artifact(
                        job["input_path"], job["input_sha256"]))
                    if len(saved) != 1:
                        raise RuntimeError("Standardジョブの入力行数が不正: " + jid)
                    row = saved[0]
                    self.api._check_saved_schema(job, row)
                    cid = row["custom_id"]
                    bound = job["bounds"][cid]
                    reserve_tokens = bound["input"] + bound["output"]
                    job["standard_reserved_tokens"] = reserve_tokens
                    job["standard_intent_epoch"] = self.api.standard_limiter.acquire(
                        reserve_tokens)
                    job["status"] = "submitting"
                    # This call is the durable journal boundary. It must complete
                    # before ANY network POST for this job can begin.
                    job = self.api._event(job)
                    inflight[pool.submit(call_provider, row["body"])]=(jid,cid)
                    sent+=1
                except Exception as exc:
                    preparation_error=exc
                    break
                if sent==1 or time.monotonic()-last_report>=10:
                    report("送信中")
            # No new submissions after a preparation failure; preserve known replies.
            while inflight:
                done,_=wait(tuple(inflight),timeout=10,return_when=FIRST_COMPLETED)
                collect(done)
                if not inflight or time.monotonic()-last_report>=10:
                    report("応答回収・保存中")
        report("終了")
        if preparation_error is not None:
            raise preparation_error
        if not sent:
            return {**self.scheduler.tick(submit=False), **actions}
        if unknown:
            raise RuntimeError(
                "並列Standard APIの応答不明: " + ", ".join(unknown)
                + "。送信済みintentを保全。照合まで自動再送しません。")
        if failures:
            raise RuntimeError(
                "並列Standard APIの明示的失敗: " + ", ".join(failures)
                + "。原結果を保存済み。自動再送しません。")
        return {**self.scheduler.tick(submit=True), **actions}

    phase_type._parallel_original_dispatch = original
    phase_type.dispatch = parallel_dispatch
