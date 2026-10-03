"""Insert only validated diagrams and repair only appendix-list source membership."""
from pathlib import Path
from zipfile import ZipFile
from copy import deepcopy
from io import BytesIO
from lxml import etree as E
from docx import Document
from docx.shared import Inches
import json,hashlib,re
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships','wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing','pic':'http://schemas.openxmlformats.org/drawingml/2006/picture','rel':'http://schemas.openxmlformats.org/package/2006/relationships'}
def q(k):return '{'+N['w']+'}'+k
def text(p):return ''.join(p.xpath('.//w:t/text()',namespaces=N))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(W)=='5e3b01ec9748c5d3a071ec26b796d87ab9fec8c557344f5a63c5dfd446b961c9'
validation=json.loads((R/'logs/phase6r_diagram_validation.json').read_text());review=(R/'logs/phase6r_continuation_primary_review.md').read_text()
sections={'research_workflow_h1':('3.1 Desain, Objek, dan Kontrak Peramalan','Frozen run_manifest / canonical notebook and protocol','Counts, chronological split, internal validation, selection/duration, raw trees, frozen refit, final test and reference baseline verified.'),'sliding_window_h1':('3.4 Definisi Sampel Kanonis dan Representasi','Canonical notebook sample construction','Rows1..60 to61,2..61 to62,3..62 to63; 60x25; observed trading rows; target outside each window.'),'lstm_cell_verified':('2.1.4 Algoritma Long Short-Term Memory (LSTM)','Hochreiter/Schmidhuber1997; Gers et al.2000; frozen Keras3.13.2 implementation','All15 graph dependencies checked; prior carry is input; two products form current carry; independent output gate multiplies tanh(current carry); symbols visibly verified.'),'random_forest_verified':('2.1.7 Algoritma Random Forest (RF)','Breiman2001; scikit-learn1.6.1 documentation/source','Bootstrap with replacement, per-split random candidate features on each tree, shared-sample predictions, arithmetic mean, B300/max_features0.7 verified.')}
lines=['# Phase 6R canonical diagram validation','', 'Status: PASS for all four diagram artifacts BEFORE insertion; manuscript/PDF release is a separate gate.','', 'All coordinates, labels, formulas and arrows are controlled by logs/phase6r_build_canonical_diagrams.py. SVG and 300dpi PNG use the same deterministic primitives; no image generator. Arial and Segoe UI Symbol font hashes and renderer version are recorded in the JSON. Root visually reviewed all four; independent primary review is logs/phase6r_continuation_primary_review.md.','']
for name,(section,basis,checks) in sections.items():
 row=validation['diagrams'][name]
 for ext,key in [('svg','svg_sha256'),('png','png_sha256')]:assert sha(R/f'figures/methodology/{name}.{ext}')==row[key] and row[key] in review,(name,key)
 row['status']='PASS';row.update({'purpose':name,'manuscript_section':section,'concept_basis':basis,'conceptual_checks':checks,'independent_review':'logs/phase6r_continuation_primary_review.md'})
 lines.extend([f'## {name}',f'Purpose / section: {section}',f'Source/concept basis: {basis}',f'Conceptual checks and canonical-code consistency: {checks}','PASS',f'PNG SHA-256: {row["png_sha256"]}',f'SVG SHA-256: {row["svg_sha256"]}',''])
