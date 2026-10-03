"""Four canonical diagrams from fixed SVG/Pillow primitives; no model execution."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from xml.sax.saxutils import escape
import json,hashlib,math
R=Path('E:/Thesis');OUT=R/'figures/methodology';OUT.mkdir(parents=True,exist_ok=True);FONT=Path('C:/Windows/Fonts/arial.ttf');S=3
manifest=json.loads((R/'results/run_manifest.json').read_text());hp=json.loads((R/'results/hyperparameters_final.json').read_text())
assert manifest['counts']==hp['counts']=={'raw':6442,'filtered':2430,'engineered':2380,'canonical':2321,'pretest':1856,'test':465,'internal_train':1670,'internal_validation':186}
assert manifest['sequence_length']==60 and manifest['feature_count']==25 and len(manifest['feature_columns'])==25
assert manifest['dates']['test_first']=='2022-10-21' and manifest['dates']['test_last']=='2024-08-28'
assert manifest['models']['Random Forest']['parameters']['max_features']==0.7
class Diagram:
 def __init__(self,name,w,h):
  self.name=name;self.w=w;self.h=h;self.svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="white"/>'];self.im=Image.new('RGB',(w*S,h*S),'white');self.d=ImageDraw.Draw(self.im);self.edges=[];self.labels=[]
 def text(self,x,y,lines,size=28):
  if isinstance(lines,str):lines=lines.split('\n')
  fontfile=Path('C:/Windows/Fonts/seguisym.ttf') if any('⊙' in t for t in lines) else FONT;family='Segoe UI Symbol' if fontfile!=FONT else 'Arial, sans-serif';font=ImageFont.truetype(str(fontfile),size*S);gap=size*1.24;top=y-(len(lines)-1)*gap/2
  for j,t in enumerate(lines):
   yy=top+j*gap;self.svg.append(f'<text x="{x}" y="{yy}" font-family="{family}" font-size="{size}" text-anchor="middle" dominant-baseline="central" fill="#111">{escape(t)}</text>');self.d.text((x*S,yy*S),t,font=font,anchor='mm',fill='#111');self.labels.append(t)
 def box(self,x,y,w,h,lines,size=28,fill='#f6f6f6'):
  self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#333" stroke-width="2"/>');self.d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),radius=8*S,fill=fill,outline='#333',width=2*S)
  for t in lines.split('\n'):
   b=self.d.textbbox((0,0),t,font=ImageFont.truetype(str(FONT),size*S));assert (b[2]-b[0])/S<w-12,(self.name,t,w,size)
  assert len(lines.split('\n'))*size*1.24<h-8,(self.name,lines,h)
  self.text(x+w/2,y+h/2,lines,size)
 def op(self,x,y,label):
  rr=28;self.svg.append(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="white" stroke="#333" stroke-width="2"/>');self.d.ellipse(((x-rr)*S,(y-rr)*S,(x+rr)*S,(y+rr)*S),fill='white',outline='#333',width=2*S);self.text(x,y,label,32)
 def arrow(self,points,src,dst):
  self.edges.append([src,dst]);points=[(float(x),float(y)) for x,y in points];self.svg.append('<polyline points="'+' '.join(f'{x},{y}' for x,y in points)+'" fill="none" stroke="#333" stroke-width="2"/>');self.d.line([(int(x*S),int(y*S)) for x,y in points],fill='#333',width=2*S)
  a,b=points[-2:];ang=math.atan2(b[1]-a[1],b[0]-a[0]);tri=[b,(b[0]-13*math.cos(ang)+5*math.sin(ang),b[1]-13*math.sin(ang)-5*math.cos(ang)),(b[0]-13*math.cos(ang)-5*math.sin(ang),b[1]-13*math.sin(ang)+5*math.cos(ang))];self.svg.append('<polygon points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in tri)+'" fill="#333"/>');self.d.polygon([(int(x*S),int(y*S)) for x,y in tri],fill='#333')
 def save(self):
  (OUT/(self.name+'.svg')).write_text('\n'.join(self.svg)+ '\n</svg>\n',encoding='utf-8',newline='\n');self.im.save(OUT/(self.name+'.png'),dpi=(300,300),optimize=False);return {'svg_sha256':hashlib.sha256((OUT/(self.name+'.svg')).read_bytes()).hexdigest(),'png_sha256':hashlib.sha256((OUT/(self.name+'.png')).read_bytes()).hexdigest(),'svg_viewbox':[self.w,self.h],'png_pixels':[self.w*S,self.h*S],'labels':self.labels,'edges':self.edges,'status':'STATIC PASS / INDEPENDENT REVIEW PENDING'}
records={}
a=Diagram('research_workflow_h1',1000,1450)
for y,h,txt in [(20,80,'NVidia_stock_history.csv\nraw: 6442 rows'),(130,95,'Research period: 2015-01-02 to 2024-08-28\n2430 rows'),(255,80,'Feature engineering: 25 canonical features\n2380 complete engineered rows'),(365,100,'Canonical samples: window t-59 ... t (60 x 25)\nTarget: Close_(t+1) | 2321 samples'),(495,65,'Chronological sample split: 80% / 20%')]:
 a.box(40,y,640,h,txt,27)
for p,q in [(100,130),(225,255),(335,365),(465,495)]:a.arrow([(360,p),(360,q)],str(p),str(q))
a.box(40,590,640,65,'PRE-TEST: 1856 samples',28);a.arrow([(360,560),(360,590)],'split','pretest')
a.box(725,580,250,180,'FINAL TEST: 465\nTarget dates:\n2022-10-21 to\n2024-08-28',25);a.arrow([(680,527),(850,527),(850,580)],'split','test')
a.box(40,690,305,275,'NEURAL: LSTM / GRU\nInternal chronological split\nTraining: 1670 | Valid: 186\nTrain-only selection scaling\nKerasTuner:\nhyperparameters\nInternal validation:\nduration',24)
a.box(375,690,305,275,'TREE MODELS\nXGBoost / Random Forest\nSame raw 60 x 25 windows\nFlatten: 1500 columns\nNO MinMax scaling\nTimeSeriesSplit(5)\nParameter selection',24)
a.arrow([(192,655),(192,690)],'pretest','neural_select');a.arrow([(527,655),(527,690)],'pretest','tree_select')
a.box(40,1000,640,65,'Freeze model configurations / neural durations',26)
a.arrow([(192,965),(192,1000)],'neural_select','freeze');a.arrow([(527,965),(527,1000)],'tree_select','freeze')
a.box(40,1100,640,105,'Final refit: ALL 1856 pre-test samples\nNeural: fresh pre-test scalers\nTrees: raw windows',25);a.arrow([(360,1065),(360,1100)],'freeze','refit')
a.box(40,1235,640,65,'One canonical final-test inference',28);a.arrow([(360,1205),(360,1235)],'refit','inference');a.arrow([(725,670),(705,670),(705,1267),(680,1267)],'test','inference')
a.box(40,1340,640,85,'RMSE / MAE / MAPE / R2\nDirectional Accuracy | Same 465 target dates',27);a.arrow([(360,1300),(360,1340)],'inference','metrics')
a.box(725,940,250,185,'Persistence\nREFERENCE\nBASELINE\nPredicted\nClose_(t+1) = Close_t',22);a.arrow([(850,760),(850,940)],'test','persistence');a.arrow([(850,1125),(992,1125),(992,1382),(680,1382)],'persistence','metrics');records[a.name]=a.save()
a=Diagram('sliding_window_h1',1000,630);a.text(500,40,'Features: X_(t-59), ..., X_t | shape: 60 x 25',29);a.text(500,82,'Target: Close_(t+1), outside the input window',27)
for j,(start,end,target) in enumerate([(1,60,61),(2,61,62),(3,62,63)]):
 y=130+j*145;a.box(35,y,635,100,f'Sample {j+1}: trading rows {start}..{end}\n25 features per observed trading row',28);a.box(795,y,175,100,f'Close\nrow {target}',29);a.arrow([(670,y+50),(795,y+50)],f'window{j+1}',f'target{j+1}')
a.text(500,585,'60 trading rows, not 60 calendar days.',29);records[a.name]=a.save()
a=Diagram('lstm_cell_verified',900,1110);a.box(40,20,820,80,'Shared input: z_t = [h_(t-1), x_t]',30)
for x,title,eq,n in [(25,'f_t = sigmoid','(W_f z_t + b_f)','f'),(325,'i_t = sigmoid','(W_i z_t + b_i)','i'),(625,'C_tilde_t = tanh','(W_C z_t + b_C)','g')]:
 a.box(x,150,250,120,title+'\n'+eq,26);a.arrow([(x+125,100),(x+125,150)],'z',n)
a.box(25,325,140,90,'C_(t-1)',27);a.op(225,370,'⊙');a.op(600,370,'⊙');a.op(425,495,'+');a.arrow([(165,370),(197,370)],'cprev','keep');a.arrow([(150,270),(150,300),(225,300),(225,342)],'f','keep');a.arrow([(450,270),(450,300),(600,300),(600,342)],'i','write');a.arrow([(750,270),(750,370),(628,370)],'g','write');a.arrow([(225,398),(225,495),(397,495)],'keep','sum');a.arrow([(600,398),(600,495),(453,495)],'write','sum')
a.box(340,560,170,80,'C_t',32);a.arrow([(425,523),(425,560)],'sum','c');a.box(340,690,170,80,'tanh(C_t)',28);a.arrow([(425,640),(425,690)],'c','tanh');a.op(425,870,'⊙');a.arrow([(425,770),(425,842)],'tanh','output')
a.box(595,800,260,140,'o_t = sigmoid\n(W_o z_t + b_o)',26);a.arrow([(860,60),(885,60),(885,870),(855,870)],'z','o');a.arrow([(595,870),(453,870)],'o','output');a.box(340,950,170,80,'h_t',32);a.arrow([(425,898),(425,950)],'output','h')
a.text(440,1060,'C_t = f_t ⊙ C_(t-1) + i_t ⊙ C_tilde_t',24);a.text(440,1090,'h_t = o_t ⊙ tanh(C_t) | ⊙ = elementwise product',23)
expected={('z','f'),('z','i'),('z','g'),('z','o'),('cprev','keep'),('f','keep'),('i','write'),('g','write'),('keep','sum'),('write','sum'),('sum','c'),('c','tanh'),('tanh','output'),('o','output'),('output','h')};assert set(map(tuple,a.edges))==expected;records[a.name]=a.save()
a=Diagram('random_forest_verified',1000,1050);a.box(250,20,500,100,'Training data (X, y)\nPre-test samples only',29)
for j,x in enumerate([25,360,695]):
 suffix=['1','2','B'][j];a.box(x,200,280,100,f'Bootstrap sample {suffix}\n(with replacement)',25);a.arrow([(500,120),(500,155),(x+140,155),(x+140,200)],'train','bootstrap'+suffix);a.box(x,355,280,230,f'Decision tree {suffix}\nRandom subset of\ncandidate features\nconsidered at\nEACH split',26);a.arrow([(x+140,300),(x+140,355)],'bootstrap'+suffix,'tree'+suffix);a.box(x,640,280,85,'Prediction: y_hat_'+suffix,26);a.arrow([(x+140,585),(x+140,640)],'tree'+suffix,'pred'+suffix);a.arrow([(x+140,725),(x+140,775),(500,775),(500,800)],'pred'+suffix,'mean')
a.box(150,800,700,95,'Arithmetic mean: (1/B) sum_b y_hat_b\nSame forecasting sample for every tree',27);a.box(225,935,550,75,'Final prediction: Close_(t+1)',29);a.arrow([(500,895),(500,935)],'mean','forecast');a.text(500,1030,'Frozen RF: B = 300; max_features = 0.7',25);records[a.name]=a.save()
expected_names={n+'.'+e for n in records for e in ['svg','png']};assert {p.name for p in OUT.iterdir() if p.is_file()}==expected_names
report={'renderer':'Deterministic Python SVG and Pillow primitives, fixed coordinates; both formats share drawing instructions','font_file':str(FONT),'font_sha256':hashlib.sha256(FONT.read_bytes()).hexdigest(),'symbol_font':'C:/Windows/Fonts/seguisym.ttf','symbol_font_sha256':hashlib.sha256(Path('C:/Windows/Fonts/seguisym.ttf').read_bytes()).hexdigest(),'pillow_version':Image.__version__,'source_manifest_sha256':hashlib.sha256((R/'results/run_manifest.json').read_bytes()).hexdigest(),'diagrams':records}
(R/'logs/phase6r_diagram_validation.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:{t:v[t] for t in ['svg_sha256','png_sha256','png_pixels','status']} for k,v in records.items()},indent=2))