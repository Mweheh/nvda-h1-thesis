from pathlib import Path
R=Path('E:/Thesis');p=R/'logs/phase6r_github_precommit_audit.py';s=p.read_text(encoding='utf-8-sig')
start=s.index("oids=[b['oid'] for b in ns['blobs']]");end=s.index("paths=[x.decode",start)
replacement="""cached=json.loads((L/'github_push_audit.json').read_text())
assert cached['status']=='PASS' and cached['head']==head and cached['commit_count_all_refs']==len(ns['commits']) and cached['unique_blobs']==len(ns['blobs'])
assert cached['largest30']==ns['blobs'][:30] and not cached['secret_findings_redacted'] and not cached['unreadable'] and not cached['blobs_ge100MB']
history_reuse={'basis':'All refs still resolve to the identical audited Phase5 commit/ancestors; immutable Git Merkle root, commit count and full largest30/path inventory match','cached_audit_sha256':hashlib.sha256((L/'github_push_audit.json').read_bytes()).hexdigest(),'cached_audit_path':'logs/github_push_audit.json','history_blobs_covered':len(ns['blobs']),'cached_scan_counts':cached['scan_counts']}
old_oids={x['oid']:x for x in ns['blobs']};new_seen=set();reused_old=0;reused_new=0;new_unique=0
print('UNCHANGED_COMPLETE_HISTORY_AUDIT_VERIFIED',len(ns['blobs']),flush=True)
"""
s=s[:start]+replacement+s[end:]
old="data=p.read_bytes();oid=hashlib.sha256(data).hexdigest();ns['paths'][oid].add(rel);ns['inspect'](data,oid,rel);working.append({'path':rel,'bytes':len(data),'sha256':oid})"
new="""data=p.read_bytes();oid=hashlib.sha256(data).hexdigest();blob_oid=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\\0'+data).hexdigest();ns['paths'][oid].add(rel)
 old_blob=old_oids.get(blob_oid);pdf=data.startswith(b'%PDF')
 if old_blob and (not pdf or old_blob['paths'][0].lower().endswith('.pdf')):reused_old+=1
 elif (oid,pdf) in new_seen:reused_new+=1
 else:
  ns['inspect'](data,oid,rel if not pdf or rel.lower().endswith('.pdf') else rel+'.pdf');new_seen.add((oid,pdf));new_unique+=1
 working.append({'path':rel,'bytes':len(data),'sha256':oid})"""
assert old in s;s=s.replace(old,new)
s=s.replace("'commit_count':len(ns['commits'])","'verified_immutable_history_reuse':history_reuse,'new_unique_payloads_scanned':new_unique,'old_exact_blob_reuses':reused_old,'new_duplicate_payload_reuses':reused_new,'commit_count':len(ns['commits'])")
s=s.replace("'All{len(ns[\"blobs\"])}reachablecommittedblobs and{len(working)}proposedworkingfiles scanned; no reliance on .gitignore for history.'","'All{len(ns[\"blobs\"])}reachablecommittedblobs covered by the verified identical-head full-history audit; all{len(working)}proposedfile paths reviewed, {new_unique}newunique payloads scanned; no reliance on .gitignore for history.'")
# Necessary-byte prefilters avoid expensive regex passes on large binaries when matching is impossible.
oldprefix="ns={};exec(compile(prefix,'reused_history_audit_definitions','exec'),ns)"
newprefix="""prefix=prefix.replace('def scan(data,oid,label):', '''needles={'github_token':[b'ghp_',b'gho_',b'ghu_',b'ghs_',b'ghr_',b'github_pat_'],'openai_token':[b'sk-'],'aws_access_key':[b'AKIA',b'ASIA'],'google_api_key':[b'AIza'],'slack_token':[b'xoxb-',b'xoxa-',b'xoxp-',b'xoxr-',b'xoxs-'],'private_key_header':[b'-----BEGIN '],'credential_url':[b'http://',b'https://']}
generic_needles=[x for a,b in [(b'api',b'key'),(b'access',b'token'),(b'auth',b'token'),(b'client',b'secret'),(b'secret',b'key')] for x in [a+b,a+b'_'+b,a+b'-'+b]]+[b'password',b'passwd',b'authorization']
def scan(data,oid,label):''')
prefix=prefix.replace(' for rule,rx in compiled.items():\\n  for m in rx.finditer(data):',' for rule,rx in compiled.items():\\n  if rule in needles and not any(n in data for n in needles[rule]):continue\\n  if rule==\"generic_literal_credential\" and not any(n in data.lower() for n in generic_needles):continue\\n  for m in rx.finditer(data):')
ns={};exec(compile(prefix,'reused_history_audit_definitions','exec'),ns)"""
assert oldprefix in s;s=s.replace(oldprefix,newprefix);p.write_text(s,encoding='utf-8');print('Immutable-history reuse and necessary-prefix scan prepared',flush=True)
