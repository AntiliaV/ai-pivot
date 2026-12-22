# AI Pivot: Decisions and done log

*Append-only record of what was decided or done, and why. Newest first. At most five lines per entry: date · decision · why · what it touched. Rules: `CLAUDE.md`, "The two-tracker rule".*

*Seeded on 27 October 2026. Entries before that date are reconstructed from her notes; correct anything mis-stated.*

------------------------------------------------------------------------

### 2026-12-22 — The method agreed on 12 Nov archived; "Spares beneficial work" confirmed

Antilia's decisions. A word-for-word copy of the scoring method agreed on 12 Nov is in `Archive/` (`2026-12-22 — Pacing — scoring method agreed 12 Nov 2026 (replaced by the current method).md`), because `Scoring method.md` no longer holds it and the background mappings' "Step 1" tables still follow it. The site keeps the label "Spares beneficial work" for the Targeting criterion.

### 2026-12-22 — The method texts hold only the method in force, with no work in progress

Antilia's decisions. `Scoring method.md` now holds one method, called "the method": the method agreed on 12 Nov was removed from it (its text is in this repository's history, commit 4fdd480 and earlier; its scores stay in the background mappings), as were the list of changes from it, the tags not yet recorded and every "not yet". "How we score" on the site no longer says the scores are unchecked; so as not to imply a check, it no longer mentions the check at all. Status lives in the round records and the trackers (guide section 13, item 8).

### 2026-12-22 — The site shows the scores of the revised method; `Scoring method.md` rewritten to be read on its own

Antilia's decisions. The scores of the round of 22 Dec (five criteria, model's medians, no human check, method not yet agreed by the group) replace the earlier scores on the site, so that Ernest sees what the procedure produces; "How we score" says how they are made and that they are unchecked. `Scoring method.md` keeps both methods; Part 2 now stands alone, with terms, a worked example and what is unchecked; setting, scales and rules of use unchanged. Touched: `Website text.md`, site data, pages, validator, self-checks, `scoring.py` (new step `site`), guide section 13.

### 2026-12-22 — Public READMEs carry nothing dated; the scoring review is not published

Antilia's decisions. The READMEs of the public repository stay general introductions: no dated status and no account of which run happened when; an exception needs her agreement. The status paragraph was removed from `method/README.md` and its section on the model cut to one line. `Scoring criteria in other projects (review).md` was removed from the public repository as not helpful there; it stays in the drafting folder. It had been public since about 14:00 that day, and it remains in the repository's history.

### 2026-12-22 — Executive summary rewritten; passages stay private; proposal workflow also names Opus 5.6

Antilia's decisions. (1) The executive summary is her new text: it states the site's question and how it is answered, then gives the three policy questions as examples; the central question is in bold in the Introduction. (2) Passages quoted from sources stay out of the public repository (file, page and length only). (3) The proposal prompts and `proposals.py` name Claude Opus 5.6 for runs from now on; the frozen reading prompt's wording is unchanged, and the site's mapping still comes from the runs of 20 December, which reported Opus 5.5. (4) `CLAUDE.md` records the method folder as the one exception to keeping `4. Drafting/` private.

### 2026-12-22 — Decisions of 20 and 21 December that had not been logged (added after a check)

(1) 20 Dec, package page: the two sections on rules and on what can be verified became one, "Pacing rules split into verification objectives: what can and cannot be verified?", with rules that open and close (her sketch); for a proposal it gives two counts, all its rules and its main limits alone. (2) 20 Dec, declined: the one-page summaries by a collaborator and the one-page `AI 2040 Plan A.pdf` are left out of the proposal runs. (3) 20 Dec: prompt version 4 was tested and not put in force, because its status question gave different answers by kind of text. (4) 21 Dec, Figure 1: one bracket only, under verification mechanisms and verification package, labelled "Strategic considerations & tradeoffs"; she declined a bracket under the first three boxes and naming intrusiveness, cost and feasibility there. (5) 21 Dec, declined for now: trying the block prompt on a proposal not yet on the site.

### 2026-12-22 — Method folder published; scoring model fixed on Opus 5.6; fifth Methodology subsection

Antilia's decisions. (1) `method/` in the public repository now holds copies of the method documents, made by `tools/publish_method.py`, so that collaborators and readers can see how results are produced. Quoted passages and people's names are left out. This is an exception to the rule that nothing from `4. Drafting/` is published. (2) The scoring method names Claude Opus 5.6, the model the runs now report; the round of 22 December is the first under it. (3) Methodology gains "How strategic considerations and tradeoffs are analysed", and a one-sentence opening.

