from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import hashlib,json,re
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'};WN=N['w'];RN=N['r'];REL='http://schemas.openxmlformats.org/package/2006/relationships';CT='http://schemas.openxmlformats.org/package/2006/content-types'
def q(k):return '{'+WN+'}'+k
def txt(x):return ''.join(x.xpath('.//w:t/text()',namespaces=N))
def prop(p,k,val=None):
 pr=p.find('w:pPr',N)
 if pr is None:pr=E.Element(q('pPr'));p.insert(0,pr)
 x=pr.find('w:'+k,N)
 if x is None:x=E.SubElement(pr,q(k))
 if val is not None:x.set(q('val'),str(val))
 return x
old=W.read_bytes();before=hashlib.sha256(old).hexdigest();assert before=='9ceb2b7f136fecdf0b38eb6f4e92268e4399c41f809ee5cfc8cd1a5fc1dd8425';(R/'logs/phase6r_before_visual_repairs.docx').write_bytes(old)
with ZipFile(W) as z:infos=z.infolist();parts={i.filename:z.read(i.filename) for i in infos}
original=dict(parts);d=E.fromstring(parts['word/document.xml']);body=d.find('w:body',N);rels=E.fromstring(parts['word/_rels/document.xml.rels']);ct=E.fromstring(parts['[Content_Types].xml']);sect=body.find('w:sectPr',N);assert len(d.xpath('//w:sectPr',namespaces=N))==1
chapter_titles=['BAB I PENDAHULUAN','BAB II TINJAUAN PUSTAKA','BAB III METODOLOGI PENELITIAN','BAB IV HASIL DAN PEMBAHASAN','BAB V KESIMPULAN DAN SARAN'];chapters=[next(p for p in body if txt(p)==t) for t in chapter_titles];apps=[next(p for p in body if txt(p)==t) for t in ['Lampiran 1. Tautan Dataset dan Kode Sumber','Lampiran 2. Arsip Seleksi Model','Lampiran 3. Cuplikan Kode Program Utama']];lamp=next(p for p in body if txt(p)=='LAMPIRAN')
# Correct two missing spaces without changing typography/formulas/any other text.
spaces=[]
for p in body:
 if p.tag!=q('p'):continue
 text=txt(p)
 for suffix in ['(RMSE)mengukur','(MAE)menghitung']:
  if suffix in text:
   target=next(x for x in p.xpath('.//w:t',namespaces=N) if (x.text or '').startswith('mengukur') or (x.text or '').startswith('menghitung'));target.text=' '+target.text;target.set('{http://www.w3.org/XML/1998/namespace}space','preserve');spaces.append(suffix)
assert len(spaces)==2
# Keep each short table with its caption on one page; no value/width/font/spacing edits.
tables=[]
for prefix in ['Tabel 3.3 ','Tabel 4.5 ','Tabel 4.6 ']:
 cap=next(p for p in body if txt(p).startswith(prefix) and p.getnext() is not None and p.getnext().tag==q('tbl'));table=cap.getnext();assert table.tag==q('tbl');rows=table.findall('w:tr',N);assert len(rows)<10;prop(cap,'keepNext','1')
 for ri,row in enumerate(rows):
  pr=row.find('w:trPr',N)
  if pr is None:pr=E.Element(q('trPr'));row.insert(0,pr)
  if pr.find('w:cantSplit',N) is None:E.SubElement(pr,q('cantSplit'))
  for p in row.xpath('.//w:p',namespaces=N):prop(p,'keepNext','1' if ri<len(rows)-1 else '0')
 tables.append(txt(cap))
