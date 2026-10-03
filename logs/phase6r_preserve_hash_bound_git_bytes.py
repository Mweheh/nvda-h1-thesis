from pathlib import Path
R=Path('E:/Thesis');p=R/'.gitattributes';s=p.read_text(encoding='utf-8-sig');rules=['release/** -text','logs/phase6r_* -text','archive/phase6_failed_layout/** -text','figures/methodology/** -text','FINAL_MANUSCRIPT_QA_RECOVERY.md -text','REFERENCES_AUDIT.md -text']
add=[x for x in rules if x not in s.splitlines()]
if add:p.write_text(s.rstrip()+'\n# Preserve raw bytes of SHA-bound recovery/release evidence across Git checkouts.\n'+'\n'.join(add)+'\n',encoding='utf-8')
(R/'logs/phase6r_git_byte_preservation.md').write_text('''# Git byte-preservation gate
The repository defaults to text=auto eol=lf. Windows-authored hash-bound metadata and SVG source could otherwise be normalized when committed/downloaded, invalidating raw-byte SHA evidence. Exact recovery/release paths now use -text: release/**, logs/phase6r_*, archive/phase6_failed_layout/**, figures/methodology/** and the two manifest-bound current audit Markdown files. These are tracked normally; no ignored canonical files, source content changes or history rewrite. Final staging verifies every manifest-bound blob SHA and all eight methodology artifacts against the working-byte hashes before commit. Originals and frozen scientific artifacts retain their existing settings.
''',encoding='utf-8')
p=R/'logs/phase6r_gate_and_stage.py';s=p.read_text(encoding='utf-8-sig');old="print(json.dumps(result,indent=2),flush=True);print('STAGED_PATHS'";new="""# Prove raw-byte hash bindings survive the Git index, not only the local filesystem.
for key in ['canonical_source','manual_PDF_source','preserved_alternative','release_DOCX','release_PDF','frozen_predictions','frozen_metrics','diagram_audit','reference_audit','visual_QA','final_QA_report','integrity_audit']:
 x=m[key];data=ns['git']('show',':'+x['path']);assert hashlib.sha256(data).hexdigest()==x['sha256'], 'Git-byte mismatch: '+x['path']
assert hashlib.sha256(ns['git']('show',':release/RELEASE_MANIFEST.json')).hexdigest()==sha(R/'release/RELEASE_MANIFEST.json')
for name,x in load(L/'phase6r_final_diagram_hashes.json')['artifacts'].items():assert hashlib.sha256(ns['git']('show',':figures/methodology/'+name)).hexdigest()==x['actual']
print('ALL_MANIFEST_AND_DIAGRAM_GIT_BLOB_SHA_MATCH',flush=True)
print(json.dumps(result,indent=2),flush=True);print('STAGED_PATHS'"""
assert old in s;p.write_text(s.replace(old,new),encoding='utf-8');print('Exact-byte Git evidence preservation prepared',flush=True)
