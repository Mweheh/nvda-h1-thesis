"""Evidence-scoped Phase 6 repairs; canonical working DOCX only, no model execution."""
from pathlib import Path
from copy import deepcopy
import json,re,hashlib
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn,nsmap
from lxml import etree
def xp(el,expression):return etree.XPath(expression,namespaces=nsmap)(el)
from docx.text.paragraph import Paragraph
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
R=Path('E:/Thesis');path=R/'working/SKRIPSI_MASTER_WORKING.docx'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='5b08a58cf6cc068c6d12e624dcff0f5972227842601707ba0f39e6016076ec7e'
d=Document(path);B=list(d.element.body);changes=[]
def para(el):return Paragraph(el,d)
def settext(i,text,reason):
 old=para(B[i]).text;para(B[i]).text=text;changes.append({'body_before':i,'old':old,'new':text,'evidence':reason})
def remove(el):
 if el.getparent() is not None:el.getparent().remove(el)
def newp(text='',style='Normal'):
 el=OxmlElement('w:p');p=para(el);p.style=style;p.add_run(text);return el
repairs={
189:('Oktaviani et al. (2025) membahas peramalan saham NVIDIA dengan LSTM dan Random Forest serta interpretasi KernelSHAP. Metadata prosiding telah diverifikasi; tanpa akses teks lengkap, naskah ini tidak mengadopsi angka kinerja atau klaim superioritas dari penelitian tersebut.','R035: IEEE/Crossref; title-only scope'),
190:('Oliver Muncharaz (2020) membandingkan LSTM dengan ETS dan ARIMA pada saham S&P 500. Hasil pengurangan galat pada konteks sumber tidak menjadi angka pembanding NVDA karena target, periode, dan desain evaluasinya berbeda.','R030: original paper pp137–148'),
225:('Panduan lokal memuat hipotesis penelitian, tetapi tidak menetapkan judul formal H0/H1 secara eksplisit. Penelitian ini mempertahankan dugaan deskriptif tanpa penerimaan atau penolakan hipotesis statistik. Persetujuan pembimbing atas struktur lima bab dan penerapan panduan masih belum terkonfirmasi.','Guide T12R1/T13R1/P406–417; user leaves approval unresolved'),
231:('Hipotesis Efisiensi Pasar (Efficient Market Hypothesis/EMH) merupakan kerangka pembahasan informasi dan harga aset (Fama, 1970). Malkiel (2003) meninjau kritik terhadap efisiensi pasar dan tetap menekankan keterbatasan upaya memperoleh hasil investasi berlebih secara konsisten. Lo (2004) membahas efisiensi dalam kerangka pasar adaptif. Fischer dan Krauss (2018) meneliti prediksi arah serta strategi pada saham S&P 500 dalam konteks historis tertentu. Hasil tersebut tidak membuktikan prediktabilitas NVDA, keuntungan abnormal, atau manfaat investasi dari prediksi level harga H+1 dalam penelitian ini. Gers, Schmidhuber dan Cummins (2000) membahas mekanisme forget gate LSTM, bukan bukti empiris tentang efisiensi pasar NVDA.','R014 metadata/fulltext limitation; R015 original working paper; R016 mechanism; R027/28 originals'),
280:('Recurrent Neural Network (RNN) konvensional dapat menghadapi kesulitan mempelajari dependensi panjang akibat vanishing gradient. Hochreiter dan Schmidhuber (1997) memperkenalkan Long Short-Term Memory (LSTM) dengan sel ingatan dan mekanisme gerbang. Forget gate pada formulasi LSTM yang digunakan secara luas dikembangkan oleh Gers, Schmidhuber dan Cummins (2000). Mekanisme tersebut tidak menjamin keunggulan prediksi pada setiap dataset.','R022 original LSTM; R016 forget-gate paper'),
319:('Gated Recurrent Unit (GRU) diperkenalkan dalam arsitektur encoder–decoder oleh Cho et al. (2014). GRU menggunakan reset gate dan update gate untuk mengatur pembaruan keadaan tersembunyi. Arsitekturnya berbeda dari LSTM; kemampuan menangkap dependensi temporal dan kinerja prediksi perlu dievaluasi pada data yang digunakan, bukan diasumsikan setara atau lebih baik.','R008 ACL paper; no stock-performance guarantee'),
338:('Ensemble Learning menggabungkan beberapa model dasar untuk membentuk prediksi kolektif. Bagging menggunakan model yang dilatih pada sampel data berbeda, sedangkan boosting membangun model secara berurutan berdasarkan model sebelumnya. Manfaat penggabungan bergantung pada metode, keragaman model, dan data; pengurangan bias maupun varians tidak dijamin untuk semua penerapan (Dietterich, 2000).','R013 original ensemble chapter'),
350:('XGBoost memasukkan regularisasi kompleksitas pohon dalam fungsi objektif serta teknik optimasi untuk pembelajaran boosting (Chen dan Guestrin, 2016). Regularisasi bertujuan mengendalikan kompleksitas model, tetapi tidak menjamin bahwa XGBoost selalu lebih tahan terhadap overfitting atau lebih akurat daripada algoritma lain.','R007 ACM original; replaces unsupported R026 claim'),
365:('Hyperparameter ditetapkan sebelum pelatihan model. KerasTuner menyediakan otomasi pencarian pada ruang parameter yang ditentukan pengguna (O’Malley et al., 2019). Dalam penelitian ini, RandomSearch mengevaluasi kombinasi acak berdasarkan validasi internal kronologis. Bergstra dan Bengio (2012) menunjukkan manfaat random search pada kondisi ruang pencarian tertentu; hasil tersebut bukan jaminan efisiensi atau konfigurasi optimal untuk semua masalah.','Official KerasTuner preferred citation; R002 JMLR'),
368:('1. Root Mean Squared Error (RMSE) mengukur akar rata-rata kuadrat selisih prediksi dan aktual. Penguadratan memberi bobot lebih besar pada selisih yang besar. Rumus berikut digunakan untuk evaluasi model dalam penelitian ini (Goodfellow, Bengio dan Courville, 2016).','R018 squared loss; removes unsupported adjective'),
375:('2. Mean Absolute Error (MAE) menghitung rata-rata nilai absolut selisih prediksi dan aktual. Penalti galat bersifat linear, berbeda dari penalti kuadrat pada RMSE. MAE tetap dipengaruhi galat besar dan tidak kebal terhadap outlier (Willmott dan Matsuura, 2005).','R042 original article'),
380:('3. Mean Absolute Percentage Error (MAPE) menghitung rata-rata galat absolut relatif terhadap nilai aktual dalam persen, sesuai rumus berikut. MAPE tidak terdefinisi ketika nilai aktual nol dan dapat sangat besar ketika nilai aktual mendekati nol. Penggunaannya pada penelitian ini dibatasi pada seri aktual final test yang tidak mengandung nol; tidak digunakan untuk menyimpulkan perbandingan universal lintas aset.','Local evaluator formula; removes unresolved R033 citation'),
402:('Oktaviani et al. (2025) membahas perbandingan LSTM dan Random Forest untuk NVIDIA dengan interpretasi KernelSHAP. Identitas prosiding dan DOI terverifikasi, tetapi teks lengkap tidak tersedia dalam audit. Sumber ini dipakai sebagai konteks topik, bukan bukti angka kinerja atau superioritas model pada eksperimen ini.','R035 primary metadata; fulltext limit'),
403:('Oliver Muncharaz (2020) membandingkan LSTM, ETS, dan ARIMA pada saham S&P 500. Teks sumber melaporkan perbaikan galat dalam desainnya sendiri. Persentase tersebut tidak dipindahkan ke eksperimen NVDA H+1 ini karena konteks data, target, dan evaluasi berbeda.','R030 original pp144–145'),
405:('He et al. (2018) meneliti Random Forest sebagai alternatif analitik prediktif terhadap regresi dalam penelitian institusional. Sumber ini bukan studi peramalan harga saham. Penggunaannya dibatasi pada konteks metode; tidak menjadi bukti ketangguhan atau superioritas Random Forest pada NVDA.','R021 original PARE paper'),
517:('Keempat, hasil kalender dan galat per tanggal menunjukkan perbedaan kinerja antarbagian periode yang tidak seragam. Kesimpulan tidak menyatakan penerimaan H1, penolakan H0, atau signifikansi inferensial. Panduan lokal tidak menetapkan judul formal H0/H1 secara eksplisit; persetujuan pembimbing atas struktur penelitian tetap perlu dikonfirmasi tanpa mengubah batas bukti deskriptif.','Local guide audit; frozen descriptive Path A'),
522:('Jika inferensi statistik dibutuhkan, prosedur perbandingan untuk galat time series yang saling bergantung perlu dipraspesifikasi, disertai batas interpretasi dan penanganan banyak perbandingan. Verifikasi semantik penyesuaian vendor tetap perlu dituntaskan. Rekomendasi ini tidak mengubah eksperimen beku dan tidak menjadi pelatihan tambahan pada fase finalisasi naskah.','Phase4 limits; bibliography no longer pending')}
for i,(t,e) in repairs.items():settext(i,t,e)
# Preserve OMML symbols and all formula elements; edit only existing prose text nodes.
for i in [333,334]:
 for t in xp(B[i],'.//w:t'):
  if i==333:t.text=(t.text or '').replace('Update gate pada hakikatnya menggabungkan peran dari forget gate dan input gate yang ada pada arsitektur LSTM konvensional, menjadikannya mekanisme utama untuk memutuskan porsi memori masa lalu yang relevan untuk dibawa ke langkah komputasi selanjutnya','Update gate mengatur pembaruan keadaan tersembunyi dari informasi lama dan kandidat baru')
  else:t.text=(t.text or '').replace('konteks input harga saham yang baru','konteks input sekuens yang baru')
