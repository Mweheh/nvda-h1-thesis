from pathlib import Path
import json,re,hashlib,subprocess
R=Path('E:/Thesis');G=Path('C:/Users/fathu/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe')
def load(p):return json.loads((R/p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256((R/p).read_bytes()).hexdigest()
def block(file,body):
 p=R/file;s=p.read_text(encoding='utf-8-sig') if p.exists() else '';s=re.sub(r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->\s*','',s,flags=re.S);p.write_text('<!-- PHASE6R CURRENT -->\n'+body.strip()+'\n<!-- END PHASE6R CURRENT -->\n\n'+s,encoding='utf-8',newline='\n')
v=load('logs/phase6r_partial_post_word_verification.json');state=load('logs/phase6r_preconditions.json');w=sha('working/SKRIPSI_MASTER_WORKING.docx');assert w==v['sha256']
protected=load('logs/phase6_preconditions.json')['sha256'];fail=[p for p,h in protected.items() if p!='working/SKRIPSI_MASTER_WORKING.docx' and sha(p)!=h];assert not fail
added=load('logs/phase6r_added_sources.json')['sha256'];assert all(sha(p)==h for p,h in added.items())
styles=load('logs/phase6r_style_diff.json');assert styles['post_word_status']=='PASS'
checks={x['name']:x for x in v['checks']};lists={k:len(checks['Populated '+k]['detail']) if checks['Populated '+k]['pass'] else 0 for k in ['DAFTAR ISI','DAFTAR GAMBAR','DAFTAR TABEL','DAFTAR LAMPIRAN']}
block('PROJECT_STATE.md',f'''# Current state: PHASE 6R FAIL - release gates incomplete

Phase 5 PASS checkpoint remains fb972a16de9e606f6fceae062527b62a5d56460c. The failed Phase6 manuscript and useful uncommitted evidence were preserved; the exact Phase5 DOCX was restored before validated text/reference corrections. No prior work was reset or discarded.

Current static preservation/content checks: {v['checks_passed']}/{v['checks_total']}; the failed checks concern the empty appendix-list field result, its error message, native PDF/page-count certification and helper clean-close certification. Global styles, 91 mathematical formula contents, scientific tables, 26 audited bibliography entries, all original media and 125 protected source/science artifacts pass. New seven user-supplied provenance inputs are separately frozen.

Additional substantive blocker: the restored LSTM theory image has incorrect cell-state/gating arrows. The source image is preserved, but presence is not correctness. The bagging image is valid for its narrow caption. Both newly supplied workflow diagrams conflict with the canonical scaling/split flow and are not used in the manuscript. Sliding-window illustration is conceptually valid with trading-row qualification. See logs/phase6r_diagram_content_independent.md.

Word refreshed fields and saved the manuscript, but native PDF export never returned; no PDF or verified current Word/PDF page count exists. The task-owned helper was stopped only after verifying that no Word process remained. No current page was visually reviewed. No release candidate/PASS commit created. A local bibliography boundary space lost by Word serialization was restored with xml:space preservation; native re-export remains required.

Administrative readiness UNKNOWN: 0 verified complete, 11 template/status unknown, 29 user action required, 9 conditional/not yet applicable. Five-chapter supervisor approval stays unresolved per user instruction. NOT sidang-ready. Phase 7 not started. No model training, tuning, inference or scientific retuning performed.''')
block('FILE_PROVENANCE.md',f'''# Phase 6R current provenance - incomplete release

Parent checkpoint: fb972a16de9e606f6fceae062527b62a5d56460c - Synchronize thesis manuscript with frozen H+1 evidence. No new commit created.

Failed archive: archive/phase6_failed_layout/SKRIPSI_MASTER_WORKING_PHASE6_FAILED.docx, SHA-256 {state['failed_document_sha256']}.
Exact restored Phase5 baseline: {state['restored_baseline_sha256']}. The Git blob hash was verified before repair; logs/phase6r_baseline.docx retains that exact copy.
Pre-Word content stage: cb23d8b711a99399845ffc4e3785c86d476203727757fe9c70ba190a1f3ca48f.
After required appendix-list preparation: a0f0a4425ce4ece068b979cdf9ebeb1a2e763b5e59e2100e2afcdd68c74163e6.
Native Word save: ea1950bdab3765d5d922a366b9cdcdceefa5aa93f3795c5f7b828ed086ec5e43.
Current working manuscript after one bibliography-space restoration: {w}.
No release DOCX/PDF hashes exist; export and visual gates are incomplete.

The archive manifest preserves 98 useful evidence copies plus original diff/status and inventories prior transient artifacts without deleting them. All 125 previously protected original/scientific artifacts match their initial hashes. logs/phase6r_added_sources.json freezes six user-supplied diagram files and semua_gambar_skripsi.zip; they are additional sources, not substitutes for eight frozen result images.

Human clarification: theory diagrams were generated with Antigravity in the user's project. Bagging has an independently proven exact local-file match. The embedded LSTM variant has no exact supplied-file match. This provenance statement is separate from scientific validation: the LSTM arrows are substantively incorrect. No authorship of these graphics is assigned to cited paper authors. No full chat is required to validate their visible content.''')
block('FORMAT_AUDIT.md',f'''# Phase 6R current format state - visual gate blocked

Exact Phase5 layout restored before surgical content/reference edits. Post-Word guarded/global styles remain semantically identical; Normal remains 1.5 spacing and Heading1 14pt. All image bytes and section properties are unchanged. Only the two independently justified abstract paragraph spacings are changed; the newly required appendix heading/list uses local cloned properties, but its native field result reports no entries and is a remaining blocker. No global formatting normalization or duplicate cover/logo replayed.

One cover and one intended logo pass static checks. All original figure/caption relationships survive. Populated cached list paragraphs: {lists}. English abstract202 words/Indonesian197, one paragraph each and five keywords. These facts do not prove final pagination or clipping.

Word-native PDF export did not complete. Current Word page count UNKNOWN; PDF page count UNAVAILABLE; pages visually reviewed0. Original Phase5 56 pages and failed Phase6 user-observed69 pages are historical, not current counts. Current working manuscript is not a verified release candidate. Restored LSTM image content also fails scientific validation. Phase7 not started.''')
block('DECISIONS.md','''# Phase 6R decisions at stop boundary

## Preserve exact approved layout and validated bibliography
Evidence: Phase5 approved hash; failed Phase6 archived document/diff; independent primary-source review and current static checks.
Alternatives: replay damaged layout; discard audits; restore exact baseline with anchored content changes.
Decision: exact baseline restore, validated26-entry bibliography/qualified claims, local abstract exceptions and required appendix list only.
Consequences: all125 original/scientific artifacts, media, global styles and scientific values remain protected; prior failed work preserved.
Status: APPLIED; release not certified.

## Separate graphic presence, provenance and mathematical correctness
Evidence: user identifies Antigravity creation; bagging exact byte match; independent pixel inspection and frozen-version Keras/scikit-learn primary sources identify LSTM topology defects and workflow scaling conflicts.
Alternatives: accept attractive diagrams; infer accuracy from file identity; validate every arrow and the executed data flow.
Decision: preserved originals; classify LSTM incorrect, bagging correct for narrow caption, supplied workflows incompatible with frozen study, sliding-window concept valid with qualification. No image replacement or unrequested regeneration.
Consequences: LSTM correctness is a release blocker even though image preservation passes. Provenance does not certify scientific content. Full chat unnecessary for these findings.
Status: VALIDATED FAIL for LSTM; correction not performed in this validation request.

## Keep Word/page review gate explicit
Evidence: fields refreshed and document saved; native export did not return, no PDF appeared, verified process inventory showed no WINWORD process. Task-owned helper only was stopped.
Alternatives: reuse a stale PDF; infer pages from DOCX metadata; report the gate incomplete.
Decision: PHASE6R FAIL, no release copies or final PASS commit. User native export is required before all-page review can proceed; correct LSTM content separately before final release.
Consequences: no fabricated page count/visual review; five-chapter supervisor approval and other administrative requirements remain unresolved. Phase7 prohibited.
Status: BLOCKED at native export/visual gate.

## Preserve semantic formulas and repair one serialization space
Evidence: Word removed only lastRenderedPageBreak from one OMML element; all91 formula texts/structure excluding the cached page marker agree. Word also joined Conference/on at a text-node boundary.
Alternatives: treat cached pagination as scientific change; accept malformed reference title; restore only one lost boundary space.
Decision: comparison ignores the native cached page-break marker; restore audited Conference on with xml:space=preserve in the affected text node.
Consequences: no formula, font, paragraph/run property or scientific table changed; local repair requires new native export before final QA.
Status: APPLIED AND STATICALLY VERIFIED; visual gate remains incomplete.''')
block('REFERENCES_AUDIT.md','''# Phase 6R current reference status

Validated Phase6 primary-source audits and unresolved-access evidence are preserved under archive/phase6_failed_layout/evidence and original logs. Current26 bibliography entries reconcile exactly with the audited metadata strings after restoring a single Word-serialization boundary space. Independent review: logs/phase6r_reference_review.md. Unresolved book/full-text claim limits remain; metadata verification does not imply full-text verification.

Theory-image content/provenance audit is separate: logs/phase6r_diagram_content_independent.md. Restored LSTM scientific topology fails; nearby LSTM/RF references are not inferred graphic authors. No release or visual PASS is established.''')
block('CLAIM_EVIDENCE_MATRIX.md','''# Phase 6R additional figure evidence flags

Gambar2.1 LSTM architecture: INCORRECT SCHEMATIC / REQUIRES CORRECTION BEFORE RELEASE. Previous cell state is drawn as an output of forgetting/addition; input/candidate multiplication and output-gate combination are misplaced. Standard Keras equations and exact pixel findings are in logs/phase6r_diagram_content_independent.md. Preservation/provenance does not establish correctness.

Gambar2.2 Proses Bagging pada Random Forest: CORRECT UNDER NARROW BAGGING CAPTION; incomplete as a full RF mechanism. Random feature selection per split must be described if used as full algorithm explanation.

Supplied workflow diagrams: INCOMPATIBLE WITH FROZEN PIPELINE / NOT USED IN CURRENT MANUSCRIPT. Their normalize-before-split order must not be used to claim implemented leakage; the frozen code uses train-only neural scalers and raw tree windows.

Frozen experiment metrics/configurations/conclusions unchanged. Native PDF/current page review incomplete; no manuscript release PASS.''')
report=f'''# PHASE 6R FAIL

As of 3 October2026, validated static/content recovery is preserved, but LSTM theory-image correctness and Word-native PDF/all-page QA gates prevent release. No Phase7 work, model training, tuning, inference, source edits or new commit.

| Required recovery item | Actual result |
|---|---|
|1 Failed-document archive|archive/phase6_failed_layout/SKRIPSI_MASTER_WORKING_PHASE6_FAILED.docx; SHA {state['failed_document_sha256']}|
|2 Exact restored Phase5|SHA {state['restored_baseline_sha256']}; parent fb972a16de9e606f6fceae062527b62a5d56460c|
|3 Validated corrections reapplied|26 audited bibliography entries, qualified literature claims, prior-study scope, academic process-language cleanup, readable one-paragraph abstracts/keywords, explicitly justified English-first order and required appendix list; detailed old/new changeset preserved|
|4 Not replayed|duplicate cover/logo, blanket styles/fonts/spacing, empty cached-list replacement, global caption conversion/renumbering, theory-image deletion, unsupported source substitutions, supervisor uncertainty inserted as scientific prose|
|5 Current manuscript SHA|{w}|
|6 Cover duplication|Static PASS: one cover; current visual QA pending|
|7 Logo duplication|Static PASS: one original logo; current visual QA pending|
|8 Abstracts|English202/Indonesian197 words, one paragraph/five keywords each; two local single-spacing exceptions; no current visual approval|
|9 TOC|Populated cached entries: {lists['DAFTAR ISI']}; native update occurred; current page locations unverified|
|10 List of Figures|Populated cached entries: {lists['DAFTAR GAMBAR']}; no cached list erased|
|11 List of Tables|Populated cached entries: {lists['DAFTAR TABEL']}; appendix list FAILED: no generated entries|
|12 Required figures|All8 frozen result plots and both restored theory images byte-preserved. LSTM content FAIL. Bagging correct for narrow caption. Supplied workflow/sliding figures not used in exact Phase5/current manuscript|
|13 Style regression|Static semantic PASS: all existing global styles retained; Normal1.5/H1 14pt.91 mathematical contents preserved excluding native lastRenderedPageBreak cache. One lost bibliography space repaired locally|
|14 Current Word pages|UNKNOWN; native export helper did not return a certified count. Historical56/69 counts are not current|
|15 Current PDF pages|UNAVAILABLE; no PDF generated|
|16 Every-page review|NOT PERFORMED:0 current pages inspected; release gate FAIL|
|17 Release DOCX/PDF hashes|NOT CREATED; no release manifest or release hashes|
|18 Bibliography/audit preservation|26 exact entries verified; earlier audit evidence archived without discard; source/full-text limitations retained|
|19 Administrative blockers|UNKNOWN readiness;0 verified complete,11 template/status unknown,29 actions,9 conditional. Five-chapter supervisor approval remains unresolved by user instruction; signatures/dates/similarity/registration evidence absent or unverified. NOT sidang-ready|
|20 New commit SHA|NONE. Existing checkpoint fb972a16de9e606f6fceae062527b62a5d56460c - Synchronize thesis manuscript with frozen H+1 evidence|
|21 git status --short|Uncommitted recovery/evidence/input files remain; exact snapshot logs/phase6r_git_status_final.txt. No stage/commit/push/reset|

Current post-save static result: {v['checks_passed']}/{v['checks_total']}; appendix list generation failed (No table of contents entries found); native export/closure certifications also incomplete. Separate LSTM-image correctness is a substantive failure. All125 protected original/science hashes and all7 added source hashes unchanged. Fixed notebook8767b8a90daf6d97685ca0599dea37d545b46ff6b29e382b18051049cbf60a57; v5 source163e7da203c54848c45ebded507c2239fddb85eea04f68ebd053a45d0fc6f708; working notebook931b9cb982af1e53e64eb813224729561e71e250a98d49d3a4ffd65dd187fc3f; CSVad017c25fff2dacc38a7c4cf0f13daf30bf62bbbe7a520e4bb08a5a83a0cacac.

## Exact manual Word action required for export

Open E:\\Thesis\\working\\SKRIPSI_MASTER_WORKING.docx in Microsoft Word. Update all fields (Ctrl+A then F9; choose update entire table when prompted), save, then File > Export > Create PDF/XPS to E:\\Thesis\\logs\\phase6r_manual_word_export.pdf. Record Word's actual page count and close the document. This supplies a native QA PDF only; it does not resolve the LSTM image defect or authorize a PASS/release. Return the page count when the PDF is ready; every current page must then be reviewed.

## How diagram correctness was tested

Individually inspect all6 supplied images and both exact embedded images; trace operands/operators against frozen-version Keras LSTM equations, RF regression bootstrap/random-feature/mean behavior, and the canonical notebook's actual sample/split/scaler flow. Primary citations, exact hashes and local cell locators: logs/phase6r_diagram_content_independent.md. Full Antigravity chat is unnecessary for the visible errors. No diagram/source was overwritten or regenerated.
'''
(R/'FINAL_MANUSCRIPT_QA_RECOVERY.md').write_text(report,encoding='utf-8',newline='\n')
changes=(R/'PHASE6_RECOVERY_CHANGESET.md').read_text(encoding='utf-8');marker='\n## Late verified recovery addendum\n';changes=changes.split(marker)[0]+marker+'''\n- Actual method paragraph (Phase5B435/currentB423): “Prosedur ini membatasi seleksi model dalam kode yang diperbaiki, tetapi hasil analisis sebelumnya dan acuan persistence pernah terlihat sebelumnya; evaluasi tidak diklaim sebagai holdout yang sepenuhnya buta.” -> “Prosedur ini membatasi seleksi model pada wilayah pre-test, tetapi hasil analisis sebelumnya dan acuan persistence pernah terlihat sebelumnya; evaluasi tidak diklaim sebagai holdout yang sepenuhnya buta.” Reason: remove repair-process wording while retaining real prior-exposure limit. Evidence: independent content review. Impact: text wrapping only; all existing properties retained. Status: APPLIED.\n- Single bibliography boundary space after Word save: Conferenceon -> Conference on in Oktaviani conference title. Exact old/new/hash record logs/phase6r_bibliography_space_repair.json. Evidence: audited metadata and serialization diagnostic; xml:space=preserve prevents loss. Impact: one space; no style/property changes. Status: APPLIED/STATIC PASS.\n- Required appendix list: nativeTOC field and3 hidden TC entries added locally with guideP398-400 authority; existing figure/table/contents caches were not replaced. Evidence logs/phase6r_appendix_list.json. Status: native update returned No table of contents entries found.; list generation and page locations unresolved.\n- No LSTM or other diagram edit applied. Independent content validation found restored LSTM topology errors; LSTM scientific correctness remains a release blocker. Original assets preserved.\n- Word removed a lastRenderedPageBreak cache marker within one formula; 91 semantic formulas remain identical. Evidence logs/phase6r_word_serialization_diagnostic.json. Excluded only this cached-pagination marker from the semantic comparison.\n''';(R/'PHASE6_RECOVERY_CHANGESET.md').write_text(changes,encoding='utf-8',newline='\n')
fig=load('logs/phase6r_figure_audit.json');fig['LSTM architecture diagram'].update({'scientific_correctness':'FAIL: wrong cell-state and gate-operation topology','provenance':'Human-confirmed Antigravity; exact supplied variant not matched','audit':'logs/phase6r_diagram_content_independent.md'});fig['Random Forest/bagging diagram'].update({'scientific_correctness':'PASS under narrow bagging caption; incomplete as full RF','provenance':'Human-confirmed Antigravity; exact local-file byte/pixel match','audit':'logs/phase6r_diagram_content_independent.md'});(R/'logs/phase6r_figure_audit.json').write_text(json.dumps(fig,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(R/'logs/phase6r_final_state.json').write_text(json.dumps({'phase6r':'FAIL','manuscript_sha256':w,'protected_sources_checked':len(protected)-1,'added_sources_checked':len(added),'original_integrity':'PASS','global_style_integrity':'PASS','static_checks_passed':v['checks_passed'],'static_checks_total':v['checks_total'],'word_pages':None,'pdf_pages':None,'pages_visually_reviewed':0,'release_created':False,'new_commit':None,'phase7_started':False,'blockers':['LSTM scientific schematic topology incorrect','Native Word PDF export incomplete; verified page count and every-page review unavailable','Appendix list native field failed to collect three TC entries'],'list_cached_paragraph_counts':lists},indent=2)+'\n',encoding='utf-8')
statuspath=R/'logs/phase6r_git_status_final.txt';statuspath.write_text('',encoding='utf-8')
args=[str(G),'-c','safe.directory=E:/Thesis','-c','core.autocrlf=false','-c','core.whitespace=trailing-space,space-before-tab,cr-at-eol']
def git(*a):return subprocess.run(args+list(a),cwd=R,capture_output=True,check=True).stdout
(R/'logs/phase6r_final_git_diff.patch').write_bytes(git('diff','--binary'));status=git('status','--short').decode('utf-8');statuspath.write_text(status,encoding='utf-8');whitespace=git('diff','--check');assert not whitespace
print(json.dumps({'phase6r':'FAIL','sha256':w,'protected_sources':len(protected)-1,'added_sources':len(added),'source_integrity':'PASS','style_integrity':'PASS','static_checks':f"{v['checks_passed']}/{v['checks_total']}",'list_cached_counts':lists,'git_status_lines':len(status.splitlines()),'git_diff_check':'PASS','head':git('rev-parse','HEAD').decode().strip()},ensure_ascii=False));print(git('diff','--stat').decode())