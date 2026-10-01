"""Phase 5: synchronize v5-derived manuscript from immutable evidence; never execute models."""
from pathlib import Path
import csv, json, hashlib, re
from copy import deepcopy
from docx import Document
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
R=Path('E:/Thesis'); OUT=R/'working/SKRIPSI_MASTER_WORKING.docx'
source=R/'SKRIPSI_FINAL_v5.docx'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='163e7da203c54848c45ebded507c2239fddb85eea04f68ebd053a45d0fc6f708'
doc=Document(source); body=doc.element.body; old=list(body)
hp=json.loads((R/'results/hyperparameters_final.json').read_text()); manifest=json.loads((R/'results/run_manifest.json').read_text())
metrics=list(csv.DictReader((R/'results/metrics_final.csv').open())); baseline=list(csv.DictReader((R/'results/baseline_metrics.csv').open()))[0]
MODELS=['LSTM','GRU','XGBoost','Random Forest']; KEYS=['RMSE','MAE','MAPE','R2','DA']; print(metrics[0].keys())
def val(row,k):
 aliases={'DA':'Directional_Accuracy'}
 if k in row:return row[k]
 if aliases.get(k) in row:return row[aliases[k]]
 return row[next(x for x in row if x.lower().replace('_','').replace(' ','') in ['directionalaccuracy','da'])]
def rowname(row):return row.get('Model',row.get('model'))
by={rowname(x):x for x in metrics}
def field(p,instruction,cached=''):
 for tag,text in [('begin',None),('instr',instruction),('separate',None),('text',cached),('end',None)]:
  run=p.add_run()
  if tag=='instr':el=OxmlElement('w:instrText');el.set(qn('xml:space'),'preserve');el.text=' '+text+' '
  elif tag=='text':el=OxmlElement('w:t');el.text=text
  else:el=OxmlElement('w:fldChar');el.set(qn('w:fldCharType'),tag)
  run._r.append(el)
 return p
created=[]
def p(text='',style='Normal',size=None):
 x=doc.add_paragraph(text,style);created.append(x._p)
 x.paragraph_format.widow_control=True
 if size:
  for run in x.runs:run.font.size=Pt(size)
 return x
def h(text,level=2):
 x=p(text,'Heading '+str(level));x.paragraph_format.keep_with_next=True
 if level==1:x.paragraph_format.page_break_before=True
 return x
def cap(kind,chapter,num,title):
 x=p('', 'Caption');x.paragraph_format.keep_with_next=(kind=='Tabel')
 x.add_run(f'{kind} {chapter}.');field(x,f'SEQ {kind} \\r {num} \\* ARABIC',str(num));x.add_run(' '+title)
 x.alignment=WD_ALIGN_PARAGRAPH.CENTER if kind=='Gambar' else WD_ALIGN_PARAGRAPH.LEFT
 return x
WIDTH=doc.sections[0].page_width-doc.sections[0].left_margin-doc.sections[0].right_margin

def table(headers,rows,widths=None,fontsize=10):
 t=doc.add_table(rows=1, cols=len(headers)); created.append(t._tbl);t.autofit=False
 widths=widths or [1/len(headers)]*len(headers)
 for c,w in zip(t.columns,widths):c.width=int(WIDTH*w)
 for row,values in [(t.rows[0],headers)]+[(t.add_row(),v) for v in rows]:
  for c,text,w in zip(row.cells,values,widths):
   c.width=int(WIDTH*w);c.text=str(text)
   for para in c.paragraphs:
    para.paragraph_format.line_spacing=1.0;para.paragraph_format.space_after=Pt(4);para.paragraph_format.space_before=Pt(4)
    para.paragraph_format.keep_with_next=False
    for run in para.runs:run.font.name='Times New Roman';run.font.size=Pt(fontsize)
  pr=row._tr.get_or_add_trPr();pr.append(OxmlElement('w:cantSplit'))
 for c in t.rows[0].cells:
  sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'E8E8E8');c._tc.get_or_add_tcPr().append(sh)
  for run in c.paragraphs[0].runs:run.bold=True
 t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
 borders=OxmlElement('w:tblBorders')
 for side in ['top','left','bottom','right','insideH','insideV']:
  el=OxmlElement('w:'+side);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'4');el.set(qn('w:color'),'B5B5B5');borders.append(el)
 t._tbl.tblPr.append(borders)
 return t

def replace_block(start,end,els):
 anchor=old[end]
 for e in els:anchor.addprevious(e)
 for e in old[start:end]:
  if e.getparent() is body:body.remove(e)

def revise(i,text,style=None):
 from docx.text.paragraph import Paragraph
 x=Paragraph(old[i],doc);x.text=text
 if style:x.style=style
 return x

# Abstracts: exact CSV strings, same order and target as final comparison.
created=[]
h('ABSTRAK',1)
p('Penelitian ini membandingkan LSTM, GRU, XGBoost, dan Random Forest untuk memprediksi harga penutupan harian NVIDIA Corporation (NVDA) satu hari perdagangan ke depan, Close_(t+1), setelah hari t ditutup. Setiap model menggunakan informasi yang sama: jendela 60 hari perdagangan dengan 25 fitur. Dari 6442 baris mentah tahun 1999–2024, periode penelitian 2015-01-02 sampai 2024-08-28 memuat 2430 baris; rekayasa fitur menghasilkan 2380 baris dan 2321 sampel kanonis. Pembagian sampel kronologis menghasilkan 1856 sampel pre-test dan 465 sampel final test bertanggal target 2022-10-21 sampai 2024-08-28. Seleksi jaringan menggunakan 1670 sampel pelatihan dan 186 sampel validasi internal; seleksi model pohon menggunakan TimeSeriesSplit(5) hanya pada pre-test. Final test tidak digunakan untuk pemilihan hiperparameter atau penghentian dini.')
p('Evaluasi memakai RMSE, MAE, MAPE (%), R2, dan Directional Accuracy (DA, %) dengan nilai aktual serta tanggal target yang sama. Berikut nilai lengkap dari hasil beku, dengan urutan RMSE; MAE; MAPE; R2; DA:')
for name in MODELS:p(name+': '+'; '.join(val(by[name],k) for k in KEYS)+'.',size=10)
p('GRU memperoleh galat level harga agregat terendah dan R2 tertinggi di antara empat model utama pada periode uji ini. Random Forest memiliki DA tertinggi, sehingga keunggulan level harga dan arah perlu dibedakan. Persistence (REFERENCE BASELINE), yang memprediksi Close_(t+1) = Close_t, memiliki metrik level lebih baik daripada keempat model; RMSE-nya '+val(baseline,'RMSE')+' dan DA-nya '+val(baseline,'DA')+'%. Hasil ini bersifat deskriptif, tidak membuktikan superioritas universal, sebab-akibat arsitektur, atau manfaat investasi. Keterbatasan meliputi satu saham, satu periode, satu horizon H+1, satu seed utama, paparan hasil legacy, dan ketiadaan uji konfirmatori formal.')
p('Kata kunci: NVDA; H+1; LSTM; GRU; XGBoost; Random Forest; evaluasi kronologis.')
h('ABSTRACT',1)
p('This study compares LSTM, GRU, XGBoost, and Random Forest for NVIDIA Corporation (NVDA) daily closing-price forecasting one trading day ahead, Close_(t+1), after trading day t has closed. All four models use the same 60-trading-day window and 25 features. The raw dataset contains 6442 rows spanning 1999–2024; the research period, 2015-01-02 through 2024-08-28, contains 2430 rows. Feature engineering leaves 2380 rows and yields 2321 canonical samples. A chronological sample split assigns 1856 samples to the pre-test region and 465 to the final test, whose target dates span 2022-10-21 through 2024-08-28. Neural model selection uses 1670 training and 186 internal validation samples; tree selection uses TimeSeriesSplit(5) within the pre-test region. The final test is excluded from hyperparameter selection and early stopping.')
p('Evaluation uses RMSE, MAE, MAPE (%), R2, and Directional Accuracy (DA, %) on identical actual values and target dates. Exact frozen results are listed in the order RMSE; MAE; MAPE; R2; DA:')
for name in MODELS:p(name+': '+'; '.join(val(by[name],k) for k in KEYS)+'.',size=10)
p('GRU achieves the lowest aggregate level-price errors and highest R2 among the four primary models on this held-out period. Random Forest leads DA, showing that level-price accuracy and directional accuracy answer different questions. Persistence (REFERENCE BASELINE), predicting Close_(t+1) = Close_t, outperforms all four models on level metrics; its RMSE is '+val(baseline,'RMSE')+' and DA is '+val(baseline,'DA')+'%. These findings are descriptive and do not establish universal superiority, architecture-family causality, or investment utility. Limitations include one equity, one historical period, one H+1 horizon, one main seed, legacy exposure, and no formal confirmatory significance test.')
p('Keywords: NVDA; H+1; LSTM; GRU; XGBoost; Random Forest; chronological evaluation.')
replace_block(77,101,created)

