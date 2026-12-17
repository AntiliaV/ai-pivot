# Site design and writing guide

*For the pacing explorer website ("Verifying agreements to pace AI"). Read it before changing the site's text or pages; add to it when Antilia makes a new choice. Each rule records a choice she has made at least once, with the reason, so it is not re-litigated. Started 17 December 2026.*

## 1. Who it is for and what it must do

- Readers are policy people new to pacing verification. The test for the whole site: someone in the pacing circle opens it and knows at once what it does and what it is for.
- The site is organised in three levels: pacing proposals, the rules a proposal imposes, and the tools that can verify each rule. New material goes at the level it belongs to.
- **It is built to grow**, and every design choice is tested against growth: would it still work with twice the proposals, rules and tools? Nothing in the text or the layout may depend on how many there are today. Adding a proposal must mean one paragraph, one row in each proposals table, one chart point and one column in the reliance table; adding a tool one mapping, one data entry and names in the rules table; adding a rule one row. The known weak point is any table with one column per proposal (the reliance table): when it stops fitting a screen, move it to the tool pages ("which proposals rely on this tool") rather than shrink it.

## 2. Writing

1. **Say what is new, not what the reader can see.** Never restate in words what a chart or table shows. A table's caption and column headings replace its introductory sentence.
2. **No hedges in the body.** Do not qualify a claim with "our reading", "not the authors'", "to be confirmed", "a working list" or similar. The appendix says once, for all classifications, that they are ours. Uncertainty that changes what a reader should do goes in the body as a fact ("none of these tools observes which techniques a run uses"); uncertainty about our own judgement does not.
3. **Do not say what is not covered.** The site describes what it contains. Gaps are recorded in the trackers, not shown to readers.
4. **No hard-coded counts.** Write "the tools", "the proposals", not "five tools". Avoid "the first two … the remaining three". The exception is a count that belongs to the thing described (Amodei's five principles; five-point meters).
5. **Plain language, short sentences; mechanisms spelled out.** As in the rest of Antilia's writing. Prefer "the ledger counts chips, so a cap on chips can be checked" to "the ledger enables compute governance".
6. **Every sentence has a source.** Site text is copied from `Website text.md`; scores and justifications from the background mappings. The validator fails otherwise. Change the drafting file first, then the data.
7. **Her text is her text.** Wording Antilia supplies (the executive summary) is kept verbatim; slips are listed for her, never corrected unasked.
8. **Neutral voice.** "We" for the authors; never "you" to the reader, except in the three policy questions, which are the reader's own words.

## 3. Layout and format

1. **Order of the main page:** title; executive summary box; numbered sections (01 Introduction; 02 Pacing proposals; 03 What kind of verification does each proposal entail?; 04 Verification interventions; 05 the package explorer; 06 Appendix). Section numbers and the contents list must agree. Subsections have bold run-in titles (h3): in 02, "Pacing proposals considered", "Strategic differences between proposals", "Invasiveness differences between proposals"; in 03, "What each proposal says and leaves unsaid", then the two summaries (rules, then tools).
2. **Executive summary:** a boxed block under the title (pale green fill, dark green border), two paragraphs, then the three policy questions as flat, full-width rows, each a link to its section.
3. **Headings never balance their line breaks** (`text-wrap: balance` is not used). Titles run to the full width of the text column.
4. **Boxes are flat and full width**, one per row (tool cards, policy questions). No tall boxes dividing the page into columns.
5. **Legends list one entry per line.**
6. **Tables and the figure on the main page are numbered** ("Table 1 · Title", "Figure 1 · Title"), in page order. The caption is a single small, centred line in the sans-serif face, **just above** the table or figure, for tables and figures alike (settled 17 Dec 2026: above, not underneath). A caption is never a subsection title: the subsection has its own heading, and the caption names what the table shows, not the subsection's name. No sentence introduces a captioned table; the caption and the column headings do that. Tool pages and the appendix key are not numbered.
7. **Cells with several items are bulleted**, each item starting with a capital; group labels inside a cell ("Part 1", "Part 2") sit above their bullets, not among them. In the drafting file and the data the items are separated by "; "; the page renders the list. Column titles are written as the reader's question or choice where that reads naturally ("How to handle software progress", "Keep or remove the physical capacity to accelerate").
8. **Tool names in tables are links** to the tool's page.
9. **Charts show the data as a list where it is read as one** (the proposals in each cell of Figure 1 are bullets).
10. **Colours:** the existing palette only (ink, paper, line, muted, link, the greens of the badges and the summary box). Badges: dark green for the strongest category (Core), pale green for the middle (Partial), dashed for the weakest (Option), a dash for none.
11. **Nothing external:** no libraries, fonts or network requests; nothing stored in the browser.
12. **Scrolling hint on wide tables** reads "Scroll →", nothing longer.
13. **One font family for body text and interface** (the sans-serif stack), the serif for the title, section headings and the first paragraph of the introduction only. Tables, captions, legends, cards and the package explorer are all sans-serif.
14. **A subsection follows one pattern:** bold heading (h3), at most one sentence of setup, then the caption and the table or figure, then at most one paragraph of what stands out. The proposals list is the exception: collapsible entries with an "Expand all" control.
15. **Tables:** shaded header row; the first column sticky when the table scrolls sideways; wide tables scroll inside the page with the hint "Scroll →"; tool names link to the tool's page.
16. **Scores** are shown as five-point meters with a word (Low … High, Light … Heavy), never as bare numbers; clicking a meter opens its justification and the rubric row it was scored against.
17. **Defined terms** are marked with a dotted underline and explained on hover or tap; the glossary is the single list of them.
18. **The package page** keeps this order: the tools (chain and cards); the list for adding or removing tools by hand; what this package establishes; why this package; who would work around it (by actor, with reasons); what it asks for; blind spots (routes only); how this was worked out (collapsed, and left out when the tools were picked by hand); copy as text. Its choices (rule or proposal, priorities, limit, tools picked by hand) travel in the address, nothing is stored in the browser.
19. **Appendix** blocks ("How we score", "Glossary") are collapsed by default and open for printing.
20. **Summaries that rank are computed, not written, and show a fixed number of rows** (`topN` in the data, 5). The tools most core across proposals are ranked from the centrality matrix; the most popular rules from the count of proposals that impose them. The source tables hold every row; the page shows the top. This is how a per-proposal or per-tool table stays readable as the site grows.
21. **A rule-to-mechanism table draws the link.** Where a proposal names the verification for a rule, an arrow leads from the rule to a dark-green pill with the mechanism in the proposal's own terms; where it names none, the arrow runs on to a dashed "Checks?" box in the last column. No Core/Partial/Option brackets in that table, and no mapping to our tools: it records what the text says.
22. **Tool pages:** no "Tool n of N" line and no tool switcher; the breadcrumb and the previous/next links are the navigation. Section order: Introduction; Overview (only the two flat full-width boxes, What it achieves and What it costs); Contribution to pacing; Expected behaviours; Failure scenarios; Regulatory burden; Sources.
23. **What a package establishes is shown rule by rule** (added 17 Dec 2026 with the builder's second version; not yet reviewed by Antilia). One table per rule, headed by a computed count ("Training pause: 3 of 5 established"); with more than three rules in scope the tables are collapsed. Each row is one thing that must be established, with its kind in small grey text; a status badge (dark green Established, pale green Supported, dashed Open: the three badges of rule 10); the tools, each with its condition or note in brackets; and what stays open. Tools outside the package that would change a row are named in small grey text under it. The page's own vocabulary is "establishes" and "supports"; "verifies directly" is no longer used for a tool, because no tool verifies a whole rule.
24. **Table 3's last two columns are computed** (agreed 17 Dec 2026), from the same tables and for all the tools on the site taken together: "What the tools establish" (a count in bold, "3 of 5 parts"; the tools that establish a part, as links; a small link "Part by part →" to the package page for that rule with every tool ticked) and "What stays open" (the parts no tool establishes, as bullets). Adding a tool or a rule changes the table without anyone editing it.

## 4. Process

- Text lives in `Website text.md`; scores in the background mappings; everything else is the repository's data files. Change the source, copy to the data, run `python3 tools/validate_data.py` and `node js/builder.tests.js`, look at the pages, commit. Antilia pushes.
- The tables of what must be established for each rule (section 6 of `Website text.md`) are the only place that says which tools bear on a rule. The rules table in the drafting file has three columns (rule, meaning, proposals); nothing about tools is written there.
- Classifications (the rules table, chart positions, routes, Core/Partial/Option cells) are judgement calls. Make them, mark nothing in the body, record them in the appendix line, and list them in `Backlog.md` for Antilia and Ernest to check.
- Before a change that touches more than one section, re-read this guide.
