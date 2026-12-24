"""Explicit, read-only source-02 salvage and immutable provisional 03 handoff.

No API generation, no modification to source-02, no formal approval.
The resulting dataset is deliberately incompatible with the unmodified
formal source reader. Only the explicitly enabled exploratory 03 adapter
can consume it.
"""
import hashlib
import json
import re
import time
import threading
import zlib
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import quote

import requests

POLICY = "early03-stratified-v2"
STYLES = ("structure", "action", "situation", "function")
LIMITS = {"train": (4, 8), "explore": (2, 4)}
# Total per label across matched styles (not per-cell minimum).
MIN_PER_LABEL = {"train": 12, "explore": 6}
MIN_STYLES = 2
STEP = "03_provisional_input"
PAIR_PATTERN = re.compile(r"c\d{2}-\d{2}-\d{2}")
SOURCE_PATTERN = re.compile(r"pt-explore-(c\d{2}-\d{2}-\d{2})-r([0-2])-(.+)")
SHA_PATTERN = re.compile(r"[0-9a-f]{40}")
REPOSITORY = "ryouy/GraduationThesis-100concepts"


def canonical(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True,
                       indent=2, allow_nan=False) + "\n").encode("utf-8")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def norm(text):
    return " ".join(re.findall(r"\w+", text.casefold(), flags=re.UNICODE))


def _unpack(raw, limit=25_000_000):
    d = zlib.decompressobj()
    value = d.decompress(raw, limit + 1)
    if len(value) > limit or not d.eof or d.unused_data or d.unconsumed_tail:
        raise ValueError("invalid compressed artifact")
    return json.loads(value)


def read_manifest(storage, run, ref):
    raw = storage.read_bytes(f"main_experiment/runs/{run}/manifest.json", ref=ref)
    # The notebook's storage adapter may already have hydrated the manifest.
    m = json.loads(raw)
    if m.get("run_id") != run or m.get("protocol") != "0.100":
        raise ValueError("source identity")
    seg = m.pop("_manifest_segments_v1", None)
    if seg is not None:
        if (seg.get("schema") != "manifest-segments-v1"
                or seg.get("compression") != "zlib"
                or seg.get("bucket_count") != 16
                or not 0 < seg["source_bytes"] <= 200_000_000):
            raise ValueError("manifest segment descriptor")
        for section in ("chunks", "api_jobs"):
            merged = {}
            seen = set()
            for item in seg[section]:
                path = item["path"]
                bucket = item["bucket"]
                if (type(bucket) is not int or not 0 <= bucket < 16
                        or bucket in seen or not path.startswith(
                        f"main_experiment/runs/{run}/manifest_segments/v1/{section}/{bucket:02d}-")
                        or not path.endswith(".zlib")):
                    raise ValueError("manifest segment identity")
                seen.add(bucket)
                part_raw = storage.read_bytes(path, ref=ref)
                if len(part_raw) != item["bytes"] or digest(part_raw) != item["sha256"]:
                    raise ValueError("manifest segment SHA")
                part = _unpack(part_raw)
                if (not isinstance(part, dict) or len(part) != item["count"]
                        or merged.keys() & part.keys()
                        or any(int(digest(k.encode())[:8], 16) % 16 != bucket for k in part)):
                    raise ValueError("manifest segment keys")
                merged.update(part)
            m[section] = merged
        raw = canonical(m)
        if len(raw) != seg["source_bytes"] or digest(raw) != seg["source_sha256"]:
            raise ValueError("manifest reconstruction SHA")
    return m, digest(raw)


