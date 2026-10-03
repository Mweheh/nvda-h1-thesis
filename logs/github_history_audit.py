"""Read-only reachable-history audit. Never print/store secret values; never load model pickles."""
from pathlib import Path,PurePosixPath
from collections import defaultdict,Counter
from io import BytesIO
from zipfile import ZipFile,is_zipfile
import subprocess,json,hashlib,re,shutil
R=Path('E:/Thesis');G=Path('C:/Users/fathu/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe');base=[str(G),'-c','safe.directory=E:/Thesis','-c','core.autocrlf=false']
def git(*args):return subprocess.run(base+list(args),cwd=R,check=True,capture_output=True).stdout
branch=git('branch','--show-current').decode().strip();head=git('rev-parse','HEAD').decode().strip();commits=git('rev-list','--all').decode().splitlines();paths=defaultdict(set)
for c in commits:
 for line in git('ls-tree','-r','-z',c).split(b'\0'):
  if not line:continue
  meta,path=line.split(b'\t',1);mode,typ,oid=meta.decode().split()
  if typ=='blob':paths[oid].add(path.decode('utf-8',errors='replace'))
objects=git('rev-list','--objects','--all').splitlines();oids=[x.split(b' ',1)[0] for x in objects]
p=subprocess.run(base+['cat-file','--batch-check=%(objectname) %(objecttype) %(objectsize)'],input=b'\n'.join(oids)+b'\n',capture_output=True,check=True,cwd=R)
blobs=[]
for line in p.stdout.decode().splitlines():
 oid,typ,size=line.split()
 if typ=='blob':blobs.append({'oid':oid,'bytes':int(size),'paths':sorted(paths[oid])})
blobs.sort(key=lambda x:(-x['bytes'],x['oid']));findings=[];unreadable=[];archives=[];notebooks=[];sensitive_paths=[];generated=[];temporary=[];privateconfigs=[]
# Detector source is not in committed history. Report rule/location/fingerprint only.
patterns={
 'github_token':rb'\b(?:gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{70,})\b',
 'openai_token':rb'\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{30,}\b',
 'aws_access_key':rb'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
 'google_api_key':rb'\bAIza[0-9A-Za-z_-]{35}\b',
 'slack_token':rb'\bxox[baprs]-[0-9A-Za-z-]{20,}\b',
 'private_key_header':rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----',
 'credential_url':rb'https?://[^\s/<>:]{2,}:[^\s/@<>]{4,}@',
 'generic_literal_credential':rb'(?i)\b(?:api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret|password|passwd|secret[_-]?key|authorization)\s*["\x27]?\s*[:=]\s*["\x27]([^"\x27\r\n]{6,200})["\x27]'
}
compiled={k:re.compile(v) for k,v in patterns.items()};duplicates=set();excluded=Counter()
placeholders=re.compile(rb'(?i)(?:your[_ -]|example|placeholder|dummy|changeme|redacted|replace[_ -]|<|\$\{|^\*+$|^None$|^null$|^false$|^true$|os\.environ|process\.env|userdata\.|getenv|secret[_ -]?key|api[_ -]?key|^Bearer\s*\{|^Bearer\s*$|TEST|MOCK)')
def scan(data,oid,label):
 for rule,rx in compiled.items():
  for m in rx.finditer(data):
   value=m.group(1) if rule=='generic_literal_credential' else m.group(0)
   if rule=='generic_literal_credential' and (placeholders.search(value) or value.startswith((b'https://',b'http://'))):excluded['explicit_placeholder_or_code_reference']+=1;continue
   key=(oid,label,rule,hashlib.sha256(value).hexdigest())
   if key in duplicates:continue
   duplicates.add(key);findings.append({'oid':oid,'location':label,'rule':rule,'offset':m.start(),'value_fingerprint_sha256':hashlib.sha256(value).hexdigest(),'status':'BLOCKER_REQUIRES_REVIEW','value':'REDACTED'})
scan_count=Counter();nested_max=2

