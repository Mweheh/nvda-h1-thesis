from pathlib import Path
from pypdf import PdfReader
from PIL import Image
import subprocess,json,hashlib,tempfile
R=Path('E:/Thesis');L=R/'logs';P=L/'phase6r_manual_word_export_v3.pdf';D=R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx';Q=Path(tempfile.gettempdir())/'nvda-phase6r-v3-qa';Q.mkdir(exist_ok=True);old=Path(tempfile.gettempdir())/'nvda-phase6r-v2-qa';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=PdfReader(P);assert len(r.pages)==62;texts=[p.extract_text() or '' for p in r.pages]
record={'status':'RENDER_PENDING','PDF_path':str(P),'PDF_sha256':sha(P),'DOCX_sha256':sha(D),'PDF_pages':62,'Word_pages':62,'Word_count_basis':'Native Word final save62; user confirms manual PDFv3count62','dpi':110,'qa_directory':str(Q),'metadata':{str(k):str(v) for k,v in r.metadata.items()},'pages':[]}
(L/'phase6r_v3_pdf_qa.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');(L/'phase6r_v3_pdf_text.txt').write_text('\n\n'.join(f'=== PAGE {i+1} ===\n{t}' for i,t in enumerate(texts)),encoding='utf-8');print('PDF62_PARSED; rendering',flush=True)
pop=r'C:\Users\fathu\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin\pdftoppm.exe';subprocess.run([pop,'-r','110','-png',str(P),str(Q/'page')],capture_output=True,check=True)
raw=sorted(Q.glob('page-*.png'),key=lambda p:int(p.stem.split('-')[-1]));assert len(raw)==62
for i,p in enumerate(raw,1):
 dst=Q/f'page-{i:03d}.png'
 if p!=dst:p.rename(dst)
changed=[];same=[]
for i,t in enumerate(texts,1):
 p=Q/f'page-{i:03d}.png';base=old/f'page-{i:03d}.png';im=Image.open(p).convert('RGB');pixels=hashlib.sha256(im.tobytes()).hexdigest();eq=False
 if base.is_file():
  prev=Image.open(base).convert('RGB');eq=im.size==prev.size and pixels==hashlib.sha256(prev.tobytes()).hexdigest()
 (same if eq else changed).append(i);record['pages'].append({'page':i,'render_exists':True,'dimensions':list(im.size),'pixel_sha256':pixels,'identical_v2_pixels':eq,'review_basis':'Previously visually reviewed v2page; exact full-page pixel equality' if eq else 'New full-resolution visual review required','visually_reviewed':eq,'text_start':t[:150],'issues':[]})
record.update(status='CHANGED_PAGES_VISUAL_QA_PENDING',all62rendered=True,unchanged_pages=same,changed_pages=changed,reused_verified_pages=len(same),new_reviewed_pages=0)
(L/'phase6r_v3_pdf_qa.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:record[k] for k in ['PDF_sha256','DOCX_sha256','PDF_pages','Word_pages','unchanged_pages','changed_pages','qa_directory']},ensure_ascii=False,indent=2),flush=True)