# Surgical changes to research questions, scope and audited theoretical overclaims.
rev={112:'Harga saham berubah dari waktu ke waktu sehingga evaluasi prediksi perlu mempertahankan urutan perdagangan. NVDA digunakan sebagai objek studi kasus historis; penelitian ini tidak mengisolasi penyebab ekonomi perubahan harganya.',113:'Akurasi peramalan dapat dinilai sebagai masalah prediksi. Namun, galat prediksi yang rendah tidak otomatis menunjukkan keuntungan transaksi atau kelayakan suatu sistem keputusan investasi; biaya, risiko, dan aturan perdagangan tidak diuji dalam penelitian ini.',114:'Oktaviani dkk. (2025) dibahas sebagai penelitian terdahulu mengenai peramalan deret waktu. Relevansi metodologisnya tidak digunakan sebagai bukti bahwa model tertentu pasti unggul pada NVDA; validasi bibliografi lengkap masih menjadi pekerjaan lanjutan.',115:'Muncharaz (2020) dibahas sebagai salah satu referensi aplikasi pembelajaran mesin pada saham. Persentase akurasi dari konteks penelitian lain tidak menjadi angka pembanding eksperimen ini karena target, periode, dan evaluasinya berbeda serta klaim persentase tersebut belum terverifikasi dalam audit referensi.',116:'Random Forest dipilih sebagai representasi ensemble berbasis bagging. Hasil pada konteks atau dataset lain tidak menjamin hasil pada data dan horizon yang digunakan dalam penelitian ini.',117:'XGBoost dipilih sebagai representasi ensemble berbasis boosting. Penelitian terdahulu digunakan sebagai konteks pemilihan metode, bukan sebagai bukti dominasi umum atau hasil eksperimen NVDA ini.',118:'Penelitian ini mengisi kebutuhan perbandingan yang jelas target dan informasi masukannya pada satu studi kasus NVDA. Tanpa tinjauan sistematis lengkap, penelitian ini tidak mengklaim bahwa belum pernah ada penelitian serupa. Judul penelitian tetap “Perbandingan Algoritma Deep Learning dan Ensemble Learning untuk Prediksi Harga Saham NVIDIA Corporation: Studi Komparatif LSTM, GRU, XGBoost, dan Random Forest”.',121:'Bagaimana menerapkan LSTM, GRU, XGBoost, dan Random Forest untuk memprediksi Close_(t+1) NVDA satu hari perdagangan ke depan menggunakan informasi yang tersedia sampai setelah penutupan hari t?',122:'Bagaimana perbandingan deskriptif RMSE, MAE, MAPE, R2, dan Directional Accuracy keempat model pada 465 tanggal target final test yang sama?',123:'Model manakah yang memperoleh galat level harga terendah dan model manakah yang memperoleh Directional Accuracy tertinggi pada periode uji, serta bagaimana hasil level harga dibandingkan dengan persistence sebagai REFERENCE BASELINE?',126:'Membangun perbandingan empat model dengan target Close_(t+1), horizon H+1, dan jendela fitur 60 hari yang sama serta seleksi model hanya di wilayah pre-test.',127:'Mendeskripsikan hasil tiap metrik pada final holdout kronologis dan membandingkan level harga dengan persistence tanpa menyimpulkan superioritas universal atau manfaat investasi.',134:'Data mentah berjumlah 6442 baris (1999-01-22 sampai 2024-08-28). Periode penelitian adalah 2015-01-02 sampai 2024-08-28 dengan 2430 baris; setelah rekayasa fitur tersedia 2380 baris dan 2321 sampel. Dataset lokal berasal dari NVidia_stock_history.csv; verifikasi semantik penyesuaian vendor secara menyeluruh belum dilakukan.',135:'Masukan adalah 25 fitur kanonis yang dirinci pada Bab III, termasuk Close_t yang sah karena prakiraan dibuat setelah hari t ditutup. Jendela memuat baris t-59 sampai t; target Close_(t+1) berasal dari baris perdagangan berikutnya dan berada di luar jendela. Target_Diff hanya diagnostik, bukan target utama.',137:'Metrik utama adalah RMSE, MAE, MAPE, dan R2; metrik sekunder adalah Directional Accuracy yang membandingkan arah perubahan terhadap Close_t. Persistence merupakan REFERENCE BASELINE, bukan algoritma kelima dalam judul.',146:'1.7 Dugaan Penelitian dan Batas Inferensi',147:'Dugaan penelitian berikut digunakan sebagai orientasi perbandingan deskriptif, bukan hipotesis konfirmatori yang diuji dengan statistik inferensial.',148:'Dugaan kerja: perbedaan representasi dan bias induktif LSTM, GRU, XGBoost, dan Random Forest dapat disertai perbedaan galat pada evaluasi H+1 NVDA yang sama.',149:'Dugaan tersebut dievaluasi melalui metrik final holdout, dengan memisahkan kinerja level harga dari ketepatan arah. Tidak ada keputusan penerimaan H1 atau penolakan H0 karena penelitian ini tidak memiliki uji konfirmatori formal yang ditetapkan sebelumnya.',150:'Kebutuhan fakultas untuk mempertahankan format hipotesis H0/H1 perlu ditinjau bersama pembimbing. Apa pun formatnya, kesimpulan penelitian tetap deskriptif dan tidak menyatakan bukti inferensial.',331:'R2 negatif menunjukkan jumlah kuadrat galat lebih besar daripada pembanding konstan rata-rata nilai aktual pada periode evaluasi. Rata-rata aktual final test tersebut merupakan pembanding matematis dalam definisi R2, bukan prakiraan operasional yang tersedia pada origin. Persistence Close_t digunakan terpisah sebagai acuan H+1 yang sah.',335:'GRU merupakan alternatif recurrent dengan mekanisme gerbang yang berbeda dari LSTM. Kinerja relatifnya pada NVDA ditentukan secara deskriptif dari hasil beku, bukan diasumsikan dari teori atau studi lain.',336:'XGBoost merupakan ensemble boosting yang memproses kolom fitur tabular. Dalam penelitian ini setiap posisi lag tetap diwakili kolom tersendiri; hasil aktual tidak menjamin superioritas ataupun kegagalan universal.',350:'Kerangka penelitian dimulai dari pengurutan tanggal, penyaringan periode, rekayasa fitur berbasis informasi yang tersedia sampai t, dan pembentukan sampel H+1. Sampel kanonis dibagi kronologis sebelum seleksi model. LSTM/GRU menerima tensor 60×25 dengan scaler yang dipasang hanya pada pelatihan yang relevan; XGBoost/Random Forest menerima jendela yang sama dalam bentuk 1500 kolom tanpa scaling. Pemilihan konfigurasi dilakukan di pre-test, kemudian hasil final test dibandingkan dengan persistence. Alur rinci dan jumlah sampel dijelaskan pada Bab III.'}
rev.update({334:'LSTM dipilih sebagai model recurrent yang menggunakan memory cell dan gerbang untuk pemrosesan urutan. Teori dan penelitian finansial terkait memberi konteks pemilihan, tetapi bukan bukti bahwa LSTM akan unggul pada eksperimen NVDA ini.',337:'Random Forest dipilih sebagai ensemble bagging untuk dibandingkan dengan boosting XGBoost. Mekanisme penggabungan pohon tidak menjamin bebas overfitting; kinerja dalam penelitian ini ditentukan oleh hasil holdout yang tercatat.',341:'Oktaviani dkk. (2025), sebagaimana tercantum dalam daftar referensi yang diwarisi, digunakan sebagai konteks penelitian peramalan NVDA. Identitas, isi, dan cakupan pembanding sumber ini masih memerlukan verifikasi bibliografi primer; naskah tidak menggunakan hasilnya sebagai bukti kuantitatif eksperimen ini.',342:'Muncharaz (2020) dicantumkan dalam konteks perbandingan model deret waktu klasik dan LSTM. Klaim pengurangan galat 85 persen pada versi lama dihilangkan karena belum terverifikasi dan tidak dapat dipindahkan ke target serta periode penelitian ini.',343:'Liu, He, dan Chen (2024) dicantumkan sebagai referensi aplikasi XGBoost. Klaim peningkatan generalisasi atau pengurangan overfitting pada penelitian ini tidak diturunkan dari sumber tersebut; verifikasi isi sumber masih diperlukan.',344:'He dkk. (2018) dicantumkan sebagai konteks penggunaan Random Forest. Klaim ketangguhan umum atau superioritas atas regresi tidak digunakan untuk menyimpulkan hasil NVDA; rincian sumber perlu diverifikasi pada audit bibliografi lanjutan.'})
for i,text in rev.items():revise(i,text,'Heading 2' if i==146 else None)
# Literature table is an inherited bibliography map, not a verified performance comparison.
from docx.table import Table
lit=Table(old[347],doc)
for row in lit.rows[1:5]:
 row.cells[-1].text='Konteks referensi diwarisi; identitas/isi sumber perlu verifikasi primer. Tidak dipakai sebagai bukti hasil NVDA.'
