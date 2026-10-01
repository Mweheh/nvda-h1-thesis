"""Rasterize temporary Word QA PDF using the bundled Poppler runtime."""
from pathlib import Path
from pdf2image import convert_from_path
from PIL import Image,ImageDraw
import json,hashlib
R=Path('E:/Thesis'); info=json.loads((R/'logs/phase5_word_render.json').read_text(encoding='utf-8-sig'));qa=Path(info['pdf']).parent
pdf_sha=hashlib.sha256(Path(info['pdf']).read_bytes()).hexdigest()
paths=convert_from_path(info['pdf'],dpi=100,output_folder=str(qa),fmt='png',paths_only=True,poppler_path=r'C:\Users\fathu\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin',thread_count=2)
for i,path in enumerate(paths,1):Path(path).replace(qa/f'page-{i:03d}.png')
for start in range(1,len(paths)+1,12):
 canvas=Image.new('RGB',(1200,1780),'#ddd');draw=ImageDraw.Draw(canvas)
 for j,n in enumerate(range(start,min(start+12,len(paths)+1))):
  im=Image.open(qa/f'page-{n:03d}.png');im.thumbnail((390,410));x=(j%3)*400+5;y=(j//3)*440+25;canvas.paste(im,(x,y));draw.text((x,y-20),f'Page {n}',fill='black')
 canvas.save(qa/f'overview-{start:03d}.png')
print('RENDERED',len(paths),'pages',qa)

for n in range(1,len(paths)+1,2):
 pair=Image.new('RGB',(1664,1200),'#eeeeee');draw=ImageDraw.Draw(pair)
 for j,i in enumerate(range(n,min(n+2,len(paths)+1))):
  im=Image.open(qa/f'page-{i:03d}.png');pair.paste(im,(j*832,30));draw.text((j*832+10,8),f'Page {i}',fill='black')
 pair.save(qa/f'pair-{n:03d}.png')
assert pdf_sha==hashlib.sha256(Path(info['pdf']).read_bytes()).hexdigest()
record={'pages':len(paths),'pdf_sha256':pdf_sha,'manuscript_sha256':hashlib.sha256((R/'working/SKRIPSI_MASTER_WORKING.docx').read_bytes()).hexdigest(),'dpi':100,'pair_images':'1:1 pixel scale, two full pages per image; overviews only for navigation'}
(R/'logs/phase5_raster_record.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8',newline='\n')
