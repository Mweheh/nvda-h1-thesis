from pathlib import Path
import json,re,hashlib,subprocess
from collections import Counter
R=Path('E:/Thesis');L=R/'logs';load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'));V=load(L/'phase6r_v2_validation.json');Q=load(L/'phase6r_v2_pdf_qa.json')
assert all(V['checks'].values()),'Preservation check failed; do not declare audit complete.'
notes={1:'One cover and one intended UNSRI logo; title readable; no duplicated title page; no printed page number.',2:'Approval page readable; ii centered below. Exam date and signature fields remain administrative placeholders.',3:'Declaration readable; iii below; no accidental BAB prefix. Plagiarism percentage/signatures remain unverified.',4:'Motto/persembahan and start of foreword readable. Large inherited gap before foreword; heading followed by prose, not orphaned.',5:'Foreword continuation readable; v below; inherited continuation, no duplicated paragraph block.',6:'English ABSTRACT readable, one paragraph and keywords. Existing heading appearance retained; vi below.',7:'Indonesian ABSTRAK readable, one paragraph and keywords; vii below.',8:'TOC populated. Long2.1.2 title touches II-1 locator without a visible leader/space: minor list-layout defect.',9:'TOC continuation populated, chapter-prefixed destinations visible; no duplicated entries/broken field code.',10:'TOC continuation populated. Appendix logical locators6/7/8 have no matching printed appendix labels; interpretation unresolved.',11:'List of Figures populated:12 entries, readable chapter-prefixed destinations, no duplicates.',12:'List of Tables populated:13 entries, readable chapter-prefixed destinations, no duplicates.',13:'List of Appendices populated:3 distinct entries. Locators6/7/8 are unprinted Word logical values, not physical60/61/62.',14:'BAB I opening readable; I-1 bottom center; chapter title intact.',18:'I-5 short closing paragraph and chapter-boundary whitespace; inherited layout, not new page inflation.',19:'BAB II opening readable; II-1 bottom center; heading and formula symbols intact.',23:'II-5 substantial bottom whitespace before large LSTM figure; inherited figure placement, not global spacing drift.',24:'Verified LSTM cell diagram readable;15-edge gate/cell topology, arrows and symbols intact; caption/source credit present.',28:'Verified Random Forest diagram readable; bootstrap trees and random feature selection per split visible; caption/source credit present.',30:'II-12 KerasTuner prose has literal missing boundaries: hasiltersebut and efisiensiataukonfigurasi. Confirmed in DOCX XML. Earlier RMSE/MAE word-space repairs display correctly.',34:'Table2.1 readable, borders/content intact; II-16 printed; chapter-end flow sane.',35:'BAB III opening readable; III-1 bottom center; canonical H+1 contract intact.',36:'Canonical research workflow diagram readable, arrows/counts/isolation intact; caption/source present. Whitespace belongs to a large diagram page.',37:'Data preparation and Table3.1 readable; sample counts unchanged.',38:'Ordered25-feature table and explanatory prose readable; no clipped cells/content.',39:'Canonical sample/scaling explanation readable; Table3.3 caption moved with whole table to next page.',40:'Table3.3 is whole and readable with caption/header/borders; model-selection prose follows.',41:'Table3.5 begins with caption/header and3rows; remaining2rows continue next page.',42:'Table3.5 continuation has repeated header but no continuation caption. Table3.6 begins and then splits after10rows. Cells readable, but continuation-caption rule unmet.',43:'Table3.6 final2rows have repeated header but no continuation caption. Evaluation formulas/symbols remain readable.',44:'III-10 contains only two trailing prose lines at top; excessive new page-tail whitespace from local table reflow. Local flow defect remains.',45:'BAB IV opening readable; IV-1 bottom center; frozen experiment scope intact.',46:'Tables4.1/4.2 readable; numerical configurations unchanged.',47:'Table4.3 frozen metric values readable, no clipping/border loss; evaluation prose intact.',48:'Frozen result figures4.1(actual/prediction) and4.2(RMSE/MAE) readable; captions present.',49:'Frozen result figures4.3(MAPE) and4.4(R2) readable; captions present.',50:'Frozen result figure4.5(DA) readable; origin-aligned DA explanation intact.',51:'Persistence table and frozen result figure4.6(error distribution) readable; baseline clearly labelled.',52:'Table4.5 now whole with caption/header/borders. Frozen result figure4.7(error over time) readable.',53:'Table4.6 now whole with caption/header/borders. Frozen result figure4.8(calendar groups) readable.',54:'IV-10 interpretation and limits readable; no significance or forced-winner claim.',55:'BAB V opening readable; V-1 bottom center. Conclusions readable;5.2 has following prose before page break.',56:'Limitations/suggestions readable, no orphan heading or duplicated paragraph block.',57:'Bibliography begins on dedicated page; entries readable, hanging layout intact; no duplicated block.',58:'Bibliography continuation readable; long URLs/entries wrap within margins. Oktaviani entry continues DOI/access lines on59.',59:'Final bibliography page readable; DOI/access continuation at top belongs to preceding entry. No source entry lost or duplicated.',60:'Appendix1 starts separately with LAMPIRAN heading, readable archive/data-source explanation; no printed appendix page number.',61:'Appendix2 starts separately; readable model-selection archive description. Inherited blue heading appearance retained; no printed number.',62:'Appendix3 starts separately; code excerpt readable, H+1/diagnostic-only target contract intact. No unexpected blank terminal page or printed number.'}
issues={8:['TOC title/locator spacing at2.1.2 needs local repair'],10:['Appendix list locator interpretation unresolved'],13:['Appendix logical6/7/8 do not match visible page labels'],30:['Missing word spaces: hasiltersebut; efisiensiataukonfigurasi'],41:['Table3.5 splits to42; continuation caption absent there'],42:['Table3.5 continuation lacks caption; Table3.6 splits to43'],43:['Table3.6 continuation lacks caption'],44:['New near-empty page contains only two trailing lines']}
def label(p):
 if p==1 or p>=60:return 'none'
 if p<14:return ['ii','iii','iv','v','vi','vii','viii','ix','x','xi','xii','xiii'][p-2]
 for s,e,r in [(14,18,'I'),(19,34,'II'),(35,44,'III'),(45,54,'IV'),(55,59,'V')]:
  if s<=p<=e:return f'{r}-{p-s+1}'