### 2026-12-22 — Revised scoring method run on all five mechanisms (trial; nothing changed on the site)

Antilia asked for the draft method to be run on the four mechanisms it had not been tried on. Done as the round of 22 December: four new evidence sheets (235 passages, all found word for word), 25 scoring runs, none flagged. Every run reported its model as `claude-opus-5-6`, where the method names Opus 5.5, so the ledger was scored again too; its robustness came out at 3, against 4 on 20 December. `scoring.py` now makes the prompts itself, and both scripts' passage check ignores a dash that ends a line. Still open: the human check, the group's agreement, and which model the method fixes.

### 2026-12-21 — Block prompt added to the proposal workflow; site title, sources and defaults changed

Antilia's decisions. (1) A second prompt (`Block prompt.md`, version 1) drafts a proposal's description, its Table 1 pairs and the centrality of each mechanism; the reading prompt stays frozen at version 6. Tested on the MIRI agreement and We Must Pace the Frontier: passages 39 of 39 and 24 of 25 found; mechanism values 4 of 5 and 5 of 5 the same as the site's. Drafts only; nothing put on the site. (2) Site title is now "Verifying agreements to pace frontier AI"; the appendix gains "Sources"; two proposals are ticked by default; the four key terms in Methodology are glossary terms, not bold; slips in section 03 corrected. Later the same day: Table 2 uses filled and half-filled marks; in section 04 the mechanisms come before the strategic considerations; the five figures are numbered and titled; the Introduction's last sentence is replaced by her four sentences on strategic considerations.

### 2026-12-21 — Proposals stored one record each; section 03 rewritten; five kinds of objective kept

Antilia's decisions. (1) Each proposal is one block in `Website text.md` and one record in the data; every table about proposals is built from them. Why: a proposal was entered by hand in about seven tables. The builder gives the same results as before for every proposal and rule (checked). (2) Section 03 follows her revision: "Implicit gaps in pacing proposals" (Table 1, always showing We Must Pace the Frontier and Hardwired Pause) and "Decomposing pacing proposals into pacing rules" (Table 2, a grid). (3) The five kinds of verification objective stay, justified from the IAEA and Baker et al.; Koopmanschap & Barten are left out of the general method as specific to chips. Also: chain drawing in the Introduction; highlight on "objectives" removed.

### 2026-12-21 — Main page: numbered "Introduction" and new "Methodology"; the package page loses its introduction

Antilia's decision and her text. The introduction is split into 01 Introduction (three paragraphs) and 02 Methodology (four subsections following the chain proposal → rules → objectives → mechanisms → package); the other sections become 03 to 06. Why: the key terms were explained on the package page, after the reader needed them. Touched: `Website text.md`, the site's data, page and validator, guide section 5. Same day: two grids added for the last two steps (her choice over a tree), three slips corrected, the sentence on added assurance and redundancy softened, the glossary's definition of verification mechanism aligned (it checks a verification objective), and a line on the package page pointing to Methodology. Not yet in: the paragraphs on how the objectives are derived.

### 2026-12-20 — Prompt version 6 in force and frozen; the site's mapping refilled from it

Antilia's decisions. Version 6 clarifies the coverage question (which actors a limit covers, not which training runs fall above a threshold) and when a ban above a threshold is a Compute cap. Why: under version 5 two entries turned on one run of three. Tested on the MIRI agreement and Hardwired Pause, then run on all five (15 runs); the three runs agree on 34 of 35 pairs. The prompt is now frozen: an entry found by one or two runs is reported, not chased with a new prompt. She also chose to keep "from the start" in the rule for a main limit, so AI 2040: Plan A shows one main limit (the pause). What changed on the site: `Proposal workflow/Runs/Summary of the runs of 2026-12-20 (prompt version 6).md`.

### 2026-12-20 — Prompt version 5 in force; the site's mapping refilled from it; one filter value changed

Antilia's decisions. Why version 5: under version 3 "main or secondary" was a judgement the runs did not make alike, and an option a text only raises was listed (Training pause for We Must Pace the Frontier). Version 5 asks three questions of fact per obligation (status, phase, coverage) and ties status to what the text recommends; tested on two proposals, then run on all five (15 runs). The mapping of proposals to pacing rules on the site now comes from it; what changed is in `Proposal workflow/Runs/Summary of the runs of 2026-12-20 (prompt version 5).md`. Also: AI 2040: Plan A is "Restricted" on software progress (the plan bans training practices agreed unsafe and limits algorithmic progress); We Must Pace the Frontier stays "Kept unconditionally" on physical compute.

