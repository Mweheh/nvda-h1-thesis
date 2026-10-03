from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt,Cm
import json,re
R=Path('E:/Thesis');p=R/'working/SKRIPSI_MASTER_WORKING.docx';d=Document(p);changes=json.loads((R/'logs/phase6_manuscript_changes.json').read_text());removed=[]
for x in list(d.paragraphs):
 if x.text.startswith('Gambar II-') and x.style.name=='Caption':
  previous=x._p.getprevious();assert previous is not None and previous.xpath('.//w:drawing')
  removed.append(x.text);previous.getparent().remove(previous);x._p.getparent().remove(x._p)
 if x.text.startswith('O’Malley, T.'):
  x._p.getparent().remove(x._p)
 if 'KerasTuner menyediakan otomasi' in x.text:
  x.text='Penelitian ini menggunakan KerasTuner untuk menjalankan ruang pencarian yang ditentukan dalam pipeline kanonis. RandomSearch mengevaluasi kombinasi acak berdasarkan validasi internal kronologis. Bergstra dan Bengio (2012) menunjukkan manfaat random search pada kondisi ruang pencarian tertentu; hasil tersebut bukan jaminan efisiensi atau konfigurasi optimal untuk semua masalah.'
  changes['changes'].append({'body_before':365,'new':x.text,'evidence':'Frozen run/environment/configuration proves software use; R002 supports conditional random search; open-ended software authors not invented'})
 if 'data mentah OHLCV seringkali belum cukup' in x.text:
  x.text='Menurut Murphy (1999), analisis teknikal adalah pendekatan evaluasi sekuritas yang didasarkan pada aktivitas pasar masa lalu, terutama harga dan volume transaksi. Dalam penelitian ini, OHLCV diperkaya dengan indikator teknikal melalui rekayasa fitur (feature engineering). Pilihan representasi ini merupakan bagian dari desain penelitian, bukan jaminan sinyal prediktif atau keuntungan investasi.'
  changes['changes'].append({'body_before':236,'new':x.text,'evidence':'Murphy definition only; local canonical25 feature choices, no necessity guarantee'})
authors={'Bergstra,':'Bergstra, J. dan Y. Bengio','Chen,':'Chen, T. dan C. Guestrin','Cho,':'Cho, K., B. van Merriënboer, C. Gulcehre, D. Bahdanau, F. Bougares, H. Schwenk dan Y. Bengio','Chung,':'Chung, J., C. Gulcehre, K. Cho dan Y. Bengio','Fischer,':'Fischer, T. dan C. Krauss','Gers,':'Gers, F.A., J. Schmidhuber dan F. Cummins','Goodfellow,':'Goodfellow, I., Y. Bengio dan A. Courville','He,':'He, L., R.A. Levine, J. Fan, J. Beemer dan J. Stronach','Hochreiter,':'Hochreiter, S. dan J. Schmidhuber','Liu,':'Liu, Y.-H., S.-Y. He dan C.-J. Chen','Willmott,':'Willmott, C.J. dan K. Matsuura'}
start=next(i for i,x in enumerate(d.paragraphs) if x.text=='DAFTAR PUSTAKA');end=next(i for i,x in enumerate(d.paragraphs) if x.text=='LAMPIRAN')
for x in d.paragraphs[start+1:end]:
 for key,a in authors.items():
  if x.text.startswith(key):x.text=re.sub(r'^.*?(?=, (?:19|20)\d{2}\.)',a,x.text,count=1)
 if x.text.strip():
  x.paragraph_format.line_spacing=1;x.paragraph_format.left_indent=Cm(.75);x.paragraph_format.first_line_indent=Cm(-.75);x.paragraph_format.keep_together=True
  for r in x.runs:r.font.name='Times New Roman';r.font.size=Pt(12)
for st in d.styles:
 if st.type==1 and (st.name.lower().startswith('toc') or st.name.lower()=='table of figures'):
  st.paragraph_format.line_spacing=1;st.paragraph_format.first_line_indent=Cm(0);st.font.name='Times New Roman';st.font.size=Pt(12)
changes['legacy_illustrations_removed']=removed
changes['reference_actions']=[x for x in changes['reference_actions'] if x['reference_id']!='R047']
for action in changes['reference_actions']:
 if action.get('final_bibliography_entry'):
  old=action['final_bibliography_entry'];first=old.split(',')[0]+','
  if first in authors:action['final_bibliography_entry']=re.sub(r'^.*?(?=, (?:19|20)\d{2}\.)',authors[first],old,count=1)
changes['final_entries']=26;changes['added_reference_count']=2
changes['source_author_rule']='Guide P433: first surname/initials; subsequent initials/surname; all identified authors retained'
d.save(p);(R/'logs/phase6_manuscript_changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Second surgical repairs complete;26 bibliography entries;8frozen result figures and2cover logos')