changes.append({'body_before':'333–334','evidence':'R008/R011 mechanism; music/speech study, not stock claim; OMML retained'})
# Add real primary operational sources already invoked by the frozen evidence discussion.
para(B[456]).add_run(' (NVIDIA Corporation, 2021; 2024).')
settext(457,para(B[457]).text.replace('FAQ Stock Split NVIDIA 2021 dan FAQ NVIDIA 2024','FAQ NVIDIA Corporation (2021; 2024)'),'Official NVIDIA PDFs')
settext(572,para(B[572]).text+' Tautan tersebut merujuk pada notebook D’souza (tanpa tahun), bukan bukti identitas vendor atau versi CSV yang dipertahankan.','R043 first-party Kaggle identity; operational file retained')
# Source-scope correction in prior-study table, leaving own empirical row unchanged.
t=d.tables[2]
for ri,rid,author,method,scope in [(1,'R035','Oktaviani et al. (2025)','LSTM, Random Forest','Konteks NVDA dan KernelSHAP; metadata terverifikasi, teks lengkap belum tersedia; tanpa klaim angka hasil.'),(2,'R030','Oliver Muncharaz (2020)','LSTM, ETS, ARIMA','Saham S&P 500; desain sumber berbeda dari NVDA H+1.'),(3,'R026','Liu, He dan Chen (2024)','XGBoost','Peramalan harga POY; metadata terverifikasi, teks lengkap belum tersedia; bukan bukti hasil NVDA.'),(4,'R021','He et al. (2018)','Random Forest, regresi','Penelitian institusional, bukan peramalan harga saham.')]:
 source=json.loads((R/('results/phase6/reference_verified_a.json' if rid<'R023' else 'results/phase6/reference_verified_b.json')).read_text(encoding='utf-8-sig'))
 rows=source if isinstance(source,list) else source['references'];v=next(v for v in rows if v['reference_id']==rid)
 for ci,text in [(1,author),(2,v['verified_title']),(3,method),(4,scope)]:t.cell(ri,ci).text=text
