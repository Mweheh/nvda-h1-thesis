"""Inventory every pre-Phase6 bibliography entry without automatic deletion."""
from pathlib import Path
import csv,json,re
R=Path('E:/Thesis')
entries=json.loads((R/'logs/phase6_reference_entries.json').read_text())
blocks=json.loads((R/'logs/phase6_before_blocks.json').read_text())
body=[x for x in blocks if x['body_index']<523]
columns=['reference_id','authors_manuscript','year_manuscript','title_manuscript','venue_manuscript','volume_issue','pages','doi_manuscript','url_manuscript','cited_in_body','citation_locations','verification_status','verified_authors','verified_year','verified_title','verified_venue','verified_volume_issue','verified_pages','verified_doi','primary_metadata_source','claim_support_status','notes','entry_manuscript','body_index','duplicate_of','final_action','final_bibliography_entry','final_citation_locations']
verified={}
for p in sorted((R/'results/phase6').glob('reference_verified_*.json')):
 data=json.loads(p.read_text(encoding='utf-8-sig'))
 rows=data if isinstance(data,list) else data.get('references',data.get('entries',[]))
 for row in rows:verified[row['reference_id']]=row
inventory=[]
for entry in entries:
 m=re.match(r'^(.*?),\s*((?:19|20)\d{2})\.\s*(.*)$',entry['entry'])
 assert m,entry
 authors,year,tail=m.groups()
 title,sep,venue=tail.partition('. ')
 volume=re.search(r',\s*(\d+(?:\([^)]+\))?)\s*,',venue)
 pages=re.search(r'hlm\.\s*([^\.\[]+)',venue)
 urls=re.findall(r'https?://[^\s\]]+',entry['entry'])
 first=authors.split(',')[0]
 variants=[first]
 if first=='Siami-Namini':variants+=['Siami Namini']
 locations=[]
 for x in body:
  if re.search(r'(?<!\w)'+re.escape(first)+r'(?!\w)',x['text'],re.I) and year in x['text']:locations.append(f"B{x['body_index']}")
 row={k:'' for k in columns}
 row.update(reference_id=entry['reference_id'],authors_manuscript=authors,year_manuscript=year,title_manuscript=title,venue_manuscript=venue,volume_issue=volume.group(1) if volume else '',pages=pages.group(1).strip() if pages else '',doi_manuscript='',url_manuscript='; '.join(urls),cited_in_body='YES' if locations else 'NO',citation_locations='; '.join(locations),verification_status='PENDING EXTERNAL VERIFICATION',entry_manuscript=entry['entry'],body_index=entry['body_index'])
 if entry['reference_id'] in verified:
  v=verified[entry['reference_id']]
  for key in columns:
   if key in v and key not in ['entry_manuscript','body_index','reference_id','authors_manuscript','year_manuscript','title_manuscript','venue_manuscript','volume_issue','pages','doi_manuscript','url_manuscript']:row[key]=v[key] if isinstance(v[key],str) else json.dumps(v[key],ensure_ascii=False)
  row['primary_metadata_source']=v.get('primary_metadata_source',v.get('source_url',row['primary_metadata_source']))
 inventory.append(row)
actions={x['reference_id']:x for x in json.loads((R/'logs/phase6_manuscript_changes.json').read_text())['reference_actions']}
for row in inventory:
 a=actions[row['reference_id']];row['final_action']=a['action'];row['final_bibliography_entry']=a.get('final_bibliography_entry','')
 if row['reference_id'] in ['R010','R024','R032']:row['duplicate_of']={'R010':'R009','R024':'R023','R032':'R031'}[row['reference_id']]
assert len({x['reference_id'] for x in inventory})==len(entries)==len(inventory)
with (R/'results/phase6/reference_inventory.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=columns);w.writeheader();w.writerows(inventory)
print(json.dumps({'inventory_entries':len(inventory),'cited_entries_before':sum(x['cited_in_body']=='YES' for x in inventory),'external_records_loaded':len(verified),'original_duplicates_preserved_in_inventory':True},indent=2))
