from pathlib import Path
import shutil
R=Path('E:/Thesis');p=R/'logs/phase6r_v3_manual_save_integrity.py';src=p.read_text(encoding='utf-8-sig')
old="'field_instructions':d.xpath('//w:instrText/text()',namespaces=N)"
new="'field_instructions':native_fields(d)"
helper='''def native_fields(d):
 stack=[];out=[]
 for e in d.iter():
  tag=E.QName(e).localname
  if tag=='fldSimple':out.append(' '.join(e.get('{'+N['w']+'}instr','').split()))
  elif tag=='fldChar':
   kind=e.get('{'+N['w']+'}fldCharType')
   if kind=='begin':stack.append({'text':'','emitted':False})
   elif kind=='separate' and stack:
    v=' '.join(stack[-1]['text'].split())
    if v:out.append(v)
    stack[-1]['emitted']=True
   elif kind=='end' and stack:
    f=stack.pop();v=' '.join(f['text'].split())
    if v and not f['emitted']:out.append(v)
  elif tag=='instrText' and stack:stack[-1]['text']+=e.text or ''
 return out
'''
assert old in src
shutil.copyfile(R/'logs/phase6r_v3_manual_save_integrity.json',R/'logs/phase6r_v3_manual_save_integrity_initial_serialization.json')
src=src.replace('def inspect(p):',helper+'def inspect(p):').replace(old,new);p.write_text(src,encoding='utf-8')
(R/'logs/phase6r_v3_manual_save_normalization_note.md').write_text('''# Manual-save normalization verification
The first read-only checker compared only w:instrText nodes and flagged a field mismatch. Exact XML inspection proves that Word converted 23 complex caption SEQ fields into w:fldSimple native fields; one caption already used fldSimple. Native numbering instructions and displayed values remain intact. The corrected checker reads both native field representations, combines split instruction runs and normalizes insignificant instruction whitespace. Original checker failure is retained in phase6r_v3_manual_save_integrity_initial_serialization.json; exact differences and XML evidence are retained. No manuscript content or field was edited to make this check pass.
''',encoding='utf-8')
g=R/'.gitignore';s=g.read_text();line='/.tmp.driveupload/'
if line not in s.splitlines():g.write_text(s.rstrip()+'\n# Transient Google Drive upload cache; full project backup is untouched.\n'+line+'\n',encoding='utf-8')
(R/'logs/phase6r_drive_cache_note.md').write_text('''# Drive transient cache exclusion
.tmp.driveupload contains automatically numbered, zlib-compressed upload-cache chunks (344 files at inspection, varying sizes). Only the exact root cache directory is now ignored. No cache or project file was deleted, moved, or removed from Drive. Canonical sources, working manuscripts, documentation, scientific results and manifests remain tracked/trackable. Google Drive remains the full-file backup; GitHub is version-controlled project history.
''',encoding='utf-8')
print('Checker normalization recorded; transient cache exclusion added.',flush=True)
