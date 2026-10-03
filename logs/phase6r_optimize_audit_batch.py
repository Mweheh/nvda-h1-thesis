from pathlib import Path
p=Path('E:/Thesis/logs/phase6r_github_precommit_audit.py');s=p.read_text(encoding='utf-8-sig')
old="for b in ns['blobs']:\n data=git('cat-file','blob',b['oid']);assert len(data)==b['bytes'];ns['inspect'](data,b['oid'],b['paths'][0])"
new="""oids=[b['oid'] for b in ns['blobs']]
raw=subprocess.run(ns['base']+['cat-file','--batch'],input=('\\n'.join(oids)+'\\n').encode(),cwd=R,capture_output=True,check=True).stdout
pos=0
for b in ns['blobs']:
 end=raw.index(b'\\n',pos);oid,kind,size=raw[pos:end].decode().split();size=int(size);assert oid==b['oid'] and kind=='blob' and size==b['bytes'];data=raw[end+1:end+1+size];assert len(data)==size;pos=end+1+size+1;ns['inspect'](data,oid,b['paths'][0])
del raw
print('COMPLETE_HISTORY_SCANNED',len(oids),flush=True)"""
assert old in s;s=s.replace(old,new);p.write_text(s,encoding='utf-8');print('Read-only batch audit prepared',flush=True)
