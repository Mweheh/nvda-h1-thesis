from pathlib import Path
from collections import Counter
import hashlib,json
R=Path('E:/Thesis');s=(R/'logs/phase6r_status_before_commit.txt').read_text().splitlines();print('STATUS_GROUPS',dict(Counter(x[3:].split('/')[0] for x in s)),flush=True);print('NEW_ROOT_FILES',[x[3:] for x in s if '/' not in x[3:]],flush=True)
p=R/'diagram.zip';h=hashlib.sha256(p.read_bytes()).hexdigest();assert h=='67716bb63dbfac4bf6854b254250037bd0677b3f51ae3f5f67d7c87373b2fe77';(R/'logs/phase6r_diagram_archive_integrity.json').write_text(json.dumps({'path':'diagram.zip','sha256':h,'status':'PASS_UNCHANGED'},indent=2)+'\n');print('Diagram archive integrity PASS',h,flush=True)
p=R/'logs/phase6r_tracked_text_diff_before_commit.patch';print(p.read_text(encoding='utf-8')[-19000:],flush=True)
