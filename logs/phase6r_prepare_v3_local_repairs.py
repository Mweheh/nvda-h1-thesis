from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,hashlib,copy,re
R=Path('E:/Thesis');L=R/'logs';src=R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx';pres=R/'working/SKRIPSI_MASTER_WORKING.docx';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();assert sha(src)=='cbec22e8a07eee6cbf0cf89b075ba608872e86510a14aa1d2f0d4e0c5c640fb2';assert sha(pres)=='23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b'
backup=L/'phase6r_v3_before_local_repairs.docx';assert not backup.exists();backup.write_bytes(src.read_bytes())
with ZipFile(src) as z:infos=z.infolist();parts={i.filename:z.read(i.filename) for i in infos}
original=dict(parts);N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};WN=N['w'];q=lambda x:'{'+WN+'}'+x;tx=lambda e:''.join(e.xpath('.//w:t/text()',namespaces=N));d=E.fromstring(parts['word/document.xml']);body=d.find('w:body',N)
def prop(p,k,val):
 pr=p.find('w:pPr',N)
 if pr is None:pr=E.Element(q('pPr'));p.insert(0,pr)
 e=pr.find('w:'+k,N)
 if e is None:e=E.SubElement(pr,q(k))
 e.set(q('val'),str(val));return e
# Only known lexical replacements; preserve all runs and run formatting.
fixes=[]
for p in d.findall('.//w:p',N):
 for bad,good in [('hasiltersebut','hasil tersebut'),('efisiensiataukonfigurasi','efisiensi atau konfigurasi')]:
  nodes=p.xpath('.//w:t',namespaces=N);s=''.join(x.text or '' for x in nodes)
  while bad in s:
   at=s.index(bad);positions=[at+5] if bad=='hasiltersebut' else [at+9,at+13]
   for ix in sorted(positions,reverse=True):
    off=0
    for node in nodes:
     end=off+len(node.text or '')
     if off<=ix<=end:
      j=ix-off;node.text=(node.text or '')[:j]+' '+(node.text or '')[j:];node.set('{http://www.w3.org/XML/1998/namespace}space','preserve');break
     off=end
   fixes.append({'before':bad,'after':good});s=''.join(x.text or '' for x in nodes)
assert len(fixes)==2
# Keep caption+all rows together, ending chain at final row; widths/font/spacing untouched.
table_changes=[]
for prefix in ['Tabel 3.5 ','Tabel 3.6 ']:
 cap=next(p for p in body if tx(p).startswith(prefix) and p.getnext() is not None and p.getnext().tag==q('tbl'));tbl=cap.getnext();rows=tbl.findall('w:tr',N);prop(cap,'keepNext','1')
 for i,row in enumerate(rows):
  for p in row.xpath('.//w:p',namespaces=N):prop(p,'keepNext','1' if i<len(rows)-1 else '0')
 table_changes.append({'caption':tx(cap),'rows_including_header':len(rows),'change':'keepNext all row paragraphs except final row; caption retained with table; cantSplit already present'})
# Bookmark main vs appendix source ranges; source headings/body styles unchanged.
ids=[int(v) for v in d.xpath('//w:bookmarkStart/@w:id',namespaces=N)];bid=max(ids+[0])+1
lamp=next(p for p in body if tx(p)=='LAMPIRAN');first=next(p for p in body if p.tag==q('p'));last=next(p for p in reversed(list(body)) if p.tag==q('p'))
def mark(p,name,ident,start=True):
 e=E.Element(q('bookmarkStart' if start else 'bookmarkEnd'));e.set(q('id'),str(ident))
 if start:e.set(q('name'),name)
 idx=1 if p.find('w:pPr',N) is not None else 0
 p.insert(idx,e) if start else p.append(e)
