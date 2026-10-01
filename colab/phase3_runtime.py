"""Colab-only operational orchestration of the byte-frozen Phase 2 notebook."""
import ast
import contextlib
import copy
import csv
import datetime as dt
import hashlib
import importlib.metadata
import io
import json
import os
import platform
import subprocess
import sys
import types
import zipfile
from pathlib import Path

from import_phase3_colab_results import (
    NOTEBOOK_SHA, CSV_SHA, PHASE2_COMMIT, MODELS, PREDICTIONS, METRICS, COUNTS, DATES,
    require, digest, read_json, write_json, audit_notebook, validate_freeze, verify_output, safe_extract
)

LIBRARIES = {
    "numpy": "numpy", "pandas": "pandas", "scikit-learn": "sklearn",
    "tensorflow": "tensorflow", "keras": "keras", "keras-tuner": "keras_tuner",
    "xgboost": "xgboost", "scipy": "scipy", "ta": "ta", "matplotlib": "matplotlib",
    "seaborn": "seaborn", "joblib": "joblib", "openpyxl": "openpyxl", "nbformat": "nbformat"
}

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def json_value(value):
    if isinstance(value, dict):
        return {str(k): json_value(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [json_value(v) for v in value]
    if hasattr(value, "item"):
        return value.item()
    return value

def package(output, input_manifest_sha, status, verifier=None):
    """An incomplete checkpoint ZIP is deliberately rejected by the local importer."""
    output = Path(output)
    inventory = {}
    for path in sorted(output.rglob("*")):
        if path.is_file() and path.name != "artifact_manifest.json":
            require(not path.is_symlink() and not path.name.endswith(".tmp"), "Unsafe/incomplete artifact")
            inventory[path.relative_to(output).as_posix()] = {"sha256": digest(path), "bytes": path.stat().st_size}
    write_json(output / "artifact_manifest.json", {
        "status": status, "created_at": now(), "input_manifest_sha256": input_manifest_sha,
        "artifacts": inventory, "warning": "DO NOT RETUNE OR CHANGE MODEL CONFIGURATION BASED ON FINAL-TEST RESULTS."
    })
    if status == "PASS":
        require(verifier is not None, "PASS export requires deterministic verification")
        verifier()
    archive = output.parent / "phase3_output_bundle.zip"
    temp = archive.with_suffix(".zip.tmp")
    with zipfile.ZipFile(temp, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(output.rglob("*")):
            if path.is_file():
                z.write(path, "phase3_output/" + path.relative_to(output).as_posix())
    temp.replace(archive)
    print(f"Archive: {archive}\nSHA-256: {digest(archive)}\nExecution state: {status}")
    return archive

def verify_resume_inventory(output, expected_input_sha):
    output = Path(output)
    manifest = read_json(output / "artifact_manifest.json")
    require(manifest["input_manifest_sha256"] == expected_input_sha, "Resume input package differs")
    actual = {p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()}
    require(actual == set(manifest["artifacts"]) | {"artifact_manifest.json"}, "Resume file inventory differs")
    for name, info in manifest["artifacts"].items():
        from import_phase3_colab_results import safe_relative
        safe_relative(name)
        require(digest(output / name) == info["sha256"] and (output / name).stat().st_size == info["bytes"],
                "Resume artifact changed: " + name)
    return manifest

def bootstrap(output):
    """Only called by the user in Colab; never installs into local Windows Python."""
    require(platform.system() != "Windows" and Path("/content").is_dir(), "This bootstrap is Colab-only")
    import google.colab
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    if (output / "logs/INFERENCE_STARTED.json").exists():
        require((output / "results/run_manifest.json").is_file()
                and read_json(output / "results/run_manifest.json")["status"] == "PASS",
                "Interrupted final inference: preserve evidence; do not retry or retune")
        print("Existing exposed complete run: verification/export ONLY; no model runtime is reloaded.")
        return read_json(output / "results/environment.json")
    prior_environment = read_json(output / "results/environment.json") if (output / "results/environment.json").exists() else None
    print(sys.version)
    print(platform.platform())
    print(subprocess.check_output([sys.executable, "-m", "pip", "--version"], text=True).strip())
    missing, broken, probes = [], [], {}
    for distribution, module in LIBRARIES.items():
        p = subprocess.run([sys.executable, "-c", "import " + module], capture_output=True, text=True)
        probes[distribution] = {"returncode": p.returncode, "error": p.stderr[-3000:] if p.returncode else ""}
        if p.returncode:
            try:
                importlib.metadata.version(distribution)
                broken.append(distribution)
            except importlib.metadata.PackageNotFoundError:
                missing.append(distribution)
    if missing or broken:
        def install_spec(name):
            # Restore recorded versions on an operational resume, never guessed pins.
            return name + "==" + prior_environment["libraries"][name] if prior_environment else name
        write_json(output / "logs/bootstrap_import_failures.json", probes)
        if missing:
            subprocess.check_call([sys.executable, "-m", "pip", "install", *[install_spec(name) for name in missing]])
        still_broken = [name for name in broken if subprocess.run(
            [sys.executable, "-c", "import " + LIBRARIES[name]], capture_output=True).returncode]
        if still_broken:
            # Re-probe after missing prerequisites resolve; upgrade only imports STILL failing.
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", *[install_spec(name) for name in still_broken]])
        failed = {}
        for distribution, module in LIBRARIES.items():
            p = subprocess.run([sys.executable, "-c", "import " + module], capture_output=True, text=True)
            if p.returncode:
                failed[distribution] = p.stderr[-3000:]
        write_json(output / "logs/bootstrap_resolution.json", {
            "created_at": now(), "installed_missing": missing, "repaired_broken": still_broken,
            "failed_after_supported_install": failed, "arbitrary_versions_pinned": False, "restored_recorded_versions": bool(prior_environment)
        })
        require(not failed, "Required imports still fail after normal installation: " + str(failed))
        raise RuntimeError("Packages resolved. Runtime > Restart session, then rerun upload/bootstrap/preflight. Do not train in the old kernel.")
    imported = {name: __import__(module, fromlist=["__version__"]) for name, module in LIBRARIES.items()}
    tf = imported["tensorflow"]
    gpu = [{"name": p.name, "details": json_value(tf.config.experimental.get_device_details(p))}
           for p in tf.config.list_physical_devices("GPU")]
    versions = {}
    for distribution, module in imported.items():
        try:
            versions[distribution] = importlib.metadata.version(distribution)
        except importlib.metadata.PackageNotFoundError:
            versions[distribution] = str(module.__version__)
    cpu = platform.processor()
    if Path("/proc/cpuinfo").exists():
        cpu = next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                    if line.startswith("model name")), cpu)
    environment = {
        "status": "IMPORTS PASS", "created_at": now(), "python": sys.version, "python_executable": sys.executable,
        "platform": platform.platform(), "cpu": cpu, "cpu_count": os.cpu_count(),
        "ram_bytes": os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES"),
        "gpu": gpu, "tensorflow_build_info": json_value(tf.sysconfig.get_build_info()),
        "libraries": versions, "seed": 42, "reproducibility": "best-effort; no cross-hardware bitwise guarantee",
        "cpu_training_intentionally_accepted": False
    }
    old_path = output / "results/environment.json"
    if old_path.exists():
        old = read_json(old_path)
        require(old["libraries"] == versions and old["python"] == environment["python"]
                and old["gpu"] == gpu and old["cpu"] == cpu and old["cpu_count"] == os.cpu_count(), "Resume environment changed; preserve evidence and stop")
        environment = old
    else:
        write_json(old_path, environment)
        requirements = subprocess.check_output([sys.executable, "-m", "pip", "freeze", "--all"], text=True)
        (output / "results/requirements_frozen.txt").write_text(requirements.rstrip() + "\n", encoding="utf-8")
    print(json.dumps(environment, indent=2))
    return environment

class CanonicalRun:
    def __init__(self, inputs, output, expected_manifest_sha):
        self.inputs = Path(inputs).resolve()
        self.output = Path(output).resolve()
        self.input_sha = expected_manifest_sha
        require(digest(self.inputs / "input_manifest.json") == expected_manifest_sha, "Input manifest changed")
        self.input_manifest = read_json(self.inputs / "input_manifest.json")
        for name, info in self.input_manifest["inputs"].items():
            require(digest(self.inputs / name) == info["sha256"], "Input hash mismatch: " + name)
        self.notebook_path = self.inputs / "ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb"
        self.csv_path = self.inputs / "NVidia_stock_history.csv"
        require(digest(self.notebook_path) == NOTEBOOK_SHA and digest(self.csv_path) == CSV_SHA, "Canonical hash changed")
        self.audit = audit_notebook(self.notebook_path)
        self.environment = read_json(self.output / "results/environment.json")
        self.context = hashlib.sha256(json.dumps({
            "inputs": self.input_sha, "versions": self.environment["libraries"],
            "python": self.environment["python"], "gpu": self.environment["gpu"], "seed": 42
        }, sort_keys=True).encode()).hexdigest()
        self.notebook = read_json(self.notebook_path)
        self.notebook["metadata"]["phase3_execution"] = {
            "status": "INCOMPLETE", "canonical_sha256": NOTEBOOK_SHA,
            "input_manifest_sha256": self.input_sha, "events": []
        }
        previous_evidence = self.output / "results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb"
        if previous_evidence.exists():
            previous_nb = read_json(previous_evidence)
            require(previous_nb["metadata"]["phase3_execution"]["canonical_sha256"] == NOTEBOOK_SHA
                    and [c["source"] for c in previous_nb["cells"]] == [c["source"] for c in self.notebook["cells"]],
                    "Executed checkpoint source differs")
            self.notebook = previous_nb
        self.env = {"__name__": "__canonical_phase3__"}
        self.selected = {}
        self.authorized = False
        for directory in ("logs/checkpoints", "results/model_selection/tuners", "results/models", "results/executed"):
            (self.output / directory).mkdir(parents=True, exist_ok=True)

    def no_exposure(self):
        require(not (self.output / "logs/INFERENCE_STARTED.json").exists()
                and not (self.output / "logs/FINAL_TEST_EXPOSED.json").exists(),
                "FINAL TEST EXPOSURE: do not rerun selection, fits or inference; export intact evidence only.")

    def authorize_training(self):
        self.no_exposure()
        require(platform.system() != "Windows" and Path("/content").is_dir(), "Local training is forbidden")
        if not self.environment["gpu"] and not self.environment["cpu_training_intentionally_accepted"]:
            answer = input("CPU-only Colab runtime. Training may be expensive. Type ACCEPT CPU to intentionally proceed, or leave blank to stop: ")
            require(answer == "ACCEPT CPU", "CPU training not accepted; choose a GPU or stop after preflight")
            self.environment["cpu_training_intentionally_accepted"] = True
            self.environment["cpu_acceptance_time"] = now()
            write_json(self.output / "results/environment.json", self.environment)
        self.authorized = True
        self.env["RUN_PHASE3"] = True

    def tree(self, cell):
        return ast.parse("".join(self.notebook["cells"][cell]["source"]))

    def execute(self, cell, nodes=None, label=None):
        tree = self.tree(cell) if nodes is None else ast.Module(body=copy.deepcopy(nodes), type_ignores=[])
        text = "".join(self.notebook["cells"][cell]["source"]) if nodes is None else ast.unparse(tree)
        trace = self.notebook["metadata"]["phase3_execution"]["events"]
        count = len(trace) + 1
        capture = io.StringIO()
        live_stdout = sys.stdout
        class Tee:
            def write(_, value):
                capture.write(value)
                return live_stdout.write(value)
            def flush(_):
                return live_stdout.flush()
        print(f"Canonical cell {cell}: {label or 'full source'}")
        event = {"cell": cell, "fragment": label or "full", "started_at": now(),
                 "fragment_sha256": hashlib.sha256(text.encode()).hexdigest()}
        try:
            with contextlib.redirect_stdout(Tee()), contextlib.redirect_stderr(capture):
                exec(compile(ast.fix_missing_locations(tree), f"canonical-cell-{cell}", "exec"), self.env)
            event["status"] = "COMPLETED"
        except Exception as error:
            event["status"] = "FAILED"
            event["error"] = repr(error)
            raise
        finally:
            event["finished_at"] = now()
            trace.append(event)
            target = self.notebook["cells"][cell]
            target["execution_count"] = count
            if capture.getvalue():
                target["outputs"].append({"output_type": "stream", "name": "stdout", "text": capture.getvalue()})
            self.save_executed()

    def save_executed(self, status="INCOMPLETE"):
        import nbformat
        self.notebook["metadata"]["phase3_execution"]["status"] = status
        n = nbformat.from_dict(self.notebook)
        nbformat.validate(n)
        write_json(self.output / "results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb", n)

    def prepare(self):
        if (self.output / "logs/INFERENCE_STARTED.json").exists():
            print("Test inference already started. No selection/training rerun allowed; use verification/export only.")
            return
        previous = Path.cwd()
        try:
            os.chdir(self.inputs)
            for cell in (4, 6, 12, 13, 14, 15):
                self.execute(cell)
        finally:
            os.chdir(previous)
        e = self.env
        actual = {"raw": e["DATA_STAGE_COUNTS"]["raw"], "filtered": e["DATA_STAGE_COUNTS"]["after_date_filter"],
                  "engineered": e["DATA_STAGE_COUNTS"]["after_feature_dropna"], "canonical": len(e["X_window_raw"]),
                  "pretest": len(e["X_train_seq"]), "test": len(e["X_test_seq"]),
                  "internal_train": len(e["X_fit_seq"]), "internal_validation": len(e["X_val_seq"])}
        dates = {"train_first": str(e["train_target_dates"][0].date()), "train_last": str(e["train_target_dates"][-1].date()),
                 "test_first": str(e["test_target_dates"][0].date()), "test_last": str(e["test_target_dates"][-1].date())}
        require(actual == COUNTS and dates == DATES and e["FEATURE_COLS"] == self.audit["feature_columns"],
                "Recomputed preparation differs from Phase 2; stop before training")
        require(e["X_train_seq"].shape == (1856,60,25) and e["X_test_seq"].shape == (465,60,25)
                and e["X_train_flat"].shape == (1856,1500) and e["X_test_flat"].shape == (465,1500), "Shapes changed")
        write_json(self.output / "logs/preparation.json", {
            "created_at": now(), "counts": actual, "dates": dates, "context_sha256": self.context,
            "static_isolation": self.audit, "baseline_previously_exposed": True,
            "primary_predictions_produced": False
        })

    def checkpoint_path(self, stage):
        return self.output / "logs/checkpoints" / (stage + ".json")

    def load_checkpoint(self, stage):
        path = self.checkpoint_path(stage)
        if not path.exists():
            return None
        cp = read_json(path)
        require(cp["context_sha256"] == self.context, "Checkpoint inputs/environment differ")
        for name, value in cp["artifacts"].items():
            require(digest(self.output / name) == value, "Checkpoint evidence changed: " + name)
        return cp["payload"]

    def checkpoint(self, stage, payload, paths):
        write_json(self.checkpoint_path(stage), {
            "created_at": now(), "context_sha256": self.context, "payload": json_value(payload),
            "artifacts": {str(p.relative_to(self.output).as_posix()): digest(p) for p in paths}
        })

    def dl_parts(self, model):
        index = 23 if model == "LSTM" else 33
        nodes = self.tree(index).body
        cut = next(i for i,n in enumerate(nodes)
                   if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call)
                   and isinstance(n.value.func, ast.Name) and n.value.func.id == "prepare_final_dl_data")
        return index, nodes[:cut], nodes[cut:]

    def rf_parts(self):
        nodes = self.tree(51).body
        cut = next(i for i,n in enumerate(nodes) if isinstance(n, ast.Assign)
                   and any(isinstance(c,ast.Call) and isinstance(c.func,ast.Attribute) and c.func.attr=="predict"
                           for c in ast.walk(n.value)))
        return nodes[:cut], nodes[cut:]

    def setup(self, model, definitions_only=False):
        if model == "LSTM":
            self.execute(20)
            if definitions_only:
                self.execute(21, [n for n in self.tree(21).body if isinstance(n,ast.FunctionDef)], "builder definition only")
        elif model == "GRU":
            self.execute(30)
            if definitions_only:
                self.execute(32, [n for n in self.tree(32).body if isinstance(n,ast.FunctionDef)], "builder definition only")
        else:
            self.execute(40 if model == "XGBoost" else 48)

    def select_one(self, model):
        require(model in MODELS and self.authorized, "Run training authorization cell first")
        self.no_exposure()
        e = self.env
        cp = self.load_checkpoint("selection_" + model.replace(" ", "_"))
        self.setup(model, definitions_only=cp is not None)
        if cp:
            self.selected[model] = cp
            print("Reusing verified COMPLETED selection checkpoint: " + model)
            return
        require(not (self.output / "logs/phase3_model_selection_freeze.json").exists(), "Selection is already frozen")
        previous = Path.cwd()
        try:
            os.chdir(self.output / "results/model_selection/tuners")
            if model in ("LSTM","GRU"):
                lower = model.lower()
                require(not Path("kt_" + lower).exists(), "Interrupted/stale tuner state: preserve it; do not silently resume")
                if model == "LSTM":
                    self.execute(21)
                    self.execute(22)
                else:
                    self.execute(32)
                index, selection, _ = self.dl_parts(model)
                self.execute(index, selection, "internal duration selection only")
                tuner = e["tuner_" + lower]
                trials = [{"trial_id": t.trial_id, "status": t.status, "score": t.score,
                           "best_step": t.best_step, "hyperparameters": json.dumps(json_value(t.hyperparameters.values),sort_keys=True)}
                          for t in tuner.oracle.trials.values()]
                require(len(trials)==8 and all(t["status"]=="COMPLETED" for t in trials), "Incomplete tuner trials")
                trial_path = self.output / f"results/model_selection/{lower}_trials.csv"
                history_path = self.output / f"results/model_selection/{lower}_history.csv"
                e["pd"].DataFrame(trials).to_csv(trial_path,index=False)
                e["pd"].DataFrame(e["history_" + lower].history).to_csv(history_path,index=False)
                hp = e["best_hp_" + lower]
                payload = {"parameters":json_value(hp.values),"hp_config":json_value(hp.get_config()),
                           "selected_epoch":int(e[lower+"_epochs"]), "search_seed":42, "trials":8}
                paths = [trial_path,history_path] + list(Path("kt_" + lower).rglob("*"))
                paths = [p.resolve() for p in paths if p.is_file()]
            else:
                self.execute(42 if model=="XGBoost" else 50)
                search = e["rs_xgb" if model=="XGBoost" else "rs_rf"]
                name = "xgboost" if model=="XGBoost" else "random_forest"
                path = self.output / f"results/model_selection/{name}_cv_results.csv"
                e["pd"].DataFrame(search.cv_results_).to_csv(path,index=False)
                payload = {"parameters":json_value(search.best_params_), "best_cv_score":float(search.best_score_),
                           "search_seed":42, "candidates":len(search.cv_results_["params"]), "cv_splits":5}
                paths = [path]
            self.checkpoint("selection_" + model.replace(" ","_"),payload,paths)
            self.selected[model] = payload
        finally:
            os.chdir(previous)
        self.package("INCOMPLETE")

    def base_record(self):
        return {
            "phase2_parent_commit":PHASE2_COMMIT, "target":"Close_(t+1)", "horizon":"H+1",
            "forecast_origin":"after trading day t has closed", "seed":42,"sequence_length":60,"feature_count":25,
            "feature_columns":self.audit["feature_columns"],"counts":COUNTS,"dates":DATES,
            "input_hashes":{"canonical_notebook":NOTEBOOK_SHA,"source_csv":CSV_SHA},
            "input_manifest_sha256":self.input_sha,"environment_versions":self.environment["libraries"],
            "models":self.selected,
            "search_protocol":{"neural":{"type":"RandomSearch","max_trials":8,"objective":"val_mae","search_epochs":50,
                                        "duration_max_epochs":200,"batch_size":64,"shuffle":False},
                               "trees":{"type":"RandomizedSearchCV","xgboost_candidates":25,"random_forest_candidates":20,
                                        "cv":"TimeSeriesSplit","n_splits":5,"scoring":"neg_root_mean_squared_error"}}
        }

    def freeze_selection(self):
        self.no_exposure()
        require(set(self.selected)==set(MODELS), "All four selection stages must complete")
        path = self.output / "logs/phase3_model_selection_freeze.json"
        if path.exists():
            frozen, _ = validate_freeze(self.output,self.audit["feature_columns"])
            require(frozen["models"]==self.selected, "Frozen selection changed")
            return
        record = self.base_record()
        record.update({
            "created_at":now(), "statement":"NO FINAL-TEST METRICS HAVE BEEN USED FOR MODEL SELECTION.",
            "baseline_disclosure":"Previously exposed Phase 2 persistence repeated during mandatory preparation; no FOUR-MODEL final-test metric used.",
            "static_isolation":self.audit,
            "selection_artifacts":{p.relative_to(self.output).as_posix():digest(p)
                for directory in ("results/model_selection","logs/checkpoints")
                for p in (self.output/directory).rglob("*") if p.is_file()}
        })
        write_json(self.output / "results/hyperparameters_final.json",record)
        write_json(path,record)
        (self.output / "logs/phase3_model_selection_freeze.sha256").write_text(digest(path)+"\n",encoding="utf-8")
        validate_freeze(self.output,self.audit["feature_columns"])
        print("Model selection frozen: " + digest(path))
        self.package("INCOMPLETE")

    def restore_hp(self,model,record):
        e = self.env
        self.setup(model, definitions_only=True)
        if model in ("LSTM","GRU"):
            lower=model.lower()
            e["best_hp_"+lower]=e["kt"].HyperParameters.from_config(record["hp_config"])
            e[lower+"_epochs"]=record["selected_epoch"]
            e["tuner_"+lower]=types.SimpleNamespace(hypermodel=types.SimpleNamespace(build=e[lower+"_model_builder"]))
        else:
            e["rs_xgb" if model=="XGBoost" else "rs_rf"]=types.SimpleNamespace(best_params_=record["parameters"])

    def final_refits(self):
        require(self.authorized,"Training is not authorized")
        self.no_exposure()
        frozen,freeze_sha=validate_freeze(self.output,self.audit["feature_columns"])
        require(frozen["models"]==self.selected,"Frozen HP mismatch")
        import joblib
        e=self.env
        for model in MODELS:
            self.restore_hp(model,frozen["models"][model])
            cp=self.load_checkpoint("final_"+model.replace(" ","_"))
            if cp:
                require(cp["freeze_sha256"]==freeze_sha,"Final-model freeze mismatch")
                if model in ("LSTM","GRU"):
                    lower=model.lower()
                    e["best_"+lower]=e["tf"].keras.models.load_model(self.output/f"results/models/{lower}.keras")
                    feature,close=joblib.load(self.output/f"results/models/{lower}_scalers.joblib")
                    e["X_test_"+lower]=e["scale_windows"](feature,e["X_test_seq"])
                    e[lower+"_close_scaler"]=close
                elif model=="XGBoost":
                    e["xgb_model"]=e["XGBRegressor"]()
                    e["xgb_model"].load_model(self.output/"results/models/xgboost.json")
                else:
                    e["rf_model"]=joblib.load(self.output/"results/models/random_forest.joblib")
                continue
            if model in ("LSTM","GRU"):
                lower=model.lower()
                index,_,final=self.dl_parts(model)
                self.execute(index,final,"fresh frozen-duration pre-test fit only")
                model_path=self.output/f"results/models/{lower}.keras"
                scaler_path=self.output/f"results/models/{lower}_scalers.joblib"
                history_path=self.output/f"results/model_selection/{lower}_final_history.csv"
                e["best_"+lower].save(model_path)
                joblib.dump((e[lower+"_feature_scaler"],e[lower+"_close_scaler"]),scaler_path)
                e["pd"].DataFrame(e["final_history_"+lower].history).to_csv(history_path,index=False)
                # Practical round-trip load check, no extra fit or final-test prediction.
                e["best_"+lower]=e["tf"].keras.models.load_model(model_path)
                paths=[model_path,scaler_path,history_path]
            elif model=="XGBoost":
                self.execute(43)
                model_path=self.output/"results/models/xgboost.json"
                e["xgb_model"].save_model(model_path)
                loaded=e["XGBRegressor"]()
                loaded.load_model(model_path)
                e["xgb_model"]=loaded
                paths=[model_path]
            else:
                fit,_=self.rf_parts()
                self.execute(51,fit,"fresh frozen-parameter RF fit only")
                model_path=self.output/"results/models/random_forest.joblib"
                joblib.dump(e["rf_model"],model_path)
                e["rf_model"]=joblib.load(model_path)
                paths=[model_path]
            self.checkpoint("final_"+model.replace(" ","_"),{"freeze_sha256":freeze_sha},paths)
        self.package("INCOMPLETE")

    def infer_once(self):
        require(self.authorized,"Training is not authorized")
        self.no_exposure()
        frozen,freeze_sha=validate_freeze(self.output,self.audit["feature_columns"])
        require(frozen["models"]==self.selected,"Frozen parameters differ")
        e=self.env
        require(len(e["test_target_dates"])==465 and e["test_target_dates"].is_unique
                and str(e["test_target_dates"][0].date())==DATES["test_first"]
                and str(e["test_target_dates"][-1].date())==DATES["test_last"],"Final dates changed")
        for model in MODELS:
            cp=self.load_checkpoint("final_"+model.replace(" ","_"))
            require(cp and cp["freeze_sha256"]==freeze_sha,"Missing frozen final fit: "+model)
        model_hashes={f"results/models/{name}":digest(self.output/"results/models"/name)
                      for name in ("lstm.keras","gru.keras","xgboost.json","random_forest.joblib")}
        write_json(self.output/"logs/INFERENCE_STARTED.json",{
            "created_at":now(),"freeze_sha256":freeze_sha,"model_artifact_hashes":model_hashes,
            "warning":"Inference interruption is fail-closed; do not retune or regenerate a partial test run."
        })
        e["ALL_RESULTS"].clear()
        self.execute(25)
        self.execute(36)
        self.execute(45)
        _,pred=self.rf_parts()
        self.execute(51,pred,"final RF prediction/evaluation only")
        self.execute(54)
        detail={"forecast_origin_date":[str(d.date()) for d in e["test_forecast_origin_dates"]],
                "target_date":[str(d.date()) for d in e["test_target_dates"]],
                "Close_t":e["close_t_test"],"Actual_Close_t_plus_1":e["y_test_dollars"]}
        for column,result in zip(PREDICTIONS,e["ALL_RESULTS"]):
            detail[column]=result["y_pred"]
        detail["Prediction_Persistence"]=e["y_pred_persistence"]
        target=self.output/"results/predictions_final.csv"
        tmp=target.with_suffix(".csv.tmp")
        e["pd"].DataFrame(detail).to_csv(tmp,index=False,float_format="%.17g")
        tmp.replace(target)
        write_json(self.output/"logs/FINAL_TEST_EXPOSED.json",{
            "created_at":now(),"freeze_sha256":freeze_sha,"prediction_sha256":digest(target),
            "model_artifact_hashes":model_hashes,
            "warning":"DO NOT RETUNE OR CHANGE MODEL CONFIGURATION BASED ON FINAL-TEST RESULTS."
        })
        print("DO NOT RETUNE OR CHANGE MODEL CONFIGURATION BASED ON FINAL-TEST RESULTS.")
        def metric_record(result,reference=False):
            record={"Model":result["Model"],"RMSE":result["RMSE"],"MAE":result["MAE"],
                    "MAPE":result["MAPE"],"R2":result["R2"],"Directional_Accuracy":result["DA"]}
            if reference: record["Role"]="REFERENCE BASELINE"
            return record
        e["pd"].DataFrame([metric_record(r) for r in e["ALL_RESULTS"]]).to_csv(
            self.output/"results/metrics_final.csv",index=False,float_format="%.17g")
        e["pd"].DataFrame([metric_record(e["result_persistence"],True)]).to_csv(
            self.output/"results/baseline_metrics.csv",index=False,float_format="%.17g")
        self.save_executed("PASS")
        run=self.base_record()
        evidence=["results/predictions_final.csv","results/metrics_final.csv","results/baseline_metrics.csv",
                  "results/hyperparameters_final.json","results/environment.json","results/requirements_frozen.txt"]
        run.update({"status":"PASS","created_at":now(),"model_selection_freeze_sha256":freeze_sha,
                    "hardware":{k:self.environment[k] for k in ("cpu","cpu_count","ram_bytes","gpu","tensorflow_build_info")},
                    "data_period":{"first":str(e["df_raw"]["Date"].iloc[0]),"last":str(e["df_raw"]["Date"].iloc[-1])},
                    "model_artifact_hashes":model_hashes,"artifact_hashes":{p:digest(self.output/p) for p in evidence},
                    "post_test_retuning":False,"model_roundtrip_load_checks":True})
        write_json(self.output/"results/run_manifest.json",run)
        self.package("PASS")

    def package(self,status):
        verifier = (lambda: verify_output(self.output,self.csv_path,self.notebook_path,self.input_sha)) if status == "PASS" else None
        return package(self.output,self.input_sha,status,verifier=verifier)

    def verify_and_export(self):
        require((self.output/"logs/FINAL_TEST_EXPOSED.json").exists(),"No completed canonical inference")
        # Rebuild inventory only for a complete run; never rerun inference/selection.
        self.package("PASS")
        report=verify_output(self.output,self.csv_path,self.notebook_path,self.input_sha)
        write_json(self.output/"logs/colab_verification.json",report)
        self.package("PASS")
        verify_output(self.output,self.csv_path,self.notebook_path,self.input_sha)
        return self.output.parent/"phase3_output_bundle.zip"

    def failure_bundle(self,error):
        self.save_executed("FAIL")
        write_json(self.output/"logs/execution_failure.json",{
            "created_at":now(),"error":repr(error),
            "inference_started":(self.output/"logs/INFERENCE_STARTED.json").exists(),
            "warning":"No automatic retry/retuning. Preserve the bundle and report the failure."
        })
        return self.package("FAIL")
