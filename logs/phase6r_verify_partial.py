from pathlib import Path
import json,hashlib
R=Path('E:/Thesis')
s=(R/'logs/phase6r_verify_post_word.py').read_text(encoding='utf-8')
old="info=load(R/'logs/phase6r_word_render.json');ck('Native Word saved',info.get('save') and info.get('field_update'));ck('Word closed cleanly',info.get('closed_cleanly'))"
new="ck('Native PDF and verified Word page count',False,'BLOCKED: export did not complete; no render record or PDF.');ck('Word closed cleanly by helper',False,'Not certified; native Word process exited before export returned.')"
assert old in s
s=s.replace("if c.tag.rsplit('}',1)[-1]!='rsid'", "if c.tag.rsplit('}',1)[-1] not in ('rsid','lastRenderedPageBreak')")
s=s.replace(old,new).replace("R/'logs/phase6r_post_word_verification.json'","R/'logs/phase6r_partial_post_word_verification.json'")
s=s.replace("'Reference source not found']", "'Reference source not found','No table of contents entries found.']")
s=s.replace("ck('Populated '+title,bool(entries),entries)", "ck('Populated '+title,bool(entries) and not any('No table of contents entries found.' in e for e in entries),entries)")
exec(compile(s,'phase6r_partial_post_word_static_guard','exec'))
manifest={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'diagram').rglob('*')) if p.is_file()}
p=R/'semua_gambar_skripsi.zip';manifest[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
(R/'logs/phase6r_added_sources.json').write_text(json.dumps({'purpose':'New user-supplied immutable provenance inputs; not replacements for frozen scientific figures','sha256':manifest},indent=2)+'\n',encoding='utf-8')