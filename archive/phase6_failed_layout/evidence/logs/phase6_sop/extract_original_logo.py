from pathlib import Path
from pypdf import PdfReader
from PIL import Image
import hashlib,json
root=Path('E:/Thesis');out=root/'logs/phase6_sop';pdf=out/'extracted/SOP Jur TI/SOP Proposal dan Skripsi/Panduan Skripsi 2017-rev2.pdf'
x=PdfReader(pdf).pages[46]['/Resources']['/XObject']['/Im2'].get_object();b=x.get_data();asset=out/'logo_candidates/UNSRI_cover_Panduan2017_page47_Im2_original.jpg';asset.write_bytes(b);im=Image.open(asset);print('original JPEG',len(b),im.size)
f=out/'logo_candidates/selected_logo_provenance.json';j=json.loads(f.read_text(encoding='utf-8'));oldhash=j['asset_sha256'];j['asset_path']=str(asset);j['asset_sha256']=hashlib.sha256(b).hexdigest();j['original_stream_bytes_identical']=asset.read_bytes()==b;j['extraction_note']='Selected original DCTDecode stream bytes directly; pypdf page.images convenience output re-encoded JPEG and is not selected.';f.write_text(json.dumps(j,indent=2),encoding='utf-8')
f=root/'FACULTY_SOP_AUDIT.md';s=f.read_text(encoding='utf-8');s=s.replace('logs/phase6_sop/logo_candidates/61_Panduan Skripsi 2017-rev2_p47_Im2.jpg','logs/phase6_sop/logo_candidates/UNSRI_cover_Panduan2017_page47_Im2_original.jpg').replace(oldhash,j['asset_sha256']);f.write_text(s,encoding='utf-8')
f=root/'logs/phase6_sop_research.md';s=f.read_text(encoding='utf-8');s=s.replace('exact stream bytes match derivative.','the convenience page.images API re-encoded the JPEG, so the selected asset was subsequently extracted directly from original DCTDecode stream bytes and verified identical.');f.write_text(s,encoding='utf-8');print(json.dumps(j,indent=2))