# Single-paragraph abstracts: no precision lost in 20 primary numbers.
metrics=['LSTM: 36.751169942166783; 25.119533428069083; 34.493620116096047; -0.13485835530015611; 43.870967741935488.','GRU: 32.969095097845752; 22.117786850467805; 28.824069710587651; 0.086700172003245202; 44.731182795698928.','XGBoost: 43.169711987919094; 29.175598331164288; 36.76924854190554; -0.56587692317170823; 44.516129032258064.','Random Forest: 43.109409457460195; 29.027957930513612; 36.460080514308487; -0.56150532161182487; 45.376344086021504.']
indo='Penelitian ini membandingkan LSTM, GRU, XGBoost, dan Random Forest untuk peramalan Close_(t+1) NVIDIA (NVDA), setelah hari t ditutup. Semua model memakai jendela identik 60 hari perdagangan dengan 25 fitur. Dataset memuat 6442 baris mentah (1999–2024), 2430 baris penelitian (2015-01-02 sampai 2024-08-28), 2380 baris hasil rekayasa, dan 2321 sampel kanonis. Pembagian kronologis menghasilkan 1856 sampel pre-test dan 465 final test bertanggal target 2022-10-21 sampai 2024-08-28. Seleksi jaringan memakai 1670 sampel pelatihan dan 186 validasi internal; seleksi pohon memakai TimeSeriesSplit(5) pada pre-test. Final test tidak digunakan untuk seleksi atau penghentian dini. Metrik berikut berurutan RMSE; MAE; MAPE (%); R2; Directional Accuracy (%): '+ ' '.join(metrics)+' GRU unggul pada galat level dan R2 di antara empat model utama, sedangkan Random Forest unggul pada arah. Persistence (REFERENCE BASELINE), Close_(t+1) = Close_t, lebih baik pada metrik level; RMSE 2.2456766405558195 dan DA 0.21505376344086022%. Hasil bersifat deskriptif, tanpa bukti superioritas universal, sebab-akibat arsitektur, signifikansi statistik, atau manfaat investasi. Keterbatasannya meliputi satu saham, periode, horizon H+1, seed utama, paparan hasil legacy, dan ketiadaan uji konfirmatori formal.'
eng='This study compares LSTM, GRU, XGBoost, and Random Forest for NVIDIA (NVDA) Close_(t+1) forecasting after day t closes. All models use identical 60-trading-day windows with 25 features. The dataset contains 6442 raw rows (1999–2024), 2430 research rows (2015-01-02 through 2024-08-28), 2380 engineered rows, and 2321 canonical samples. A chronological split assigns 1856 samples to pre-test and 465 to final test, with target dates 2022-10-21 through 2024-08-28. Neural selection uses 1670 training and 186 internal validation samples; tree selection uses TimeSeriesSplit(5) on pre-test. Final test is excluded from selection and early stopping. Metrics below are ordered RMSE; MAE; MAPE (%); R2; Directional Accuracy (%): '+ ' '.join(metrics)+' GRU leads level-price errors and R2 among the four primary models; Random Forest leads direction. Persistence (REFERENCE BASELINE), Close_(t+1) = Close_t, performs better on level metrics; RMSE is 2.2456766405558195 and DA is 0.21505376344086022%. Findings are descriptive and do not establish universal superiority, architecture causality, statistical significance, or investment utility. Limitations include one equity, period, H+1 horizon, main seed, legacy exposure, and no formal confirmatory test.'
assert len(indo.split())<=250 and len(eng.split())<=250
settext(80,indo,'Guide P370/P720 one paragraph, max250');settext(89,eng,'Guide P362/P707 one paragraph, max250')
for i in list(range(81,87))+list(range(90,96)):remove(B[i])
settext(87,'Kata kunci: NVDA; H+1; jaringan rekuren; ansambel pohon; evaluasi kronologis.','Guide P723: five keywords')
settext(96,'Keywords: NVDA; H+1; recurrent networks; tree ensembles; chronological evaluation.','Guide P710: five keywords')
for indices in [[88,89,96],[79,80,87]]:
 for i in indices:remove(B[i]);B[67].addprevious(B[i])
