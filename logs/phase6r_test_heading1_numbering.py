from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json
R=Path('E:/Thesis');W='http://schemas.openxmlformats.org/wordprocessingml/2006/main';N={'w':W};q=lambda k:'{'+W+'}'+k
src=R/'working/SKRIPSI_MASTER_WORKING.docx';out=R/'logs/phase6r_heading1_numbering_candidate.docx';assert not out.exists()
with ZipFile(src) as z:infos=z.infolist();parts={i.filename:z.read(i.filename) for i in infos}
styles=E.fromstring(parts['word/styles.xml']);h=styles.find('w:style[@w:styleId="Heading1"]',N);pr=h.find('w:pPr',N);assert pr.find('w:numPr',N) is None
np=E.Element(q('numPr'));E.SubElement(np,q('numId')).set(q('val'),'31');pr.insert(pr.index(pr.find('w:spacing',N)),np)
num=E.fromstring(parts['word/numbering.xml']);lvl=num.find('w:abstractNum[@w:abstractNumId="15"]/w:lvl[@w:ilvl="0"]',N);ps=E.Element(q('pStyle'));ps.set(q('val'),'Heading1');lvl.insert(lvl.index(lvl.find('w:suff',N)),ps)
d=E.fromstring(parts['word/document.xml']);front=[]
for p in d.xpath('//w:body/w:p[w:pPr/w:pStyle[@w:val="Heading1"]]',namespaces=N):
 pp=p.find('w:pPr',N)
 if pp.find('w:numPr',N) is None:
  np=E.Element(q('numPr'));E.SubElement(np,q('numId')).set(q('val'),'0');pp.insert(1,np);front.append(''.join(p.xpath('.//w:t/text()',namespaces=N)))
assert len(front)==3
for name,tree in [('word/styles.xml',styles),('word/numbering.xml',num),('word/document.xml',d)]:parts[name]=E.tostring(tree,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(out,'w') as z:
 for info in infos:z.writestr(info,parts[info.filename])
print(json.dumps({'candidate':str(out),'working_untouched':True,'Heading1_change':'numPr only; no font/spacing/outline change','front_explicitly_unnumbered':front}))