### 2026-12-20 — Scope of a proposal's pacing rules; a seventh pacing rule; the site's mapping filled from the workflow

Antilia's decisions. Scope: the workflow records every pacing rule a proposal contains, marked main or secondary; the site lists main limits and what a proposal also contains; the builder ticks all of them. Why: Ernest asked for the list of a proposal's rules (DM, 11 Dec), and a package for a whole proposal should not understate what verifying it takes. Chip production cap added as a seventh pacing rule, with five verification objectives, because the limit recurs in four of the five proposals. The mapping of proposals to pacing rules now comes from prompt version 3 (15 runs; listed when all three runs find a rule, main when all three mark it so): `Proposal workflow/Runs/Summary of the runs of 2026-12-20 (prompt version 3).md` lists what changed.

### 2026-12-20 — Compute cap and Training pause reworded; workflow rerun on the five proposals

Antilia approved new wording for the two pacing rules, by what has to be verified: under a Compute cap training below the limit continues and the amount used is measured; under a Training pause there is no frontier training and it must be shown that chips are not training. Why: the first run showed the old wording did not separate a ban above a threshold. Rerun (prompt version 2, 15 runs): the MIRI agreement now matches the site; Building the Pause Button moves to Compute cap in the runs; the runs find more pacing rules per proposal than the site. The site's mapping of proposals to pacing rules is unchanged.

### 2026-12-20 — Everything AI-based for now; human checks start once the architecture is settled

Antilia's decision. Why: the project's architecture (site, scoring, proposal workflow) is still moving, and her time is the scarce resource. What it touches: the one human check of a scoring round and of the first proposal run are postponed (`Backlog.md`); differences between model runs and the site are settled by kind (a fact by the passage in the source, a definition by rewording and rerunning, a gap by a running list). First use: the site's "?" for the MIRI agreement's limit on training techniques was replaced from the passage on page 23.

### 2026-12-20 — Proposal workflow, version 1, built and tried on the MIRI agreement

Why: Ernest's point of 11 Dec that scope is best handled by an AI workflow able to read a new proposal. What: `4. Drafting/Proposal workflow/` in the pacing project (prompt, `proposals.py`, first run), agreed with Antilia. Three separate Opus runs list a proposal's obligations, the verification it names, the site's pacing rules it imposes and three filter values; the script confirms every passage in the source and sets the runs side by side for one human check. First run: every passage found; the filters match the site; the pacing rules differ on one (Training pause, not Compute cap). The site is unchanged.

### 2026-12-19 — Full names by default; "How we score" moves to the mechanism pages

Antilia set the default wording to "pacing rule", "verification mechanism" and "verification objective", the short forms being kept only where the context makes them obvious. Applied to headings, labels, the first mention in each block of text and the glossary's entries; her executive summary is untouched. "How we score" left the main page, which shows no scores, for each mechanism's page; its references to tables no longer on the main page were cut. The filters now show how many items each option would leave and grey out those that would leave none. Touched: site code and data; `Website text.md`; guide 5.1, 5.11 and 6.13.

### 2026-12-19 — Package page trimmed after Antilia's review

Removed at her request: the list for changing the mechanisms by hand; the section on sensitivity to priorities; and, under implications, what no package establishes, what adding a mechanism would close, and how far the mechanisms verify each rule. Also: no outer white box, the status badges explained inside "How to read this", an icon per party and no mechanism name per item, "Compare your options" with "Current verification package". On the main page the introduction's first paragraph takes the body font and the four dimensions in section 03 are bullets. Touched: site code and data; `Website text.md`; guide 3.13 and section 6.

### 2026-12-19 — Suggested-package page rebuilt as an assessment; citations become hyperlinks

Antilia chose a ChatGPT mock-up for the page the builder opens and asked for all of it. Built: an assessment card, coverage by rule, what implementation requires by party, two alternatives with what they give up or gain, sensitivity to priorities, implications for the agreement, and a print layout; the earlier sections are kept, closed. Claude's departures, each for lack of data or to follow the guide: assurance as counts, not a percentage; "no mechanism establishes it" in place of "critical gaps"; no "possible changes to the rule"; no "you"; no red or amber. New classification by Claude: the table of what each mechanism asks of each party. She also set citations as hyperlinks by default. Touched: site code, data and validator; `Website text.md`; guide sections 6 and 7.

### 2026-12-19 — Scoring procedure sized for one person: no second scorer, no blind pilot

