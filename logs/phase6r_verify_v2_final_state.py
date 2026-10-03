from pathlib import Path
import json,re,subprocess,hashlib
from zipfile import ZipFile
from lxml import etree as E
R=Path('E:/Thesis');L=R/'logs';V=json.loads((L/'phase6r_v2_validation.json').read_text(encoding='utf-8'));N=len(V['checks'])
for name in ['FINAL_MANUSCRIPT_QA_RECOVERY.md','DECISIONS.md']:
 p=R/name;t=p.read_text(encoding='utf-8');t=t.replace('22deterministic',f'{N}deterministic').replace('22preservation',f'{N}preservation');p.write_text(t,encoding='utf-8')
p=L/'phase6r_finalize_v2_audit.py';t=p.read_text(encoding='utf-8-sig').replace('22deterministic',f'{N}deterministic').replace('22preservation',f'{N}preservation');p.write_text(t,encoding='utf-8')
# Match unchanged nonempty paragraph text to verify no global direct-spacing replacement.
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def root(p):
 with ZipFile(p) as z:return E.fromstring(z.read('word/document.xml'))
def rows(d):
 out={}
 for p in d.findall('.//w:p',ns):
  tx=''.join(p.xpath('.//w:t/text()',namespaces=ns)).strip()
  if tx:out.setdefault(tx,[]).append(p)
 return out
a=rows(root(R/'logs/phase6r_before_visual_repairs.docx'));b=rows(root(R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx'));matched=0;spacing=[]
for tx,ps in a.items():
 if tx in b and len(ps)==len(b[tx]):
  for old,new in zip(ps,b[tx]):
   matched+=1;x=old.find('w:pPr/w:spacing',ns);y=new.find('w:pPr/w:spacing',ns)
   attrs=lambda z:dict(z.attrib) if z is not None else None
   if attrs(x)!=attrs(y):spacing.append(tx[:140])
V['direct_spacing_comparison']={'matched_paragraphs':matched,'changed':spacing,'basis':'Same nonempty paragraph text; styles compared separately. Scoped keep/pagebreak changes are not global spacing changes.'}
assert not spacing
(L/'phase6r_v2_validation.json').write_text(json.dumps(V,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
G=r'C:\Users\fathu\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\git\cmd\git.exe'
def git(args,timeout=30):
 try:
  z=subprocess.run([G,'-C',str(R),*args],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout);return {'exit_code':z.returncode,'stdout':z.stdout,'stderr':z.stderr}
 except subprocess.TimeoutExpired:return {'exit_code':None,'stdout':'','stderr':'Timed out; remote live state unverified'}
output=L/'phase6r_v2_git_verification.json';status=L/'phase6r_git_status_v2_final.txt';patch=L/'phase6r_v2_final_diff.patch';stat=L/'phase6r_v2_final_diff_stat.txt'
for p in [output,status,patch,stat]:
 if not p.exists():p.write_text('',encoding='utf-8')
local=git(['rev-parse','HEAD']);tracking=git(['rev-parse','refs/remotes/origin/main']);remote=git(['ls-remote','origin','refs/heads/main'],45);branch=git(['branch','--show-current']);urls=git(['remote','-v']);check=git(['diff','--check']);diff=git(['diff','--','PROJECT_STATE.md','FILE_PROVENANCE.md','FORMAT_AUDIT.md','DECISIONS.md','PHASE6_RECOVERY_CHANGESET.md','FINAL_MANUSCRIPT_QA_RECOVERY.md']);diffstat=git(['diff','--stat']);patch.write_text(diff['stdout'],encoding='utf-8');stat.write_text(diffstat['stdout'],encoding='utf-8')
short=git(['status','--short']);status.write_text(short['stdout'],encoding='utf-8')
report={'status':'PHASE6R_FAIL_NO_FINAL_COMMIT_OR_PUSH','phase5_parent':'fb972a16de9e606f6fceae062527b62a5d56460c','branch':branch['stdout'].strip(),'local_HEAD':local['stdout'].strip(),'origin_main_tracking':tracking['stdout'].strip(),'remote_main_live':remote,'remote_main_matches_local_HEAD':remote['exit_code']==0 and remote['stdout'].split()[0]==local['stdout'].strip(),'remote_urls':urls['stdout'],'git_diff_check':check,'git_diff_stat':diffstat['stdout'],'git_status_short':short['stdout'],'git_status_empty':not short['stdout'].strip(),'commit_created':False,'push_performed':False,'release_artifacts_present':{n:(R/n).exists() for n in ['release/SKRIPSI_SIDANG_CANDIDATE.docx','release/SKRIPSI_SIDANG_CANDIDATE.pdf','release/RELEASE_MANIFEST.json']},'report_sha256':hashlib.sha256((R/'FINAL_MANUSCRIPT_QA_RECOVERY.md').read_bytes()).hexdigest(),'visual_reviewed_pages':62,'all_preservation_checks_pass':all(V['checks'].values()),'direct_spacing_comparison':V['direct_spacing_comparison']}
output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:report[k] for k in ['status','branch','local_HEAD','origin_main_tracking','remote_main_live','remote_main_matches_local_HEAD','git_status_empty','release_artifacts_present','direct_spacing_comparison']},ensure_ascii=False,indent=2));print('DIFF_CHECK',check['exit_code']);print('STATUS_LINES',len(short['stdout'].splitlines()));print('DIFF_STAT\n'+diffstat['stdout'])
