import re,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
out=Path('E:/Thesis/logs/phase6_sop')
for f in [out/'extracted/SOP Jur TI/SOP Proposal dan Skripsi 2023/FORM PERPANJANGAN SK PEMBIMBING SKRIPSI.doc',out/'extracted/SOP Jur TI/SOP Proposal dan Skripsi/Lampiran - SOP Proposal dan Skripsi - 2021-rev2.doc']:
 chunks=re.findall(r'[\x09\x0d\x0a\x20-\x7e]{20,}',f.read_bytes().decode('cp1252',errors='ignore'))
 t='\n'.join(x for x in chunks if re.search(r'[A-Za-z]{4}',x));(out/(f.stem+'_legacy_ansi_derivative.txt')).write_text(t,encoding='utf-8');print(f.name,t[:14000])
