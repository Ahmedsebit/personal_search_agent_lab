#!/usr/bin/env python3
"""Re-time E004 control and treatment on an idle machine (see PLAN.md in this folder).

Run from the repository root:
    python experiments/e004-retime/retime_e004.py
Options:
    --smoke        run even if the machine is busy, and mark every output as a smoke test
    --threshold    idle threshold in percent CPU (default 10; changing it voids the run)
Needs: the package installed (pip install -e .) and psutil (pip install psutil).
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
EVID = ROOT / "evidence" / "run-20261127-115610"
FROZEN_THRESHOLD = 10.0


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def cpu_sample(seconds: float = 10.0) -> dict:
    import psutil

    for p in psutil.process_iter():
        try:
            p.cpu_percent(None)
        except Exception:
            pass
    total = psutil.cpu_percent(interval=seconds)
    top = []
    for p in psutil.process_iter(["name"]):
        try:
            top.append((p.cpu_percent(None), p.info["name"]))
        except Exception:
            pass
    top.sort(reverse=True)
    return {
        "utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "cpu_percent": total,
        "top_processes": [{"cpu": round(c, 1), "name": n} for c, n in top[:5]],
    }


def run(cmd: list[str], log: Path) -> None:
    with log.open("w", encoding="utf-8") as fh:
        r = subprocess.run(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT, env={**os.environ, "PYTHONPATH": str(ROOT)})
    if r.returncode != 0:
        sys.exit(f"command failed ({r.returncode}); see {log}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--threshold", type=float, default=FROZEN_THRESHOLD)
    a = ap.parse_args()
    try:
        import psutil  # noqa: F401
    except ImportError:
        sys.exit("psutil is required: pip install psutil")

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")
    out = ROOT / "evidence" / f"run-{stamp}-e004-retime{'-SMOKE' if a.smoke else ''}"
    (out / "inputs").mkdir(parents=True)
    (out / "logs").mkdir()

    # 1. Frozen inputs, checked against the original manifest.
    manifest = json.loads((EVID / "manifest.json").read_text(encoding="utf-8"))["inputs_sha256"]
    want = {k.replace("\\", "/"): v for k, v in manifest.items()}
    inputs = {
        "emails": (EVID / "input_snapshot/datasets/synthetic/emails.jsonl", want["datasets/synthetic/emails.jsonl"]),
        "qrels": (EVID / "input_snapshot/datasets/benchmarks/judgments.jsonl", want["datasets/benchmarks/judgments.jsonl"]),
        "annotations": (ROOT / "docs/experiments/e003/e003-query-annotations.csv", want["docs/experiments/e003/e003-query-annotations.csv"]),
    }
    checked = {}
    for name, (path, expected) in inputs.items():
        got = sha(path)
        if got != expected:
            sys.exit(f"{path} does not match the frozen hash; refusing to run.")
        dst = out / "inputs" / path.name
        shutil.copyfile(path, dst)
        checked[name] = {"file": path.name, "sha256": got}

    # 2. Configs: the original E004 configuration with local paths.
    shared = yaml.safe_load((EVID / "configs/shared_e004.yaml").read_text(encoding="utf-8"))
    shared["data"]["emails"] = str(out / "inputs/emails.jsonl")
    shared["frozen_control"] = str(EVID / "configs/frozen_before_e004.yaml")
    shared["cache_dir"] = str(out / "cache")
    shared["benchmarks"] = {"v1": {"annotations": str(out / "inputs/e003-query-annotations.csv"), "qrels": str(out / "inputs/judgments.jsonl")}}
    (out / "shared_e004.yaml").write_text(yaml.safe_dump(shared, sort_keys=False), encoding="utf-8")
    cfg = yaml.safe_load((EVID / "configs/010_e004_synonyms.yaml").read_text(encoding="utf-8"))
    cfg["shared"] = str(out / "shared_e004.yaml")
    cfg["output_dir"] = str(out / "runs")
    cfg["arms"] = {"treatment": cfg["arms"]["treatment"]}
    (out / "010_e004_synonyms.yaml").write_text(yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")

    # 3. Control then treatment, back to back, with idle samples around each.
    idle = {"threshold_percent": a.threshold, "threshold_is_frozen_value": a.threshold == FROZEN_THRESHOLD, "smoke": a.smoke, "samples": []}
    for arm in ("control", "treatment"):
        idle["samples"].append({"when": f"before {arm}", **cpu_sample()})
        run([sys.executable, "scripts/run_pipeline.py", "--config", str(out / "010_e004_synonyms.yaml"), "--arm", arm, "--benchmark", "v1"], out / "logs" / f"{arm}.log")
        idle["samples"].append({"when": f"after {arm}", **cpu_sample()})
    idle["idle_established"] = idle["threshold_is_frozen_value"] and all(s["cpu_percent"] <= a.threshold for s in idle["samples"])
    (out / "idle_log.json").write_text(json.dumps(idle, indent=1), encoding="utf-8")

    # 4. Rankings must reproduce the original run exactly.
    repro = {}
    for arm in ("control", "treatment"):
        new = {r["query_id"]: r["ranked"] for r in json.loads((out / f"runs/v1/{arm}.json").read_text(encoding="utf-8"))["per_query"]}
        old = {r["query_id"]: r["ranked"] for r in json.loads((EVID / f"runs/e004/v1/{arm}.json").read_text(encoding="utf-8"))["per_query"]}
        repro[arm] = {"queries": len(old), "rankings_identical": new == old}
    reproduced = all(v["rankings_identical"] for v in repro.values())

    # 5. Gates, evaluated by the unchanged engine on the new runs.
    gates = yaml.safe_load((EVID / "configs/e004-gates.yaml").read_text(encoding="utf-8"))
    v1 = gates["evaluations"]["v1"]
    v1["annotations"] = str(out / "inputs/e003-query-annotations.csv")
    v1["runs"] = {"control": str(out / "runs/v1/control.json"), "treatment": str(out / "runs/v1/treatment.json")}
    gates["evaluations"] = {"v1": v1}
    (out / "e004-gates.yaml").write_text(yaml.safe_dump(gates, sort_keys=False), encoding="utf-8")
    run([sys.executable, "scripts/evaluate_prereg.py", "--prereg", str(out / "e004-gates.yaml"), "--out", str(out / "results")], out / "logs" / "gates.log")

    report = json.loads(next((out / "results").glob("*-results.json")).read_text(encoding="utf-8"))
    v1_gates = report["benchmarks"]["v1"]
    v1_gates = v1_gates.get("gates", v1_gates)
    c1 = v1_gates.get("C-1") if isinstance(v1_gates, dict) else next((g for g in v1_gates if g.get("id") == "C-1"), None)
    quality_pass = all(g.get("passed") for k, g in v1_gates.items() if k != "C-1" and not g.get("informational"))
    c1_pass = bool(c1) and str(c1.get("status", "")).upper().startswith("PASS")

    if a.smoke:
        outcome = "SMOKE_TEST_NOT_EVIDENCE"
    elif not idle["idle_established"]:
        outcome = "IDLE_NOT_ESTABLISHED"
    elif not reproduced or not quality_pass:
        outcome = "INVALID_RETIME"
    elif not c1_pass:
        outcome = "HOLD_COST"
    else:
        outcome = "COST_VERIFIED"
    summary = {
        "outcome": outcome,
        "idle_established": idle["idle_established"],
        "rankings_reproduced": repro,
        "quality_gates_all_pass": quality_pass,
        "c1": c1,
        "inputs": checked,
        "note": "A verified cost does not change the frozen control; see PLAN.md, 'Adoption is a separate decision'.",
    }
    (out / "retime_summary.json").write_text(json.dumps(summary, indent=1, default=str), encoding="utf-8")
    print(json.dumps({"out": str(out), "outcome": outcome, "idle": [round(s["cpu_percent"], 1) for s in idle["samples"]], "reproduced": reproduced, "c1": c1}, indent=1, default=str))


if __name__ == "__main__":
    main()
