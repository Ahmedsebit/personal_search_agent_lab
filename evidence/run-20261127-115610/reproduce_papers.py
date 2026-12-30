from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import yaml

ROOT = Path(r"<LAB>")
PAPERS = Path(r"<PAPERS>")
OUT = PAPERS / "updated" / "artifacts" / "run-20261127-115610"
PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"
MODEL_PYTHON = Path(r"<MINI_ENV>\.venv\Scripts\python.exe")
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, obj: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


def config_copy(source: Path, name: str, **updates: object) -> Path:
    obj = yaml.safe_load(source.read_text(encoding="utf-8"))
    obj.update(updates)
    path = OUT / "configs" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(obj, sort_keys=False), encoding="utf-8")
    return path


def command(
    label: str,
    script: str,
    *args: object,
    model: bool = False,
    allowed_codes: tuple[int, ...] = (0,),
) -> int:
    env = dict(
        os.environ,
        PYTHONPATH=str(ROOT),
        PYTHONUTF8="1",
        PYTHONIOENCODING="utf-8",
        OMP_NUM_THREADS="2",
        HF_HUB_DISABLE_PROGRESS_BARS="1",
        HF_HOME=r"<MINI_ENV>\.model_cache",
    )
    env.pop("E003_SMOKE", None)
    cmd = [str(MODEL_PYTHON if model else PYTHON), script, *map(str, args)]
    start = datetime.now(UTC)
    print(f"START {label}", flush=True)
    log = OUT / "logs" / f"{label}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("w", encoding="utf-8") as handle:
        result = subprocess.run(
            cmd,
            cwd=ROOT,
            env=env,
            stdout=handle,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
        )
    entry = {
        "label": label,
        "command": cmd,
        "cwd": str(ROOT),
        "started_utc": start.isoformat(),
        "ended_utc": datetime.now(UTC).isoformat(),
        "exit_code": result.returncode,
        "log": str(log.relative_to(OUT)),
    }
    with (OUT / "commands.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")
    print(f"END {label}: exit {result.returncode}", flush=True)
    if result.returncode not in allowed_codes:
        print(log.read_text(encoding="utf-8")[-10000:], flush=True)
        raise RuntimeError(f"{label} failed; see {log}")
    return result.returncode


def inventory() -> None:
    if OUT.exists():
        raise FileExistsError(f"Refusing to overwrite an existing research run: {OUT}")
    OUT.mkdir(parents=True)
    original_hashes = {}
    for path in sorted(PAPERS.glob("*.docx")):
        original_hashes[path.name] = digest(path)
        with ZipFile(path) as archive:
            xml = ET.fromstring(archive.read("word/document.xml"))
        paragraphs = [
            "".join(t.text or "" for t in p.findall(".//w:t", NS))
            for p in xml.findall(".//w:p", NS)
        ]
        paragraphs = [p for p in paragraphs if p.strip()]
        text_path = OUT / "source_text" / (path.stem + ".txt")
        text_path.parent.mkdir(exist_ok=True)
        text_path.write_text(
            "\n".join(f"[{i}] {text}" for i, text in enumerate(paragraphs)),
            encoding="utf-8",
        )
    write_json(OUT / "original_paper_hashes.json", original_hashes)
    inputs = [
        ROOT / "datasets" / "synthetic" / "emails.jsonl",
        ROOT / "datasets" / "benchmarks" / "queries.jsonl",
        ROOT / "datasets" / "benchmarks" / "judgments.jsonl",
        ROOT / "docs" / "experiments" / "e003" / "e003-query-annotations.csv",
        ROOT / "experiments" / "frozen" / "frozen_control.yaml",
        *sorted((ROOT / "experiments" / "configs").glob("*.yaml")),
        *sorted((ROOT / "docs" / "experiments").rglob("*gates.yaml")),
        ROOT / "docs" / "experiments" / "u1-u3-amendment-preregistration.md",
    ]
    for path in inputs:
        target = OUT / "input_snapshot" / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    for path in sorted((ROOT / "experiments" / "results").glob("*")):
        if path.is_file():
            target = OUT / "historical_results" / path.name
            target.parent.mkdir(exist_ok=True)
            shutil.copy2(path, target)
    write_json(
        OUT / "manifest.json",
        {
            "started_utc": datetime.now(UTC).isoformat(),
            "git_revision": subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
            ).strip(),
            "inputs_sha256": {str(p.relative_to(ROOT)): digest(p) for p in inputs},
            "policy": {
                "synthetic_dataset_only": True,
                "regenerate_v1": False,
                "human_labels": "Not supplied; never impute or generate human judgments.",
                "cost": (
                    "Shared machine; timing is observational, not an idle-machine cost replication."
                ),
                "adoption": (
                    "Preserve repository control; record decisions in isolated run snapshot."
                ),
                "model_runs": "Real local models only; no fixture/mock research results.",
            },
        },
    )
    for name, python in (("lexical", PYTHON), ("models", MODEL_PYTHON)):
        code = (
            "import importlib.metadata as m,json,sys; print(json.dumps("
            "{'python':sys.version,'packages':{d.metadata['Name']:d.version "
            "for d in m.distributions()}},indent=2))"
        )
        result = subprocess.check_output([str(python), "-c", code], encoding="utf-8")
        (OUT / f"environment_{name}.json").write_text(result, encoding="utf-8")


