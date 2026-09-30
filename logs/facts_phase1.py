from pathlib import Path
import json,re
root=Path.cwd()
nb=json.loads((root/'logs/ML_Algoritma_Prediksi_NVDA_Fixed_static.json').read_text(encoding='utf-8'))
cells=nb['cells']
report={'code':[{'cell':i,'source':cells[i]['source']} for i in [2,5,13,14,15,21,22,30,42,43,50,51,65]],'output_inventory':[{'cell':c['cell'],'count':c['execution_count'],'types':c['output_types']} for c in cells if c['output_types']]}
old=json.loads((root/'logs/Salinan_dari_ML_Algoritma_Prediksi_NVDA(1)_static.json').read_text(encoding='utf-8'))
report['same_outputs']=[{'fixed_cell':c['cell'],'old_cells':[o['cell'] for o in old['cells'] if o['output_text']==c['output_text']]} for c in cells if c['output_text']]
exe=Path(r'C:\Users\fathu\.local\bin\graphify.exe')
report['graphify_shebangs']=[x.decode(errors='replace') for x in re.findall(rb'#![^\r\n]+',exe.read_bytes())]
(root/'logs/notebook_facts.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=True))
