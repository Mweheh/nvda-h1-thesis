from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import hashlib,json
R=Path('E:/Thesis');N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
 with ZipFile(p) as z: assert z.testzip() is None;return {n:z.read(n) for n in z.namelist()}
a=load(R/'logs/phase6r_continuation_before.docx');b=load(R/'working/SKRIPSI_MASTER_WORKING.docx');ad=E.fromstring(a['word/document.xml']);bd=E.fromstring(b['word/document.xml']);checks={}
def normalized(e):
 e=E.fromstring(E.tostring(e))
 for x in e.xpath('.//w:lastRenderedPageBreak',namespaces=N):x.getparent().remove(x)
 return E.tostring(e,method='c14n')
checks['all_original_media_bytes_preserved']=all(b[k]==v for k,v in a.items() if k.startswith('word/media/'))
checks['formula_91_semantically_unchanged']=[normalized(x) for x in ad.xpath('//m:oMath',namespaces=N)]==[normalized(x) for x in bd.xpath('//m:oMath',namespaces=N)] and len(bd.xpath('//m:oMath',namespaces=N))==91
checks['all_tables_unchanged']=[normalized(x) for x in ad.xpath('//w:tbl',namespaces=N)]==[normalized(x) for x in bd.xpath('//w:tbl',namespaces=N)]
as_=E.fromstring(a['word/styles.xml']);bs=E.fromstring(b['word/styles.xml']);lookup={x.get('{'+N['w']+'}styleId'):x for x in bs};checks['all_existing_styles_unchanged']=all(normalized(x)==normalized(lookup[x.get('{'+N['w']+'}styleId')]) for x in as_ if x.get('{'+N['w']+'}styleId') is not None)
checks['only_one_isolated_new_style']=len(bs)==len(as_)+1 and 'Phase6RAppendixEntry' in lookup
frozen=json.loads((R/'logs/phase6_preconditions.json').read_text())['sha256'];checks['125_protected_source_science_hashes']=all(sha(R/k)==v for k,v in frozen.items() if k!='working/SKRIPSI_MASTER_WORKING.docx')
v=json.loads((R/'logs/phase6r_diagram_validation.json').read_text());rels=E.fromstring(b['word/_rels/document.xml.rels']);lookup={x.get('Id'):x.get('Target') for x in rels};embeds=bd.xpath('//a:blip/@r:embed',namespaces=N)
checks['four_validated_pngs_visible']=all(lookup[r] in ['media/methodology_'+n+'.png' for n in v['diagrams']] for r in embeds if lookup[r].startswith('media/methodology_')) and sum(lookup[r].startswith('media/methodology_') for r in embeds)==4
checks['embedded_diagram_hashes_match']=all(hashlib.sha256(b['word/media/methodology_'+n+'.png']).hexdigest()==v['diagrams'][n]['png_sha256'] for n in v['diagrams'])
# rId11 onward are the eight frozen Phase4 plots; same visible relationships, bytes and extents.
a_rels=E.fromstring(a['word/_rels/document.xml.rels']);ar={x.get('Id'):x.get('Target') for x in a_rels};old=[x for x in ad.xpath('//w:p[.//a:blip]',namespaces=N) if x.xpath('.//a:blip/@r:embed',namespaces=N)[0] not in ['rId8','rId9','rId10']];current={x.xpath('.//a:blip/@r:embed',namespaces=N)[0]:x for x in bd.xpath('//w:p[.//a:blip]',namespaces=N)}
checks['eight_result_plot_drawings_unchanged']=len(old)==8 and all(normalized(x)==normalized(current[x.xpath('.//a:blip/@r:embed',namespaces=N)[0]]) for x in old)
checks['appendix_exactly_three_styled_headings']=len(bd.xpath('//w:p[w:pPr/w:pStyle[@w:val="Phase6RAppendixEntry"]]',namespaces=N))==3
checks['four_final_diagrams_PASS']=all(x['status']=='PASS' for x in v['diagrams'].values())
result={'status':'PASS' if all(checks.values()) else 'FAIL','checks':checks,'working_sha256':sha(R/'working/SKRIPSI_MASTER_WORKING.docx'),'protected_source_count':len(frozen)-1,'note':'Native list population and every-page PDF QA remain separate pending gates.'}
(R/'logs/phase6r_continuation_static_validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));assert all(checks.values())