def lexical() -> None:
    reports = OUT / "lexical"
    (OUT / "configs").mkdir(exist_ok=True)
    for filename in (
        "001_bm25.yaml",
        "005_query_normalized_bm25.yaml",
        "006_context_aware_query_normalized_bm25.yaml",
    ):
        source = ROOT / "experiments" / "configs" / filename
        obj = yaml.safe_load(source.read_text(encoding="utf-8"))
        obj["report"]["output_dir"] = str(reports)
        path = OUT / "configs" / filename
        path.write_text(yaml.safe_dump(obj, sort_keys=False), encoding="utf-8")
        command(f"lexical-{filename[:3]}", "scripts\\run_experiment.py", "--config", path)
    parity = {}
    for path in reports.glob("*.json"):
        historical = OUT / "historical_results" / path.name
        old, new = json.loads(historical.read_text()), json.loads(path.read_text())
        old_queries = {q["query_id"]: q for q in old["per_query"]}
        ranking_equal = all(
            q["ranked_ids"] == old_queries[q["query_id"]]["ranked_ids"] for q in new["per_query"]
        ) and len(new["per_query"]) == len(old_queries)
        metric_deltas = {
            key: value - old["aggregate_metrics"][key]
            for key, value in new["aggregate_metrics"].items()
        }
        parity[path.stem] = {"identical_rankings": ranking_equal, "metric_deltas": metric_deltas}
    write_json(reports / "historical_parity.json", parity)
    if not all(
        p["identical_rankings"] and all(abs(x) < 1e-12 for x in p["metric_deltas"].values())
        for p in parity.values()
    ):
        raise RuntimeError(
            "Historical lexical reproduction differs; investigate before continuing."
        )
    command(
        "compare-e002",
        "scripts\\compare_experiments.py",
        "--control",
        reports / "e001-bm25-baseline.json",
        "--treatment",
        reports / "e002-query-normalized-bm25.json",
        "--output",
        reports / "e001-vs-e002-comparison.json",
    )
    command(
        "compare-e002b",
        "scripts\\compare_e002b.py",
        "--e002",
        reports / "e002-query-normalized-bm25.json",
        "--e002b",
        reports / "e002b-context-aware-bm25.json",
        "--output",
        reports / "e002b-vs-e002-comparison.json",
        "--diagnostic-query-id",
        "query-0056",
        "--diagnostic-query-id",
        "query-0186",
    )
    e003 = OUT / "runs" / "e003"
    e003.mkdir(parents=True, exist_ok=True)
    command(
        "e003-gate0",
        "scripts\\audit_e003_corpus.py",
        "--emails",
        ROOT / "datasets" / "synthetic" / "emails.jsonl",
        "--qrels",
        ROOT / "datasets" / "benchmarks" / "judgments.jsonl",
        "--annotations",
        ROOT / "docs" / "experiments" / "e003" / "e003-query-annotations.csv",
        "--out",
        e003 / "gate0-corpus-audit.json",
        allowed_codes=(0, 1),
    )
    control = config_copy(
        ROOT / "experiments" / "configs" / "000_e003_control.yaml",
        "000_e003_control.yaml",
        output_dir=str(e003),
    )
    command("e003-control", "scripts\\run_e003.py", "--config", control)
    print(f"Inspect Gate 0 eligibility before treatments: {e003}", flush=True)


