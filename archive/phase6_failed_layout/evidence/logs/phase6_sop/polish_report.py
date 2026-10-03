from pathlib import Path
p=Path('E:/Thesis/FACULTY_SOP_AUDIT.md');t=p.read_text(encoding='utf-8')
lines=t.splitlines()
for i,line in enumerate(lines):
 if line.startswith('| ') and 'Local clause' not in line and '; "' in line and line.endswith(' |'):
  lines[i]=line[:-2]+'" |'
t='\n'.join(lines)+'\n'
t=t.replace('Abstract word counts are listed below and exceed the 250-word template limit.','Original abstract prose, excluding headings/keywords, counts 253 Indonesian and 267 English whitespace-delimited words; each exceeds the 250-word template limit. Both keyword lines contain seven entries rather than three to six.')
p.write_text(t,encoding='utf-8')
