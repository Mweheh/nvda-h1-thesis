from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import hashlib,json
R=Path('E:/Thesis');source=R/'working/SKRIPSI_MASTER_WORKING.docx';out=R/'logs/phase6r_chapter_link_ordered_candidate.docx'
assert not out.exists()
assert hashlib.sha256(source.read_bytes()).hexdigest()=='23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main';N={'w':W};q=lambda k:'{'+W+'}'+k
with ZipFile(source) as z:infos=z.infolist();parts={x.filename:z.read(x.filename) for x in infos}
number=E.fromstring(parts['word/numbering.xml']);level=number.find('w:abstractNum[@w:abstractNumId="15"]/w:lvl[@w:ilvl="0"]',N)
assert level is not None and level.find('w:pStyle',N) is None
style=E.Element(q('pStyle'));style.set(q('val'),'Heading1');level.insert(level.index(level.find('w:suff',N)),style)
parts['word/numbering.xml']=E.tostring(number,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(out,'w') as z:
 for info in infos:z.writestr(info,parts[info.filename])
print(json.dumps({'candidate':str(out),'source_untouched':True,'change':'new abstractNum15 lvl0 pStyle Heading1 association only'}))