# Motto has no title; retain its private content and begin a distinct page.
remove(B[49]);para(B[50]).style='Normal';para(B[50]).paragraph_format.page_break_before=True
para(B[52]).style='Normal'
for i in range(54,67):remove(B[i])
# Replace all cached lists with clean fields. Word will regenerate and verify locations.
def fieldp(instruction):
 el=newp();p=para(el)
 for kind,txt in [('begin',None),(None,instruction),('separate',None),('end',None)]:
  run=p.add_run();node=OxmlElement('w:fldChar' if kind else 'w:instrText')
  if kind:node.set(qn('w:fldCharType'),kind)
  else:node.set(qn('xml:space'),'preserve');node.text=txt
  run._r.append(node)
 return el
for a,b,anchor,code in [(98,155,97,' TOC \\o "1-3" \\h \\z \\u '),(157,168,156,' TOC \\c "Gambar" \\h \\z '),(170,184,169,' TOC \\c "Tabel" \\h \\z ')]:
 for i in range(a,b+1):remove(B[i])
 B[anchor].addnext(fieldp(code))
appendix_list=newp('DAFTAR LAMPIRAN','Heading 1');B[185].addprevious(appendix_list)
for i in [571,573,575]:B[185].addprevious(newp(para(B[i]).text))
# Rename captions and references to chapter-Roman/sequence style. Rebuild legacy caption fields.
roman={'2':'II','3':'III','4':'IV'}
for el in list(d.element.body):
 if el.tag==qn('w:p') and para(el).style.name=='Caption':
  text=para(el).text;m=re.match(r'^(Tabel|Gambar)\s+(\d+)\.(\d+)\s+(.*)$',text)
  if m:
   label,ch,num,title=m.groups();p=para(el);p.text=f'{label} {roman[ch]}-{num}. {title}'
   # Real SEQ field behind visible ordinal supports Word list-of-figures collection.
   p.text=f'{label} {roman[ch]}-';p._p.extend(list(fieldp(f' SEQ {label} \\r {num} \\* ARABIC '))[1:]);p.add_run('. '+title)
   if ch=='2' and label=='Gambar':p.add_run(' (Ilustrasi legacy; sumber gambar belum terverifikasi.)')
   p.paragraph_format.keep_with_next=label=='Tabel'
