# Phase 6R current state — FAIL after complete v2 visual QA (2026-10-03)

Phases1–5 remain frozen. Manual Word export v2 is verified: user-observed Word62 / PDF62; EVERY physical page1–62 visually reviewed. Count agreement is not release acceptance. No manuscript changes in this continuation, no reference research rerun, model execution, scientific-evidence changes or Phase7. NOT sidang-ready.

Actual printed chapter prefixes now PASS the explicit local P150–154 rule: I-1..I-5, II-1..II-16, III-1..III-10, IV-1..IV-10, V-1..V-5. Front ii..xiii; opening chapter labels bottom center and others upper right. The previous XML-cache-only chapter-prefix failures are superseded by this actual PDF evidence.

Remaining release blockers: Tables3.5/3.6 continuation captions absent (pages42/43; local P195–197); missing word spaces on30; new two-line page44; minor TOC2.1.2 title/locator contact on8. Appendix-list logical6/7/8 interpretation remains unresolved, and unchanged1.5 spacing/themed headings are not proof of institutional compliance with the general double-spacing/TNR rules. Five-chapter supervisor approval remains explicitly unresolved.

Preferred numbering candidate is working/SKRIPSI_MASTER_NUMBERED_WORKING.docx, but NO final canonical promotion/release. Both user-authorized working variants remain preserved pending gates. Current other working version is the post-repair62-page intermediate, not the original59-page snapshot; the original59-page DOCX remains logs/phase6r_before_visual_repairs.docx and its original PDF is preserved. No competing final canonical is introduced.

Manual Word save changed numbered DOCX byte hash from validated candidate79beacda... to cbec22e8...; all paragraph texts/table values/math/style definitions/visible media remain unchanged. Only approved Heading1 numbering metadata differs from the59-page baseline style definitions. All125 protected files,7 added inputs and eight frozen result image hashes pass. No global font/spacing drift explains growth: +1 BABIII local table flow, +1 bibliography start, -1 removed blank, +2 separate appendices = +3. The resulting two-line page44 is still a local regression.

One cover/logo, both abstracts, all four populated lists, four validated methodology diagrams and eight frozen results reviewed. Tables3.3/4.5/4.6 are now whole. Administrative state unchanged:0 verified complete,11 unknown template statuses,29 user actions,9 provisional conditional requirements. Approval/signature/date/plagiarism evidence remains unverified.

No release DOCX/PDF/manifest created, no Phase6R final commit/staging/push. Private GitHub backup remains the Phase5 committed history; audit findings do not validate science. See FINAL_MANUSCRIPT_QA_RECOVERY.md and logs/phase6r_v2_validation.json. Phase7 not started.

## Artifact identities and preservation

| Artifact | SHA-256 |
|---|---|
| logs/phase6r_manual_word_export_v2.pdf | e14addda8183920d995245c7846e6ccba37de0f9e983ca08fb39aa3491eca4a9 |
| working/SKRIPSI_MASTER_NUMBERED_WORKING.docx | cbec22e8a07eee6cbf0cf89b075ba608872e86510a14aa1d2f0d4e0c5c640fb2 |
| working/SKRIPSI_MASTER_WORKING.docx, preserved current intermediate | 23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b |
| logs/phase6r_before_visual_repairs.docx, original59-page source | 9ceb2b7f136fecdf0b38eb6f4e92268e4399c41f809ee5cfc8cd1a5fc1dd8425 |
| logs/phase6r_manual_word_export.pdf, original59-page export | 151903eb6ff8f1f6dd196647f816a38e037038567c488e4fdbb8ca9891a7c9a2 |

Word62 is the user's live export confirmation, independently matched to62PDF pages. DOCX app.xml Pages=1 is stale and is not used as a live count. V2PDF Creator/Producer is Microsoft Word LTSC. All 21/21 deterministic preservation/pagination checks pass; these are not visual/institutional PASS gates.

## Gate results

