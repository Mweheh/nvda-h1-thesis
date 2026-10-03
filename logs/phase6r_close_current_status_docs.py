from pathlib import Path
import json,re,hashlib
R=Path('E:/Thesis');L=R/'logs';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def replace_current(p,text):
 s=p.read_text(encoding='utf-8-sig');pattern=r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->';block='<!-- PHASE6R CURRENT -->\n'+text.strip()+'\n<!-- END PHASE6R CURRENT -->'
 s=re.sub(pattern,lambda m:block,s,count=1,flags=re.S) if re.search(pattern,s,re.S) else block+'\n\n## Historical checkpoint records (superseded by current state above)\n\n'+s
 p.write_text(s,encoding='utf-8')
current='''# Phase 6R current state — technical PASS (2026-10-04)

Canonical manuscript: working/SKRIPSI_MASTER_NUMBERED_WORKING.docx, SHA a76f593666d33972f70588a769a467c046e362641ac7e8ccb45c257ffea9dcf4. Corresponding PDF v3 SHA f7a0f4af315e885882dd279a8fa6db1473946ed229d7c7c509bf3349f95e7205. Word/PDF: 62/62 pages; complete visual QA: 62/62 (47 direct reviews plus 15 exact-pixel v2 reuses). All six known defects RESOLVED. Four methodology diagrams and eight frozen result figures PASS. All 91 formulas and 132 protected artifacts unchanged; no global style drift. The preserved alternative remains SHA 23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b. Exact release copies and manifest are under release/; details in FINAL_MANUSCRIPT_QA_RECOVERY.md.

NOT administratively sidang-ready: 0 verified complete, 11 unknown, 29 user actions, 9 provisional conditional requirements. Inherited 1.5 spacing, old headings, five-chapter approval and appendix-guidance interpretation require SUPERVISOR / INSTITUTIONAL CONFIRMATION. No scientific-result change, training, renewed reference research or Phase 7.

GitHub backup at packaging: existing private origin Mweheh/nvda-h1-thesis; Phase 5 parent fb972a16de9e606f6fceae062527b62a5d56460c already synced. This PASS release is prepared for exactly one recovery commit and standard main push after the complete-history/addition audit. Resolve the checkpoint by subject Finalize recovered thesis references and sidang manuscript candidate. Backup completion requires local HEAD to equal live origin/main; the final execution report gives those identities after push. Google Drive retains the full-file backup; only its generated upload cache is excluded. GitHub sync does not validate science.
'''
for fn in ['PROJECT_STATE.md','FILE_PROVENANCE.md','FORMAT_AUDIT.md']:replace_current(R/fn,current)
p=R/'PROJECT_STATE.md';s=p.read_text();s=s.replace('# Current state — Phase 6 FAIL / rendering blocked','# Historical Phase 6 failed-layout state — superseded by Phase 6R PASS');p.write_text(s,encoding='utf-8')
p=R/'FILE_PROVENANCE.md';s=p.read_text();s=s.replace('## Phase 6 working-only reference/format repair (release blocked)','## Historical Phase 6 working-only repair (release was blocked)').replace('## V3localrepair lineage','## Historical v3 repair state before manual export');s+='''
## Final v3 manual-save and release lineage

Pre-local repair cbec22e8a07eee6cbf0cf89b075ba608872e86510a14aa1d2f0d4e0c5c640fb2 → native repaired 6e6fd48b8fa65f285ecd2ea340dff012fe5516b1f9dec1eb14483bd003cc3ac8 → user manual Word save a76f593666d33972f70588a769a467c046e362641ac7e8ccb45c257ffea9dcf4. Native SEQ field semantics survived complex-to-simple XML normalization; text, tables, formulas, styles, images and geometry are identical. Manual PDF v3 f7a0f4af315e885882dd279a8fa6db1473946ed229d7c7c509bf3349f95e7205 corresponds to this save, 62 pages. Release copies are byte-identical; manifest identity is in logs/phase6r_release_hashes.json. diagram.zip remains 67716bb63dbfac4bf6854b254250037bd0677b3f51ae3f5f67d7c87373b2fe77. Original and scientific hashes remain in the final integrity evidence.
''';p.write_text(s,encoding='utf-8')
replace_current(R/'REFERENCES_AUDIT.md','''# Phase 6R current reference status — recovery PASS

The prior primary-source audit is retained; it was not rerun. The final visible bibliography contains 28 entries: the 26 retained Phase 6 identities plus Keras LSTMCell and scikit-learn RandomForestRegressor implementation references used to credit the verified methodology diagrams. These additions and source limitations were established during the existing recovery. Metadata verification does not imply access to every full text or support for every broad claim.

All four current methodology diagrams pass the preserved conceptual/code/provenance audit; obsolete restored-diagram failures below are historical. The final numbered manuscript and corresponding PDF v3 pass complete 62-page technical QA. Native field refresh and release copies are complete. See FINAL_MANUSCRIPT_QA_RECOVERY.md and logs/phase6r_diagram_validation.json. Administrative and supervisor approvals remain unresolved.
''')
for fn in ['PAPER_WALKTHROUGH.md','SIDANG_QA.md','CLAIM_EVIDENCE_MATRIX.md']:
 replace_current(R/fn,'''# Phase 6R current manuscript checkpoint — technical PASS

Use working/SKRIPSI_MASTER_NUMBERED_WORKING.docx or its exact release/SKRIPSI_SIDANG_CANDIDATE.docx/PDF copies. Word/PDF and complete visual QA are 62/62. All six local defects are resolved; all four methodology diagrams have verified content and credits, and all eight frozen result figures are preserved. The final bibliography has 28 entries (26 retained audit identities plus the two methodology implementation sources). Earlier rendering failures, missing illustrations and 26-entry counts below are historical. No reference research or scientific experiment was rerun for final closure.

The manuscript still reports descriptive frozen results and documented evidence limits. Technical release does not establish administrative sidang readiness or supervisor approval of five chapters, inherited headings/spacing or software-product applicability. See FINAL_MANUSCRIPT_QA_RECOVERY.md and ADMIN_READINESS_CHECKLIST.md. Phase 7 has not started.
''')
 p=R/fn;s=p.read_text();s=s.replace('## Phase 6 current manuscript','## Historical Phase 6 manuscript checkpoint').replace('## Phase 6 current questions and answers','## Historical Phase 6 questions and answers');p.write_text(s,encoding='utf-8')
p=R/'FINAL_MANUSCRIPT_QA.md';s=p.read_text(encoding='utf-8-sig');notice='''> Historical failed Phase 6 layout audit, retained for provenance. The final Phase 6R technical PASS and 62-page v3 QA are in FINAL_MANUSCRIPT_QA_RECOVERY.md. This older report does not describe the current release.\n\n'''
if not s.startswith('> Historical failed Phase 6'):p.write_text(notice+s,encoding='utf-8')
# Bind the updated current reference-status audit; DOCX/PDF and visual evidence stay byte-identical.
p=R/'release/RELEASE_MANIFEST.json';m=json.loads(p.read_text());a=m['reference_audit'];a['sha256']=sha(R/a['path']);a['bytes']=(R/a['path']).stat().st_size;m['bibliography_entries']=28;p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
hashes={fn:sha(R/'release'/fn) for fn in ['SKRIPSI_SIDANG_CANDIDATE.docx','SKRIPSI_SIDANG_CANDIDATE.pdf','RELEASE_MANIFEST.json']};(L/'phase6r_release_hashes.json').write_text(json.dumps(hashes,indent=2)+'\n');print(json.dumps(hashes,indent=2),flush=True)
