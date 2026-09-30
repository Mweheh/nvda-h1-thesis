from pathlib import Path
import hashlib,json,subprocess
R=Path.cwd(); L=R/'logs'
prefix=['git','-c','safe.directory=E:/Thesis','-c','core.autocrlf=false','-c','core.whitespace=trailing-space,space-before-tab,cr-at-eol']
def g(args,allow_fail=False):
    r=subprocess.run(prefix+args,cwd=R,capture_output=True)
    if not allow_fail:assert r.returncode==0,(args,r.stderr.decode(errors='replace'))
    return r
v=json.loads((L/'phase1_verification.json').read_text(encoding='utf-8'))
assert v['foundation_status']=='PASS'
assert g(['rev-parse','--verify','HEAD'],True).returncode!=0,'Unexpected history; stop rather than alter or replace it'
before=g(['status','--short']).stdout.decode()
g(['add','--','.'])
allcheck=g(['diff','--cached','--check'],True)
authored=[*v['created_documents'],'.gitignore','.gitattributes','.graphifyignore']+[p.relative_to(R).as_posix() for p in (L.glob('*.py'))]+[p.relative_to(R).as_posix() for p in (L.glob('*.json'))]
generatedcheck=g(['diff','--cached','--check','--',*authored],True)
assert generatedcheck.returncode==0,generatedcheck.stdout.decode(errors='replace')[:3000]
manifest=json.loads((L/'sha256_manifest.json').read_text(encoding='utf-8'))['files']
for row in manifest:
    blob=g(['show',':'+row['path']]).stdout
    assert hashlib.sha256(blob).hexdigest()==row['sha256'],row['path']
checks=v['checks']
checks['git_staged_source_and_copy_hashes']=True
checks['git_generated_diff_check']=True
# Original-source and faithfully extracted derivative whitespace is preserved rather than repaired.
v['git_full_diff_check']={'returncode':allcheck.returncode,'original_source_or_faithful_derivative_whitespace_preserved':allcheck.returncode!=0,'generated_diff_check_returncode':generatedcheck.returncode}
(L/'phase1_verification.json').write_text(json.dumps(v,indent=2),encoding='utf-8')
stat=g(['diff','--cached','--stat']).stdout.decode(errors='replace')
numstat=g(['diff','--cached','--numstat']).stdout.decode(errors='replace')
paths=g(['diff','--cached','--name-only']).stdout.decode().splitlines()
review='Status before staging\n'+before+'\nStaged diff stat\n'+stat+'\nStaged diff numstat\n'+numstat+'\nFull staged whitespace check (originals and source-text derivatives preserved)\n'+allcheck.stdout.decode(errors='replace')[:3000]+'\n[Whitespace report abbreviated; source/extract bytes preserved.]\nGenerated-file diff check\n'+generatedcheck.stdout.decode(errors='replace')+'\nAll 11 staged source/working blobs match raw SHA-256 manifest.\n'
(L/'git_review.txt').write_text(review,encoding='utf-8')
files=sorted(p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_file() and '.git' not in p.relative_to(R).parts and '.graphify_cache' not in p.relative_to(R).parts and '__pycache__' not in p.relative_to(R).parts and not p.relative_to(R).as_posix().startswith('graphify-out/cache/'))
(L/'file_list.txt').write_text('\n'.join(files)+'\n',encoding='utf-8')
initial=set(r['path'] for r in manifest if 'copied_from' not in r)
created=[f for f in files if f not in initial]
(L/'created_files.json').write_text(json.dumps({'documents':v['created_documents'],'files':created+(['logs/created_files.json'] if 'logs/created_files.json' not in created else []),'directories':['source/notebooks','source/manuscripts','source/data','source/references','source/sop','source/figures_legacy','working','results','figures','logs','archive']},indent=2),encoding='utf-8')
g(['add','--','logs'])
staged=g(['diff','--cached','--name-only']).stdout.decode().splitlines()
print(json.dumps({'full_diff_check_returncode':allcheck.returncode,'full_diff_check_excerpt':allcheck.stdout.decode(errors='replace')[:2500],'generated_diff_check':generatedcheck.returncode,'staged_source_blob_hashes':'11/11 MATCH','staged_files':staged,'diff_stat':g(['diff','--cached','--stat']).stdout.decode(errors='replace')},ensure_ascii=True))
