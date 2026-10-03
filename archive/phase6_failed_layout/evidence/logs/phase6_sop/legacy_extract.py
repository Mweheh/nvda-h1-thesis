from pathlib import Path
from pypdf import PdfReader
import importlib.util
out=Path('E:/Thesis/logs/phase6_sop')
print('olefile',bool(importlib.util.find_spec('olefile')))
for f in [out/'extracted/SOP Jur TI/SOP Proposal dan Skripsi 2023/FORM PERPANJANGAN SK PEMBIMBING SKRIPSI.doc',out/'extracted/SOP Jur TI/SOP Proposal dan Skripsi/Lampiran - SOP Proposal dan Skripsi - 2021-rev2.doc']:
 b=f.read_bytes();s=b.decode('utf-16-le',errors='ignore'); import re
 chunks=re.findall(r'[\u0020-\u007e\u00a0-\u024f\r\n\t]{20,}',s)
 t='\n'.join(x for x in chunks if re.search(r'[A-Za-z]{4}',x))
 (out/(f.stem+'_legacy_utf16_derivative.txt')).write_text(t,encoding='utf-8'); print(f.name,t[:7000])
print('GUIDE_BIB_LAST')
g=(out/'20_Panduan Skripsi 2017-rev2.txt').read_text(encoding='utf-8').splitlines();print('\n'.join(g[483:500]))
