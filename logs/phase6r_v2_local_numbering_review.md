# Phase 6R v2 local numbering review — 2026-10-03

Scope: delegated read-only local-authority and text/XML review under the research skill. Read the latest user attachment, existing `FACULTY_SOP_AUDIT.md`, `logs/phase6_sop_research.md`, extracted2017guide, numbered/preserved working XML, and v2PDF/text. No bibliography research was rerun, external sources consulted, manuscript/PDF/source edited, model executed, Word opened, or Git action performed. This is not an all-page visual review.

## Exact evidence

- `logs/phase6r_manual_word_export_v2.pdf`: SHA `e14addda8183920d995245c7846e6ccba37de0f9e983ca08fb39aa3491eca4a9`; pypdf independently counts62pages. User confirms native Word62, hence62/62 count agreement.
- `working/SKRIPSI_MASTER_NUMBERED_WORKING.docx`: SHA `cbec22e8a07eee6cbf0cf89b075ba608872e86510a14aa1d2f0d4e0c5c640fb2`.
- `working/SKRIPSI_MASTER_WORKING.docx`: exists, SHA `23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b`. Important characterization: it has seven scoped sections, PAGE fields and plain/reset chapter list values, matching the previously tested62-page intermediate candidate. It is not the original one-section/no-PAGE59-page snapshot. File existence alone must not be reported as proof that the59-page original non-numbered manuscript remains at this exact pathname. Parent must identify the preserved historical snapshot separately, without overwriting either current file.
- `logs/phase6r_v2_pdf_text.txt`: SHA `ac248e67e5276d77775a2141d7c8ab1de95592c966327ed74f468d3e8c795362`;62explicitpageblocks inspected for page labels and chapter/appendix destinations.

Authority: `logs/phase6_sop/20_Panduan Skripsi 2017-rev2.txt`, section3.3, P150–154. Existing local audit establishes the2017guide DOCX/PDF as the available substantive formatting authority; newer2023rev4process SOP does not supply a replacement body-format rule. This does not prove current2026institution-wide ratification beyond the local archive. P markers are extracted source-paragraph locators, not manuscript page numbers.

- P151: front matter uses lowercase Roman i,ii,iii, etc., centered at bottom,1.5cm from bottom.
- P152–153: BAB I onward uses Roman chapter plus Arabic page number, examplesI-1/I-2,II-1/II-2,III-1/III-2; restart each chapter; ordinary pages upper right,3cm from right and1.5cm from top.
- P154: first page of each chapter places its number bottom center,1.5cm from bottom.

The prefix requirement is explicit, not a choice inferred merely from Word's ability to generate it. The formal3.3rule takes precedence for this comparison over template TOC examples using plain numbers. This review verifies extracted labels; coordinate placement and visual readability remain the separate all62-page visual gate.

## Native print versus PAGE cache

The v2PDF text actually contains:

| Physical PDF pages | Extracted printed page labels | Opening destination |
|---|---|---|
|1|none|one existing cover|
|2–13|ii–xiii|front matter, no BAB prefix|
|14–18|I-1–I-5|BAB I at14|
|19–34|II-1–II-16|BAB II at19|
|35–44|III-1–III-10|BAB III at35|
|45–54|IV-1–IV-10|BAB IV at45|
|55–59|V-1–V-5|BAB V at55; bibliography continues this numbering|
|60–62|none|appendices1,2,3start separately|

All46main-page labels are sequential and match their chapter. Native numberedDOCX TOC opening locators are I-1,II-1,III-1,IV-1,V-1, agreeing with the actual PDF destination labels. The numbering XML retains chapStyle1/start1 and plain PAGE fields; shared header/first-footer XML caches still contain2/1. In this exact exported artifact those plain cached values are not evidence of a printed prefix failure: the PDF independently demonstrates the prefixes. Do not fabricate replacement cache strings or reject this correct print result on a cache-only rule. Conversely, correct caches or Word/PDF count agreement alone would not prove visual quality.

