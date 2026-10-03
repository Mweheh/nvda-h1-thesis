<!-- PHASE6R CURRENT -->
# Phase 6R current state — technical PASS (2026-10-04)

Canonical manuscript: working/SKRIPSI_MASTER_NUMBERED_WORKING.docx, SHA a76f593666d33972f70588a769a467c046e362641ac7e8ccb45c257ffea9dcf4. Corresponding PDF v3 SHA f7a0f4af315e885882dd279a8fa6db1473946ed229d7c7c509bf3349f95e7205. Word/PDF: 62/62 pages; complete visual QA: 62/62 (47 direct reviews plus 15 exact-pixel v2 reuses). All six known defects RESOLVED. Four methodology diagrams and eight frozen result figures PASS. All 91 formulas and 132 protected artifacts unchanged; no global style drift. The preserved alternative remains SHA 23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b. Exact release copies and manifest are under release/; details in FINAL_MANUSCRIPT_QA_RECOVERY.md.

NOT administratively sidang-ready: 0 verified complete, 11 unknown, 29 user actions, 9 provisional conditional requirements. Inherited 1.5 spacing, old headings, five-chapter approval and appendix-guidance interpretation require SUPERVISOR / INSTITUTIONAL CONFIRMATION. No scientific-result change, training, renewed reference research or Phase 7.

GitHub backup at packaging: existing private origin Mweheh/nvda-h1-thesis; Phase 5 parent fb972a16de9e606f6fceae062527b62a5d56460c already synced. This PASS release is prepared for exactly one recovery commit and standard main push after the complete-history/addition audit. Resolve the checkpoint by subject Finalize recovered thesis references and sidang manuscript candidate. Backup completion requires local HEAD to equal live origin/main; the final execution report gives those identities after push. Google Drive retains the full-file backup; only its generated upload cache is excluded. GitHub sync does not validate science.
<!-- END PHASE6R CURRENT -->


# Historical failed Phase 6 format audit — not the recovered current state

**Overall gate: FAIL / BLOCKED AT RENDERING.** XML-level repairs are saved; current Word pagination, refreshed lists and all-page visual inspection are not verified. No release candidate exists. Authority is the local2017-rev2guide;2023rev4 governs process, not typography. P locators refer to logs/phase6_sop/20_Panduan Skripsi 2017-rev2.txt. No generic APA/IEEE conversion was imposed.