lit.rows[-1].cells[3].text='LSTM, GRU, XGBoost, Random Forest'
lit.rows[-1].cells[-1].text='H+1 Close_(t+1), jendela identik 60×25, final holdout kronologis; persistence sebagai reference baseline.'
revise(109,'BAB I PENDAHULUAN','Heading 1').paragraph_format.page_break_before=True
revise(164,'BAB II TINJAUAN PUSTAKA','Heading 1').paragraph_format.page_break_before=True
revise(332,'2.1.11 Dasar Pemilihan Algoritma','Heading 3')
for i in [110,165,351,352]+list(range(151,164)):
 if old[i].getparent() is body:body.remove(old[i])
for e in list(body):
 if e.tag==qn('w:p') and not ''.join(x.text or '' for x in e.iter(qn('w:t'))).strip() and not list(e.iter(qn('w:drawing'))):
  ps=e.find(qn('w:pPr'))
  if ps is not None:
   st=ps.find(qn('w:pStyle'))
   if st is not None and st.get(qn('w:val'),'').startswith('Heading'):ps.remove(st)
# Rebuild only obsolete methods/results/conclusions, keeping bibliography and valid theory.
created=[]
h('BAB III METODOLOGI PENELITIAN',1)
h('3.1 Desain, Objek, dan Kontrak Peramalan')
p('Penelitian merupakan studi komparatif deskriptif pada data harian NVIDIA Corporation (NVDA). Origin prakiraan adalah setelah hari perdagangan t ditutup, sehingga Open, High, Low, Close, dan Volume hari t telah tersedia. Target utama semua model adalah Target_Close = Close.shift(-1), yaitu Close_(t+1) dari baris perdagangan berikutnya. Horizon H+1 berarti satu hari perdagangan, bukan selalu satu hari kalender. Target_Diff = Target_Close − Close hanya merupakan DIAGNOSTIC / NOT USED AS PRIMARY COMPARISON TARGET.')
p('Model utama adalah LSTM, GRU, XGBoost, dan Random Forest. Persistence digunakan sebagai REFERENCE BASELINE dan tidak mengubah empat algoritma pada judul. Seluruh hasil berasal dari satu eksekusi beku dengan SEED = 42; tidak ada pemilihan ulang setelah pemeriksaan metrik final test.')
h('3.2 Sumber Data dan Tahapan Pembentukan Sampel')
p('Sumber operasional adalah berkas lokal NVidia_stock_history.csv yang diarsipkan bersama hash SHA-256. Tautan Kaggle yang dicantumkan pada sumber naskah merupakan keterangan asal, bukan bukti bahwa seluruh semantik penyesuaian vendor telah diperiksa. Tanggal diurutkan secara kronologis dan periode penelitian disaring sebelum rekayasa fitur. Urutan baris mempertahankan hari perdagangan yang tersedia; tidak ada imputasi hari libur menjadi hari perdagangan baru.')
cap('Tabel',3,1,'Jumlah baris dan sampel pada pipeline kanonis')
table(['Tahap','Jumlah','Cakupan / fungsi'],[
['Mentah','6442','1999-01-22 sampai 2024-08-28'],['Periode penelitian','2430','2015-01-02 sampai 2024-08-28'],['Setelah rekayasa fitur','2380','Baris lengkap untuk fitur dan target berikutnya'],['Sampel kanonis','2321','Jendela 60 baris; 2380 − 60 + 1'],['Pre-test','1856','80% pertama (pembulatan ke bawah)'],['Final test','465','Sisa sampel kronologis'],['Pelatihan internal DL','1670','Awal wilayah pre-test'],['Validasi internal DL','186','Akhir wilayah pre-test']], [.27,.13,.60])
p('Angka 6442 tidak menyatakan jumlah baris periode 2015–2024. Pengurangan dari 2430 menjadi 2380 terkait kebutuhan riwayat indikator, lag, dan target berikutnya; jumlah di atas ditelusuri ke run_manifest.json dan audit data Phase 4. Pembagian dilakukan pada sampel yang telah lengkap, bukan dengan membangun definisi target terpisah untuk keluarga algoritma.')
h('3.3 Rekayasa Fitur dan Informasi yang Tersedia')
p('FEATURE_COLS memiliki tepat 25 kolom dalam urutan berikut. Indikator rolling/lag memakai hari saat ini dan masa lalu; tidak ada fitur yang mengambil baris masa depan. Sebuah baris fitur dapat merangkum riwayat mentah sebelum t-59, misalnya MA50, sehingga jendela tensor 60 baris tidak berarti seluruh riwayat mentah indikator dibatasi tepat 60 hari. Keempat model tetap memperoleh informasi kanonis yang sama.')
features=manifest['feature_columns']
desc=['Harga pembukaan hari terkait','Harga tertinggi hari terkait','Harga terendah hari terkait','Harga penutupan; Close_t sah pada origin','Volume yang tercatat dalam sumber','Rata-rata Close 7 hari','Rata-rata Close 20 hari','Rata-rata Close 50 hari','RSI 14 hari','MACD (konfigurasi default pustaka ta)','Garis sinyal MACD','Selisih MACD dan garis sinyal','Bollinger upper, rolling 20 hari','Bollinger lower, rolling 20 hari','Lebar Bollinger band','Rata-rata volume 10 hari','Persentase perubahan Close harian','Standar deviasi return rolling 10 hari','High − Low','Close lag 1','Close lag 2','Close lag 3','Close lag 5','Daily_Return lag 1','Daily_Return lag 2']
cap('Tabel',3,2,'Daftar 25 fitur kanonis sesuai urutan FEATURE_COLS')
table(['No.','Fitur','Makna'],[[i+1,f,d] for i,(f,d) in enumerate(zip(features,desc))],[.08,.32,.60])
p('EMA dibahas pada landasan teori dan menjadi bagian operasi MACD, tetapi tidak tercantum sebagai kolom fitur EMA tersendiri dalam FEATURE_COLS. Target_Close, Target_Diff, forecast_origin_dates, dan target_dates bukan tambahan kolom masukan. Tanggal target dibentuk dari tanggal baris perdagangan berikutnya, bukan dari penambahan satu hari kalender.')
h('3.4 Definisi Sampel Kanonis dan Representasi')
p('Untuk origin t, satu sampel terdiri atas fitur hari t-59, …, t (60×25), Close_t, tanggal origin t, Close_(t+1), dan tanggal target t+1. Target berada di luar jendela masukan. Array tanggal, current_close_t, dan target_close_t_plus_1 disimpan sejajar sehingga tiap prakiraan dapat dibandingkan pada tanggal yang sama. Data lengkap harus bebas NaN/Inf dan tanggal target meningkat tanpa irisan train/test.')
cap('Tabel',3,3,'Representasi identik secara informasi, berbeda secara bentuk numerik')
table(['Wilayah','LSTM / GRU (sekuens)','XGBoost / RF (flat)'],[['Semua sampel','(2321, 60, 25)','(2321, 1500)'],['Pre-test','(1856, 60, 25)','(1856, 1500)'],['Final test','(465, 60, 25)','(465, 1500)'],['Pelatihan internal DL','(1670, 60, 25)','Tidak digunakan untuk CV pohon'],['Validasi internal DL','(186, 60, 25)','Tidak digunakan untuk CV pohon']],[.28,.36,.36])
p('LSTM dan GRU menerima tensor tiga dimensi. XGBoost dan Random Forest menerima X_window.reshape(n_samples, 60 × 25) dengan urutan posisi waktu tetap, dari baris tertua ke terbaru. Flattening menghilangkan dimensi sekuens recurrent yang eksplisit, tetapi posisi lag tetap terkode sebagai kolom tabular tersendiri. Operasi ini tidak menghancurkan seluruh informasi kronologis dan tidak menambah informasi bagi suatu keluarga model.')
h('3.5 Pembagian Kronologis dan Isolasi Final Test')
cap('Tabel',3,4,'Tanggal target pembagian sampel')
table(['Wilayah','Sampel','Tanggal target'],[['Pre-test','1856','2015-06-10 sampai 2022-10-20'],['Validasi internal DL','186','2022-01-26 sampai 2022-10-20'],['Final test','465','2022-10-21 sampai 2024-08-28']],[.30,.15,.55])
p('Sebanyak 80% sampel pertama menjadi wilayah pre-test dan 20% sisanya final holdout. Di dalam pre-test, 1670 sampel pertama digunakan untuk pelatihan internal jaringan dan 186 sampel terakhir untuk validasi kronologis. Tidak ada pengacakan keanggotaan final holdout atau validasi. Empat model dan persistence dievaluasi pada 465 tanggal target yang sama dan nilai aktual Close_(t+1) yang identik.')
p('Final test tidak digunakan dalam KerasTuner, validation loss, EarlyStopping, ReduceLROnPlateau, pemilihan epoch, pemilihan arsitektur, atau RandomizedSearchCV. Fit akhir XGBoost memakai n_estimators terpilih dan tidak memiliki final-test eval_set. Prosedur ini mengisolasi seleksi model dalam kode yang diperbaiki, tetapi hasil legacy dan acuan persistence pernah terlihat sebelumnya; evaluasi tidak diklaim sebagai holdout yang sepenuhnya buta.')
p('Jendela masukan antar-sampel dapat saling tumpang tindih. Pada origin di dalam periode test, data yang telah benar-benar diamati sampai hari t sah digunakan. Ini adalah rangkaian prakiraan H+1 bergulir dengan informasi harian tersedia, bukan prakiraan 465 langkah sekaligus dari satu origin. TimeSeriesSplit memakai gap=0; pemisahan kronologis tidak dimaksudkan sebagai klaim bahwa sampel time series saling independen.')
h('3.6 Preprocessing Khusus Model dan Seleksi Jaringan')
p('Pohon menerima jendela mentah tanpa MinMax scaling. Untuk seleksi LSTM/GRU, feature scaler dipasang pada jendela 1670 sampel internal training yang diratakan per baris fitur; target scaler dipasang pada target Close_(t+1) internal training. Validasi hanya ditransformasikan. Setelah hiperparameter dan durasi ditetapkan, scaler baru dipasang pada seluruh 1856 sampel pre-test untuk fit akhir. Test hanya ditransformasikan; nilai hasil transformasi di luar [0,1] dapat terjadi karena clipping tidak digunakan.')
p('Kedua jaringan terdiri atas dua lapisan recurrent, dropout setelah setiap lapisan, Dense ReLU, dan keluaran linear tunggal. Optimizer Adam, loss Huber, metrik MAE, batch_size=64, dan shuffle=False dipakai. KerasTuner RandomSearch menggunakan delapan trial per model, satu eksekusi per trial, objective val_mae, dan maksimum 50 epoch per trial. Callback memantau val_loss: EarlyStopping patience=15 dengan restore_best_weights dan ReduceLROnPlateau factor=0.5, patience=7.')
cap('Tabel',3,5,'Ruang pencarian jaringan, bukan konfigurasi final')
table(['Parameter','Ruang pencarian LSTM dan GRU'],[['units_1','32–256, langkah 32'],['units_2','16–128, langkah 16'],['dropout','0.1–0.5, langkah 0.1'],['dense_units','16–64, langkah 16'],['learning_rate','Kontinu logaritmik 0.0001–0.01']],[.30,.70])
p('Setelah konfigurasi dipilih, model seleksi baru digunakan untuk menentukan durasi melalui minimum val_loss dalam pelatihan maksimum 200 epoch. Riwayat yang tersimpan memuat 48 epoch LSTM dan 20 epoch GRU; epoch terpilih adalah 33 dan 5. Ini berbeda dari objective val_mae pada pencarian hiperparameter. Fit akhir memakai jaringan baru dengan durasi tetap tersebut pada seluruh pre-test, tanpa validasi final test dan tanpa callback penghentian dini final test.')
h('3.7 Seleksi Model Pohon')
p('XGBoost dan Random Forest menggunakan RandomizedSearchCV pada X_train_flat dan target Close_(t+1) pre-test. TimeSeriesSplit(n_splits=5, gap=0) mempertahankan urutan waktu; scoring adalah neg_root_mean_squared_error. Pencarian XGBoost memiliki 25 kandidat dan Random Forest 20 kandidat. Anggaran delapan trial jaringan, 25 kandidat XGBoost, dan 20 kandidat RF tidak setara; eksperimen ini tidak mengisolasi efek keluarga arsitektur dari pengaruh anggaran pencarian.')
cap('Tabel',3,6,'Ruang pencarian model pohon, bukan konfigurasi final')
table(['Model / parameter','Ruang pencarian'],[['XGB n_estimators','[100, 200, 300, 500]'],['XGB learning_rate','[0.01, 0.03, 0.05, 0.1]'],['XGB max_depth','[3, 4, 5, 6, 7]'],['XGB subsample','[0.7, 0.8, 0.9, 1.0]'],['XGB colsample_bytree','[0.6, 0.7, 0.8, 0.9]'],['XGB min_child_weight','[1, 3, 5]'],['XGB gamma','[0, 0.1, 0.2]'],['RF n_estimators','[100, 200, 300]'],['RF max_depth','[None, 5, 10, 15, 20]'],['RF min_samples_split','randint(2, 15): bilangan bulat 2–14'],['RF min_samples_leaf','randint(1, 8): bilangan bulat 1–7'],['RF max_features','[sqrt, log2, 0.5, 0.7]']],[.40,.60])
p('Fit akhir XGBoost menggunakan objective reg:squarederror dan tree_method=hist tanpa eval_set. RF memakai bootstrap dengan oob_score=True; OOB merupakan diagnostik bootstrap, bukan kriteria seleksi kronologis. Keduanya memakai n_jobs=-1 dan random_state=42. Parameter terpilih lengkap dilaporkan pada Bab IV.')
h('3.8 Evaluasi, Persistence, dan Reproduksibilitas')
p('Dengan y_i = Close_(t+1), p_i = Predicted_Close_(t+1), c_i = Close_t, dan n = 465: RMSE = sqrt((1/n) Σ(p_i − y_i)^2); MAE = (1/n) Σ|p_i − y_i|; MAPE = (100/n) Σ|(p_i − y_i)/y_i|; R2 = 1 − Σ(p_i − y_i)^2/Σ(y_i − mean(y))^2. Harga aktual pada himpunan uji tidak nol. RMSE/MAE menggunakan skala Close sumber, MAPE dan DA dilaporkan dalam persen, dan R2 tidak berdimensi.')
p('Directional Accuracy = (100/n) Σ I[sign(y_i − c_i) = sign(p_i − c_i)]. Nilai sign adalah −1, 0, atau +1 dan equality memasukkan kasus tidak berubah. Arah tidak dihitung dari selisih antarprediksi bertetangga. Persistence memprediksi p_i = c_i pada tanggal yang sama, sehingga arahnya selalu nol. Nilai DA baseline yang rendah tidak bertentangan dengan galat level harga yang rendah.')
p('SEED = 42 diterapkan pada random Python, NumPy, TensorFlow/Keras, KerasTuner, XGBoost, Random Forest, dan pencarian acak yang mendukung seed. Reproduksibilitas bersifat best-effort, bukan jaminan bitwise lintas perangkat. Eksekusi beku menggunakan Colab Tesla T4 dengan versi antara lain NumPy 2.1.3, pandas 2.2.3, scikit-learn 1.6.1, TensorFlow 2.20.0, Keras 3.13.2, KerasTuner 1.4.8, XGBoost 3.4.1, dan ta 0.11.0; rincian lengkap tersimpan dalam environment.json dan run_manifest.json.')
p('Prediksi per tanggal, metrik, hiperparameter, riwayat seleksi, dan hash artefak dibekukan sebelum pembahasan. Analisis Bab IV bersumber dari predictions_final.csv, metrics_final.csv, baseline_metrics.csv, hyperparameters_final.json, dan audit results/phase4. Tidak ada pelatihan atau optimasi baru untuk sinkronisasi naskah.')
h('BAB IV HASIL DAN PEMBAHASAN',1)
h('4.1 Audit Data, Cakupan Uji, dan Skala Harga')
p('Final test berisi 465 target dari 2022-10-21 sampai 2024-08-28. Jumlah, target, dan tanggal identik untuk LSTM, GRU, XGBoost, Random Forest, serta persistence. Pemeriksaan Phase 4 mencocokkan ulang metrik dari prediksi beku, memeriksa keselarasan tanggal dan nilai Close_t, serta memeriksa bahwa hasil tidak berubah. Pembahasan berikut tidak menggunakan angka keluaran legacy.')
p('Dalam periode penelitian, Close minimum adalah 0.4594532549381256 (2015-01-07), Close maksimum 135.5800018310547 (2024-06-18), dan High maksimum 140.75999450683594. Angka ini menggunakan skala harga dalam berkas sumber; Interpretasi harga dibatasi pada skala seri yang dievaluasi. Observasi Stock Splits mencatat 4.0 pada 2021-07-20 dan 10.0 pada 2024-06-10. FAQ resmi NVIDIA mengonfirmasi pemecahan 4:1 dan 10:1 serta awal perdagangan yang disesuaikan pada tanggal tersebut.')
p('Seri harga di sekitar tanggal split tidak mengalami penurunan mekanis sebesar pembagi 4 atau 10 dan konsisten dengan representasi historis yang telah disesuaikan terhadap split. Konsistensi tersebut bukan sertifikasi semantik penyesuaian vendor. Detail penyesuaian dividen, volume, mata uang, serta ketersediaan point-in-time belum diverifikasi secara menyeluruh. Sumber pemeriksaan peristiwa adalah FAQ Stock Split NVIDIA 2021 dan FAQ NVIDIA 2024; tautan dan temuan audit dicatat pada arsip bukti penelitian.')
h('4.2 Konfigurasi Final yang Terpilih')
p('Tabel 4.1 dan 4.2 menyatakan konfigurasi yang benar-benar dipilih pada wilayah pre-test, berbeda dari ruang pencarian pada Tabel 3.5 dan 3.6. Semua angka disalin dari hyperparameters_final.json; panjang desimal dropout LSTM dipertahankan sesuai representasi floating-point artefak.')
cap('Tabel',4,1,'Hiperparameter final LSTM dan GRU serta epoch terpilih')
table(['Parameter','LSTM','GRU'],[[k,str(hp['models']['LSTM']['parameters'][k]),str(hp['models']['GRU']['parameters'][k])] for k in ['units_1','units_2','dropout','dense_units','learning_rate']]+[['selected_epoch',hp['models']['LSTM']['selected_epoch'],hp['models']['GRU']['selected_epoch']]],[.30,.35,.35],fontsize=10)
cap('Tabel',4,2,'Hiperparameter final XGBoost dan Random Forest')
table(['Model','Parameter','Nilai'],[[name,k,str(v)] for name in ['XGBoost','Random Forest'] for k,v in hp['models'][name]['parameters'].items()],[.25,.45,.30])
p('Jaringan final dilatih ulang pada 1856 sampel pre-test dengan scaler pre-test, 33 epoch untuk LSTM dan 5 untuk GRU. Pohon dilatih pada 1500 kolom yang berasal dari jendela 60×25 tanpa scaling. Pemilihan parameter, durasi, dan fit akhir selesai sebelum evaluasi empat model pada final test; tidak ada final-test early stopping.')
h('4.3 Perbandingan Empat Model Utama')
p('Tabel 4.3 menyajikan nilai CSV beku tanpa pembulatan tambahan. RMSE, MAE, dan MAPE lebih kecil lebih baik; R2 dan DA lebih besar lebih baik menurut definisinya. Tidak dibuat skor gabungan atau peringkat tunggal yang menyatukan metrik berbeda.')
cap('Tabel',4,3,'Metrik beku empat model utama pada 465 tanggal target yang sama')
table(['Metrik']+MODELS,[[k+(' (%)' if k in ['MAPE','DA'] else '' )]+[val(by[name],k) for name in MODELS] for k in KEYS],[.14,.215,.215,.215,.215],fontsize=8.5)
p('GRU memperoleh RMSE '+val(by['GRU'],'RMSE')+', MAE '+val(by['GRU'],'MAE')+', MAPE '+val(by['GRU'],'MAPE')+'%, dan R2 '+val(by['GRU'],'R2')+', terbaik di antara model utama pada agregat periode ini. Untuk empat metrik level tersebut, urutan deskriptifnya adalah GRU, LSTM, Random Forest, lalu XGBoost. R2 LSTM dan kedua model pohon negatif; hal ini menjelaskan galat relatif terhadap rata-rata aktual pada definisi R2, bukan sebab kegagalan arsitektur.')
p('Random Forest memperoleh DA '+val(by['Random Forest'],'DA')+'%, tertinggi di antara empat model utama, diikuti GRU, XGBoost, dan LSTM. Keunggulan DA RF tidak menjadikan RF terbaik pada galat level harga. Hasil DA juga tidak langsung menunjukkan profitabilitas strategi atau dibandingkan secara inferensial dengan peluang 50%.')
figspec=[('actual_vs_predictions_all_models.png','Harga aktual dan prediksi H+1 empat model; Persistence sebagai REFERENCE BASELINE','Gambar 4.1 memperlihatkan nilai prediksi pada tanggal target yang sama. Rentang prediksi empat model lebih rendah daripada sebagian besar nilai aktual pada bagian akhir uji. Pola ini merupakan observasi, bukan bukti sebab tertentu.'),('rmse_mae_comparison.png','Perbandingan RMSE dan MAE; Persistence sebagai REFERENCE BASELINE','Gambar 4.2 mendukung pemisahan antara perbandingan empat model utama dan acuan persistence. Jarak galat level terhadap acuan harus tetap dilaporkan.'),('mape_comparison.png','Perbandingan MAPE; Persistence sebagai REFERENCE BASELINE','Gambar 4.3 menyajikan galat persentase pada aktual yang sama. Perbedaan dengan RMSE dapat terjadi karena normalisasi oleh level harga aktual.'),('r2_comparison.png','Perbandingan R2; Persistence sebagai REFERENCE BASELINE','Gambar 4.4 menunjukkan bahwa R2 GRU positif kecil, sementara tiga model utama lain negatif; persistence memiliki R2 jauh lebih tinggi pada periode ini.'),('directional_accuracy_comparison.png','Directional Accuracy berbasis Close_t; Persistence sebagai REFERENCE BASELINE','Gambar 4.5 menampilkan metrik arah dengan origin Close_t yang sejajar. DA persistence rendah karena prakiraannya selalu tidak berubah.')]
def figure(filename,num,title,discussion):
 x=p();x.alignment=WD_ALIGN_PARAGRAPH.CENTER;x.paragraph_format.keep_with_next=True
 run=x.add_run();run.add_picture(str(R/'figures/phase4'/filename),width=Inches(5.35))
 cap('Gambar',4,num,title);p(discussion)
