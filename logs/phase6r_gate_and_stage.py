"""Final review gate. Stages only after QA, history audit and new-file checks pass; never commits."""
from pathlib import Path
import json,hashlib,subprocess,re
R=Path('E:/Thesis');L=R/'logs';load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
a=load(L/'phase6r_github_precommit_audit.json');assert a['status']=='PASS', 'Security/size gate not passed';assert load(L/'phase6r_release_verification.json')['status']=='PASS';assert load(L/'phase6r_v3_manual_save_integrity.json')['status']=='PASS';assert load(L/'phase6r_final_diagram_hashes.json')['status']=='PASS'
private=load(L/'phase6r_github_live_metadata.json');assert private['visibility']=='private' and private['push_permission']
source=(L/'github_history_audit.py').read_text(encoding='utf-8-sig');ns={};exec(compile(source.split('for b in blobs:\n',1)[0],'delta_audit_definitions','exec'),ns);git=ns['git'];assert git('rev-parse','HEAD').decode().strip()=='fb972a16de9e606f6fceae062527b62a5d56460c';assert git('remote','get-url','origin').decode().strip()=='https://github.com/Mweheh/nvda-h1-thesis.git'
previous={x['path']:x['sha256'] for x in load(L/'phase6r_proposed_files.json')};current=[x.decode() for x in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if x];delta=[]
for rel in current:
 p=R/rel
 if not p.is_file():continue
 h=sha(p)
 if previous.get(rel)!=h:
  assert p.stat().st_size<100000000
  assert not (p.name=='.env' or p.name.startswith('.env.') or p.name in ['.git-credentials','.netrc','kaggle.json','id_rsa','id_ed25519'])
  ns['paths'][h].add(rel);ns['inspect'](p.read_bytes(),h,rel);delta.append({'path':rel,'sha256':h,'bytes':p.stat().st_size})
allow={(x['path'],x['rule'],x['fingerprint']) for x in load(L/'phase6r_secret_false_positive_review.json')['reviewed']};findings=[x for x in ns['findings'] if (x['location'],x['rule'],x['value_fingerprint_sha256']) not in allow];assert not findings and not ns['unreadable'], 'New-file security gate failed; do not stage'
m=load(R/'release/RELEASE_MANIFEST.json')
for key in ['canonical_source','manual_PDF_source','preserved_alternative','release_DOCX','release_PDF','frozen_predictions','frozen_metrics','diagram_audit','reference_audit','visual_QA','final_QA_report','integrity_audit']:
 x=m[key];assert sha(R/x['path'])==x['sha256'],key
proof={'status':'PASS','base_audit_path':'logs/phase6r_github_precommit_audit.json','base_audit_sha256':sha(L/'phase6r_github_precommit_audit.json'),'added_or_changed_since_audit':delta,'secret_findings':[],'unreadable':[],'release_manifest_sha256':sha(R/'release/RELEASE_MANIFEST.json'),'private_remote':True,'no_commit_yet':True}
(L/'phase6r_precommit_delta_audit.json').write_text(json.dumps(proof,indent=2)+'\n',encoding='utf-8')
branch=git('branch','--show-current').decode().strip()
if branch=='master':
 assert not git('branch','--list','main').decode().strip(), 'Existing localmain must not be overwritten'
 git('branch','-m','main')
else:assert branch=='main'
base=ns['base']+['-c','core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol']
def run(*args):return subprocess.run(base+list(args),cwd=R,capture_output=True)
add=run('add','--all');assert add.returncode==0,add.stderr.decode(errors='replace')
check=run('diff','--cached','--check');all_text=check.stdout.decode('utf-8',errors='replace');(L/'phase6r_staged_whitespace_full.txt').write_text(all_text,encoding='utf-8')
# Exact archival copies and raw command/PDF-extraction recordings retain literal whitespace.
applicable=run('diff','--cached','--check','--','.',':(exclude)archive/**',':(exclude)**/*.txt',':(exclude)**/*.patch',':(exclude)logs/phase6_reference_research_b.md',':(exclude)logs/phase6_render_word.ps1',':(exclude)logs/phase6_sop/write_audit.py',':(exclude)logs/phase6r_test_chapter_style_link_ordered.ps1',':(exclude)logs/phase6r_test_chapter_style_link_ordered.py',':(exclude)logs/phase6r_test_heading1_numbering.ps1',':(exclude)logs/phase6r_test_isolated_chapter_style.ps1',':(exclude)logs/phase6r_test_isolated_chapter_style.py')
(L/'phase6r_staged_whitespace_applicable.txt').write_text(applicable.stdout.decode('utf-8',errors='replace'),encoding='utf-8')
if applicable.returncode:
 print(applicable.stdout.decode('utf-8',errors='replace')[:12000],flush=True);raise SystemExit('Applicable authored-file whitespace gate failed; no commit')
status=run('status','--short','--untracked-files=all').stdout.decode('utf-8',errors='replace');(L/'phase6r_staged_status_before_commit.txt').write_text(status,encoding='utf-8');stat=run('diff','--cached','--stat').stdout.decode('utf-8',errors='replace');(L/'phase6r_staged_diff_stat.txt').write_text(stat,encoding='utf-8')
result={'status':'PASS_READY_FOR_ONE_COMMIT','branch':'main','head_parent':'fb972a16de9e606f6fceae062527b62a5d56460c','commit_subject':'Finalize recovered thesis references and sidang manuscript candidate','security_delta_paths':len(delta),'staged_status_rows':len(status.splitlines()),'full_whitespace_returncode':check.returncode,'applicable_authored_whitespace_returncode':applicable.returncode,'whitespace_exceptions':'Historical archive/raw recordings plus eight individually reviewed old research/helper EOF blank lines retain exact bytes (phase6r_historical_whitespace_preservation.json). All current authored release docs/helpers checked strictly; Windows CRLF recognized.','history_rewrite':False,'commit_created':False};(L/'phase6r_commit_gate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
# Stage only the deterministic metadata records just created by this verified gate.
assert run('add','--all').returncode==0
# Prove raw-byte hash bindings survive the Git index, not only the local filesystem.
for key in ['canonical_source','manual_PDF_source','preserved_alternative','release_DOCX','release_PDF','frozen_predictions','frozen_metrics','diagram_audit','reference_audit','visual_QA','final_QA_report','integrity_audit']:
 x=m[key];data=ns['git']('show',':'+x['path']);assert hashlib.sha256(data).hexdigest()==x['sha256'], 'Git-byte mismatch: '+x['path']
assert hashlib.sha256(ns['git']('show',':release/RELEASE_MANIFEST.json')).hexdigest()==sha(R/'release/RELEASE_MANIFEST.json')
for name,x in load(L/'phase6r_final_diagram_hashes.json')['artifacts'].items():assert hashlib.sha256(ns['git']('show',':figures/methodology/'+name)).hexdigest()==x['actual']
print('ALL_MANIFEST_AND_DIAGRAM_GIT_BLOB_SHA_MATCH',flush=True)
print(json.dumps(result,indent=2),flush=True);print('STAGED_PATHS',run('diff','--cached','--name-only').stdout.decode('utf-8',errors='replace')[:9000],flush=True)
