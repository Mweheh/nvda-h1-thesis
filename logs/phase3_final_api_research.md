# Phase 3 final persistence API research

Scope: read-only Phase 3 evidence interpretation. No model training, fitting, prediction, framework installation, model deserialization, source modification, or Phase 4 analysis was performed for this note.

## Recorded environment and local availability

`results/environment.json` records Python 3.13.15, TensorFlow 2.20.0, Keras 3.13.2, XGBoost 3.4.1, scikit-learn 1.6.1, joblib 1.6.0, NumPy 2.1.3, and SciPy 1.16.3; GPU metadata identifies a Tesla T4. Its library version mapping equals `results/run_manifest.json`'s `environment_versions`. These are inspected run records, not freshly detected local capabilities.

The default local interpreter reports Python 3.14.7. Read-only `importlib.metadata` checks found TensorFlow, Keras, XGBoost, scikit-learn, and joblib absent from that interpreter. No framework imports or installation were attempted. This finding is limited to the default interpreter, not an exhaustive search of every possible environment.

## Primary API findings

- Keras `.keras` archives store configuration, weights, and optimizer state; the documented restore operation is `keras.saving.load_model`. ZIP/CRC/config inspection can check archive structure without reconstructing a model. It cannot prove successful framework deserialization, numerical behavior, or cross-version compatibility. Custom objects may need definitions when loading. [Keras saving guide](https://keras.io/guides/serialization_and_saving/), [Keras load API](https://keras.io/api/models/model_saving_apis/model_saving_and_loading/).
- XGBoost's native model format saved through `save_model` differs from pickle memory snapshots. The documented compatibility promise is older saved models readable by later XGBoost versions; it does not establish forward compatibility with an older loader. JSON parse/schema checks alone are not a `load_model` execution. Preserve the native JSON and recorded version rather than claiming local loading from syntax alone. [XGBoost model IO](https://xgboost.readthedocs.io/en/stable/tutorials/saving_model.html).
- scikit-learn 1.6.1 documents matching package versions for persisted Python models. Loading artifacts across scikit-learn versions is unsupported; NumPy/SciPy differences can also matter. Operating-system portability assumes matching Python/dependencies. Therefore the default Windows interpreter is not an equivalent native-load environment for this run. [scikit-learn 1.6.1 persistence](https://scikit-learn.org/1.6/model_persistence.html).
- Joblib persistence is pickle-based. Loading executes deserialization code, and compatibility across Python versions is not fully supported. A read-only provenance audit should not call `joblib.load` merely to inspect metadata when the frozen environment is unavailable. Hashes prove byte identity against the compared manifest, not that arbitrary artifact contents are safe or executable. [joblib 1.6.0 persistence](https://joblib.readthedocs.io/en/stable/user_guide/persistence.html).

## Evidence interpretation for this repository

`run_manifest.json` records `model_roundtrip_load_checks: true`. The inspected runtime fresh-fit path saves and then calls native loaders for the LSTM/GRU `.keras` files, XGBoost JSON, and Random Forest joblib before inference (`colab/phase3_runtime.py`, lines 461-487). That code path and recorded successful run support reported Colab model-load evidence; the boolean alone is not an independent local deserialization test or a prediction-equivalence assertion.

The fresh-fit DL path saves scaler tuples but does not immediately reload them. Scalers are reloaded in the checkpoint-resume path (lines 451-454). Thus the model-load boolean must not be described as an independent fresh-run scaler load check.

Appropriate final wording: native model artifacts have recorded Colab load checks, while local verification independently checks artifact hashes, container/JSON structure, run provenance, and stored prediction/metric alignment. Independent local native framework loading is not performed because the frozen framework environment is absent. No new inference is needed to verify metrics calculated from already frozen prediction CSVs.

This note does not by itself award Phase 3 PASS. The parent verification must separately establish complete artifact inventory, source integrity, contract/target-date agreement, and metric recomputation. It does not authorize any framework installation or repeated final-test inference.