Antilia is the only person working on the project for now, so the scoring procedure cannot require two people. Dropped from the draft: a second independent scorer, a blind pilot in which she would score a mechanism before seeing the model's runs, and a separate lab-side score for invasiveness. Kept: five blind runs of one model and one human check of every score. *Cost, stated in the draft:* nothing measures how far the model and a person agree, since she sees the model's score before judging. To revisit when the team has more capacity. Touched: `Scoring method.md` (draft revision, sections 4 to 6).

### 2026-12-19 — Scoring becomes AI-led: five blind runs of one model, one human check

Antilia decided that one model fixed in advance (Claude Opus 5.5) scores each mechanism in blind runs from a frozen evidence sheet, the runs are combined, and one person checks the result. *Why:* Ernest's message of 11 Dec asks for a method documentable "for Claude or whatever AI has to do the scoring", and a reproducible procedure needs fixed inputs and a kept record. She ruled out mixing two models and three independent human scorers. This replaces "three people score alone; Claude proposes no scores" (17 Dec). Claude's choices inside it: five runs, the median, confidence from their spread, every score checked. Touched: `Scoring method.md` (draft revision, section 4; not in force until Ernest and Charles agree).

### 2026-12-19 — Main-page prose by a ChatGPT agent kept; its redesign of the package page reversed

Antilia had a ChatGPT agent write the main page's prose from her prompt, then edited it: a five-paragraph introduction, an opening for sections 01 to 03, a short text above each table and each set of filters, and a rewritten "Strategic considerations" without author and year in the text (the line of sources stays). She kept it; Claude restored the link to *Pacing the Frontier* in the introduction. The same agent's redesign of the suggested-package page she did not like and had reversed; Claude checked that every file that draws or computes that page is identical to the last commit. *Why logged:* it replaces the minimum-prose rule of 18 Dec (guide 5.15), and the package page is still to be simplified. Touched: `Website text.md`, the site's data, validator and `js/app.js`.

### 2026-12-18 — Builder step 2: four weights, and the packages no other package beats

Built as agreed: every package is measured on assurance, intrusiveness, cost and feasibility; packages beaten on all four are dropped; the one with the highest weighted total is shown, with the share of all weights for which each would come first. *Why this form:* nothing is added up across mechanisms, so the 1-to-5 scores are only compared, and the page shows the alternatives instead of one "optimal" answer (in the Y-12 study equal weights gave a winner its authors rejected). The form's limits, conditions and priorities are gone; the setting is asked in step 1. "Strategic considerations" approved by Antilia and added to section 02. Not done, on purpose: removing "reaches the right actors" as a score, which waits for the rescoring.

### 2026-12-18 — New site architecture; "verification mechanism"; an optimiser is back in scope

Antilia redesigned the main page around three steps: explore and tick proposals (search and three filters; none ticked at the start), see what the ticked proposals say and which mechanisms they rely on, then build a package. Tables and figures she did not name (strategic differences, the chart, the rules table) leave the main page; their data stays for the filters and the builder. Vocabulary fixed at one word per level; "mechanism" chosen over "intervention" because the Agenda uses "intervention" 208 times for a pacing measure. **Reverses 17 Dec:** an optimiser over weights is now wanted, because assurance has a non-arbitrary measure (objectives established); it will show the packages no other beats, not one answer. Also: the setting becomes a step-1 question; "reaches the right actors" is dropped as a score; two cells of "What each mechanism requires" set to "Partly" pending Ernest. Stage 1 built.

### 2026-12-18 — Package builder: second increment, built against the three policy questions

Antilia asked whether the builder answered her three questions (a rule; a proposal or bill; a set of constraints). Assessment: the first mostly, the second only for the five listed proposals, the third hardly. She asked for all five fixes: several rules ticked at once, with proposals as presets (any bill can now be entered by hand); a burden limit beside the invasiveness limit; conditions from three facts per tool; the fit filter kept only for picked priorities; and a section saying what the choices cost in parts of each rule. *Why the fit filter was cut back:* someone asking about a rule has set no priorities, and the filter left out tools that add evidence. All five tools are "available now" in the mappings, so that condition filters nothing yet. Touched: site repository (120 self-checks), `Website text.md` (new table "What each tool requires"), the design guide.

### 2026-12-17 — Table 3: tool columns computed from the objectives; invasiveness change goes to the group as drafted

