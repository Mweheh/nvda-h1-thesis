"""Validated content edits on exact Phase5 OOXML; preserve all unrelated parts."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
from difflib import SequenceMatcher
import json,hashlib,csv,re,posixpath
R=Path('E:/Thesis');W=R/'working/SKRIPSI_MASTER_WORKING.docx';BASE=R/'logs/phase6r_baseline.docx';H='5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e'
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha(W.read_bytes())==H==sha(BASE.read_bytes())
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships','a':'http://schemas.openxmlformats.org/drawingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
def q(t):return '{'+N['w']+'}'+t
def txt(e):return ''.join(e.xpath('.//w:t/text()',namespaces=N))
def xml(e):return E.tostring(e) if e is not None else None
with ZipFile(BASE) as z:parts={n:z.read(n) for n in z.namelist()};infos=z.infolist()
d=E.fromstring(parts['word/document.xml']);body=d.find('w:body',N);B=list(body);log=[]
original={p:{'pPr':xml(p.find('w:pPr',N)),'rPr':[xml(r.find('w:rPr',N)) for r in p.xpath('.//w:r',namespaces=N)]} for p in d.xpath('.//w:p',namespaces=N)}
list_cache=[xml(x) for x in B[98:185]]
math_before=[xml(x) for x in d.xpath('.//m:oMath',namespaces=N)]
def span(el,start,end,new):
 nodes=el.xpath('.//w:t',namespaces=N);offset=0;found=False
 for node in nodes:
  s=node.text or '';a=offset;b=a+len(s);offset=b
  if start==end:
   if not found and a<=start<=b:
    node.text=s[:start-a]+new+s[start-a:];found=True
  elif b>start and a<end:
   lo=max(0,start-a);hi=min(len(s),end-a);node.text=s[:lo]+(new if not found else '')+s[hi:];found=True
 assert found,(start,end,new)
def change(el,new,category,reason,evidence,location):
 old=txt(el)
 if old==new:return
 for tag,a,b,c,e in reversed(SequenceMatcher(None,old,new,autojunk=False).get_opcodes()):
  if tag!='equal':span(el,a,b,new[c:e])
 assert txt(el)==new,(location,txt(el),new)
 log.append({'location':location,'category':category,'phase5_original':old,'replacement':new,'reason':reason,'evidence_source':evidence,'layout_impact':'Text wrapping/pagination only; existing properties and non-text markup retained','status':'APPLIED'})
def edit(i,new,reason,evidence,category='BODY CLAIM QUALIFICATIONS'):change(B[i],new,category,reason,evidence,f'Phase5 B{i}')
ledger=json.loads((R/'logs/phase6_manuscript_changes.json').read_text(encoding='utf-8-sig'))
first={}
for x in ledger['changes']:
 if isinstance(x.get('body_before'),int) and x.get('old') is not None:first.setdefault(x['body_before'],x)
for i in [280,319,338,350,368,375,380]:
 x=first[i];assert txt(B[i])==x['old'];edit(i,x['new'],'Correct unsupported mechanism or metric generalization',x['evidence'])
custom={
189:'Oktaviani et al. (2025) membahas peramalan saham NVIDIA dengan LSTM dan Random Forest serta interpretasi KernelSHAP. Penelitian tersebut menjadi konteks topik; angka kinerjanya tidak digunakan sebagai pembanding dalam eksperimen ini.',
190:'Oliver Muncharaz (2020) membandingkan LSTM dengan ETS dan ARIMA pada saham S&P 500. Hasil pengurangan galat pada konteks tersebut tidak menjadi angka pembanding NVDA karena target, periode, dan desain evaluasinya berbeda.',
225:'Dugaan penelitian digunakan secara deskriptif. Kesimpulan tidak menyatakan penerimaan atau penolakan hipotesis statistik tanpa uji inferensial formal.',
231:'Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) merupakan kerangka pembahasan informasi dan harga aset (Fama, 1970). Malkiel (2003) meninjau kritik terhadap efisiensi pasar dan menekankan keterbatasan memperoleh hasil investasi berlebih secara konsisten. Lo (2004) membahas efisiensi dalam kerangka pasar adaptif. Fischer dan Krauss (2018) meneliti prediksi arah serta strategi pada saham S&P 500 dalam konteks historis tertentu. Hasil tersebut tidak membuktikan prediktabilitas NVDA, keuntungan abnormal, atau manfaat investasi dari prediksi level harga H+1 dalam penelitian ini.',
233:'Menurut Murphy (1999), analisis teknikal adalah pendekatan evaluasi sekuritas yang didasarkan pada aktivitas pasar masa lalu, terutama harga dan volume transaksi. Dalam penelitian ini, OHLCV diperkaya dengan indikator teknikal melalui rekayasa fitur (feature engineering). Pilihan representasi ini merupakan bagian dari desain penelitian, bukan jaminan sinyal prediktif atau keuntungan investasi.',
365:'Penelitian ini menggunakan KerasTuner untuk menjalankan ruang pencarian yang ditentukan dalam prosedur pemodelan. RandomSearch mengevaluasi kombinasi acak berdasarkan validasi internal kronologis. Bergstra dan Bengio (2012) menunjukkan manfaat random search pada kondisi ruang pencarian tertentu; hasil tersebut bukan jaminan efisiensi atau konfigurasi optimal untuk semua masalah.',
402:'Oktaviani et al. (2025) membahas perbandingan LSTM dan Random Forest untuk NVIDIA dengan interpretasi KernelSHAP. Penelitian tersebut digunakan sebagai konteks topik, tanpa mengadopsi angka kinerja atau klaim superioritas model untuk eksperimen ini.',
403:'Oliver Muncharaz (2020) membandingkan LSTM, ETS, dan ARIMA pada saham S&P 500. Perbaikan galat yang dilaporkan berlaku pada desain penelitian tersebut; persentasenya tidak dipindahkan ke eksperimen NVDA H+1 karena perbedaan data, target, dan evaluasi.',
404:'Liu, He dan Chen (2024) membahas peramalan harga POY menggunakan XGBoost. Penelitian tersebut menjadi konteks penerapan metode, bukan bukti peningkatan generalisasi atau pengurangan overfitting pada NVDA.',
405:'He et al. (2018) meneliti Random Forest sebagai alternatif analitik prediktif terhadap regresi dalam penelitian institusional. Penelitian tersebut bukan studi peramalan harga saham dan tidak menjadi bukti superioritas Random Forest pada NVDA.',
420:'Angka 6442 tidak menyatakan jumlah baris periode 2015–2024. Pengurangan dari 2430 menjadi 2380 terkait kebutuhan riwayat indikator, lag, dan target berikutnya; jumlah tersebut dicatat dalam manifest pelaksanaan eksperimen. Pembagian dilakukan pada sampel yang telah lengkap, bukan dengan membangun definisi target terpisah untuk keluarga algoritma.',
452:'Prediksi per tanggal, metrik, hiperparameter, dan riwayat seleksi ditetapkan sebelum pembahasan hasil. Analisis Bab IV menggunakan prediksi final yang tersimpan, konfigurasi model terpilih, serta perhitungan metrik pada tanggal target yang sama. Pembahasan menggunakan hasil eksperimen tersebut tanpa pelatihan atau optimasi tambahan.',
455:'Final test berisi 465 target dari 2022-10-21 sampai 2024-08-28. Jumlah, target, dan tanggal identik untuk LSTM, GRU, XGBoost, Random Forest, serta persistence. Metrik dihitung ulang dari prediksi final dan diperiksa bersama keselarasan tanggal serta nilai Close_t. Pembahasan berikut menggunakan hasil eksperimen ini.',
517:'Keempat, hasil kalender dan galat per tanggal menunjukkan perbedaan kinerja antarbagian periode yang tidak seragam. Kesimpulan tidak menyatakan penerimaan H1, penolakan H0, atau signifikansi inferensial tanpa uji formal.',
522:'Jika inferensi statistik dibutuhkan, prosedur perbandingan untuk galat time series yang saling bergantung perlu dipraspesifikasi, disertai batas interpretasi dan penanganan banyak perbandingan. Semantik penyesuaian data vendor juga perlu diverifikasi lebih lanjut. Rekomendasi ini merupakan arah penelitian berikutnya dan tidak mengubah hasil eksperimen yang dilaporkan.',
572:'Sumber operasional: NVidia_stock_history.csv. Arsip reproduksi: working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb, results/run_manifest.json, results/environment.json, dan hash artefak pada FILE_PROVENANCE.md. Tautan notebook Kaggle D’souza (tanpa tahun) adalah rujukan daring; tautan tersebut tidak membuktikan identitas vendor atau versi CSV yang digunakan.',
574:'Hasil trial KerasTuner dan CV pohon serta riwayat pemilihan durasi tersimpan pada results/model_selection/. Konfigurasi yang terpilih tercatat pada results/hyperparameters_final.json; bukti seleksi berasal dari catatan pelaksanaan eksperimen ini.'}
for i,new in custom.items():
 category='SOP-INFORMED REQUIRED TEXT CHANGES' if i==225 else ('CITATION/BIBLIOGRAPHY RECONCILIATION' if i==572 else 'BODY CLAIM QUALIFICATIONS')
 edit(i,new,'Preserve scientific meaning; correct scope or replace repository-process prose with academic wording','logs/phase6r_reference_review.md; primary R002/R015/R021/R026/R030/R031/R035; frozen experiment',category)
edit(333,txt(B[333]).replace('Update gate pada hakikatnya menggabungkan peran dari forget gate dan input gate yang ada pada arsitektur LSTM konvensional, menjadikannya mekanisme utama untuk memutuskan porsi memori masa lalu yang relevan untuk dibawa ke langkah komputasi selanjutnya','Update gate mengatur pembaruan keadaan tersembunyi dari informasi lama dan kandidat baru'),'Correct literal gate-fusion claim while preserving OMML','R008')
edit(334,txt(B[334]).replace('konteks input harga saham yang baru','konteks input sekuens yang baru'),'Avoid stock-specific mechanism attribution','R011')
for i in [435,519]:edit(i,txt(B[i]).replace('hasil legacy','hasil analisis sebelumnya'),'Retain genuine prior-result exposure limit in academic prose','Frozen evaluation exposure record')
edit(456,txt(B[456]).replace('Interpretasi','interpretasi').replace('tanggal tersebut.','tanggal tersebut (NVIDIA Corporation, 2021; 2024).'),'Cite corporate primary split-event sources','Official NVIDIA FAQ PDFs, accessed 2 Oct 2026','CITATION/BIBLIOGRAPHY RECONCILIATION')
edit(457,txt(B[457]).replace('FAQ Stock Split NVIDIA 2021 dan FAQ NVIDIA 2024; tautan dan temuan audit dicatat pada arsip bukti penelitian.','FAQ NVIDIA Corporation (2021; 2024).'),'Reconcile primary event citations; retain vendor uncertainty','R045/R046','CITATION/BIBLIOGRAPHY RECONCILIATION')
# Table2 is the prior-study mapping. Keep table/cell/paragraph/run properties.
verified={}
for fn in ['reference_verified_a.json','reference_verified_b.json']:
 data=json.loads((R/'results/phase6'/fn).read_text(encoding='utf-8-sig'))
 for x in (data if isinstance(data,list) else data['references']):verified[x['reference_id']]=x
tables=d.xpath('.//w:tbl',namespaces=N);rows=tables[2].findall('w:tr',N)
for ri,rid,author,method,scope in [(1,'R035','Oktaviani et al. (2025)','LSTM, Random Forest','NVDA dan interpretasi KernelSHAP; tanpa adopsi angka hasil.'),(2,'R030','Oliver Muncharaz (2020)','LSTM, ETS, ARIMA','Saham S&P 500; desain berbeda dari NVDA H+1.'),(3,'R026','Liu, He dan Chen (2024)','XGBoost','Peramalan harga POY; bukan hasil eksperimen NVDA.'),(4,'R021','He et al. (2018)','Random Forest, regresi','Penelitian institusional, bukan peramalan harga saham.')]:
 cells=rows[ri].findall('w:tc',N)
 for ci,new in [(1,author),(2,verified[rid]['verified_title']),(3,method),(4,scope)]:change(cells[ci],new,'REFERENCE METADATA CORRECTIONS','Correct prior-study identity/method/scope',rid,f'Phase5 B408 table row{ri} col{ci}')
# Restrict author-name reconciliation to body text; never rewrite cached TOC/list runs.
replacements={'Oktaviani dkk.':'Oktaviani et al.','He dkk.':'He et al.','Cho dkk.':'Cho et al.','Chung dkk.':'Chung et al.','Goodfellow dkk.':'Goodfellow, Bengio dan Courville','Gers dkk.':'Gers, Schmidhuber dan Cummins','Han dkk.':'Han, Kamber dan Pei','LeCun dkk.':'LeCun, Bengio dan Hinton','Sezer dkk.':'Sezer, Gudelek dan Ozbayoglu','Liu dkk.':'Liu, He dan Chen','Gu dkk.':'Gu, Kelly dan Xiu','Cerqueira dkk.':'Cerqueira, Torgo dan Mozetič','Jogiyanto (2017)':'Hartono (2017)'}
for i,el in enumerate(B):
 if not (185<=i<523 or i>570):continue
 s=txt(el)
 for old,new in replacements.items():s=s.replace(old,new)
 change(el,s,'CITATION/BIBLIOGRAPHY RECONCILIATION','Local author display and consolidated identity','Guide P162–163; verified reference records',f'Phase5 B{i}')
# Abstracts: four decimals, identical scientific ranking/limitations; one paragraph and five keywords.
metrics=list(csv.DictReader((R/'results/metrics_final.csv').open()));baseline=list(csv.DictReader((R/'results/baseline_metrics.csv').open()))[0]
def metric_summary(comma=False):
 out=' '.join(row['Model']+': '+ '; '.join(f'{float(row[k]):.4f}'.replace('.',',') if comma else f'{float(row[k]):.4f}' for k in ['RMSE','MAE','MAPE','R2','Directional_Accuracy'])+'.' for row in metrics)
 return out
indo='Penelitian ini membandingkan LSTM, GRU, XGBoost, dan Random Forest untuk peramalan harga penutupan NVIDIA (NVDA) satu hari perdagangan ke depan, Close_(t+1), setelah hari t ditutup. Semua model memakai jendela identik 60 hari perdagangan dengan 25 fitur. Dari 6442 baris mentah, periode penelitian 2015-01-02 sampai 2024-08-28 memuat 2430 baris; rekayasa fitur menghasilkan 2380 baris dan 2321 sampel. Pembagian kronologis menghasilkan 1856 sampel pre-test dan 465 final test bertanggal target 2022-10-21 sampai 2024-08-28. Seleksi jaringan memakai 1670 sampel pelatihan dan 186 validasi internal; seleksi pohon memakai TimeSeriesSplit(5) pada pre-test. Final test tidak digunakan untuk seleksi atau penghentian dini. Metrik berikut berurutan RMSE; MAE; MAPE (%); R2; Directional Accuracy (%): '+metric_summary(True)+' GRU memperoleh galat level terendah dan R2 tertinggi di antara empat model; Random Forest unggul pada arah. Persistence (REFERENCE BASELINE), Close_(t+1) = Close_t, lebih baik pada metrik level; RMSE '+f'{float(baseline["RMSE"]):.4f}'.replace('.',',')+' dan DA '+f'{float(baseline["Directional_Accuracy"]):.4f}'.replace('.',',')+'%. Hasil bersifat deskriptif, tanpa bukti superioritas universal, sebab-akibat arsitektur, signifikansi statistik, atau manfaat investasi. Keterbatasan meliputi satu saham, periode, horizon H+1, seed utama, paparan hasil analisis sebelumnya, dan ketiadaan uji konfirmatori formal.'
eng='This study compares LSTM, GRU, XGBoost, and Random Forest for NVIDIA (NVDA) closing-price forecasting one trading day ahead, Close_(t+1), after day t closes. All models use identical 60-trading-day windows with 25 features. From 6442 raw rows, the research period, 2015-01-02 through 2024-08-28, contains 2430 rows; feature engineering leaves 2380 rows and 2321 samples. A chronological split assigns 1856 samples to pre-test and 465 to final test, with target dates 2022-10-21 through 2024-08-28. Neural selection uses 1670 training and 186 internal validation samples; tree selection uses TimeSeriesSplit(5) on pre-test. Final test is excluded from selection and early stopping. Metrics below are ordered RMSE; MAE; MAPE (%); R2; Directional Accuracy (%): '+metric_summary()+' GRU leads level-price errors and R2 among the four primary models; Random Forest leads direction. Persistence (REFERENCE BASELINE), Close_(t+1) = Close_t, performs better on level metrics; RMSE is '+f'{float(baseline["RMSE"]):.4f}'+' and DA is '+f'{float(baseline["Directional_Accuracy"]):.4f}'+'%. Findings are descriptive and do not establish universal superiority, architecture causality, statistical significance, or investment utility. Limitations include one equity, period, H+1 horizon, main seed, prior exposure to earlier results, and no formal confirmatory test.'
assert len(indo.split())<=250 and len(eng.split())<=250
edit(80,indo,'Readable rounded prose; single paragraph ≤250 words','Guide P370/P720; frozen metrics','SOP-INFORMED REQUIRED TEXT CHANGES');edit(89,eng,'Readable rounded prose; single paragraph ≤250 words','Guide P362/P707; frozen metrics','SOP-INFORMED REQUIRED TEXT CHANGES')
removed=[]
for i in list(range(81,87))+list(range(90,96)):
 removed.append(B[i]);body.remove(B[i]);log.append({'location':f'Phase5 B{i}','category':'SOP-INFORMED REQUIRED TEXT CHANGES','phase5_original':txt(B[i]),'replacement':'Integrated into single rounded abstract paragraph','reason':'One paragraph, ≤250 words; all exact numbers remain in detailed tables','evidence_source':'Guide P362/P370/P707/P720; metrics_final.csv','layout_impact':'Removes separate abstract result paragraphs only','status':'APPLIED'})
edit(87,'Kata kunci: NVDA; H+1; jaringan rekuren; ansambel pohon; evaluasi kronologis.','Five keywords','Guide P723','SOP-INFORMED REQUIRED TEXT CHANGES');edit(96,'Keywords: NVDA; H+1; recurrent networks; tree ensembles; chronological evaluation.','Five keywords','Guide P710','SOP-INFORMED REQUIRED TEXT CHANGES')
local_properties={80,89}
for i in local_properties:
 pr=B[i].find('w:pPr',N);sp=pr.find('w:spacing',N)
 if sp is None:sp=E.SubElement(pr,q('spacing'))
 sp.set(q('line'),'240');sp.set(q('lineRule'),'auto')
log.append({'location':'Phase5 B80/B89','category':'PURE FORMAT CHANGES','phase5_original':'Abstract line spacing 1.10','replacement':'Single line spacing, body paragraphs only','reason':'Explicit abstract exception in faculty guide','evidence_source':'Guide P134/P362/P370','layout_impact':'Two paragraph spacing attributes only; global styles unchanged','status':'APPLIED — independently justified'})
# English before Indonesian is expressly prescribed, not a blind replay.
for i in [88,89,96]:body.remove(B[i]);B[79].addprevious(B[i])
log.append({'location':'Abstract blocks','category':'SOP-INFORMED REQUIRED TEXT CHANGES','phase5_original':'ABSTRAK before ABSTRACT','replacement':'ABSTRACT before ABSTRAK; preface stays in its Phase5 position','reason':'Explicit guide order','evidence_source':'Guide P361–371','layout_impact':'Moves existing blocks intact; no cover or new title page','status':'APPLIED — independently justified'})
# Bibliography: reuse existing paragraphs/properties, delete justified unused identities, add two sources.
entries=json.loads((R/'logs/phase6_reference_entries.json').read_text(encoding='utf-8-sig'));actions={x['reference_id']:x for x in ledger['reference_actions']};bib=[]
for x in entries:
 rid=x['reference_id'];el=B[x['body_index']];assert txt(el)==x['entry'],rid
 a=actions[rid]
 if a['action'].startswith('REMOVE'):
  removed.append(el);body.remove(el);log.append({'location':f"Phase5 B{x['body_index']} / {rid}",'category':'BIBLIOGRAPHY DUPLICATE REMOVALS' if rid in {'R010','R024','R032'} else 'CITATION/BIBLIOGRAPHY RECONCILIATION','phase5_original':x['entry'],'replacement':'Removed; full inventory/evidence retained','reason':a['reason'],'evidence_source':f'Phase6 verified record {rid}; Guide P424','layout_impact':'One bibliography paragraph removed','status':'APPLIED'})
 else:
  change(el,a['final_bibliography_entry'],'REFERENCE METADATA CORRECTIONS','Verified identity/metadata and local author display',rid,f"Phase5 B{x['body_index']} / {rid}");bib.append((rid,el))
for rid in ['R045','R046']:
 el=deepcopy(next(e for _,e in bib if txt(e).startswith('Murphy,')))
 for mark in el.xpath('.//w:bookmarkStart|.//w:bookmarkEnd',namespaces=N):mark.getparent().remove(mark)
 change(el,actions[rid]['final_bibliography_entry'],'CITATION/BIBLIOGRAPHY RECONCILIATION','Necessary primary event source; clone existing bibliography formatting','Official NVIDIA PDF',rid);bib.append((rid,el))
for _,el in bib:
 if el.getparent() is body:body.remove(el)
anchor=B[523]
for rid,el in sorted(bib,key=lambda x:txt(x[1]).casefold()):anchor.addnext(el);anchor=el
assert len(bib)==26
# Regression gates before serializing: p/r properties, lists, formulas, scientific tables, all other parts.
property_diffs=[]
for p in d.xpath('.//w:p',namespaces=N):
 if p not in original:continue
 a=original[p];now={'pPr':xml(p.find('w:pPr',N)),'rPr':[xml(r.find('w:rPr',N)) for r in p.xpath('.//w:r',namespaces=N)]}
 if a!=now:property_diffs.append({'baseline_body_index':next((i for i,e in enumerate(B) if e is p),None),'pPr_changed':a['pPr']!=now['pPr'],'rPr_changed':a['rPr']!=now['rPr']})
assert all(x['baseline_body_index'] in local_properties and not x['rPr_changed'] for x in property_diffs),property_diffs
assert list_cache==[xml(x) for x in B[98:185]]
assert math_before==[xml(x) for x in d.xpath('.//m:oMath',namespaces=N)]
before=E.fromstring(parts['word/document.xml']);bt=before.xpath('.//w:tbl',namespaces=N)
assert all(xml(bt[i])==xml(tables[i]) for i in range(len(tables)) if i!=2),'Scientific/admin table changed'
newpart=E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(W,'w',ZIP_DEFLATED) as z:
 for info in infos:z.writestr(info,newpart if info.filename=='word/document.xml' else parts[info.filename])
with ZipFile(W) as z:
 assert z.testzip() is None
 assert all(z.read(n)==b for n,b in parts.items() if n!='word/document.xml')
styles=E.fromstring(parts['word/styles.xml']);stylerows=[]
for name in ['Normal','Body Text','First Paragraph','Heading 1','Heading 2','Heading 3','Heading 4','Caption']:
 s=styles.xpath('w:style[w:name/@w:val=$name]',namespaces=N,name=name) or styles.xpath('w:style[w:name/@w:val=$name]',namespaces=N,name=name.lower())
 value=E.tostring(s[0],encoding='unicode') if s else None
 stylerows.append({'style':name,'phase5':value,'recovered':value,'unchanged':True})
(R/'logs/phase6r_style_diff.json').write_text(json.dumps({'status':'PASS','styles_xml_byte_identical':True,'all_global_styles_unchanged':True,'guarded_styles':stylerows,'paragraph_property_exceptions':property_diffs,'all_run_properties_preserved':True,'all_other_package_parts_byte_identical':True},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(R/'logs/phase6r_changes.json').write_text(json.dumps({'phase5_sha256':H,'recovered_sha256':sha(W.read_bytes()),'changes':log,'abstract_words':{'ABSTRAK':len(indo.split()),'ABSTRACT':len(eng.split())},'bib_ids':[rid for rid,_ in bib],'all_cached_lists_preserved_before_word':True},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
md=['# Phase 6R validated recovery changeset','','Only the exact Phase 5 Git blob is the baseline. No damaged-DOCX layout is replayed. Original primary-source access dates remain 2 October 2026.','']
for x in log:
 md+=['## '+x['location'],'','Category: '+x['category'],'','Phase 5 original: '+x['phase5_original'],'','Validated replacement: '+x['replacement'],'','Reason: '+x['reason'],'','Evidence: '+x['evidence_source'],'','Layout impact: '+x['layout_impact'],'','Status: '+x['status'],'']
md+=['## Pure format changes intentionally not replayed','','Duplicate cover/added logos; empty TOC/list shells; global fonts/spacing/indentation; Heading 1 size reduction; caption renumbering/capitalization; new chapter sections/page-number design; removal of theory images; blanket italic/decimal conversion. Restored Phase 5 properties remain authoritative. Abstract spacing/order changes above are individually justified by exact faculty text.','', '## Administrative and audit-only additions omitted','','No draft approval banner or supervisor uncertainty inserted into the thesis; these remain in ADMIN_READINESS_CHECKLIST.md. No new claim of administrative readiness. Metadata access limits remain in audit evidence.','']
(R/'PHASE6_RECOVERY_CHANGESET.md').write_text('\n'.join(md),encoding='utf-8')
# Existing graph traversal: vocabulary-constrained bibliography mapping only, never rebuild.
g=json.loads((R/'graphify-out/graph.json').read_text(encoding='utf-8'));hits=[n for n in g['nodes'] if any(t in n.get('label','').lower() for t in ['bibliography','catalogue'])];ids={n['id'] for n in hits};edges=[e for e in g.get('edges',[]) if e.get('source') in ids or e.get('target') in ids]
(R/'logs/phase6r_graph_query.json').write_text(json.dumps({'vocabulary_query':['bibliography','catalogue','thesis'],'nodes':hits,'adjacent_edges':edges,'limitation':'Graph bibliography catalogue does not contain the Phase6R layout evidence; detailed decisions use verified source reports.'},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'sha256':sha(W.read_bytes()),'validated_changes':len(log),'abstract_words':{'indo':len(indo.split()),'english':len(eng.split())},'bibliography':len(bib),'styles':'byte-identical','cached_lists':'preserved'}))