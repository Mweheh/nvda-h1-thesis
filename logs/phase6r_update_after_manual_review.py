from pathlib import Path
import hashlib,json,re
R=Path('E:/Thesis')
def read(n):return json.loads((R/n).read_text(encoding='utf-8-sig'))
def sha(n):return hashlib.sha256((R/n).read_bytes()).hexdigest()
val=read('logs/phase6r_visual_repairs_validation.json');qa=read('logs/phase6r_manual_pdf_qa.json');diagrams=read('logs/phase6r_diagram_validation.json');push=read('logs/github_initial_push_retry.json');audit=read('logs/github_push_audit.json');wsha=sha('working/SKRIPSI_MASTER_WORKING.docx');assert wsha==val['working_sha256']
backup='Private GitHub initial backup PASS: origin/main verified at fb972a16de9e606f6fceae062527b62a5d56460c. Seven committed checkpoints pushed after full-history audit; no Phase6R uncommitted files were pushed. Initial HTTP408 failure retained; controlled per-command HTTP/1.1 retry succeeded. No history rewrite or Drive deletion. Backup is not scientific validation.'
state=f'''# Phase 6R current state — FAIL / release gates pending

Phase1–5 checkpoints remain preserved. Phase6R continues from recovered Phase5-based manuscript; no restart, model execution, frozen-result alteration or Phase7. NOT sidang-ready.

The user confirmed Word59pages for logs/phase6r_manual_word_export.pdf. Native Word PDF also has59pages, SHA256 {qa['pdf_sha256']}; EVERY page1–59 was visually inspected. All four validated deterministic methodology diagrams and eight frozen result figures are present and readable. TOC57, figures12, tables13 and appendix-list3 entries populated. That PDF FAILS final layout gates: absent page numbers, blank58, three split short tables and appendices sharing a page; two missing word-boundary spaces also found.

Authorized local layout repairs prepared in working DOCX, SHA256 {wsha}: seven scoped sections, native PAGE fields, short-table keep chains, two spaces, separate bibliography/appendix starts. Existing styles/font/1.5-line baseline, 91 formulas, all scientific table values and13 visible image hashes preserved; all125 protected files, seven added inputs and diagram.zip unchanged. Word refresh saved/closed cleanly and reports62pages. Preservation/static checks {val['passed']}/{val['total']}; five native chapter-prefix checks remain FAIL. Disposable numbering/style experiments are under logs only; none applied to working DOCX. A new manual export and EVERY-page review are required after this blocker is resolved.

Remaining release blockers: native chapter-inclusive PAGE/PAGEREF recognition; final repaired PDF and complete visual approval. Administrative blockers remain: five-chapter supervisor approval unresolved;0 administrative requirements verified complete,11 templates/status unknown,29 user actions,9 provisional conditional requirements. Existing guide/caption and appendix-list/page-number ambiguities remain disclosed. No release candidate/manifest, no Phase6R PASS commit.

{backup}
'''
prov=f'''# Phase 6R current provenance — manual PDF reviewed, release pending

Parent/HEAD fb972a16de9e606f6fceae062527b62a5d56460c. Exact Phase5 baseline logs/phase6r_baseline.docx SHA5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e; failed Phase6 archive SHA2bec4d1fb5d5ebc19e5fc2865e3bd4c8c1ea7176e3dde740dc3131c1106621f2. All historical audits/archive snapshots retained.

User-native59page PDF logs/phase6r_manual_word_export.pdf SHA{qa['pdf_sha256']}, corresponding working DOCX SHA9ceb2b7f136fecdf0b38eb6f4e92268e4399c41f809ee5cfc8cd1a5fc1dd8425. Every page reviewed, layout FAIL. User's59page confirmation is authoritative; stale DOCX app.xml Pages=1 is not a current Word page count.

Local visual repairs lineage: pre-repair logs/phase6r_before_visual_repairs.docx SHA9ceb2b7f136fecdf0b38eb6f4e92268e4399c41f809ee5cfc8cd1a5fc1dd8425; prepared0948a4a7a184918fced97ff1612ef51c99c721ab97f21e344f802ddb1e5a53d8; first native ed1477858f3a5e0599437b89fadf2a07f96b5cabf9f807ef3afd16718382e3bd; outline-only native current {wsha}. Native62pages is provisional until user export/full review. logs/phase6r_visual_repairs.json and logs/phase6r_visual_repairs_validation.json preserve exact changes/gates. Disposable chapter-style candidates did not overwrite the working manuscript.

All125 Phase6 protected hashes,7 additional input hashes and diagram.zip67716bb63dbfac4bf6854b254250037bd0677b3f51ae3f5f67d7c87373b2fe77 remain unchanged. Four canonical SVG/PNG pairs validated/inserted with exact hashes in logs/phase6r_diagram_validation.md. Eight frozen Phase4 result plots preserved; original Antigravity sources retained. No DOCX/PDF release hashes/manifest or Phase6R PASS commit yet.

{backup}
'''
for name,body in [('PROJECT_STATE.md',state),('FILE_PROVENANCE.md',prov)]:
 p=R/name;s=p.read_text(encoding='utf-8');assert '<!-- PHASE6R CURRENT -->' in s
 s=re.sub(r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->','<!-- PHASE6R CURRENT -->\n'+body+'<!-- END PHASE6R CURRENT -->',s,count=1,flags=re.S);p.write_text(s,encoding='utf-8')
fmt=f'''# Phase 6R current format state — original PDF FAIL; focused repair pending

User Word59pages matches the first manual Word PDF59pages. All59 pages reviewed visually, with four methodology diagrams and eight result figures readable; all four lists populated. Missing page numbers, blank58, short-table splits, appendix shared-page starts and two missing spaces are actual observed defects, not hypothetical warnings.

Local repairs preserve all existing global styles/fonts/spacing, all formulas/scientific values and images. Current Word62pages after native fields refresh, DOCX SHA{wsha}; final PDF count/visual flow remain pending. Five chapter PAGE/PAGEREF prefixes still fail, so this is not a release PASS. Numbering alternatives are tested only in disposable logs copies.

Current captions remain the recovered Arabic-dot identities; historical Phase6 blanket Roman-caption/font/double-spacing changes below were NOT replayed. Appendix printed-page vs list locator guide conflict remains disclosed. Administrative readiness unproven.
'''
p=R/'FORMAT_AUDIT.md';s=p.read_text(encoding='utf-8');s=re.sub(r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->','<!-- PHASE6R CURRENT -->\n'+fmt+'<!-- END PHASE6R CURRENT -->',s,count=1,flags=re.S);s=s.replace('# Format audit — Phase 6','# Historical failed Phase 6 format audit — not the recovered current state',1);p.write_text(s,encoding='utf-8')
p=R/'FINAL_MANUSCRIPT_QA_RECOVERY.md';prior=R/'logs/phase6r_recovery_report_before_pdf_review.md'
if not prior.exists():prior.write_bytes(p.read_bytes())
report=f'''# PHASE 6R FAIL — chapter page numbering and final export pending

{state}
## Diagram validation and hashes

All four diagrams PASS scientific/code consistency, deterministic SVG/pixel review and pre-insertion checks. Old LSTM variants and workflow diagrams rejected/preserved; generic bagging narrowly correct but replaced with full RF; sliding-window concept retained via redraw. Inserted figures2.1LSTM,2.2RF,3.1workflow,3.2sliding; all8frozen results retained. Credit describes author illustrations based on primary concepts/software, not copied images.

| Diagram | SVG SHA256 | PNG SHA256 |
|---|---|---|
'''
for name,x in diagrams['diagrams'].items():report+=f"| {name} | {x['svg_sha256']} | {x['png_sha256']} |\n"
report+=f'''
## Native lists and pagination

TOC57 / List of Figures12 / List of Tables13 / List of Appendices3 actual entries, confirmed in first manual PDF. Appendix list uses exactly3isolated source headings and native locale-correct semicolon field mapping. Pages in list results will require refresh and matching final visual QA after chapter numbering is solved.

First PDF/Word59 each; EVERY page1–59 visually inspected, FAIL. Repaired native Word62 provisional; no new corresponding PDF yet. Current DOCX SHA{wsha}. First PDF SHA{qa['pdf_sha256']}. No final release paths/hashes/manifest; none created. No Phase6R commit: HEAD fb972a16de9e606f6fceae062527b62a5d56460c. Git status is uncommitted modified/untracked recovery work, captured separately; initial backup excludes it.

## Source integrity

Fixed notebook8767b8a90daf6d97685ca0599dea37d545b46ff6b29e382b18051049cbf60a57; v5source163e7da203c54848c45ebded507c2239fddb85eea04f68ebd053a45d0fc6f708; rawCSVad017c25fff2dacc38a7c4cf0f13daf30bf62bbbe7a520e4bb08a5a83a0cacac; canonicalnotebook931b9cb982af1e53e64eb813224729561e71e250a98d49d3a4ffd65dd187fc3f. All125protected sources/results,7addedsourceinputs and addedZIP match their recorded hashes. Neither scientific validation nor administrative completion follows from GitHub sync.

## Evidence

- logs/phase6r_manual_pdf_qa.json: every-page findings and actual PDF hash/count.
- logs/phase6r_visual_repairs.json: scoped defect-to-change mapping.
- logs/phase6r_visual_repairs_validation.json: current394/399PASS, five native prefix FAIL.
- logs/phase6r_continuation_primary_review.md: primary-source/native evidence and limitations.
- logs/github_push_audit.md/.json and logs/github_initial_push_retry.json: full-history audit and verified backup.

Phase7 not started. NOT sidang-ready. Exactly one PASS commit and release creation remain gated on final manuscript/PDF acceptance.
'''
p.write_text(report,encoding='utf-8')
p=R/'logs/github_push_audit.md';s=p.read_text(encoding='utf-8');marker='## Verified initial backup outcome'
if marker not in s:s+='\n'+marker+'\n\n'+backup+' Remote URL https://github.com/Mweheh/nvda-h1-thesis.git; local master tracks origin/main. Exact push/readback evidence logs/github_initial_push_retry.json. Working tree remains modified/untracked; no Phase6R commit exists.\n';p.write_text(s,encoding='utf-8')
p=R/'DECISIONS.md';s=p.read_text(encoding='utf-8');marker='## Phase6R observed PDF defects: focused local repair'
if marker not in s:s+='\n'+marker+'''

Evidence: Every page of user-native59page PDF inspected; absent PAGE fields, blank58, short tables3.3/4.5/4.6 split, shared appendix starts and two word boundaries. Local SOP chapter/appendix clauses independently reviewed.

Alternatives: Retain observed defects; repeat failed global formatting; repair only specific pagination/numbering/table and word-boundary causes.

Decision: Prepared seven local sections/native PAGE fields, bounded short-table keep chains, two spaces and specific bibliography/appendix starts. Keep all pre-existing styles/font/1.5-line baseline and scientific evidence unchanged. Test numbering recognition only on disposable copies until it passes and is within scope.

Consequences: Current native62pages; first59page PDF no longer validates repaired DOCX. Five native chapter-prefix checks fail; no release/commit. New PDF and every-page review required after resolution.

Status: CONDITIONAL / NOT RELEASE PASS.
''';p.write_text(s,encoding='utf-8')
p=R/'PHASE6_RECOVERY_CHANGESET.md';s=p.read_text(encoding='utf-8');marker='## Continuation after user-native59page PDF review'
if marker not in s:s+='\n'+marker+'\n\nHistorical additions above remain audit trail. Actual appendix list now3entries and four diagrams are inserted/validated; old statements of empty lists/unreplaced LSTM are superseded. logs/phase6r_visual_repairs.json records defect-specific sections/PAGE/table/space/bibliography/appendix edits. No global style normalization, scientific value/formula/image change, source edit or model execution. Native Word62pages; chapter prefix recognition unresolved; disposable tests in logs did not change working. The original59page PDF and all historical reports are preserved.\n';p.write_text(s,encoding='utf-8')
print('Reports updated to actual59page QA,62page pending repair, verified committed-history backup.')