Antilia agreed to replace Table 3's two tool columns by computed ones: what all the tools together establish for a rule (count, tools, link to the part-by-part view) and the parts no tool establishes. *Why:* the objectives tables are then the only statement of which tools bear on a rule, so the home page and the package page cannot disagree, and a new tool or rule changes the table without editing. She also accepted the three choices of the first increment, and is comfortable taking the narrower definition of invasiveness (compliance effort moved to a tag) to Ernest and Charles as drafted. Touched: site repository, `Website text.md` (Table 3 now three columns), the design guide.

### 2026-12-17 — Package builder, second version: first increment built

The package page now reports, rule by rule, what a package establishes, only supports and leaves open, with conditions; a whole proposal can be chosen as the thing to verify; tools can be added or removed by hand; the text export carries it. Three choices made while building: (1) Table 3's tool columns were renamed and refilled from the objectives, because the old cells contradicted them for four rules ("directly verify" overclaimed); (2) a tool that establishes part of the chosen rule is included whatever its fit, after the old rule proposed, for release gating, a package without the only tool that establishes anything; (3) the two model-level lists are shown unmarked, as the guide's no-hedges rule requires, and listed for Ernest in `Backlog.md`. Fit-based selection is kept when no rule is chosen, until the scoring revision is agreed. Touched: site repository (data, builder, package page, validator, 102 self-checks), `Website text.md`, the design guide.

### 2026-12-17 — Scoring: revision package chosen and drafted (not in force)

