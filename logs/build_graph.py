from pathlib import Path
import json,subprocess
from graphify.build import build_from_json
from graphify.cluster import cluster,score_all
from graphify.analyze import god_nodes,surprising_connections,suggest_questions
from graphify.report import generate
from graphify.export import to_json
from graphify.cache import save_semantic_cache
from graphify.detect import save_manifest
from graphify.diagnostics import diagnose_extraction,format_diagnostic_report
R=Path.cwd(); O=R/'graphify-out'
ex=json.loads((O/'.graphify_semantic_new.json').read_text(encoding='utf-8-sig'))
d=json.loads((O/'.graphify_detect.json').read_text(encoding='utf-8'))
save_semantic_cache(ex['nodes'],ex['edges'],ex['hyperedges'],root=str(R),allowed_source_files=[f for t in ('document','paper','image') for f in d['files'].get(t,[])],prompt_file=r'C:\Users\fathu\.codex\skills\graphify\references\extraction-spec.md')
G=build_from_json(ex,root=str(R),directed=False)
assert G.number_of_nodes()>0
communities=cluster(G); cohesion=score_all(G,communities)
labels={}
for cid,member in communities.items():
    joined=' '.join(member)
    labels[cid]=('Reference catalogue' if 'catalogue' in joined else 'Legacy flat targets' if 'flat_target' in joined else 'Temporal sequence targets' if 'sequence_target' in joined else 'Dataset and legacy claims' if 'guide' in joined else 'Algorithm references')
gods=god_nodes(G); surprises=surprising_connections(G,communities); questions=suggest_questions(G,communities,labels)
assert to_json(G,communities,str(O/'graph.json'),community_labels=labels)
report=generate(G,communities,cohesion,labels,gods,surprises,d,{'input':0,'output':0},str(R),suggested_questions=questions)
report += '\n## Phase 1 coverage and cost limits\nOnly HTML and reference Markdown were supported. Three DOCX conversions failed; ipynb/CSV/ZIP content is not represented. Separate notebook/v5 static audits provide the missing source evidence. No external bibliographic verification. Semantic extraction used one session sub-agent. Token counts displayed as zero by the library are placeholders; actual token usage and monetary cost were not exposed and are UNKNOWN, not zero-cost. This graph represents claims and relationships, not validated forecasting performance.\n'
(O/'GRAPH_REPORT.md').write_text(report,encoding='utf-8')
(O/'.graphify_labels.json').write_text(json.dumps({str(k):v for k,v in labels.items()}),encoding='utf-8')
(O/'.graphify_analysis.json').write_text(json.dumps({'communities':communities,'cohesion':cohesion,'gods':gods,'surprises':surprises,'questions':questions},indent=2),encoding='utf-8')
diag=diagnose_extraction(ex,directed=False,root=str(R))
(O/'graph_health.json').write_text(json.dumps(diag,indent=2),encoding='utf-8')
(O/'cost.json').write_text(json.dumps({'runs':[{'date':'2026-10-01','files':2,'input_tokens':None,'output_tokens':None,'cost':None,'note':'Session sub-agent usage unavailable; extraction zeros are placeholders'}],'total_input_tokens':None,'total_output_tokens':None},indent=2),encoding='utf-8')
save_manifest(d['files'],root=str(R),scan_corpus={f for fl in d['files'].values() for f in fl})
r=subprocess.run(['graphify','export','html','--graph',str(O/'graph.json'),'--labels',str(O/'.graphify_labels.json')],cwd=R,capture_output=True,text=True)
assert r.returncode==0,(r.stdout,r.stderr)
b=subprocess.run(['graphify','benchmark',str(O/'graph.json')],cwd=R,capture_output=True,text=True)
(O/'benchmark.txt').write_text(b.stdout+b.stderr,encoding='utf-8')
print(json.dumps({'nodes':G.number_of_nodes(),'edges':G.number_of_edges(),'communities':len(communities),'diagnostic':diag,'html_export':r.stdout,'benchmark_returncode':b.returncode},ensure_ascii=True))