def e003() -> None:
    runs = OUT / "runs" / "e003"
    audit = json.loads((runs / "gate0-corpus-audit.json").read_text(encoding="utf-8"))
    if not all(audit["gate0"].values()):
        raise RuntimeError("Not every E003 arm is eligible; do not run the full factorial.")
    for filename in ("007_e003_f.yaml", "008_e003_t.yaml", "009_e003_ft.yaml"):
        config = config_copy(
            ROOT / "experiments" / "configs" / filename, filename, output_dir=str(runs)
        )
        command(f"e003-{filename[:3]}", "scripts\\run_e003.py", "--config", config)
    command(
        "e003-comparison",
        "scripts\\compare_e003.py",
        "--runs",
        runs,
        "--out",
        OUT / "results" / "e003",
    )
    report = json.loads((OUT / "results" / "e003" / "e003-results.json").read_text())
    decision = report["decision"]
    frozen = yaml.safe_load((ROOT / "experiments" / "frozen" / "frozen_control.yaml").read_text())
    selected = "control"
    if decision.startswith("E003-FT becomes"):
        selected = "e003_ft"
    elif decision.startswith("Freeze E003-F as"):
        selected = "e003_f"
    elif decision.startswith("Freeze E003-T as"):
        selected = "e003_t"
    if selected != "control":
        frozen["current"].update(
            id="E003-" + selected.removeprefix("e003_").upper(), e003_arm=selected
        )
    frozen["history"].append(
        {
            "date": "2026-11-27",
            "id": frozen["current"]["id"],
            "decision": decision,
            "scope": "isolated paper reproduction; repository control unchanged",
        }
    )
    path = OUT / "configs" / "frozen_control.yaml"
    path.write_text(yaml.safe_dump(frozen, sort_keys=False), encoding="utf-8")
    print(decision, flush=True)


def benchmarks() -> None:
    for path in (ROOT / "docs" / "experiments").rglob("*prereg*"):
        if path.is_file():
            target = OUT / "input_snapshot" / path.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
    command(
        "build-pt",
        "scripts\\build_paraphrase_twins.py",
        "--qrels",
        ROOT / "datasets" / "benchmarks" / "judgments.jsonl",
        "--out",
        OUT / "benchmarks" / "pt",
    )
    command(
        "build-v2",
        "scripts\\build_benchmark_v2.py",
        "--emails",
        ROOT / "datasets" / "synthetic" / "emails.jsonl",
        "--out",
        OUT / "benchmarks" / "v2",
    )
    write_json(
        OUT / "input_snapshot_sha256.json",
        {
            str(p.relative_to(OUT / "input_snapshot")): digest(p)
            for p in (OUT / "input_snapshot").rglob("*")
            if p.is_file()
        },
    )
    patch = subprocess.check_output(["git", "--no-pager", "diff"], cwd=ROOT, encoding="utf-8")
    (OUT / "source_changes.patch").write_text(patch, encoding="utf-8")
    for path in (ROOT / "scripts" / "run_e009.py", ROOT / "tests" / "eval" / "test_e009.py"):
        target = OUT / "source_changes" / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)


def shared_for(experiment: str) -> Path:
    obj = yaml.safe_load(
        (ROOT / "experiments" / "configs" / "shared_data.yaml").read_text(encoding="utf-8")
    )
    frozen = OUT / "configs" / f"frozen_before_{experiment}.yaml"
    shutil.copy2(OUT / "configs" / "frozen_control.yaml", frozen)
    obj["frozen_control"] = str(frozen)
    obj["cache_dir"] = str(OUT / "model_cache")
    obj["data"]["emails"] = str(ROOT / obj["data"]["emails"])
    for key, spec in obj["benchmarks"].items():
        if key == "v1":
            spec["annotations"] = str(ROOT / spec["annotations"])
            spec["qrels"] = str(ROOT / spec["qrels"])
        else:
            stem = {"pt": "pt", "v2": "v2", "v3": "v3"}[key]
            spec["annotations"] = str(OUT / "benchmarks" / key / f"queries_{stem}.csv")
            spec["qrels"] = str(OUT / "benchmarks" / key / f"qrels_{stem}.jsonl")
            if Path(spec["annotations"]).exists():
                spec["annotations_sha256"] = digest(Path(spec["annotations"]))
    path = OUT / "configs" / f"shared_{experiment}.yaml"
    path.write_text(yaml.safe_dump(obj, sort_keys=False), encoding="utf-8")
    return path