for j,(fn,title,discussion) in enumerate(figspec,1):figure(fn,j,title,discussion)
h('4.4 Persistence sebagai Reference Baseline')
p('Persistence tidak merupakan model utama kelima. Pada setiap origin, prediksi Close_(t+1) = Close_t memakai harga terakhir yang telah tersedia. Metrik dihitung oleh fungsi dan pada tanggal yang sama seperti empat model utama.')
cap('Tabel',4,4,'Metrik Persistence — REFERENCE BASELINE')
table(['Metrik','Nilai'],[[k+(' (%)' if k in ['MAPE','DA'] else ''),val(baseline,k)] for k in KEYS],[.30,.70])
p('Persistence memiliki RMSE, MAE, MAPE lebih rendah dan R2 lebih tinggi daripada keempat model utama. Karena perubahan harga H+1 dapat kecil relatif terhadap level harga, prakiraan level yang dekat dengan harga terakhir dapat sangat akurat tanpa menyatakan arah. Actual direction terdiri atas 260 naik, 204 turun, dan satu tidak berubah. Persistence selalu memprediksi perubahan nol sehingga hanya cocok dengan satu tanggal tidak berubah: DA = 100/465 = '+val(baseline,'DA')+'%. Ini bukan kontradiksi antara level harga dan arah, melainkan perbedaan sasaran metrik.')
h('4.5 Bias, Distribusi, dan Galat Terbesar')
p('Galat bertanda didefinisikan p_i − y_i, sehingga nilai negatif berarti underprediction. Rata-rata galat LSTM −25.114885863437447, GRU −22.04321822299752, XGBoost −29.053942914162914, dan Random Forest −28.836539416152515; persistence −0.24299161357264362. Angka berasal dari diagnostic_summary.csv, bukan dari penjelasan kausal.')
figure('absolute_error_distribution.png',6,'Distribusi galat absolut; Persistence sebagai REFERENCE BASELINE','Gambar 4.6 menunjukkan sebaran galat, sehingga rerata agregat tidak menjadi satu-satunya ringkasan. Distribusi empat model utama memuat galat besar pada sebagian tanggal; bentuk sebaran tidak mengidentifikasi penyebab ekonomi atau arsitektur.')
cap('Tabel',4,5,'Galat absolut terbesar dari analisis prediksi beku')
table(['Model','Tanggal target','Galat absolut maksimum'],[['LSTM','2024-07-10','94.1371841430664'],['GRU','2024-06-18','86.19338607788086'],['XGBoost','2024-07-10','105.8577995300293'],['Random Forest','2024-07-10','106.40775369008382'],['Persistence (reference)','2024-07-31','13.289993286132812']],[.32,.25,.43],fontsize=9.5)
figure('error_over_time.png',7,'Galat sepanjang waktu; Persistence sebagai REFERENCE BASELINE','Gambar 4.7 menunjukkan galat lebih besar pada sebagian bagian akhir periode uji. Rentang level harga yang berbeda merupakan penjelasan yang mungkin, tetapi tidak diuji sebagai penyebab. Analisis ini tidak memisahkan pengaruh target, scaling, konfigurasi, arsitektur, dan periode.')
h('4.6 Diagnostik Kalender dengan Cakupan Tidak Setara')
p('Kelompok kalender 2022 hanya memuat 49 tanggal sejak 2022-10-21; 2023 memuat 250 tanggal dan mencakup tahun kalender penuh di dalam test; 2024 hanya memuat 166 tanggal sampai 2024-08-28. Kelompok tersebut memiliki cakupan tidak setara, sehingga tidak diperlakukan sebagai tiga replikasi eksperimen yang setara.')
cap('Tabel',4,6,'Cakupan dan diagnostik RMSE tahun 2024 (parsial)')
table(['Keterangan / model','Jumlah / RMSE'],[['2022 (parsial)','49 tanggal'],['2023 (penuh dalam cakupan uji)','250 tanggal'],['2024 (parsial)','166 tanggal'],['2024 LSTM','60.27601548213545'],['2024 GRU','54.109456641835244'],['2024 XGBoost','70.50178777948194'],['2024 Random Forest','70.48852943784377'],['2024 Persistence (reference)','3.528561732759436']],[.60,.40])
figure('yearly_error_summary.png',8,'Ringkasan galat tahunan dengan 49/250/166 tanggal; Persistence sebagai REFERENCE BASELINE','Gambar 4.8 bersumber dari metrics_by_year.csv. Pohon lebih baik daripada jaringan pada bagian 2022; GRU memiliki RMSE utama terendah pada 2023 dan 2024. Pada 2023, MAPE pohon lebih baik daripada LSTM. Karena itu, keunggulan agregat jaringan tidak sama dengan keunggulan pada setiap subperiode dan setiap metrik.')
p('Pada 2024, DA keempat model utama sama, 43.373493975903614%. Persistence tetap memiliki galat level paling rendah pada setiap kelompok kalender. Tidak ada klaim bahwa pergeseran ini disebabkan oleh rezim pasar, split, atau karakter arsitektur tertentu; perbedaan periode hanya dilaporkan sebagai diagnostik deskriptif.')
h('4.7 Interpretasi dan Batas Klaim')
p('Target pre-test maksimum adalah 33.32164764404297, sedangkan maksimum aktual final test adalah 135.5800018310547; 317 target test berada di atas maksimum pre-test. Maksimum prediksi LSTM 42.82941436767578, GRU 50.020145416259766, XGBoost 30.595848083496094, dan RF 29.95431334177653. Ini konsisten dengan keterbatasan mengikuti level yang lebih tinggi pada eksperimen ini, tetapi tidak membuktikan bahwa flattening, ketidakmampuan extrapolation pohon, atau suatu arsitektur merupakan satu-satunya sebab.')
p('Jaringan secara eksplisit memproses tensor temporal dan pohon memproses kolom lag-position-specific; bias induktif keduanya berbeda. Eksperimen tidak memiliki ablation atau anggaran pencarian setara untuk mengisolasi sebab perbedaan keluarga. Tidak dilakukan uji konfirmatori formal atau koreksi pengujian multipel. Pembahasan mengikuti Path A deskriptif: hasil menjawab performa pada dataset, konfigurasi, dan periode ini saja.')
h('BAB V KESIMPULAN DAN SARAN',1)
h('5.1 Kesimpulan')
p('Pertama, empat algoritma berhasil dibandingkan untuk prakiraan harian NVDA H+1, Close_(t+1), setelah penutupan hari t, dengan jendela fitur identik 60×25 dan 2321 sampel kanonis. Sebanyak 1856 sampel digunakan sebagai wilayah pre-test dan 465 sebagai final holdout bertanggal target 2022-10-21 sampai 2024-08-28. Pohon memakai 1500 kolom hasil flattening jendela yang sama; Target_Diff tidak menjadi target utama.')
p('Kedua, GRU memperoleh RMSE '+val(by['GRU'],'RMSE')+', MAE '+val(by['GRU'],'MAE')+', MAPE '+val(by['GRU'],'MAPE')+'%, dan R2 '+val(by['GRU'],'R2')+', terbaik pada agregat empat model utama. Pernyataan ini terbatas pada periode test dan metrik level harga yang digunakan. Hasil tidak menetapkan superioritas universal deep learning atau membuktikan sebab arsitektur.')
p('Ketiga, Random Forest memiliki DA tertinggi di antara model utama, '+val(by['Random Forest'],'DA')+'%. Ini menjawab pertanyaan arah secara terpisah dari level harga. Persistence sebagai REFERENCE BASELINE memiliki RMSE '+val(baseline,'RMSE')+', MAE '+val(baseline,'MAE')+', MAPE '+val(baseline,'MAPE')+'%, dan R2 '+val(baseline,'R2')+', lebih baik pada level harga daripada empat model, dengan DA '+val(baseline,'DA')+'% karena selalu memprediksi tidak berubah. Tidak ada model yang dinyatakan sebagai sistem investasi yang terbukti menguntungkan.')
p('Keempat, hasil kalender dan galat per tanggal menunjukkan perbedaan kinerja antarbagian periode yang tidak seragam. Kesimpulan tidak menyatakan penerimaan H1, penolakan H0, atau signifikansi inferensial. Format dugaan penelitian dapat ditinjau pembimbing bila fakultas meminta format H0/H1, tanpa mengubah batas bukti deskriptif.')
h('5.2 Keterbatasan')
p('Cakupan dibatasi satu equity NVDA, satu periode historis, satu horizon H+1, fitur teknikal/historis harga, dan satu seed utama. Anggaran pencarian antar-model tidak setara. Jendela time series bertumpang tindih dan kelompok tahun tidak memiliki cakupan sama. Paparan hasil legacy dan persistence menghalangi klaim evaluasi yang sepenuhnya buta. Tidak ada uji konfirmatori formal. Semantik penyesuaian vendor, termasuk dividen/volume dan ketersediaan point-in-time, belum sepenuhnya diverifikasi. Akurasi harga tidak mencakup biaya transaksi, risiko, atau keuntungan perdagangan.')
h('5.3 Saran')
p('Penelitian lanjutan dapat menguji ketahanan pada saham, periode, horizon, atau seed tambahan dengan kontrak serta holdout baru yang ditetapkan sebelum hasil diamati. Anggaran seleksi yang sebanding dan ablation terencana diperlukan bila tujuan berikutnya adalah memisahkan pengaruh representasi, scaling, dan keluarga model. Persistence tetap perlu dipertahankan sebagai acuan sederhana yang sah.')
p('Jika inferensi statistik dibutuhkan, prosedur perbandingan untuk galat time series yang saling bergantung perlu dipraspesifikasi, disertai batas interpretasi dan penanganan banyak perbandingan. Verifikasi vendor serta bibliografi perlu dituntaskan sebelum finalisasi akademik. Rekomendasi ini tidak mengubah eksperimen beku dan tidak menjadi pelatihan tambahan pada fase sinkronisasi naskah.')
replace_block(353,493,created)

