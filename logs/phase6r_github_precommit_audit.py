from pathlib import Path
import json,hashlib,subprocess,re
R=Path('E:/Thesis');L=R/'logs'
source=(L/'github_history_audit.py').read_text(encoding='utf-8-sig');prefix=source.split('for b in blobs:\n',1)[0];prefix=prefix.replace('def scan(data,oid,label):', '''needles={'github_token':[b'ghp_',b'gho_',b'ghu_',b'ghs_',b'ghr_',b'github_pat_'],'openai_token':[b'sk-'],'aws_access_key':[b'AKIA',b'ASIA'],'google_api_key':[b'AIza'],'slack_token':[b'xoxb-',b'xoxa-',b'xoxp-',b'xoxr-',b'xoxs-'],'private_key_header':[b'-----BEGIN '],'credential_url':[b'http://',b'https://']}
generic_needles=[x for a,b in [(b'api',b'key'),(b'access',b'token'),(b'auth',b'token'),(b'client',b'secret'),(b'secret',b'key')] for x in [a+b,a+b'_'+b,a+b'-'+b]]+[b'password',b'passwd',b'authorization']
def scan(data,oid,label):''')
prefix=prefix.replace(' for rule,rx in compiled.items():\n  for m in rx.finditer(data):',' for rule,rx in compiled.items():\n  if rule in needles and not any(n in data for n in needles[rule]):continue\n  if rule=="generic_literal_credential" and not any(n in data.lower() for n in generic_needles):continue\n  for m in rx.finditer(data):')
ns={};exec(compile(prefix,'reused_history_audit_definitions','exec'),ns)
git=ns['git'];head=git('rev-parse','HEAD').decode().strip();remote=git('remote','get-url','origin').decode().strip();assert remote=='https://github.com/Mweheh/nvda-h1-thesis.git';assert head=='fb972a16de9e606f6fceae062527b62a5d56460c'
cached=json.loads((L/'github_push_audit.json').read_text())
assert cached['status']=='PASS' and cached['head']==head and cached['commit_count_all_refs']==len(ns['commits']) and cached['unique_blobs']==len(ns['blobs'])
assert cached['largest30']==ns['blobs'][:30] and not cached['secret_findings_redacted'] and not cached['unreadable'] and not cached['blobs_ge100MB']
history_reuse={'basis':'All refs still resolve to the identical audited Phase5 commit/ancestors; immutable Git Merkle root, commit count and full largest30/path inventory match','cached_audit_sha256':hashlib.sha256((L/'github_push_audit.json').read_bytes()).hexdigest(),'cached_audit_path':'logs/github_push_audit.json','history_blobs_covered':len(ns['blobs']),'cached_scan_counts':cached['scan_counts']}
old_oids={x['oid']:x for x in ns['blobs']};new_seen=set();reused_old=0;reused_new=0;new_unique=0
print('UNCHANGED_COMPLETE_HISTORY_AUDIT_VERIFIED',len(ns['blobs']),flush=True)
paths=[x.decode('utf-8') for x in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if x];working=[];sensitive=[]
for rel in paths:
 p=R/rel
 if not p.is_file():continue
 data=p.read_bytes();oid=hashlib.sha256(data).hexdigest();blob_oid=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();ns['paths'][oid].add(rel)
 old_blob=old_oids.get(blob_oid);pdf=data.startswith(b'%PDF')
 if old_blob and (not pdf or old_blob['paths'][0].lower().endswith('.pdf')):reused_old+=1
 elif (oid,pdf) in new_seen:reused_new+=1
 else:
  ns['inspect'](data,oid,rel if not pdf or rel.lower().endswith('.pdf') else rel+'.pdf');new_seen.add((oid,pdf));new_unique+=1
 working.append({'path':rel,'bytes':len(data),'sha256':oid})
 name=p.name.lower();low=rel.lower()
 if name=='.env' or name.startswith('.env.') or name in ['credentials','id_rsa','id_ed25519','.git-credentials','.netrc','kaggle.json','.npmrc','.pypirc'] or any(x in low for x in ['/.aws/','/.ssh/','private_config','private-config']):sensitive.append(rel)
