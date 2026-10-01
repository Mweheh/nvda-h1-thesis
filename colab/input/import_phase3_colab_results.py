"""Verify and import a Colab evidence bundle. Never loads executable model objects."""
import argparse
import ast
import csv
import datetime as dt
import hashlib
import json
import math
import shutil
import stat
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

NOTEBOOK_SHA = "931b9cb982af1e53e64eb813224729561e71e250a98d49d3a4ffd65dd187fc3f"
CSV_SHA = "ad017c25fff2dacc38a7c4cf0f13daf30bf62bbbe7a520e4bb08a5a83a0cacac"
PHASE2_COMMIT = "b64add3be2551da389db623a21ed37ecd872c14b"
MODELS = ("LSTM", "GRU", "XGBoost", "Random Forest")
PREDICTIONS = ("Prediction_LSTM", "Prediction_GRU", "Prediction_XGBoost", "Prediction_RandomForest")
METRICS = ("RMSE", "MAE", "MAPE", "R2", "Directional_Accuracy")
COUNTS = {"raw": 6442, "filtered": 2430, "engineered": 2380, "canonical": 2321,
          "pretest": 1856, "test": 465, "internal_train": 1670, "internal_validation": 186}
DATES = {"train_first": "2015-06-10", "train_last": "2022-10-20",
         "test_first": "2022-10-21", "test_last": "2024-08-28"}
REQUIRED = (
 "results/environment.json", "results/requirements_frozen.txt",
 "logs/phase3_model_selection_freeze.json", "logs/phase3_model_selection_freeze.sha256",
 "logs/INFERENCE_STARTED.json", "logs/FINAL_TEST_EXPOSED.json",
 "results/metrics_final.csv", "results/baseline_metrics.csv", "results/predictions_final.csv",
 "results/hyperparameters_final.json", "results/run_manifest.json",
 "results/model_selection/lstm_trials.csv", "results/model_selection/gru_trials.csv",
 "results/model_selection/xgboost_cv_results.csv", "results/model_selection/random_forest_cv_results.csv",
 "results/model_selection/lstm_history.csv", "results/model_selection/gru_history.csv",
 "results/models/lstm.keras", "results/models/gru.keras", "results/models/xgboost.json",
 "results/models/random_forest.joblib", "results/models/lstm_scalers.joblib",
 "results/models/gru_scalers.joblib",
 "results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb"
)

def require(condition, message):
    if not condition:
        raise ValueError(message)

def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read_json(path):
    def pairs(values):
        result = {}
        for key, value in values:
            require(key not in result, "Duplicate JSON key: " + key)
            result[key] = value
        return result
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=pairs,
                      parse_constant=lambda x: (_ for _ in ()).throw(ValueError("Nonfinite JSON: " + x)))

def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    tmp.replace(path)

def safe_relative(name):
    p = PurePosixPath(name)
    require(name and "\\" not in name and ":" not in name and not p.is_absolute()
            and all(part not in ("", ".", "..") for part in name.split("/")),
            "Unsafe archive/manifest path: " + name)
    return p

def safe_extract(archive, destination, prefix="phase3_output"):
    """CRC, duplicate-name, traversal, link, encryption and size checks before extraction."""
    destination = Path(destination)
    with zipfile.ZipFile(archive) as z:
        names = set()
        total = 0
        for info in z.infolist():
            name = info.filename.rstrip("/")
            p = safe_relative(name)
            require(p.parts[0] == prefix and len(p.parts) > 1, "Unexpected archive root")
            require(name not in names, "Duplicate archive member")
            names.add(name)
            require(not stat.S_ISLNK(info.external_attr >> 16), "Archive symlink")
            require(not info.flag_bits & 1, "Encrypted archive member")
            total += info.file_size
            require(info.file_size <= 2 * 1024**3 and total <= 8 * 1024**3, "Archive size limit exceeded")
        require(z.testzip() is None, "ZIP CRC failure")
        for info in z.infolist():
            target = destination.joinpath(*PurePosixPath(info.filename).parts)
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with z.open(info) as source, target.open("wb") as dest:
                    shutil.copyfileobj(source, dest, 1024 * 1024)
    return destination / prefix

