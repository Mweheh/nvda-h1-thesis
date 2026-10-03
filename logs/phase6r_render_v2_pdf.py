from pathlib import Path
from pypdf import PdfReader
from PIL import Image,ImageDraw
from zipfile import ZipFile
from lxml import etree as E
import subprocess,hashlib,json,tempfile
R=Path('E:/Thesis');P=R/'logs/phase6r_manual_word_export_v2.pdf';W=R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx';original=R/'working/SKRIPSI_MASTER_WORKING.docx';qa=Path(tempfile.gettempdir())/'nvda-phase6r-v2-qa';qa.mkdir(exist_ok=True);pop=Path('C:/Users/fathu/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/Library/bin')
assert P.exists() and W.exists() and original.exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(original)=='23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b'
reader=PdfReader(P);texts=[p.extract_text() or '' for p in reader.pages];assert len(texts)==62
with ZipFile(W) as z:assert z.testzip() is None;app=E.fromstring(z.read('docProps/app.xml'))
props={E.QName(e).localname:e.text for e in app};metadata={str(k):str(v) for k,v in reader.metadata.items()}
record={'status':'VISUAL_QA_PENDING','pdf_path':str(P),'pdf_pages':len(texts),'word_live_page_count':62,'word_count_basis':'User attachment manual export confirmation2026-10-03','word_saved_property_pages':props.get('Pages'),'pdf_metadata':metadata,'pdf_sha256':sha(P),'numbered_docx_sha256':sha(W),'preserved_docx_sha256':sha(original),'qa_directory':str(qa),'dpi':110,'pages':[{'page':i+1,'text_start':t[:200],'text_chars':len(t.strip()),'visually_reviewed':False,'issues':[]} for i,t in enumerate(texts)]}
(R/'logs/phase6r_v2_pdf_text.txt').write_text('\n\n'.join(f'=== PAGE {i+1} ===\n{t}' for i,t in enumerate(texts)),encoding='utf-8');(R/'logs/phase6r_v2_pdf_qa.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:record[k] for k in ['pdf_pages','word_live_page_count','word_saved_property_pages','pdf_metadata','pdf_sha256','numbered_docx_sha256','preserved_docx_sha256','qa_directory']},indent=2),flush=True)
for i,t in enumerate(texts):print(f'{i+1:02d}: '+repr(t[:65])+' ... '+repr(t[-65:]),flush=True)
subprocess.run([str(pop/'pdftoppm.exe'),'-r','110','-png',str(P),str(qa/'page')],check=True,capture_output=True)
raw=sorted(qa.glob('page-*.png'),key=lambda p:int(p.stem.split('-')[-1]));assert len(raw)==len(texts)
for i,p in enumerate(raw,1):
 if p.name!=f'page-{i:03d}.png':p.rename(qa/f'page-{i:03d}.png')
for n in range(1,len(texts)+1,2):
 ims=[Image.open(qa/f'page-{i:03d}.png').convert('RGB') for i in range(n,min(n+2,len(texts)+1))];out=Image.new('RGB',(sum(i.width for i in ims),max(i.height for i in ims)+30),'#eeeeee');draw=ImageDraw.Draw(out);x=0
 for i,im in enumerate(ims):out.paste(im,(x,30));draw.text((x+10,8),f'PDF v2 page {n+i}',fill='black');x+=im.width
 out.save(qa/f'pair-{n:03d}.png')
record['render_complete']=True;(R/'logs/phase6r_v2_pdf_qa.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print('RENDER_COMPLETE',len(texts),flush=True)
