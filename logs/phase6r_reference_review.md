# Phase 6R reference/content carry-forward review

Read-only review, 3 October 2026. Sources: Phase 5 text (`logs/phase5_manuscript_text.txt`, `logs/phase6_before_blocks.json`), existing Phase 6 primary-source JSON/research notes and final action ledger. No new browsing, DOCX edit or root-report edit. Primary-source access dates remain **2 October 2026**; this review does not create a new access event. Exact Phase 5 DOCX from commit `fb972a16de9e606f6fceae062527b62a5d56460c`, SHA `5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e`, remains the only recovery base.

## Carry forward: verified references and reconciliation

Use the verified records in `results/phase6/reference_verified_a.json` and `reference_verified_b.json`, with the final bibliography strings in `logs/phase6_manuscript_changes.json` as metadata candidates, not as formatting instructions.

- Correct R002's JMLR record; R021 to the actual He/Levine/Fan/Beemer/Stronach institutional-research paper; R023 to Hartono, J., 2017, edition 11; R026 to Liu Y.-H./He S.-Y./Chen C.-J., ACM ICEME 2024,292-298, DOI10.1145/3691422.3691447; R030 to Javier Oliver Muncharaz, Finance, Markets and Valuation 6(2),137-148, DOI10.46503/ZVBS2781; R035 to Zhafira Oktaviani/Nughthoh Arfawi Kurdhi/Zailan Siri/Elayaraja Aruchunan, IEEE ICAITech 2025,298-303, DOI10.1109/ICAITech66481.2025.11387310. Preserve exact verified title spellings from the JSON.
- R043 is Ansel D'souza's undated Kaggle notebook, not a Yahoo Finance historical-data page. Reattribute that existing bibliography entry and describe the notebook as the cited online provenance pointer in the appendix; do not certify its vendor, CSV version or historical access date. Keep local data/file evidence separate.
- Consolidate confirmed duplicates R010 into R009's underlying work, R024 into R023, R032 into R031; remove R009 as unused after repairing the KerasTuner claim. Retain every original inventory ID and research record.
- After claim repair, the previous justified unused-source removals were R003,R006,R009,R012,R017,R019,R020,R025,R029,R033,R034,R036,R037,R038,R039,R040,R044. Local guide P424 permits omitting uncited sources. Recheck body **and appendix** after recovery; do not delete an entry merely to enforce a count.
- Add only the two necessary NVIDIA corporate FAQ sources (2021,2024), supporting split-event dates/ratios already discussed in Phase 5. The resulting audited selection is 24 old works +2 FAQs =26. D'souza remains cited in the appendix. No new KerasTuner bibliography entry is needed.
- P433 requires every author in bibliography, first author surname/initials, later authors initials/surname. Body P163 permits et al. for >3 authors. Carry the validated name display changes only, without changing paragraph/run properties or globally normalizing fonts/spacing.

## Carry forward: narrow academic claim corrections

Locations below are original Phase 5 zero-based body indices; match exact text anchors before editing. Preserve equations, drawings and surrounding paragraphs.