for item in Q['pages']:
 p=item['page'];item.update(visually_reviewed=True,printed_label=label(p),review_note=notes.get(p,'Body text, headings and any equations on this page are legible; no clipping, duplicated paragraph block, isolated caption, broken symbols or unexpected internal audit prose observed.'),issues=issues.get(p,[]),visual_result='ISSUE_REMAINS' if p in issues else 'REVIEWED_NO_NEW_CRITICAL_DEFECT')
Q.update(status='PHASE_6R_FAIL',visually_reviewed_pages=62,all_pages_visually_reviewed=True,review_method='Every page PNG at110dpi viewed at original resolution in31 labelled two-page pairs; no sampling. Text/XML/hash checks supplement, do not replace, visual review.',release_gate_pass=False)
(L/'phase6r_v2_pdf_qa.json').write_text(json.dumps(Q,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
page_rows='\n'.join(f"| {p['page']} | {p['printed_label']} | {p['visual_result']} | {p['review_note']} |" for p in Q['pages'])
growth_rows='\n'.join(f"| {x['region']} | {x['old_pages']} | {x['new_pages']} | {x['delta']:+} | {x['classification']} — {x['evidence']} |" for x in V['page_growth'])
current='''# Phase 6R current state — FAIL after complete v2 visual QA (2026-10-03)

Phases1–5 remain frozen. Manual Word export v2 is verified: user-observed Word62 / PDF62; EVERY physical page1–62 visually reviewed. Count agreement is not release acceptance. No manuscript changes in this continuation, no reference research rerun, model execution, scientific-evidence changes or Phase7. NOT sidang-ready.

Actual printed chapter prefixes now PASS the explicit local P150–154 rule: I-1..I-5, II-1..II-16, III-1..III-10, IV-1..IV-10, V-1..V-5. Front ii..xiii; opening chapter labels bottom center and others upper right. The previous XML-cache-only chapter-prefix failures are superseded by this actual PDF evidence.

Remaining release blockers: Tables3.5/3.6 continuation captions absent (pages42/43; local P195–197); missing word spaces on30; new two-line page44; minor TOC2.1.2 title/locator contact on8. Appendix-list logical6/7/8 interpretation remains unresolved, and unchanged1.5 spacing/themed headings are not proof of institutional compliance with the general double-spacing/TNR rules. Five-chapter supervisor approval remains explicitly unresolved.

Preferred numbering candidate is working/SKRIPSI_MASTER_NUMBERED_WORKING.docx, but NO final canonical promotion/release. Both user-authorized working variants remain preserved pending gates. Current other working version is the post-repair62-page intermediate, not the original59-page snapshot; the original59-page DOCX remains logs/phase6r_before_visual_repairs.docx and its original PDF is preserved. No competing final canonical is introduced.

Manual Word save changed numbered DOCX byte hash from validated candidate79beacda... to cbec22e8...; all paragraph texts/table values/math/style definitions/visible media remain unchanged. Only approved Heading1 numbering metadata differs from the59-page baseline style definitions. All125 protected files,7 added inputs and eight frozen result image hashes pass. No global font/spacing drift explains growth: +1 BABIII local table flow, +1 bibliography start, -1 removed blank, +2 separate appendices = +3. The resulting two-line page44 is still a local regression.

One cover/logo, both abstracts, all four populated lists, four validated methodology diagrams and eight frozen results reviewed. Tables3.3/4.5/4.6 are now whole. Administrative state unchanged:0 verified complete,11 unknown template statuses,29 user actions,9 provisional conditional requirements. Approval/signature/date/plagiarism evidence remains unverified.

No release DOCX/PDF/manifest created, no Phase6R final commit/staging/push. Private GitHub backup remains the Phase5 committed history; audit findings do not validate science. See FINAL_MANUSCRIPT_QA_RECOVERY.md and logs/phase6r_v2_validation.json. Phase7 not started.
'''
report=current+f'''
## Artifact identities and preservation

| Artifact | SHA-256 |
|---|---|
| logs/phase6r_manual_word_export_v2.pdf | {V['sha256']['pdf_v2']} |
| working/SKRIPSI_MASTER_NUMBERED_WORKING.docx | {V['sha256']['numbered_docx']} |
| working/SKRIPSI_MASTER_WORKING.docx, preserved current intermediate | {V['sha256']['preserved_working_docx']} |
| logs/phase6r_before_visual_repairs.docx, original59-page source | {V['sha256']['original_59_page_docx']} |
| logs/phase6r_manual_word_export.pdf, original59-page export | {V['sha256']['pdf_v1']} |

Word62 is the user's live export confirmation, independently matched to62PDF pages. DOCX app.xml Pages=1 is stale and is not used as a live count. V2PDF Creator/Producer is Microsoft Word LTSC. All {len(V['checks'])}/{len(V['checks'])} deterministic preservation/pagination checks pass; these are not visual/institutional PASS gates.

## Gate results

| Gate | Result / evidence |
|---|---|
| All-page visual inspection | COMPLETE62/62, every PNG viewed, not sampled. Page-level record below. |
| One cover / logo | PASS1cover,1intended UNSRI logo, no duplicate title page. |
| Approval / declaration | Visually sane; administrative placeholders and signatures unverified. |
| ABSTRACT / ABSTRAK | Readable single-paragraph abstracts and keyword lines on6/7. |
| TOC |57populated entries; chapter locators visible and main destinations match. Minor title/locator contact on8; appendix references unresolved. |
| List of Figures |12populated distinct entries, readable; actual figures verified. |
| List of Tables |13populated distinct entries, readable; actual tables verified. |
| List of Appendices |3populated entries.6/7/8 are unprinted logical continuation values, not physical60/61/62 or printed labels. NOT destination-label PASS. |
| Chapter numbering | Explicitly supported by local2017guide P150–154, verified visually and text for all46main pages. No front BAB prefixes; no printed appendix numbers per P500. |
| Styles | No unexpected global drift versus recovered baseline; Heading1 font/size/spacing unchanged. Inherited themed headings/1.5 spacing remain, with institutional deviations unresolved. |
| Tables | All13table contents readable, rows/borders intact. Short3.3/4.5/4.6 repaired.3.5/3.6 still need continuing captions per P195–197; FAILinstitutional layout gate. |
| Methodology diagrams |4/4 scientific/code consistency PASS, allrendered with arrows/symbols/credits/captions intact: LSTM24, RF28, workflow36, sliding39. No obsolete Antigravity image in use. |
| Frozen result figures |8/8 intact, exact embedded byte hashes and order verified; readable on48–53. |
| Body / equations |91OMML formulas unchanged and readable; missing spaces on30 and excessive local tail44 remain. No duplicated paragraph block/clipped body/critical orphan heading observed. |
| Bibliography | Existing corrected entries intact, readable57–59; DOI continuation across58/59 disclosed. No bibliography research rerun. |
| Appendices | Three separate starts60/61/62, no blank terminal page; list-number interpretation still needs institutional resolution. |
| Protected scientific/source evidence |125protected +7added sources match, no mutations. Added diagram.zip hash recorded separately. |
| Release / manifest / commit |NOTCREATED: any remaining visual/institutional blocker means FAIL under user gate. |

## Exact59 to62 page accounting

| Region | First PDF physical pages | V2 physical pages | Net pages | Classification / observed cause |
|---|---|---|---:|---|
{growth_rows}

Total +1 +0 +1 -1 +2 = +3 (unchanged1–34 add0). Bibliography content is not counted twice: the old BABV-plus-bibliography region54–57 contains4pages; the new55–59contains5. The fixed start moves bibliography off the last conclusions page. Content remains the same. Table3.3's whole-table move causes chapterIIIreflow; the two-line tail44 is an UNINTENDED FORMAT REGRESSION requiring local correction, although its cause is explained. No global spacing/font change caused growth.

## Numbering selection decision

Evidence: formal local P150–154explicitly requires Roman chapter plus Arabic page, with chapter restarts and distinct opening-page placement; v2PDF prints them correctly. All-page QA now has unresolved visual/institutional defects.

Alternative A: non-numbered/plain version. Preserve current other working version and original59-page source; its absent/plain chapter prefixes do not satisfy the explicit local rule.

Alternative B: chapter-prefixed page numbering. Implements the rule and preserves fonts/spacing, but its current PDF has the blockers above.

Decision: B is preferred for numbering; final canonical selection/release is WITHHELD because v2 does not pass all required gates.

Reason: technical numbering success and62/62count match cannot override remaining table/text/page-flow/institutional defects.

Consequences: neither working file overwritten or moved; rejected-alternative archive/promotion deferred. No competing final canonical manuscripts or independently edited release copies created. Supervisor approval of five chapters stays unresolved as requested.

Status: PHASE6RFAIL; release/manifest/final commit/push withheld; Phase7notstarted.

## Every-page visual evidence

Physical PDF page numbers below are distinct from printed labels and Word logical appendix numbers. Images rendered110dpi and inspected at original resolution in31two-page pairs. Text/XML inspections supplement visual evidence. REVIEWED_NO_NEW_CRITICAL_DEFECT describes the page itself, not institutional or whole-manuscript approval.

| PDF page | Printed label | Page result | Observations |
|---:|---|---|---|
{page_rows}

## Evidence and remaining work

- logs/phase6r_v2_pdf_qa.json:62page-level manual observations, PDF metadata and reviewed flags.
- logs/phase6r_v2_validation.json:actual hashes,21deterministic checks,132protected source identities,91math formulas,13embedded image hashes and exact page-growth regions.
- logs/phase6r_v2_local_numbering_review.md:local-authority review only, no renewed reference research.
- logs/phase6r_v2_pdf_text.txt:extracted62pageblocks used for destination/caption checks.
- FACULTY_SOP_AUDIT.md and ADMIN_READINESS_CHECKLIST.md:existing institutional/administrative issues;0complete/11unknown/29action/9conditional remain.
- logs/phase6r_v2_git_verification.json and logs/phase6r_git_status_v2_final.txt:local/remote checkpoint and uncommitted recovery state (captured after report writes).

Next work requires narrowly correcting the identified defects and resolving inherited institutional interpretations within authorized scope, then a corresponding new native Word PDF and every-page QA. This continuation completes the requested validation/report, not a PASS release. No model training/tuning, results changes, Phase7, final commit or new push performed.
'''
old_report=R/'FINAL_MANUSCRIPT_QA_RECOVERY.md';snapshot=L/'phase6r_recovery_report_before_v2_qa.md'
if not snapshot.exists():snapshot.write_bytes(old_report.read_bytes())
old_report.write_text(report,encoding='utf-8')
for name in ['PROJECT_STATE.md','FILE_PROVENANCE.md','FORMAT_AUDIT.md']:
 p=R/name;t=p.read_text(encoding='utf-8-sig');block='<!-- PHASE6R CURRENT -->\n'+current+'\n<!-- END PHASE6R CURRENT -->'
 if '<!-- PHASE6R CURRENT -->' in t:t=re.sub(r'<!-- PHASE6R CURRENT -->.*?<!-- END PHASE6R CURRENT -->',lambda m:block,t,count=1,flags=re.S)
 else:t=block+'\n\n'+t
 p.write_text(t,encoding='utf-8')
prov=R/'FILE_PROVENANCE.md'
with prov.open('a',encoding='utf-8') as f:f.write('\n\n## V2 audit identities —2026-10-03\n\n'+ '\n'.join(f'- {k}: `{h}`.' for k,h in V['sha256'].items())+'\n\nCurrent numbered byte-hash change is the user manual Word save; semantic table/text/math/style/image checks all pass against the previously validated candidate. No manuscript edited in this continuation. Phase5parent remains fb972a16de9e606f6fceae062527b62a5d56460c; no Phase6Rcommit/release. Frozen predictions5436dd4b1d9e5bf50fdcecbcac9619c7458d14b0e5c5bbc78b7479cc8ce2120a and metrics55efb0883a0165f1ad592f4dcbeef21a353cb0ce670d3ffdff0b596ce745c69c unchanged. Exact full source hashes in logs/phase6r_v2_validation.json.\n')
decision='''

## Phase6R v2 all-page gate and numbering decision —2026-10-03

Evidence
- Word62/PDF62match; EVERY62pages reviewed. Formal local P150–154 requires chapter prefixes and actual v2 labels comply.21preservation/pagination checks pass;125protected +7added source inputs unchanged.
- Remaining defects: missing Table3.5/3.6 continuation captions, two missing word boundaries on30, new two-line44 and minor TOC title/locator contact. Appendix logical6/7/8 and inherited spacing/headings require institutional interpretation. No supervisor five-chapter approval established.

Alternatives
- Alternative A: preserve non-numbered/plain working version as final. Fails explicit chapter-prefix rule.
- Alternative B: select chapter-prefixed working version immediately because numbering/counts work. Would bypass remaining visual/institutional gates.
- Prefer B for numbering, retain both working variants and withhold final promotion/release until defects and interpretations resolve.

Decision
- Prefer B for numbering only; PHASE6RFAIL. Do not overwrite/move manuscripts, create release/manifest, stage/final-commit/push, or beginPhase7.

Reason
- Local rule establishes numbering choice; all-page QA establishes remaining blockers. Count agreement and preserved styles do not prove institutional compliance.

Consequences
- No competing final canonical version created. Historical original59-page snapshot distinguished from current preserved62-page intermediate. Explained +3growth does not excuse the local two-line tail. Administrative/supervisor approvals remain unresolved.

Status
- VALIDATION COMPLETE62/62 / RELEASE BLOCKED / PHASE6RFAIL / PHASE7NOTSTARTED.
'''
with (R/'DECISIONS.md').open('a',encoding='utf-8') as f:f.write(decision)
with (R/'PHASE6_RECOVERY_CHANGESET.md').open('a',encoding='utf-8') as f:f.write('\n\n## V2 continuation: validation only —2026-10-03\n\nCompleted full62-page native-PDF review, exact59-to62accounting, local numbering authority comparison and source/scientific preservation. No manuscript/source/model/results edits. Only logs and current audit/provenance/decision/state reports updated. Remaining defects documented in FINAL_MANUSCRIPT_QA_RECOVERY.md; no release/manifest/commit/push. See logs/phase6r_v2_validation.json and page-level QA.\n')
print('REPORTS_SAVED; visual62/62; PHASE6RFAIL; no manuscript edits/release/commit/push',flush=True)
