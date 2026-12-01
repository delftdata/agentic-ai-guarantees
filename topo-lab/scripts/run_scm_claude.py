"""Run rep2..rep5 for Task 5 (scm__order-fulfillment) with Claude Haiku and Opus."""

import os
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PYTHON = ROOT / "agentic-ai-guarantees" / "bin" / "python3"
EXECUTE_SCRIPT = ROOT / "topo-lab" / "scripts" / "execute_graph.py"

GRAPHS = [
    ("scm__order-fulfillment.probe.sequential.json", "sequential"),
    ("scm__order-fulfillment.probe.parallel.json", "parallel"),
    ("scm__order-fulfillment.probe.overparallel.json", "overparallel"),
    ("scm__order-fulfillment.probeordered.parallel.json", "probeordered"),
]

AGENTS = ["haiku", "opus"]
REPS = ["rep2", "rep3", "rep4", "rep5"]

env = os.environ.copy()
if "ANTHROPIC_API_KEY" not in env or not env["ANTHROPIC_API_KEY"] or env["ANTHROPIC_API_KEY"].startswith("your_"):
    setup_file = ROOT / "setup_keys.sh"
    if setup_file.exists():
        for line in setup_file.read_text().splitlines():
            if line.startswith("export ANTHROPIC_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
                env["ANTHROPIC_API_KEY"] = key

for agent in AGENTS:
    for graph_file, label in GRAPHS:
        graph_path = ROOT / "topo-lab" / "graphs" / "scm__order-fulfillment" / "rendered" / graph_file
        for rep in REPS:
            print(f"\n=== [{agent}] {label} ({rep}) ===", flush=True)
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
                print(f"Error running {agent} {label} {rep}: returncode {res.returncode}", flush=True)
            time.sleep(1)

print("\nAll Claude repetitions finished.", flush=True)