large100=[x for x in ns['blobs'] if x['bytes']>=100000000];new100=[x for x in working if x['bytes']>=100000000];review_doc=json.loads((L/'phase6r_secret_false_positive_review.json').read_text());allow={(x['path'],x['rule'],x['fingerprint']) for x in review_doc['reviewed']};reviewed_false_positives=[x for x in ns['findings'] if (x['location'],x['rule'],x['value_fingerprint_sha256']) in allow];findings=[x for x in ns['findings'] if x not in reviewed_false_positives];unreadable=ns['unreadable'];blockers=[]
if findings:blockers.append('Redacted secret candidates require review')
if unreadable:blockers.append('Unreadable nested content')
if large100 or new100:blockers.append('Blob/file meets100MB user gate')
if sensitive:blockers.append('Sensitive configuration paths require review')
working.sort(key=lambda x:(-x['bytes'],x['path']))
result={'status':'PASS' if not blockers else 'FAIL','head_before_commit':head,'branch':git('branch','--show-current').decode().strip(),'remote':remote,'verified_immutable_history_reuse':history_reuse,'new_unique_payloads_scanned':new_unique,'old_exact_blob_reuses':reused_old,'new_duplicate_payload_reuses':reused_new,'commit_count':len(ns['commits']),'committed_blobs':len(ns['blobs']),'largest30_committed_blobs':ns['blobs'][:30],'proposed_working_file_count':len(working),'largest30_proposed_files':working[:30],'committed_ge100MB':large100,'proposed_ge100MB':new100,'reviewed_false_positives':reviewed_false_positives,'false_positive_review_path':'logs/phase6r_secret_false_positive_review.json','secret_candidates_redacted':findings,'sensitive_config_paths':sensitive,'unreadable':unreadable,'scan_counts':dict(ns['scan_count']),'limitations':'Offline pattern scan cannot prove absence of all unknown secret formats; raw model binaries scanned without unpickling. Archives/OOXML/XML joined text/PDF extracted text scanned. Exact transient Drive-upload cache excluded; no history rewrite or Drive removal.','blockers':blockers}
(L/'phase6r_github_precommit_audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
lines=['# Phase6R committed-history and proposed-file audit','',f'Status: **{result["status"]}**',f'Precommitbranch: {result["branch"]}; HEAD: {head}; committedcheckpoints: {len(ns["commits"])}.',f'All{len(ns["blobs"])}reachablecommittedblobs covered by the verified identical-head full-history audit; all{len(working)}proposedfile paths reviewed, {new_unique}newunique payloads scanned; no reliance on .gitignore for history.','', '## Largest30 committed Git blobs','', '| SHA1 | Bytes | Paths |','|---|---:|---|']
for b in ns['blobs'][:30]:lines.append('| '+b['oid']+' | '+str(b['bytes'])+' | '+', '.join(b['paths'])+' |')
lines+=['','## Added-file / secret / size gates',f'>=100MBhistoricalblobs: {len(large100)}; proposedfiles: {len(new100)}; redactedsecretcandidates: {len(findings)}; unreadablecontainers: {len(unreadable)}; sensitiveconfigpaths: {len(sensitive)}.','LargesthistoricalRFjoblib remains50,491,030bytes: above50decimalMB, below100MB; existingfrozenmodel/checkpointnotebookexecution artifacts are intentionalresearch evidence. Fullgeneratedmodel/archive/output inventories remain in github_push_audit.json; no new training artifactscreatedinrecovery.','Deterministicofflineprovider/literal scan covers fullhistory/proposedfiles and recursiveZIP/OOXML/Keras/PDFtext, does not execute/unpicklemodels or validatekeys online. Secretvaluesneverprinted/stored.','Patternscanlimitations: unknownformats/encodedsecrets mayescape; this is a best-effortaudit.','', '## Backup separation','Drivefullprojectbackup untouched. Prefer futurebulkmodel/checkpoint/archivefilesinDriveoraseparatelyapprovedlargefile strategy. No automaticremoval/rewrite. GitHubcurrentresearchhistoryremainsexistingPRIVATEorigin. Onlyexactroot.tmp.driveuploadgeneratedchunks ignored.','', '## Gate','; '.join(blockers) if blockers else 'PASS for one authorizedPhase6Rcheckpoint followed by standardpush; audit itself makes no commit/push.']
(L/'phase6r_github_precommit_audit.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');(L/'phase6r_proposed_files.json').write_text(json.dumps(working,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','head_before_commit','branch','commit_count','committed_blobs','proposed_working_file_count','scan_counts','blockers']},indent=2),flush=True)
print('REDACTED_FINDINGS',json.dumps(findings,indent=2),flush=True);print('UNREADABLE',json.dumps(unreadable,indent=2),flush=True)
raise SystemExit(0 if result['status']=='PASS' else 1)