mark(first,'Phase6RMainMatter',bid);mainend=E.Element(q('bookmarkEnd'));mainend.set(q('id'),str(bid));lamp.insert(1 if lamp.find('w:pPr',N) is not None else 0,mainend)
mark(lamp,'Phase6RAppendixMatter',bid+1);mark(last,'Phase6RAppendixMatter',bid+1,False)
codes=d.xpath('//w:instrText',namespaces=N);toc=next(e for e in codes if (e.text or '').strip().startswith('TOC') and '\\o' in (e.text or ''));oldcode=toc.text;toc.text=oldcode.rstrip()+' \\b Phase6RMainMatter '
# Split only the four existing appendix cached entries into adjacent native appendix field.
cache_start=next(p for p in body if tx(p).startswith('LAMPIRAN') and p.find('w:pPr/w:pStyle',N) is not None and p.find('w:pPr/w:pStyle',N).get(q('val')).startswith('TOC'))
previous=cache_start.getprevious();er=E.SubElement(previous,q('r'));fc=E.SubElement(er,q('fldChar'));fc.set(q('fldCharType'),'end')
rs=[]
for typ in ['begin','instruction','separate']:
 r=E.Element(q('r'))
 if typ=='instruction':e=E.SubElement(r,q('instrText'));e.set('{http://www.w3.org/XML/1998/namespace}space','preserve');e.text=' TOC \\o "1-3" \\h \\z \\u \\b Phase6RAppendixMatter \\n "1-3" '
 else:e=E.SubElement(r,q('fldChar'));e.set(q('fldCharType'),typ)
 rs.append(r)
start=1 if cache_start.find('w:pPr',N) is not None else 0
for i,r in enumerate(rs):cache_start.insert(start+i,r)
appcode=next(e for e in codes if 'Phase6R Appendix Entry;' in (e.text or ''));oldapp=appcode.text;appcode.text=oldapp.rstrip()+' \\n "1-1" '
# Validate complex field nesting after split, excluding simple fields (self-contained).
stack=[]
for e in d.xpath('//w:fldChar',namespaces=N):
 typ=e.get(q('fldCharType'))
 if typ=='begin':stack.append(e)
 elif typ=='end':assert stack,'Unbalanced field close';stack.pop()
assert not stack
parts['word/document.xml']=E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True)
candidate=L/'phase6r_v3_local_candidate.docx'
assert not candidate.exists()
with ZipFile(candidate,'w') as z:
 for info in infos:z.writestr(info,parts[info.filename])
assert all(v==parts[k] for k,v in original.items() if k!='word/document.xml')
# Full-document run-boundary candidates: inspect rather than automatic word rewriting.
joined=[]
for p in d.findall('.//w:p',N):
 ns=p.xpath('.//w:t',namespaces=N)
 for a,b in zip(ns,ns[1:]):
  x=a.text or '';y=b.text or ''
  if x and y and x[-1].isalpha() and y[0].isalpha():joined.append((x[-35:]+y[:35]))
record={'status':'DISPOSABLE_LOCAL_CANDIDATE_PREPARED_NATIVE_QA_PENDING','active_sha256_before':sha(src),'preserved_sha256':sha(pres),'backup':str(backup),'candidate':str(candidate),'candidate_sha256':sha(candidate),'text_fixes':fixes,'table_changes':table_changes,'main_TOC_old_code':oldcode,'main_TOC_new_code':toc.text,'appendix_main_TOC_code':'TOC o1-3 h z u bPhase6RAppendixMatter n1-3','appendix_list_old_code':oldapp,'appendix_list_new_code':appcode.text,'TOC_touching_entry':'2.1.2 Analisis Teknikal dan Rekayasa Fitur (Feature Engineering)','TOC_entry_fix_pending_native':'Only this generated paragraph: right indent36pt and existing right-dot tab7927twips; then native page-number update. No style edits.','page44_cause':'No manual break/pageBreakBefore/keep flags on final prose; natural overflow after earlier whole Table3.3 keep-chain plus next-page chapter section. Need native reflow test after3.5/3.6 keep changes before any extra pagination edit.','global_style_parts_identical':True,'joined_run_boundary_candidates':sorted(set(joined)),'active_not_modified':sha(src)=='cbec22e8a07eee6cbf0cf89b075ba608872e86510a14aa1d2f0d4e0c5c640fb2'}
(L/'phase6r_v3_local_repairs.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:record[k] for k in ['status','text_fixes','table_changes','page44_cause','joined_run_boundary_candidates']},ensure_ascii=False,indent=2))
