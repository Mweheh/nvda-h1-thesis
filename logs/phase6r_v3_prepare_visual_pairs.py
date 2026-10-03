from pathlib import Path
from PIL import Image,ImageDraw
import json
R=Path('E:/Thesis');q=json.loads((R/'logs/phase6r_v3_pdf_qa.json').read_text());D=Path(q['qa_directory']);pages=q['changed_pages'];pairs=[]
for i in range(0,len(pages),2):
 ns=pages[i:i+2];ims=[Image.open(D/f'page-{n:03d}.png').convert('RGB') for n in ns];out=Image.new('RGB',(sum(im.width for im in ims),max(im.height for im in ims)+35),'white');x=0;draw=ImageDraw.Draw(out)
 for n,im in zip(ns,ims):draw.text((x+20,8),f'PDF v3 physical page {n}',fill='black');out.paste(im,(x,35));x+=im.width
 p=D/f'review-pair-{i//2+1:02d}.png';out.save(p);pairs.append({'path':str(p),'pages':ns})
(R/'logs/phase6r_v3_visual_pairs.json').write_text(json.dumps(pairs,indent=2)+'\n');print(json.dumps(pairs),flush=True)
for name in ['.gitignore','release/RELEASE_MANIFEST.json']:
 p=R/name
 if p.exists():print(name,p.read_text(encoding='utf-8-sig')[:3000],flush=True)
cache=R/'.tmp.driveupload';files=[p for p in cache.iterdir() if p.is_file()] if cache.is_dir() else [];print('CACHE',len(files),[(p.name,p.stat().st_size,p.read_bytes()[:12].hex()) for p in files[:5]],flush=True)