PIPELINE_FILES = {
    "e004": "010_e004_synonyms.yaml",
    "e005": "011_e005_structure_ranges.yaml",
    "e006": "012_e006_dense.yaml",
    "e007": "013_e007_hybrid.yaml",
    "e008": "014_e008_rerank.yaml",
    "e009": "015_e009_answers.yaml",
}


def pipeline(
    experiment: str, shared: Path, benchmarks: tuple[str, ...], extra_arms: tuple[str, ...] = ()
) -> None:
    config = config_copy(
        ROOT / "experiments" / "configs" / PIPELINE_FILES[experiment],
        PIPELINE_FILES[experiment],
        shared=str(shared),
        output_dir=str(OUT / "runs" / experiment),
    )
    for bench in benchmarks:
        for arm in ("control", "treatment"):
            command(
                f"{experiment}-{bench}-{arm}",
                "scripts\\run_pipeline.py",
                "--config",
                config,
                "--arm",
                arm,
                "--benchmark",
                bench,
                model=experiment in ("e006", "e007", "e008"),
            )
    for arm in extra_arms:
        command(
            f"{experiment}-v1-{arm}",
            "scripts\\run_pipeline.py",
            "--config",
            config,
            "--arm",
            arm,
            "--benchmark",
            "v1",
            model=experiment in ("e006", "e007", "e008"),
        )


def evaluate_pipeline(experiment: str) -> None:
    source = ROOT / "docs" / "experiments" / experiment / f"{experiment}-gates.yaml"
    obj = yaml.safe_load(source.read_text(encoding="utf-8"))
    for bench, spec in obj["evaluations"].items():
        if bench == "v1":
            spec["annotations"] = str(ROOT / spec["annotations"])
        else:
            spec["annotations"] = str(OUT / "benchmarks" / bench / f"queries_{bench}.csv")
        spec["runs"] = {
            arm: str(OUT / "runs" / experiment / bench / Path(path).name)
            for arm, path in spec["runs"].items()
        }
        if spec.get("label_audit"):
            spec["label_audit"] = str(
                OUT / "benchmarks" / "v2" / "label_audit" / "label_audit.json"
            )
    config = OUT / "configs" / f"{experiment}-gates.yaml"
    config.write_text(yaml.safe_dump(obj, sort_keys=False), encoding="utf-8")
    command(
        f"{experiment}-gates",
        "scripts\\evaluate_prereg.py",
        "--prereg",
        config,
        "--out",
        OUT / "results" / experiment,
    )
    report = json.loads(
        (OUT / "results" / experiment / f"{experiment}-results.json").read_text(encoding="utf-8")
    )
    engine = report["verdict"]
    decision = "HOLD_COST_UNVERIFIED" if engine == "ADOPT_CANDIDATE" else engine
    write_json(
        OUT / "results" / experiment / "recorded_decision.json",
        {
            "engine_verdict": engine,
            "recorded_decision": decision,
            "component_verdicts": report["component_verdicts"],
            "control_changed": False,
            "cost_protocol": (
                "No guaranteed idle machine; observed timing cannot authorize adoption."
            ),
            "silver_protocol": (
                "E005 scenario gates remain audit-blocked. Optional v2 protection metrics for "
                "E007/E008 are unvalidated descriptive comparisons, not validated-label evidence."
            ),
        },
    )
    print(f"{experiment}: engine={engine}; recorded={decision}", flush=True)


def e004_e005() -> None:
    shared = shared_for("e004")
    for index in (1, 2):
        config = config_copy(
            ROOT / "experiments" / "configs" / PIPELINE_FILES["e004"],
            f"aa-{index}.yaml",
            shared=str(shared),
            output_dir=str(OUT / "runs" / f"aa{index}"),
        )
        command(f"aa-{index}", "scripts\\run_pipeline.py", "--config", config, "--arm", "control")
    pipeline("e004", shared, ("v1", "pt"), ("exploratory_forward_only", "exploratory_replace"))
    evaluate_pipeline("e004")
    shared = shared_for("e005")
    pipeline("e005", shared, ("v1", "v2"))
    command(
        "v2-label-sheet",
        "scripts\\make_label_sheet.py",
        "--annotations",
        OUT / "benchmarks" / "v2" / "queries_v2.csv",
        "--qrels",
        OUT / "benchmarks" / "v2" / "qrels_v2.jsonl",
        "--emails",
        ROOT / "datasets" / "synthetic" / "emails.jsonl",
        "--runs",
        OUT / "runs" / "e005" / "v2" / "control.json",
        OUT / "runs" / "e005" / "v2" / "treatment.json",
        "--out",
        OUT / "benchmarks" / "v2" / "label_audit",
    )
    command(
        "v2-empty-label-audit",
        "scripts\\label_agreement.py",
        "--dir",
        OUT / "benchmarks" / "v2" / "label_audit",
    )
    evaluate_pipeline("e005")