| Requirement | Observed current state | Status | Repair / evidence |
|---|---|---|---|
| A4; top/left4cm, bottom/right3cm | All7sections match XML dimensions | PASS XML | P119/P137–140; phase6_verification.json |
| TNR12 except thesis title | Paragraph/heading/caption/table styles/runs set12; exact unchanged cover titles14 | PASS XML / VISUAL PENDING | P121/P340; title string verified against Phase 5 |
| General double-spacing | Body and foreword double; scientific table cells double | PASS XML / VISUAL PENDING | P134; cover/approval/abstract/lists/captions/bibliography single |
| Paragraph spacing | Existing paragraph spacing retained unless caption/bibliography repair | UNKNOWN EXACT POINTS | No exact before/after pt requirement found |
| First-line indent at seventh keystroke | Existing1.25cm retained in prose | UNKNOWN EXACT EQUIVALENCE | P149 supplies no cm mapping; do not invent one |
| Justified prose | Body justified; headings/captions/cover maintain separate alignments | PASS XML / VISUAL PENDING | P147 |
| Heading hierarchy | Existing chapter/subheading hierarchy retained; chapter number/title on separate lines, centered bold12 | PASS XML / VISUAL PENDING | P414–421; no scientific title change |
| Front numbering | Lowercase Roman footer, center1.5cm; outer cover excluded via first-page footer, inner title beginsi | PREPARED / RENDER REQUIRED | P151; section0 counterstart0 |
| Chapter numbering | I-/II-/III-/IV-/V- plus Arabic PAGE; reset1 each section; ordinary page upperright, chapter opening bottomcenter | PREPARED / RENDER REQUIRED | P152–154;5chapter sections |
| Caption style | Roman chapter-prefix/hyphen sequence fields,12pt,single,initial capitals excluding function words | PREPARED / RENDER REQUIRED | P193–206; table captionsabove/left, figure captionsbelow |
| Tables | Exact scientific values unchanged;12pt,double; repeated header and no split rows | UNKNOWN PAGE FLOW | P195–197; continuing-table captions must be checked/repaired after reliable render; do not claim all tables fit |
| Figures | Eight frozen result images embedded byte-for-byte; keep image/caption together flags | PASS INTEGRITY / VISUAL PENDING | P205–206; two unverified legacy illustrations removed only from working manuscript, valid theory/equations retained |
| Foreign terms | Selected technical phrases italicized without prose changes; proper names/identifiers preserved | PARTIAL / TERM REVIEW PENDING | P123/P214; no universal term-by-term visual PASS claimed |
| Decimal comma | Full-precision displayed numerical strings use comma; code, versions, DOI and immutable plot bytes preserved | QUALIFIED / REVIEW | P131; frozen plots retain their original dot labels; no scientific figure alteration or blanket format waiver claimed |
| Cover/front matter | Exact UNSRI emblem from local guide PDFp47; outer/inner title pages; draft unsigned approval clearly labelled | PREPARED / VISUAL PENDING | P340–357; signatory version/names/date/signatures remain administrative UNKNOWN |
| Motto/foreword | No motto page title; content retained; foreword double-spaced | PREPARED / VISUAL PENDING | P359–374; one-page foreword is an aspiration, not falsely verified |
| Abstracts | English before Indonesian; each one paragraph,single;190Indonesian/193English words;5keywords each | PASS TEXT/XML / ONE-PAGE CHECK PENDING | P361–371/P707/P710/P720/P723 |
| TOC/table/figure lists | Fresh fields prepared; old continuous-Arabic caches removed | FAIL / REFRESH NOT VERIFIED | P376–389; Word automation failed before final successful field refresh/export; native prefix refresh script remains unverified |
| Bibliography |26entries,alphabetical; every identified author listed; first surname/initials then coauthor initials/surname;single-spaced,hangingcontinuation | PASS CONTENT / WRAPPING PENDING | P424–438;0.75cm indentation is a layout choice, exactfive-space equivalence remains UNKNOWN |
| Appendix list/appendices | Separate list; each appendix startsnewpage; appendix section header/footer have no PAGE fields | PREPARED / VISUAL PENDING | P399/P497–500; appendix-list page-locator ambiguity explicitly escalated |
| Chapter structure/software product | Five-chapter scientific structure preserved; executable notebook exists | UNKNOWN SUPERVISOR APPROVAL | P33/P406–417; user explicitly chose unresolved approval |
| Formal H0/H1 headings | No explicit mandate found; descriptive questions/dugaan retained, no statistical-test acceptance | RESOLVED NARROW FORMAT / GENERAL REVIEW | T12R1/T13R1; no post-hoc test |

The first field-refresh attempt failed at an empty Word bookmark while preparing locator records; that coding error was corrected. Subsequent isolated native startup/ROT/document-moniker attempts stalled before document access. /a and /safe fallback behavior was checked against official Microsoft documentation: https://support.microsoft.com/en-us/word/how-to-troubleshoot-problems-that-occur-when-you-start-or-use-word and https://support.microsoft.com/en-US/Office/lifecycle/open-office-apps-in-safe-mode-on-a-windows-pc. No Office registry/template changes, dependency installation or original-document edits occurred. Only dedicated background instances created for this task were terminated. A normal user-open check is pending.

**Current page count: UNKNOWN. Pages visually inspected for this repaired version:0.** Phase 5's56-page PDF/count is historical and is not reused as Phase 6 evidence. Blank pages, overflow, cropping, split tables, orphan headings, caption separation, page labels, TOC/list alignment and reference/appendix wrapping are mandatory remaining checks. No final Word/PDF appearance is certified.
