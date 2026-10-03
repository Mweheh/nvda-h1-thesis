from pathlib import Path
import json,hashlib,re
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx'
p=R/'logs/phase6r_continuation_post_word_validation.py';s=p.read_text().replace("added.get('sha256',{}).items()","added['sha256'].items()");p.write_text(s)
exec(compile(s,str(p),'exec'))
sha=hashlib.sha256(W.read_bytes()).hexdigest();v=json.loads((R/'logs/phase6r_diagram_validation.json').read_text());fix=json.loads((R/'logs/phase6r_appendix_locale_fix.json').read_text());rec=json.loads((R/'logs/phase6r_continuation_post_word_validation.json').read_text())
current=f'''# PHASE 6R FAIL — native PDF and all-page review pending

Continuation preserves the failed-document archive and all earlier Phase6/6R audits. Four deterministic diagrams passed independent scientific/pixel/SVG checks before insertion. Static insertion preservation PASS; native post-save checks {rec['passed']}/{rec['total']} (four failures: empty appendix cached error, field-error guard, PDF completion, clean automation closure). The appendix delimiter was then corrected against the actual en-ID semicolon list separator; native population has not yet been demonstrated.

| Gate | Actual evidence |
|---|---|
| Four diagrams | ALL PASS, exact hashes below and logs/phase6r_diagram_validation.md |
| Insertions | Gambar2.1 LSTM,2.2 Random Forest,3.1 workflow,3.2 sliding window |
| Old pictures | Old LSTM variants/workflows rejected; originals preserved. Bagging narrowly correct but replaced by fuller RF. Sliding concept retained through redraw. |
| Scientific preservation | 125 protected hashes;91 formulas; all existing global styles; scientific tables;8 frozen result plots unchanged |
| Bibliography | Original26 entries unchanged;2 undated version-specific primary software documentation sources added with access date |
| TOC / figures / tables | Native refreshed saved cache:57 /12 /13 actual entries; page placement awaits visual approval |
| Appendix list | Exactly3 scoped source headings. Semicolon repair PASS structurally; current cache still empty, full native update pending |
| Working manuscript SHA256 | {sha} |
| Native Word page count | 59 before final semicolon repair/manual refresh; not certified as the eventual final PDF count |
| Current PDF / all-page QA | No PDF produced;0 final pages reviewed. Manual export pending |
| Release | No release DOCX/PDF/manifest or release hashes |
| Commit | NONE new; Phase5 HEAD fb972a16de9e606f6fceae062527b62a5d56460c |
| Administration |0 verified complete;11 unknown/template;29 user actions;9 conditional. Five-chapter supervisor approval unresolved; NOT sidang-ready |

## Accepted diagram hashes

| Diagram | SVG SHA256 | PNG SHA256 |
|---|---|---|
'''
for n,x in v['diagrams'].items():current+=f"| {n} | {x['svg_sha256']} | {x['png_sha256']} |\n"
current+='''
## Native limitation and single manual action

Word opened normally, refreshed fields, repaginated and saved59pages. Native export remained at exporting_pdf for more than10minutes without producing a PDF. Only the positively identified task-owned helper/Word processes were stopped after saving. No manuscript content was altered as a timeout workaround.

One manual action was requested: open E:/Thesis/working/SKRIPSI_MASTER_WORKING.docx in Microsoft Word; Ctrl+A,F9 (full list update), save; File>Export>CreatePDF/XPS to E:/Thesis/logs/phase6r_manual_word_export.pdf; record Word page count and close. Review EVERY current PDF page after it is supplied. Do not reuse historical56/69page approval.

Appendix-specific fix: only comma→semicolon in TOC style/level mapping, matching host registry sList. [Microsoft Word implementation specification](https://learn.microsoft.com/en-us/openspecs/office_standards/ms-oi29500/68f1577f-0efe-453b-bad9-cfd69f740b30) explains that the separator can differ from comma. This is a concrete field defect, not a change in global formatting or a claim that the earlier TC syntax was malformed.

No training, tuning, inference, frozen-evidence change or Phase7. GitHub backup is audited separately and does not certify scientific or manuscript validity.
'''
old=R/'FINAL_MANUSCRIPT_QA_RECOVERY.md';archive=R/'logs/phase6r_previous_recovery_report.md'
if not archive.exists():archive.write_bytes(old.read_bytes())
old.write_text(current,encoding='utf-8')
state=f'''# Current state: PHASE 6R FAIL — final native evidence pending

Four deterministic methodology diagrams PASS and are inserted. Protected125 source/scientific hashes,91 formula contents, all existing global styles/tables, and8 Phase4 result figures are preserved. Audited26 bibliography entries remain exact with2 necessary undated version-specific software documentation additions. See logs/phase6r_diagram_validation.md and FINAL_MANUSCRIPT_QA_RECOVERY.md.

Native Word refreshed/saved59pages before the last appendix delimiter repair;57 mainTOC,12figure and13table entries are cached. Empty appendix list was traced to comma versus host semicolon in the custom-style TOC field and corrected only there. Native3-entry population remains unverified. COM PDF export stalled; one manual full-field refresh/save/PDF action requested. No current final PDF or every-page QA yet. No release and no new commit. Prior Phase5 checkpoint remains fb972a16de9e606f6fceae062527b62a5d56460c.

Administration0verified,11unknown,29user actions,9conditional. Supervisor five-chapter approval unresolved per user instruction. NOT sidang-ready. Phase7 not started. No model runs or scientific retuning.
'''
prov=f'''# Phase 6R current provenance — continuation, release pending

Parent fb972a16de9e606f6fceae062527b62a5d56460c. Historical failed archive2bec4d1fb5d5ebc19e5fc2865e3bd4c8c1ea7176e3dde740dc3131c1106621f2; exact Phase5 baseline5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e retained in logs/phase6r_baseline.docx. Previous recovery/audit snapshots remain preserved, including logs/phase6r_previous_recovery_report.md.

Continuation pre-edit5e3b01ec9748c5d3a071ec26b796d87ab9fec8c557344f5a63c5dfd446b961c9; diagram insertiona24af99cb9b5882f0e9c6eb10eba7a414a722f86e237d4b14d9115c26fbe59ea; native savedae8d4e52a66b20d446ef741ce026d96914e77d40e4b672fff4a8941cadef2604; current after single appendix locale fix{sha}.

Four deterministic SVG/PNG pairs and exact embedded hashes: logs/phase6r_diagram_validation.md, insertion manifest and independent primary review. All125 initial protected files and seven added source inputs unchanged. New diagram.zip SHA67716bb63dbfac4bf6854b254250037bd0677b3f51ae3f5f67d7c87373b2fe77 separately recorded. Old Antigravity originals and failed DOCX retained; no source overwritten. Eight frozen result plots preserved; wrong theory figures replaced in authorized working DOCX only.

No final release DOCX/PDF/hash/manifest/commit. Word59page count precedes last semicolon repair; manual export and all-page QA pending. GitHub history audit and backup state will be recorded separately; synchronization is not scientific validation.
'''
for name,body in [('PROJECT_STATE.md',state),('FILE_PROVENANCE.md',prov)]:
 p=R/name;s=p.read_text(encoding='utf-8');s=re.sub(r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->','<!-- PHASE6R CURRENT -->\n'+body+'<!-- END PHASE6R CURRENT -->',s,count=1,flags=re.S);p.write_text(s,encoding='utf-8')
p=R/'PHASE6_RECOVERY_CHANGESET.md';s=p.read_text(encoding='utf-8');marker='## Continuation: four verified diagrams and locale-specific appendix field'
if marker not in s:s+='\n'+marker+'\n\nSee logs/phase6r_diagram_insertion.json for four exact insertions/captions/credits and two necessary bibliography entries. All pre-existing styles unchanged; add one formatting-equivalent Heading3 clone for exactly3 appendix headings. Appendix TOC first mapped that style, then changed only its separator comma→semicolon under MS-OI29500 and host sList evidence. logs/phase6r_appendix_locale_fix.json records before/after hash. Native population/PDF/all-page approval remain pending; no fabricated cached result or global spacing change.\n';p.write_text(s,encoding='utf-8')
print('Current recovery reports updated; working SHA',sha)