# Replace stale appendix implementation and placeholders with canonical traceable excerpt.
revise(542,'Sumber operasional: NVidia_stock_history.csv. Arsip reproduksi: working/ML_Algoritma_Prediksi_NVDA_H1_WORKING.ipynb, results/run_manifest.json, results/environment.json, dan hash artefak pada FILE_PROVENANCE.md. Tautan asal Kaggle pada naskah tidak menggantikan verifikasi data lokal.')
revise(543,'Lampiran 2. Arsip Seleksi Model')
revise(544,'Hasil trial KerasTuner dan CV pohon serta riwayat pemilihan durasi tersimpan pada results/model_selection/. Konfigurasi yang terpilih tercatat pada results/hyperparameters_final.json; tidak digunakan tangkapan hasil legacy sebagai bukti baru.')
revise(546,'Cuplikan berikut memperlihatkan kontrak target dan representasi yang digunakan; parameter final tercantum pada Tabel 4.1 dan 4.2. Cuplikan bukan hasil eksekusi baru.')
revise(547,'Target_Close = Close.shift(-1)\nTarget_Diff = Target_Close - Close  # diagnostic only\n# Each canonical window: FEATURE_COLS at t-59 ... t\n# Target: Close_(t+1), next trading-row date, outside window\nX_flat = X_window.reshape(n_samples, 60 * 25)\n# Neural: train-only scaling; trees: raw windows\n# Final holdout is excluded from every selection/early-stop fit.')
# Normalize surviving theory captions; retain valid theory illustrations.
for i,kind,num,title in [(221,'Gambar',1,'Arsitektur Blok Sel Memori LSTM'),(281,'Gambar',2,'Proses Bagging pada Random Forest'),(346,'Tabel',1,'Matriks Penelitian Terdahulu')]:
 x=revise(i,'','Caption');x.add_run(f'{kind} 2.');field(x,f'SEQ {kind} \\r {num} \\* ARABIC',str(num));x.add_run(' '+title)
 x.paragraph_format.keep_with_next=(kind=='Tabel')
