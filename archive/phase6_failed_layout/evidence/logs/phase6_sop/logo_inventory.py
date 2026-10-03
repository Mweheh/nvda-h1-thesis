from pathlib import Path
import zipfile,io,json
from PIL import Image
from pypdf import PdfReader
out=Path('E:/Thesis/logs/phase6_sop');base=out/'extracted';dest=out/'logo_candidates';dest.mkdir(exist_ok=True)
records=[]
for p in base.rglob('*.docx'):
 with zipfile.ZipFile(p) as z:
  for n in z.namelist():
   if not n.startswith('word/media/'):continue
   b=z.read(n)
   try:
    im=Image.open(io.BytesIO(b));w,h=im.size
   except Exception:continue
   rec={'source':p.relative_to(base).as_posix(),'location':n,'width':w,'height':h,'format':im.format}
   name=str(len(records))+'_'+p.stem+'_'+Path(n).name;dp=dest/name;dp.write_bytes(b);rec['path']=str(dp);records.append(rec)
for p in [base/'SOP Jur TI/SOP Proposal dan Skripsi/Panduan Skripsi 2017-rev2.pdf',base/'SOP Jur TI/SOP Proposal dan Skripsi 2023/SOP Proposal dan Skripsi - rev4.pdf']:
 r=PdfReader(p)
 for i,page in enumerate(r.pages):
  for j,im in enumerate(page.images):
   b=im.data
   try:pic=Image.open(io.BytesIO(b));w,h=pic.size
   except Exception:continue
   rec={'source':p.relative_to(base).as_posix(),'location':f'PDF page {i+1}, image {j+1} ({im.name})','width':w,'height':h,'format':pic.format}
   name=str(len(records))+'_'+p.stem+'_p'+str(i+1)+'_'+im.name;dp=dest/name;dp.write_bytes(b);rec['path']=str(dp);records.append(rec)
(dest/'inventory.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
for r in records:print(json.dumps(r,ensure_ascii=False))
