from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import hashlib,json,re
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(n):return json.loads((R/n).read_text(encoding='utf-8-sig'))
original=R/'working/SKRIPSI_MASTER_WORKING.docx';numbered=R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx';checks=[]
def ck(n,p):checks.append({'name':n,'pass':bool(p)})
ck('unchanged_current_manuscript',sha(original)=='23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b')
ck('numbered_copy_matches_validated_candidate',sha(numbered)=='79beacda74e5df8146ab066f3698878163ec0611db0768f2c61a371781d82c23')
prior=read('logs/phase6r_heading1_candidate_validation.json');ck('prior217_scope_checks_all_pass',prior['passed']==prior['total']==217 and all(c['pass'] for c in prior['checks']))
for f,h in read('logs/phase6_preconditions.json')['sha256'].items():
 if f!='working/SKRIPSI_MASTER_WORKING.docx':ck('protected:'+f,sha(R/f)==h)
for f,h in read('logs/phase6r_added_sources.json')['sha256'].items():ck('added_source:'+f,sha(R/f)==h)
ck('additional_diagram_zip',sha(R/'diagram.zip')==read('logs/phase6r_continuation_added_input.json')['sha256'])
with ZipFile(numbered) as z:
 ck('valid_DOCX_zip',z.testzip() is None);d=E.fromstring(z.read('word/document.xml'));styles=E.fromstring(z.read('word/styles.xml'));ck('Heading1_numbering_link',styles.find('w:style[@w:styleId="Heading1"]/w:pPr/w:numPr/w:numId',N).get('{'+N['w']+'}val')=='31')
 text=lambda x:''.join(x.xpath('.//w:t/text()',namespaces=N));paras=[text(x) for x in d.find('w:body',N) if x.tag.endswith('}p')];toc=paras[paras.index('DAFTAR ISI'):paras.index('DAFTAR GAMBAR')]
 for roman,title in zip(['I','II','III','IV','V'],['PENDAHULUAN','TINJAUAN PUSTAKA','METODOLOGI PENELITIAN','HASIL DAN PEMBAHASAN','KESIMPULAN DAN SARAN']):ck('native_TOC_prefix:'+roman,any(title in p and p.endswith(roman+'-1') for p in toc))