# Field-based contents and lists replace stale cached entries.
for i,title,code in [(101,'DAFTAR ISI','TOC \\o "1-3" \\h \\z \\u'),(105,'DAFTAR GAMBAR','TOC \\h \\z \\c "Gambar"'),(107,'DAFTAR TABEL','TOC \\h \\z \\c "Tabel"')]:
 created=[]
 x=p(title,'Normal');x.paragraph_format.page_break_before=True;x.paragraph_format.keep_with_next=True
 for run in x.runs:run.bold=True;run.font.size=Pt(14)
 x=p();field(x,code,'Daftar diperbarui dari heading dan caption dokumen.')
 replace_block(i,i+1,created)
# Remove orphaned result images without changing header/logo or retained theory image parts.
used=set()
for e in doc.element.iter():
 for attr in [qn('r:embed'),qn('r:link'),qn('r:id')]:
  if e.get(attr):used.add(e.get(attr))
for rid,rel in list(doc.part.rels.items()):
 if rel.reltype.endswith('/image') and rid not in used:doc.part.drop_rel(rid)
# All drawing IDs unique (some legacy duplicates existed).
for n,e in enumerate(doc.element.iter(qn('wp:docPr')),1):e.set('id',str(n))
# Preserve final section properties and manuscript title. No source is overwritten.
assert old[548].getparent() is body
assert 'Perbandingan Algoritma Deep Learning dan Ensemble Learning' in ''.join(x.text or '' for x in doc.element.iter(qn('w:t')))
doc.save(OUT)
print('AUTHORED',OUT,hashlib.sha256(OUT.read_bytes()).hexdigest())
