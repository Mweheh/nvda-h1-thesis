from pathlib import Path
import json,hashlib,re
R=Path('E:/Thesis');v=json.loads((R/'logs/phase6_verification.json').read_text());s=json.loads((R/'logs/phase6_reference_summary.json').read_text());h=v['working_sha256'];parent=v['parent']
def replace_section(name,marker,text):
 p=R/name;old=p.read_text(encoding='utf-8-sig');assert marker in old;prefix=old.split(marker,1)[0].rstrip();p.write_text(prefix+'\n\n'+text.strip()+'\n',encoding='utf-8')
replace_section('REFERENCES_AUDIT.md','## Phase6 current audit',f'''## Phase 6 current audit (2026-10-02)

All 44 original entries were audited: 16 VERIFIED, 12 METADATA_CORRECTED, 9 CLAIM_NEEDS_QUALIFICATION, 3 DUPLICATE, 3 SOURCE_NOT_FOUND, and 1 REPLACE_SOURCE. The inventory has 46 rows after adding two necessary NVIDIA FAQs. The final manuscript retains 26 entries: 24 original identities plus those FAQs.

Three confirmed duplicates and 17 unused entries were removed only after verification. Myer (R033), Rahman (R036), and Smith (R039) remain unidentified audit records and no longer support manuscript claims. R043 now identifies the actual Kaggle notebook origin; it does not establish the retained CSV vendor or version. See REFERENCE_VERIFICATION_REPORT.md, REFERENCE_CLAIM_AUDIT.md, and results/phase6/reference_inventory.csv. Earlier sections are historical.

Overall PHASE 6 FAIL because rendering and all-page visual review remain incomplete. No release or PASS commit exists.''')
replace_section('PAPER_WALKTHROUGH.md','## Phase6 current manuscript','''## Phase 6 current manuscript

Read the corrected 26-entry bibliography with REFERENCE_VERIFICATION_REPORT.md. Literature claims are conditional; identifying a publication does not establish NVDA performance evidence. The abstracts are single paragraphs with five keywords and exact frozen numbers, with English before Indonesian. Decimal-comma presentation preserves every reported digit.

Valid theory and equations remain. Two illustrations without established attribution were removed from the working manuscript only. Faculty-supported font, spacing, caption, and section repairs are prepared, but Word fields, the current PDF, page flow, and all-page visual review remain blocked. PHASE 6 FAIL; no release exists. Five-chapter, software-product, and signatory approval remain UNKNOWN. Phase 7 has not started.''')
replace_section('SIDANG_QA.md','## Phase6 current questions and answers','''## Phase 6 current questions and answers

- Are references verified? All 44 original entries are classified with old/new metadata and primary evidence. Twenty-six used entries remain, including two official NVIDIA FAQs. Three unidentified unused entries remain in the audit, without supporting manuscript claims.
- Does He (2018) establish stock-forecasting superiority? No. It concerns institutional research. Liu (2024) concerns POY; Oktaviani (2025) concerns NVDA, LSTM, RF, and KernelSHAP by title, but its full text was inaccessible.
- Are Oliver Muncharaz’s percentages NVDA evidence? No. The verified source compares LSTM, ETS, and ARIMA on S&P 500 stocks under a different design.
- Does the local guide demand H0/H1 acceptance? No explicit formal-heading mandate was found. No statistical test was conducted; descriptive Path A remains.
- Is the five-chapter structure approved? UNKNOWN. The user explicitly left supervisor approval unresolved. Also confirm whether the canonical notebook satisfies the software-product requirement and which signatory version applies.
- Is administrative sidang readiness established? No: 0 proven complete, 11 blank templates with unknown status, 29 user-action requirements, and 9 provisionally deferred requirements.
- Is there a final release? No. Word rendering, field refresh, and all-page visual review remain blocked. PHASE 6 FAIL; layout is uncertified and no PASS commit exists. The old Phase 5 count of 56 pages is not current proof.''')
# Make the current state concise and distinguish historical records.
p=R/'PROJECT_STATE.md';old=p.read_text();history=old.split('## Historical checkpoint records',1)[1]
p.write_text(f'''# Current state — Phase 6 FAIL / rendering blocked

Phases 1–5 PASS. Phase 5 parent: `{parent}`.

Phase 6 reference, SOP, source-integrity, and numerical audits are complete; all 390 static checks pass. Working-manuscript repairs are saved. Word rendering, list refresh, the current page count, and all-page visual inspection are unverified. There is no release candidate, PDF, manifest, or Phase 6 PASS commit. Phase 7 has not started. **NOT sidang-ready.**

Remaining blockers: native Word access and final page-flow, table-continuation, and field verification. Exact indentation and frozen-plot decimal presentation need interpretation. Supervisor approval of five chapters, the software product, and signatory layout remains UNKNOWN. Vendor semantics and primary-text access limits remain documented. No administrative requirement is proven complete: 11 unknown template statuses, 29 user actions, and 9 provisionally deferred requirements.

A normal Word-open diagnostic is pending. See FINAL_MANUSCRIPT_QA.md and FORMAT_AUDIT.md.

## Historical checkpoint records
'''+history,encoding='utf-8')
# Expand common compressed prose in new audit sections only; preserve URLs, hashes, records, and prior history.
fixes={'Phase6':'Phase 6','Phase5':'Phase 5','PHASE6':'PHASE 6','Phase7':'Phase 7','Phase3/4':'Phase 3/4','fivechapter':'five-chapter','softwareproduct':'software product','Wordrendering':'Word rendering','sourceintegrity':'source integrity','sourcehashes':'source hashes','FrozenPhase':'Frozen Phase','model/baselinemetrics':'model/baseline metrics','all-pagevisual':'all-page visual','all-pagevisualreview':'all-page visual review','fulltext':'full text','post-hoc':'post-hoc','SOURCE_NOT_ACCESSIBLE':'SOURCE NOT ACCESSIBLE','sourceidentity':'source identity','newinference':'new inference','noversions':'no versions','originalsources':'original sources','fixedlag':'fixed lag','firstsurname':'first surname','coauthorinitials':'coauthor initials','originalrecords':'original records','source-specific':'source-specific','source/context':'source/context','currentworkingSHA':'current working SHA','SourceSOParchive':'Source SOP archive','PreworkingSHA':'Pre-working SHA','originalv5':'original v5','Originalv5':'Original v5','preworkingSHA':'pre-working SHA','primarymetrics':'primary metrics','protectedhashes':'protected hashes','eightoriginal':'eight original','sourcebytes':'source bytes','allfinalmath':'all final math','fullbibliography':'full bibliography','sourceSOP':'source SOP','ReferenceinventorySHA':'Reference inventory SHA','No training,tuning,inference':'No training, tuning, or inference','No training,tuning,new inference':'No training, tuning, or new inference','wordingcorrection':'wording correction','descriptivePathA':'descriptive Path A','currentlayout':'current layout','statisticaltest':'statistical test','allnamed':'all named','canonicalnotebook':'canonical notebook','noPASScommit':'no PASS commit','PASScommit':'PASS commit','no candidate/manifest/PASScommit':'no candidate/manifest/PASS commit','NoOffice':'No Office','allPage':'all page','16VERIFIED':'16 VERIFIED','0VERIFIED':'0 VERIFIED','0complete':'0 complete','0provencomplete':'0 proven complete','0pagesreviewed':'0 pages reviewed','0currentpages':'0 current pages','all49administrative':'all 49 administrative','source/claim':'source/claim'}
for name in ['FORMAT_AUDIT.md','FINAL_MANUSCRIPT_QA.md','REFERENCE_VERIFICATION_REPORT.md','REFERENCE_CLAIM_AUDIT.md','DECISIONS.md','FILE_PROVENANCE.md','CLAIM_EVIDENCE_MATRIX.md']:
 p=R/name;text=p.read_text(encoding='utf-8-sig')
 marker={'DECISIONS.md':'## Phase6 decisions','FILE_PROVENANCE.md':'## Phase6 working-only','CLAIM_EVIDENCE_MATRIX.md':'## Phase6 reference/claim'}.get(name)
 prefix=''
 if marker:prefix,text=text.split(marker,1);text=marker+text
 for a,b in sorted(fixes.items(),key=lambda x:len(x[0]),reverse=True):text=text.replace(a,b)
 p.write_text(prefix+text,encoding='utf-8')
print('Current audit summaries made readable; numerical strings, URLs and hashes unchanged.')