result={'status':'PASS_TWO_WORKING_VERSIONS; FINAL_PDF_PENDING' if all(c['pass'] for c in checks) else 'FAIL','passed':sum(c['pass'] for c in checks),'total':len(checks),'checks':checks,'authorization':'User requested two versions: one changed, one keeping current manuscript. Numbering exception applied only to separate numbered copy.','variants':[{'path':str(original),'role':'UNCHANGED current working manuscript','sha256':sha(original)},{'path':str(numbered),'role':'NUMBERED working variant; Heading1 numbering association only','sha256':sha(numbered)}],'numbered_Word_pages':62,'Word_count_basis':'Native Word candidate refresh; byte-identical numbered copy','PDF_status':'New numbered PDF not yet exported/reviewed; existing59page PDF preserved as historical failed QA','final_PDF_path_expected':'E:/Thesis/logs/phase6r_manual_word_export_v2.pdf','Phase6R':'FAIL / FINAL_PDF_GATES_PENDING','release_created':False,'commit_created':False,'Phase7_started':False}
(R/'logs/phase6r_manuscript_variants.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert all(c['pass'] for c in checks),[c for c in checks if not c['pass']]
note='''# Two working manuscript versions — user-authorized comparison

The user requested one version with chapter-number association and one preserving the current manuscript. No overwrite of the current manuscript occurred.

| Path | Role | SHA256 |
|---|---|---|
'''
for v in result['variants']:note+=f"| {v['path']} | {v['role']} | {v['sha256']} |\n"
note+=f'''
Validation {result['passed']}/{result['total']} PASS; new numbered copy exactly matches the previously native-refreshed candidate with217/217 scope checks. Only existing Heading1 numbering metadata differs; original fonts/spacing/alignment/scientific values/formulas/images remain preserved. Explicit numId0 keeps3front-matter headings unnumbered. Native TOC I-1 throughV-1 and LOF/LOT chapter locators pass. Numbered Word count62 is from the identical native candidate; final PDF rendering/printed-page prefixes remain unapproved.

First manual59page PDF remains unchanged in logs/phase6r_manual_word_export.pdf and is historical FAIL QA. It corresponds to neither current post-repair version for final release validation. No release copy/manifest, Phase6R PASS commit or Phase7. The unchanged variant remains the existing working path; use the separate numbered path for the next Word-native export and any later gated release selection.

## One manual export action

Open E:\\Thesis\\working\\SKRIPSI_MASTER_NUMBERED_WORKING.docx in Microsoft Word; refresh all fields (Ctrl+A then F9, choose update entire table when prompted), save this numbered copy, and export ALL pages as Standard PDF to E:\\Thesis\\logs\\phase6r_manual_word_export_v2.pdf. Close Word and report the displayed page count. Preserve the first PDF and unchanged DOCX.

This action is required because automated native PDF export already failed/hung; native Word opens/refreshes/saves normally. Do not retry the failed COM export workaround. EVERY page of the new PDF must be reviewed before final acceptance.
'''
(R/'logs/phase6r_manuscript_variants.md').write_text(note,encoding='utf-8')
summary=f'''User-authorized two-version branch of Phase6R: existing working/SKRIPSI_MASTER_WORKING.docx is preserved byte-for-byte SHA{sha(original)}. Added working/SKRIPSI_MASTER_NUMBERED_WORKING.docx SHA{sha(numbered)}, matching native candidate62pages. Numbering exception is approved only for this separate copy; Heading1's font/spacing/alignment unchanged and3front-matter headings remain unnumbered. Variant checks{result['passed']}/{result['total']}PASS, plus prior217scope checks. Chapter TOC/LOF/LOT prefixes resolved in numbered variant. New numbered Word-native PDF and EVERY-page visual QA remain pending; no release/Phase6R commit/Phase7. Existing59pagePDF preserved. See logs/phase6r_manuscript_variants.md/.json for exact lineage and single manual export action.'''
for name in ['PROJECT_STATE.md','FILE_PROVENANCE.md']:
 p=R/name;s=p.read_text(encoding='utf-8');a=s.index('<!-- PHASE6R CURRENT -->');b=s.index('<!-- END PHASE6R CURRENT -->')
 current=s[a:b];current=re.sub(r'A disposable candidate now passes217/217.*?Phase6R PASS\.\n\n','',current,flags=re.S);current+='\n'+summary+'\n\n';s=s[:a]+current+s[b:];p.write_text(s,encoding='utf-8')
p=R/'DECISIONS.md';p.write_text(p.read_text(encoding='utf-8')+'''
## Phase6R two manuscript versions — authorization supersedes prior pending exception

Evidence: User explicitly requested two versions, one numbered and one keeping the current manuscript. Native candidate has correct chapter references and217/217 scope checks.

Alternatives: Overwrite current manuscript; leave candidate only under logs; preserve current path and create a clearly named separate numbered working copy.

Decision: Preserve working/SKRIPSI_MASTER_WORKING.docx byte-for-byte. Add working/SKRIPSI_MASTER_NUMBERED_WORKING.docx from the validated native candidate. Scope Heading1 numbering exception only to the new copy.

Consequences: Both versions retained; source/scientific hashes unchanged. No overwrite, release or commit. Use numbered copy for next manual Word PDF export and every-page review. Existing59pagePDF is historical QA; native62page count provisional pending export. No unused-style numbering or final printed PAGE claim beyond evidence.

Status: APPLIED TO SEPARATE WORKING VARIANT / ORIGINAL CURRENT WORKING COPY PRESERVED / FINAL_PDF_PENDING.
''',encoding='utf-8')
p=R/'FINAL_MANUSCRIPT_QA_RECOVERY.md';p.write_text(p.read_text(encoding='utf-8')+'\n## Current two-version outcome — supersedes previous approval wait\n\n'+summary+'\n',encoding='utf-8')
p=R/'FORMAT_AUDIT.md';s=p.read_text(encoding='utf-8');s=s.replace('<!-- END PHASE6R CURRENT -->',summary+'\n\n<!-- END PHASE6R CURRENT -->',1);p.write_text(s,encoding='utf-8')
print(json.dumps({k:result[k] for k in ['status','passed','total','variants','numbered_Word_pages','Phase6R']},indent=2))