for el in list(d.element.body):
 for node in xp(el,'.//w:t'):
  s=node.text or ''
  s=re.sub(r'(Tabel|Gambar) ([234])\.(\d+)',lambda m:f'{m[1]} {roman[m[2]]}-{m[3]}',s)
  s=s.replace('Tabel IV-1 dan 4.2','Tabel IV-1 dan IV-2')
  s=s.replace('Oktaviani dkk.','Oktaviani et al.').replace('He dkk.','He et al.').replace('Cho dkk.','Cho et al.').replace('Chung dkk.','Chung et al.').replace('Goodfellow dkk.','Goodfellow, Bengio dan Courville').replace('Gers dkk.','Gers, Schmidhuber dan Cummins').replace('Han dkk.','Han, Kamber dan Pei').replace('LeCun dkk.','LeCun, Bengio dan Hinton').replace('Sezer dkk.','Sezer, Gudelek dan Ozbayoglu').replace('Liu dkk.','Liu, He dan Chen').replace('Gu dkk.','Gu, Kelly dan Xiu').replace('Cerqueira dkk.','Cerqueira, Torgo dan Mozetič').replace('Jogiyanto (2017)','Hartono (2017)')
  node.text=s
# Copy the exact guide cover emblem and add the required inner title page.
para(B[6]).add_run().add_picture(str(R/'logs/phase6_sop/logo_candidates/UNSRI_cover_Panduan2017_page47_Im2_original.jpg'),width=Cm(4))
para(B[6]).alignment=WD_ALIGN_PARAGRAPH.CENTER
for i in range(18):
 clone=deepcopy(B[i]);B[18].addprevious(clone)
 if i==0:para(clone).paragraph_format.page_break_before=True
settext(26,'DRAF HALAMAN PENGESAHAN — tanggal, tanda tangan, dan persetujuan belum terverifikasi. '+para(B[26]).text,'No administrative completion evidence; preserve unsigned template')
for i in [18,32,67,79,88,97,156,169,523,570]:
 if B[i].getparent() is not None:para(B[i]).style='Heading 1'
# Explicit retained citations after repairs; inventory still preserves all original44 rows.
retain={'R001','R002','R004','R005','R006','R007','R008','R011','R013','R014','R015','R016','R018','R021','R022','R023','R025','R026','R027','R028','R030','R031','R035','R037','R041','R042','R043'}
verified={}
for f in ['reference_verified_a.json','reference_verified_b.json']:
 data=json.loads((R/'results/phase6'/f).read_text(encoding='utf-8-sig'))
 for v in (data if isinstance(data,list) else data['references']):verified[v['reference_id']]=v
# Derive actually used identities after surgical claim repairs (guide P424).
bodytext=[' '.join(xp(el,'.//w:t/text()')) for el in d.element.body if el is not B[523]]
# Only material before bibliography (appendix origin reference explicitly included).
bodytext=[' '.join(xp(el,'.//w:t/text()')) for el in list(d.element.body)[:list(d.element.body).index(B[523])]]+[para(B[572]).text]
entries0=json.loads((R/'logs/phase6_reference_entries.json').read_text())
retain=set()
for item in entries0:
 rid=item['reference_id'];name=item['entry'].split(',')[0];yr=re.search(r'\b(?:19|20)\d{2}\b',item['entry'])[0]
 if rid in ['R010','R024','R032']:continue
 names={'R023':['Jogiyanto','Hartono'],'R030':['Oliver Muncharaz','Muncharaz'],'R043':['D’souza']}.get(rid,[name])
 if any(any(re.search(r'(?<!\w)'+re.escape(n)+r'(?!\w)',text,re.I) for n in names) and (yr in text or rid=='R043') for text in bodytext):retain.add(rid)