| Gate | Result / evidence |
|---|---|
| All-page visual inspection | COMPLETE62/62, every PNG viewed, not sampled. Page-level record below. |
| One cover / logo | PASS1cover,1intended UNSRI logo, no duplicate title page. |
| Approval / declaration | Visually sane; administrative placeholders and signatures unverified. |
| ABSTRACT / ABSTRAK | Readable single-paragraph abstracts and keyword lines on6/7. |
| TOC |57populated entries; chapter locators visible and main destinations match. Minor title/locator contact on8; appendix references unresolved. |
| List of Figures |12populated distinct entries, readable; actual figures verified. |
| List of Tables |13populated distinct entries, readable; actual tables verified. |
| List of Appendices |3populated entries.6/7/8 are unprinted logical continuation values, not physical60/61/62 or printed labels. NOT destination-label PASS. |
| Chapter numbering | Explicitly supported by local2017guide P150–154, verified visually and text for all46main pages. No front BAB prefixes; no printed appendix numbers per P500. |
| Styles | No unexpected global drift versus recovered baseline; Heading1 font/size/spacing unchanged. Inherited themed headings/1.5 spacing remain, with institutional deviations unresolved. |
| Tables | All13table contents readable, rows/borders intact. Short3.3/4.5/4.6 repaired.3.5/3.6 still need continuing captions per P195–197; FAILinstitutional layout gate. |
| Methodology diagrams |4/4 scientific/code consistency PASS, allrendered with arrows/symbols/credits/captions intact: LSTM24, RF28, workflow36, sliding39. No obsolete Antigravity image in use. |
| Frozen result figures |8/8 intact, exact embedded byte hashes and order verified; readable on48–53. |
| Body / equations |91OMML formulas unchanged and readable; missing spaces on30 and excessive local tail44 remain. No duplicated paragraph block/clipped body/critical orphan heading observed. |
| Bibliography | Existing corrected entries intact, readable57–59; DOI continuation across58/59 disclosed. No bibliography research rerun. |
| Appendices | Three separate starts60/61/62, no blank terminal page; list-number interpretation still needs institutional resolution. |
| Protected scientific/source evidence |125protected +7added sources match, no mutations. Added diagram.zip hash recorded separately. |
| Release / manifest / commit |NOTCREATED: any remaining visual/institutional blocker means FAIL under user gate. |

## Exact59 to62 page accounting

| Region | First PDF physical pages | V2 physical pages | Net pages | Classification / observed cause |
|---|---|---|---:|---|
| Front matter and BAB I-II | 1-34 | 1-34 | +0 | NO NET GROWTH — Chapter III starts physical35 in both PDFs. |
| BAB III | 35-43 | 35-44 | +1 | EXPECTED TABLE REFLOW WITH UNINTENDED LOCAL TAIL — Table3.3 no longer splits39/40, starts whole40. New44 contains only two final prose lines. |
| BAB IV | 44-53 | 45-54 | +0 | EXPECTED INTERNAL PAGINATION CHANGE — Tables4.5/4.6 whole52/53; chapter still10pages. |
| BAB V plus bibliography | 54-57 | 55-59 | +1 | EXPECTED CONTENT/PAGINATION CHANGE — Bibliography formerly starts mid55; now dedicated57. Conclusions remain2pages, bibliography extends section to5pages. |
| Redundant blank page | 58 | none | -1 | EXPECTED CONTENT/PAGINATION CHANGE — Old58 blank, removed; v2 has no blank terminal/interstitial page. |
| Appendices | 59(all3) | 60-62 | +2 | EXPECTED CONTENT/PAGINATION CHANGE — Each appendix now begins separately, consistent with local P497. |

Total +1 +0 +1 -1 +2 = +3 (unchanged1–34 add0). Bibliography content is not counted twice: the old BABV-plus-bibliography region54–57 contains4pages; the new55–59contains5. The fixed start moves bibliography off the last conclusions page. Content remains the same. Table3.3's whole-table move causes chapterIIIreflow; the two-line tail44 is an UNINTENDED FORMAT REGRESSION requiring local correction, although its cause is explained. No global spacing/font change caused growth.

## Numbering selection decision

Evidence: formal local P150–154explicitly requires Roman chapter plus Arabic page, with chapter restarts and distinct opening-page placement; v2PDF prints them correctly. All-page QA now has unresolved visual/institutional defects.

Alternative A: non-numbered/plain version. Preserve current other working version and original59-page source; its absent/plain chapter prefixes do not satisfy the explicit local rule.

Alternative B: chapter-prefixed page numbering. Implements the rule and preserves fonts/spacing, but its current PDF has the blockers above.

Decision: B is preferred for numbering; final canonical selection/release is WITHHELD because v2 does not pass all required gates.

Reason: technical numbering success and62/62count match cannot override remaining table/text/page-flow/institutional defects.

Consequences: neither working file overwritten or moved; rejected-alternative archive/promotion deferred. No competing final canonical manuscripts or independently edited release copies created. Supervisor approval of five chapters stays unresolved as requested.

Status: PHASE6RFAIL; release/manifest/final commit/push withheld; Phase7notstarted.

## Every-page visual evidence

Physical PDF page numbers below are distinct from printed labels and Word logical appendix numbers. Images rendered110dpi and inspected at original resolution in31two-page pairs. Text/XML inspections supplement visual evidence. REVIEWED_NO_NEW_CRITICAL_DEFECT describes the page itself, not institutional or whole-manuscript approval.

