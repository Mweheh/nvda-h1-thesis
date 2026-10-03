from pathlib import Path
import json,hashlib,subprocess,datetime
R=Path('E:/Thesis');git='C:/Users/fathu/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
# Normalize only authorized Markdown docs and newly created main-phase text files; source derivatives/binaries unchanged.
docs=['REFERENCES_AUDIT.md','CLAIM_EVIDENCE_MATRIX.md','PROJECT_STATE.md','DECISIONS.md','FILE_PROVENANCE.md','PAPER_WALKTHROUGH.md','SIDANG_QA.md','REFERENCE_VERIFICATION_REPORT.md','REFERENCE_CLAIM_AUDIT.md','FACULTY_SOP_AUDIT.md','FORMAT_AUDIT.md','FINAL_MANUSCRIPT_QA.md','ADMIN_READINESS_CHECKLIST.md']
for name in docs:
 p=R/name;t=p.read_text(encoding='utf-8-sig');p.write_text(t,encoding='utf-8',newline='\n')
for p in (R/'logs').glob('phase6_*'):
 if p.is_file() and p.suffix in ['.py','.ps1','.md','.json','.txt']:
  t=p.read_text(encoding='utf-8-sig');p.write_text(t,encoding='utf-8',newline='\n')
# Preserve original/frozen input hashes, actual post manuscript hash and current report bytes.
v=json.loads((R/'logs/phase6_verification.json').read_text());assert v['static_status']=='PASS';assert sha(R/'working/SKRIPSI_MASTER_WORKING.docx')==v['working_sha256']
for p,h in v['protected_sha256'].items():assert sha(R/p)==h,p
base=[git,'-c','safe.directory=E:/Thesis','-c','core.autocrlf=false','-c','core.whitespace=trailing-space,space-before-tab,cr-at-eol']
head=subprocess.check_output(base+['rev-parse','HEAD'],cwd=R,text=True).strip();assert head=='fb972a16de9e606f6fceae062527b62a5d56460c'
changed=subprocess.check_output(base+['diff','--name-only'],cwd=R,text=True).splitlines();assert set(changed)==set(docs[:7]+['working/SKRIPSI_MASTER_WORKING.docx']),changed
whitespace=subprocess.run(base+['diff','--check'],cwd=R,capture_output=True,text=True);assert whitespace.returncode==0,whitespace.stdout+whitespace.stderr
for p in ['release/SKRIPSI_SIDANG_CANDIDATE.docx','release/SKRIPSI_SIDANG_CANDIDATE.pdf','release/RELEASE_MANIFEST.json']:assert not (R/p).exists(),p
# A file-list log makes every new derivative reviewable without pretending to be a release manifest.
log=R/'logs/phase6_files_changed.json';statusfile=R/'logs/phase6_git_status_short.txt';log.write_text('{}\n');statusfile.write_text('')
newfiles=subprocess.check_output(base+['ls-files','--others','--exclude-standard'],cwd=R,text=True).splitlines()
checks={'status':'FAIL_RENDER_GATE','static_status':'PASS','parent':head,'tracked_files_changed':changed,'new_files':newfiles,'source_hashes_unchanged':True,'working_manuscript_sha256':v['working_sha256'],'report_sha256':{n:sha(R/n) for n in docs},'release_present':False,'phase7_started':False,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
log.write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
status=subprocess.check_output(base+['status','--short'],cwd=R,text=True);statusfile.write_text(status,encoding='utf-8',newline='\n');print(json.dumps({'head':head,'working_sha256':v['working_sha256'],'immutable_checked':len(v['protected_sha256']),'tracked_changed':len(changed),'new_files':len(newfiles),'diff_check':'PASS','release':'ABSENT','current_page_count':None},indent=2));print(status)
