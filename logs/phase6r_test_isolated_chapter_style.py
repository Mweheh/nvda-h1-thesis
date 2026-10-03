from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import hashlib,json
R=Path('E:/Thesis');W='http://schemas.openxmlformats.org/wordprocessingml/2006/main';N={'w':W};q=lambda k:'{'+W+'}'+k
src=R/'working/SKRIPSI_MASTER_WORKING.docx';out=R/'logs/phase6r_isolated_chapter_style_candidate.docx';assert not out.exists()
with ZipFile(src) as z:infos=z.infolist();parts={i.filename:z.read(i.filename) for i in infos}
styles=E.fromstring(parts['word/styles.xml']);assert styles.find('w:style[@w:styleId="Phase6RChapterHeading"]',N) is None
h1=styles.find('w:style[@w:styleId="Heading1"]',N);new=deepcopy(h1);new.set(q('styleId'),'Phase6RChapterHeading');new.set(q('customStyle'),'1');new.find('w:name',N).set(q('val'),'Phase6R Chapter Heading')
for key in ['aliases','next','uiPriority','qFormat']:
 x=new.find('w:'+key,N)
 if x is not None and key=='aliases':new.remove(x)
pr=new.find('w:pPr',N);np=E.Element(q('numPr'));E.SubElement(np,q('ilvl')).set(q('val'),'0');E.SubElement(np,q('numId')).set(q('val'),'31');pr.insert(0,np);styles.append(new)
num=E.fromstring(parts['word/numbering.xml']);lvl=num.find('w:abstractNum[@w:abstractNumId="15"]/w:lvl[@w:ilvl="0"]',N);ps=E.Element(q('pStyle'));ps.set(q('val'),'Phase6RChapterHeading');lvl.insert(lvl.index(lvl.find('w:suff',N)),ps)
d=E.fromstring(parts['word/document.xml']);count=0
for p in d.xpath('//w:body/w:p[w:pPr/w:numPr/w:numId[@w:val="31"]]',namespaces=N):
 assert p.find('w:pPr/w:pStyle',N).get(q('val'))=='Heading1';p.find('w:pPr/w:pStyle',N).set(q('val'),'Phase6RChapterHeading');count+=1
assert count==5
for s in d.xpath('//w:sectPr/w:pgNumType[@w:chapStyle="1"]',namespaces=N):s.set(q('chapStyle'),'1')
for name,tree in [('word/styles.xml',styles),('word/numbering.xml',num),('word/document.xml',d)]:parts[name]=E.tostring(tree,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(out,'w') as z:
 for info in infos:z.writestr(info,parts[info.filename])
print(json.dumps({'candidate':str(out),'working_untouched':True,'change':'Add unused Phase6RChapterHeading clone with outline level0; associate new numbering31 only with five chapter paragraphs; section chapStyle1'}))