| PDF page | Printed label | Page result | Observations |
|---:|---|---|---|
| 1 | none | REVIEWED_NO_NEW_CRITICAL_DEFECT | One cover and one intended UNSRI logo; title readable; no duplicated title page; no printed page number. |
| 2 | ii | REVIEWED_NO_NEW_CRITICAL_DEFECT | Approval page readable; ii centered below. Exam date and signature fields remain administrative placeholders. |
| 3 | iii | REVIEWED_NO_NEW_CRITICAL_DEFECT | Declaration readable; iii below; no accidental BAB prefix. Plagiarism percentage/signatures remain unverified. |
| 4 | iv | REVIEWED_NO_NEW_CRITICAL_DEFECT | Motto/persembahan and start of foreword readable. Large inherited gap before foreword; heading followed by prose, not orphaned. |
| 5 | v | REVIEWED_NO_NEW_CRITICAL_DEFECT | Foreword continuation readable; v below; inherited continuation, no duplicated paragraph block. |
| 6 | vi | REVIEWED_NO_NEW_CRITICAL_DEFECT | English ABSTRACT readable, one paragraph and keywords. Existing heading appearance retained; vi below. |
| 7 | vii | REVIEWED_NO_NEW_CRITICAL_DEFECT | Indonesian ABSTRAK readable, one paragraph and keywords; vii below. |
| 8 | viii | ISSUE_REMAINS | TOC populated. Long2.1.2 title touches II-1 locator without a visible leader/space: minor list-layout defect. |
| 9 | ix | REVIEWED_NO_NEW_CRITICAL_DEFECT | TOC continuation populated, chapter-prefixed destinations visible; no duplicated entries/broken field code. |
| 10 | x | ISSUE_REMAINS | TOC continuation populated. Appendix logical locators6/7/8 have no matching printed appendix labels; interpretation unresolved. |
| 11 | xi | REVIEWED_NO_NEW_CRITICAL_DEFECT | List of Figures populated:12 entries, readable chapter-prefixed destinations, no duplicates. |
| 12 | xii | REVIEWED_NO_NEW_CRITICAL_DEFECT | List of Tables populated:13 entries, readable chapter-prefixed destinations, no duplicates. |
| 13 | xiii | ISSUE_REMAINS | List of Appendices populated:3 distinct entries. Locators6/7/8 are unprinted Word logical values, not physical60/61/62. |
| 14 | I-1 | REVIEWED_NO_NEW_CRITICAL_DEFECT | BAB I opening readable; I-1 bottom center; chapter title intact. |
| 15 | I-2 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 16 | I-3 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 17 | I-4 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 18 | I-5 | REVIEWED_NO_NEW_CRITICAL_DEFECT | I-5 short closing paragraph and chapter-boundary whitespace; inherited layout, not new page inflation. |
| 19 | II-1 | REVIEWED_NO_NEW_CRITICAL_DEFECT | BAB II opening readable; II-1 bottom center; heading and formula symbols intact. |
| 20 | II-2 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 21 | II-3 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 22 | II-4 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 23 | II-5 | REVIEWED_NO_NEW_CRITICAL_DEFECT | II-5 substantial bottom whitespace before large LSTM figure; inherited figure placement, not global spacing drift. |
| 24 | II-6 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Verified LSTM cell diagram readable;15-edge gate/cell topology, arrows and symbols intact; caption/source credit present. |
| 25 | II-7 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 26 | II-8 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 27 | II-9 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 28 | II-10 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Verified Random Forest diagram readable; bootstrap trees and random feature selection per split visible; caption/source credit present. |
| 29 | II-11 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 30 | II-12 | ISSUE_REMAINS | II-12 KerasTuner prose has literal missing boundaries: hasiltersebut and efisiensiataukonfigurasi. Confirmed in DOCX XML. Earlier RMSE/MAE word-space repairs display correctly. |
| 31 | II-13 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 32 | II-14 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 33 | II-15 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed. |
| 34 | II-16 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Table2.1 readable, borders/content intact; II-16 printed; chapter-end flow sane. |
| 35 | III-1 | REVIEWED_NO_NEW_CRITICAL_DEFECT | BAB III opening readable; III-1 bottom center; canonical H+1 contract intact. |
| 36 | III-2 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Canonical research workflow diagram readable, arrows/counts/isolation intact; caption/source present. Whitespace belongs to a large diagram page. |
| 37 | III-3 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Data preparation and Table3.1 readable; sample counts unchanged. |
| 38 | III-4 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Ordered25-feature table and explanatory prose readable; no clipped cells/content. |
| 39 | III-5 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Canonical sample/scaling explanation readable; Table3.3 caption moved with whole table to next page. |
| 40 | III-6 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Table3.3 is whole and readable with caption/header/borders; model-selection prose follows. |
| 41 | III-7 | ISSUE_REMAINS | Table3.5 begins with caption/header and3rows; remaining2rows continue next page. |
| 42 | III-8 | ISSUE_REMAINS | Table3.5 continuation has repeated header but no continuation caption. Table3.6 begins and then splits after10rows. Cells readable, but continuation-caption rule unmet. |
| 43 | III-9 | ISSUE_REMAINS | Table3.6 final2rows have repeated header but no continuation caption. Evaluation formulas/symbols remain readable. |
| 44 | III-10 | ISSUE_REMAINS | III-10 contains only two trailing prose lines at top; excessive new page-tail whitespace from local table reflow. Local flow defect remains. |
| 45 | IV-1 | REVIEWED_NO_NEW_CRITICAL_DEFECT | BAB IV opening readable; IV-1 bottom center; frozen experiment scope intact. |
| 46 | IV-2 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Tables4.1/4.2 readable; numerical configurations unchanged. |
| 47 | IV-3 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Table4.3 frozen metric values readable, no clipping/border loss; evaluation prose intact. |
| 48 | IV-4 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Frozen result figures4.1(actual/prediction) and4.2(RMSE/MAE) readable; captions present. |
| 49 | IV-5 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Frozen result figures4.3(MAPE) and4.4(R2) readable; captions present. |
| 50 | IV-6 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Frozen result figure4.5(DA) readable; origin-aligned DA explanation intact. |
| 51 | IV-7 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Persistence table and frozen result figure4.6(error distribution) readable; baseline clearly labelled. |
| 52 | IV-8 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Table4.5 now whole with caption/header/borders. Frozen result figure4.7(error over time) readable. |
| 53 | IV-9 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Table4.6 now whole with caption/header/borders. Frozen result figure4.8(calendar groups) readable. |
| 54 | IV-10 | REVIEWED_NO_NEW_CRITICAL_DEFECT | IV-10 interpretation and limits readable; no significance or forced-winner claim. |
| 55 | V-1 | REVIEWED_NO_NEW_CRITICAL_DEFECT | BAB V opening readable; V-1 bottom center. Conclusions readable;5.2 has following prose before page break. |
| 56 | V-2 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Limitations/suggestions readable, no orphan heading or duplicated paragraph block. |
| 57 | V-3 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Bibliography begins on dedicated page; entries readable, hanging layout intact; no duplicated block. |
| 58 | V-4 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Bibliography continuation readable; long URLs/entries wrap within margins. Oktaviani entry continues DOI/access lines on59. |
| 59 | V-5 | REVIEWED_NO_NEW_CRITICAL_DEFECT | Final bibliography page readable; DOI/access continuation at top belongs to preceding entry. No source entry lost or duplicated. |
| 60 | none | REVIEWED_NO_NEW_CRITICAL_DEFECT | Appendix1 starts separately with LAMPIRAN heading, readable archive/data-source explanation; no printed appendix page number. |
| 61 | none | REVIEWED_NO_NEW_CRITICAL_DEFECT | Appendix2 starts separately; readable model-selection archive description. Inherited blue heading appearance retained; no printed number. |
| 62 | none | REVIEWED_NO_NEW_CRITICAL_DEFECT | Appendix3 starts separately; code excerpt readable, H+1/diagnostic-only target contract intact. No unexpected blank terminal page or printed number. |

