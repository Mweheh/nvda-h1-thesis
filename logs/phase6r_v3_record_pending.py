from pathlib import Path
import json,re,hashlib,subprocess,os
from zipfile import ZipFile
from lxml import etree as E
R=Path('E:/Thesis');L=R/'logs';V=json.loads((L/'phase6r_v3_scope_validation.json').read_text(encoding='utf-8'));native=json.loads((L/'phase6r_v3_final_native.json').read_text(encoding='utf-8-sig'));assert V['active_promoted_for_v3_verification'];assert all(V['checks'].values());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();assert sha(R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx')==V['post_numbered_sha256']
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};q=lambda s:'{'+N['w']+'}'+s;tx=lambda p:''.join(p.xpath('.//w:t/text()',namespaces=N))
with ZipFile(R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx') as z:d=E.fromstring(z.read('word/document.xml'))
book={x.get(q('name')):x.getparent() for x in d.findall('.//w:bookmarkStart',N)};links=[]
for p in d.findall('.//w:p',N):
 st=p.find('w:pPr/w:pStyle',N)
 if st is not None and st.get(q('val')).startswith('TOC') and tx(p) in V['main_appendix_list_labels']:
  hl=p.find('w:hyperlink',N);anchor=hl.get(q('anchor'));target=book[anchor];assert tx(target)==tx(p)
  links.append({'entry_title':tx(p),'hyperlink_bookmark':anchor,'actual_source_heading':tx(target),'page_value':'NONE','source_page_from_native_candidate':60+V['main_appendix_list_labels'].index(tx(p))})
assert len(links)==6
(L/'phase6r_v3_appendix_entry_verification.json').write_text(json.dumps({'status':'PASS_NATIVE_LINK_TARGETS_V3_PDF_PENDING','entries':links},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
current=f'''# Phase6R current state — FAIL / repaired DOCX ready, PDFv3 manual export required (2026-10-03)

Continues the existing recovery; no restart, diagram rollback, reference research rerun, scientific-result change, model execution or Phase7. Technical repairs applied ONLY to working/SKRIPSI_MASTER_NUMBERED_WORKING.docx after18/18scope/native checks PASS. Preserved working/SKRIPSI_MASTER_WORKING.docx remains byte-identical SHA23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b.

Numbered SHA before {V['pre_numbered_sha256']}; after {V['post_numbered_sha256']}. Exact pre-edit backup logs/phase6r_v3_before_local_repairs.docx. All125protected +7added inputs,91formulas,13visible images and scientific table values unchanged; every existing style definition, margins, page geometry and numbering design unchanged. Current numbered variant is the ACTIVE RECOVERY CANDIDATE, not a final canonical release yet.

Native resolutions: TOC2.1.2 direct36pt right indent/right-dot tab, without style edits; native bookmarked TOC ranges suppress ONLY the4appendix-related page locators, dedicated appendix list suppresses its3locators, retains exact titles/native hyperlinks; Tables3.5/3.6 whole with captions on42/43 via local keepNext chains; hasiltersebut/efisiensiataukonfigurasi fixed, plus Phase6R-introduced Forgetgate→Forget gate. Natural finalIIIoverflow, not manual break, caused old two-line44; same table keep-chain fixes redistribute prose so44has13lines. No extra global or paragraph-spacing fix.

Native Microsoft Word lists/cross-references/page fields fully refreshed and saved, Word62pages. Automatic PDFv3 export hung >90seconds without producing a PDF; only the verified hidden process operating on the saved disposable candidate was stopped. Fields refresh succeeded; no manualF9needed. User has been asked for exactly one manual export to logs/phase6r_manual_word_export_v3.pdf and live Word page count. PDFv3exists/count/all-pagevisual QA remain UNVERIFIED (0pages reviewed). Old62-pagev2QA is historical; it does not certify the repaired DOCX.

Final release gate STILL BLOCKING: correspondingPDFv3, Word/PDFcountmatch, EVERYnewpage visual review, focused six-defect confirmation. No releaseDOCX/PDF/manifest, final canonical promotion/archive decision, staging, finalcommit or push. Under latest explicit instruction,1.5spacing/oldheadings/fivechapterapproval stay SUPERVISOR / INSTITUTIONAL CONFIRMATION REQUIRED, separate from technical visual gates; not arbitrarily changed.

Administrative state unchanged:0verifiedcomplete,11unknown template statuses,29useractions,9provisionalconditional requirements. NOTadministrativelysidang-ready. Phase5HEAD fb972a16de9e606f6fceae062527b62a5d56460c remains; GitHub has only committed checkpoints. Git status and remote observation captured under logs; no Phase6Rpush. Phase7notstarted.
'''
report=current+'''
## Six-defect recovery evidence

RESOLVED below means implemented and native/static-verified in DOCX; every resulting page still needs PDFv3 visual confirmation. Final technical gate is STILL BLOCKING until that render exists and passes.

| Known defect | Native status | Exact evidence/change | PDFv3 visual status |
|---|---|---|---|
| TOCpage8 touching locator | RESOLVED | Only2.1.2 Analisis Teknikal dan Rekayasa Fitur (Feature Engineering): direct RightIndent36pt; right dot tab396.35pt/7927twips. Full native TOC regeneration and page-number refresh; all60nonempty TOC/list titles unchanged in order. One empty native field separator is not an entry and awaits visual check. | STILL BLOCKING: pendingrender |
| Appendix list6/7/8 | RESOLVED | Local specificP500requires no printed appendix numbers; official example supports title-only appendix list. Three exact entries now have no page-value column, native links target actual headings. Main TOC's LAMPIRAN and3appendix locators also omitted through scoped native fields. No hardcoded replacement digits or changed appendix page design. | STILL BLOCKING: verifyall3andactualappendices |
| Table3.5 continuation | RESOLVED |6rows including header +caption allphysical42, local keepNext chain/cantSplit; final row breaks chain. No continuation title needed because it no longer splits. | STILL BLOCKING: visualrows/caption/borders |
| Table3.6 continuation | RESOLVED |13rows including header +caption allphysical43, same surgical keep-chain approach; widths/fonts/spacing/values unchanged. | STILL BLOCKING: visualrows/caption/borders |
| Missing word spaces | RESOLVED |hasiltersebut→hasil tersebut; efisiensiataukonfigurasi→efisiensi atau konfigurasi; additional provenPhase6R-introduced Forgetgate→Forget gate. No surrounding prose rewrite. Whole manuscript run-boundary scan reviewed; code line breaks and deliberate formatted word splits left intact. | STILL BLOCKING: visualspacing |
| Near-empty44 | RESOLVED |Original final prose had no manual page break/pageBreakBefore/keepNext/keepLines override. Natural overflow after Table3.3 whole-table reflow plus normal next-page chapter boundary. Keeping3.5/3.6whole redistributes the body so44contains SEED/environment paragraph +final evidence paragraph:13native lines. No new property on chapter heading, margins, font or spacing. | STILL BLOCKING: visual43–45 |

## Native fields and appendix labels

Main visual TOC remains57nonempty entries, generated by two adjacent native fields, not a manually rebuilt list. First field preserves original switches plus \\b Phase6RMainMatter; adjacent appendix field uses original heading collection within \\b Phase6RAppendixMatter and \\n "1-3". Dedicated appendix field retains locale-aware \\t "Phase6R Appendix Entry;1" plus \\n "1-1". All existing source headings/styles unchanged; field bookmarks scope inclusion instead of changing heading design.53main entries +4appendix entries=57; dedicated appendix list3. Native hyperlinks verified individually in logs/phase6r_v3_appendix_entry_verification.json. GeneralP399page-location wording conflicts with specificP500and example; this interpretation is disclosed for institutional confirmation, not resolved by arbitrary digits.

| Appendix label shown | Displayed page locator | Link source | Native destination beforePDFconfirmation |
|---|---|---|---|
| Lampiran1. Tautan Dataset dan Kode Sumber | none | exactactualheading | physical60, unprinted |
| Lampiran2. Arsip Seleksi Model | none | exactactualheading | physical61, unprinted |
| Lampiran3. Cuplikan Kode Program Utama | none | exactactualheading | physical62, unprinted |

## Counts, scientific preservation and styles

Native Word62afterrepairs; correspondingPDFv3notcreated, PDFcountN/A, visual0/N/A. No unexplained page-count change fromv2: local table reflow changes3.5/3.6caption pages and fills44, total remains62. Historical59→62accounting retained in archivedv2report; not newly caused by these repairs.

Four validated diagrams and eight frozen results retain exact embedded byte hashes/order (1logo+4methodology+8results=13visibleimages), with no obsolete diagram rollback. Previousv2visual4/4and8/8pass remains historical, not a newPDFv3render claim. All91OMMLmathematical trees and scientific table values unchanged. Every existing style definition, section margins/page geometry/page-number design unchanged. Priorbaseline1.5spacing/themedheadings/fivechapters remain explicit supervisor/institutional-confirmation items per latestuserinstruction; no blanket format compliance or administrative readiness claim.

## Release/canonical/Git gate

Preferred numbering candidate remains NUMBERED because localP150–154requires chapter-prefixed numbering. Final canonical selection withheld untilPDFv3passes. Both working paths preserved; unused alternative not deleted/overwritten/archived prematurely. release/SKRIPSI_SIDANG_CANDIDATE.docx, release/SKRIPSI_SIDANG_CANDIDATE.pdf and release/RELEASE_MANIFEST.json NOTCREATED; hashesN/A. No Phase6Rfinalcommit or push; Phase7notstarted.

## Verification records

- logs/phase6r_v3_scope_validation.json:18/18scope/native checks, exactpre/postSHA, protected132sourcehashes, image identities.
- logs/phase6r_v3_native_candidate.json: actual whole-table42/43ranges, appendix60/61/62ranges and unchanged62count.
- logs/phase6r_v3_final_native.json: allfieldrefresh/save, exactpage8/13/42/43/44/45texts;44has13lines, total62.
- logs/phase6r_v3_export_blocked.json: bounded automatic-export failure, savedcandidate/processidentity.
- logs/phase6r_v3_appendix_local_review.md:localguide-only interpretation, no renewedbibliographyresearch.
- logs/phase6r_v3_extra_space.json: additionalForgetgate defect and no automaticglobalstylechange.
- logs/phase6r_v3_scope_validation_initial_serialization.json and validation_serialization_note.md: initialchecker's falsefailures honestly retained; Word TRUEempty-element/FALSEomission normalization and emptyfieldseparator correctly resolved, no manuscript edit from checker correction.
- logs/phase6r_v3_git_verification.json and git_status_v3_pending.txt: final pending tree/remote state.

Full-pagev2historicalQA is preserved at logs/phase6r_recovery_report_before_v3_repairs.md. Newpage-levelv3visual evidence will be appended only after the correspondingPDF exists and everypage is actually viewed. No fake reviewed flags or release hashes.
'''
p=R/'FINAL_MANUSCRIPT_QA_RECOVERY.md';snap=L/'phase6r_recovery_report_before_v3_repairs.md';assert not snap.exists();snap.write_bytes(p.read_bytes());p.write_text(report,encoding='utf-8')
for name in ['PROJECT_STATE.md','FILE_PROVENANCE.md','FORMAT_AUDIT.md']:
 p=R/name;t=p.read_text(encoding='utf-8-sig');block='<!-- PHASE6R CURRENT -->\n'+current+'\n<!-- END PHASE6R CURRENT -->';t=re.sub(r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->',lambda m:block,t,count=1,flags=re.S);p.write_text(t,encoding='utf-8')
with (R/'DECISIONS.md').open('a',encoding='utf-8') as f:f.write('''

## Phase6R six local repairs and no-page appendix locators —2026-10-03

Evidence
- Explicit user limits authorize only six local defects; specificlocalP500andexample omit printed appendix page numbers. Word verifies whole3.5/3.6tables42/43,13lines on44,62total, allnativefields refreshed/saved.18/18scope/native checks pass; no global style/scientific change. PDFexportblocked.

Alternatives
- Invent appendix digits/change page design; manually rebuild lists; native scoped fields omit only appendix page values. Split tables with continuing captions; keep each caption/table whole. Force global page compression; allow coupled local table reflow to remove two-line tail.

Decision
- Use no printed appendix page-value columns with exactnative-linked titles; mainTOCscoped into contiguous main/appendixfields to preserve allotherlocators. Directtabproperties only onTOC2.1.2; localrowkeepchains3.5/3.6; three confirmedspacingfixes. Apply verified candidate only to NUMBEREDworkingpath. No extra boundary/global formatting edit. Follow user-required one-manual-export fallback because nativefields worked but PDFexporthung.

Consequences
- Both working paths preserved; numberedactiveedited pre/posthashesrecorded. Admin/style/structure approvals remain separate, not guessed. No finalcanonical/release/manifest/commit/push untilnewPDFallpageQApasses. No Phase7.

Status
- IMPLEMENTED / NATIVE_SCOPEPASS18/18 / PHASE6RFAIL_PENDINGPDFV3VISUALQA.
''')
with (R/'FILE_PROVENANCE.md').open('a',encoding='utf-8') as f:f.write(f'\n\n## V3localrepair lineage\n\nPhase5parentfb972a16de9e606f6fceae062527b62a5d56460c unchanged. NumberedpreSHA{V["pre_numbered_sha256"]} → native-refreshedactiveSHA{V["post_numbered_sha256"]}. Pre-editcopy logs/phase6r_v3_before_local_repairs.docx. Intermediate1d565c55...afterinitialnativefields → a56dfa7b...afteradditionalForgetgate space → final6e6fd48b...afterfinalnativefields/save. No originalsource/DOCX, preservedalternative, diagrams, results, predictions or metrics changed. NativeWord62;PDFv3unavailable. No finalcanonicalpromotion/release/commit/push.\n')
with (R/'PHASE6_RECOVERY_CHANGESET.md').open('a',encoding='utf-8') as f:f.write('\n\n## V3six-local-defectrepair\n\nSee logs/phase6r_v3_scope_validation.json and currentQAreport. Applied only to NUMBEREDworkingDOCX: oneTOCparagraphdirecttabs/indent, two scopednativeTOCbookmarkranges and appendix no-page switches, two short-tablekeepchains, three provenwordboundaryspaces. Naturalpage44tailresolvedbycoupledtableflow; noadditionalpageboundary/font/spacingchange. Nativefieldsrefresh/savePASS;automaticPDFblocked, oneuserexportrequested. No release/commit/push/Phase7.\n')
(L/'phase6r_v3_graph_query.json').write_text(json.dumps({'scope':'Existing19-node graph queried; reference-catalogue/HTML coverage only, no DOCX/SOP layout evidence. No graph rebuild/reference research.','initial_query_completed':True,'second_recording_attempt':'Bounded40sec timeout; no graph evidence used for repair gates.'},indent=2)+'\n',encoding='utf-8')
G=r'C:\Users\fathu\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\git\cmd\git.exe'
def git(args,timeout=30):
 try:
  z=subprocess.run([G,'-C',str(R),*args],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout,env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='never'));return {'exit_code':z.returncode,'stdout':z.stdout,'stderr':z.stderr}
 except subprocess.TimeoutExpired:return {'exit_code':None,'stdout':'','stderr':'bounded timeout'}
status=L/'phase6r_git_status_v3_pending.txt';state=L/'phase6r_v3_git_verification.json';patch=L/'phase6r_v3_docs_diff.patch'
for p in [status,state,patch]:p.write_text('',encoding='utf-8')
head=git(['rev-parse','HEAD']);tracking=git(['rev-parse','refs/remotes/origin/main']);remote=git(['-c','credential.interactive=never','-c','http.version=HTTP/1.1','ls-remote','origin','refs/heads/main'],30);check=git(['diff','--check']);diff=git(['diff','--','PROJECT_STATE.md','FILE_PROVENANCE.md','DECISIONS.md']);patch.write_text(diff['stdout'],encoding='utf-8');short=git(['status','--short']);status.write_text(short['stdout'],encoding='utf-8');rh=remote['stdout'].split()
out={'phase6r':'FAIL_PENDING_MANUAL_PDF_V3','local_HEAD':head['stdout'].strip(),'origin_main_tracking':tracking['stdout'].strip(),'remote_main_live':remote,'remote_main_matches_HEAD':rh[0]==head['stdout'].strip() if remote['exit_code']==0 and rh else None,'git_diff_check':check,'git_status_short':short['stdout'],'git_status_empty':not short['stdout'].strip(),'git_status_lines':len(short['stdout'].splitlines()),'commit_created':False,'push_performed':False,'pre_sha':V['pre_numbered_sha256'],'post_sha':V['post_numbered_sha256'],'Word_pages':62,'PDF_pages':None,'V3_visual_reviewed':0,'release_created':False,'PDFv3exists':(L/'phase6r_manual_word_export_v3.pdf').exists(),'report_sha':sha(R/'FINAL_MANUSCRIPT_QA_RECOVERY.md')};state.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:out[k] for k in ['phase6r','pre_sha','post_sha','Word_pages','PDF_pages','V3_visual_reviewed','local_HEAD','origin_main_tracking','remote_main_matches_HEAD','git_status_lines','PDFv3exists']},ensure_ascii=False,indent=2));print('DIFF_CHECK',check['exit_code']);print('REPORTS_RECORDED')
