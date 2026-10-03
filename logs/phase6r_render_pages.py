"""Rasterize only the native Word PDF; temporary QA images are not release artifacts."""
from pathlib import Path
from pdf2image import convert_from_path
from pypdf import PdfReader
from PIL import Image,ImageDraw
import hashlib,json,re
R=Path('E:/Thesis');info=json.loads((R/'logs/phase6r_word_render.json').read_text(encoding='utf-8-sig'));pdf=Path(info['pdf']);qa=pdf.parent
assert info['field_update'] and info['save']
reader=PdfReader(pdf);assert len(reader.pages)==info['pages'],(len(reader.pages),info['pages'])
paths=convert_from_path(str(pdf),dpi=100,output_folder=str(qa),fmt='png',paths_only=True,poppler_path=r'C:\Users\fathu\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin',thread_count=2)
for i,p in enumerate(paths,1):Path(p).replace(qa/f'page-{i:03d}.png')
for n in range(1,len(paths)+1,2):
 ims=[Image.open(qa/f'page-{i:03d}.png') for i in range(n,min(n+2,len(paths)+1))];width=sum(im.width for im in ims);height=max(im.height for im in ims)+30
 pair=Image.new('RGB',(width,height),'#eee');draw=ImageDraw.Draw(pair);x=0
 for j,im in enumerate(ims):pair.paste(im,(x,30));draw.text((x+10,8),f'Page {n+j}',fill='black');x+=im.width
 pair.save(qa/f'pair-{n:03d}.png')
texts=[p.extract_text() or '' for p in reader.pages]
(R/'logs/phase6r_rendered_text.txt').write_text('\n\n'.join(f'=== PAGE {i+1} ===\n{t}' for i,t in enumerate(texts)),encoding='utf-8')
record={'word_pages':info['pages'],'pdf_pages':len(reader.pages),'pdf':str(pdf),'qa_directory':str(qa),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'manuscript_sha256':hashlib.sha256((R/'working/SKRIPSI_MASTER_WORKING.docx').read_bytes()).hexdigest(),'dpi':100,'review_images':'pair-NNN.png at 1:1 full-page pixels; pages also individually available','pages':[{'page':i+1,'text_start':t[:160],'characters':len(re.sub(r'\s','',t)),'visually_reviewed':False} for i,t in enumerate(texts)]}
(R/'logs/phase6r_raster_record.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:record[k] for k in ['word_pages','pdf_pages','qa_directory','pdf_sha256','manuscript_sha256']}))