def audit_notebook(path):
    notebook = read_json(path)
    calls = []
    negative_shifts = []
    features = None
    for index, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] != "code":
            continue
        text = "".join(cell["source"])
        if any(line.lstrip().startswith("!") for line in text.splitlines()):
            continue
        tree = ast.parse(text)
        for n in ast.walk(tree):
            if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "FEATURE_COLS" for t in n.targets):
                features = ast.literal_eval(n.value)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ("fit", "search"):
                ids = {x.id for x in ast.walk(n) if isinstance(x, ast.Name)}
                require(not any("test" in x.lower() or "diff" in x.lower() for x in ids),
                        "Final test/difference target in fit/search")
                require(not any(k.arg in ("eval_set", "early_stopping_rounds") for k in n.keywords),
                        "Forbidden tree evaluation/stopping")
                calls.append({"cell": index, "method": n.func.attr, "names": sorted(ids)})
            if isinstance(n, ast.Assign):
                for call in ast.walk(n.value):
                    if isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute) and call.func.attr == "shift":
                        if call.args and isinstance(call.args[0], ast.UnaryOp) and isinstance(call.args[0].op, ast.USub):
                            target = n.targets[0]
                            require(isinstance(target, ast.Subscript) and target.slice.value in ("Target_Close", "Target_Date")
                                    and call.args[0].operand.value == 1, "Future feature")
                            negative_shifts.append(target.slice.value)
    require(features is not None and len(features) == 25, "Feature list")
    require(sorted(negative_shifts) == ["Target_Close", "Target_Date"], "Target construction")
    return {"fits_no_final_test": True, "primary_target_not_diff": True,
            "negative_shifts_only_targets": True, "feature_columns": features, "calls": calls}

def contract_check(record, features):
    require(record["target"] == "Close_(t+1)" and record["horizon"] == "H+1"
            and record["forecast_origin"] == "after trading day t has closed", "Wrong target/origin")
    require(record["seed"] == 42 and record["sequence_length"] == 60 and record["feature_count"] == 25,
            "Seed/window/features changed")
    require(record["feature_columns"] == features and record["counts"] == COUNTS and record["dates"] == DATES,
            "Canonical counts/dates/features changed")
    require(record["phase2_parent_commit"] == PHASE2_COMMIT, "Wrong Phase 2 parent")
    require(record["input_hashes"]["canonical_notebook"] == NOTEBOOK_SHA
            and record["input_hashes"]["source_csv"] == CSV_SHA, "Input hashes changed")
    require(set(record["models"]) == set(MODELS), "Wrong primary models")
    for name in MODELS:
        require(isinstance(record["models"][name]["parameters"], dict) and record["models"][name]["parameters"],
                "Missing frozen parameters: " + name)
    for name in ("LSTM", "GRU"):
        require(isinstance(record["models"][name]["selected_epoch"], int)
                and 1 <= record["models"][name]["selected_epoch"] <= 200, "Invalid selected epoch")
    require(record["models"]["XGBoost"]["parameters"].get("n_estimators") in (100, 200, 300, 500),
            "Selected n_estimators outside frozen space")

def validate_freeze(output, features):
    output = Path(output)
    path = output / "logs/phase3_model_selection_freeze.json"
    require(path.is_file(), "Model-selection freeze is missing")
    freeze = read_json(path)
    sha = digest(path)
    require((output / "logs/phase3_model_selection_freeze.sha256").read_text().strip() == sha,
            "Freeze hash mismatch")
    contract_check(freeze, features)
    require(freeze["statement"] == "NO FINAL-TEST METRICS HAVE BEEN USED FOR MODEL SELECTION.",
            "Missing freeze declaration")
    require(freeze["static_isolation"]["fits_no_final_test"] and freeze["static_isolation"]["primary_target_not_diff"],
            "Selection isolation not verified")
    require(freeze["selection_artifacts"], "Missing selection evidence hashes")
    for name, value in freeze["selection_artifacts"].items():
        safe_relative(name)
        require(digest(output / name) == value, "Selection evidence altered: " + name)
    return freeze, sha

def calculate_metrics(actual, predicted, current):
    n = len(actual)
    require(n == len(predicted) == len(current) and n > 1, "Metric array length")
    require(all(math.isfinite(x) for series in (actual, predicted, current) for x in series), "Nonfinite predictions")
    require(all(x > 0 for x in actual), "Nonpositive actual prices")
    errors = [a - p for a, p in zip(actual, predicted)]
    total = math.fsum(e * e for e in errors)
    mean = math.fsum(actual) / n
    variance = math.fsum((a - mean) ** 2 for a in actual)
    require(variance > 0, "Constant actual targets")
    sign = lambda x: (x > 0) - (x < 0)
    return dict(zip(METRICS, (
        math.sqrt(total / n), math.fsum(abs(e) for e in errors) / n,
        100 * math.fsum(abs(e / a) for e, a in zip(errors, actual)) / n,
        1 - total / variance,
        100 * sum(sign(a - c) == sign(p - c) for a, p, c in zip(actual, predicted, current)) / n
    )))

