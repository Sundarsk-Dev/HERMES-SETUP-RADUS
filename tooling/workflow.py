"""Run authorized read and check commands with dependency and resource ordering."""

from __future__ import annotations

import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time


def write_json(path, value):
    """Replace a report atomically; do not truncate an earlier successful report."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                     delete=False) as handle:
        json.dump(value, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
        temporary = Path(handle.name)
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def inside(root, path):
    resolved = Path(path).resolve()
    if not resolved.is_relative_to(Path(root).resolve()):
        raise ValueError(f"Path escapes the declared root: {path}")
    return resolved


def validate_plan(plan):
    root = Path(plan["root"]).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Batch root must be a directory")
    jobs = plan.get("jobs")
    if not isinstance(jobs, list) or not 1 <= len(jobs) <= 64:
        raise ValueError("A batch must contain between 1 and 64 jobs")
    by_id = {}
    for original in jobs:
        job = dict(original)
        name = job.get("id")
        if not isinstance(name, str) or not name or name in by_id:
            raise ValueError("Job IDs must be nonempty unique strings")
        argv = job.get("argv")
        if not isinstance(argv, list) or not argv or not all(isinstance(x, str) for x in argv):
            raise ValueError(f"{name}: argv must be a nonempty list of strings")
        if job.get("kind") not in ["read", "check"] or job.get("parallel_safe") is not True:
            raise ValueError(f"{name}: only explicitly parallel-safe reads/checks are supported")
        cwd = Path(job.get("cwd", str(root)))
        if not cwd.is_absolute():
            cwd = root / cwd
        job["cwd"] = str(inside(root, cwd))
        if not Path(job["cwd"]).is_dir():
            raise ValueError(f"{name}: cwd is not a directory")
        deps = job.get("after", [])
        resources = job.get("resources", [])
        if not isinstance(deps, list) or not all(isinstance(x, str) for x in deps):
            raise ValueError(f"{name}: after must contain job IDs")
        if not isinstance(resources, list) or not all(isinstance(x, str) for x in resources):
            raise ValueError(f"{name}: resources must contain strings")
        timeout = job.get("timeout_seconds", 60)
        if not isinstance(timeout, (int, float)) or not 0 < timeout <= 3600:
            raise ValueError(f"{name}: invalid timeout")
        job["after"] = deps
        by_id[name] = job
    complete = set()
    while len(complete) < len(by_id):
        ready = {name for name, j in by_id.items() if name not in complete and
                 set(j["after"]).issubset(complete)}
        if not ready:
            raise ValueError("Unknown dependency or dependency cycle; no command was executed")
        complete.update(ready)
    return by_id


def execute_job(job):
    started = time.perf_counter()
    # Temporary files bound memory even when a tool produces substantial output.
    # Full output is retained in the report; conversation summaries are bounded.
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        try:
            process = subprocess.Popen(job["argv"], cwd=job["cwd"], stdin=subprocess.DEVNULL,
                                       stdout=out, stderr=err, shell=False,
                                       creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
            try:
                code = process.wait(timeout=job.get("timeout_seconds", 60))
                status = "passed" if code == 0 else "failed"
            except subprocess.TimeoutExpired:
                if os.name == "nt":
                    subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                   creationflags=subprocess.CREATE_NO_WINDOW)
                else:
                    process.kill()
                process.wait(timeout=5)
                code, status = process.returncode, "timeout"
        except OSError as exc:
            code, status = None, "failed"
            err.write(str(exc).encode("utf-8"))
        out.seek(0)
        err.seek(0)
        stdout = out.read().decode("utf-8", errors="replace")
        stderr = err.read().decode("utf-8", errors="replace")
    return {"status": status, "exit_code": code, "seconds": round(time.perf_counter()-started, 4),
            "stdout": stdout, "stderr": stderr}


def run_batch(plan, workers=4):
    if not 1 <= workers <= 4:
        raise ValueError("workers must be between 1 and 4")
    jobs = validate_plan(plan)
    results, running = {}, {}
    pending = set(jobs)
    began = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        while pending or running:
            progress = False
            held = {r for name in running.values() for r in jobs[name].get("resources", [])}
            for name in jobs:
                if name not in pending:
                    continue
                deps = jobs[name]["after"]
                if any(d in results and results[d]["status"] != "passed" for d in deps):
                    results[name] = {"status": "blocked", "after": deps}
                    pending.remove(name)
                    progress = True
                elif (all(d in results for d in deps) and len(running) < workers and
                      not held.intersection(jobs[name].get("resources", []))):
                    running[pool.submit(execute_job, jobs[name])] = name
                    held.update(jobs[name].get("resources", []))
                    pending.remove(name)
                    progress = True
            if running:
                finished, _ = wait(running, return_when=FIRST_COMPLETED)
                for future in finished:
                    name = running.pop(future)
                    try:
                        results[name] = future.result()
                    except Exception as exc:
                        results[name] = {"status": "failed", "error": str(exc)}
            elif pending and not progress:
                raise RuntimeError("Scheduler stalled")
    return {"version": 1, "root": str(Path(plan["root"]).resolve()), "workers": workers,
            "wall_seconds": round(time.perf_counter()-began, 4),
            "job_seconds": round(sum(x.get("seconds", 0) for x in results.values()), 4),
            "passed": all(r["status"] == "passed" for r in results.values()),
            "jobs": {name: results[name] for name in jobs}, "plan": plan,
            "token_usage": None, "token_note": "Timing and UTF-8 bytes are measured; model tokens are not."}


def bounded(text, limit):
    raw = text.encode("utf-8")
    if len(raw) <= limit:
        return text
    first, last = limit // 2, limit - limit // 2
    return (raw[:first].decode("utf-8", errors="ignore") +
            f"\n[clipped {len(raw)-limit} bytes; full output is in the report]\n" +
            raw[-last:].decode("utf-8", errors="ignore"))


def batch_summary(report, limit=8192):
    summary = {k: v for k, v in report.items() if k not in ["jobs", "plan"]}
    streams = sum(bool(result.get(stream)) for result in report["jobs"].values()
                  for stream in ["stdout", "stderr"])
    stream_limit = max(1, limit // max(1, streams))
    summary["excerpt_budget_bytes"] = limit
    summary["jobs"] = {}
    for name, result in report["jobs"].items():
        item = {k: v for k, v in result.items() if k not in ["stdout", "stderr"]}
        for stream in ["stdout", "stderr"]:
            if stream in result:
                item[stream+"_bytes"] = len(result[stream].encode("utf-8"))
                item[stream] = bounded(result[stream], stream_limit)
        summary["jobs"][name] = item
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="command", required=True)
    batch = subcommands.add_parser("batch", help="Run an authorized read/check graph")
    batch.add_argument("plan", type=Path)
    batch.add_argument("--workers", type=int, default=4)
    batch.add_argument("--report", type=Path, required=True)
    batch.add_argument("--summary-bytes", type=int, default=8192,
                       help="Shared output excerpt budget. The report retains full output.")
    args = parser.parse_args()
    try:
        if not 128 <= args.summary_bytes <= 65536:
            raise ValueError("summary-bytes must be between 128 and 65536")
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"))
        result = run_batch(plan, args.workers)
        write_json(args.report, result)
        summary = batch_summary(result, args.summary_bytes)
        summary["report"] = str(args.report.resolve())
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0 if result["passed"] else 1
    except (ValueError, KeyError, OSError) as exc:
        print(json.dumps({"error": str(exc)}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
