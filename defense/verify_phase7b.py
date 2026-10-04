import pathlib,json,hashlib,zipfile,xml.etree.ElementTree as ET,csv,re,os,subprocess
from pypdf import PdfReader
root=pathlib.Path(r'E:\Thesis'); out=root/'defense'; ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main','c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((out/'qa/slide_manifest.json').read_text(encoding='utf-8-sig'))
checks={};details={}
def ck(k,v):checks[k]=bool(v)
# The authoring operation stamp ran once before creation. No source writes or scientific execution.
pptx=out/'SKRIPSI_DEFENSE_FINAL.pptx';pdf=out/'SKRIPSI_DEFENSE_FINAL.pdf'
with zipfile.ZipFile(pptx) as z:
 names=z.namelist();ck('unique_package_entries',len(names)==len(set(names)))
 slides=sorted([n for n in names if re.fullmatch(r'ppt/slides/slide\d+.xml',n)],key=lambda n:int(re.search(r'(\d+)\.xml$',n)[1]))
 ck('21_slides',len(slides)==21)
 trees=[ET.fromstring(z.read(n)) for n in slides]
 texts=['\n'.join(e.text or '' for e in t.findall('.//a:t',ns)) for t in trees]
 ck('native_tables',all(trees[n-1].find('.//a:tbl',ns) is not None for n in [8,14,16,19,20]))
 ck('native_charts_slides9_10',all(trees[n-1].find('.//c:chart',ns) is not None for n in [9,10]))
 ck('chart_has_two_embedded_workbooks',sum('/embeddings/' in n and n.endswith('.xlsx') for n in names)==2)
 pres=ET.fromstring(z.read('ppt/presentation.xml'));size=pres.find('p:sldSz',ns);ck('16_9',size.attrib['cx']=='12192000' and size.attrib['cy']=='6858000')
 relfails=[]
 import posixpath
 for relfile in names:
  if not relfile.endswith('.rels'):continue
  parts=relfile.split('/'); base='/'.join(parts[:-2]) if len(parts)>2 else ''
  for rel in ET.fromstring(z.read(relfile)):
   if rel.attrib.get('TargetMode')=='External':continue
   target=posixpath.normpath(posixpath.join(base,rel.attrib['Target'])).lstrip('/')
   if target not in names:relfails.append([relfile,target])
 ck('relationships_resolve',not relfails);details['relationship_failures']=relfails
 sizes=[]
 for t in trees:
  sizes += [int(e.attrib['sz'])/100 for e in t.findall('.//a:rPr',ns) if 'sz' in e.attrib]
 ck('no_editable_text_below_10pt',bool(sizes) and min(sizes)>=10)
 ck('no_placeholder_or_TODO',not re.search(r'\bTODO\b|Click to|Chart Title|Lorem ipsum','\n'.join(texts),re.I))
 rows=list(csv.reader((root/'results/metrics_final.csv').open(newline='',encoding='utf8')))[1:]
 baseline=next(csv.reader((root/'results/baseline_metrics.csv').open(newline='',encoding='utf8')))
 baserows=list(csv.reader((root/'results/baseline_metrics.csv').open(newline='',encoding='utf8')))[1:]
 fullrows=rows+[baserows[0][:6]]
 ck('backup_all_25_exact_metric_strings',all(v in texts[19] for row in fullrows for v in row[1:]))
 ck('main_four_model_rounded_metrics',all(format(float(v),f'.{[2,2,2,4,3][i]}f') in texts[7] for row in rows for i,v in enumerate(row[1:])))
 ck('persistence_four_decimal',all(format(float(v),'.4f') in texts[8] for v in fullrows[-1][1:]))
 ck('main_table_four_primary_only','Persistence' not in texts[7] and all(r[0] in texts[7] for r in rows))
 ck('slide5_explicit_isolation','FINAL TEST TIDAK DIGUNAKAN UNTUK SELEKSI MODEL' in texts[4] and '2.321' in texts[4])
 ck('slide9_explicit_level_direction','Akurasi level yang baik ≠ prediksi arah yang berguna' in texts[8])
 ck('slide11_support_subperiods','Kinerja berubah antar-subperiode' in texts[10])
 ck('ordered_25_features',all(f'{i+1:02d}  '+f in texts[14] for i,f in enumerate(json.loads((root/'results/run_manifest.json').read_text(encoding='utf-8-sig'))['feature_columns'])))
 ck('unchanged_exact_title',manifest['records'][0]['title'] in (root/'DEFENSE_SOURCE_OF_TRUTH.md').read_text(encoding='utf-8-sig'))
 ck('identity',all(v in texts[0] for v in ['Fathur Achmad Hanafi','09021282025069']))
 alltext='\n'.join(texts)
 patterns=['universal winner','statistically significant','proven investment profit','deep learning proven superior','flattening destroys chronology','fully blind test',r'\$\s*8\d\d', 'menerima H1','menolak H0']
 prohibited={v:len(re.findall(v,alltext,re.I)) for v in patterns}
 ck('prohibited_asserted_phrases_zero',not any(prohibited.values()));details['literal_scan']=prohibited
 # Context review of bounded Indonesian statements is separately recorded by independent evidence reviewer.
 details['slide_text']=texts
 chart=manifest['records'][8]['derivedChart']; ck('chart_source_hashes',all(sha(root/k)==v for k,v in chart['sourceHashes'].items()))
 ck('chart_display_rounding',all(abs(float(r['sourceRMSE'])-r['plottedRMSE'])<=.005 for r in chart['data']))
 details['chart_data']=chart

 ck('all_chart_source_hashes',all(sha(root/f)==h for r in manifest['records'] if 'derivedChart' in r for f,h in r['derivedChart']['sourceHashes'].items()))
 chartParts=[ET.fromstring(z.read(n)) for n in names if 'charts/chart' in n and n.endswith('.xml')]
 lineChart=next(t for t in chartParts if t.find('.//c:lineChart',ns) is not None)
 predrows=list(csv.reader((root/'results/predictions_final.csv').open(newline='',encoding='utf8')))[1:]
 caches=lineChart.findall('.//c:lineChart/c:ser/c:val/c:numRef/c:numCache',ns)
 if not caches:caches=lineChart.findall('.//c:lineChart/c:ser/c:val/c:numLit',ns)
 series=lineChart.findall('.//c:lineChart/c:ser',ns)
 ck('six_frozen_prediction_series',len(series)==6)
 aligned=True
 for ser,idx in zip(series,[3,4,5,6,7,8]):
  vals=[float(e.text) for e in ser.findall('.//c:val//c:pt/c:v',ns)]
  if len(vals)!=465 or any(abs(a-round(float(row[idx]),6))>1e-9 for a,row in zip(vals,predrows)):aligned=False
 ck('all_2790_plotted_values_frozen_csv_round6',aligned)
 cat=lineChart.findall('.//c:lineChart/c:ser',ns)[0]
 dates=[e.text for e in cat.findall('.//c:cat//c:pt/c:v',ns)]
 ck('chart465_target_dates_match',dates==[r[1] for r in predrows])
 sr=trees[4].find('.//p:pic/p:blipFill/a:srcRect',ns)
 ck('native_workflow_crop',sr is not None and sr.attrib.get('t')=='33000' and sr.attrib.get('b')=='33000' and sr.attrib.get('r')=='30000')
 # Methodology/frozen figures embedded unchanged, with only declared PowerPoint crop on workflow.
 embedded={sha_bytes for sha_bytes in [hashlib.sha256(z.read(n)).hexdigest() for n in names if n.startswith('ppt/media/') and n.endswith('.png')]}
 ck('source_images_original_bytes_embedded',all(a['sha256'] in embedded for r in manifest['records'] for a in r['artifacts']))
 office=json.loads((out/'qa/office_validation.json').read_text(encoding='utf-8-sig'))
 ck('native_office_open_export',office['slides']==21 and office['engine']=='Microsoft PowerPoint native Office')
 receipt=json.loads((out/'qa/pptx_validation.json').read_text(encoding='utf-8-sig'))
 ck('strict_receipt_matches_final_pptx',receipt['finalSha256']==sha(pptx))
 ck('first_party_import_pass',receipt['firstPartyImport']['performed'] and receipt['firstPartyImport']['passed'])
 ck('native_editability',all(office['editable_test'][k] is True for k in ['native_chart_resize','native_table_edit','native_series_name_edit','save_copy_and_reopen']))
 ck('native_no_text_overflow',not office['overflow']);ck('native_no_offslide',not office['offslide'])
 release=PdfReader(root/'release/SKRIPSI_SIDANG_CANDIDATE.pdf')
 releaseText='\n'.join(p.extract_text() or '' for p in release.pages)
 ck('release62pages',len(release.pages)==62);ck('release_identity',all(v in releaseText for v in ['Fathur','Hanafi','09021282025069']))
 ck('release_metric_consistency',all(v in releaseText for row in fullrows for v in row[1:]));details['release_metric_locators']={'primary_table':'PDF page 47 / IV-3 / Table 4.3','persistence_table':'PDF page 50 / IV-6 / Table 4.4','comparison':'All 25 exact frozen CSV strings; not assumed two-decimal manuscript formatting.'}
 doc=PdfReader(pdf);ck('pdf21pages',len(doc.pages)==21);ck('pdf_slide_dimensions',all(abs(float(p.mediabox.width)/float(p.mediabox.height)-16/9)<1e-5 for p in doc.pages))
 ck('13_main_8_backup',manifest['mainSlides']==13 and manifest['backupSlides']==8)
 ck('main_10_to_12_minutes',600<=manifest['mainSeconds']<=720)
 frozen=json.loads(pathlib.Path(os.environ['TEMP'],'nvda-phase7b','tracked_before.json').read_text(encoding='utf-8-sig'))
 changes={f:{'before':h,'after':sha(root/f) if (root/f).is_file() else None} for f,h in frozen.items() if not(root/f).is_file() or sha(root/f)!=h}
 ck('all_previous_tracked_except_project_state_unchanged',set(changes)<= {'PROJECT_STATE.md'})
 details['tracked_count']=len(frozen);details['tracked_changes']=changes
 keys=['working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb','results/predictions_final.csv','results/metrics_final.csv','results/baseline_metrics.csv','results/run_manifest.json','results/hyperparameters_final.json','release/SKRIPSI_SIDANG_CANDIDATE.docx','release/SKRIPSI_SIDANG_CANDIDATE.pdf','DEFENSE_SOURCE_OF_TRUTH.md','DEFENSE_NUMBER_SHEET.md']
 details['frozen_hashes']={f:sha(root/f) for f in keys}
 details['pptx_sha256']=sha(pptx);details['pdf_sha256']=sha(pdf)
 report={'phase':'7B','parent':manifest['parent'],'pass':all(checks.values()),'checks':checks,'details':details,'visual_qa':'Requires recorded individual review in SLIDE_QA.md; programmatic checks alone do not imply visual PASS.'}
 (out/'qa/phase7b_validation.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf8')
 # Complete content mapping includes authored text and exact CSV values.
 lines=['# Phase 7B slide content map','',f'Parent: `{manifest["parent"]}`. 13 main slides +8 backup slides; {manifest["mainSeconds"]//60}min{manifest["mainSeconds"]%60}s planned main delivery.','', 'Authoritative evidence: DEFENSE_SOURCE_OF_TRUTH.md, DEFENSE_NUMBER_SHEET.md and the 62-page release PDF. All Phase7A files remain frozen. No training, tuning or new prediction inference.','', 'Rounding: main table follows Phase7A RMSE/MAE/MAPE2, R²4, DA3. Persistence explanatory block4. B7exact CSVstrings. Editable RMSE chart uses2decimal and prediction chart6decimal display values because Excel limits numeric precision; each original value remains mapped below. No ordering changes.','', 'Graphify was used read-only for legacy project relationships; legacy graph claims are not slide evidence. Evidence reviewer independently checked frozen local primary artifacts.','']
 for r,t in zip(manifest['records'],texts):
  lines += [f'## Slide {r["number"]} — {r["title"]}', '',f'Role: {r["role"]}; planned delivery: {r["seconds"]}seconds (backup excluded).', '',f'Claims: {r["claims"]}', '',f'Source / locator: {r["source"]}', '',f'Precision: {r["rounding"]}', '',f'Overclaim risks and limits: {r["risk"]}', '', 'Editable slide text:', '', '```text',t,'```','', 'Speaker notes:', '',r['notes'],'']
  for a in r['artifacts']:lines += [f'Figure `{a["path"]}`; SHA256 `{a["sha256"]}`; native crop `{json.dumps(a["crop"])}`. Original file and embedded bytes are unchanged.','']
  if 'derivedChart' in r:lines += ['Presentation-specific native editable chart:','', '```json',json.dumps(r['derivedChart'],indent=2,ensure_ascii=False),'```','']
 lines += ['## Frozen source hash inventory','']+[f'- `{k}`: `{v}`' for k,v in details['frozen_hashes'].items()]
 (out/'SLIDE_CONTENT_MAP.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
 print(json.dumps({'pass':report['pass'],'checks':len(checks),'failed':[k for k,v in checks.items() if not v],'pptx_sha256':details['pptx_sha256'],'pdf_sha256':details['pdf_sha256']},indent=2))
 raise SystemExit(0 if report['pass'] else 1)
