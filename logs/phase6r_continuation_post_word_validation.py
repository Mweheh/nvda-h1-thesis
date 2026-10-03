from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,hashlib,csv,re
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def text(e):return ''.join(e.xpath('.//w:t/text()',namespaces=N))
def tree(e):
 if e is None:return None
 return (e.tag,tuple(sorted((k,v) for k,v in e.attrib.items() if not k.rsplit('}',1)[-1].startswith('rsid'))),e.text if (e.text or '').strip() else None,tuple(tree(c) for c in e if c.tag.rsplit('}',1)[-1] not in ['rsid','lastRenderedPageBreak']))
def parts(p):
 with ZipFile(p) as z:assert z.testzip() is None;return {n:z.read(n) for n in z.namelist()}
a=parts(R/'logs/phase6r_continuation_before.docx');b=parts(R/'working/SKRIPSI_MASTER_WORKING.docx');ad=E.fromstring(a['word/document.xml']);bd=E.fromstring(b['word/document.xml']);checks=[]
def ck(n,t,detail=None):checks.append({'name':n,'pass':bool(t),'detail':detail})
for p,h in load(R/'logs/phase6_preconditions.json')['sha256'].items():
 if p!='working/SKRIPSI_MASTER_WORKING.docx':ck('protected:'+p,sha(R/p)==h)
added=load(R/'logs/phase6r_added_sources.json');ck('seven_added_sources',all(sha(R/k)==v for k,v in added['sha256'].items()))
as_=E.fromstring(a['word/styles.xml']);bs=E.fromstring(b['word/styles.xml']);styles={s.get('{'+N['w']+'}styleId'):s for s in bs if s.tag.endswith('}style')};oldstyles=[s for s in as_ if s.tag.endswith('}style')]
for s in oldstyles:ck('existing_style:'+s.get('{'+N['w']+'}styleId'),tree(s)==tree(styles.get(s.get('{'+N['w']+'}styleId'))))
ck('exactly_one_added_style',len(styles)==len(oldstyles)+1)
app=styles['Phase6RAppendixEntry'];head=styles['Heading3'];ck('appendix_effective_format_clone',all(tree(app.find('w:'+t,N))==tree(head.find('w:'+t,N)) for t in ['basedOn','next','pPr','rPr']))
ck('three_appendix_headings_only',len(bd.xpath('//w:p[w:pPr/w:pStyle[@w:val="Phase6RAppendixEntry"]]',namespaces=N))==3)
for tag in ['oMath']:
 ck('91_formulas_unchanged',len(bd.xpath('//m:'+tag,namespaces=N))==91 and [tree(x) for x in ad.xpath('//m:'+tag,namespaces=N)]==[tree(x) for x in bd.xpath('//m:'+tag,namespaces=N)])
ck('all_table_text_unchanged',[text(x) for x in ad.xpath('//w:tbl',namespaces=N)]==[text(x) for x in bd.xpath('//w:tbl',namespaces=N)])
ck('section_properties_unchanged',[tree(x) for x in ad.xpath('//w:sectPr',namespaces=N)]==[tree(x) for x in bd.xpath('//w:sectPr',namespaces=N)])
def images(p,d):
 rels=E.fromstring(p['word/_rels/document.xml.rels']);rs={x.get('Id'):x.get('Target') for x in rels};return [hashlib.sha256(p['word/'+rs[r]]).hexdigest() for r in d.xpath('//a:blip/@r:embed',namespaces=N)]
ai=images(a,ad);bi=images(b,bd);v=load(R/'logs/phase6r_diagram_validation.json');expected=[ai[0]]+[v['diagrams'][n]['png_sha256'] for n in ['lstm_cell_verified','random_forest_verified','research_workflow_h1','sliding_window_h1']]+ai[3:]
ck('exact_13_visible_images_logo_four_diagrams_eight_results',len(bi)==13 and bi==expected,{'expected':len(expected),'actual':len(bi)})
full='\n'.join(text(x) for x in bd.xpath('//w:p',namespaces=N));body=bd.find('w:body',N);paras=[text(x) for x in body if x.tag.endswith('}p')]
for file in ['metrics_final.csv','baseline_metrics.csv']:
 for row in csv.DictReader((R/'results'/file).open()):
  for k in ['RMSE','MAE','MAPE','R2','Directional_Accuracy']:ck('exact_metric:'+row['Model']+':'+k,row[k] in full)
start=paras.index('DAFTAR PUSTAKA');end=paras.index('LAMPIRAN');bib=[x for x in paras[start+1:end] if x.strip()];expected_bib=[x['final_bibliography_entry'] for x in load(R/'logs/phase6_manuscript_changes.json')['reference_actions'] if x.get('final_bibliography_entry')]+load(R/'logs/phase6r_diagram_insertion.json')['new_reference_entries'];ck('26_preserved_plus2_bibliography',sorted(bib)==sorted(expected_bib),len(bib))
for title,next_title,expected_n in [('DAFTAR ISI','DAFTAR GAMBAR',57),('DAFTAR GAMBAR','DAFTAR TABEL',12),('DAFTAR TABEL','DAFTAR LAMPIRAN',13),('DAFTAR LAMPIRAN','BAB I PENDAHULUAN',3)]:
 entries=[x for x in paras[paras.index(title)+1:paras.index(next_title)] if x.strip()];ck('populated_list:'+title,len(entries)==expected_n and not any('No table of contents entries found' in x for x in entries),entries)
ck('no_field_errors',not any(x in full for x in ['Error!','Kesalahan!','Bookmark not defined','Reference source not found','No table of contents entries found']))
record=load(R/'logs/phase6r_continue_word_render.json') if (R/'logs/phase6r_continue_word_render.json').exists() else {};ck('native_saved_fields',record.get('save') and record.get('field_update'));ck('pdf_export_complete',record.get('export_complete'));ck('native_clean_close',record.get('closed_cleanly'))
result={'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','working_sha256':sha(R/'working/SKRIPSI_MASTER_WORKING.docx'),'passed':sum(x['pass'] for x in checks),'total':len(checks),'checks':checks,'word_pages_before_export':record.get('pages'),'visual_QA':'PENDING; no current PDF approval'}
(R/'logs/phase6r_continuation_post_word_validation.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['status','working_sha256','passed','total','word_pages_before_export']},ensure_ascii=False));print('FAILURES',[(x['name'],x['detail']) for x in checks if not x['pass']])