assert not retain.intersection({'R033','R036','R039'}),retain
# Ensure no surviving body citation to excluded references. Audit unresolved identities explicitly, never fabricate.
bib=[];actions=[]
for item in json.loads((R/'logs/phase6_reference_entries.json').read_text()):
 rid=item['reference_id'];v=verified[rid]
 if rid not in retain:
  actions.append({'reference_id':rid,'action':'REMOVE_CONFIRMED_DUPLICATE' if v['verification_status']=='DUPLICATE' else 'REMOVE_UNUSED_AFTER_CLAIM_REPAIR','reason':'Guide P424; full original record remains in inventory','verification_status':v['verification_status']});remove(B[item['body_index']]);continue
 text=v.get('proposed_minimal_bibliography',v.get('proposed_minimal_bibliography_text',''))
 if rid=='R008':text='Cho, K., van Merriënboer, B., Gulcehre, C., Bahdanau, D., Bougares, F., Schwenk, H. dan Bengio, Y., 2014. Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation. Dalam: Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP), hlm. 1724–1734. https://doi.org/10.3115/v1/D14-1179.'
 if rid=='R043':text='D’souza, A., tanpa tahun. NVidia Price Prediction – LSTM using Keras Tuner. Kaggle. Tersedia di: https://www.kaggle.com/code/anseldsouza/nvidia-price-prediction-lstm-using-keras-tuner [Diakses 2 Oktober 2026].'
 if rid=='R021':text=text.replace('23(1), hlm.','23(1), artikel 1, hlm.')
 if 'https://' in text and '[Diakses' not in text:text+=' [Diakses 2 Oktober 2026].'
 p=para(B[item['body_index']]);p.text=text;bib.append((text,B[item['body_index']],rid));actions.append({'reference_id':rid,'action':'RETAIN_VERIFIED_OR_QUALIFIED','final_bibliography_entry':text})
extras=[('R045','NVIDIA Corporation, 2021. NVIDIA 2021 Stock Split Frequently Asked Questions. Tersedia di: https://investor.nvidia.com/files/doc_downloads/doc_faq/06/21/NVIDIA-2021-Stock-Split-FAQ.pdf [Diakses 2 Oktober 2026].'),('R046','NVIDIA Corporation, 2024. NVIDIA 2024 Stock Split Frequently Asked Questions – Investors. Tersedia di: https://investor.nvidia.com/files/doc_downloads/2024/05/NVIDIA-2024-Stock-Split-FAQ.pdf [Diakses 2 Oktober 2026].'),('R047','O’Malley, T., Bursztein, E., Long, J., Chollet, F., Jin, H., Invernizzi, L. dan kontributor lain, 2019. KerasTuner. Tersedia di: https://github.com/keras-team/keras-tuner [Diakses 2 Oktober 2026].')]
for rid,text in extras:
 el=newp(text);bib.append((text,el,rid));actions.append({'reference_id':rid,'action':'ADD_NECESSARY_PRIMARY_AUTHORITY','final_bibliography_entry':text})
for text,el,rid in bib:remove(el)
anchor=B[523]
for text,el,rid in sorted(bib,key=lambda x:x[0].casefold()):anchor.addnext(el);anchor=el
# Styles: apply only authority-supported typography; keep existing table design.
for style in d.styles:
 if style.type==1:
  style.font.name='Times New Roman';style.font.size=Pt(12)
  if style.name.startswith('Heading') or style.name=='Caption':style.font.color.rgb=RGBColor(0,0,0)
normal=d.styles['Normal'];normal.paragraph_format.line_spacing=2;normal.paragraph_format.first_line_indent=Cm(1.25)
for name in ['Heading 1','Heading 2','Heading 3','Caption']:
 st=d.styles[name];st.paragraph_format.line_spacing=1;st.paragraph_format.first_line_indent=Cm(0)
 if name.startswith('Heading'):st.font.bold=True;st.paragraph_format.keep_with_next=True
