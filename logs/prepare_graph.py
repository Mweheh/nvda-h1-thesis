from pathlib import Path
import json,sys
from graphify.detect import detect
from graphify.extract import collect_files,extract
from graphify.cache import check_semantic_cache
root=Path.cwd(); out=root/'graphify-out'; out.mkdir(exist_ok=True)
(out/'.graphify_python').write_text(sys.executable,encoding='utf-8')
(out/'.graphify_root').write_text(str(root),encoding='utf-8')
d=detect(root)
(out/'.graphify_detect.json').write_text(json.dumps(d,indent=2),encoding='utf-8')
files=[Path(f) for f in d.get('files',{}).get('code',[])]
a=extract(files,cache_root=root) if files else {'nodes':[],'edges':[],'input_tokens':0,'output_tokens':0}
(out/'.graphify_ast.json').write_text(json.dumps(a,indent=2),encoding='utf-8')
all_files=[f for t in ('document','paper','image') for f in d['files'].get(t,[])]
spec=r'C:\Users\fathu\.codex\skills\graphify\references\extraction-spec.md'
n,e,h,u=check_semantic_cache(all_files,root=str(root),prompt_file=spec)
(out/'.graphify_uncached.txt').write_text('\n'.join(u),encoding='utf-8')
print(json.dumps({'files':d['files'],'total_files':d['total_files'],'total_words':d.get('total_words'),'skipped_sensitive':d.get('skipped_sensitive',[]),'ast_nodes':len(a['nodes']),'uncached':u},ensure_ascii=True))
