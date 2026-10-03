# Phase 6 independent reference repair review

Reviewed on 2026-10-02, read-only. Scope: reference actions, body/appendix citation reconciliation, primary source claim scope, local bibliography naming rule, and preservation of methodological/result prose. No main manuscript, source data, results, model, graph or history artifact was edited by this reviewer.

## Snapshot

- Manuscript: `working/SKRIPSI_MASTER_WORKING.docx`.
- SHA-256: `7f4b672ac9402584cf579fe37919a6dddd43fdb8331c0e83b738bb29f50990cd`.
- `logs/phase6_manuscript_changes.json` contains 27 intended bibliography entries; all 27 match actual DOCX bibliography text exactly, with no missing or extra entries.
- This snapshot precedes the parent agent's announced removal of the added KerasTuner citation. That announced action would leave 26 bibliography entries (24 retained original works plus two NVIDIA FAQ sources). The count must be reconciled again after that edit.
- Body locations below are zero-based direct OOXML body indices for this snapshot, not page numbers.

## Findings requiring the parent repair

1. **Coauthor display order does not follow the exact local rule.** The local guide, `logs/phase6_sop/20_Panduan Skripsi 2017-rev2.txt`, P433 requires initials followed by surname for the second and subsequent authors; P438 illustrates “Stell, R.G.D. and J.H. Torrie.” Current entries use surname then initials for every author, e.g. “Bergstra, J. dan Bengio, Y.” Preserve verified author identity and author order, but display coauthors as “Y. Bengio”, “C. Guestrin”, etc. P433 also requires all authors without exception. The only open-ended entry is added KerasTuner (“dan kontributor lain”); parent has announced removal of that external citation and retention only as an audited candidate. Body citations with more than three authors may use et al. under P163; that body rule does not shorten bibliography names.
2. **Residual feature-engineering necessity claim, B147.** Murphy's definition of technical analysis is followed by the assertions that raw OHLCV is often insufficient and feature engineering is therefore necessary. No accessed primary Murphy passage establishes that machine-learning necessity. Minimal repair: retain the cited definition, then present indicators as this study's selected representation, e.g. “Dalam penelitian ini, OHLCV diperkaya dengan indikator teknikal melalui rekayasa fitur.” This changes no actual feature, experiment or result.
3. **Missed inline caption reference, B373.** Text reads “Tabel III-5 dan 3.6”; the second reference should be “III-6” for consistency with the caption conversion. This is presentation only.

All three findings were sent directly to the parent agent before this report was saved. They are repair items for the reviewed snapshot, not claims about the parent's later artifact.

## Passed reconciliation and claim-scope checks

- Every retained bibliography key appears in body or appendix. D’souza is explicitly cited at appendix B469 and therefore legitimately remains despite having no main-body citation.
- Removed unused first-author citation keys were searched across body and appendix. No residual Myer, Rahman, Smith, Yahoo Finance, original Jogiyanto key, or erroneous Muncharaz initials remained. Hartono (2017) at B143 matches the consolidated Hartono bibliography entry; confirmed duplicates R024 and R032 are represented by their retained works rather than orphan citations.
- P424 of the local guide states that sources read but not cited need not be included. Removal of unused works therefore has an explicit local basis; their original inventory records must remain preserved. An unresolved intended work was not silently substituted or called fabricated.
- B318 and table B322 correctly limit Liu, He and Chen (2024) to the POY/XGBoost topic. The actual ACM conference authors/year/title/pages/DOI are used. General XGBoost regularization is instead attributed to Chen and Guestrin, with no universal superiority guarantee at B264.
- Oliver Muncharaz (2020), B104/B317 and table B322, uses LSTM, ETS and ARIMA, not VAR. Finance, Markets and Valuation 6(2),137–148 and DOI 10.46503/ZVBS2781 match primary evidence. The source reports improvement in its own design; no percentage is transferred to NVDA H+1.
- Oktaviani's four verified authors, IEEE ICAITech 2025,298–303 and DOI 10.1109/ICAITech66481.2025.11387310 are retained accurately. B103/B316/table B322 explicitly restrict it to topic-level context because primary full text was not accessed; no performance numbers are imported.
- He et al. (2018) is correctly characterized as institutional predictive analytics rather than stock forecasting. No NVDA superiority claim is imported.
- EMH paragraph B145 corrects Malkiel's position, limits Fischer/Krauss to their historical S&P context, and identifies Gers et al. as forget-gate mechanism evidence. It does not claim NVDA abnormal returns or investment utility.
- MAE B289 uses linear penalty and expressly acknowledges large errors; MAPE no longer cites unresolved Myer and is limited by zero/near-zero denominators and the observed nonzero final-test series.
- Hartono/Murphy/Wilder primary book passage access remains incomplete. Bibliographic existence and the named book metadata must not be reported as complete verification of every body claim.
- Both added NVIDIA FAQ PDFs were independently reopened live during this review. Corporate author/year/title and 4:1 split-adjusted trading on 20 July 2021 / 10:1 on 10 June 2024 support B370–371. They do not establish CSV vendor adjustment, dividend/volume semantics, currency or point-in-time availability, and the manuscript expressly preserves those limits.

