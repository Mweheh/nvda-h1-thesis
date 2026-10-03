from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import json,hashlib,re,shutil
R=Path('E:/Thesis');L=R/'logs';N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};M={'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'};q=lambda x:'{'+N['w']+'}'+x;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();tx=lambda e:''.join(e.xpath('.//w:t/text()',namespaces=N))
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def parts(p):
 with ZipFile(p) as z:assert z.testzip() is None;return {n:z.read(n) for n in z.namelist()}
def tree(e):
 if e is None:return None
 return(e.tag,tuple(sorted((k,v) for k,v in e.attrib.items() if not E.QName(k).localname.startswith('rsid'))),e.text if (e.text or '').strip() else None,tuple(tree(c) for c in e if E.QName(c).localname not in ['rsid','lastRenderedPageBreak']))
def plain(d):
 out=[]
 for p in d.findall('.//w:p',N):
  sty=p.find('w:pPr/w:pStyle',N);sid=sty.get(q('val')) if sty is not None else ''
  if sid.startswith('TOC') or sid=='TableofFigures':continue
  t=tx(p)
  if t:out.append(t)
 return out
def images(z):
 rs={x.get('Id'):x.get('Target') for x in E.fromstring(z['word/_rels/document.xml.rels'])};ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
 return [hashlib.sha256(z['word/'+rs[x.get('{'+ns['r']+'}embed')]]).hexdigest() for x in E.fromstring(z['word/document.xml']).xpath('//a:blip',namespaces=ns)]
a=parts(L/'phase6r_v3_before_local_repairs.docx');b=parts(L/'phase6r_v3_local_candidate.docx');ad=E.fromstring(a['word/document.xml']);bd=E.fromstring(b['word/document.xml']);native=load(L/'phase6r_v3_final_native.json');checks={}
replace=lambda t:t.replace('hasiltersebut','hasil tersebut').replace('efisiensiataukonfigurasi','efisiensi atau konfigurasi').replace('Forgetgate','Forget gate')
checks['only_three_approved_body_space_changes']=[replace(t) for t in plain(ad)]==plain(bd)
checks['all_table_values_unchanged']=[tx(t) for t in ad.findall('.//w:tbl',N)]==[tx(t) for t in bd.findall('.//w:tbl',N)]
checks['all_existing_style_definitions_unchanged']=tree(E.fromstring(a['word/styles.xml']))==tree(E.fromstring(b['word/styles.xml']))
checks['all91_math_formulas_unchanged']=len(bd.xpath('//m:oMath',namespaces=M))==91 and [tree(e) for e in ad.xpath('//m:oMath',namespaces=M)]==[tree(e) for e in bd.xpath('//m:oMath',namespaces=M)]
checks['all13_visible_images_same_order_and_bytes']=len(images(b))==13 and images(a)==images(b)
checks['margins_page_geometry_numbering_design_unchanged']=[[tree(s.find('w:'+k,N)) for k in ['pgSz','pgMar','pgNumType','titlePg']] for s in ad.findall('.//w:sectPr',N)]==[[tree(s.find('w:'+k,N)) for k in ['pgSz','pgMar','pgNumType','titlePg']] for s in bd.findall('.//w:sectPr',N)]
checks['known_space_defects_absent']=not any(bad in tx(bd) for bad in ['hasiltersebut','efisiensiataukonfigurasi','Forgetgate'])
checks['native_fields_refreshed_and_saved']=native['fields_refreshed'] and native['saved']
entries=[]
for p in bd.findall('.//w:p',N):
 sty=p.find('w:pPr/w:pStyle',N)
 if sty is not None and sty.get(q('val')).startswith('TOC'):entries.append(p)
