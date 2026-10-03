from pathlib import Path
from hashlib import sha256
import json,shutil,re
R=Path('E:/Thesis');L=R/'logs';load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'));sha=lambda p:sha256(p.read_bytes()).hexdigest()
integrity=load(L/'phase6r_v3_manual_save_integrity.json');assert integrity['status']=='PASS', 'Manual-save gate failed'
q=load(L/'phase6r_v3_pdf_qa.json');assert q['all62rendered'] and len(q['pages'])==62
D=R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx';P=L/'phase6r_manual_word_export_v3.pdf';assert sha(D)==q['DOCX_sha256'] and sha(P)==q['PDF_sha256']
reviewed=[4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,27,28,29,30,32,33,34,35,37,38,41,42,43,44,45,50,51,54,55,56,57,58,59,60,61,62];assert reviewed==q['changed_pages']
notes={4:'Inherited motto/foreword gap preserved; no new clipping.',5:'Foreword continuation readable; administrative names/date remain unverified.',6:'English abstract fully readable.',7:'Indonesian abstract fully readable.',8:'2.1.2 title wraps cleanly and locator II-1 is separate.',9:'TOC chronological page locators refreshed; no duplicate entry.',10:'Appendix portion native title-only entries; one intentional field separator, no duplicate title.',11:'All12 figure-list entries readable and chapter-prefixed locators correspond to figure pages.',12:'All13 table-list entries readable; 3.5 III-8 /3.6 III-9 correspond to pages42/43.',13:'All3 appendix entries individually verified, no arbitrary6/7/8 labels.',18:'Inherited short ChapterI tail retained under six-defect scope.',23:'Forget gate space corrected; inherited diagram lead-in gap preserved.',24:'LSTM diagram fully readable with source credit; formula intact.',28:'RF/bagging diagram fully readable with source credit.',30:'hasil tersebut and efisiensi atau konfigurasi correctly spaced, formula readable.',34:'Table2.1 fits; no clipped row.',38:'25-feature table complete and readable.',41:'Reflowed prose and 3.6 section readable; no stranded table fragment.',42:'Table3.5 caption+all6rows whole, followed by model-selection prose.',43:'Table3.6 caption+all13rows whole; no clipped border/cell.',44:'Two complete paragraphs,13bodylines; no near-empty two-line tail.',45:'ChapterIV starts IV-1 with frozen scientific content.',50:'Frozen DA figure/table readable.',51:'Frozen absolute-error figure readable.',55:'ChapterV starts V-1; descriptive conclusions preserved.',57:'Bibliography starts on dedicated page V-3; readable.',58:'Bibliography readable; inherited final reference continues on59.',59:'Bibliography continuation complete, no clipping.',60:'Appendix1 native destination, no printed page label.',61:'Appendix2 native destination, no printed page label.',62:'Appendix3 readable; no printed page label and no extra terminal blank page.'}
for page in q['pages']:
 if page['page'] in reviewed:page.update(visually_reviewed=True,review_basis='Direct full-resolution PDFv3 visual inspection; lossless two-page image or individual page',review_note=notes.get(page['page'],'Text/formulas/page label readable; no clipping or new layout regression.'))
 assert page['visually_reviewed'] and not page['issues']