for el in d.element.body:
 if el.tag!=qn('w:p'):continue
 p=para(el);pf=p.paragraph_format
 pf.line_spacing=1 if (el in B[:185] or el in [x[1] for x in bib] or p.style.name.startswith('Heading') or p.style.name=='Caption' or el is B[577]) else 2
 if p.style.name.startswith('Heading') or p.style.name=='Caption' or el in B[:185] or el in [x[1] for x in bib]:pf.first_line_indent=Cm(0)
 if p.style.name.startswith('Heading'):pf.keep_with_next=True
 if p.style.name=='Heading 1':pf.alignment=WD_ALIGN_PARAGRAPH.CENTER
 for run in p.runs:run.font.name='Times New Roman';run.font.size=Pt(14 if el in [B[0],B[19]] else 12)
 if el in [x[1] for x in bib]:pf.left_indent=Cm(.75);pf.first_line_indent=Cm(-.75);pf.space_after=Pt(8);pf.keep_together=True
 if p.text.strip() and el not in B[:185] and not p.style.name.startswith('Heading') and p.style.name!='Caption' and el not in [x[1] for x in bib]:pf.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
 if xp(el,'.//w:drawing'):pf.keep_with_next=True;pf.line_spacing=1
# Tables remain 12pt; exact strings may wrap. Repeat headers, keep row intact, single spacing as table practicality.
for ti,table in enumerate(d.tables):
 for ri,row in enumerate(table.rows):
  pr=row._tr.get_or_add_trPr();ns=OxmlElement('w:cantSplit');pr.append(ns)
  if ri==0:pr.append(OxmlElement('w:tblHeader'))
  for c in row.cells:
   for p in c.paragraphs:
    p.paragraph_format.line_spacing=1;p.paragraph_format.first_line_indent=Cm(0);p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(2)
    for run in p.runs:run.font.name='Times New Roman';run.font.size=Pt(12)
# Foreign-term italics without altering prose or mathematical markup.
terms=['Deep Learning','Ensemble Learning','Machine Learning','deep learning','ensemble learning','machine learning','overfitting','forecast origin','final test','pre-test','holdout','RandomSearch','random search','grid search','hyperparameter','feature engineering','Feature Engineering','weak learners','strong learner','Bagging','Boosting','bagging','boosting','forget gate','input gate','output gate','reset gate','update gate','cell state','vanishing gradient','outlier','time series','point-in-time','Persistence','persistence','REFERENCE BASELINE','reference baseline','TimeSeriesSplit','encoder–decoder']
pattern=re.compile('('+'|'.join(re.escape(t) for t in sorted(terms,key=len,reverse=True))+')',re.I)
for p in d.paragraphs:
 if p._p in B[:185] or p._p in [x[1] for x in bib] or p._p is B[577]:continue
 for run in list(p.runs):
  if len(run._r)!=len(xp(run._r,'./w:rPr|./w:t')):continue
  text=run.text
  if not pattern.search(text):continue
  for part in pattern.split(text):
   if not part:continue
   nr=deepcopy(run._r)
   for node in list(nr):
    if node.tag==qn('w:t'):nr.remove(node)
   node=OxmlElement('w:t');node.set(qn('xml:space'),'preserve');node.text=part;nr.append(node)
   if pattern.fullmatch(part):
    rp=nr.find(qn('w:rPr'))
    if rp is None:rp=OxmlElement('w:rPr');nr.insert(0,rp)
    italic=OxmlElement('w:i');rp.append(italic)
   run._r.addprevious(nr)
  remove(run._r)
# Decimal comma for displayed numerical evidence, no rounding; source code/URLs/version identifiers untouched.
for el in d.element.body:
 if el in [x[1] for x in bib] or el is B[577]:continue
 for n in xp(el,'.//w:t'):
  s=n.text or ''
  if 'http' in s:continue
  s=re.sub(r'(?<![\w.])(-?\d+)\.(\d{4,})(?![\w.])',r'\1,\2',s)
  s=re.sub(r'(?<![\w.])(0)\.(\d+)(?![\w.])',r'\1,\2',s)
  if el is B[456]:s=s.replace('4.0','4,0').replace('10.0','10,0')
  n.text=s
# Section boundaries: front Roman; each chapter resets Arabic; appendix has no page numbers.
for i,ch in [(185,'I'),(226,'II'),(412,'III'),(453,'IV'),(512,'V')]:
 p=para(B[i]);text=p.text;parts=text.split(' ',2);p.text=parts[0]+' '+parts[1]+'\n'+parts[2];p.paragraph_format.page_break_before=False
