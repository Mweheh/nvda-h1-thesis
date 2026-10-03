# Phase 6R v3 appendix-list local review — 2026-10-03

Scope: delegated local-only review under the existing research workflow. Latest user attachment a3befedd-d425-41f1-ab4a-8b91769e8ca6 read; existing local faculty audit/extracted guide and current numbered DOCX XML inspected. Existing v2 appendix-page text evidence reused. No external bibliography/reference research, web research, additional agents, Word actions, manuscript/source/PDF/model/Git edits. Only this note written.

## Actual state and precise authority

Current active numbered DOCX SHA: `cbec22e8a07eee6cbf0cf89b075ba608872e86510a14aa1d2f0d4e0c5c640fb2`. V2 PDF SHA previously verified: `e14addda8183920d995245c7846e6ccba37de0f9e983ca08fb39aa3491eca4a9`.

In the v2 PDF, physical pages60,61,62start appendices1,2,3and have no printed page labels. The appendix section's header/footer parts are empty. Word still has underlying logical continuation pages6,7,8. A PAGEREF reads those logical page values; it does not infer “no page number” merely because the page's header/footer is empty.

Current dedicated appendix-list field is:

`TOC \t "Phase6R Appendix Entry;1" \h \z`

It has three native entries and page locators6,7,8. Main field `TOC \o "1-3" \h \z \u` additionally contains FOUR appendix-related entries: LAMPIRAN6and appendices1/2/3with6/7/8. In this snapshot, cached main entries are p150–153and dedicated entries p187–189; actual source headings are p901LAMPIRAN(Heading2) and p902/p904/p906(Phase6RAppendixEntry). These paragraph indexes are read-only locators, not permanent IDs.

Exact existing local authority: `logs/phase6_sop/20_Panduan Skripsi 2017-rev2.txt`:

- P399, section5.1.14: appendix list contains number, title and page location; titles/page values correspond to the appendix.
- P497, section5.4: each appendix begins on a new page with its number and title.
- P500: “Lampiran tidak diberi nomor halaman.”
- The guide's appendix-list example P833–844has number/title entries without a page column; the prior `FACULTY_SOP_AUDIT.md` records P399/P500as an internal rule conflict.

The user's new instruction expressly requires the list to agree with what a reader sees and prohibits changing global page-number design. The specific appendix rule plus actual printed absence and official example support title/number-only appendix entries with no displayed page-number locator. This is a documented resolution for this localized repair, not proof that both contradictory clauses are literally satisfied. Faculty interpretation remains an existing unknown; do not invent new digits or another appendix prefix.

## Recommendation: native suppression, not arbitrary locators

**Final displayed page labels for appendix1,2,3: none.** Retain all three exact titles and their native destination links. Remove only their displayed page-number columns/leaders through native field behavior. Do not replace6/7/8with60/61/62, V-6/V-7/V-8or invented dashes/numbers; those would not match a printed page label. Do not print new numbers on the appendices, alter chapter section numbering, or hand-edit cached result text.

Smallest dedicated-list candidate: retain the current locale-aware custom-style mapping and add the native TOC no-page-number level switch:

`TOC \t "Phase6R Appendix Entry;1" \n "1-1" \h \z`

All three mapped entries are level1in this dedicated field, so suppression is local to that list. The existing semicolon separator in the style mapping must be preserved. Source styles/headings and actual appendix page design remain unchanged. Parent must verify native regeneration yields exactly three linked title entries with no6/7/8and no orphan leaders; these are proposed field instructions, not results this reviewer executed.

Main TOC requires separate handling of its LAMPIRAN parent plus all three appendix entries. Adding `\n "2-3"` to the entire existing main field is unacceptable: it would suppress page numbers for every ordinary level2/3chapter subheading. Simply removing the dedicated list's numbers does not resolve the main TOC's four misleading locators.

### Most isolated main-TOC design without style changes

Use two adjacent native TOC fields within the existing main contents block, restricted to two stable source bookmarks:

1. Main-matter bookmark covers the source document from its start up to, but excluding, the actual LAMPIRAN source heading. Existing main switches plus `\b Phase6RMainMatter` preserve the same chapter/subheading/front-matter collection and native page references.
2. Appendix bookmark covers the actual LAMPIRAN heading through the final appendix content. The adjacent second field uses the same source selection switches with `\b Phase6RAppendices` and `\n "1-3"`. It generates the four current appendix-related entries, with their native links and no page-number locators.

Candidate fields:

`TOC \o "1-3" \h \z \u \b Phase6RMainMatter`

`TOC \o "1-3" \h \z \u \b Phase6RAppendices \n "1-3"`

The bookmark split occurs at the real appendix heading, not at a hardcoded PDF page count, TOC-result row or arbitrary character boundary. This keeps all body headings, outline properties, visual styles and section design intact. Source bookmarks are invisible metadata; rendered TOC layout must still be checked for an extra blank row, orphaned title or altered indentation. It changes the main contents block's field representation, not its content identity. Word's TablesOfContents collection may gain one member; validation must reconcile the authorized scoped split rather than enforce an obsolete count of2. Do not duplicate the four appendix entries or add a second visible DAFTAR ISI heading.

This is a bounded technical candidate using standard native field switches. No new external verification was performed under the LOCAL ONLY constraint. Its exact behavior in the installed Word version must be proved on a disposable copy before applying to the candidate; no claim of native success is made here.

### Alternatives and scope limits

A single-field main TOC can use hidden TC entries with the per-entry no-page-number flag, but it also needs careful exclusion of the original four heading-derived entries to avoid duplicates. That would introduce additional hidden fields and change isolated heading collection/style metadata; it is broader than the bookmark split and risks repeating the previous TC collection problem. Do not choose it merely to keep a fixed collection count.

Excluding appendices entirely from the main TOC while retaining the dedicated appendix list is another narrower display option, but it removes four currently populated contents entries. That should be an explicit editorial decision, not silent disappearance during repair. The scoped split preserves those entries and therefore better matches the user's request to fix localized locator disagreement.

## Native acceptance evidence required

- Dedicated appendix list: exactly the three original titles, each linked to its corresponding real source heading, no displayed page locator.
- Main TOC: all previous non-appendix titles/page labels retained; LAMPIRANand the three appendix titles present exactly once with no page locator.
- Appendix pages: still unnumbered; individual new-page headings/content preserved.
- Ordinary main/front page labels and TOC/figure/table page references unchanged except legitimate localized repagination.
- All source paragraph text, fonts, spacing, margins, scientific tables/formulas, diagrams and frozen results preserved.
- Refresh and actual PDF QA, not cache surgery; any count/layout change explained by the authorized localized edits.

Latest user instruction now explicitly permits unresolved supervisor/institutional items (baseline1.5spacing, inherited headings and five-chapter organization) to remain separate approval items rather than be silently normalized or automatically treated as visual-release defects. This supersedes broader interpretations in earlier review notes. No new administrative/institutional approval or new blanket requirement is inferred.

No manuscript changes or native test were performed by this reviewer. Recommendation is ready for parent's disposable native validation; the six-local-defect task and overall Phase6Rgate remain with the main agent.
