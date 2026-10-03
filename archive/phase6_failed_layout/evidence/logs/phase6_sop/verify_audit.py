from pathlib import Path
import csv,re,json,hashlib
root=Path('E:/Thesis');out=root/'logs/phase6_sop'
with (root/'results/phase6/sop_requirements.csv').open(encoding='utf-8-sig',newline='') as f:rd=csv.DictReader(f);rows=list(rd);cols=rd.fieldnames
assert len(rows)==93;assert len({r['requirement_id'] for r in rows})==93
expected=['requirement_id','requirement','source_document','source_location','category','mandatory_or_conditional','manuscript_status','administrative_status','action_required','evidence'];assert cols==expected
sources={p.relative_to(out/'extracted').as_posix():p for p in (out/'extracted').rglob('*') if p.is_file()}
assert all(r['source_document'] in sources for r in rows)
texts={'Panduan Skripsi 2017-rev2.docx':out/'20_Panduan Skripsi 2017-rev2.txt','SOP Proposal dan Skripsi - rev4.pdf':out/'32_SOP Proposal dan Skripsi - rev4.txt','Pernyataan komitmen lulus SULIET.docx':out/'30_Pernyataan komitmen lulus SULIET.txt','Syarat Perubahan Data Pokok Mahasiswa di SIMAK.pdf':out/'23_Syarat Perubahan Data Pokok Mahasiswa di SIMAK.txt'}
norm=lambda x:re.sub(r'\s+',' ',re.sub(r'(?m)^P\d+:\s*','',x)).strip()
for r in rows:
 quote=r['evidence'].split('Local clause: "',1)[1].split('". ',1)[0]
 assert norm(quote) in norm(texts[Path(r['source_document']).name].read_text(encoding='utf-8')),(r['requirement_id'],quote)
archive=root/'SOP Jur TI-20260916T171732Z-1-001.zip';ah=hashlib.sha256(archive.read_bytes()).hexdigest();assert ah=='2ab4536958b9b39d6191c19e3df2bceb703c0b1ad6c30a666f75ddcd33a43f98'
files=['FACULTY_SOP_AUDIT.md','ADMIN_READINESS_CHECKLIST.md','results/phase6/sop_requirements.csv','logs/phase6_sop_research.md']
checks={'csv_columns_pass':True,'unique_ids_pass':True,'93_quotes_match_source':True,'source_paths_present':True,'archive_preserved':True,'original_manuscript_readonly_snapshot_sha256':'5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e','output_sha256':{x:hashlib.sha256((root/x).read_bytes()).hexdigest() for x in files}}
(out/'audit_integrity.json').write_text(json.dumps(checks,indent=2),encoding='utf-8');print(json.dumps(checks,indent=2))