| Phase 5 location/anchor | Minimal validated change | Evidence |
|---|---|---|
| B189/B402 Oktaviani; table B408 row1 | State NVDA LSTM/Random Forest/KernelSHAP topic; use full verified title. Import no performance numbers. | R035 primary metadata only |
| B190/B403 Muncharaz; table B408 row2 | Normalize Oliver Muncharaz; methods are **LSTM, ETS, ARIMA**, not VAR. Describe the S&P500 context and avoid transferring its error reduction to NVDA H+1. | R030 original PDF pp137-148 |
| B404/table B408 row3 | Liu, He and Chen study **POY price prediction using XGBoost**, not evidence of improved NVDA generalization. | R026 ACM abstract/metadata |
| B405/table B408 row4 | He et al. concerns **institutional research**, not stock-price forecasting; retain method context only. | R021 original paper |
| B231 EMH | Remove NVDA-specific exploitable-pattern/abnormal-return inference; Fischer/Krauss is historical S&P500 direction/strategy context. Malkiel reviews criticism but does not establish NVDA predictability; Lo proposes an adaptive framework. Move Gers mechanism citation to LSTM discussion rather than displaying audit explanations in EMH prose. | R015,R016,R027,R028 |
| B233, starts “Menurut Murphy (1999)” | Keep definition, then: “Dalam penelitian ini, OHLCV diperkaya dengan indikator teknikal melalui rekayasa fitur.” Drop unsupported necessity claim. | R031 metadata + observed study design |
| B280 LSTM | Distinguish original Hochreiter/Schmidhuber LSTM from Gers/Schmidhuber/Cummins forget-gate extension; no universal forecast guarantee. | R022,R016 |
| B319/B333/B334 GRU | Describe update/reset gates; replace literal gate-fusion/guaranteed preserved-performance language with mechanism wording. Use “input sekuens”, not presumed stock-specific evidence. Edit prose nodes only; retain OMML. | R008,R011 |
| B338 ensemble | Remove universal statistically significant bias/variance reduction and blanket independently trained base-model statement. | R013 |
| B350 XGBoost | Cite Chen/Guestrin for regularized objective; say it controls complexity, without claiming always greater overfitting resistance. | R007 original eq2 |
| B365 KerasTuner | Describe actual local RandomSearch use with chronological internal validation; cite Bergstra/Bengio for conditional random-search benefits. Remove Chollet2015 support for KerasTuner and the universal efficiency guarantee. | Frozen configuration/use; R002 |
| B368/B375/B380 metrics | Drop subjective “very strict” RMSE; MAE is linear but not immune to large errors; define MAPE from existing formula, qualify zero/near-zero values, remove unresolved Myer citation and universal cross-asset usefulness. | R018,R042; existing evaluator/formulas |
| B456/B457 split discussion | Add NVIDIA Corporation (2021;2024) citations for 4:1/20 July2021 and10:1/10 June2024; retain vendor-adjustment uncertainty. | Official FAQs |
| B572 appendix provenance | Cite the reattributed D'souza notebook without implying vendor/version certification. | R043 first-party identity |

Replace source-audit sentences in B189/B190/B402-B405/table B408 with normal topic/design descriptions. “Metadata verified”, “full text unavailable”, “bibliographic audit pending” and process history belong in audit reports. Do not replace them with an unverified empirical claim.

## Do not blindly replay

- Global format/style changes, Roman caption renumbering, capitalization passes, cover/logo duplication, abstract reversal, TOC/list rebuilding or cached-content removal. Phase 5 already consistently says “Tabel 3.5 dan 3.6”; the later “III-5/III-6” fix repaired Phase 6's own format change and is unnecessary in recovery.
- Full-precision merged abstracts. User now authorizes sensible rounded prose values; exact values stay in frozen evidence/detailed tables. Preserve scientific meaning/rankings, baseline and limitations. SOP paragraph/keyword requirements need the parent's separate precise justification, not replay of the failed layout.
- The added external KerasTuner/O'Malley entry, “dan kontributor lain”, or historical 2024 access claims not established by the 2026 verification.
- Added supervisor-approval uncertainty and guide interpretation in B225/B517, or the “DRAF HALAMAN PENGESAHAN” audit banner. Keep administrative unknowns/placeholders in the checklist; no claim of signatures/approval.
- Prior deletion of theory figures: unresolved attribution alone did not establish a necessary deletion. Start from Phase 5 relationships, retain images unless a separate validated figure decision authorizes otherwise.
- SOURCE_NOT_FOUND does not mean fabricated. Myer/Rahman/Smith intended sources remain unresolved in preserved evidence; do not substitute Farhadi2025 or unrelated DOI papers. Hartono/Murphy/Wilder full-book passages and Liu/Oktaviani full text were not accessed; metadata verification must not become complete claim verification.

## Process-language cleanup without changing science

B420: remove “audit data Phase4”, retain row-count explanation. B452/B455: describe fixed predictions, aligned dates and reproducible metric computation without “Phase4”, “legacy outputs” or synchronization project language. B435/B519 and abstract limitations: **retain the real prior-exposure limit**, replacing “legacy” with “hasil analisis sebelumnya”; this is a genuine limitation, not merely process jargon. B225/B517: retain descriptive/no inferential H0/H1 conclusion but remove supervisor/guide workflow. B522: retain proposed future dependent-time-series inference and unresolved data-adjustment limits, omit project-finalization/bibliography-status wording. Appendix file references are legitimate reproducibility material; do not mechanically delete them.

## Locator and preservation warnings

