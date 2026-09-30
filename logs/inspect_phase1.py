"""Read-only source inspection. Never imports or executes notebook cells."""
import csv, hashlib, importlib.util, json, subprocess, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'logs'
expected = ['Salinan_dari_ML_Algoritma_Prediksi_NVDA(1).ipynb', 'ML_Algoritma_Prediksi_NVDA_Fixed.ipynb', 'SKRIPSI_FINAL_v4.docx', 'SKRIPSI_FINAL_v5.docx', 'SKRIPSI_FINAL_v6.docx', 'NVidia_stock_history.csv', 'semua_gambar_skripsi.zip', 'DAFTAR_REFERENSI_LENGKAP.md', 'Panduan_Lengkap_ML_NVDA.html', 'SOP Jur TI.zip']
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
files = sorted(ROOT/n for n in expected + ['SOP Jur TI-20260916T171732Z-1-001.zip'] if (ROOT/n).is_file())
inventory = {'root':str(ROOT), 'expected':expected, 'missing':[n for n in expected if not (ROOT/n).is_file()], 'sources':[{'path':p.name,'bytes':p.stat().st_size,'sha256':sha(p)} for p in files]}
(OUT/'source_inventory.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
print(json.dumps(inventory,indent=2))
for p in files:
    if p.suffix == '.ipynb':
        nb=json.loads(p.read_text(encoding='utf-8-sig'))
        records=[]
        lines=[]
        for i,c in enumerate(nb['cells']):
            src=c.get('source',''); src=''.join(src) if isinstance(src,list) else src
            outputs=[]
            for o in c.get('outputs',[]):
                tx=o.get('text',o.get('data',{}).get('text/plain',''))
                outputs.append(''.join(tx) if isinstance(tx,list) else tx)
            records.append({'cell':i,'type':c['cell_type'],'execution_count':c.get('execution_count'),'source':src,'output_text':outputs,'output_types':[o.get('output_type') for o in c.get('outputs',[])]})
            lines.append(f'\n=== CELL {i} ({c["cell_type"]}) execution={c.get("execution_count")} ===\n{src}\nOUTPUTS:\n'+ '\n'.join(outputs)[:14000])
        (OUT/(p.stem+'_static.json')).write_text(json.dumps({'file':p.name,'nbformat':nb['nbformat'],'metadata':nb.get('metadata',{}),'cells':records},indent=2,ensure_ascii=False),encoding='utf-8')
        (OUT/(p.stem+'_static.txt')).write_text('\n'.join(lines),encoding='utf-8')
        print(p.name, 'JSON OK',len(records),'cells')
    elif p.suffix == '.docx':
        with zipfile.ZipFile(p) as z:
            tree=ET.fromstring(z.read('word/document.xml'))
            ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            paras=[''.join(t.text or '' for t in q.findall('.//w:t',ns)) for q in tree.findall('.//w:p',ns)]
            (OUT/(p.stem+'_text.txt')).write_text('\n'.join(f'P{i+1}: {s}' for i,s in enumerate(paras)),encoding='utf-8')
            print(p.name,'paragraphs',len(paras))
    elif p.suffix == '.zip':
        with zipfile.ZipFile(p) as z:
            (OUT/(p.stem+'_members.json')).write_text(json.dumps([{'name':x.filename,'bytes':x.file_size} for x in z.infolist()],indent=2),encoding='utf-8')
            print(p.name,'members',len(z.infolist()))
    elif p.suffix == '.csv':
        with p.open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f); rows=list(reader)
        stats={'rows':len(rows),'columns':reader.fieldnames,'first_row':rows[0],'last_row':rows[-1], 'empty_counts':{k:sum(not r[k].strip() for r in rows) for k in reader.fieldnames}}
        dates=[r.get('Date','') for r in rows]
        stats.update({'duplicate_dates':len(dates)-len(set(dates)),'date_min':min(dates),'date_max':max(dates),'ascending_dates':dates==sorted(dates),'descending_dates':dates==sorted(dates,reverse=True)})
        for k in reader.fieldnames:
            if k=='Date':continue
            try:
                vals=[float(r[k]) for r in rows if r[k].strip()]
                stats.setdefault('numeric',{})[k]={'min':min(vals),'max':max(vals),'nonpositive':sum(v<=0 for v in vals)}
            except ValueError:pass
        (OUT/'data_inspection.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
        print(json.dumps(stats,indent=2))
git={}
for key,args in [('root',['rev-parse','--show-toplevel']),('status',['status','--short']),('head',['rev-parse','HEAD'])]:
    r=subprocess.run(['git',*args],cwd=ROOT,capture_output=True,text=True)
    git[key]={'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
(OUT/'git_before.json').write_text(json.dumps(git,indent=2),encoding='utf-8')
print('GIT',json.dumps(git))
print('GRAPHIFY',importlib.util.find_spec('graphify'))