# Remove redundant blank paragraph pagebreaks; preserve blanks as intentional cover/signature spacing.
for p in d.paragraphs:
 if not p.text.strip() and not xp(p._p,'.//w:drawing|.//w:fldChar'):
  for node in xp(p._p,'.//w:br[@w:type="page"]'):remove(node)
# Apply explicit front/title new-page boundaries.
for i in [18,32,67,79,88,97,156,169,523,570,571,573,575]:
 if B[i].getparent() is not None:para(B[i]).paragraph_format.page_break_before=True
para(appendix_list).paragraph_format.page_break_before=True
# End previous section immediately before the new chapter/appended region.
final_sp=d.element.body.find(qn('w:sectPr'));base=deepcopy(final_sp)
for ref in list(base):
 if ref.tag in [qn('w:headerReference'),qn('w:footerReference'),qn('w:pgNumType')]:base.remove(ref)
boundaries=[B[i] for i in [185,226,412,453,512,570]]
for boundary in boundaries:
 prev=boundary.getprevious()
 if prev is None or prev.tag!=qn('w:p'):
  prev=newp();boundary.addprevious(prev)
 pr=para(prev)._p.get_or_add_pPr();sp=deepcopy(base);pr.append(sp)
 type_=sp.find(qn('w:type'))
 if type_ is None:type_=OxmlElement('w:type');sp.append(type_)
 type_.set(qn('w:val'),'nextPage')
# All sections now available in sequence.
for si,sec in enumerate(d.sections):
 sec.page_width=Cm(21);sec.page_height=Cm(29.7);sec.top_margin=Cm(4);sec.left_margin=Cm(4);sec.bottom_margin=Cm(3);sec.right_margin=Cm(3);sec.header_distance=Cm(1.5);sec.footer_distance=Cm(1.5)
 sec.different_first_page_header_footer=1<=si<=5
 for part in [sec.header,sec.footer,sec.first_page_header,sec.first_page_footer]:part.is_linked_to_previous=False
 pg=sec._sectPr.find(qn('w:pgNumType'))
 if pg is None:pg=OxmlElement('w:pgNumType');sec._sectPr.append(pg)
 pg.set(qn('w:start'),'1');pg.set(qn('w:fmt'),'lowerRoman' if si==0 else 'decimal')
 for part in [sec.header,sec.footer,sec.first_page_header,sec.first_page_footer]:
  for p in part.paragraphs:p.clear()
 def pagefield(part,prefix,alignment):
  p=part.paragraphs[0];p.alignment=alignment;p.add_run(prefix);p._p.extend(list(fieldp(' PAGE '))[1:]);p.paragraph_format.line_spacing=1
  for run in p.runs:run.font.name='Times New Roman';run.font.size=Pt(12)
 if si==0:
  sec.different_first_page_header_footer=True;pg.set(qn('w:start'),'0');pagefield(sec.footer,'',WD_ALIGN_PARAGRAPH.CENTER)
 elif si<=5:
  prefix=['','I','II','III','IV','V'][si]+'-';pagefield(sec.header,prefix,WD_ALIGN_PARAGRAPH.RIGHT);pagefield(sec.first_page_footer,prefix,WD_ALIGN_PARAGRAPH.CENTER)
# Appendix heading itself and first appendix share one page; later appendices each new page, no numbering.
para(B[570]).paragraph_format.page_break_before=False;para(B[571]).paragraph_format.page_break_before=False
# Equation labels stay with equations; prevent orphan headings.
for p in d.paragraphs:
 if re.fullmatch(r'\(?2\.\d+\)?',p.text.strip()):p.paragraph_format.keep_with_next=True
settings=d.settings.element;update=settings.find(qn('w:updateFields'))
if update is None:update=OxmlElement('w:updateFields');settings.append(update)
update.set(qn('w:val'),'false')
d.save(path)
(R/'logs/phase6_manuscript_changes.json').write_text(json.dumps({'changes':changes,'reference_actions':actions,'abstract_word_counts':{'id':len(indo.split()),'en':len(eng.split())},'keywords_each':5,'sections':len(d.sections),'decimal_presentation':'comma, exact precision retained; immutable figures/code unchanged'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'working_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'changes':len(changes),'bibliography':len(bib),'sections':len(d.sections),'abstract_words':[len(indo.split()),len(eng.split())]},indent=2))
