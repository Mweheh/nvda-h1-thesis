"""Synthetic bundle tests only. No training, canonical inference or model imports."""
import copy
import csv
import importlib.util
import json
import math
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import import_phase3_colab_results as verifier

def write_csv(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)

class BundleTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix="nvda-mock-")
        self.repo=Path(self.tmp.name)/"repo"
        self.repo.mkdir()
        (self.repo/"working").mkdir()
        self.notebook=self.repo/"working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb"
        shutil.copy2(ROOT/"working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb",self.notebook)
        # Date labels only from source; prices and ALL predictions are synthetic.
        source_dates=[r["Date"] for r in verifier.rows(ROOT/"NVidia_stock_history.csv")]
        synthetic=[{"Date":date,"Close":100+i/100} for i,date in enumerate(source_dates)]
        self.csv=self.repo/"NVidia_stock_history.csv"
        write_csv(self.csv,synthetic)
        self.original_sha=verifier.CSV_SHA
        verifier.CSV_SHA=verifier.digest(self.csv)
        (self.repo/"colab").mkdir()
        verifier.write_json(self.repo/"colab/input_manifest.json",{"fixture":"SYNTHETIC; NOT EXPERIMENT EVIDENCE"})
        self.input_sha=verifier.digest(self.repo/"colab/input_manifest.json")
        self.output=Path(self.tmp.name)/"phase3_output"
        self.output.mkdir()
        features=verifier.audit_notebook(self.notebook)["feature_columns"]
        self.models={
            "LSTM":{"parameters":{"units_1":32},"selected_epoch":1},
            "GRU":{"parameters":{"units_1":32},"selected_epoch":1},
            "XGBoost":{"parameters":{"n_estimators":100}},
            "Random Forest":{"parameters":{"n_estimators":100}}
        }
        base={"target":"Close_(t+1)","horizon":"H+1","forecast_origin":"after trading day t has closed",
              "seed":42,"sequence_length":60,"feature_count":25,"feature_columns":features,
              "counts":verifier.COUNTS,"dates":verifier.DATES,"phase2_parent_commit":verifier.PHASE2_COMMIT,
              "input_hashes":{"canonical_notebook":verifier.NOTEBOOK_SHA,"source_csv":verifier.CSV_SHA},
              "models":self.models,"search_protocol":{"fixture":"synthetic"},"environment_versions":{"fixture":"mock"}}
        for name in verifier.REQUIRED:
            path=self.output/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text("SYNTHETIC TEST ARTIFACT\n",encoding="utf-8")
        verifier.write_json(self.output/"results/environment.json",{"libraries":{"fixture":"mock"}})
        for model in ("lstm","gru"):
            write_csv(self.output/f"results/model_selection/{model}_trials.csv",
                      [{"trial_id":str(i),"status":"COMPLETED","score":i+1} for i in range(8)])
            write_csv(self.output/f"results/model_selection/{model}_history.csv",
                      [{"val_loss":1.0},{"val_loss":2.0}])
        for name,count in (("xgboost",25),("random_forest",20)):
            write_csv(self.output/f"results/model_selection/{name}_cv_results.csv",
                      [{"candidate":i,"mean_test_score":-i-1} for i in range(count)])
        freeze=copy.deepcopy(base)
        freeze.update({"created_at":"2026-10-01T01:00:00+00:00",
                       "statement":"NO FINAL-TEST METRICS HAVE BEEN USED FOR MODEL SELECTION.",
                       "static_isolation":{"fits_no_final_test":True,"primary_target_not_diff":True},
                       "selection_artifacts":{"results/model_selection/lstm_history.csv":
                           verifier.digest(self.output/"results/model_selection/lstm_history.csv")}})
        verifier.write_json(self.output/"logs/phase3_model_selection_freeze.json",freeze)
        self.rehash_freeze()
        prediction=[]
        date=lambda row: row["Date"][:10]
        for current,target in zip(synthetic[-466:-1],synthetic[-465:]):
            record={"forecast_origin_date":date(current),"target_date":date(target),
                    "Close_t":current["Close"],"Actual_Close_t_plus_1":target["Close"]}
            for offset,column in enumerate(verifier.PREDICTIONS,1):
                record[column]=target["Close"]+offset*.1
            record["Prediction_Persistence"]=current["Close"]
            prediction.append(record)
        write_csv(self.output/"results/predictions_final.csv",prediction)
        actual=[r["Actual_Close_t_plus_1"] for r in prediction]
        current=[r["Close_t"] for r in prediction]
        metrics=[]
        for name,column in zip(verifier.MODELS,verifier.PREDICTIONS):
            values=verifier.calculate_metrics(actual,[r[column] for r in prediction],current)
            metrics.append({"Model":name,**values})
        write_csv(self.output/"results/metrics_final.csv",metrics)
        write_csv(self.output/"results/baseline_metrics.csv",
                  [{"Model":"Persistence","Role":"REFERENCE BASELINE",**verifier.calculate_metrics(actual,current,current)}])
        models={name:verifier.digest(self.output/name) for name in (
            "results/models/lstm.keras","results/models/gru.keras",
            "results/models/xgboost.json","results/models/random_forest.joblib")}
        marker={"created_at":"2026-10-01T02:00:00+00:00",
                "freeze_sha256":self.freeze_sha,"model_artifact_hashes":models}
        verifier.write_json(self.output/"logs/INFERENCE_STARTED.json",marker)
        marker={**marker,"created_at":"2026-10-01T02:01:00+00:00",
                "prediction_sha256":verifier.digest(self.output/"results/predictions_final.csv")}
        verifier.write_json(self.output/"logs/FINAL_TEST_EXPOSED.json",marker)
        verifier.write_json(self.output/"results/hyperparameters_final.json",base)
        run=copy.deepcopy(base)
        run.update({"status":"PASS","model_selection_freeze_sha256":self.freeze_sha,
                    "input_manifest_sha256":self.input_sha,"post_test_retuning":False,
                    "model_artifact_hashes":models,"model_roundtrip_load_checks":True,
                    "artifact_hashes":{"results/predictions_final.csv":verifier.digest(self.output/"results/predictions_final.csv")}})
        verifier.write_json(self.output/"results/run_manifest.json",run)
        executed=verifier.read_json(self.notebook)
        executed["metadata"]["phase3_execution"]={"status":"PASS","canonical_sha256":verifier.NOTEBOOK_SHA}
        verifier.write_json(self.output/verifier.REQUIRED[-1],executed)
        self.manifest()

    def tearDown(self):
        verifier.CSV_SHA=self.original_sha
        self.tmp.cleanup()

    def rehash_freeze(self):
        self.freeze_sha=verifier.digest(self.output/"logs/phase3_model_selection_freeze.json")
        (self.output/"logs/phase3_model_selection_freeze.sha256").write_text(self.freeze_sha+"\n")

    def manifest(self):
        inventory={p.relative_to(self.output).as_posix():{"bytes":p.stat().st_size,"sha256":verifier.digest(p)}
                   for p in self.output.rglob("*") if p.is_file() and p.name!="artifact_manifest.json"}
        verifier.write_json(self.output/"artifact_manifest.json",{
            "status":"PASS","input_manifest_sha256":self.input_sha,"artifacts":inventory})

    def verify(self):
        return verifier.verify_output(self.output,self.csv,self.notebook,self.input_sha)

    def mutate_json(self,path,change):
        record=verifier.read_json(self.output/path)
        change(record)
        verifier.write_json(self.output/path,record)
        self.manifest()

    def test_valid_synthetic_bundle(self):
        self.assertEqual(self.verify()["final_rows"],465)

    def test_metrics_recomputed_even_with_rehashed_manifest(self):
        data=verifier.rows(self.output/"results/metrics_final.csv")
        data[0]["RMSE"]="999"
        write_csv(self.output/"results/metrics_final.csv",data)
        self.manifest()
        with self.assertRaisesRegex(ValueError,"Metric mismatch"): self.verify()

    def test_missing_artifact(self):
        (self.output/"results/models/gru.keras").unlink()
        self.manifest()
        with self.assertRaises(ValueError): self.verify()

    def test_freeze_before_exposure(self):
        self.mutate_json("logs/INFERENCE_STARTED.json",lambda r:r.update(created_at="2026-09-30T01:00:00+00:00"))
        with self.assertRaisesRegex(ValueError,"chronology"): self.verify()

    def test_parameter_mutation(self):
        self.mutate_json("results/hyperparameters_final.json",
                         lambda r:r["models"]["LSTM"]["parameters"].update(units_1=64))
        with self.assertRaisesRegex(ValueError,"parameters changed"): self.verify()

    def test_primary_target_difference_rejected(self):
        path=self.output/"logs/phase3_model_selection_freeze.json"
        r=verifier.read_json(path);r["target"]="Target_Diff";verifier.write_json(path,r)
        self.rehash_freeze();self.manifest()
        with self.assertRaisesRegex(ValueError,"Wrong target"): self.verify()

    def test_wrong_input_package(self):
        with self.assertRaises(ValueError):
            verifier.verify_output(self.output,self.csv,self.notebook,"0"*64)

    def test_artifact_corruption(self):
        (self.output/"results/models/lstm.keras").write_bytes(b"corrupted")
        with self.assertRaisesRegex(ValueError,"integrity"): self.verify()

    def test_duplicate_target_date(self):
        data=verifier.rows(self.output/"results/predictions_final.csv")
        data[1]["target_date"]=data[0]["target_date"]
        write_csv(self.output/"results/predictions_final.csv",data)
        h=verifier.digest(self.output/"results/predictions_final.csv")
        self.mutate_json("logs/FINAL_TEST_EXPOSED.json",lambda r:r.update(prediction_sha256=h))
        self.mutate_json("results/run_manifest.json",lambda r:r["artifact_hashes"].update({"results/predictions_final.csv":h}))
        with self.assertRaisesRegex(ValueError,"row/date"): self.verify()

    def test_zip_path_traversal_and_duplicates(self):
        archive=Path(self.tmp.name)/"bad.zip"
        with zipfile.ZipFile(archive,"w") as z:z.writestr("phase3_output/../../source.csv","unsafe")
        with self.assertRaises(ValueError):verifier.safe_extract(archive,Path(self.tmp.name)/"extract")
        with zipfile.ZipFile(archive,"w") as z:
            z.writestr("phase3_output/file","one");z.writestr("phase3_output/file","two")
        with self.assertRaises(ValueError):verifier.safe_extract(archive,Path(self.tmp.name)/"extract")

    def archive(self):
        archive=Path(self.tmp.name)/"bundle.zip"
        with zipfile.ZipFile(archive,"w") as z:
            for p in self.output.rglob("*"):
                if p.is_file():z.write(p,"phase3_output/"+p.relative_to(self.output).as_posix())
        return archive

    def test_valid_import_preserves_old_failure_inventory(self):
        (self.repo/"results").mkdir()
        verifier.write_json(self.repo/"results/environment.json",{"status":"FAIL"})
        (self.repo/"results/requirements_frozen.txt").write_text("# failure inventory\n")
        before=self.notebook.read_bytes()
        report=verifier.import_bundle(self.archive(),self.repo)
        self.assertTrue(report["metrics_recomputed"])
        self.assertEqual(self.notebook.read_bytes(),before)
        self.assertEqual(verifier.read_json(self.repo/"archive/phase3_local_preflight/environment.json")["status"],"FAIL")
        self.assertFalse(report["commit_created"])

    def test_invalid_import_has_no_destination_writes(self):
        (self.output/"results/models/lstm.keras").write_bytes(b"corrupted")
        with self.assertRaises(ValueError):verifier.import_bundle(self.archive(),self.repo)
        self.assertFalse((self.repo/"results").exists())
        self.assertFalse((self.repo/"logs").exists())

class OperationalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec=importlib.util.spec_from_file_location("phase3_runtime",ROOT/"colab/phase3_runtime.py")
        cls.runtime=importlib.util.module_from_spec(spec);spec.loader.exec_module(cls.runtime)

    def test_exact_canonical_ast_partition(self):
        run=self.runtime.CanonicalRun.__new__(self.runtime.CanonicalRun)
        run.notebook=verifier.read_json(ROOT/"working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb")
        import ast
        for model in ("LSTM","GRU"):
            index,selection,final=run.dl_parts(model)
            self.assertEqual([ast.dump(n) for n in selection+final],[ast.dump(n) for n in run.tree(index).body])
            for call in (n for root in selection for n in ast.walk(root) if isinstance(n,ast.Call)):
                if isinstance(call.func,ast.Attribute) and call.func.attr=="fit":
                    self.assertFalse(any(isinstance(n,ast.Name) and "test" in n.id for n in ast.walk(call)))
        fit,prediction=run.rf_parts()
        self.assertEqual([ast.dump(n) for n in fit+prediction],[ast.dump(n) for n in run.tree(51).body])

    def test_missing_freeze_and_exposure_guards(self):
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)
            with self.assertRaises(ValueError):verifier.validate_freeze(output,[])
            run=self.runtime.CanonicalRun.__new__(self.runtime.CanonicalRun)
            run.output=output
            (output/"logs").mkdir()
            (output/"logs/INFERENCE_STARTED.json").write_text("{}")
            with self.assertRaises(ValueError):run.no_exposure()

    def test_local_bootstrap_is_forbidden(self):
        with self.assertRaises(ValueError):self.runtime.bootstrap(Path("not_created"))

    def test_bootstrap_rechecks_before_upgrading(self):
        from unittest.mock import patch
        from types import ModuleType, SimpleNamespace
        import importlib.metadata
        with tempfile.TemporaryDirectory() as tmp:
            real_path=Path
            state={module:True for module in self.runtime.LIBRARIES.values()}
            state.update(tensorflow=False,keras=False,xgboost=False)
            installs=[]
            def probe(command,**kwargs):
                module=command[-1].removeprefix("import ")
                return SimpleNamespace(returncode=0 if state[module] else 1,stderr="" if state[module] else "missing")
            def version(name):
                if name=="tensorflow":raise importlib.metadata.PackageNotFoundError(name)
                return "already-installed"
            def install(command):
                installs.append(command[3:])
                if "tensorflow" in command:state["tensorflow"]=state["keras"]=True
                if "xgboost" in command:state["xgboost"]=True
                return 0
            google=ModuleType("google");google.__path__=[]
            colab=ModuleType("google.colab");google.colab=colab
            choose_path=lambda p:real_path(tmp) if str(p)=="/content" else real_path(p)
            with patch.dict(sys.modules,{"google":google,"google.colab":colab}), \
                 patch.object(self.runtime.platform,"system",return_value="Linux"), \
                 patch.object(self.runtime,"Path",side_effect=choose_path), \
                 patch.object(self.runtime.subprocess,"run",side_effect=probe), \
                 patch.object(self.runtime.subprocess,"check_call",side_effect=install), \
                 patch.object(self.runtime.subprocess,"check_output",return_value="pip mock"), \
                 patch.object(self.runtime.importlib.metadata,"version",side_effect=version):
                with self.assertRaisesRegex(RuntimeError,"Restart session"):
                    self.runtime.bootstrap(real_path(tmp)/"output")
            self.assertEqual(installs,[["install","tensorflow"],["install","--upgrade","xgboost"]])
            self.assertFalse(any("keras" in command for command in installs))

    def test_checkpoint_context_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            run=self.runtime.CanonicalRun.__new__(self.runtime.CanonicalRun)
            run.output=Path(tmp);run.context="current"
            verifier.write_json(run.output/"logs/checkpoints/selection_LSTM.json",
                                {"context_sha256":"changed","artifacts":{},"payload":{}})
            with self.assertRaisesRegex(ValueError,"Checkpoint inputs/environment"):
                run.load_checkpoint("selection_LSTM")


    def test_pass_export_requires_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):self.runtime.package(Path(tmp),"mock","PASS")

if __name__=="__main__":
    suite=unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    report={"status":"PASS" if result.wasSuccessful() else "FAIL","tests_run":result.testsRun,
            "failures":len(result.failures),"errors":len(result.errors),"fixtures":"synthetic prices and artifacts; temporary directories only",
            "training_executed":False,"canonical_model_inference_executed":False}
    verifier.write_json(ROOT/"logs/phase3ra_mock_validation.json",report)
    sys.exit(0 if result.wasSuccessful() else 1)
