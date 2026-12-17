# Site design and writing guide

*For the pacing explorer website ("Verifying agreements to pace AI"). Read it before changing the site's text or pages; add to it when Antilia makes a new choice. Each rule records a choice she has made at least once, with the reason, so it is not re-litigated. Started 17 December 2026.*

## 1. Who it is for and what it must do

- Readers are policy people new to pacing verification. The test for the whole site: someone in the pacing circle opens it and knows at once what it does and what it is for.
- The site is organised in three levels: pacing proposals, the rules a proposal imposes, and the tools that can verify each rule. New material goes at the level it belongs to.
- It is built to grow: more proposals, rules and tools will be added. Nothing in the text or the layout may depend on how many there are today.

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

1. **Order of the main page:** title; executive summary box; numbered sections (01 Introduction, then proposals, how central each tool is, rules, tools, package explorer, appendix). Section numbers and the contents list must agree. Subsections have bold run-in titles (h3): in the proposals section, "Pacing proposals considered", "Strategic differences between proposals", "Invasiveness differences between proposals".
2. **Executive summary:** a boxed block under the title (pale green fill, dark green border), two paragraphs, then the three policy questions as flat, full-width rows, each a link to its section.
3. **Headings never balance their line breaks** (`text-wrap: balance` is not used). Titles run to the full width of the text column.
4. **Boxes are flat and full width**, one per row (tool cards, policy questions). No tall boxes dividing the page into columns.
5. **Legends list one entry per line.**
6. **Tables and the figure on the main page are numbered** ("Table 1 · Title", "Figure 1 · Title"), in page order, and the caption is a single small, centred line in the sans-serif face, just above the table or figure. A caption is never a subsection title: the subsection has its own heading, and the caption names what the table shows. Tool pages and the appendix key are not numbered.
7. **Cells with several items are bulleted.** In the drafting file and the data the items are separated by "; "; the page renders the list.
8. **Tool names in tables are links** to the tool's page.
9. **Charts show the data as a list where it is read as one** (the proposals in each cell of Figure 1 are bullets).
10. **Colours:** the existing palette only (ink, paper, line, muted, link, the greens of the badges and the summary box). Badges: dark green for the strongest category (Core), pale green for the middle (Partial), dashed for the weakest (Option), a dash for none.
11. **Nothing external:** no libraries, fonts or network requests; nothing stored in the browser.
12. **Scrolling hint on wide tables** reads "Scroll →", nothing longer.
13. **One font family for body text and interface** (the sans-serif stack), the serif for the title, section headings and the first paragraph of the introduction only. Tables, captions, legends, cards and the package explorer are all sans-serif.

## 4. Process

- Text lives in `Website text.md`; scores in the background mappings; everything else is the repository's data files. Change the source, copy to the data, run `python3 tools/validate_data.py` and `node js/builder.tests.js`, look at the pages, commit. Antilia pushes.
- Classifications (the rules table, chart positions, routes, Core/Partial/Option cells) are judgement calls. Make them, mark nothing in the body, record them in the appendix line, and list them in `Backlog.md` for Antilia and Ernest to check.
- Before a change that touches more than one section, re-read this guide.