Antilia chose, from the comparison with twelve other projects, one package to take to Ernest and Charles: one stated setting (an agreement between states); tags for facts; five defined levels per criterion, with published scales borrowed for readiness and invasiveness; three independent scorers, confidence read off their agreement; relevance to pacing replaced by the objectives mapping. Criteria are not split: eight criteria cost more than they add. *Why:* nobody else publishes undefined 1–5 scores, and in Hatz & Lundgren human checking changed 72 of 180 model-coded values. Two definitional changes follow from "one criterion, one thing": coverage is narrowed to targeting, and compliance effort leaves invasiveness for a tag. Touched: `4. Drafting/Scoring method.md` (draft section only; the agreed method and the site's scores are unchanged).

### 2026-12-17 — Objectives layer: five types; "established" in words with a condition

Accepted after review of the objectives draft: "Outcome" dropped as a type (the only one not in Baker et al. or Koopmanschap & Barten; its two uses became Compliance and supporting evidence on completeness); "established" stays in words and carries its condition, not the tool's detection score (one score per tool cannot describe several objectives, and the IPNDV paper warns against a single measure of confidence); one hidden-capacity tool proposed as the next addition, to be scored first under the revised method. The lists for release gating and for limits on AI improving AI are provisional until Ernest has read them. Touched: `4. Drafting/Verification objectives by rule (draft for review).md`.

### 2026-12-17 — Package builder, second version: scope agreed; objectives and scoring review drafted

Scope agreed after reviewing a ChatGPT brainstorm (a seven-stage "Verification by Design" platform): **in**, an objectives layer between rules and tools, an evidence-source field per tool, three entry points (a rule; a proposal; a set of constraints), manual selection of tools, a fuller text export; **out**, an optimiser and Pareto chart, a step-by-step wizard, any language model at run time, a 15–25 mechanism library before the objectives exist, a research roadmap, readiness tiers. *Why out:* with five tools an optimiser's thresholds would be as arbitrary as the scores it is meant to discipline, and the site is static by design. Drafted for review, both in `4. Drafting/`: `Verification objectives by rule (draft for review).md` and `Scoring criteria in other projects (review).md` (twelve sources; several read only in part). Touched: `Backlog.md`.

### 2026-12-17 — Pacing explorer: review round 4 (rule-to-mechanism table; ranked summaries; tool pages)

Section 03 renamed "What kind of verification does each proposal entail?" and restructured: a table that links each rule a proposal imposes to the verification the proposal itself names, with "Checks?" where it names none (no Core/Partial/Option brackets, no mapping to our tools); the rules section folded in as a ranked summary of the most popular rules, with the proposals that impose each; the centrality matrix shown as a ranked summary of the most core tools. Both summaries are computed on the page and show a fixed top five, agreed as the way these tables scale. Tool pages: no "Tool n of N", no switcher, overview reduced to the two flat boxes, expected behaviours its own section. The rule-to-mechanism cells and the "proposals that impose it" column are Claude's reading of the proposal texts. Touched: `Website text.md`, the guide, the public repository (one commit).

### 2026-12-17 — Pacing explorer: review round 3; package page sections merged; chart kept; Amodei part 2 filed

Applied Antilia's third round: the proposals section now has three subsections (proposals considered; a new table of strategic differences, filled by Claude from the proposal texts; invasiveness differences, the chart renamed); captions are small, centred, just above each table or figure; wide tables say "Scroll →". Decided to merge "What to expect from the other side" into one "Who would work around it" list by actor with reasons (Blind spots keep the routes), and to keep the chart as it is (four proposals at "stop on frontier training" is the selection, not an error). Saved Amodei's part 2 essay in the pacing project's `0. Inputs/*Readings/`. Touched: `Website text.md`, the guide, the public repository (one commit).

### 2026-12-17 — Pacing explorer: review rounds 1 and 2 applied; design and writing guide created

Antilia's review of the MVP applied in two rounds (executive summary box under the title; introduction numbered 01; no hard-coded counts; chart commentary cut; proposals table before the ranking, both with bulleted cells; one rules table with linked tool lists; flat full-width boxes; legends one per line; headings no longer balanced; numbered captions Table 1–3 and Figure 1; three qualifying passages cut; weighting rule and the "our classifications" line moved to one appendix paragraph). Created `4. Drafting/Site design and writing guide.md`, agreed with Antilia, recording each layout and wording choice with its reason, so future sessions do not repeat the same mistakes; pointed to from `CLAUDE.md`, the site README and the repository's private instructions. *Why:* the same formatting choices were being made twice, and the first draft restated charts and hedged in the body. Touched: `Website text.md`, the public repository (two commits), `CLAUDE.md`.

### 2026-12-17 — Pacing explorer MVP: all eight changes implemented (A–H); repository folder flattened

Implemented Ernest's ask (DM, 11 Dec) for a minimal version of the explorer, as agreed with Antilia: (A) a "Start here" block with three doors; (B) a rules section with a rules-by-tools table (Verifies / Helps / —), using Rethink's five strategies plus "approved training"; (C) a table of what each proposal says and leaves unsaid; (D) the builder takes a rule to verify and shows what the package asks for, its blind spots and a copy-as-text button; (E) the rubric row under every score and a README section on how a score is produced; (F) a 3 × 3 chart of where the proposals sit (how far they slow the frontier × who they bind); (G) Amodei's parts 1 and 2 merged, which makes capability evaluation Core in his column and moves it to rank 2; (H) an optional long-form-article link per tool, empty until Ernest supplies the addresses. Proposals and tools stay at five each; the ingestion workflow is deferred (Ernest asked for the MVP first). *Why:* Gavin's megapaper is due early–mid January, and Ernest's test is that someone in the circle opens the site and knows at once what it is for. Touched: `Website text.md` (new sections 2 and 5; section 6 was 5), the public repository (three commits, not yet pushed), `Backlog.md`. The rule cells, chart positions and routes are Claude's classification, to be checked by Antilia and Ernest. Also flattened `~/Developer/verifying-pacing-agreements/verifying-pacing-agreements/` into `~/Developer/verifying-pacing-agreements/` (the inner folder was the whole repository; the outer one held nothing else) and updated the two pointers.

### 2026-12-17 — Rethink material filed; pacing backlog rewritten from Slack; Slack section added to CLAUDE.md

Filed Rethink Priorities' note on the policies they will evaluate (pacing project `0. Inputs/`) and the email thread arranging the 27 Nov call (new talk folder); added Jack Malde, Kieran Keohane and Gavin Leech to `Contacts.md`. Rewrote Backlog §1.1 from #q12 and the DM with Ernest; deleted the October items as done (six mappings, the explorer site). *Why:* the Rethink work and the December exchange with Ernest had no trace in the folder. Added a "Slack" section to `CLAUDE.md` so sessions know where the project's conversation lives.

### 2026-11-27 — Call with Jack Malde (Rethink Priorities), with Ernest

Rethink is assessing the economic impact of ways the US could pace frontier AI (five policy groups; note in the pacing project's `0. Inputs/`). Outcome, from Ernest's summary in #q12: introductions only; they see the verification work as complementary and may need it later; collaboration likely as both mature. *Reconstructed on 17 Dec from Slack.* Touched: new talk folder, `Contacts.md`.

### 2026-12-08 — Pacing explorer: one public repository for the code; drafting stays private

The public repository `AntiliaV/verifying-pacing-agreements` is now the only copy of the site's code, including the self-checks, validator and README (reverses the 26 November split; no reason to keep them private). The drafting text and mappings stay private here; the validator reads their location, and the text the site leaves out, from a git-ignored settings file. *Why:* the private and public copies had already drifted, and three copies made every change ambiguous. Touched: both site folders to `Archive/` (agreed), pointer in `2. Code/README.md`, `CLAUDE.md`, `README.md`, the public repository.

### 2026-11-26 — Pacing explorer: redesign committed; shared as a public site

Committed the interface redesign made with ChatGPT (presentation only, plus a separate suggested-package page; package section retitled "What could a verification package include"). Decided to share the explorer as a public GitHub Pages site from its own repository, `AntiliaV/verifying-pacing-agreements` (in `~/Developer/`), holding only the site files; notes, tests, validator and screenshots stay private. *Why:* so Ernest and Charles can open it from a link; both are happy for it to be public. The public copy is refreshed by copying the site files across after changes. Touched: `2. Code/pacing-explorer-ui/`, `Website text.md`, the new repository.

### 2026-11-25 — Pacing explorer v2.4: site follows the new text and package rule

Implemented the 25 November decisions in the site: new introduction, tools introduction and package section; trade-off map and `chart.js` removed (`chart.js` to `Archive/_to_delete/`). The invasiveness limit now covers each tool's whole chain of supporting measures, so at Medium and Low the bandwidth cap is left out (physical chip inspection is Heavy). "Foundation" renamed "supporting measure"; validator reads dependency reasons from the Supporting measures list. *Why:* to match `Website text.md`. Touched: `2. Code/pacing-explorer/` (four commits).

### 2026-11-25 — Pacing website: trade-off map removed; stricter package rule; ChatGPT draft archived

Removed the trade-off map from the site (judged unhelpful). The package builder's invasiveness limit now also applies to supporting measures: a tool whose required support exceeds the limit is left out, with the reason given. New introduction and package text. The earlier ChatGPT version of the site and its rewritten text were moved to `Archive/` (it changed the content; a UI-only redesign is to replace it). Touched: `Website text.md`, `2. Code/pacing-explorer/`.

### 2026-11-23 — Pacing explorer v2.3: simpler, neutral page

Dropped readiness (all five tools are available now), the "Where it acts" tag and "(our inference)" labels from the site; neutral wording throughout ("we", never "you"); the Pacing Verification Atlas is not mentioned. *Why:* the review asked for a simpler, neutral page. Touched: `2. Code/pacing-explorer/`, `Website text.md`.

### 2026-11-23 — Pacing mappings: effectiveness reframed as relevance to pacing

Effectiveness now asks how many routes to capability progress the rule a tool verifies would close if fully respected, shown as "Relevance to pacing". *Why:* verification tools do not slow AI development themselves; the old wording penalised tools for only providing information. Ledger and inspections 2→3. Touched: `Scoring method.md`, the six mappings, `Website text.md`.

### 2026-11-22 — Pacing explorer website: version 2 built

Rebuilt the pacing explorer for five tools (FlexHEGs removed): a main page, five tool pages, and a validator that fails if site text, scores, stances, readiness or sources differ from `Website text.md` and the mappings. *Why:* a short site for policymakers whose every word and score traces to a source. Touched: `3. Own projects/Pacing — verification vs invasiveness/2. Code/pacing-explorer/` (four commits, not yet pushed). Open questions are in the session summary.

### 2026-11-22 — Pacing website: FlexHEGs dropped; Claude outputs folder moved

FlexHEGs removed from the pacing explorer website (its mapping stays in `4. Drafting/`). *Why:* the Pacing Verification Atlas does not rank it, and it is not yet available. The site now covers five tools, with a ranking table labelled as our own classification. Also moved the stray root `Claude outputs/` folder (Claude Code prompts v1–v2) into `Archive/Claude outputs/`, per `CLAUDE.md`. A duplicate of the style profile, added to the pacing project's `0. Inputs/`, moved to `Archive/_to_delete/` (identical to the canonical copy in `0. Inputs & context/5. About me/Writing style/`). The 17 v1 screenshots of the pacing explorer, no longer used by v2, moved to `Archive/_to_delete/`.

### 2026-11-22 — Pacing mappings: effectiveness scored by routes closed

Effectiveness is now scored by how many routes to frontier capability progress an intervention closes (Agenda §3.2: training compute, algorithms, post-training, elicitation), net of substitution, replacing the Case A compute-cap yardstick; each intervention also gets a lifecycle-stage tag (Agenda §3.1). *Why:* so that non-compute interventions can be compared, and new interventions or routes added later. Changed scores: capability evaluations 3→4, cloud metering 3→2. Touched: `Scoring method.md` and the six mappings in `4. Drafting/`.

### 2026-11-12 — Pacing mappings: common scoring method adopted

Adopted one method for all intervention scores: each intervention scored once against a common yardstick (a coordinated cap on frontier training compute, the Agenda's Case A), on anchored 1–5 scales, with invasiveness for labs (1–5) and readiness added. Scores shown to policymakers as meters with words, not raw numbers. *Why:* to make different tools comparable and the scores defensible. Touched: new `4. Drafting/Scoring method.md`; the scores tables in the three mappings.

### 2026-11-12 — Pacing mappings: incentive compatibility kept in words, not scored

Decided not to give incentive compatibility a 1–5 score. It stays verbal (cooperate, circumvent or undermine), stated for each of four actors: labs, chip and cloud firms, the leading state, the trailing state. *Why:* the same intervention draws opposite responses from different actors, so one number would mislead (reason to confirm). Touched: the scores tables in the three background mappings in `3. Own projects/Pacing — verification vs invasiveness/4. Drafting/`.

### 2026-10-27 — Pacing project: early to-dos done

Done by 27 Oct: read the Google doc on existing verification proposals, synced with Ernest, read the pacing.tech appendix questions (14 Oct call); chose the verification procedure to map (21 Oct call); read Baker et al. (2025) and Petrie et al. (2025).

### 2026-10-27 — Fortnightly refresh of the live transition plan

First `Live transition plan.png` built (source: `0. Inputs & context/Live transition plan (source).html`), and a scheduled task, "AI Pivot fortnightly transition plan refresh", set to run on the 1st and 15th of each month. It refreshes the plan if it hasn't been updated in the previous seven days.

### 2026-10-27 — Transition-plan and to-do notes archived

Their contents moved to `Backlog.md` (deadlines, to-dos), this log (what was done) and the live transition plan (the phases). Not carried forward: the 26 Sep–26 Oct preparation month (BlueDot readings), now past. Both notes are in `Archive/` with dated names.

### 2026-10-27 — Folder reorganised into the agreed layout

141 moves and renames, approved by Antilia. Changes from the first proposal: a separate `2. Programmes & fellowships/` folder (so `4. About me/` became `5. About me/`), and `Background/` + `Postings/` in each path folder. Archived: the partial 4-page print of *Pacing the Frontier* (the full 84-page PDF is kept: complete and cleanly readable) and the 5 Oct webarchive copies (newer saves from 26 Oct kept). Old empty folders went to `Archive/_to_delete/`.

### 2026-10-27 — Project set up on the DPhil project's model

`CLAUDE.md`, `README.md`, `Backlog.md`, `Decisions.md`, `Contacts.md` and `.gitignore` created; the style profile and writing sample copied from the DPhil project into `0. Inputs & context/4. About me/Writing style/`. Backup: private GitHub repository `AntiliaV/ai-pivot` through GitHub Desktop, audio and video left out. *Why:* to reuse the working rules that proved themselves on the thesis, with leaner trackers and a deadlines table.

### 2026-10-27 — At least one day a week on the pacing project

Antilia has committed to work on the verification vs invasiveness pacing project at least one day a week; it is her most significant involvement in the transition.

### 2026-10-26 — FLock.io research statement submitted

Submitted to the Kellogg x FLock.io Oxford Research Awards (£5,000): a systematic evaluation of altruism in frontier AI agents, adapting the dictator game. Frozen copy: `2. Applications/2026-10-26 — Kellogg x FLock.io — Oxford Research Awards/`.

### 2026-10-26 — Paths shortlisted

Deciding between AI safety grantmaking and EU AI policy and governance; AI economics research and model evaluation kept open for comparison.

### 2026-10 (by 18 Oct) — Did not apply to the October BlueDot intensives

Did not apply to the BlueDot Frontier AI Governance and Technical AI Safety intensives (26–31 Oct; applications closed 18 Oct), which were in her transition plan; plans to apply for the next cohort.

### 2026-10 (from 14 Oct) — Joined the pacing project, question 12

Working with Ernest Lo and Charles Dillon on question 12 of the pacing.tech appendices: the trade-offs between verification and invasiveness for different interventions. *Why:* recommended by Nowe on 7 Oct; some of the people already on it work at Coefficient Giving. First call notes: 14 Oct.

### 2026-09 — First courses and EAGx Oxford done

Completed the In-Depth EA Program, BlueDot Future of AI (own time) and BlueDot AGI Strategy (intensive, 21–25 Sep, facilitated by Nowe), and attended EAGx Oxford (25–27 Sep).