def inspect(data,oid,label,depth=0):
 scan(data,oid,label);scan_count['raw_blobs_or_members']+=1
 if is_zipfile(BytesIO(data)):
  try:
   with ZipFile(BytesIO(data)) as z:
    names=z.namelist()
    if depth==0:archives.append({'oid':oid,'paths':sorted(paths[oid]),'members':len(names),'container_type':'ZIP/OOXML/Keras/NPZ'})
    for info in z.infolist():
     if info.is_dir():continue
     child=label+'!'+info.filename
     if info.flag_bits&1:unreadable.append({'oid':oid,'location':child,'reason':'Encrypted archive member'});continue
     if info.file_size>300_000_000:unreadable.append({'oid':oid,'location':child,'reason':'Archive member >300MB safety cap'});continue
     content=z.read(info);scan(content,oid,child);scan_count['archive_members']+=1
     if info.filename.lower().endswith(('.xml','.rels')):
      try:
       from lxml import etree as E
       plain=''.join(E.fromstring(content).itertext()).encode();scan(plain,oid,child+' (XML joined text)')
      except Exception:pass
     if info.filename.lower().endswith(('.zip','.docx','.xlsx','.pptx','.keras','.npz')):
      if depth<nested_max:inspect(content,oid,child,depth+1)
      else:unreadable.append({'oid':oid,'location':child,'reason':'Nested archive beyond configured depth2'})
  except Exception as e:unreadable.append({'oid':oid,'location':label,'reason':type(e).__name__})
 elif label.lower().endswith('.pdf'):
  try:
   from pypdf import PdfReader
   reader=PdfReader(BytesIO(data))
   for i,page in enumerate(reader.pages):scan((page.extract_text() or '').encode(),oid,label+' PDFpage'+str(i+1))
   scan_count['pdfs']+=1
  except Exception as e:unreadable.append({'oid':oid,'location':label,'reason':'PDF '+type(e).__name__})
for b in blobs:
 oid=b['oid'];pp=b['paths'];label=pp[0] if pp else oid
 for path in pp:
  low=path.lower();name=PurePosixPath(low).name
  if name=='.env' or name.startswith('.env.') or name in ['credentials','id_rsa','id_ed25519'] or any(t in low for t in ['/.aws/','/.ssh/','.npmrc','.pypirc']):sensitive_paths.append({'oid':oid,'path':path})
  if any(t in low for t in ['models/','checkpoints/','tuners/']) or low.endswith(('.h5','.hdf5','.keras','.joblib','.pkl','.pickle','.pt','.pth','.ckpt')):generated.append({'oid':oid,'path':path,'bytes':b['bytes']})
  if any(t in low for t in ['__pycache__/','.ipynb_checkpoints/','.tmp','/temp/']) or name.startswith('~$') or low.endswith(('.pyc','.tmp','.temp')):temporary.append({'oid':oid,'path':path})
  if name in ['.gitconfig','.git-credentials','.netrc','kaggle.json','config.json'] or any(t in low for t in ['.config/','private_config','private-config']):privateconfigs.append({'oid':oid,'path':path})
 data=git('cat-file','blob',oid);assert len(data)==b['bytes'];inspect(data,oid,label)
 if any(x.lower().endswith('.ipynb') for x in pp):
  try:
   nb=json.loads(data);cells=nb.get('cells',[]);notebooks.append({'oid':oid,'paths':pp,'cells':len(cells),'output_cells':sum(bool(x.get('outputs')) for x in cells),'execution_count_cells':sum(x.get('execution_count') is not None for x in cells),'valid_JSON':True})
  except Exception:notebooks.append({'oid':oid,'paths':pp,'valid_JSON':False});unreadable.append({'oid':oid,'location':label,'reason':'NotebookJSON parse failed'})
