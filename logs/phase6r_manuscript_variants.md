# Two working manuscript versions — user-authorized comparison

The user requested one version with chapter-number association and one preserving the current manuscript. No overwrite of the current manuscript occurred.

| Path | Role | SHA256 |
|---|---|---|
| E:\Thesis\working\SKRIPSI_MASTER_WORKING.docx | UNCHANGED current working manuscript | 23df49166bd52e9f427b85ecb876baac235bad8797d95c4f6b92a6fc647d6f2b |
| E:\Thesis\working\SKRIPSI_MASTER_NUMBERED_WORKING.docx | NUMBERED working variant; Heading1 numbering association only | 79beacda74e5df8146ab066f3698878163ec0611db0768f2c61a371781d82c23 |

Validation 143/143 PASS; new numbered copy exactly matches the previously native-refreshed candidate with217/217 scope checks. Only existing Heading1 numbering metadata differs; original fonts/spacing/alignment/scientific values/formulas/images remain preserved. Explicit numId0 keeps3front-matter headings unnumbered. Native TOC I-1 throughV-1 and LOF/LOT chapter locators pass. Numbered Word count62 is from the identical native candidate; final PDF rendering/printed-page prefixes remain unapproved.

First manual59page PDF remains unchanged in logs/phase6r_manual_word_export.pdf and is historical FAIL QA. It corresponds to neither current post-repair version for final release validation. No release copy/manifest, Phase6R PASS commit or Phase7. The unchanged variant remains the existing working path; use the separate numbered path for the next Word-native export and any later gated release selection.

## One manual export action

Open E:\Thesis\working\SKRIPSI_MASTER_NUMBERED_WORKING.docx in Microsoft Word; refresh all fields (Ctrl+A then F9, choose update entire table when prompted), save this numbered copy, and export ALL pages as Standard PDF to E:\Thesis\logs\phase6r_manual_word_export_v2.pdf. Close Word and report the displayed page count. Preserve the first PDF and unchanged DOCX.

This action is required because automated native PDF export already failed/hung; native Word opens/refreshes/saves normally. Do not retry the failed COM export workaround. EVERY page of the new PDF must be reviewed before final acceptance.
