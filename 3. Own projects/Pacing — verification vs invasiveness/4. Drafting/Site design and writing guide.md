# Site design and writing guide

*For the pacing explorer website ("Verifying agreements to pace AI"). Read it before changing the site's text or pages; add to it when Antilia makes a new choice. Each rule records a choice she has made at least once, with the reason, so it is not re-litigated. Started 17 December 2026.*

## 1. Who it is for and what it must do

- Readers are policy people new to pacing verification. The test for the whole site: someone in the pacing circle opens it and knows at once what it does and what it is for.
- The site is organised in three levels: pacing proposals, the rules a proposal imposes, and the mechanisms that can verify each rule. New material goes at the level it belongs to.
- **It is built to grow**, and every design choice is tested against growth: would it still work with twice the proposals, rules and mechanisms? Nothing in the text or the layout may depend on how many there are today. Adding a proposal must mean one paragraph, one row in each proposals table, one chart point and one column in the reliance table; adding a mechanism one mapping, one data entry and names in the rules table; adding a rule one row. The known weak point is any table with one column per proposal (the reliance table): when it stops fitting a screen, move it to the mechanism pages ("which proposals rely on this mechanism") rather than shrink it.

## 2. Writing

1. **Say what is new, not what the reader can see.** Never restate in words what a chart or table shows. A table's caption and column headings replace its introductory sentence.
2. **No hedges in the body.** Do not qualify a claim with "our reading", "not the authors'", "to be confirmed", "a working list" or similar. The appendix says once, for all classifications, that they are ours. Uncertainty that changes what a reader should do goes in the body as a fact ("none of these mechanisms observes which techniques a run uses"); uncertainty about our own judgement does not.
3. **Do not say what is not covered.** The site describes what it contains. Gaps are recorded in the trackers, not shown to readers.
4. **No hard-coded counts.** Write "the mechanisms", "the proposals", not "five mechanisms". Avoid "the first two … the remaining three". The exception is a count that belongs to the thing described (Amodei's five principles; five-point meters).
5. **Plain language, short sentences; mechanisms spelled out.** As in the rest of Antilia's writing. Prefer "the ledger counts chips, so a cap on chips can be checked" to "the ledger enables compute governance".
6. **Every sentence has a source.** Site text is copied from `Website text.md`; scores and justifications from the background mappings. The validator fails otherwise. Change the drafting file first, then the data.
7. **Her text is her text.** Wording Antilia supplies (the executive summary) is kept verbatim; slips are listed for her, never corrected unasked.
8. **Neutral voice.** "We" for the authors; never "you" to the reader, except in the three policy questions, which are the reader's own words.

## 3. Layout and format

1. **Order of the main page:** title; executive summary box; numbered sections (01 Introduction; 02 Pacing proposals; 03 What kind of verification does each proposal entail?; 04 Verification mechanisms; 05 the package builder; 06 Appendix). Section numbers and the contents list must agree. Subsections have bold run-in titles (h3): in 02, "Pacing proposals considered", "Strategic differences between proposals", "Invasiveness differences between proposals"; in 03, "What each proposal says and leaves unsaid", then the two summaries (rules, then mechanisms).
2. **Executive summary:** a boxed block under the title (pale green fill, dark green border), two paragraphs, then the three policy questions as flat, full-width rows, each a link to its section. Each row shows the question only, in bold, across the full width (Antilia, 19 Dec 2026); the sentence that used to sit beside it stays in `Website text.md` and is not shown.
3. **Headings never balance their line breaks** (`text-wrap: balance` is not used). Titles run to the full width of the text column.
4. **Boxes are flat and full width**, one per row (mechanism cards, policy questions). No tall boxes dividing the page into columns.
5. **Legends list one entry per line.**
6. **Tables and the figure on the main page are numbered** ("Table 1 · Title", "Figure 1 · Title"), in page order. The caption is a single small, centred line in the sans-serif face, **just above** the table or figure, for tables and figures alike (settled 17 Dec 2026: above, not underneath). A caption is never a subsection title: the subsection has its own heading, and the caption names what the table shows, not the subsection's name. No sentence introduces a captioned table; the caption and the column headings do that. Mechanism pages and the appendix key are not numbered.
7. **Cells with several items are bulleted**, each item starting with a capital; group labels inside a cell ("Part 1", "Part 2") sit above their bullets, not among them. In the drafting file and the data the items are separated by "; "; the page renders the list. Column titles are written as the reader's question or choice where that reads naturally ("How to handle software progress", "Keep or remove the physical capacity to accelerate").
8. **Mechanism names in tables are links** to the mechanism's page.
9. **Charts show the data as a list where it is read as one** (the proposals in each cell of Figure 1 are bullets).
10. **Colours:** the existing palette only (ink, paper, line, muted, link, the greens of the badges and the summary box). Badges: dark green for the strongest category (Core), pale green for the middle (Partial), dashed for the weakest (Option), a dash for none.
11. **Nothing external:** no libraries, fonts or network requests; nothing stored in the browser.
12. **Scrolling hint on wide tables** reads "Scroll →", nothing longer.
13. **One font family for body text and interface** (the sans-serif stack), the serif for the title and section headings only (the introduction's first paragraph is in the body font like the rest: Antilia, 19 Dec 2026). Tables, captions, legends, cards and the package builder are all sans-serif.
14. **A subsection follows one pattern:** bold heading (h3), at most one sentence of setup, then the caption and the table or figure, then at most one paragraph of what stands out. The proposals list is the exception: collapsible entries with an "Expand all" control.
15. **Tables:** shaded header row; the first column sticky when the table scrolls sideways; wide tables scroll inside the page with the hint "Scroll →"; mechanism names link to the mechanism's page.
16. **Scores** are shown as five-point meters with a word (Low … High, Light … Heavy), never as bare numbers; clicking a meter opens its justification and the rubric row it was scored against.
17. **Defined terms** are marked with a dotted underline and explained on hover or tap; the glossary is the single list of them.
18. **The package page** keeps this order: the mechanisms (chain and cards); the list for adding or removing mechanisms by hand; what this package establishes; what these choices cost (only when something is lost); why this package; who would work around it (by actor, with reasons); what it asks for; blind spots (routes only); how this was worked out (collapsed, and left out when the mechanisms were picked by hand); copy as text. Its choices (rules, the proposal they stand for, limits, conditions, priorities, mechanisms picked by hand) travel in the address, nothing is stored in the browser.
19. **Appendix** blocks ("How we score", "Glossary") are collapsed by default and open for printing.
20. **Summaries that rank are computed, not written, and show a fixed number of rows** (`topN` in the data, 5). The mechanisms most core across proposals are ranked from the centrality matrix; the most popular rules from the count of proposals that impose them. The source tables hold every row; the page shows the top. This is how a per-proposal or per-mechanism table stays readable as the site grows.
21. **A rule-to-mechanism table draws the link.** Where a proposal names the verification for a rule, an arrow leads from the rule to a dark-green pill with the mechanism in the proposal's own terms; where it names none, the arrow runs on to a dashed "Checks?" box in the last column. No Core/Partial/Option brackets in that table, and no mapping to our mechanisms: it records what the text says.
22. **Mechanism pages:** no "Mechanism n of N" line and no mechanism switcher; the breadcrumb and the previous/next links are the navigation. Section order: Introduction; Overview (only the two flat full-width boxes, What it achieves and What it costs); Contribution to pacing; Expected behaviours; Failure scenarios; Regulatory burden; Sources.
23. **What a package establishes is shown rule by rule** (added 17 Dec 2026 with the builder's second version; not yet reviewed by Antilia). One table per rule, headed by a computed count ("Training pause: 3 of 5 established"); with more than three rules in scope the tables are collapsed. Each row is one thing that must be established, with its kind in small grey text; a status badge (dark green Established, pale green Supported, dashed Open: the three badges of rule 10); the mechanisms, each with its condition or note in brackets; and what stays open. Mechanisms outside the package that would change a row are named in small grey text under it. The page's own vocabulary is "establishes" and "supports"; "verifies directly" is no longer used for a mechanism, because no mechanism verifies a whole rule.
24. **Table 3's last two columns are computed** (agreed 17 Dec 2026), from the same tables and for all the mechanisms on the site taken together: "What the mechanisms establish" (a count in bold, "3 of 5 parts"; the mechanisms that establish a part, as links; a small link "Part by part →" to the package page for that rule) and "What stays open" (the parts no mechanism establishes, as bullets). Adding a mechanism or a rule changes the table without anyone editing it.
25. **The builder's form follows the three policy questions** (added 18 Dec 2026; not yet reviewed by Antilia). First, across the full width, "Rules to verify": a menu "Start from a proposal" that ticks a proposal's rules, then one tick box per rule in two columns. Then, in two columns: the two limits (invasiveness for AI labs, burden on government; Any, Medium, Low); "Each mechanism must" (three conditions as tick boxes); "What matters most?" last, because priorities only decide among mechanisms that add evidence. Limits and conditions are hard; priorities are not.
26. **"What these choices cost"** is one sentence with two computed counts (all the mechanisms on the site, this package), then one bullet per part lost: the rule in bold, the part, the change of status in brackets, the mechanism that would restore it and why it is left out.

## 4. Process

- Text lives in `Website text.md`; scores in the background mappings; everything else is the repository's data files. Change the source, copy to the data, run `python3 mechanisms/validate_data.py` and `node js/builder.tests.js`, look at the pages, commit. Antilia pushes.
- The tables of what must be established for each rule (section 6 of `Website text.md`) are the only place that says which mechanisms bear on a rule. The rules table in the drafting file has three columns (rule, meaning, proposals); nothing about mechanisms is written there.
- Classifications (the rules table, chart positions, routes, Core/Partial/Option cells) are judgement calls. Make them, mark nothing in the body, record them in the appendix line, and list them in `Backlog.md` for Antilia and Ernest to check.
- Before a change that touches more than one section, re-read this guide.

## 5. Architecture and vocabulary agreed on 18 December 2026

*Antilia's redesign. Where a rule above says otherwise (the page order in 3.1, the ranked summaries in 3.20, Table 3 in 3.24, the form in 3.25), this section wins.*

1. **One word per level, everywhere:** proposal, rule, objective, verification mechanism, package. Not "tool", and not "intervention": the Agenda uses "intervention" for a pacing measure. The builder is the "verification package builder".
2. **Main page order:** title; executive summary; introduction (no number); 01 Pacing proposals and how to verify them; 02 Verification mechanisms; 03 Verification package builder; 04 Appendix.
3. **Section 01** has two subsections. "Explore proposals": a search box, three filters (how it handles physical compute; how it handles software progress; who it binds), a list of proposals to tick, then the descriptions of the ticked proposals. Nothing is ticked at the start, and the list itself stays closed until "Show all proposals" is clicked or a search or filter narrows it. "What kind of verification does each proposal entail?": the rule-to-mechanism table, one closed entry per ticked proposal, opened by a click like the descriptions.
4. **Section 02** has three subsections. "Verification mechanisms most core to the proposals": the ranked table, with columns for the ticked proposals only. "Strategic considerations": a short written note (to come). "Explore verification mechanisms": a search box, three filters (rule it helps verify; what it establishes; where it acts), one card per mechanism.
5. **A table that depends on the ticked proposals shows a dashed box when none is ticked**, saying where to tick. It is never shown empty.
6. **Anything not named in this architecture is off the main page:** the strategic-differences table, the chart of proposals, the rules table. Their content stays in `Website text.md` under "Kept for the filters and the builder" or under section 3, because the filters and the builder use it.
7. **The executive summary's policy questions** are the ones the site answers well, one door each: which mechanisms most proposals depend on; what verifying a proposal or bill would take and what stays unverified; what is given up when verification must be less intrusive or cheaper.
8. **The contents list shows subsections**, indented under their section, without numbers.
9. **Defined terms** have a dotted underline in the link colour, two pixels thick. No sentence tells the reader to hover or tap. The key words of the site (rule, objective, verification mechanism, verification package) are in the glossary.
10. **Captions are renumbered in page order:** Table 1 is the rule-to-mechanism table, Table 2 the ranked mechanisms.
11. **Filters are menus** ("Any", then the options), like "Start from a proposal" in the builder, in three columns above the list they filter. A proposal's box in the list shows its name only: no filter values, and no number in front of a ticked proposal's entry.
12. **"Strategic considerations"** sits between the ranked table and the mechanism explorer: a few paragraphs in Antilia's style, general enough to survive new proposals and mechanisms, each claim followed by its source (author and year), and a last small line listing the sources.
13. **The builder has two steps.** Step 1: the rules to verify (a menu "Start from a proposal", tick boxes with each rule's meaning under its name) and a menu "Who the rules would bind" (an agreement between states; one state's law), which a proposal sets when it is chosen. Step 2: "How much does each matter?", four sliders from 0 to 4 (assurance; low intrusiveness for AI labs; low cost for government; feasibility). No limits, conditions or priorities.
14. **The package page built from weights** shows, after the mechanisms and the list for ticking by hand, a table "Packages that no other package beats": one row per package, most assurance first, with its four measures in words and the share of all weights for which it would come first; the package shown above is marked, the others link to their own page. No single package is called optimal.
15. **Prose on the main page** (written on 18–19 Dec 2026 by a ChatGPT agent from Antilia's prompt, then edited by her; this replaces the minimum-prose rule of 18 Dec). Each of these places has a short text of its own: the introduction; the opening of sections 01, 02 and 03; above the proposal filters; above Table 1; above Table 2; "Strategic considerations"; above the mechanism filters. Each is a paragraph in `Website text.md` under its heading, a field in `data/interventions.js` and a check in the validator, so a new place needs all three plus one line in `js/app.js`. Claims in "Strategic considerations" no longer carry author and year in the text (her edit, which replaces that part of item 12); the line of sources under the note stays. The introduction's last sentence links *Pacing the Frontier* to the Agenda.

## 6. The package page as an assessment (19 December 2026)

*Built from a mock-up Antilia chose (a ChatGPT suggestion). It replaces rules 3.18, 3.23 and 3.26 for the package page.*

1. **Order of the page:** the assessment card (mechanisms, four measures, what they mean for the agreement, the principal unresolved issue, the key implementation requirement); what can and cannot be verified; what implementation requires; what alternative packages buy or give up; how sensitive the suggestion is to priorities; implications for the agreement; further detail, closed (why this package, who would work around it, blind spots, how it was worked out); print and copy.
2. **Nothing is written for a particular package.** Every sentence is assembled from data held per rule, per objective and per mechanism, so a new rule or mechanism changes the page without editing.
3. **Assurance is shown as a count with a bar in three parts** ("3 of 5 objectives established"), never as a percentage: it is not a probability of detection.
4. **The three statuses keep their three badges** (dark green, pale green, dashed). No red or amber. An objective that no mechanism on the site establishes carries the flag "No mechanism establishes it"; this stands in for "critical gaps", for which there is no data.
5. **No "you" in headings** (rule 2.8): "What this means for the agreement", not "your agreement".
6. **What implementation requires is listed by party**, in the executive summary's words (governments, AI developers, infrastructure providers) plus the parties to the agreement. The source is the table "What each mechanism asks of each party" in `Website text.md`, section 3: one row per mechanism, items separated by "; ", each drawn from that mechanism's page. Each item on the page names its mechanism. The scores stay one click away.
7. **Two alternatives are shown beside the package**, both taken from the packages no other package beats: the less intrusive one that keeps the most assurance, and the one with the most assurance. The difference is said in objectives that change status, not in points. The full list is one click away.
8. **Sensitivity to priorities** shows the share of all weightings for which each package comes first, and says so when another package comes first more often than the one shown.
9. **Implications are computed:** prerequisites (supporting measures and the conditions in brackets), what is not established under any package, what adding a mechanism would close, where new mechanisms are needed, what needs the verified state's cooperation, and how far the mechanisms verify each rule. "Possible changes to the rule" is not shown: the site holds nothing on how a reworded rule would be verified.
10. **The printed copy** opens every closed block and carries the page's address, which holds every choice.

11. **After Antilia's review of the page (19 Dec 2026), which wins over items 1, 5, 6, 8 and 9 where they differ:**
    - The page has no outer white box: it sits on the page background, and only the boxes inside it are white (the assessment card, the closed blocks, the tables).
    - The reader cannot change the mechanisms by hand. An alternative package can still be opened from the comparison table; it carries a link back to the suggested one.
    - The three status badges are explained inside "How to read this", one per line, after its text. They are not shown under the section title.
    - Each party in "What implementation requires" has a small line icon, in one colour, to the left of its name. The items do not name their mechanism.
    - The comparison section is called "Compare your options" and the package's column "Current verification package" (her wording; an exception to item 5).
    - There is no section on sensitivity to priorities, and the share of weightings for which a package comes first is shown nowhere.
    - "How to read this" sits at the top of the page, above the card: one sentence that says what an objective is, always shown, then the fuller text and the three badges behind a click. In the card, "objectives" is a defined term.
    - "Compare your options" holds the table and the closed list of packages only, with no text on what is gained or given up.
    - "Implications for the agreement" keeps the prerequisites, the research priorities and the negotiation priorities only.
12. **In section 03 of the main page**, the four dimensions (assurance, intrusiveness, cost, feasibility) are a bulleted list.

## 7. Links back

1. **A mechanism's page leads back to where the reader came from**, with their choices. Opened from a package, it shows "Back to the verification package" before "All mechanisms"; opened from the main page with proposals ticked, "All mechanisms" returns there with the same proposals ticked. The way back travels in the address and is kept when moving to the previous or next mechanism. A link back names its destination; none says only "Back".

## 8. Citations

1. **Citations are hyperlinks** (Antilia, 19 Dec 2026), in preference to author and year in brackets: link the words that carry the claim, or the title in a line of sources. A link goes to the source's own page, to the section where the source has one.

