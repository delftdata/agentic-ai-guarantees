"""Run 2 additional repetitions (rep2, rep3) for the 17 remaining cells in Tasks 1 & 2."""

import os
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PYTHON = ROOT / "agentic-ai-guarantees" / "bin" / "python3"
EXECUTE_SCRIPT = ROOT / "topo-lab" / "scripts" / "execute_graph.py"

CELLS = [
    # Task 1: django-11099 (8 remaining cells; haiku/haiku/overparallel already has 10 reps)
    ("django__django-11099.haiku.sequential.json", "haiku"),
    ("django__django-11099.haiku.parallel.json", "haiku"),
    ("django__django-11099.haiku.sequential.json", "opus"),
    ("django__django-11099.haiku.parallel.json", "opus"),
    ("django__django-11099.haiku.overparallel.json", "opus"),
    ("django__django-11099.opus.sequential.json", "haiku"),
    ("django__django-11099.opus.parallel.json", "haiku"),
    ("django__django-11099.opus.overparallel.json", "haiku"),
    # Task 2: sympy-18087 (all 9 cells)
    ("sympy__sympy-18087.haiku.sequential.json", "haiku"),
    ("sympy__sympy-18087.haiku.parallel.json", "haiku"),
    ("sympy__sympy-18087.haiku.overparallel.json", "haiku"),
    ("sympy__sympy-18087.haiku.sequential.json", "opus"),
    ("sympy__sympy-18087.haiku.parallel.json", "opus"),
    ("sympy__sympy-18087.haiku.overparallel.json", "opus"),
    ("sympy__sympy-18087.opus.sequential.json", "haiku"),
    ("sympy__sympy-18087.opus.parallel.json", "haiku"),
    ("sympy__sympy-18087.opus.overparallel.json", "haiku"),
]

REPS = ["rep4", "rep5"]

env = os.environ.copy()
if "ANTHROPIC_API_KEY" not in env or not env["ANTHROPIC_API_KEY"] or env["ANTHROPIC_API_KEY"].startswith("your_"):
    setup_file = ROOT / "setup_keys.sh"
    if setup_file.exists():
        for line in setup_file.read_text().splitlines():
            if line.startswith("export ANTHROPIC_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
                env["ANTHROPIC_API_KEY"] = key

total = len(CELLS) * len(REPS)
idx = 0
for graph_file, agent in CELLS:
    task = graph_file.split(".")[0]
    graph_path = ROOT / "topo-lab" / "graphs" / task / "rendered" / graph_file
    for rep in REPS:
        idx += 1
        out_dir = ROOT / "topo-lab" / "runs" / task / f"{graph_path.stem}--agent-{agent}--{rep}"
        if (out_dir / "trace.json").exists():
            print(f"[{idx}/{total}] SKIP existing {out_dir.name}", flush=True)
            continue
        print(f"\n=== [{idx}/{total}] {graph_file} | agent={agent} | {rep} ===", flush=True)
        cmd = [
            str(PYTHON),
            str(EXECUTE_SCRIPT),
            str(graph_path),
            "--agent",
            agent,
            "--tag",
            rep,
        ]
        res = subprocess.run(cmd, env=env)
        if res.returncode != 0:
            print(f"Error running {graph_file} {agent} {rep}: returncode {res.returncode}", flush=True)
        time.sleep(1)

print("\nAll 34 bracket repetitions finished.", flush=True)
