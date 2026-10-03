# PHASE 6R FAIL — native PDF and all-page review pending

Continuation preserves the failed-document archive and all earlier Phase6/6R audits. Four deterministic diagrams passed independent scientific/pixel/SVG checks before insertion. Static insertion preservation PASS; native post-save checks 368/370 (four failures: empty appendix cached error, field-error guard, PDF completion, clean automation closure). The appendix delimiter was then corrected against the actual en-ID semicolon list separator; native population has not yet been demonstrated.

| Gate | Actual evidence |
|---|---|
| Four diagrams | ALL PASS, exact hashes below and logs/phase6r_diagram_validation.md |
| Insertions | Gambar2.1 LSTM,2.2 Random Forest,3.1 workflow,3.2 sliding window |
| Old pictures | Old LSTM variants/workflows rejected; originals preserved. Bagging narrowly correct but replaced by fuller RF. Sliding concept retained through redraw. |
| Scientific preservation | 125 protected hashes;91 formulas; all existing global styles; scientific tables;8 frozen result plots unchanged |
| Bibliography | Original26 entries unchanged;2 undated version-specific primary software documentation sources added with access date |
| TOC / figures / tables | Native refreshed saved cache:57 /12 /13 actual entries; page placement awaits visual approval |
| Appendix list | Exactly3 scoped source headings. Semicolon repair PASS structurally; current cache still empty, full native update pending |
| Working manuscript SHA256 | 505b1a90d89755af0ed87196b605f419926e226342c2721ea39d1a059eed80b1 |
| Native Word page count | 59 before final semicolon repair/manual refresh; not certified as the eventual final PDF count |
| Current PDF / all-page QA | No PDF produced;0 final pages reviewed. Manual export pending |
| Release | No release DOCX/PDF/manifest or release hashes |
| Commit | NONE new; Phase5 HEAD fb972a16de9e606f6fceae062527b62a5d56460c |
| Administration |0 verified complete;11 unknown/template;29 user actions;9 conditional. Five-chapter supervisor approval unresolved; NOT sidang-ready |

## Accepted diagram hashes

| Diagram | SVG SHA256 | PNG SHA256 |
|---|---|---|
| research_workflow_h1 | 26d8d4ed07cc009c311fb7b088d5b436117f0a17c1d6720b6ffb0c19a3e69e6e | a42f3c1a141e81041e69824e0e20a983b398a647fdf74ba6b65d23d0d4a45815 |
| sliding_window_h1 | f29e2f1006b31c9724a8a9dbd25246138608b23836b66bccd4acdf0f6b5bbded | 8f8f742f877ac2cd64bf017a6d0236372921656b8598e93a0ea812f21d055d2a |
| lstm_cell_verified | 0614fa9bf6995053074eeb051c014c54c20df32d0ce89c97e1f5d36b1b17bcc9 | 05b0f519aea1a8ff9297f48098f5c6f56d22e18558a980192f698667a5c629da |
| random_forest_verified | 2ca51d5af79c4bf8f404c78c1b9522c86065fa5fa6e42f0536966713e6a5c6f8 | ea53e6ec57fd02cc2b389f24b4f56d1afa6c5248e5da780e7796252c1bc0f21b |

## Native limitation and single manual action

Word opened normally, refreshed fields, repaginated and saved59pages. Native export remained at exporting_pdf for more than10minutes without producing a PDF. Only the positively identified task-owned helper/Word processes were stopped after saving. No manuscript content was altered as a timeout workaround.

One manual action was requested: open E:/Thesis/working/SKRIPSI_MASTER_WORKING.docx in Microsoft Word; Ctrl+A,F9 (full list update), save; File>Export>CreatePDF/XPS to E:/Thesis/logs/phase6r_manual_word_export.pdf; record Word page count and close. Review EVERY current PDF page after it is supplied. Do not reuse historical56/69page approval.

Appendix-specific fix: only comma→semicolon in TOC style/level mapping, matching host registry sList. [Microsoft Word implementation specification](https://learn.microsoft.com/en-us/openspecs/office_standards/ms-oi29500/68f1577f-0efe-453b-bad9-cfd69f740b30) explains that the separator can differ from comma. This is a concrete field defect, not a change in global formatting or a claim that the earlier TC syntax was malformed.

No training, tuning, inference, frozen-evidence change or Phase7. GitHub backup is audited separately and does not certify scientific or manuscript validity.
