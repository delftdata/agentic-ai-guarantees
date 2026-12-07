"""Unified experiment runner for topo-lab.

Reads a JSON config (default: topo-lab/scripts/run_config.json) specifying:
  - cells: list of [graph_filename, agent_model]
  - reps: list of repetition tags (e.g. ["rep1", ..., "rep5"] or [""])
  - max_workers: parallel worker count

Skips any run whose trace.json already exists. Usage:
  python topo-lab/scripts/run_experiments.py [--config path/to/config.json]
"""

import argparse
import json
import os
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PYTHON = ROOT / "agentic-ai-guarantees" / "bin" / "python3"
EXECUTE_SCRIPT = ROOT / "topo-lab" / "scripts" / "execute_graph.py"
DEFAULT_CONFIG = Path(__file__).resolve().parent / "run_config.json"


def load_env():
    env = os.environ.copy()
    key = env.get("ANTHROPIC_API_KEY", "")
    if not key or key.startswith("your_"):
        setup_file = ROOT / "setup_keys.sh"
        if setup_file.exists():
            for line in setup_file.read_text(encoding="utf-8").splitlines():
                if line.startswith("export ANTHROPIC_API_KEY="):
                    env["ANTHROPIC_API_KEY"] = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
    return env


def has_credit_error(trace_path: Path) -> bool:
    try:
        t = json.loads(trace_path.read_text(encoding="utf-8"))
        return any(
            n.get("error") and "credit balance is too low" in n["error"]
            for n in t.get("nodes", [])
        )
    except Exception:
        return False


def run_one(idx: int, total: int, graph_path: Path, agent: str, rep: str, out_dir: Path, env: dict):
    print(f"[{idx}/{total}] START {out_dir.name}", flush=True)
    cmd = [str(PYTHON), str(EXECUTE_SCRIPT), str(graph_path), "--agent", agent]
    if rep:
        cmd += ["--tag", rep]
    res = subprocess.run(cmd, env=env, capture_output=True, text=True)
    trace_path = out_dir / "trace.json"
    if trace_path.exists() and has_credit_error(trace_path):
        shutil.rmtree(out_dir, ignore_errors=True)
        print(f"[{idx}/{total}] CREDIT_ERR {out_dir.name} (removed incomplete dir)", flush=True)
        return out_dir.name, 2
    if res.returncode != 0:
        print(f"[{idx}/{total}] FAIL {out_dir.name} (rc={res.returncode}): {res.stderr[-400:]}", flush=True)
    else:
        last_line = res.stdout.strip().splitlines()[-1] if res.stdout.strip() else "ok"
        print(f"[{idx}/{total}] DONE {last_line}", flush=True)
    return out_dir.name, res.returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    args = ap.parse_args()

    cfg = json.loads(args.config.read_text(encoding="utf-8"))
    reps = cfg.get("reps", [""])
    max_workers = int(cfg.get("max_workers", 4))
    env = load_env()

    jobs = []
    for graph_file, agent in cfg["cells"]:
        task = graph_file.split(".")[0]
        graph_path = ROOT / "topo-lab" / "graphs" / task / "rendered" / graph_file
        for rep in reps:
            suffix = f"--{rep}" if rep else ""
            out_dir = ROOT / "topo-lab" / "runs" / task / f"{graph_path.stem}--agent-{agent}{suffix}"
            if (out_dir / "trace.json").exists():
                print(f"SKIP existing {out_dir.name}", flush=True)
                continue
            jobs.append((graph_path, agent, rep, out_dir))

    total = len(jobs)
    if total == 0:
        print("All configured runs already exist.", flush=True)
        return

    print(f"Launching {total} runs with max_workers={max_workers}...", flush=True)
    failures = []
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futs = [
            ex.submit(run_one, i + 1, total, gp, ag, rep, od, env)
            for i, (gp, ag, rep, od) in enumerate(jobs)
        ]
        for fut in as_completed(futs):
            nm, rc = fut.result()
            if rc != 0:
                failures.append((nm, rc))

    print(f"\nFinished {total} runs. Failures: {len(failures)} {failures}", flush=True)


if __name__ == "__main__":
    main()