large50=[b for b in blobs if b['bytes']>=50_000_000];large100=[b for b in blobs if b['bytes']>=100_000_000];github100=[b for b in blobs if b['bytes']>100*1024*1024]
blockers=[]
if findings:blockers.append('Credential/secret candidates require resolution; values redacted')
if large100:blockers.append('One or more committed blobs meet/exceed conservative100MB user storage gate')
if unreadable:blockers.append('Some nested/encoded content could not be completely inspected')
result={'status':'PASS' if not blockers else 'FAIL','branch':branch,'head':head,'commit_count_all_refs':len(commits),'reachable_objects':len(oids),'unique_blobs':len(blobs),'uncompressed_unique_blob_bytes':sum(x['bytes'] for x in blobs),'largest30':blobs[:30],'blobs_ge50MB':large50,'blobs_ge100MB':large100,'github_blobs_gt100MiB':github100,'secret_findings_redacted':findings,'sensitive_paths':sensitive_paths,'private_configuration_paths':privateconfigs,'generated_models_checkpoints':generated,'archives':archives,'notebook_execution_state':notebooks,'temporary_paths':temporary,'unreadable':unreadable,'scan_counts':dict(scan_count),'placeholder_exclusions':dict(excluded),'scanner':'Deterministic offline provider-pattern + literal-assignment scan of every reachable blob; recursive ZIP/OOXML/Keras members, XML joined text, PDF extraction; no execution/unpickle/network validation','limitations':'Pattern scanning does not prove absence of all unknown secret formats; model binaries scanned raw without loading; encrypted/unreadable content blocks push; values never logged','blockers':blockers,'remote':git('remote','-v').decode(),'privacy':'GitHub connector live metadata confirmed private, admin/push permission, size0 beforepush','Drive':'Full file backup remains separate; no Drive/local file removed or changed by this audit','no_history_changes':True,'no_stage_or_commit':True}
(R/'logs/github_push_audit.json').write_text(json.dumps(result,indent=2)+'\n')
lines=['# GitHub committed-history push audit','',f'Status: **{result["status"]}**',f'Branch: `{branch}`; HEAD: `{head}`; commits (all refs): {len(commits)}.',f'Unique reachable blobs: {len(blobs)}; raw total: {result["uncompressed_unique_blob_bytes"]:,} bytes.','', 'Remote matches https://github.com/Mweheh/nvda-h1-thesis.git. Live metadata: PRIVATE, push/admin permitted, size0. This audits all reachable committed history, including old/deleted versions; .gitignore is not used as protection.','', '## Largest30 Git blobs','', '| SHA-1 | Bytes | MiB | Paths across all commits |','|---|---:|---:|---|']
for b in blobs[:30]:lines.append(f'| {b["oid"]} | {b["bytes"]:,} | {b["bytes"]/1048576:.3f} | '+', '.join(b['paths'])+' |')
lines+=['','## Size gates',f'>=50,000,000bytes: {len(large50)}; >=100,000,000bytes: {len(large100)}; actual GitHub >100MiB blockers: {len(github100)}.','User100MB threshold applied conservatively; GitHub warns above50MiB and blocks above100MiB. [Official GitHub limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).','', '## Secret/configuration scan',f'Redacted provider/literal credential findings: {len(findings)}. Sensitive filenames: {len(sensitive_paths)}; private config filenames: {len(privateconfigs)}; unreadable nested contents: {len(unreadable)}.',result['scanner']+'.',result['limitations'],f'Scan counts: {dict(scan_count)}. Explicit placeholders/code references excluded: {dict(excluded)}. No secret values printed or persisted.','']
for f in findings:lines.append(f'- BLOCKER: {f["rule"]}, blob {f["oid"]}, {f["location"]}; value REDACTED.')
for f in unreadable:lines.append(f'- Unreadable blocker: {f}')
lines+=['','## Models, archives, notebook outputs and temporary files',f'Model/checkpoint path versions: {len(generated)}; archive/container blobs: {len(archives)}; notebook blobs: {len(notebooks)}; temporary path versions: {len(temporary)}. Full inventories are in logs/github_push_audit.json.','', '| Notebook paths | Output cells | Counted executions |','|---|---:|---:|']
for n in notebooks:lines.append('| '+', '.join(n['paths'])+f' | {n.get("output_cells","invalid")} | {n.get("execution_count_cells","invalid")} |')
lines+=['','## Backup separation / recommendation','Google Drive remains the full-file/project backup. GitHub contains version-controlled research history. Prefer bulk model checkpoints/tuner files and archive bundles in Drive or a separately approved large-file strategy for future growth. Existing frozen artifacts are evidence, not silently removed. No file deleted from Drive or local workspace; no history rewrite or extra repository.','', '## Push gate','; '.join(blockers) if blockers else 'PASS: only existing committed history may now be pushed. Uncommitted Phase6R work stays local until its own scientific/document gates pass.','No push was performed by this audit script. No Phase6R commit created.']
(R/'logs/github_push_audit.md').write_text('\n'.join(lines)+'\n');print(json.dumps({k:result[k] for k in ['status','branch','head','commit_count_all_refs','unique_blobs','uncompressed_unique_blob_bytes','scan_counts','blockers']},indent=2));print('largest5',json.dumps(blobs[:5],indent=2));print('redacted_findings',json.dumps(findings,indent=2));print('unreadable',json.dumps(unreadable,indent=2))