def model_stage(experiment: str) -> None:
    if experiment == "e007":
        prior = json.loads(
            (OUT / "results" / "e006" / "e006-results.json").read_text(encoding="utf-8")
        )["benchmarks"]["v1"]
        if not (prior["D-A"]["passed"] or prior["D-B"]["passed"]):
            write_json(
                OUT / "results" / "sequence_stop.json",
                {
                    "at": "E006",
                    "reason": "Neither D-A nor D-B passed; E007/E008 not run.",
                },
            )
            raise RuntimeError("The preregistered E006 continuation condition failed.")
    shared = shared_for(experiment)
    benches = ("v1", "pt") if experiment == "e006" else ("v1", "pt", "v2")
    extra = ("dense_only", "exploratory_k20") if experiment == "e007" else ()
    pipeline(experiment, shared, benches, extra)
    evaluate_pipeline(experiment)


def v3_e009() -> None:
    base = (
        "--emails",
        ROOT / "datasets" / "synthetic" / "emails.jsonl",
        "--v1-qrels",
        ROOT / "datasets" / "benchmarks" / "judgments.jsonl",
        "--v2-dir",
        OUT / "benchmarks" / "v2",
        "--out",
        OUT / "benchmarks" / "v3",
    )
    command("v3-draft", "scripts\\build_benchmark_v3.py", *base)
    command(
        "v3-label-sheet",
        "scripts\\make_label_sheet.py",
        "--annotations",
        OUT / "benchmarks" / "v3" / "queries_v3_draft.csv",
        "--qrels",
        OUT / "benchmarks" / "v3" / "qrels_v3_draft.jsonl",
        "--only-silver",
        "--exclude-scenarios",
        "recipient",
        "subject",
        "date_range",
        "--emails",
        ROOT / "datasets" / "synthetic" / "emails.jsonl",
        "--out",
        OUT / "benchmarks" / "v3" / "label_audit",
    )
    command(
        "v3-empty-label-audit",
        "scripts\\label_agreement.py",
        "--dir",
        OUT / "benchmarks" / "v3" / "label_audit",
    )
    command(
        "v3-finalize-gold-only",
        "scripts\\build_benchmark_v3.py",
        *base,
        "--finalize",
        "--label-audit",
        OUT / "benchmarks" / "v2" / "label_audit" / "label_audit.json",
        OUT / "benchmarks" / "v3" / "label_audit" / "label_audit.json",
    )
    shared = shared_for("e009")
    config = config_copy(
        ROOT / "experiments" / "configs" / PIPELINE_FILES["e009"],
        PIPELINE_FILES["e009"],
        shared=str(shared),
        output_dir=str(OUT / "runs" / "e009"),
    )
    command(
        "e009-v3-control",
        "scripts\\run_pipeline.py",
        "--config",
        config,
        "--arm",
        "control",
        "--benchmark",
        "v3",
    )
    prereg = config_copy(
        ROOT / "docs" / "experiments" / "e009" / "e009-gates.yaml",
        "e009-gates.yaml",
        retrieval_run=str(OUT / "runs" / "e009" / "{benchmark}" / "control.json"),
        human_sheet=str(OUT / "human_review" / "e009_answer_sheet.csv"),
    )
    command(
        "e009-v3-judges",
        "scripts\\run_e009.py",
        "--shared",
        shared,
        "--prereg",
        prereg,
        "--benchmark",
        "v3",
        "--out",
        OUT / "results" / "e009",
    )


