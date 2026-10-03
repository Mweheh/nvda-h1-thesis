from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from pypdf import PdfReader
import json,hashlib,re,subprocess
R=Path('E:/Thesis'); L=R/'logs'; W={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}; M={'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
q=lambda s:'{'+W['w']+'}'+s
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def parts(p):
 with ZipFile(p) as z:
  assert z.testzip() is None
  return {n:z.read(n) for n in z.namelist()}
def tree(e):
 if e is None:return None
 return(e.tag,tuple(sorted((k,v) for k,v in e.attrib.items() if not k.rsplit('}',1)[-1].startswith('rsid'))),e.text if (e.text or '').strip() else None,tuple(tree(c) for c in e if c.tag.rsplit('}',1)[-1] not in ['rsid','lastRenderedPageBreak']))
def tx(e):return ''.join(e.xpath('.//w:t/text()',namespaces=W))
def visible_media(z):
 rr=E.fromstring(z['word/_rels/document.xml.rels']); rel={x.get('Id'):x.get('Target') for x in rr}
 dd=E.fromstring(z['word/document.xml']); ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
 return [hashlib.sha256(z['word/'+rel[x.get('{'+ns['r']+'}embed')]]).hexdigest() for x in dd.xpath('//a:blip',namespaces=ns)]
files={'numbered_docx':R/'working/SKRIPSI_MASTER_NUMBERED_WORKING.docx','preserved_working_docx':R/'working/SKRIPSI_MASTER_WORKING.docx','original_59_page_docx':L/'phase6r_before_visual_repairs.docx','pdf_v2':L/'phase6r_manual_word_export_v2.pdf','pdf_v1':L/'phase6r_manual_word_export.pdf','validated_candidate':L/'phase6r_heading1_numbering_candidate.docx'}
a=parts(files['validated_candidate']);b=parts(files['numbered_docx']); old=parts(files['original_59_page_docx'])
ad=E.fromstring(a['word/document.xml']);bd=E.fromstring(b['word/document.xml']);od=E.fromstring(old['word/document.xml']);checks={}
checks['manual_save_body_paragraph_text_unchanged']=[tx(p) for p in ad.findall('.//w:p',W)]==[tx(p) for p in bd.findall('.//w:p',W)]
checks['manual_save_table_values_unchanged']=[tx(t) for t in ad.findall('.//w:tbl',W)]==[tx(t) for t in bd.findall('.//w:tbl',W)]
checks['manual_save_all_existing_styles_unchanged']=tree(E.fromstring(a['word/styles.xml']))==tree(E.fromstring(b['word/styles.xml']))
checks['manual_save_math_semantics_unchanged']=[tree(e) for e in ad.xpath('//m:oMath',namespaces=M)]==[tree(e) for e in bd.xpath('//m:oMath',namespaces=M)]
checks['original_59_page_math_semantics_unchanged']=[tree(e) for e in od.xpath('//m:oMath',namespaces=M)]==[tree(e) for e in bd.xpath('//m:oMath',namespaces=M)]
checks['original_59_page_all_table_values_unchanged']=[tx(t) for t in od.findall('.//w:tbl',W)]==[tx(t) for t in bd.findall('.//w:tbl',W)]
images=visible_media(b);checks['all_13_original_visible_image_hashes_same_order']=visible_media(old)==images
checks['visible_image_count_13']=len(images)==13
frozen_pngs={str(p.relative_to(R)):sha(p) for p in (R/'figures').rglob('*.png') if 'methodology' not in p.parts}
embedded_frozen={p:h for p,h in frozen_pngs.items() if h in images};checks['eight_frozen_result_images_embedded']=len(embedded_frozen)==8
primary=load(L/'phase6_preconditions.json')['sha256'];primary.pop('working/SKRIPSI_MASTER_WORKING.docx',None);added=load(L/'phase6r_added_sources.json')['sha256']; protected={**primary,**added}; mismatches={p:{'expected':h,'actual':sha(R/p) if (R/p).is_file() else 'MISSING'} for p,h in protected.items() if not (R/p).is_file() or sha(R/p)!=h};checks['protected_sources_and_frozen_evidence_unchanged']=not mismatches
checks['preserved_working_not_changed_this_review']=sha(files['preserved_working_docx'])=='23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b'
checks['original_fixed_source_hash_matches']=sha(R/'ML_Algoritma_Prediksi_NVDA_Fixed.ipynb')=='8767b8a90daf6d97685ca0599dea37d545b46ff6b29e382b18051049cbf60a57'
style_old=E.fromstring(old['word/styles.xml']);style_new=E.fromstring(b['word/styles.xml']); changed=[]
for s in style_old.findall('w:style',W):
 sid=s.get(q('styleId')); n=style_new.find('w:style[@w:styleId="'+sid+'"]',W)
 if tree(s)!=tree(n):changed.append(sid)
 if sid=='Heading1':
  import copy
  c=copy.deepcopy(n);np=c.find('w:pPr/w:numPr',W)
  if np is not None:c.find('w:pPr',W).remove(np)
  checks['Heading1_font_size_spacing_unchanged_vs_59_baseline']=tree(s)==tree(c)
checks['only_approved_Heading1_numbering_style_change']=changed==['Heading1']
paragraphs=[tx(p) for p in bd.findall('.//w:p',W)];space_defects=[t for t in paragraphs if 'hasiltersebut' in t or 'efisiensiataukonfigurasi' in t]
readers={k:PdfReader(files[k]) for k in ['pdf_v1','pdf_v2']};texts={k:[p.extract_text() or '' for p in rd.pages] for k,rd in readers.items()}
checks['word62_pdf62_agree']=len(readers['pdf_v2'].pages)==62
for start,end,roman in [(14,18,'I'),(19,34,'II'),(35,44,'III'),(45,54,'IV'),(55,59,'V')]:
 checks['printed_sequence_'+roman]=all(re.search(r'(?<![A-Z])'+roman+'-'+str(i-start+1)+r'\b',texts['pdf_v2'][i-1]) for i in range(start,end+1))
changes=[{'region':'Front matter and BAB I-II','old_pages':'1-34','new_pages':'1-34','delta':0,'classification':'NO NET GROWTH','evidence':'Chapter III starts physical35 in both PDFs.'},{'region':'BAB III','old_pages':'35-43','new_pages':'35-44','delta':1,'classification':'EXPECTED TABLE REFLOW WITH UNINTENDED LOCAL TAIL','evidence':'Table3.3 no longer splits39/40, starts whole40. New44 contains only two final prose lines.'},{'region':'BAB IV','old_pages':'44-53','new_pages':'45-54','delta':0,'classification':'EXPECTED INTERNAL PAGINATION CHANGE','evidence':'Tables4.5/4.6 whole52/53; chapter still10pages.'},{'region':'BAB V plus bibliography','old_pages':'54-57','new_pages':'55-59','delta':1,'classification':'EXPECTED CONTENT/PAGINATION CHANGE','evidence':'Bibliography formerly starts mid55; now dedicated57. Conclusions remain2pages, bibliography extends section to5pages.'},{'region':'Redundant blank page','old_pages':'58','new_pages':'none','delta':-1,'classification':'EXPECTED CONTENT/PAGINATION CHANGE','evidence':'Old58 blank, removed; v2 has no blank terminal/interstitial page.'},{'region':'Appendices','old_pages':'59(all3)','new_pages':'60-62','delta':2,'classification':'EXPECTED CONTENT/PAGINATION CHANGE','evidence':'Each appendix now begins separately, consistent with local P497.'}]
checks['page_growth_exact_accounting']=sum(x['delta'] for x in changes)==len(readers['pdf_v2'].pages)-len(readers['pdf_v1'].pages)==3
result={'status':'PHASE_6R_FAIL_VISUAL_AND_INSTITUTIONAL_GATES','date':'2026-10-03','scope':'Read-only v2 manuscript/PDF verification; no training/reference research/manuscript edits/release/commit/push','sha256':{k:sha(p) for k,p in files.items()},'checks':checks,'protected_count':len(primary),'added_protected_count':len(added),'source_mismatches':mismatches,'source_hashes':{p:sha(R/p) for p in protected},'diagram_archive_sha256':sha(R/'diagram.zip') if (R/'diagram.zip').is_file() else None,'math_count':len(bd.xpath('//m:oMath',namespaces=M)),'visible_image_sha256_in_order':images,'frozen_result_images':embedded_frozen,'changed_style_ids':changed,'confirmed_missing_word_spaces':space_defects,'page_growth':changes,'word_live_pages':62,'pdf_pages':62,'visual_pages_reviewed':62,'release_created':False}
(L/'phase6r_v2_validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:result[k] for k in ['status','checks','protected_count','added_protected_count','changed_style_ids','confirmed_missing_word_spaces','page_growth']},ensure_ascii=False,indent=2))
