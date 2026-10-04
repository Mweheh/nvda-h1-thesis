"""Presentation-only native crop and category-label spacing; no raster/source edits."""
from pathlib import Path
import sys,zipfile,xml.etree.ElementTree as E
p=Path(sys.argv[1]);ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main','c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
for k,v in ns.items():E.register_namespace(k,v)
with zipfile.ZipFile(p) as z:parts={n:z.read(n) for n in z.namelist()}
t=E.fromstring(parts['ppt/slides/slide5.xml']);pic=t.find('.//p:pic',ns); assert pic is not None
fill=pic.find('p:blipFill',ns)
old=fill.find('a:srcRect',ns)
if old is not None:fill.remove(old)
fill.insert(1,E.Element('{'+ns['a']+'}srcRect',{'l':'0','t':'33000','r':'30000','b':'33000'}))
x=pic.find('p:spPr/a:xfrm',ns);x.find('a:off',ns).attrib.update({'x':str(round(75*9525)),'y':str(round(215*9525))})
x.find('a:ext',ns).attrib.update({'cx':str(round(570*9525)),'cy':str(round((570/2100*4350*.34)*9525))})
parts['ppt/slides/slide5.xml']=E.tostring(t,encoding='utf-8',xml_declaration=True)
for n,b in list(parts.items()):
 if 'charts/chart' in n and n.endswith('.xml'):
  t=E.fromstring(b)
  if t.find('.//c:lineChart',ns) is not None:
   for ax in t.findall('.//c:catAx',ns):
    for tag in ['tickLblSkip','tickMarkSkip']:
     old=ax.find('c:'+tag,ns)
     if old is not None:ax.remove(old)
     E.SubElement(ax,'{'+ns['c']+'}'+tag,{'val':'80'})
   parts[n]=E.tostring(t,encoding='utf-8',xml_declaration=True)
target=p.with_name(p.stem+'.layout.pptx')
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in parts.items():z.writestr(n,b)
target.replace(p)
print('Native PowerPoint crop and line-chart axis-label spacing applied.')