def rows(path):
    with Path(path).open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames and len(reader.fieldnames) == len(set(reader.fieldnames)), "Duplicate/missing CSV columns")
        result = list(reader)
        require(all(None not in r and None not in r.values() for r in result), "Malformed CSV row")
        return result

def verify_output(output, source_csv, canonical_notebook, expected_input_manifest_sha):
    output = Path(output)
    require(digest(source_csv) == CSV_SHA and digest(canonical_notebook) == NOTEBOOK_SHA, "Local canonical inputs changed")
    audit = audit_notebook(canonical_notebook)
    manifest = read_json(output / "artifact_manifest.json")
    require(manifest["status"] == "PASS" and manifest["input_manifest_sha256"] == expected_input_manifest_sha,
            "Bundle incomplete or wrong input package")
    listed = manifest["artifacts"]
    require(isinstance(listed, dict) and set(REQUIRED) <= set(listed), "Required output artifacts missing")
    actual_files = {p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()}
    require(actual_files == set(listed) | {"artifact_manifest.json"}, "Unmanifested/missing output files")
    for name, info in listed.items():
        safe_relative(name)
        p = output / name
        require(p.is_file() and not p.is_symlink() and p.stat().st_size == info["bytes"]
                and digest(p) == info["sha256"], "Artifact integrity failure: " + name)
    freeze, sha = validate_freeze(output, audit["feature_columns"])
    exposure = read_json(output / "logs/FINAL_TEST_EXPOSED.json")
    started = read_json(output / "logs/INFERENCE_STARTED.json")
    parse_time = lambda x: dt.datetime.fromisoformat(x.replace("Z", "+00:00"))
    require(parse_time(freeze["created_at"]) <= parse_time(started["created_at"]) <= parse_time(exposure["created_at"]),
            "Freeze/exposure chronology invalid")
    require(exposure["freeze_sha256"] == started["freeze_sha256"] == sha, "Exposure freeze mismatch")
    require(exposure["prediction_sha256"] == digest(output / "results/predictions_final.csv"), "Exposure predictions altered")
    run = read_json(output / "results/run_manifest.json")
    contract_check(run, audit["feature_columns"])
    require(run["status"] == "PASS" and run["model_roundtrip_load_checks"] and run["model_selection_freeze_sha256"] == sha
            and run["input_manifest_sha256"] == expected_input_manifest_sha and not run["post_test_retuning"],
            "Run manifest inconsistent")
    hp = read_json(output / "results/hyperparameters_final.json")
    require(hp["models"] == freeze["models"] == run["models"], "Frozen parameters changed")
    require(hp["search_protocol"] == freeze["search_protocol"], "Search protocol changed")
    require(read_json(output / "results/environment.json")["libraries"] == freeze["environment_versions"]
            == run["environment_versions"], "Environment versions changed")
    for name, value in run["artifact_hashes"].items():
        require(name in listed and listed[name]["sha256"] == value, "Run artifact hash mismatch")
    require(exposure["model_artifact_hashes"] == started["model_artifact_hashes"] == run["model_artifact_hashes"], "Model inventory changed across exposure")
    for name, value in exposure["model_artifact_hashes"].items():
        require(run["model_artifact_hashes"][name] == value == digest(output / name), "Exposed model altered")
    require(set(run["model_artifact_hashes"]) == {
        "results/models/lstm.keras", "results/models/gru.keras", "results/models/xgboost.json", "results/models/random_forest.joblib"},
        "Wrong saved models")
    data = rows(output / "results/predictions_final.csv")
    require(len(data) == 465 and len({r["target_date"] for r in data}) == 465, "Final prediction row/date count")
    required_cols = {"forecast_origin_date", "target_date", "Close_t", "Actual_Close_t_plus_1",
                     "Prediction_Persistence", *PREDICTIONS}
    require(set(data[0]) == required_cols, "Prediction column contract")
    source = rows(source_csv)
    require(len(source) == 6442, "Source row count")
    dates = [dt.datetime.fromisoformat(r["Date"]).date().isoformat() for r in source]
    require(dates == sorted(set(dates)), "Source dates not unique/increasing")
    for r, current_row, target_row, origin, target in zip(data, source[-466:-1], source[-465:], dates[-466:-1], dates[-465:]):
        require(r["forecast_origin_date"] == origin and r["target_date"] == target, "Prediction dates not canonical")
        require(math.isclose(float(r["Close_t"]), float(current_row["Close"]), rel_tol=1e-12, abs_tol=1e-12) and
                math.isclose(float(r["Actual_Close_t_plus_1"]), float(target_row["Close"]), rel_tol=1e-12, abs_tol=1e-12), "Actual/current prices differ from source")
        require(float(r["Prediction_Persistence"]) == float(r["Close_t"]), "Persistence is not Close_t")
    require(data[0]["target_date"] == DATES["test_first"] and data[-1]["target_date"] == DATES["test_last"], "Test boundaries")
    actual = [float(r["Actual_Close_t_plus_1"]) for r in data]
    current = [float(r["Close_t"]) for r in data]
    metrics = rows(output / "results/metrics_final.csv")
    require(len(metrics) == 4 and tuple(r["Model"] for r in metrics) == MODELS, "Primary model table")
    for name, column, stored in zip(MODELS, PREDICTIONS, metrics):
        pred = [float(r[column]) for r in data]
        require(pred != actual, "Suspicious exact target prediction: " + name)
        recomputed = calculate_metrics(actual, pred, current)
        for key, value in recomputed.items():
            require(math.isclose(value, float(stored[key]), rel_tol=1e-9, abs_tol=1e-10), "Metric mismatch: " + name + "/" + key)
    baseline = rows(output / "results/baseline_metrics.csv")
    require(len(baseline) == 1 and baseline[0]["Model"] == "Persistence"
            and baseline[0]["Role"] == "REFERENCE BASELINE", "Baseline table")
    recomputed = calculate_metrics(actual, current, current)
    require(all(math.isclose(v, float(baseline[0][k]), rel_tol=1e-9, abs_tol=1e-10)
                for k, v in recomputed.items()), "Baseline metric mismatch")
    require(len(rows(output / "results/model_selection/xgboost_cv_results.csv")) == 25
            and len(rows(output / "results/model_selection/random_forest_cv_results.csv")) == 20, "CV candidate count")
    for name in ("lstm", "gru"):
        trials = rows(output / f"results/model_selection/{name}_trials.csv")
        require(len(trials) == 8 and all(r["status"] == "COMPLETED" for r in trials), "Incomplete tuner trials")
        history = rows(output / f"results/model_selection/{name}_history.csv")
        best = min(range(len(history)), key=lambda i: float(history[i]["val_loss"])) + 1
        require(best == freeze["models"][name.upper()]["selected_epoch"], "Selected epoch mismatch")
    executed = read_json(output / REQUIRED[-1])
    require(executed["nbformat"] == 4 and executed["metadata"]["phase3_execution"]["status"] == "PASS",
            "Executed evidence status")
    require(executed["metadata"]["phase3_execution"]["canonical_sha256"] == NOTEBOOK_SHA,
            "Executed source provenance")
    return {"status": "VERIFIED", "final_rows": 465, "four_models": list(MODELS), "reference": "Persistence",
            "freeze_sha256": sha, "artifact_count": len(listed), "metrics_recomputed": True,
            "immutable_inputs_match": True, "commit_created": False}