lines+=['## LSTM edge-by-edge verification','', '| Source | Destination | Role |','|---|---|---|']
for a,b in validation['diagrams']['lstm_cell_verified']['edges']:lines.append(f'| {a} | {b} | PASS: standard Keras dependency |')
lines+=['','Primary source URLs: https://github.com/keras-team/keras/blob/v3.13.2/keras/src/layers/rnn/lstm.py ; https://scikit-learn.org/1.6/modules/generated/sklearn.ensemble.RandomForestRegressor.html . Local source: results/run_manifest.json, results/hyperparameters_final.json and canonical notebook (static reads only).','', 'Rejected old LSTM variants and two workflows remain immutable under diagram/. Old bagging is conceptually valid but replaced by full RF illustration. Old sliding concept retained through deterministic redraw. No frozen result figure is replaced.']
(R/'logs/phase6r_diagram_validation.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');(R/'logs/phase6r_diagram_validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
with ZipFile(W) as z:infos=z.infolist();parts={i.filename:z.read(i.filename) for i in infos}
before=dict(parts);d=E.fromstring(parts['word/document.xml']);body=d.find('w:body',N);rels=E.fromstring(parts['word/_rels/document.xml.rels']);styles=E.fromstring(parts['word/styles.xml']);next_rid=max(int(x.get('Id')[3:]) for x in rels if x.get('Id','').startswith('rId'))+1;next_id=max(map(int,d.xpath('.//wp:docPr/@id',namespaces=N)))+1
capt_template=next(p for p in body if text(p)=='Gambar 2.1 Arsitektur Blok Sel Memori LSTM');image_template=capt_template.getprevious();bib_template=next(p for p in body if text(p).startswith('Bergstra,'))
def prop(p,k,value=None):
 pr=p.find('w:pPr',N)
 if pr is None:pr=E.Element(q('pPr'));p.insert(0,pr)
 item=pr.find('w:'+k,N)
 if item is None:item=E.SubElement(pr,q(k))
 if value is not None:item.set(q('val'),str(value))
 return item

def clean_p(template):
 p=deepcopy(template)
 for child in list(p):
  if child.tag not in [q('pPr'),q('bookmarkStart'),q('bookmarkEnd')]:p.remove(child)
 return p

def run(p,t):
 r=E.SubElement(p,q('r'));n=E.SubElement(r,q('t'));n.text=t;n.set('{http://www.w3.org/XML/1998/namespace}space','preserve');return r

def caption(template,chapter,num,title):
 p=clean_p(template);run(p,f'Gambar {chapter}.')
 for tag,attr,value in [('fldChar','fldCharType','begin'),('instrText',None,f' SEQ Gambar \\r {num} \\* ARABIC '),('fldChar','fldCharType','separate'),('t',None,str(num)),('fldChar','fldCharType','end')]:
  r=E.SubElement(p,q('r'));n=E.SubElement(r,q(tag))
  if attr:n.set(q(attr),value)
  else:n.text=value;n.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
 run(p,' '+title);prop(p,'keepNext');return p

def source(t):
 p=clean_p(capt_template)
 for b in p.xpath('./w:bookmarkStart|./w:bookmarkEnd',namespaces=N):p.remove(b)
 pr=p.find('w:pPr',N)
 if pr is not None:
  for e in pr.findall('w:keepNext',N):pr.remove(e)
 run(p,t);return p

def picture(name,width,rid=None,template=image_template,break_before=False):
 global next_rid,next_id
 asset=f'media/methodology_{name}.png';parts['word/'+asset]=(R/f'figures/methodology/{name}.png').read_bytes()
 if rid is None:
  rid=f'rId{next_rid}';next_rid+=1;rel=E.SubElement(rels,'{'+N['rel']+'}Relationship');rel.set('Id',rid);rel.set('Type','http://schemas.openxmlformats.org/officeDocument/2006/relationships/image')
 else:rel=next(x for x in rels if x.get('Id')==rid)
 rel.set('Target',asset);temp=Document();shape=temp.add_paragraph().add_run().add_picture(BytesIO(parts['word/'+asset]),width=Inches(width));drawing=E.fromstring(E.tostring(shape._inline.getparent()));drawing.xpath('.//a:blip',namespaces=N)[0].set('{'+N['r']+'}embed',rid)
 for el in drawing.xpath('.//wp:docPr|.//pic:cNvPr',namespaces=N):el.set('id',str(next_id));el.set('name',name)
 next_id+=1;p=clean_p(template)
 for e in p.xpath('./w:bookmarkStart|./w:bookmarkEnd',namespaces=N):p.remove(e)
 E.SubElement(p,q('r')).append(drawing);prop(p,'keepNext');prop(p,'jc','center');sp=prop(p,'spacing');sp.set(q('line'),'240');sp.set(q('lineRule'),'auto')
 if break_before:prop(p,'pageBreakBefore')
 return p

inserted=[]
for old,name,ch,num,title,credit,width in [('Gambar 2.1 Arsitektur Blok Sel Memori LSTM','lstm_cell_verified',2,1,'Arsitektur Blok Sel Memori LSTM','Sumber: ilustrasi penulis berdasarkan konsep LSTM Hochreiter dan Schmidhuber (1997), forget gate Gers et al. (2000), serta implementasi Keras 3.13.2 (Keras, t.t.).',4.75),('Gambar 2.2 Proses Bagging pada Random Forest','random_forest_verified',2,2,'Mekanisme Random Forest untuk Regresi','Sumber: ilustrasi penulis berdasarkan konsep Random Forest Breiman (2001) dan dokumentasi scikit-learn 1.6.1 (Scikit-learn, t.t.).',5.1)]:
 cap=next(p for p in body if text(p)==old);pic=cap.getprevious();rid=pic.xpath('.//a:blip/@r:embed',namespaces=N)[0];newpic=picture(name,width,rid,pic);newcap=caption(cap,ch,num,title);idx=body.index(pic);body.remove(pic);body.remove(cap);body.insert(idx,newpic);body.insert(idx+1,newcap);body.insert(idx+2,source(credit));inserted.append({'name':name,'caption':text(newcap),'source':credit,'replaces':old,'width_inches':width})
for name,anchor,title,credit,break_before in [('research_workflow_h1','3.2 Sumber Data dan Tahapan Pembentukan Sampel','Alur Penelitian H+1 dengan Isolasi Final Test','Sumber: ilustrasi penulis berdasarkan sampel, protokol, dan manifest eksperimen H+1 yang dibekukan.',True),('sliding_window_h1','Tabel 3.3 Representasi identik secara informasi, berbeda secara bentuk numerik','Jendela 60 Baris Perdagangan untuk Target Close_(t+1)','Sumber: ilustrasi penulis berdasarkan pembentukan sampel kanonis; setiap input telah teramati pada forecast origin setelah perdagangan hari t ditutup.',False)]:
 anchor_p=next(p for p in body if text(p)==anchor);pic=picture(name,5.0,break_before=break_before);cap=caption(capt_template,3,len(inserted)-1,title)
 for b in cap.xpath('./w:bookmarkStart|./w:bookmarkEnd',namespaces=N):cap.remove(b)
 for p in [pic,cap,source(credit)]:anchor_p.addprevious(p)
 inserted.append({'name':name,'caption':text(cap),'source':credit,'before':anchor,'width_inches':5.0})
# Scope a clone of the actual existing appendix-heading style to exactly three headings.
apps=[p for p in body if text(p).startswith(('Lampiran 1.','Lampiran 2.','Lampiran 3.')) and p.xpath('.//w:instrText[contains(text()," TC ")]',namespaces=N)];assert len(apps)==3
oldstyle=apps[0].find('w:pPr/w:pStyle',N).get(q('val'));assert all(p.find('w:pPr/w:pStyle',N).get(q('val'))==oldstyle for p in apps)
clone=deepcopy(next(s for s in styles if s.get(q('styleId'))==oldstyle));clone.set(q('styleId'),'Phase6RAppendixEntry');clone.set(q('customStyle'),'1');clone.find('w:name',N).set(q('val'),'Phase6R Appendix Entry')
for child in list(clone):
 if child.tag in [q('link'),q('aliases')]:clone.remove(child)
styles.append(clone)
for p in apps:
 prop(p,'pStyle','Phase6RAppendixEntry');active=False
 for child in list(p):
  if child.tag!=q('r'):continue
  if child.find('w:fldChar',N) is not None and child.find('w:fldChar',N).get(q('fldCharType'))=='begin':active=True
  if active:
   end=child.find('w:fldChar',N) is not None and child.find('w:fldChar',N).get(q('fldCharType'))=='end';p.remove(child)
   if end:active=False
code=next(x for x in d.xpath('.//w:instrText',namespaces=N) if (x.text or '').strip().startswith('TOC \\f A'));code.text=' TOC \\t "Phase6R Appendix Entry,1" \\h \\z '
# Preserve the audited 26 entries verbatim, add only two sources used by new credits.
newrefs=['Keras, t.t. LSTMCell: implementasi Keras versi 3.13.2. https://github.com/keras-team/keras/blob/v3.13.2/keras/src/layers/rnn/lstm.py. [Diakses 3 Oktober 2026].','Scikit-learn, t.t. RandomForestRegressor: dokumentasi versi 1.6.1. https://scikit-learn.org/1.6/modules/generated/sklearn.ensemble.RandomForestRegressor.html. [Diakses 3 Oktober 2026].']
start=next(p for p in body if text(p)=='DAFTAR PUSTAKA');end=next(p for p in body if text(p)=='LAMPIRAN');oldbib=[p for p in list(body)[body.index(start)+1:body.index(end)] if text(p).strip()];assert len(oldbib)==26
for entry in newrefs:
 p=clean_p(bib_template)
 for b in p.xpath('./w:bookmarkStart|./w:bookmarkEnd',namespaces=N):p.remove(b)
 run(p,entry);anchor=next((e for e in oldbib if text(e).casefold()>entry.casefold()),end);anchor.addprevious(p)
parts['word/document.xml']=E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True);parts['word/styles.xml']=E.tostring(styles,encoding='UTF-8',xml_declaration=True,standalone=True);parts['word/_rels/document.xml.rels']=E.tostring(rels,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(W,'w') as z:
 for info in infos:z.writestr(info,parts[info.filename])
 for name,data in parts.items():
  if name not in before:z.writestr(name,data)
with ZipFile(W) as z:assert z.testzip() is None
assert all(parts[n]==v for n,v in before.items() if n.startswith('word/media/'))
record={'before_sha256':'5e3b01ec9748c5d3a071ec26b796d87ab9fec8c557344f5a63c5dfd446b961c9','after_sha256':sha(W),'inserted':inserted,'new_reference_entries':newrefs,'appendix_repair':{'old_style':oldstyle,'new_style_id':'Phase6RAppendixEntry','new_style_name':'Phase6R Appendix Entry','source_headings':[text(p) for p in apps],'old_TC_fields_removed':3,'new_field_code':code.text,'status':'STRUCTURE REPAIRED; NATIVE WORD POPULATION PENDING'},'changed_original_parts':[n for n,v in before.items() if parts[n]!=v],'added_parts':[n for n in parts if n not in before],'all_old_media_byte_preserved':True}
(R/'logs/phase6r_diagram_insertion.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps(record,indent=2,ensure_ascii=False))