appTitles=['Lampiran 1. Tautan Dataset dan Kode Sumber','Lampiran 2. Arsip Seleksi Model','Lampiran 3. Cuplikan Kode Program Utama'];appEntries=[p for p in entries if tx(p) in appTitles]
checks['appendix_three_entries_in_both_native_lists_no_page_values']=len(appEntries)==6 and all(not p.xpath('.//w:instrText[contains(text(),"PAGEREF")]',namespaces=N) for p in appEntries)
checks['parent_LAMPIRAN_no_page_value']=any(tx(p)=='LAMPIRAN' and not p.xpath('.//w:instrText[contains(text(),"PAGEREF")]',namespaces=N) for p in entries)
oldtoc=[tx(p) for p in ad.findall('.//w:p',N) if p.find('w:pPr/w:pStyle',N) is not None and p.find('w:pPr/w:pStyle',N).get(q('val')).startswith('TOC')]
stripPage=lambda s:re.sub(r'(?:[IVX]+-\d+|[ivx]+|\d+)$','',s).strip()
checks['all_existing_TOC_entry_titles_same_order']=[stripPage(t) for t in oldtoc if t.strip()]==[stripPage(tx(p)) for p in entries if tx(p).strip()]
target=next(p for p in entries if tx(p).startswith('2.1.2 Analisis Teknikal'));ind=target.find('w:pPr/w:ind',N);checks['TOC_only_target_direct_right_indent36pt']=ind is not None and ind.get(q('right'))=='720'
for pref,rows in [('Tabel 3.5 ',6),('Tabel 3.6 ',13)]:
 cap=next(p for p in bd.find('w:body',N) if tx(p).startswith(pref) and p.getnext() is not None and p.getnext().tag==q('tbl'));ts=cap.getnext().findall('w:tr',N)
 checks[pref.strip()+'_keep_chain']=len(ts)==rows and all((p.find('w:pPr/w:keepNext',N) is not None and p.find('w:pPr/w:keepNext',N).get(q('val'),'1') not in ['0','false','off'])==(i<rows-1) for i,row in enumerate(ts) for p in row.xpath('.//w:p',namespaces=N))
pre=load(L/'phase6_preconditions.json')['sha256'];pre.pop('working/SKRIPSI_MASTER_WORKING.docx',None);add=load(L/'phase6r_added_sources.json')['sha256'];mm={p:sha(R/p) if (R/p).is_file() else 'MISSING' for p,h in {**pre,**add}.items() if not (R/p).is_file() or sha(R/p)!=h};checks['125protected_7added_sources_unchanged']=not mm
checks['preserved_alternative_not_overwritten']=sha(R/'working/SKRIPSI_MASTER_WORKING.docx')=='23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b'
page44=next(x for x in native['pageTexts'] if x['page']==44);checks['near_empty44_now_has_more_than_two_body_lines']=page44['lines']>5 and len(page44['text'].strip())>500
active=R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx';checks['active_still_pre_edit_hash']=sha(active)=='cbec22e8a07eee6cbf0cf89b075ba608872e86510a14aa1d2f0d4e0c5c640fb2'
result={'status':'PASS_SCOPE_NATIVE_ONLY_NOT_FINAL_PDF_QA' if all(checks.values()) else 'FAIL','checks':checks,'source_mismatches':mm,'pre_numbered_sha256':sha(active),'candidate_sha256':sha(L/'phase6r_v3_local_candidate.docx'),'native_Word_pages':native['pages'],'page44':page44,'preserved_alternative_sha256':sha(R/'working/SKRIPSI_MASTER_WORKING.docx'),'visible_image_hashes':images(b),'source_hashes':{p:sha(R/p) for p in {**pre,**add}},'main_appendix_list_labels':appTitles,'appendix_page_number_values':'NONE, matching actual unprinted appendix pages; native hyperlink targets retained','release_created':False,'commit_created':False,'phase7_started':False}
(L/'phase6r_v3_scope_validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps({'status':result['status'],'checks':checks,'page44':page44},ensure_ascii=False,indent=2),flush=True)
if not all(checks.values()):raise SystemExit('Do not promote: scope/native verification failed.')
shutil.copyfile(L/'phase6r_v3_local_candidate.docx',active);result['post_numbered_sha256']=sha(active);result['active_promoted_for_v3_verification']=True;assert result['post_numbered_sha256']==result['candidate_sha256'];(L/'phase6r_v3_scope_validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('ACTIVE_REPAIRED; POST_SHA',result['post_numbered_sha256'],flush=True)
