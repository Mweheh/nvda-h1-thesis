from pathlib import Path
import json,re,hashlib
R=Path('E:/Thesis');state=json.loads((R/'logs/phase6r_preconditions.json').read_text());changes=json.loads((R/'logs/phase6r_changes.json').read_text());sha=hashlib.sha256((R/'working/SKRIPSI_MASTER_WORKING.docx').read_bytes()).hexdigest()
def block(file,body):
 p=R/file;s=p.read_text(encoding='utf-8-sig') if p.exists() else '';s=re.sub(r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->\s*','',s,flags=re.S);p.write_text('<!-- PHASE6R CURRENT -->\n'+body.strip()+'\n<!-- END PHASE6R CURRENT -->\n\n'+s,encoding='utf-8',newline='\n')
block('PROJECT_STATE.md','''# Current recovery state — Phase 6R underway

Phase 5 PASS at fb972a16de9e606f6fceae062527b62a5d56460c. The initial Phase 6 reference/content audits largely passed, but its manuscript-formatting attempt FAILED: duplicate cover/logos, empty cached TOC/list fields, global style/spacing drift and lost theory-figure references. User observed a normally opening 69-page document; no repair/protection prompt. That observation is user evidence, not our PDF review.

The failed working document and useful uncommitted audit evidence are preserved under archive/phase6_failed_layout/. The exact Phase 5 Git blob was restored and its expected SHA verified before editing. Validated text/reference changes are recorded in PHASE6_RECOVERY_CHANGESET.md. Global style normalization, new covers, caption conversions and theory-image deletions are not replayed.

Remaining gates: Word-native field refresh/export, matching Word/PDF page counts, all-page visual review, final post-Word numeric/style/source checks and gated release publication. Administrative signatures, dates, similarity evidence, supervisor five-chapter approval and software-product acceptance remain unresolved/user actions in ADMIN_READINESS_CHECKLIST.md. NOT sidang-ready. Phase 7 not started. No training, tuning or inference performed.''')
block('DECISIONS.md','''# Phase 6R recovery decisions

## Restore approved structure before content repair
Evidence: Phase 5 passed 324 checks and all-page visual review; initial Phase 6 failed layout with duplicate cover, empty list fields, style/spacing drift and lost theory-image references. The failed document is archived with its exact hash and the full pre-recovery Git diff/status.
Alternatives: repair the 69-page damaged document in place; reconstruct from v5; restore the exact Phase 5 Git blob.
Decision: restore the exact fb972a16de9e606f6fceae062527b62a5d56460c blob and verify its SHA. Apply only independently validated content/reference changes.
Consequences: original sources/frozen scientific artifacts remain untouched. All package parts except document text are preserved before Word; existing paragraph/run properties and caches are guarded. The failed evidence remains available.
Status: APPLIED; release gate pending.

## Carry reference evidence without copying failed layout or audit prose
Evidence: the primary-source Phase 6 records and independent recovery review justify metadata corrections, limited claims, duplicate/unused-source reconciliation and two corporate split-event FAQs.
Alternatives: replay all Phase 6 edits; discard useful bibliography work; carry only validated corrections with exact text anchors.
Decision: carry the validated 26-entry bibliography and academic claim corrections; keep administrative/source-access uncertainty in audit/checklist documents. Retain the genuine prior-result exposure limitation in academic prose.
Consequences: no invented source/DOI or transferred result; unresolved book/full-text passages remain documented. Theory figures from Phase 5 are retained. Detailed changeset states old/new text, reason, evidence and layout impact.
Status: APPLIED; independent content review and final rendering required.

## Local abstract exceptions only
Evidence: Guide P361–371 requires English before Indonesian and one paragraph; P707/P720 limits 250 words, P710/P723 requires 3–6 keywords, P134 requires single spacing. The user authorizes readable rounded prose.
Alternatives: retain seven-paragraph exact-precision abstracts; replay document-wide Phase 6 formatting; edit only the two abstract bodies/order and keyword text.
Decision: 202-word English and 197-word Indonesian single-paragraph abstracts, five keywords, four-decimal metric displays, two localized line-spacing changes. Detailed tables and frozen CSV retain exact values.
Consequences: baseline fonts, heading sizes, preface position, cover, images, section breaks and all global styles are preserved. English-first order has exact local authority; it is not copied merely because Phase 6 reversed it.
Status: APPLIED; page review pending.

## Publish only after actual Word and visual gates
Evidence: static checks cannot detect clipping, pagination, list-location errors or image cropping; prior Phase 6 had a static pass but failed visible layout.
Alternatives: claim readiness from XML; publish a restored unreviewed copy; require native refresh/export and every-page evidence.
Decision: require Word field refresh, native PDF, matching page counts, every-page review, protected hashes and final numeric/style checks before release/PASS commit.
Consequences: no final candidate or PASS commit before gates pass; administrative readiness stays separate. Phase 7 prohibited.
Status: PENDING.''')
block('FILE_PROVENANCE.md',f'''# Phase 6R current provenance

Parent Phase 5 commit: fb972a16de9e606f6fceae062527b62a5d56460c — Synchronize thesis manuscript with frozen H+1 evidence.

Archived failed manuscript: archive/phase6_failed_layout/SKRIPSI_MASTER_WORKING_PHASE6_FAILED.docx. SHA-256: {state['failed_document_sha256']}.

Restored exact Git baseline: {state['restored_baseline_sha256']}. Baseline evidence: logs/phase6r_baseline.docx. The baseline hash was checked before any content edit.

Pre-Word recovered content SHA-256: {changes['recovered_sha256']}. Current working SHA-256 at this progress record: {sha}. Native Word refresh/export and release hashes remain pending.

The archive manifest inventories all prior uncommitted paths/hashes, copies 98 useful evidence files, and retains the pre-recovery binary Git diff/status. Purely transient rasters/extracted-source duplicate binaries are inventoried without redundant archive copies; existing originals remain present. No prior work was reset/discarded. Protected source/scientific evidence: 125 unchanged at recovery precondition. Final integrity recheck required before publication.''')
block('FORMAT_AUDIT.md','''# Phase 6R current format state

Initial Phase 6 layout FAIL is preserved in archive/phase6_failed_layout. Recovery restores the exact approved Phase 5 layout, with no global normalization. All original image relationships, fields/bookmarks, headers/footers, section breaks, caption numbering and populated list caches survive the pre-Word text edit.

logs/phase6r_style_diff.json records byte-identical global style definitions before Word and exactly two independently justified abstract line-spacing exceptions. Normal remains the Phase 5 value; Heading 1 retains the Phase 5 size. No blanket direct-format overrides introduced.

One cover and one original floating logo are statically confirmed. Eight frozen result figures plus the two Phase 5 theory diagrams remain linked. Abstract order is independently justified by Guide P361–371; no extra title page is introduced.

Native Word refresh/export, page counts and every-page visual QA are pending. Static checks do not certify layout. Other baseline/SOP ambiguities remain in FACULTY_SOP_AUDIT and administrative checklist.''')
block('FINAL_MANUSCRIPT_QA_RECOVERY.md','''# Phase 6R recovery QA

Status: IN PROGRESS — no release candidate or visual PASS.

The archived failure and exact Phase 5 restore are verified. Pre-Word text changes preserve global styles and all unrelated package parts; detailed changeset and static gate are under logs/phase6r_*. Reference/content review is separate from page review.

Required page evidence: cover/logo, approval/statement/motto/preface, English/Indonesian abstracts, populated TOC/figure/table lists and appendix list if required, all five chapters, every theory/result image, captions/tables, bibliography, appendices, pagination/blank/orphan/cropping defects. Word and PDF counts must agree. No page is marked reviewed before it is actually inspected.

Administrative readiness remains unresolved; Phase 7 not started.''')
print('Recovery state, decisions, provenance and pending QA recorded')