## Scientific preservation check

Compared 100 nonempty pre-edit blocks from original B411–B522 (methodology, tables, result descriptions, limitations and conclusions) against the current document, excluding the four explicitly repaired bibliographic/administrative paragraphs B456/B457/B517/B522. After normalizing whitespace, decimal comma/dot presentation and chapter/caption notation, all scientific text and table contents were present; the remaining raw mismatch was B459's changed caption references, with no changed scientific values. The abstract's 20 main-model metric values, two persistence values, 60×25 representation, 2321/1856/465 and 1670/186 counts, H+1 target and TimeSeriesSplit(5) design are preserved in the merged abstract. This is preservation evidence; it is not a new execution or independent recomputation.

## Primary evidence reopened for added sources

- [NVIDIA 2021 Stock Split FAQ](https://investor.nvidia.com/files/doc_downloads/doc_faq/06/21/NVIDIA-2021-Stock-Split-FAQ.pdf), pp1–2: official title, ratio and split-adjusted trading date.
- [NVIDIA 2024 Stock Split FAQ – Investors](https://investor.nvidia.com/files/doc_downloads/2024/05/NVIDIA-2024-Stock-Split-FAQ.pdf), pp1–2: official title, ratio and split-adjusted trading date.
- Existing research evidence and exact source accessibility limits are recorded in `logs/phase6_reference_research_b.md` and `results/phase6/reference_verified_b.json`.

## Review outcome

No missing bibliography citation or wrong retained R023–R044 DOI/title was found. The reviewed snapshot requires the three small repairs above and a final count/action reconciliation after the planned KerasTuner removal. Full-text/book access limits and supervisor approval remain explicitly unresolved external boundaries. Visual/pagination QA is outside this reference review.


## Final snapshot reconciliation (first pass)

Read-only snapshot SHA-256 `07267c2c8a3e6375d262b72b8383a82608386d06b29de139c47c32ddee6c50e7` was verified on 2026-10-02.

- Actual bibliography count: 26; expected final JSON bibliography actions: 26. Missing/extra text entries: zero. This is 24 retained original works plus two added NVIDIA FAQ sources.
- All retained keys appear in main body or appendix. No O’Malley/open-ended KerasTuner bibliography entry or dangling external KerasTuner citation remains. No residual Myer/Rahman/Smith/Yahoo Finance/Jogiyanto key was found.
- Murphy necessity repair passes at B147: indicators are this study's design choice, without a predictive or investment guarantee.
- Mixed caption reference repair passes at B369: “Tabel III-5 dan III-6”.
- P433 coauthor ordering passes for all multi-author entries except Oktaviani, which still has “Kurdhi, N.A., Siri, Z. dan Aruchunan, E.”. Required display is “N.A. Kurdhi, Z. Siri dan E. Aruchunan”. This final small mismatch was immediately reported to the parent agent; author identity/order, year/title/venue/pages/DOI are otherwise correct.
- The parent reports 390 static checks passing for scientific tables/formulas/eight scientific figure bytes. That separate gate was not independently rerun by this reference reviewer. Two unverified legacy illustrative figures were removed only from the working manuscript; original documents remain preserved.
- Word automation/render gate remains pending before document access. This reference reconciliation provides no visual/pagination pass.

Snapshot-specific conclusion: citation/bibliography count and repaired semantic claims pass. One remaining bibliography coauthor display correction is needed before P433 can be claimed fully compliant.


## Final closure snapshot

Read-only final SHA-256: `2bec4d1fb5d5ebc19e5fc2865e3bd4c8c1ea7176e3dde740dc3131c1106621f2` (2026-10-02). This supersedes the preceding snapshot-specific repair findings.

- **PASS:** exactly 26 actual bibliography entries and 26 intended JSON entries, with identical complete text sets and no missing/extra entry.
- **PASS:** all 24 retained original source keys and both NVIDIA FAQ years reconcile to main-body or appendix contexts. D’souza remains justified by the appendix citation. No unresolved removed key or external KerasTuner citation remains.
- **PASS:** R035 now reads “Oktaviani, Z., N.A. Kurdhi, Z. Siri dan E. Aruchunan, 2025.”. All multi-author entries retain all verified authors and use initials before surname for second/subsequent authors under P433; no bibliography et al./dkk/open-ended contributor abbreviation remains.
- **PASS:** Murphy paragraph describes feature enrichment as this study's design choice without claiming necessity or a predictive/investment guarantee.
- **PASS:** inline references read “Tabel III-5 dan III-6”.
- No new source research or main-artifact edit was performed in this closure check. Previous primary-text access limitations remain unchanged and are not converted into complete claim verification.
- The parent separately reports 390/390 static checks passing and intact scientific tables, formulas and eight embedded scientific PNG byte payloads. This reviewer did not rerun that independent static gate.

**Reference-reconciliation outcome: PASS for this final snapshot. Overall Phase 6 remains FAIL at the pending rendering gate. No current PDF, page count, visual review, release or commit is claimed. Word-open diagnostic awaits the user; this reference pass does not override that boundary.**