def supplement() -> None:
    from packages.eval.e003_comparison import cohort_table
    from packages.search.data.e003_corpus import load_annotations

    annotations = load_annotations(
        ROOT / "docs" / "experiments" / "e003" / "e003-query-annotations.csv"
    )
    control = json.loads((OUT / "runs" / "e003" / "control.json").read_text(encoding="utf-8"))
    ctrl = {q["query_id"]: q for q in control["per_query"]}
    results = {}
    for name, filename, parameter, value in (
        ("lambda-015", "008_e003_t.yaml", "lambda", 0.15),
        ("lambda-050", "008_e003_t.yaml", "lambda", 0.50),
        ("field-without-routing", "007_e003_f.yaml", "routing", False),
    ):
        source = ROOT / "experiments" / "configs" / filename
        obj = yaml.safe_load(source.read_text(encoding="utf-8"))
        obj["params"][parameter] = value
        obj["gain_mode"] = control["gain_mode"]
        obj["output_dir"] = str(OUT / "runs" / "e003_exploratory" / name)
        path = OUT / "configs" / f"exploratory-{name}.yaml"
        path.write_text(yaml.safe_dump(obj, sort_keys=False), encoding="utf-8")
        command(f"e003-exploratory-{name}", "scripts\\run_e003.py", "--config", path)
        run_path = Path(obj["output_dir"]) / f"{obj['arm']}.json"
        run = json.loads(run_path.read_text(encoding="utf-8"))
        results[name] = {
            "exploratory": True,
            "parameter": parameter,
            "value": value,
            "cohorts": cohort_table(
                ctrl,
                {q["query_id"]: q for q in run["per_query"]},
                annotations,
                with_ci=("ndcg@10",),
            ),
        }
    write_json(OUT / "results" / "e003" / "exploratory.json", results)
    gold = load_annotations(OUT / "benchmarks" / "v3" / "queries_v3.csv")
    writer_sheet = OUT / "human_review" / "u1b_writer_template.csv"
    with writer_sheet.open("w", newline="", encoding="utf-8") as handle:
        fields = [
            "source_query_id",
            "query",
            "scenario",
            "variant_1",
            "variant_2",
            "variant_3",
            "variant_4",
            "writer_notes",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(
            {
                "source_query_id": q["source_query_id"],
                "query": q["query"],
                "scenario": q["scenario"],
            }
            for q in gold
        )
    patch = subprocess.check_output(["git", "--no-pager", "diff"], cwd=ROOT, encoding="utf-8")
    (OUT / "source_changes.patch").write_text(patch, encoding="utf-8")
    for source in (ROOT / "scripts" / "run_e009.py", ROOT / "tests" / "eval" / "test_e009.py"):
        shutil.copy2(source, OUT / "source_changes" / source.relative_to(ROOT))
    model_refs = {}
    for name in (
        "models--sentence-transformers--all-MiniLM-L6-v2",
        "models--cross-encoder--ms-marco-MiniLM-L-6-v2",
    ):
        base = Path(r"<MINI_ENV>\.model_cache\hub") / name
        ref = base / "refs" / "main"
        if not ref.is_file():
            raise FileNotFoundError(f"Cannot record the downloaded model revision: {ref}")
        revision = ref.read_text(encoding="utf-8").strip()
        model_refs[name] = {
            "revision": revision,
            "config_sha256": digest(base / "snapshots" / revision / "config.json"),
        }
    write_json(OUT / "model_revisions.json", model_refs)
    write_json(
        OUT / "artifact_hashes_before_document_update.json",
        {
            str(p.relative_to(OUT)): digest(p)
            for p in OUT.rglob("*")
            if p.is_file() and p.suffix in (".json", ".jsonl", ".yaml", ".csv", ".py", ".patch")
        },
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument(
        "stage",
        choices=(
            "inventory",
            "lexical",
            "e003",
            "benchmarks",
            "e004-e005",
            "e006",
            "e007",
            "e008",
            "v3-e009",
            "supplement",
        ),
    )
    args = parser.parse_args()
    OUT = args.out
    if args.stage == "inventory":
        inventory()
    elif args.stage == "lexical":
        lexical()
    elif args.stage == "e003":
        e003()
    elif args.stage == "benchmarks":
        benchmarks()
    elif args.stage == "e004-e005":
        e004_e005()
    elif args.stage == "v3-e009":
        v3_e009()
    elif args.stage == "supplement":
        supplement()
    else:
        model_stage(args.stage)
