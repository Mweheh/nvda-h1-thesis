"""Verify the exact Phase5 index bytes before the sole authorized commit."""
from pathlib import Path
import ast
import hashlib
import json
import subprocess

root = Path('E:/Thesis')
parent = 'b5f17c74f2acccc590756f52632fae4840dbb95a'
subject = 'Synchronize thesis manuscript with frozen H+1 evidence'

def git(*args):
    return subprocess.check_output(['git', '-c', 'safe.directory=E:/Thesis', '-c', 'core.autocrlf=false', '-c', 'core.whitespace=trailing-space,space-before-tab,cr-at-eol', *args], cwd=root)

def sha(data):
    return hashlib.sha256(data).hexdigest()

gate = json.loads((root / 'logs/phase5_verification.json').read_text(encoding='utf-8-sig'))
assert gate['status'] == 'PASS' and gate['checks_passed'] == gate['checks_total']
assert git('rev-parse', 'HEAD').decode().strip() == parent
assert sha((root / 'working/SKRIPSI_MASTER_WORKING.docx').read_bytes()) == gate['post_sha256']
for name, expected in gate['protected_sha256'].items():
    assert sha((root / name).read_bytes()) == expected, name
main = ['working/SKRIPSI_MASTER_WORKING.docx', 'PROJECT_STATE.md', 'DECISIONS.md', 'FILE_PROVENANCE.md', 'CLAIM_EVIDENCE_MATRIX.md', 'PAPER_WALKTHROUGH.md', 'SIDANG_QA.md', 'MANUSCRIPT_SYNC_REPORT.md', 'MANUSCRIPT_CLAIM_DIFF.md']
proof_name = 'logs/phase5_staged_verification.json'
files = sorted(set(main + [p.relative_to(root).as_posix() for p in (root / 'logs').glob('phase5*') if p.is_file()]))
files = [n for n in files if n != proof_name]
for name in files:
    assert name in main or name.startswith('logs/phase5'), name
    if name.endswith('.py'):
        ast.parse((root / name).read_text(encoding='utf-8-sig'), filename=name)
changed = set(git('diff', '--name-only', 'HEAD').decode().splitlines())
untracked = set(git('ls-files', '--others', '--exclude-standard').decode().splitlines())
assert changed.union(untracked).issubset(set(files).union({proof_name})), sorted(changed.union(untracked) - set(files) - {proof_name})
git('diff', '--check')
git('add', '--', *files)
staged = git('diff', '--cached', '--name-only').decode().splitlines()
assert set(staged).issubset(set(files).union({proof_name}))
records = {}
for name in staged:
    if name == proof_name:
        continue
    disk = (root / name).read_bytes()
    blob = git('show', ':' + name)
    assert disk == blob, 'Staged byte mismatch: ' + name
    records[name] = {'sha256': sha(disk), 'bytes': len(disk), 'staged_bytes_equal_disk': True}
git('diff', '--cached', '--check')
report = {'phase': 5, 'status': 'PASS', 'parent_commit': parent, 'commit_subject': subject, 'manuscript_sha256': gate['post_sha256'], 'manuscript_checks_passed': gate['checks_passed'], 'files': records, 'python_static_parse': 'PASS for all Phase5 Python scripts; no training executed', 'source_and_frozen_hashes_unchanged': True, 'report_self_reference': 'This report is staged and byte-checked separately; its own digest is omitted to avoid a self-referential manifest.', 'phase6_started': False}
(root / proof_name).write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8', newline='\n')
git('add', '--', proof_name)
assert git('show', ':' + proof_name) == (root / proof_name).read_bytes()
git('diff', '--cached', '--check')
assert git('rev-parse', 'HEAD').decode().strip() == parent
print(json.dumps({'status': 'PASS', 'staged_files': len(git('diff', '--cached', '--name-only').decode().splitlines()), 'manifest': proof_name, 'parent': parent, 'manuscript_sha256': gate['post_sha256']}, indent=2))
print(git('diff', '--cached', '--stat').decode())