# New direct numbering only five actual chapter paragraphs; no global style changed.
number=E.fromstring(parts['word/numbering.xml']) if 'word/numbering.xml' in parts else E.Element(q('numbering'),nsmap={'w':WN});absid=max([int(x.get(q('abstractNumId'))) for x in number.findall('w:abstractNum',N)]+[-1])+1;numid=max([int(x.get(q('numId'))) for x in number.findall('w:num',N)]+[0])+1
abstract=E.Element(q('abstractNum'));abstract.set(q('abstractNumId'),str(absid));E.SubElement(abstract,q('multiLevelType')).set(q('val'),'singleLevel');lvl=E.SubElement(abstract,q('lvl'));lvl.set(q('ilvl'),'0')
for k,v in [('start','1'),('numFmt','upperRoman'),('lvlText','BAB %1'),('suff','space'),('lvlJc','left')]:E.SubElement(lvl,q(k)).set(q('val'),v)
first_num=number.find('w:num',N);number.insert(number.index(first_num) if first_num is not None else len(number),abstract);num=E.SubElement(number,q('num'));num.set(q('numId'),str(numid));E.SubElement(num,q('abstractNumId')).set(q('val'),str(absid))
for i,p in enumerate(chapters):
 assert p.find('w:pPr/w:pStyle',N).get(q('val'))=='Heading1';prefix=re.match(r'BAB [IV]+ ',chapter_titles[i]).group();nodes=p.xpath('.//w:t',namespaces=N);assert (nodes[0].text or '').startswith(prefix);nodes[0].text=nodes[0].text[len(prefix):];np=prop(p,'numPr');E.SubElement(np,q('ilvl')).set(q('val'),'0');E.SubElement(np,q('numId')).set(q('val'),str(numid));prop(p,'pageBreakBefore','0')
parts['word/numbering.xml']=E.tostring(number,encoding='UTF-8',xml_declaration=True,standalone=True)
# New header/footer parts contain native PAGE fields. Every existing style and body margin remains unchanged.
next_rid=max(int(x.get('Id')[3:]) for x in rels if x.get('Id','').startswith('rId'))+1

def page_part(kind,align,numbered=True):
 global next_rid
 rid=f'rId{next_rid}';next_rid+=1;filename=f'word/{kind}_phase6r_{rid}.xml';root=E.Element(q('hdr' if kind=='header' else 'ftr'),nsmap={'w':WN});p=E.SubElement(root,q('p'));prop(p,'jc',align);sp=prop(p,'spacing');sp.set(q('before'),'0');sp.set(q('after'),'0');sp.set(q('line'),'240');sp.set(q('lineRule'),'auto')
 if numbered:
  field=E.SubElement(p,q('fldSimple'));field.set(q('instr'),' PAGE ');field.set(q('dirty'),'true');r=E.SubElement(field,q('r'));pr=E.SubElement(r,q('rPr'));font=E.SubElement(pr,q('rFonts'))
  for k in ['ascii','hAnsi','cs']:font.set(q(k),'Times New Roman')
  E.SubElement(pr,q('sz')).set(q('val'),'24');E.SubElement(pr,q('color')).set(q('val'),'000000');E.SubElement(r,q('t')).text=''
 parts[filename]=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True);rel=E.SubElement(rels,'{'+REL+'}Relationship');rel.set('Id',rid);rel.set('Type',RN+'/'+kind);rel.set('Target',filename[5:]);override=E.SubElement(ct,'{'+CT+'}Override');override.set('PartName','/'+filename);override.set('ContentType','application/vnd.openxmlformats-officedocument.wordprocessingml.'+kind+'+xml');return rid
blankh=page_part('header','right',False);blankf=page_part('footer','center',False);header=page_part('header','right');footer=page_part('footer','center')
def section(region):
 s=deepcopy(sect)
 for x in list(s):
  if E.QName(x).localname in ['headerReference','footerReference','pgNumType','titlePg','type']:s.remove(x)
 refs=[]
 if region=='front':refs=[('header','default',blankh),('header','first',blankh),('footer','default',footer),('footer','first',blankf)]
 elif region=='appendix':refs=[('header','default',blankh),('header','first',blankh),('footer','default',blankf),('footer','first',blankf)]
 else:refs=[('header','default',header),('header','first',blankh),('footer','default',blankf),('footer','first',footer)]
 for k,typ,rid in reversed(refs):x=E.Element(q(k+'Reference'));x.set(q('type'),typ);x.set('{'+RN+'}id',rid);s.insert(0,x)
 s.find('w:pgMar',N).set(q('header'),'850');s.find('w:pgMar',N).set(q('footer'),'850');pn=E.SubElement(s,q('pgNumType'))
 if region=='front':pn.set(q('fmt'),'lowerRoman');pn.set(q('start'),'1')
 elif region!='appendix':pn.set(q('fmt'),'decimal');pn.set(q('start'),'1');pn.set(q('chapStyle'),'1');pn.set(q('chapSep'),'hyphen')
 else:pn.set(q('fmt'),'decimal')
 E.SubElement(s,q('titlePg'));return s