def import_bundle(archive, repository):
    repository = Path(repository).resolve()
    archive = Path(archive).resolve()
    input_sha = digest(repository / "colab/input_manifest.json")
    with tempfile.TemporaryDirectory(prefix="nvda-phase3-import-") as directory:
        output = safe_extract(archive, directory)
        report = verify_output(output, repository / "NVidia_stock_history.csv",
                               repository / "working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb", input_sha)
        # Verify EVERYTHING before touching destination evidence.
        transfers = [(p, repository / p.relative_to(output)) for p in output.rglob("*") if p.is_file()
                     and p.relative_to(output).parts[0] in ("results", "logs")]
        for _, target in transfers:
            if target.exists():
                require(target.is_file() and not target.is_symlink(), "Destination not a regular file")
                # Only preserved failed-preflight environment inventories may be superseded.
                if target.relative_to(repository).as_posix() not in ("results/environment.json", "results/requirements_frozen.txt"):
                    require(digest(target) == digest(next(p for p,t in transfers if t == target)),
                            "Refusing to overwrite differing existing evidence: " + str(target))
        old = repository / "archive/phase3_local_preflight"
        for name in ("results/environment.json", "results/requirements_frozen.txt"):
            target = repository / name
            if target.exists() and digest(target) != digest(output / name):
                saved = old / target.name
                if saved.exists():
                    require(digest(saved) == digest(target), "Existing preflight archive differs")
                else:
                    saved.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(target, saved)
        for source, target in transfers:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        shutil.copy2(output / "artifact_manifest.json", repository / "results/phase3_artifact_manifest.json")
        report["archive_sha256"] = digest(archive)
        report["imported_artifacts"] = [t.relative_to(repository).as_posix() for _,t in transfers]
        write_json(repository / "logs/phase3_colab_import_verification.json", report)
        return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    print(json.dumps(import_bundle(args.archive, args.repo), indent=2))

if __name__ == "__main__":
    main()
