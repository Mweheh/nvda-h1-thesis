# Leakage checklist

These are static source findings. Observed code structure is not a completed executed leakage audit.

| Check | Status | Evidence / pending proof |
|---|---|---|
| Old neural temporal target | OBSERVED H+1 | Old cell 14 window excludes target row |
| Old tree same-row target exposure | FAIL | Old cell 13 includes Close; cell 14 y=same-row Close |
| Fixed future target | OBSERVED | Cell12 shift(-1) |
| Outer split chronological | OBSERVED | Cell13 iloc80/20; final holdout not shuffled |
| Outer scaler excludes final-test fitting | OBSERVED | Cell13 fit train/transform test |
| Inner fold-local scaling | OPEN | Shared scalers fitted before CV/neural validation |
| Final test excluded from early stopping | FAIL | Fixed cell 43 test labels in eval_set |
| Final test excluded from hyperparameter selection | PARTIAL | Search uses train; final stopping still selects with test |
| Label availability at cutoff | OPEN | Next-row labels can cross origin-date split boundaries |
| Causal features/price adjustment | OPEN | Trailing/lag code present; dependencies/vendor policy unverified |
| Identical final target dates | STRUCTURAL INTENT | Cell14 shared test rows; runtime target-date manifest absent |
| Test-window history | OBSERVED |59 prior training rows plus progressively observed test features; rolling H+1 rather than single-origin multistep |
| Common approved training target | BLOCKED | Neural Target_Close versus tree Target_Diff |
| Stored outputs match current code | FAIL | Cell20 shape19 features versus code 25 |
| Final holdout never viewed during development | NOT ESTABLISHED | Legacy outputs/test reuse must be acknowledged |
| Persistence/common metrics executed | OPEN | Frozen requirement, no fresh run |
| Export alignment/date preservation | OPEN | Cell62 truncates by minimum length and omits date keys |

No check is repaired in Phase 1. See CODE_WALKTHROUGH.md and DECISIONS.md.