The prior late Murphy action claims `body_before=236`, but Phase 5 B236 is equation label **(2.1)**; the actual Murphy paragraph is **B233**. B365 also has two action records: the external O'Malley version is superseded by the later local-use/Bergstra version. Numeric indices and the action ledger must not be replayed without exact Phase 5 anchor matching. Text edits can alter wrapping/pagination; that is not permission to alter styles, fields, images or section structure. These recommendations establish content validity only; Word-native field refresh/export and every-page visual QA remain necessary for Phase6R PASS.

Primary evidence previously accessed: [Chen/Guestrin](https://arxiv.org/abs/1603.02754), [Cho](https://aclanthology.org/D14-1179/), [Dietterich](https://web.engr.oregonstate.edu/~tgd/publications/mcs-ensembles.pdf), [Bergstra/Bengio](https://jmlr.org/papers/v13/bergstra12a.html), [Liu](https://dl.acm.org/doi/10.1145/3691422.3691447), [Oliver Muncharaz original](https://riunet.upv.es/bitstreams/4b750158-d013-4616-b55e-189231dad0c5/download), [Oktaviani metadata](https://api.crossref.org/works/10.1109/ICAITech66481.2025.11387310), [NVIDIA2021](https://investor.nvidia.com/files/doc_downloads/doc_faq/06/21/NVIDIA-2021-Stock-Split-FAQ.pdf), [NVIDIA2024](https://investor.nvidia.com/files/doc_downloads/2024/05/NVIDIA-2024-Stock-Split-FAQ.pdf). Remaining source links, exact metadata and access limitations are preserved in the existing primary-source JSON/research notes.


## Independent recovered-content addendum (3 October 2026)

Inspected recovered DOCX SHA `cb23d8b711a99399845ffc4e3785c86d476203727757fe9c70ba190a1f3ca48f` read-only; the two bibliography/body reconciliation reads had the same SHA. Reviewed `logs/phase6r_changes.json`, the recovery changeset and recommendations above.

- **Reference reconciliation PASS:** 26 actual bibliography entries exactly match the previously verified final metadata strings. Every retained work and both NVIDIA FAQ years have body/appendix context; removed/unresolved source-key search is empty. D'souza remains cited in the appendix. Coauthors are complete and correctly displayed; no external KerasTuner entry, Yahoo Finance misattribution or wrong retained DOI/title was found.
- **Claim scope PASS:** prior-study rows use LSTM/ETS/ARIMA for Oliver Muncharaz, POY for Liu, institutional analytics for He, and topic-only NVDA/KernelSHAP for Oktaviani. Regularization, gates, ensemble benefits and error metrics have the verified qualifications. Split-event evidence does not certify vendor adjustment. Scientific rankings, H+1/60x25/sample counts, rounded abstract values and genuine prior-results exposure limits are unchanged in meaning.
- Removed Phase/Fase/legacy, metadata-verification, bibliographic-audit-pending and supervisor-approval process prose was absent from the body scan. The substantive “Audit Data” heading and defined “sampel kanonis” terminology are not flagged merely because they contain those words. Appendix file references appropriately remain as reproducibility material.
- **One minor residual workflow phrase:** B423 still says “dalam kode yang diperbaiki” (Phase5 B435). Minimal academic wording: “Prosedur ini membatasi seleksi model pada wilayah pre-test, tetapi hasil analisis sebelumnya dan acuan persistence pernah terlihat sebelumnya; evaluasi tidak diklaim sebagai holdout yang sepenuhnya buta.” This removes repair history while preserving the exposure limitation. No source or result change is required.

Final phrase-check SHA: `cb23d8b711a99399845ffc4e3785c86d476203727757fe9c70ba190a1f3ca48f`. This is content/reference review only; Word-native field refresh/export and every-page visual QA are independent gates. No DOCX or root document was edited and no fresh source research was performed.


## Preserved theory-figure attribution check (3 October 2026)

Inspected actual image bytes and adjacent captions read-only at DOCX SHA `a0f0a4425ce4ece068b979cdf9ebeb1a2e763b5e59e2100e2afcdd68c74163e6`. Both image payloads are byte-identical to `logs/phase6r_baseline.docx` (the exact Phase5 baseline).

| Caption / location in inspected snapshot | Package image / SHA-256 | Attribution result |
|---|---|---|
| Gambar 2.1 Arsitektur Blok Sel Memori LSTM; image B271/caption B272 | `rId9 -> word/media/image2.png`; `7e008f3729523bbfa7c89af49746edf5723ed8f37a13da186f01228602a694e3` | **ATTRIBUTION UNRESOLVED** |
| Gambar 2.2 Proses Bagging pada Random Forest; image B331/caption B332 | `rId10 -> word/media/image3.jpeg`; `76762fc9e8e173044145f3e6bd6d9fb2c651040597fa2e25d1b322663e6f46ba` | **ATTRIBUTION UNRESOLVED** |

The LSTM image is a yellow-background vertical flowchart (710x1015); the bagging image is an Indonesian regression/mean-aggregation flowchart (688x775). Neither shows an author, publication, URL or source credit, and neither adjacent caption provides a source. PNG metadata is empty; JPEG has JFIF/ICC color-profile information but no EXIF authorship or source information. The ICC profile's copyright does not establish the image creator.

Preserved `FILE_PROVENANCE.md`, reference audit/candidate metadata and `logs/phase6r_figure_audit.json` establish presence/caption and general method references, not creation or adaptation provenance. A project text/source-code search for distinctive labels (“Dataset Saham Historis”, “Hidden State h_{t-1}”, “LSTM Cell”, “Prediksi Regresi 1”, “Agregasi: Mean/Rata-rata”) found no identified generating source. Bounded live exact-label queries on 3 October2026 also produced no verified exact-image primary-source match; thematically similar LSTM illustrations are insufficient evidence.

Do **not** infer that Hochreiter/Schmidhuber, Gers et al., Breiman or Olah authored either exact graphic because their theory is cited nearby. Do not label either “diolah penulis” without independent authorship/adaptation evidence. Both remain **REQUIRED AND PRESENT** under the restored Phase5 inventory, while source attribution remains unresolved. Confirm original diagram authorship/source or locate a generating file/source record before claiming attribution compliance. No diagram was removed, replaced or edited, and this attribution check does not certify diagram-content accuracy.


Visible configuration-label check: neither diagram states experiment hyperparameters, a window length, feature count, sample count, dates or metric values. LSTM labels are Input x_t, Hidden State h_{t-1}/h_t, Forget/Input/Output Gate, Candidate Cell, Cell State C_{t-1}/C_t, Multiply/Add/Update/Tanh & Multiply. Bagging labels are Dataset Saham Historis; Bootstrap S1/S2/SN; Subset Data1/2/N; Decision Tree1/2/N; Prediksi Regresi1/2/N; Agregasi: Mean/Rata-rata; Prediksi Harga Saham Akhir. The 1/2/N labels index illustrative branches, not the frozen estimator count. No visible H+1 configuration or metric conflict was identified. This generic-label observation does not resolve authorship or certify the schematic's detailed computational accuracy.


## Author clarification and supplied diagram-folder comparison (3 October 2026)

This supersedes the earlier blanket attribution-unresolved finding only to the extent established below. The author clarified that the notebook/ZIP contains **performance plots**, while the two **theory diagrams** were generated with Antigravity in the author's project; the author copied the project diagram folder into `E:/Thesis/diagram`. This is human-confirmed creative-tool provenance, separate from independently verified file identity. No Antigravity generator or chat transcript was supplied/inspected.

### Exact supplied folder inventory

Only these six bitmap files were present recursively; no `.py`, `.mmd`, `.dot`, `.svg`, `.md`, `.txt`, `.json`, `.html`, `.js`, `.ts` or notebook generator/source file was present.

| File relative to `diagram/` | Actual decoded format / dimensions | Bytes | SHA-256 |
|---|---|---:|---|
| diagram_1062599628056995263.png | JPEG,688x775 |47099|76762fc9e8e173044145f3e6bd6d9fb2c651040597fa2e25d1b322663e6f46ba|
| diagram_1101167260800339445.png | JPEG,922x1567 |98477|624080822d37998cd2877f15f829302fc98c08fa2032b9310bc68a78abd2b888|
| diagram_8918313694076199459.png | JPEG,581x1782 |79627|ed2662392505dac6eeab47e2b7b7365602507e4f9de0ba1d86601f20c524bc0c|
| diagram_iterasi_fixed2.png | JPEG,440x526 |27372|aa669da64ec404a7191a9c9ea8b96bce573a049715f72f37f7a6c36a67caa9bb|
| diagram_lstm.png | JPEG,682x1015 |57043|7fdfaf918b0e9de486c37cc2624f4bb5e2608380a6f9f17296e1117759321e70|
| diagram_lstm1.png | PNG,1877x418 |54253|90075c9faeef7d67959931358606ea60f4840345df7eb98ddaa8a71f53378536|

The `.png` suffix on five files does not describe their actual JPEG payload; names/content were left untouched.

### Independently established links to exact Phase5 diagrams

Comparison base was `logs/phase6r_baseline.docx`, SHA `5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e`.

- **Bagging: EXACT FILE LINK VERIFIED.** `diagram/diagram_1062599628056995263.png` is byte-identical to Phase5 `rId10 -> word/media/image3.jpeg`, caption “Gambar 2.2 Proses Bagging pada Random Forest”. SHA `76762fc9e8e173044145f3e6bd6d9fb2c651040597fa2e25d1b322663e6f46ba`; RGB pixel SHA `efdcec5839dc831c5db4b6166f17a75aaa9770e1e005958bec4946311ad45eb9`; RGBA pixel SHA `778478f79ff4eedb9ff7fea2cd586d1663553bf2c54ef44cd6609e7a40f207ef`. Decoded dimensions match688x775, pixel MAE/RMSE0, exact RGB channel fraction1. The local-file connection is proven; Antigravity creation is the author's stated provenance, not metadata-verified generator history.
- **LSTM: EXACT SUPPLIED-FILE LINK NOT ESTABLISHED.** No supplied file matches Phase5 `rId9 -> word/media/image2.png`, caption “Gambar 2.1 Arsitektur Blok Sel Memori LSTM”, by byte hash or decoded RGB/RGBA pixel hash. Embedded PNG is710x1015, SHA `7e008f3729523bbfa7c89af49746edf5723ed8f37a13da186f01228602a694e3`; RGB pixel SHA `79ff09266696c7128f8573de2f344c4acd4fd0a70482e112602a099bfd46b747`; RGBA pixel SHA `9df1f98ef6dca5d4cfb0f2585c125a7cad2eda5b821ba6a3283bc2b5af4424c1`. Visually inspected `diagram_lstm.png` is a related vertical flowchart but682x1015 JPEG with different node positions/labels; it is not an exact match or merely an identical differently encoded bitmap. The author identifies Antigravity/project creation; the supplied files do not independently establish the embedded version's generation trace.

**Full chat is not needed wholesale.** The matched bagging file plus the author's statement establishes the available project-file provenance. For the unmatched LSTM version, a missing exact bitmap or its relevant diagram source/generation record is sufficient additional evidence; only the relevant generation snippet would be useful if no file/source survives. Do not infer external-paper authorship or invent an original/adapted source. No diagram, caption, source file or DOCX was edited; no supplied generator was executed or image redrawn.

### ZIP/notebook retained as separate legacy-output evidence

The exact named archive exists: `E:/Thesis/semua_gambar_skripsi.zip`,1848346 bytes, SHA `673c85ea1f990d1b3a419956322841926f3678f41745d52994e8e59d904e9d8e`. Inspected ZIP members in memory without extraction: `fig_4_1_close_history.png`, `fig_4_2_moving_average.png`, `fig_4_3_volume_return.png`, `fig_4_4_distributions.png`, `fig_4_6_lstm_prediction.png`, `fig_4_7_lstm_scatter.png`, `fig_4_9_gru_prediction.png`, `fig_4_11_xgboost_prediction.png`, `fig_4_13_rf_prediction.png`, `fig_4_14_baseline_prediction.png`, `fig_4_16_ALL_models_comparison.png`, `fig_4_17_metrics_comparison.png`. All12 decoded successfully; zero byte/RGB/RGBA pixel matches to either Phase5 theory image. Their dimensions also differ from both theory targets.

Original notebook `Salinan_dari_ML_Algoritma_Prediksi_NVDA(1).ipynb`,2101887 bytes, SHA `2e2efac000fa7a2bd188a384f137be6c11c4efedf6c626b9676cd0df1dbac0ce`, was parsed as JSON only. Zero-based cell65 statically lists exactly these12 filenames and ZIP-download construction; cached stream output lists their filenames. Cached notebook image outputs provided no byte/pixel match to either theory diagram. Notebook metadata identifies Python/Colab GPU settings, not theory-diagram authorship. This is consistent with the author's corrected statement about performance plots, not proof of a new notebook execution. No notebook/model was run, no output was restored and no frozen result was changed.