class ArtifactReader:
    """SHA-verified cache, targeted native Git blob fetch, bounded REST fallback."""
    def __init__(self, manifest, ref, cache_dir, storage):
        self.chunks = manifest["chunks"]
        self.ref = ref
        self.cache = Path(cache_dir)
        self.cache.mkdir(parents=True, exist_ok=True)
        self.storage = storage
        self.thread = threading.local()
        self.rest_lock = threading.Lock()
        self.rest_fallbacks = 0
        self.git_dir = self.cache / "objects.git"

    def artifact(self, key):
        refs = [a for a in self.chunks[key]["artifacts"]
                if a.get("kind") == "git" and a["path"].endswith("/data.json")]
        if len(refs) != 1:
            raise ValueError("data.json not unique: " + key)
        return refs[0]

    def verify(self, raw, a, key):
        if len(raw) != a["bytes"] or digest(raw) != a["sha256"]:
            raise ValueError("source artifact SHA: " + key)
        if a.get("git_blob_sha") and hashlib.sha1(
                b"blob " + str(len(raw)).encode() + b"\\0" + raw).hexdigest() != a["git_blob_sha"]:
            raise ValueError("source Git blob SHA: " + key)
        return raw

    def store(self, raw, a, key):
        self.verify(raw, a, key)
        target = self.cache / a["sha256"]
        tmp = target.with_name(target.name + f".{threading.get_ident()}.tmp")
        tmp.write_bytes(raw)
        tmp.replace(target)

    def git(self, *args, input=None):
        import os, subprocess
        env = os.environ.copy()
        env.update(GIT_TERMINAL_PROMPT="0", GIT_NO_LAZY_FETCH="1")
        return subprocess.run(
            ["git", "--git-dir", str(self.git_dir), "-c", "protocol.version=2", *args],
            input=input, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=env, timeout=300, check=True).stdout

    def prefetch(self, keys):
        """Download only the missing checkpoint blobs, in bounded Git batches."""
        import subprocess
        missing = {}
        for key in keys:
            a = self.artifact(key)
            target = self.cache / a["sha256"]
            if target.is_file():
                self.verify(target.read_bytes(), a, key)
                continue
            oid = a.get("git_blob_sha")
            if oid and SHA_PATTERN.fullmatch(oid):
                missing.setdefault(oid, []).append((key, a))
        if not missing:
            print("暫定入力: 既存キャッシュを再利用", flush=True)
            return
        try:
            if not (self.git_dir / "HEAD").is_file():
                self.git_dir.mkdir(parents=True, exist_ok=True)
                self.git("init", "--bare")
                self.git("remote", "add", "origin", "https://github.com/" + REPOSITORY + ".git")
            # Keep the fixed source commit accessible. Do not change repository data.
            try:
                self.git("cat-file", "-e", self.ref + "^{commit}")
            except subprocess.CalledProcessError:
                self.git("fetch", "--no-tags", "--depth=1", "--filter=blob:none", "origin", self.ref)
            tree = self.git("ls-tree", "-r", "-z", self.ref)
            paths = {}
            for entry in tree.split(b"\\0"):
                if entry:
                    meta, path = entry.split(b"\\t", 1)
                    paths[path.decode()] = meta.split()[2].decode()
            for oid, items in missing.items():
                for key, a in items:
                    if paths.get(a["path"]) != oid:
                        raise ValueError("fixed source tree mismatch: " + key)
            oids = sorted(missing)
            print("native Git一括取得: 未キャッシュblob", len(oids), flush=True)
            for start in range(0, len(oids), 256):
                part = oids[start:start+256]
                request = ("\\n".join(part) + "\\n").encode()
                checks = self.git("cat-file", "--batch-check", input=request).splitlines()
                wanted = [oid for oid,line in zip(part,checks) if line.endswith(b" missing")]
                if len(checks) != len(part):
                    raise RuntimeError("native Git object check incomplete")
                if wanted:
                    for attempt in range(3):
                        try:
                            self.git("-c", "fetch.negotiationAlgorithm=noop", "fetch",
                                     "--no-tags", "--no-write-fetch-head", "--recurse-submodules=no",
                                     "--filter=blob:none", "origin", "--stdin",
                                     input=("\\n".join(wanted)+"\\n").encode())
                            break
                        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                            if attempt == 2:
                                raise
                            time.sleep(2 ** attempt)
                import io
                stream = io.BytesIO(self.git("cat-file", "--batch", input=request))
                for oid in part:
                    header = stream.readline().split()
                    if len(header) != 3 or header[0].decode() != oid or header[1] != b"blob":
                        raise RuntimeError("native Git missing blob: " + oid)
                    raw = stream.read(int(header[2]))
                    if stream.read(1) != b"\\n":
                        raise RuntimeError("native Git invalid blob framing")
                    for key,a in missing[oid]:
                        self.store(raw,a,key)
                if start == 0 or (start//256+1)%5 == 0 or start+256 >= len(oids):
                    print("native Git取得・SHA照合:", min(start+256,len(oids)), "/",len(oids), flush=True)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as exc:
            # Keep verified cache entries, use the alternate read path only for the remainder.
            print("native Git取得経路が利用できないため代替取得:", type(exc).__name__, flush=True)

    def read(self, key):
        a = self.artifact(key)
        target = self.cache / a["sha256"]
        if target.is_file():
            return json.loads(self.verify(target.read_bytes(), a, key))
        if not hasattr(self.thread, "session"):
            self.thread.session = requests.Session()
        url = f"https://raw.githubusercontent.com/{REPOSITORY}/{self.ref}/" + quote(a["path"], safe="/")
        last = "unknown"
        for attempt in range(3):
            try:
                response = self.thread.session.get(url, timeout=(15, 90), allow_redirects=False)
                last = f"HTTP {response.status_code}"
                if response.status_code == 200:
                    raw = self.verify(response.content,a,key)
                    self.store(raw,a,key)
                    return json.loads(raw)
                if response.status_code in (403,404,429):
                    break
            except requests.RequestException as exc:
                last = type(exc).__name__
            time.sleep(2 ** attempt)
        # Serialized authenticated REST fallback, using the original limiter.
        # Never skip a file just because its transport failed.
        with self.rest_lock:
            if target.is_file():
                return json.loads(self.verify(target.read_bytes(),a,key))
            if self.rest_fallbacks >= 40:
                raise RuntimeError("native Git/raw取得障害が継続。REST枠保護で停止: "+key+" / "+last)
            self.rest_fallbacks += 1
            print("raw代替取得:",key,last,"REST fallback",self.rest_fallbacks,flush=True)
            raw = self.storage._request(
                "GET", "/contents/"+quote(a["path"],safe="/"),
                params={"ref":self.ref},
                headers={"Accept":"application/vnd.github.raw+json"}).content
            self.store(raw,a,key)
            return json.loads(raw)


def _candidate_order(row, accepted, quality, human):
    rid = row["id"]
    q = quality.get(rid, {})
    h = human.get(rid, {}).get("decision")
    if rid in accepted:
        return (0, row["attempt"], rid), "saved_round_pass"
    if h == "pass" and q.get("status") == "pass":
        return (1, row["attempt"], rid), "ai_and_human_pass"
    if q.get("status") == "pass":
        return (2, row["attempt"], rid), "ai_pass"
    if h == "pass" and q.get("status") == "uncertain":
        return (3, row["attempt"], rid), "human_pass_ai_uncertain"
    # No explicit failure, but unresolved AI uncertainty is not an approval.
    if q.get("status") == "uncertain":
        return (4, row["attempt"], rid), "ai_uncertain"
    return None, None


def select_pair(pid, records):
    """Use only original slots/splits; retain evidence and balance all cells.

    Known mechanical/AI/human failures and confirmed duplicate later rows
    are excluded. Missing quality results are not treated as passing.
    No reassignment of labels, styles or splits. No new sentences.
    """
    generated = {}
    origins = {}
    quality = {}
    human = {}
    accepted = set()
    rejected = set()
    edges = {}
    duplicates = {}
    for key, obj in sorted(records.items()):
        if key.endswith("-generated"):
            for row in obj:
                rid = row["id"]
                if rid in generated and generated[rid] != row:
                    raise ValueError("conflicting generation ID: " + rid)
                generated[rid] = row
                origins[rid] = key
        elif key.endswith("-round"):
            accepted.update(r["id"] for r in obj.get("accepted", []))
            rejected.update(r["id"] for r in obj.get("history", [])
                            if r.get("status") == "fail")
            human.update(obj.get("human", {}))
        elif key.endswith("-duplicate-candidates"):
            rejected.update(obj.get("exact", {}))
            for e in obj.get("edges", []):
                if e["id"] in edges and edges[e["id"]] != e:
                    raise ValueError("duplicate edge identity")
                edges[e["id"]] = e
        elif key.endswith("-decisions"):
            human.update(obj)
        elif re.search(r"-dup-\d+-quality$", key):
            duplicates.update(obj)
        elif re.search(r"-(train|explore)-[XY]-(structure|action|situation|function)-quality$", key):
            quality.update(obj)
        elif key.startswith("probe-approved-explore-"):
            accepted.update(r["id"] for r in obj["rows"])
    for eid, edge in edges.items():
        if (duplicates.get(eid, {}).get("verdict") == "duplicate"
                or human.get(eid, {}).get("decision") in ("duplicate", "uncertain", "fail")):
            rejected.add(edge["later"])
    # A later rejection supersedes acceptance in an earlier round.
    rejected.update(rid for rid, h in human.items()
                    if h.get("decision") in ("fail", "uncertain"))
    bad = Counter()
    pool = defaultdict(list)
    for rid, row in generated.items():
        if (row.get("pair_id") != pid or row.get("split") not in LIMITS
                or row.get("label") not in ("X", "Y") or row.get("style") not in STYLES):
            raise ValueError("generation identity")
        split, label, style = row["split"], row["label"], row["style"]
        pattern = re.escape(f"{pid}-{split}-{label}-{style}-") + r"(\d{2})"
        match = re.fullmatch(pattern, row.get("slot_id", ""))
        if (not match or not 1 <= int(match[1]) <= LIMITS[split][1]
                or type(row.get("attempt")) is not int or not 0 <= row["attempt"] <= 2
                or rid != row["slot_id"] + f"-r{row['attempt']}"):
            raise ValueError("generation slot or attempt")
        text = row.get("text")
        if row.get("machine_reason") or not isinstance(text, str) or not norm(text):
            bad["mechanical_or_empty"] += 1
            continue
        if rid in rejected:
            bad["saved_rejection_or_duplicate"] += 1
            continue
        q = quality.get(rid, {})
        if q.get("status") == "fail" or any(q.get(k) == "fail" for k in
                                            ("facts", "form", "style", "discriminative", "exposure")):
            bad["ai_fail"] += 1
            continue
        order, tier = _candidate_order(row, accepted, quality, human)
        if order is None:
            bad["quality_not_available"] += 1
            continue
        pool[(split, label, style)].append((order, tier, row))
    # Choose higher-quality candidates globally first; reserve each original
    # slot only once. Prevent exact normalized duplicates throughout a pair.
    candidates = sorted((item for values in pool.values() for item in values),
                        key=lambda item: item[0])
    cells = defaultdict(list)
    slots = set()
    text_keys = set()
    for order, tier, row in candidates:
        sk = row["slot_id"]
        nk = norm(row["text"])
        if sk in slots or nk in text_keys:
            continue
        # Additional conservative surface leakage check across splits.
        if any(other["split"] != row["split"] and
               SequenceMatcher(None, nk, norm(other["text"]), autojunk=False).ratio() >= .80
               for items in cells.values() for other in items):
            bad["cross_split_surface_overlap"] += 1
            continue
        out = dict(row)
        out.update(quality_status="provisional",
                   early03_policy=POLICY,
                   source_quality_status=quality.get(row["id"], {}).get("status", "not_saved"),
                   source_human_decision=human.get(row["id"], {}).get("decision", "not_saved"),
                   source_saved_round_pass=row["id"] in accepted,
                   source_selection_tier=tier,
                   source_generation_chunk=origins[row["id"]])
        cells[(row["split"], row["label"], row["style"])].append(out)
        slots.add(sk)
        text_keys.add(nk)
    selected = {}
    availability = {}
    for split, (minimum, maximum) in LIMITS.items():
        counts = {label + "/" + style: len(cells[(split, label, style)])
                  for label in ("X", "Y") for style in STYLES}
        matched = {style: min(maximum, counts["X/" + style], counts["Y/" + style])
                   for style in STYLES}
        per_label = sum(matched.values())
        style_count = sum(v > 0 for v in matched.values())
        availability[split] = dict(by_cell=counts, matched_per_style=matched,
                                   balanced_per_label=per_label, represented_styles=style_count,
                                   missing_from_full=maximum*8-2*per_label)
        if per_label >= MIN_PER_LABEL[split] and style_count >= MIN_STYLES:
            selected[split] = sorted(
                [r for label in ("X", "Y") for style in STYLES
                 for r in cells[(split, label, style)][:matched[style]]],
                key=lambda r: r["slot_id"])
    complete = set(selected) == set(LIMITS)
    rows = [r for v in selected.values() for r in v] if complete else []
    report = dict(pair_id=pid, eligible=complete, generated=len(generated),
                  availability=availability, train=len(selected.get("train", [])),
                  explore=len(selected.get("explore", [])),
                  excluded_counts=dict(bad),
                  selection_tiers=dict(Counter(r["source_selection_tier"] for r in rows)),
                  reason=None if complete else "stratified_minimum_not_met")
    return selected if complete else {}, report


def validate_groups(groups):
    """Independent structural check; never interpret provisional as approved."""
    seen_ids = set()
    by_pair = defaultdict(dict)
    for pid, split, rows in groups:
        if not PAIR_PATTERN.fullmatch(pid) or split not in LIMITS or split in by_pair[pid]:
            raise ValueError("provisional group identity")
        validate_labels(rows, split)
        for r in rows:
            if (r.get("pair_id") != pid or not r["id"].startswith(pid+"-")
                    or r["id"] in seen_ids):
                raise ValueError("provisional row identity")
            seen_ids.add(r["id"])
        by_pair[pid][split] = rows
    if not by_pair:
        raise RuntimeError("no eligible provisional pair")
    for pid, splits in by_pair.items():
        if set(splits) != set(LIMITS):
            raise ValueError("incomplete provisional pair")
        rows = splits["train"] + splits["explore"]
        if len({r["slot_id"] for r in rows}) != len(rows) or len({norm(r["text"]) for r in rows}) != len(rows):
            raise ValueError("provisional slot/text overlap")
    return groups


def validate_labels(rows, split):
    if split not in LIMITS:
        raise ValueError("provisional input is exploration only")
    if not rows:
        raise ValueError("empty provisional rows")
    counts = Counter((r["label"], r["style"]) for r in rows)
    low, high = LIMITS[split]
    matched = [counts[("X", s)] for s in STYLES]
    expected = Counter({(l,s):n for s,n in zip(STYLES,matched)
                        for l in ("X","Y") if n})
    if (counts != expected or any(n > high for n in matched)
            or sum(matched) < MIN_PER_LABEL[split]
            or sum(n > 0 for n in matched) < MIN_STYLES):
        raise ValueError("provisional stratified balance")
    if any(r.get("quality_status") != "provisional" or r.get("early03_policy") != POLICY
           or r.get("split") != split or r.get("source_quality_status") == "fail"
           or r.get("source_human_decision") in ("fail","uncertain")
           or not isinstance(r.get("text"),str) or not norm(r["text"])
           for r in rows):
        raise ValueError("provisional row status")
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("provisional duplicate ID")


def relevant_keys(manifest):
    grouped = defaultdict(list)
    for key in manifest["chunks"]:
        m = SOURCE_PATTERN.fullmatch(key)
        if m:
            tail = m[3]
            if (tail in ("round", "duplicate-candidates", "human-decisions",
                         "escalation-decisions", "systemic-decisions")
                    or re.fullmatch(r"(train|explore)-[XY]-(structure|action|situation|function)-(generated|quality)", tail)
                    or re.fullmatch(r"dup-\d+-quality", tail)):
                grouped[m[1]].append(key)
        elif key.startswith("probe-approved-explore-"):
            pid = key.removeprefix("probe-approved-explore-")
            if PAIR_PATTERN.fullmatch(pid):
                grouped[pid].append(key)
    return grouped


def create_handoff(storage, original_run, source_ref, implementation_commit, config_sha256,
                   *, cache_dir="/content/thesis03-early-cache", workers=20):
    from main_experiment.common.checkpoint import Checkpoint
    if not SHA_PATTERN.fullmatch(source_ref) or not SHA_PATTERN.fullmatch(implementation_commit):
        raise ValueError("fixed source and implementation commits required")
    manifest, source_sha = read_manifest(storage, original_run, source_ref)
    if (manifest.get("mode") != "main" or manifest.get("synthetic_test_only")
            or manifest.get("provisional") or manifest.get("contract_version") != "phase1-v0.1"):
        raise ValueError("invalid original 02 run")
    identity = digest(canonical([POLICY, original_run, source_ref, source_sha, implementation_commit, config_sha256]))
    run = "v0100-early03-" + identity[:24]
    cp = Checkpoint(storage, run, code_commit=implementation_commit,
                    config_sha256=config_sha256, mode="main")
    if cp.manifest["chunks"]:
        if "early03-handoff" not in cp.manifest["chunks"]:
            raise RuntimeError("partial provisional handoff; do not overwrite")
        groups, _ = load_handoff(storage, run, cp.head)
        print("既存の暫定03入力を復元:", run, "ペア", len(groups)//2, flush=True)
        return run, cp.head
    pair_keys = relevant_keys(manifest)
    history = manifest["steps"]["02_probe_text_generation"]["counts"]["pair_counts"]
    reader = ArtifactReader(manifest, source_ref, Path(cache_dir)/source_sha, storage)
    reader.prefetch(sorted({k for keys in pair_keys.values() for k in keys}))
    groups = []
    reports = []
    print("02固定snapshot:", source_ref, "対象ペア:", len(history), flush=True)
    # Parallelism is per artifact, bounded; original API quota is not used.
    # Each pair is processed separately to keep memory bounded.
    with ThreadPoolExecutor(max_workers=max(1, min(8, int(workers)))) as pool:
        for index, key in enumerate(sorted(history), 1):
            if not key.startswith("explore:"):
                continue
            pid = key.split(":",1)[1]
            keys = sorted(pair_keys.get(pid, []))
            objects = dict(zip(keys, pool.map(reader.read, keys)))
            selected, report = select_pair(pid, objects)
            report["category"] = history[key]["category"]
            reports.append(report)
            for split in ("train", "explore"):
                if split in selected:
                    groups.append([pid, split, selected[split]])
            if index % 5 == 0 or index == len(history):
                print("暫定入力構築:", index, "/", len(history),
                      "学習可能ペア:", len(groups)//2, flush=True)
    # Always leave a local report even when the cohort is empty. It does not
    # count as a formally approved research artifact.
    diagnostic = Path(cache_dir) / source_sha / (POLICY + "-diagnostic.json")
    diagnostic.write_bytes(canonical({"policy":POLICY, "original_run":original_run,
                                     "source_commit":source_ref, "pair_reports":reports}))
    print("暫定入力診断:", diagnostic, flush=True)
    print("除外理由:", dict(Counter(r["reason"] for r in reports if not r["eligible"])), flush=True)
    if not groups:
        for report in reports[:10]:
            print(report["pair_id"], report["availability"], report["excluded_counts"], flush=True)
    validate_groups(groups)
    # Atomic publication: one new source run, small compressed parts and
    # one provenance record. No probe-approved chunks are ever created.
    chunks = []
    parts = []
    for start in range(0, len(groups), 20):
        key = f"early03-part-{start//20:03d}"
        raw = zlib.compress(canonical(groups[start:start+20]), 6)
        if len(raw) > 8_000_000:
            raise RuntimeError("handoff part size")
        chunks.append(dict(chunk_id=key, step_id=STEP,
                           artifacts={"groups.json.zlib":raw},
                           units=sum(len(g[2]) for g in groups[start:start+20])))
        parts.append(key)
    counts = Counter(r["category"] for r in reports if r["eligible"])
    summary = dict(policy=POLICY, provisional=True, formal_eligible=False,
                   original_run=original_run, original_commit=source_ref,
                   original_manifest_sha256=source_sha,
                   original_config_sha256=manifest.get("config_sha256"),
                   implementation_commit=implementation_commit,
                   limits=LIMITS, min_per_label=MIN_PER_LABEL, min_styles=MIN_STYLES,
                   parts=parts, groups_sha256=digest(canonical(groups)),
                   candidate_pairs=len(reports), eligible_pairs=len(groups)//2,
                   eligible_by_category=dict(counts),
                   full_96_pairs=sum(r["eligible"] and r["train"]==64 and r["explore"]==32 for r in reports),
                   selection_tiers=dict(Counter(r["source_selection_tier"] for _,_,rows in groups for r in rows)),
                   train_rows=sum(len(rows) for _,s,rows in groups if s=="train"),
                   explore_rows=sum(len(rows) for _,s,rows in groups if s=="explore"),
                   pair_reports=reports)
    cp.manifest.update(provisional=True, formal_eligible=False,
                       early03_policy=POLICY, original_run=original_run,
                       original_commit=source_ref)
    chunks.append(dict(chunk_id="early03-handoff", step_id=STEP,
                       artifacts={"data.json":canonical(summary)}, units=0))
    cp.save_batch(chunks)
    restored, _ = load_handoff(storage, run, cp.head)
    if restored != [(pid, split, rows) for pid, split, rows in groups]:
        raise ValueError("published provisional dataset mismatch")
    print("暫定入力保存完了:",run,"commit:",cp.head,flush=True)
    print("学習可能ペア:",summary["eligible_pairs"],"/",summary["candidate_pairs"],
          "96文充足:",summary["full_96_pairs"],
          "train:",summary["train_rows"],"explore:",summary["explore_rows"],flush=True)
    print("カテゴリ別:",dict(counts),flush=True)
    print("採用基準別:",summary["selection_tiers"],flush=True)
    return run, cp.head


def load_handoff(storage, run, ref):
    from main_experiment.phase03_v0100 import artifact
    if not run.startswith("v0100-early03-") or not SHA_PATTERN.fullmatch(ref):
        raise ValueError("fixed provisional source required")
    raw = storage.read_bytes(f"main_experiment/runs/{run}/manifest.json", ref=ref)
    m = json.loads(raw)
    if (m.get("run_id") != run or m.get("protocol") != "0.100"
            or m.get("mode") != "main" or m.get("provisional") is not True
            or m.get("formal_eligible") is not False or m.get("early03_policy") != POLICY):
        raise ValueError("not an early03 source")
    info = json.loads(artifact(storage, m, "early03-handoff", ref))
    if (info.get("policy") != POLICY or info.get("formal_eligible") is not False
            or info.get("original_run") != m.get("original_run")
            or info.get("original_commit") != m.get("original_commit")
            or info.get("implementation_commit") != m.get("code_commit")):
        raise ValueError("provisional provenance mismatch")
    parts = info["parts"]
    if parts != [f"early03-part-{i:03d}" for i in range(len(parts))]:
        raise ValueError("part ordering")
    groups = []
    for key in parts:
        groups.extend(_unpack(artifact(storage,m,key,ref,"groups.json.zlib")))
    if digest(canonical(groups)) != info["groups_sha256"] or len(groups)//2 != info["eligible_pairs"]:
        raise ValueError("provisional dataset digest mismatch")
    validate_groups(groups)
    # Formal fixed loader returns tuples; keep identical shape for downstream.
    return [(pid, split, rows) for pid, split, rows in groups], digest(raw)


def install_adapter(gpu, cpu, integration):
    """Narrow opt-in adapter. Formal source and label validation unchanged."""
    if getattr(gpu, "_early03_policy", None) == POLICY:
        return
    original_source = gpu.load_source
    original_labels = cpu.labels
    original_run = cpu.run
    original_evaluate = cpu.evaluate
    original_prepare = gpu.prepare_production
    def source(storage, run, ref, mode, *, verify_csv=False):
        if not run.startswith("v0100-early03-"):
            return original_source(storage, run, ref, mode, verify_csv=verify_csv)
        if mode != "explore":
            raise RuntimeError("暫定03入力は独立確認に使用できません")
        return load_handoff(storage,run,ref)
    def labels(rows, split):
        if any(r.get("early03_policy") == POLICY for r in rows):
            import numpy as np
            validate_labels(rows, split)
            return np.array([int(r["label"]=="X") for r in rows]), np.array([r["style"] for r in rows])
        return original_labels(rows,split)
    def prepare(storage, mode, code_commit, config_sha256, **kwargs):
        cp, groups, source_record = original_prepare(storage, mode, code_commit, config_sha256, **kwargs)
        if source_record["source_run"].startswith("v0100-early03-"):
            cp.manifest.update(provisional=True, formal_eligible=False, early03_policy=POLICY)
        return cp, groups, source_record
    def evaluate(a, rows, p, split, emit=lambda n:None):
        if not any(r.get("early03_policy") == POLICY for r in rows):
            return original_evaluate(a, rows, p, split, emit)
        import numpy as np
        from scipy.stats import rankdata
        from sklearn.metrics import roc_auc_score
        y, styles = labels(rows, split)
        scores = cpu.score(a, p)
        if scores.ndim != 1 or not np.isfinite(scores).all():
            raise ValueError("invalid provisional scores")
        ranks = np.rint(2 * rankdata(scores, method="average")).astype(np.int64)
        observed = int(ranks[y == 1].sum())
        k = int(y.sum())
        m = len(y) - k
        groups = [np.flatnonzero(styles == s) for s in STYLES if np.any(styles == s)]
        if (sum(map(len, groups)) != len(y) or
                any(len(g) % 2 or y[g].sum() != len(g)//2 for g in groups)):
            raise ValueError("unbalanced provisional permutation")
        rng = np.random.default_rng(42)
        exceed = 0
        for start in range(0, cpu.N, 512):
            b = min(512, cpu.N-start)
            sums = np.zeros(b, dtype=np.int64)
            for g in groups:
                chosen = np.argsort(rng.random((b,len(g))),axis=1)[:,:len(g)//2]
                sums += ranks[g][chosen].sum(axis=1)
            exceed += int(np.count_nonzero(sums >= observed))
            emit(start+b)
        auc = float((observed-k*(k+1))/(2*k*m))
        if abs(auc-roc_auc_score(y,scores)) > 1e-12:
            raise ValueError("provisional AUC mismatch")
        pval = (1+exceed)/(cpu.N+1)
        return dict(auc=auc,p_uncorrected=pval,permutation_exceedances=exceed,
                    permutations=cpu.N,threshold_pass=bool(auc>=.8 and pval<=.05),
                    provisional=True,represented_styles=[s for s in STYLES if np.any(styles==s)]), dict(
                    ids=np.array([r["id"] for r in rows]), labels=y,scores=scores)
    def run(cp, inputs, mode, emit=lambda d:None, *, frozen=None, input_snapshot=None):
        provisional = any(r.get("early03_policy")==POLICY
                          for blocks in inputs.values() for rows,_,_ in blocks.values() for r in rows)
        if provisional:
            if mode!="explore" or frozen is not None:
                raise ValueError("provisional confirmation prohibited")
            for blocks in inputs.values():
                for split,(rows,_,_) in blocks.items():
                    validate_labels(rows,split)
            input_snapshot = dict(input_snapshot or {}, provisional=True,
                                  formal_eligible=False, early03_policy=POLICY)
            cp.manifest.update(provisional=True, formal_eligible=False, early03_policy=POLICY)
        return original_run(cp,inputs,mode,emit,frozen=frozen,input_snapshot=input_snapshot)
    gpu.load_source = source
    gpu.prepare_production = prepare
    cpu.labels = labels
    cpu.evaluate = evaluate
    cpu.run = run
    gpu._early03_policy = POLICY