## Evidence and remaining work

- logs/phase6r_v2_pdf_qa.json:62page-level manual observations, PDF metadata and reviewed flags.
- logs/phase6r_v2_validation.json:actual hashes,21deterministic checks,132protected source identities,91math formulas,13embedded image hashes and exact page-growth regions.
- logs/phase6r_v2_local_numbering_review.md:local-authority review only, no renewed reference research.
- logs/phase6r_v2_pdf_text.txt:extracted62pageblocks used for destination/caption checks.
- FACULTY_SOP_AUDIT.md and ADMIN_READINESS_CHECKLIST.md:existing institutional/administrative issues;0complete/11unknown/29action/9conditional remain.
- logs/phase6r_v2_git_verification.json and logs/phase6r_git_status_v2_final.txt:local/remote checkpoint and uncommitted recovery state (captured after report writes).

Next work requires narrowly correcting the identified defects and resolving inherited institutional interpretations within authorized scope, then a corresponding new native Word PDF and every-page QA. This continuation completes the requested validation/report, not a PASS release. No model training/tuning, results changes, Phase7, final commit or new push performed.


## Final Git checkpoint observation —2026-10-03

Final live GitHub check PASS: remote main, cached origin/main and local HEAD all equal fb972a16de9e606f6fceae062527b62a5d56460c (Phase5). No new push. Git diff whitespace check exits0. Working tree remains nonempty uncommitted recovery work; exact git status --short in logs/phase6r_git_status_v2_final.txt. No Phase6Rfinal commit.
