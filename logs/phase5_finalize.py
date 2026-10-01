"""Finalize Phase5 documentation only after the independent manuscript gate passes."""
from pathlib import Path
import json,hashlib,sys
R=Path('E:/Thesis');pre=json.loads((R/'logs/phase5_pre_edit.json').read_text(encoding='utf-8-sig'));w=R/'working/SKRIPSI_MASTER_WORKING.docx';post=hashlib.sha256(w.read_bytes()).hexdigest();info=json.loads((R/'logs/phase5_word_render.json').read_text(encoding='utf-8-sig'))
passing='--pass' in sys.argv
if passing:
 gate=json.loads((R/'logs/phase5_verification.json').read_text());assert gate['status']=='PASS' and gate['post_sha256']==post
status='PASS' if passing else 'IN VALIDATION'
def read(n):return (R/n).read_text(encoding='utf-8-sig')
def write(n,s):(R/n).write_text(s.rstrip()+'\n',encoding='utf-8',newline='\n')
marker='## Phase 5 — v5 working manuscript scientific synchronization'
s=read('FILE_PROVENANCE.md').split(marker)[0].rstrip()+'\n\n'+marker+'\n\n'
s+=f'''Phase 4 parent commit: `{pre['phase4_parent']}` — Complete scientific audit of frozen H+1 results.

Immutable source: SKRIPSI_FINAL_v5.docx SHA-256 `{pre['working_manuscript_pre_sha256']}`.

Working master pre-edit SHA-256: `{pre['working_manuscript_pre_sha256']}`.

Working master post-edit SHA-256: `{post}`.

The working master was the byte-identical v5 copy at entry; it is the sole DOCX authorized for Phase5 edits. Earlier entries that describe its unchanged v5 hash are historical Phase1–4 records. Original v4/v5/v6 and all source/canonical notebooks, CSV, reference/SOP files, Phase3 artifacts, Phase4 figures/derivatives/control reports remain unchanged. logs/phase5_verification.json records independent hashes.

Lineage: Phase1 c728f88b25cf2139b76dd5d2d503cf322286da01 → Phase2 b64add3be2551da389db623a21ed37ecd872c14b → Phase3 1d77c6fef9452340c32034a178a58eeafa2825df → Phase4 {pre['phase4_parent']} → the single Phase5 local commit with subject **Synchronize thesis manuscript with frozen H+1 evidence**. Its resolved SHA is read from Git after the gate; no self-referential commit hash is embedded in this file.

Phase5 state: **{status}**. Word regenerated fields and exported {info['pages']} pages. Bibliography, faculty hypothesis-heading format and administrative/SOP finalization remain later work. No training/search/inference or new test. Phase6 NOT STARTED; NOT sidang-ready.
'''
write('FILE_PROVENANCE.md',s)
s=read('MANUSCRIPT_SYNC_REPORT.md')
s=s.replace('Gate: pending final structural, rendered-page and source-integrity verification.',f'Gate: **PHASE 5 {status}**. See logs/phase5_verification.json for the independent final checks.')
s=s.replace('Gate: **PHASE 5 IN VALIDATION**.',f'Gate: **PHASE 5 {status}**.')
if '## Final validation' in s:s=s.split('## Final validation')[0].rstrip()
inventory=['working/SKRIPSI_MASTER_WORKING.docx','PROJECT_STATE.md','DECISIONS.md','FILE_PROVENANCE.md','CLAIM_EVIDENCE_MATRIX.md','PAPER_WALKTHROUGH.md','SIDANG_QA.md','MANUSCRIPT_SYNC_REPORT.md','MANUSCRIPT_CLAIM_DIFF.md']+[str(p.relative_to(R)).replace('\\','/') for p in sorted((R/'logs').glob('phase5*'))]
s+='\n\n## Final validation\n\n'+f'Working post-edit SHA-256: `{post}`. Native Word opens the DOCX; {info["pages"]} pages,15 tables,10 inline figures,one TOC,two figure/table lists. Two theory figures and all eight byte-identical Phase4 result PNGs remain. All expected exact metrics/HPs, canonical counts/features and captions are checked independently. Table indentation, metric wrapping, abstract overflow and supervisor-name TOC entries found during rendering were repaired. All rendered pages are inspected at full raster scale; PDF/DOCX/raster hashes bind the review to this version.\n\n'+'Required stale values (dot and comma decimal variants), old neurons/samples, statistical overclaims, old regression anomaly entry and the legacy price quotation are removed. The inherited literature 85% claim is mentioned only as unverified historical context and supplies no new result; this disposition is recorded explicitly. The original bibliography and title/frontmatter text remain unchanged.\n\n'+'Renderer recovery: native Word export succeeded; a prior COM Close cleanup stalled. Its dedicated hidden process was stopped. The final export uses synchronous saves, a fresh temporary directory, and cleanup restricted to the new renderer process. Bundled Poppler uses Library/bin. No final QA PDF/PNGs or arbitrary Word version is added to the repo.\n\n'+'## Files created or updated\n\n'+'\n'.join('- '+x for x in inventory)+'\n'
write('MANUSCRIPT_SYNC_REPORT.md',s)
if passing:
 s=read('PROJECT_STATE.md').replace('**Phase 5 IN VALIDATION**','**Phase 5 PASS**').replace('final validation pending','validated in logs/phase5_verification.json').replace('Working manuscript scientifically synchronized; final validation pending.','Working manuscript scientifically synchronized and validated.')
 write('PROJECT_STATE.md',s)
 s=read('DECISIONS.md').replace('Status: Implemented; final Phase5 gate pending.','Status: Implemented; Phase5 PASS, independently verified before the single local commit.')
 write('DECISIONS.md',s)
# Normalize only new Phase5 text artifacts, never historical frozen logs.
for p in (R/'logs').glob('phase5*'):
 if p.suffix in ['.json','.py','.ps1','.md','.txt']:
  text=p.read_text(encoding='utf-8-sig');text='\n'.join(line.rstrip() for line in text.splitlines())+'\n';p.write_text(text,encoding='utf-8',newline='\n')
if passing:
 s=read('CLAIM_EVIDENCE_MATRIX.md')
 lines=s.splitlines()
 for i,line in enumerate(lines):
  if line.startswith('| C20 |') and i < lines.index('## Phase 5 manuscript locations and resolution'):
   lines[i]='| C20 | Sidang readiness | UNSUPPORTED | Working manuscript scientifically synchronized in Phase5; bibliography/SOP/administrative and defense preparation remain | PROJECT_STATE.md; logs/phase5_verification.json |'
 s='\n'.join(lines)
 if '## Current Phase 5 synchronization claim' not in s:
  s+='\n\n## Current Phase 5 synchronization claim\n\n| Claim | Classification | Manuscript / evidence |\n|---|---|---|\n| Working master matches frozen H+1 methods, selected HPs and metrics | SUPPORTED WITH QUALIFICATION | Abstracts,3.1–3.8,4.1–4.7,5.1–5.3; logs/phase5_verification.json and FILE_PROVENANCE.md. Bibliography/SOP remain later work. |\n| Original sources and frozen Phase3/4 evidence unchanged | SUPPORTED | Independent SHA gate in logs/phase5_verification.json; only working DOCX and authorized docs/logs changed. |\n'
 write('CLAIM_EVIDENCE_MATRIX.md',s)
print('Phase5 provenance/documentation',status,post)