# Replace existing empty page-break paragraphs at the same boundary when possible.
boundary=[]
for i,anchor in enumerate(chapters+[lamp]):
 prev=anchor.getprevious();region='front' if i==0 else 'chapter' if i<6 else 'appendix';s=section('front' if i==0 else 'chapter')
 if prev is not None and prev.tag==q('p') and not txt(prev).strip() and prev.xpath('.//w:br[@w:type="page"]',namespaces=N):
  p=prev
  for br in p.xpath('.//w:br[@w:type="page"]',namespaces=N):br.getparent().remove(br)
 else:p=E.Element(q('p'));anchor.addprevious(p)
 pr=prop(p,'spacing');pr.set(q('before'),'0');pr.set(q('after'),'0');pr.set(q('line'),'20');pr.set(q('lineRule'),'exact');prop(p,'keepNext','0');prop(p,'pageBreakBefore','0');p.find('w:pPr',N).append(s);boundary.append({'before':chapter_titles[i] if i<5 else 'LAMPIRAN','preceding_region':'front' if i==0 else 'chapter','reused_empty_break':p is prev})
body.remove(sect);body.append(section('appendix'))
# Bibliography and each later appendix start locally on a newpage; no broad frontmatter rebuild.
prop(next(p for p in body if txt(p)=='DAFTAR PUSTAKA'),'pageBreakBefore','1')
for p in apps[1:]:prop(p,'pageBreakBefore','1')
prop(lamp,'pageBreakBefore','0')
parts['word/document.xml']=E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True);parts['word/_rels/document.xml.rels']=E.tostring(rels,encoding='UTF-8',xml_declaration=True,standalone=True);parts['[Content_Types].xml']=E.tostring(ct,encoding='UTF-8',xml_declaration=True,standalone=True)
assert parts['word/styles.xml']==original['word/styles.xml'];assert all(parts[k]==v for k,v in original.items() if k.startswith('word/media/'))
assert len(d.xpath('//w:sectPr',namespaces=N))==7
with ZipFile(W,'w') as z:
 for info in infos:z.writestr(info,parts[info.filename])
 for k,v in parts.items():
  if k not in original:z.writestr(k,v)
with ZipFile(W) as z:assert z.testzip() is None
record={'status':'LOCAL_REPAIRS_PREPARED_NATIVE_QA_PENDING','before_sha256':before,'after_sha256':hashlib.sha256(W.read_bytes()).hexdigest(),'source_PDF_sha256':'151903eb6ff8f1f6dd196647f816a38e037038567c488e4fdbb8ca9891a7c9a2','defects':{'page_numbers':'Absent PAGE/header/footer parts','blank_page58':'Empty page-break paragraph at appendix boundary compounded by Heading2 page-break behavior','short_table_splits':tables,'word_spaces':spaces,'appendix_starts':'Three shared a page contrary to localguide'},'scope':'No global style/font/line-spacing normalization; no scientific values or formula edits','numbering':'One new direct outline numbering definition, applied only5existingHeading1 chapterparagraphs; generated BABRoman prefix replaces equivalent literal prefix','sections':7,'boundaries':boundary,'frontmatter':'lowerRoman bottomcenter; cover firstnumber hidden; singlecover preserved','chapter_pages':'Native section chapStyle1/chapSephyphen/start1; defaulttopright, firstbottomcenter,1.5cm edge','appendix':'Explicit blank header/footer; no printed page numbers; list/page-ref ambiguity remains disclosed','styles_xml_identical':True,'all_image_bytes_identical':True,'changed_parts':[k for k,v in original.items() if parts[k]!=v],'new_parts':[k for k in parts if k not in original],'acceptance':'Native PAGE/TOC prefix and EVERY newPDFpage must still be verified; old59-pagePDF no longer validates revisedDOCX'}
(R/'logs/phase6r_visual_repairs.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps(record,indent=2,ensure_ascii=False))