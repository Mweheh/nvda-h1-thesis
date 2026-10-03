from pathlib import Path
import hashlib,json,subprocess,shutil,zipfile
from lxml import etree as E
R=Path('E:/Thesis');G=Path('C:/Users/fathu/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe');P='fb972a16de9e606f6fceae062527b62a5d56460c';H='5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e';A=R/'archive/phase6_failed_layout'
def git(*a):return subprocess.check_output([str(G),'-c','safe.directory=E:/Thesis',*a],cwd=R)
def sha(b):return hashlib.sha256(b).hexdigest()
assert git('rev-parse','HEAD').decode().strip()==P
assert not A.exists(),'Do not overwrite a prior archive'
b=git('show',P+':working/SKRIPSI_MASTER_WORKING.docx');assert sha(b)==H
w=R/'working/SKRIPSI_MASTER_WORKING.docx';f=w.read_bytes();status=git('status','--short','--untracked-files=all');diff=git('diff','--binary');paths=git('ls-files','--modified','--others','--exclude-standard','-z').decode().split('\0')
pre=json.loads((R/'logs/phase6_preconditions.json').read_text(encoding='utf-8-sig'));protected={p:h for p,h in pre['sha256'].items() if p!='working/SKRIPSI_MASTER_WORKING.docx'}
assert all(sha((R/p).read_bytes())==h for p,h in protected.items()),'Protected evidence changed'
A.mkdir(parents=True);(A/'SKRIPSI_MASTER_WORKING_PHASE6_FAILED.docx').write_bytes(f);(A/'git_status_before_recovery.txt').write_bytes(status);(A/'git_diff_before_recovery.patch').write_bytes(diff);inv=[]
for rel in paths:
 if not rel:continue
 p=R/rel;keep=p.suffix.lower() in {'.md','.json','.csv','.py','.ps1','.txt'} and not rel.startswith('logs/phase6_sop/logo_candidates/')
 inv.append({'path':rel,'bytes':p.stat().st_size,'sha256':sha(p.read_bytes()),'archived_copy':keep})
 if keep:
  out=A/'evidence'/rel;out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,out)
(A/'archive_manifest.json').write_text(json.dumps({'parent':P,'failed_document_sha256':sha(f),'inventory':inv,'exclusions':'Raster/logo candidates and extracted source binaries inventoried rather than redundantly copied. Originals remain present; SOP ZIP frozen. No evidence deleted.'},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(R/'logs/phase6r_baseline.docx').write_bytes(b);w.write_bytes(b);assert sha(w.read_bytes())==H
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with zipfile.ZipFile(w) as z:
 d=E.fromstring(z.read('word/document.xml'));blocks=[{'body_index':i,'tag':E.QName(x).localname,'text':''.join(x.xpath('.//w:t/text()',namespaces=N))} for i,x in enumerate(d.find('w:body',N))]
(R/'logs/phase6r_baseline_blocks.json').write_text(json.dumps(blocks,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');(R/'logs/phase6r_baseline_text.txt').write_text('\n'.join(f"B{x['body_index']}: {x['text']}" for x in blocks),encoding='utf-8');(R/'logs/phase6r_preconditions.json').write_text(json.dumps({'parent':P,'failed_document_sha256':sha(f),'restored_baseline_sha256':H,'protected_sources_unchanged':len(protected)},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'archive':str(A),'failed_sha256':sha(f),'restored_sha256':H,'protected_checks':len(protected),'archived_evidence_files':sum(x['archived_copy'] for x in inv)}))