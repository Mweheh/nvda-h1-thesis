from pathlib import Path
R=Path('E:/Thesis');p=R/'logs/phase6r_verify_partial.py';s=p.read_text();anchor='exec(compile(s,\'phase6r_partial_post_word_static_guard\',\'exec\'))'
new='''s=s.replace("'Reference source not found']", "'Reference source not found','No table of contents entries found.']")
s=s.replace("ck('Populated '+title,bool(entries),entries)", "ck('Populated '+title,bool(entries) and not any('No table of contents entries found.' in e for e in entries),entries)")
'''+anchor
assert anchor in s;s=s.replace(anchor,new);p.write_text(s,encoding='utf-8')
p=R/'logs/phase6r_finalize_blocked.py';s=p.read_text();s=s.replace("lists={k:len(checks['Populated '+k]['detail'])", "lists={k:len(checks['Populated '+k]['detail']) if checks['Populated '+k]['pass'] else 0")
s=s.replace('the two incomplete checks concern native PDF/page-count certification and helper clean-close certification.', 'the failed checks concern the empty appendix-list field result, its error message, native PDF/page-count certification and helper clean-close certification.')
s=s.replace('exactly two native export/closure certifications incomplete.', 'appendix list generation failed (No table of contents entries found); native export/closure certifications also incomplete.')
s=s.replace('Appendix list {', 'Appendix list {')
s=s.replace('appendix list {lists[\'DAFTAR LAMPIRAN\']} entries', 'appendix list FAILED: no generated entries')
s=s.replace('newly required appendix heading/list uses local cloned properties.', 'newly required appendix heading/list uses local cloned properties, but its native field result reports no entries and is a remaining blocker.')
s=s.replace('Status: cached entries now populated; native PDF/page locations unverified.', 'Status: native update returned No table of contents entries found.; list generation and page locations unresolved.')
s=s.replace("'Native Word PDF export incomplete; verified page count and every-page review unavailable'", "'Native Word PDF export incomplete; verified page count and every-page review unavailable','Appendix list native field failed to collect three TC entries'")
s=s.replace("status=git('status','--short').decode('utf-8');statuspath.write_text(status,encoding='utf-8');(R/'logs/phase6r_final_git_diff.patch').write_bytes(git('diff','--binary'));", "(R/'logs/phase6r_final_git_diff.patch').write_bytes(git('diff','--binary'));status=git('status','--short').decode('utf-8');statuspath.write_text(status,encoding='utf-8');")
p.write_text(s,encoding='utf-8')