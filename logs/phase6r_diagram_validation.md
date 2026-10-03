# Phase 6R canonical diagram validation

Status: PASS for all four diagram artifacts BEFORE insertion; manuscript/PDF release is a separate gate.

All coordinates, labels, formulas and arrows are controlled by logs/phase6r_build_canonical_diagrams.py. SVG and 300dpi PNG use the same deterministic primitives; no image generator. Arial and Segoe UI Symbol font hashes and renderer version are recorded in the JSON. Root visually reviewed all four; independent primary review is logs/phase6r_continuation_primary_review.md.

## research_workflow_h1
Purpose / section: 3.1 Desain, Objek, dan Kontrak Peramalan
Source/concept basis: Frozen run_manifest / canonical notebook and protocol
Conceptual checks and canonical-code consistency: Counts, chronological split, internal validation, selection/duration, raw trees, frozen refit, final test and reference baseline verified.
PASS
PNG SHA-256: a42f3c1a141e81041e69824e0e20a983b398a647fdf74ba6b65d23d0d4a45815
SVG SHA-256: 26d8d4ed07cc009c311fb7b088d5b436117f0a17c1d6720b6ffb0c19a3e69e6e

## sliding_window_h1
Purpose / section: 3.4 Definisi Sampel Kanonis dan Representasi
Source/concept basis: Canonical notebook sample construction
Conceptual checks and canonical-code consistency: Rows1..60 to61,2..61 to62,3..62 to63; 60x25; observed trading rows; target outside each window.
PASS
PNG SHA-256: 8f8f742f877ac2cd64bf017a6d0236372921656b8598e93a0ea812f21d055d2a
SVG SHA-256: f29e2f1006b31c9724a8a9dbd25246138608b23836b66bccd4acdf0f6b5bbded

## lstm_cell_verified
Purpose / section: 2.1.4 Algoritma Long Short-Term Memory (LSTM)
Source/concept basis: Hochreiter/Schmidhuber1997; Gers et al.2000; frozen Keras3.13.2 implementation
Conceptual checks and canonical-code consistency: All15 graph dependencies checked; prior carry is input; two products form current carry; independent output gate multiplies tanh(current carry); symbols visibly verified.
PASS
PNG SHA-256: 05b0f519aea1a8ff9297f48098f5c6f56d22e18558a980192f698667a5c629da
SVG SHA-256: 0614fa9bf6995053074eeb051c014c54c20df32d0ce89c97e1f5d36b1b17bcc9

## random_forest_verified
Purpose / section: 2.1.7 Algoritma Random Forest (RF)
Source/concept basis: Breiman2001; scikit-learn1.6.1 documentation/source
Conceptual checks and canonical-code consistency: Bootstrap with replacement, per-split random candidate features on each tree, shared-sample predictions, arithmetic mean, B300/max_features0.7 verified.
PASS
PNG SHA-256: ea53e6ec57fd02cc2b389f24b4f56d1afa6c5248e5da780e7796252c1bc0f21b
SVG SHA-256: 2ca51d5af79c4bf8f404c78c1b9522c86065fa5fa6e42f0536966713e6a5c6f8

## LSTM edge-by-edge verification

| Source | Destination | Role |
|---|---|---|
| z | f | PASS: standard Keras dependency |
| z | i | PASS: standard Keras dependency |
| z | g | PASS: standard Keras dependency |
| cprev | keep | PASS: standard Keras dependency |
| f | keep | PASS: standard Keras dependency |
| i | write | PASS: standard Keras dependency |
| g | write | PASS: standard Keras dependency |
| keep | sum | PASS: standard Keras dependency |
| write | sum | PASS: standard Keras dependency |
| sum | c | PASS: standard Keras dependency |
| c | tanh | PASS: standard Keras dependency |
| tanh | output | PASS: standard Keras dependency |
| z | o | PASS: standard Keras dependency |
| o | output | PASS: standard Keras dependency |
| output | h | PASS: standard Keras dependency |

Primary source URLs: https://github.com/keras-team/keras/blob/v3.13.2/keras/src/layers/rnn/lstm.py ; https://scikit-learn.org/1.6/modules/generated/sklearn.ensemble.RandomForestRegressor.html . Local source: results/run_manifest.json, results/hyperparameters_final.json and canonical notebook (static reads only).

Rejected old LSTM variants and two workflows remain immutable under diagram/. Old bagging is conceptually valid but replaced by full RF illustration. Old sliding concept retained through deterministic redraw. No frozen result figure is replaced.
