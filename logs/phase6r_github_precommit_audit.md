# Phase6R committed-history and proposed-file audit

Status: **PASS**
Precommitbranch: master; HEAD: fb972a16de9e606f6fceae062527b62a5d56460c; committedcheckpoints: 7.
All255reachablecommittedblobs covered by the verified identical-head full-history audit; all816proposedfile paths reviewed, 393newunique payloads scanned; no reliance on .gitignore for history.

## Largest30 committed Git blobs

| SHA1 | Bytes | Paths |
|---|---:|---|
| 40b935106c1c9521a3fa086914f1794fc057333b | 50491030 | results/models/random_forest.joblib |
| a81d03e0bb2873caaed97a47fa03a34798bae0e6 | 44413965 | phase3_output_bundle.zip |
| 4d11ec8ad143e93ae8c0a9397998c2a7ced52536 | 8371565 | SOP Jur TI-20260916T171732Z-1-001.zip |
| fb199f0b1fbd5f7faafae379863752ffc5f9200f | 5892720 | results/model_selection/tuners/kt_lstm/lstm_nvda/trial_2/checkpoint.weights.h5 |
| 7db50d416c192913162e6192ede07f507bd242b5 | 4512368 | results/model_selection/tuners/kt_lstm/lstm_nvda/trial_4/checkpoint.weights.h5 |
| 86e9071cf7d2b5567fbcefc03eb516bf4ba9f192 | 4448880 | results/model_selection/tuners/kt_gru/gru_nvda/trial_2/checkpoint.weights.h5 |
| c50835458cba2b91151da72cc4ce11382d8e284e | 3412592 | results/model_selection/tuners/kt_gru/gru_nvda/trial_4/checkpoint.weights.h5 |
| 76b460f63605e64df010a301b7ff9ff85c9de1d9 | 3133040 | results/model_selection/tuners/kt_lstm/lstm_nvda/trial_7/checkpoint.weights.h5 |
| 34ccd1a05af49b23a84c65f1ad0d8ccdc5f53a4f | 2859632 | results/model_selection/tuners/kt_lstm/lstm_nvda/trial_0/checkpoint.weights.h5 |
| e08aa6faf756c50bda377ab77ef6e97cd775f0b9 | 2371568 | results/model_selection/tuners/kt_gru/gru_nvda/trial_7/checkpoint.weights.h5 |
| d6c22c21579d0b6046f0af1a4cc15698e4b94cdb | 2357842 | SKRIPSI_FINAL_v4.docx |
| 7e57912fa29991f8338af8165c99296683ebdaa1 | 2195821 | SKRIPSI_FINAL_v5.docx, working/SKRIPSI_MASTER_WORKING.docx |
| 254a9c19ddfa5d2dd315539f54690c25651f9cd0 | 2170736 | results/model_selection/tuners/kt_gru/gru_nvda/trial_0/checkpoint.weights.h5 |
| e768b1e4bb8cae6dd15c12e7a12382ad69b2125c | 2101887 | Salinan_dari_ML_Algoritma_Prediksi_NVDA(1).ipynb |
| f7c76aaf3db6ecfea6f975356b42791363324d40 | 1995824 | SKRIPSI_FINAL_v6.docx |
| 377caebf2a3adc1d20ef3f3bcd678f1a0f56556d | 1330088 | working/SKRIPSI_MASTER_WORKING.docx |
| 7b825c73c9f57b4a5f1e99a13c5eb13ac873498e | 949872 | results/model_selection/tuners/kt_lstm/lstm_nvda/trial_6/checkpoint.weights.h5 |
| a06c971b0abd3a2d88f7870145c4b0a33ae38828 | 795760 | results/model_selection/tuners/kt_lstm/lstm_nvda/trial_5/checkpoint.weights.h5 |
| 628ddcce4c15b46a1e01bbefb83fd3f6162d6c9d | 776541 | NVidia_stock_history.csv, colab/input/NVidia_stock_history.csv |
| e6415f094922c20607b616139ef00759ef3e1745 | 742328 | results/models/gru.keras |
| dd26992478ee44f37f96a321f24ba88f994029a2 | 737648 | results/model_selection/tuners/kt_gru/gru_nvda/trial_6/checkpoint.weights.h5 |
| ce07aa536864e9da41764914f560389f96c44b95 | 697828 | results/models/lstm.keras |
| 84c91656f0cda007fe66c83d9b9179d0a485b26f | 693104 | results/model_selection/tuners/kt_lstm/lstm_nvda/trial_1/checkpoint.weights.h5 |
| 82b89a67a0c3830cf5727afa9aeded4bd59d7e24 | 629744 | results/model_selection/tuners/kt_gru/gru_nvda/trial_5/checkpoint.weights.h5 |
| 55049cd146c1c4837a33d168271b8e9e37556132 | 533232 | results/model_selection/tuners/kt_gru/gru_nvda/trial_1/checkpoint.weights.h5 |
| ed4ca3e15c951faf6352c9f65f693719429f6c41 | 407597 | results/phase4/per_date_errors.csv |
| 7ac12de407ba08f38d754ef091da12c5b09949cd | 379860 | results/executed/ML_Algoritma_Prediksi_NVDA_H1_PHASE3_EXECUTED.ipynb |
| 719f5d6ca879899f4c7d1e4db49fa73aa13c5dfa | 304396 | colab/phase3_input_bundle.zip |
| ead09d527911d30a5011e62cf5d0f02e390d2918 | 291269 | figures/phase4/error_over_time.png |
| 52c5a3bb406bf6161253dde6d1cb7d2b92bedf56 | 248121 | ML_Algoritma_Prediksi_NVDA_Fixed.ipynb, working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb |

## Added-file / secret / size gates
>=100MBhistoricalblobs: 0; proposedfiles: 0; redactedsecretcandidates: 0; unreadablecontainers: 0; sensitiveconfigpaths: 0.
LargesthistoricalRFjoblib remains50,491,030bytes: above50decimalMB, below100MB; existingfrozenmodel/checkpointnotebookexecution artifacts are intentionalresearch evidence. Fullgeneratedmodel/archive/output inventories remain in github_push_audit.json; no new training artifactscreatedinrecovery.
Deterministicofflineprovider/literal scan covers fullhistory/proposedfiles and recursiveZIP/OOXML/Keras/PDFtext, does not execute/unpicklemodels or validatekeys online. Secretvaluesneverprinted/stored.
Patternscanlimitations: unknownformats/encodedsecrets mayescape; this is a best-effortaudit.

## Backup separation
Drivefullprojectbackup untouched. Prefer futurebulkmodel/checkpoint/archivefilesinDriveoraseparatelyapprovedlargefile strategy. No automaticremoval/rewrite. GitHubcurrentresearchhistoryremainsexistingPRIVATEorigin. Onlyexactroot.tmp.driveuploadgeneratedchunks ignored.

## Gate
PASS for one authorizedPhase6Rcheckpoint followed by standardpush; audit itself makes no commit/push.