The first cover is unprinted but counted as logicali, so approval startsii. GuideP151explicitly numbers an inner title, while P338–344distinguishes outer/inner titles. The user's one-cover/no-front-matter-rebuild constraint is respected by retaining the current one-cover interpretation; do not invent a second title page or claim exact inner/outer-cover approval from this numbering review.

## Appendices: distinguish printed labels from list locators

P497requires every appendix to begin on a new page; v2text confirms appendices1/2/3at physical60/61/62. P500explicitly says appendices have no page numbers. These three pages have no printed page label, consistent with that specific rule.

P399nevertheless asks the appendix list for page locations matching the appendix. Existing audit already records this conflict; its guide appendix-list example omits page numbers. V2native list/TOC locators are6,7,8, not physical60,61,62and not printedV-6/V-7/V-8. They are Word's unprinted logical continuation values. This is not fabricated cache text, but the reader cannot equate them to a visible appendix page label. Record the interpretation explicitly and retain the existing faculty/supervisor ambiguity; do not call these values printed-label agreement.

Available interpretations, without editing during QA: retain logical locators as navigation references while acknowledging their unprinted meaning; or follow the appendix-specific prohibition/example with title/number-only appendix list. Neither simultaneously satisfies a literal reading of both contradictory clauses. Do not invent a new appendix prefix or a new institutional rule to resolve this conflict.

## Existing institutional limits, not new requirements

`FACULTY_SOP_AUDIT.md` already records STR-002as UNKNOWN/SUPERVISOR REVIEW. P406generally describes six chapters including software development; P417also allows IthroughV“atau lebih”with supervisor advice, and guide examples are inconsistent. Keeping the five scientific chapters is not proof that a supervisor approved the organization. Do not manufacture another chapter or claim approval exists.

The same prior audit records FMT-004: P134generally requires double spacing, whereas the recovered prose baseline was1.5. The user ordered minimal recovery, no global normalization, and no changes before completing visual QA. Retain and disclose that baseline limitation; do not silently normalize or equate unchanged spacing with institutional permission for1.5. This is a previously identified limitation, not a new rule introduced by this review.

Current numbered-versus-preserved XML comparison confirms Heading1is the only changed existing style definition. Removing its new numPr leaves the complete Heading1definition identical; no new style is added. Existing fonts, size, spacing, alignment and outline properties match that intermediate baseline. This supports no new global visual-style drift from the built-in chapter-number association, not compliance of every inherited baseline format with the guide. TOCHeadingremains an unused derivative of Heading1and inherits its numbering metadata, as already documented.

## Decision format

**Evidence:** local formalP150–154explicitly requires chapter prefixes; v2PDFtext proves correctI–Vprintedlabels and lower-Romanfrontmatter; appendixprintedlabels are absent. Visual positions/all-pagequality, original59-pagepreservation, explanatory59→62accounting and existing institutional ambiguities remain separate gates.

**Alternative A: non-numbered/plain version.** A genuinely unnumbered version cannot meet explicit3.3page-number rules. Current other working filename is actually a plain/reset-number intermediate, not the original59-page non-numbered snapshot; its plain chapter references do not meet the chapter-prefix requirement either.

**Alternative B: chapter-prefixed numbering.** Supported by the available local authority and by actualv2PDFtext. Select B only after the main team's complete visual QA, destination/list reconciliation, page-growth accounting and institutional-readiness gates pass.

**Decision:** B is the evidence-supported numbering candidate; this reviewer does not authorize release or declare overallPhase6RPASS.

**Reason:** B implements the explicitlocal numbering rule; A's lack of required chapter prefixes offers no institutional advantage. PlainXMLcache values do not contradict B's actual rendered numbering.

**Consequences:** keep both current versions until final verification; accurately identify/archive the rejected historical alternative only after selection; no independent edits to a release copy. Existing five-chapter/1.5spacing and appendix-list interpretation remain disclosed, unapproved limitations. All62pages must still be visually reviewed by the responsible reviewer, and62countagreementalone is insufficient. Under the user's exact gate, any remaining visual/institutional blocker meansPhase6RFAIL: no release-finalization, staging/finalcommit/push, or Phase7. Conditional commit/push authorization applies only after every requiredPhase6Rgate passes.