q.update(status='PASS',new_reviewed_pages=47,reused_verified_pages=15,visual_QA_pages=62,all_known_defects='RESOLVED',methodology_diagrams='4/4 PASS',frozen_result_figures='8/8 PASS',chapter_numbering='I-x through V-x; actual appendix pages unprinted',global_style_regression=False,administrative_ready=False,phase7_started=False)
(L/'phase6r_v3_pdf_qa.json').write_text(json.dumps(q,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
pre='cbec22e8a07eee6cbf0cf89b075ba608872e86510a14aa1d2f0d4e0c5c640fb2';post=sha(D);pdfsha=sha(P);alt=integrity['alternative_sha256'];parent='fb972a16de9e606f6fceae062527b62a5d56460c'
summary=f'''# PHASE 6R PASS — technical manuscript recovery (2026-10-04)

Word/PDF: **62/62 pages**. All62 pages rendered and accounted for:47 inspected directly at full resolution,15 reused only after exact full-page RGB pixel equality with the previously reviewed v2. Six known local defects are RESOLVED. Native lists/cross-references/page fields were refreshed and saved with Microsoft Word; user manual export supplies corresponding PDFv3. No training, tuning, reference research rerun, scientific-result change or Phase7.

Canonical manuscript: working/SKRIPSI_MASTER_NUMBERED_WORKING.docx. Preserved alternative: working/SKRIPSI_MASTER_WORKING.docx (SHA{alt}), unchanged during these final repairs and not deleted. This alternative is the preserved62-page intermediate, distinct from the original59-page recovery snapshot.

Numbered pre-local-repair SHA: {pre}
Native repaired candidate SHA: {integrity['candidate_sha256']}
Final manually saved numbered SHA: {post}
Corresponding PDFv3 SHA: {pdfsha}

Word manual save normalized23 complex caption SEQ fields into native fldSimple fields; one already used fldSimple. Corrected semantic checker verifies identical native field instructions, body text, table values,91 formulas,13 visible image bytes/order, existing styles and section geometry. Initial checker serialization false failure is retained. All132 protected scientific/original inputs match their frozen hashes.

## Six known defects

| Defect | Final status | Exact repair and PDF evidence |
|---|---|---|
| TOC page8 title/locator touching | RESOLVED | Only2.1.2 Analisis Teknikal dan Rekayasa Fitur (Feature Engineering): direct36pt right indent and396.35pt right dot tab; native refresh. Wrapped title and II-1 are visually separate. All nonempty titles/order preserved. |
| Appendix locators6/7/8 | RESOLVED | Native bookmarked TOC ranges and no-page switches; main53+appendix4=57entries, dedicated appendix list3. Every actual appendix heading linked individually. Specific localP500/example supports unprinted appendix pages; title-only lists agree with visible pages60/61/62. No hardcoded replacement digits; generalP399 wording conflict remains disclosed for institutional confirmation. |
| Table3.5 | RESOLVED | Caption+all6rows incl.header onphysical42/III-8; local keepNext chain, cantSplit retained, final row terminates chain; no continuation needed or clipping. |
| Table3.6 | RESOLVED | Caption+all13rows incl.header onphysical43/III-9; same local chain; widths/fonts/spacing/data unchanged, no clipping. |
| Missing spaces | RESOLVED | hasiltersebut→hasil tersebut; efisiensiataukonfigurasi→efisiensi atau konfigurasi (page30); provenPhase6R-introduced Forgetgate→Forget gate (page23). Whole-manuscript boundary scan reviewed; surrounding prose unchanged. |
| Near-empty44 | RESOLVED | Natural finalIII overflow after whole-table3.3 reflow and normal next-page chapter boundary, not manual break/pageBreakBefore/orphaned heading. The same3.5/3.6 local keep chains redistribute prose:44now has2paragraphs/13bodylines. No margin/font/line-spacing/section-design change; ChapterIV remains45. |

## Complete visual and preservation gate

One cover/one UNSRIlogo; readable ABSTRACT/ABSTRAK; native57TOC,12figure,13table,3appendix entries; chapter-prefixed I-x through V-x and unprinted appendix pages. All62pages rendered and visually covered; no doubled cover, duplicate list, broken page label, clipped target table or terminal blank page.4/4 validated methodology diagrams and8/8 frozen result figures PASS. Existing inherited gaps on4/18/23 are documented, preserved by the explicit six-defect/no-global-change scope, and not newly introduced. All existing style definitions, fonts, spacing baseline, margins and numbering design retained;91OMML formulas and frozen scientific evidence unchanged.

Final62 count equalsv2; local table reflow only. Historical59→62 accounting: ChapterIII+1 whole-table flow, bibliography+1 dedicated start, old blank−1, separate appendices+2. No unexplained global reformatting.

## Institutional / administrative confirmation remains separate

SUPERVISOR / INSTITUTIONAL CONFIRMATION REQUIRED: inherited1.5spacing baseline, old heading design, approval of five-chapter structure, and interpretation of conflicting general/specific appendix guidance. These are not silently repaired and are separate from this technical PASS. Administrative49rows:0 VERIFIED COMPLETE;11 DOCUMENT EXISTS BUT STATUS UNKNOWN;29 USER ACTION REQUIRED;9 provisional NOT YET APPLICABLE / CONDITIONAL. Names, dates, signatures, plagiarism/SULIET and registration receipts remain unverified. **NOT administratively sidang-ready.**

## Release and Git lineage

release/SKRIPSI_SIDANG_CANDIDATE.docx is an exact copy of the canonical numbered manuscript (SHA{post}); release/SKRIPSI_SIDANG_CANDIDATE.pdf is an exact copy of corresponding manualPDFv3 (SHA{pdfsha}). release/RELEASE_MANIFEST.json binds sources, frozen predictions/metrics, audits and this visualQA evidence; its own SHA is recorded in logs/phase6r_release_hashes.json (avoids circular manifest hashes).

Phase5 parent: {parent}. The single authorized recovery checkpoint subject is Finalize recovered thesis references and sidang manuscript candidate. Packaging precedes commit/push; the commit identity is obtained from Git, not fabricated in its own contents. Backup destination is the existing PRIVATE origin https://github.com/Mweheh/nvda-h1-thesis.git; Phase5 already synced. Phase6R push follows complete-history/added-file audit and one PASS commit. Final live localHEAD/origin-main equality is reported after push. GoogleDrive full backup remains untouched; generated .tmp.driveupload cache alone is ignored. GitHub sync is backup, not scientific validation.

Evidence: logs/phase6r_v3_pdf_qa.json, phase6r_v3_scope_validation.json, phase6r_v3_manual_save_integrity.json, phase6r_v3_final_native.json, phase6r_v3_appendix_entry_verification.json and retained initial serialization/checker/export-failure logs. No Phase7 started.
'''
old=R/'FINAL_MANUSCRIPT_QA_RECOVERY.md';backup=L/'phase6r_recovery_report_before_v3_final_qa.md'
if not backup.exists():shutil.copyfile(old,backup)
old.write_text(summary,encoding='utf-8')
current=f'''<!-- PHASE6R CURRENT -->
# Phase6R current state — PASS technical recovery (2026-10-04)

Canonical: working/SKRIPSI_MASTER_NUMBERED_WORKING.docx, SHA{post}; corresponding manualPDFv3 SHA{pdfsha}. Word/PDF62/62, visualQA62/62 (47direct+15pixel-identicalv2reuse). Six known defects RESOLVED;4/4methodologydiagrams,8/8frozenresultfigures;91formulas/132protectedinputs unchanged, no globalstyle drift. Both working versions preserved; alternative SHA{alt}. Exact release copies and evidence manifest created. See FINAL_MANUSCRIPT_QA_RECOVERY.md for full repair/page/provenance evidence.

NOT administrativelysidang-ready:0complete,11unknown,29useractions,9provisionalconditional. Inherited1.5spacing, oldheadings, five-chapterapproval and appendixguidanceinterpretation remain SUPERVISOR / INSTITUTIONAL CONFIRMATION REQUIRED. No scientificresultchange, training, renewedreference research or Phase7.

GitHubbackup: existingprivateorigin Mweheh/nvda-h1-thesis; Phase5parent {parent} already synced. ThisPASSrelease is prepared for exactlyone local recoverycommit and standardmainpush after the committed-history/addition audit. Resolve the checkpoint by exactsubject Finalize recovered thesis references and sidang manuscript candidate; localHEAD==liveorigin/main afterpush is the backupcompletion gate reported separately. Drivefull-filebackup preserved; only transientuploadcache excluded. Backup does not validate science.
<!-- END PHASE6R CURRENT -->
'''
for name in ['PROJECT_STATE.md','FILE_PROVENANCE.md','FORMAT_AUDIT.md']:
 p=R/name;s=p.read_text(encoding='utf-8-sig');pattern=r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->'
 if re.search(pattern,s,flags=re.S):s=re.sub(pattern,current,s,count=1,flags=re.S)
 else:s=current+'\n\n## Historical checkpoints (superseded current status above)\n\n'+s
 p.write_text(s,encoding='utf-8')
p=R/'DECISIONS.md';s=p.read_text(encoding='utf-8-sig');s+='''
## Phase6R final canonical manuscript / release decision (2026-10-04)

Evidence: PDFv3 and Word62pages;62/62visualcoverage; six localizeddefects resolved; native field semantics/132protectedhashes/styles/formulas/images unchanged.
Alternatives: retain numbered as pending; select preserved non-numbered alternative; promote the verified numbered version.
Decision: promote working/SKRIPSI_MASTER_NUMBERED_WORKING.docx as canonical; retain working/SKRIPSI_MASTER_WORKING.docx unchanged and clearly labelled as the preserved alternative. Make byte-exact releaseDOCX/PDF copies and a hash-boundmanifest.
Consequences: one canonical release avoids ambiguity while preserving rollback/review evidence. Administrative approvals remain unresolved; technicalPASS does not certifysidang eligibility. Only generatedDriveuploadcache is ignored; no Drive file removed. Complete-history/added-file audit gates standardprivateGitHubpush; nohistoryrewrite.
Status: ACCEPTED / PHASE6R TECHNICAL PASS; finalGitcheckpoint followspackaging. Phase7notstarted.
''';p.write_text(s,encoding='utf-8')
p=R/'PHASE6_RECOVERY_CHANGESET.md';p.write_text(p.read_text(encoding='utf-8-sig')+'\n## Final v3 QA closure (2026-10-04)\n\nAllsixknownlocaldefects RESOLVED; Word/PDF62/62; visual62/62 (47newdirect,15exactpixelreuse). Numbered promotedcanonical; preservedalternativeunchanged. Nativecaptionfields retained throughWordfldSimple normalization. No globalstyle/scientific drift,132protectedinputsunchanged; administrative approval remainsseparate. NoPhase7.\n',encoding='utf-8')
release=R/'release';release.mkdir(exist_ok=True)
for source,name in [(D,'SKRIPSI_SIDANG_CANDIDATE.docx'),(P,'SKRIPSI_SIDANG_CANDIDATE.pdf')]:
 dest=release/name
 if dest.exists():assert sha(dest)==sha(source),'Unexpected existing release file differs'
 else:shutil.copyfile(source,dest)
 assert sha(dest)==sha(source)
def artifact(p):return {'path':p.relative_to(R).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size}
manifest={'phase':'6R','status':'PASS_TECHNICAL_MANUSCRIPT_QA','created_date':'2026-10-04','phase5_parent_commit':parent,'checkpoint_subject':'Finalize recovered thesis references and sidang manuscript candidate','canonical_source':artifact(D),'manual_PDF_source':artifact(P),'preserved_alternative':artifact(R/'working/SKRIPSI_MASTER_WORKING.docx'),'release_DOCX':artifact(release/'SKRIPSI_SIDANG_CANDIDATE.docx'),'release_PDF':artifact(release/'SKRIPSI_SIDANG_CANDIDATE.pdf'),'numbered_pre_repair_sha256':pre,'native_repaired_pre_manual_save_sha256':integrity['candidate_sha256'],'Word_pages':62,'PDF_pages':62,'visual_QA_pages':62,'visual_direct_pages':47,'visual_exact_pixel_reuse_pages':15,'frozen_predictions':artifact(R/'results/predictions_final.csv'),'frozen_metrics':artifact(R/'results/metrics_final.csv'),'diagram_audit':artifact(L/'phase6r_diagram_validation.json'),'reference_audit':artifact(R/'REFERENCES_AUDIT.md'),'visual_QA':artifact(L/'phase6r_v3_pdf_qa.json'),'final_QA_report':artifact(R/'FINAL_MANUSCRIPT_QA_RECOVERY.md'),'integrity_audit':artifact(L/'phase6r_v3_manual_save_integrity.json'),'protected_artifacts_count':132,'methodology_diagrams':'4/4 PASS','frozen_result_figures':'8/8 PASS','numbering_decision':'Canonical NUMBERED; chapter-prefixed I-x through V-x, appendix pages unprinted and native appendix list title-only','institutional_confirmation_required':['Inherited1.5spacing','Oldheadingdesign','Fivechapterstructureapproval','GeneralP399vspecificP500appendixinterpretation'],'administrative_readiness':{'verified_complete':0,'unknown':11,'user_action_required':29,'provisional_conditional':9,'sidang_ready':False},'backup':{'origin':'https://github.com/Mweheh/nvda-h1-thesis.git','private':True,'Drive':'Fullprojectbackupretained','GitHub':'Version-controlledhistory; standardmainpushafteronePASScommit; liveHEAD/mainidentityverifiedafterpush','history_rewrite':False},'phase7_started':False}
(release/'RELEASE_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
hashes={name:sha(release/name) for name in ['SKRIPSI_SIDANG_CANDIDATE.docx','SKRIPSI_SIDANG_CANDIDATE.pdf','RELEASE_MANIFEST.json']};(L/'phase6r_release_hashes.json').write_text(json.dumps(hashes,indent=2)+'\n');print(json.dumps({'status':'PASS_PACKAGING','release_hashes':hashes,'visual_pages':62,'protected_count':132},indent=2),flush=True)
