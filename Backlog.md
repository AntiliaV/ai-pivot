# AI Pivot: Backlog (what's left to do)

*The only home for outstanding work. When an item is finished, delete it here and, if it is worth remembering, add a dated line to `Decisions.md`. Rules: `CLAUDE.md`, "The two-tracker rule".*

**Tags.** Path: `grantmaking` · `governance` · `econ` · `evals` · `general` (useful for several). Priority: `core` (needed for the path she is leaning towards, or committed to) · `if-time`. Untagged items are folder hygiene. *Tags were first set by Claude on 27 October 2026 from her notes; Antilia may re-tag.*

*Seeded on 27 October 2026 from her transition-plan note, her to-do note, the call notes with Nowe (7 Oct) and Tom (13 Oct), and the pacing project's call notes (14 and 21 Oct). Both notes are now in `Archive/`.*

------------------------------------------------------------------------

## Deadlines

| Date | What | Path | Status | Source of the date (checked) |
|----|----|----|----|----|
| **Early–mid Jan 2027** | **Gavin Leech's pacing "megapaper"**: assesses all pacing proposals in circulation, possibly with interactive tools; about eight contributors, including Ernest. Not hers to deliver, but Ernest wants the verification work solid enough to feed into it, and his near-term ask is the MVP (Backlog §1.1). | `governance` | Ernest's ask is in §1.1 | Ernest's DM, 11 Dec 2026 (read 17 Dec) |
| Late Nov 2026 | LENS Academy intermediate courses. Tom: new, quality unknown, low bar, worth trying. | `general` | Not checked | Her transition plan |
| Opens ~Dec 2026 | SPAR Spring 2027 (part-time research projects with a mentor). The previous round's applications were open for three weeks. | `evals` `governance` | Watch for the opening | sparai.org: "Spring 2027 applications open around December" (27 Oct 2026) |
| Dec 2026 or 2 Feb–6 Mar 2027 | MARS (part-time research programme, Cambridge; has a governance track). Her plan says 2 Feb–6 Mar 2027; the saved `MARS.pdf` says the next cohort (MARS VI) runs in December 2026, with an expression of interest. | `governance` | **Dates disagree: to check** | Her transition plan; `MARS.pdf` (saved July 2026) |
| Next cohort | BlueDot Frontier AI Governance and BlueDot Technical AI Safety. She didn't apply for the 26–31 Oct intensives and plans to apply for the next cohort. Her note: don't do the BlueDot project. Nowe recommends the governance course, and the technical course only for grantmaking. | `governance` `grantmaking` | Dates not found (BlueDot's course page didn't load) | — |
| **Mar 2027** | **MATS Residency, next intake window** (Bridge track: for people moving into AI safety from an adjacent field). What it asks for: `0. Inputs & context/2. Programmes & fellowships/MATS Residency — application requirements (checked 2026-10-27).md`. | `general` | Skipped the Winter 2027 intake; prepare for this one | MATS Residency apply page (27 Oct 2026) |
| 4 Apr 2027 | EA summit in Brussels (from Tom). | `governance` | Not checked | Call with Tom, 13 Oct |
| Apr 2027 | Talos Network fellowship 2027 applications close (programme August 2027 to March 2028). Tom: 70% of fellows stay in the field; AI safety knowledge matters more than specific experience; EU citizens tend to be favoured; show interest. | `governance` | Not checked | Her transition plan |
| May, Jun or Sep 2027 | ML4Good bootcamp, governance track, France. Her note: may be equivalent to MARS. Its form says AI-written applications are rejected. | `governance` | Not checked | Her transition plan; the saved autumn 2026 form |
| 30 Aug–4 Sep 2027 | BlueDot Context week 2027. | `general` | Not checked | Her transition plan |
| Next round | IAPS AI Policy Fellowship (three months, fully funded). The Spring 2027 round closed on 27 Sep 2026. | `governance` | Watch for the next round | opportunitydesk.org listing (27 Oct 2026) |
| No date | School of Moral Ambition. | `governance` | Not checked | Her transition plan |
| Rolling | AI Office (European Commission) general expression-of-interest survey. Tom: the Office plans to grow from about 70 to 110 staff, mixing permanent posts and contract agents; contract agents are hired quickly, without the competitions. | `governance` | Not done | Call with Tom, 13 Oct |

------------------------------------------------------------------------

## 1. Own projects

### 1.1 Pacing project: verification vs invasiveness `governance` `core`

With Ernest Lo and Charles Dillon; at least one day a week. The project's conversation is in the pacing.tech Slack (#q12 and the DM with Ernest; `CLAUDE.md`, "Slack"). Call notes: `3. Own projects/Pacing — verification vs invasiveness/1. Notes & call notes/Call notes.md`. *Rewritten on 17 Dec 2026 from the Slack record. The October items (map one procedure end to end; draft the output format) are done: six background mappings and the public explorer site exist.*

**Pacing explorer MVP (Ernest's ask, DM 11 Dec; built 17 Dec, logged in `Decisions.md`).** Left to do:

- **Push the three site commits** in GitHub Desktop (Push origin); that publishes the new version. GitHub Desktop may first say it cannot find the repository, because the folder moved up one level: click Locate and choose `~/Developer/verifying-pacing-agreements`.
- **Check Claude's classifications** on the site, with Ernest: the Verifies / Helps / — cells of the rules-by-tools table, the five positions on the "Where the proposals sit" chart, and the `routes` field per tool (which routes to more capable AI each reaches). Also confirm that part 2 of Amodei's essay makes capability evaluation Core in his column (which moved it to rank 2).
- **Reply to Ernest's 11 Dec message** with what changed (unanswered as of 17 Dec). Two of her 10 Dec questions are also still unanswered by him: what he meant by linking the methods in the tools to his articles (the site now has an empty per-tool "long-form article" link waiting for his addresses), and how he can contribute to the public repository.
- Open question for the MVP: the package page has both "What to expect from the other side" (the trailing state's response per tool, with reasons) and "Blind spots" (routes no tool reaches; every actor expected to work around the package, without reasons). Claude's recommendation (17 Dec): merge into one list of who would work around the package, by actor, with the reason; keep the routes line under Blind spots. Antilia still deciding.
- Chart (Figure 1): keep as is, add a fourth step on the x-axis (pause vs stop), or move Building the Pause Button to "limits"? Claude recommends keeping it. Antilia still deciding.

**Her own five points (DM, 10 Dec 2026), with Ernest's answers (11 Dec):**

1. Show how representative the five chosen proposals are. Done on 17 Dec as a 3 × 3 chart (how far a proposal slows the frontier × who it binds), in place of a soft-to-hardcore spectrum. Ernest's wider point stands: many current proposals are US bills; a workflow that quickly analyses any new proposal would remove the need to justify the choice (see "Later" below).
2. Align with Rethink Priorities' five policy strategies (their note is in `0. Inputs/`). Done on 17 Dec as the rules section (six rules: Rethink's five, with "approved training" added and "deployment lag" widened to release gating) and a rules-by-tools table. Ernest doubts Rethink's list is comprehensive: the list is marked as a working one; extend it as proposals are added.
3. Amodei's part 2 essay. Done on 17 Dec: one entry covering both essays, part 1's three steps kept on their own; capability evaluation is now Core in his column. To confirm with Ernest.
4. Refine the package builder. Done on 17 Dec (rule to verify, what it asks for, blind spots, copy as text); further refinements as Ernest reacts.
5. Make the policy scoring less arbitrary. Partly done on 17 Dec: the rubric row now appears under every score, and the site's README explains how a score is produced (rubric → mapping → validator) so a reader or an AI scorer can follow it. Still open: how taxonomy construction and policy scoring are done in other projects.

**Later (Ernest, 11 Dec): an AI workflow that ingests a proposal, lists its rules or strategies, and records whether it names verification mechanisms or leaves them unsaid.** For both the verification work and the megapaper. `core (provisional)`: Ernest asked for the MVP first.

- Research plan readings still open (section 3, verification, monitoring and enforcement): Wasil et al. (2024) in full (the executive summary is read), and optionally Ansari (2026). `if-time`

### 1.2 AI character evaluation: altruism in AI agents `evals` `if-time`

If-time while the pacing project comes first (Antilia, 27 Oct): keep the contacts and ideas warm; build it once the pacing output is secure.

- Hear back from the Kellogg x FLock.io Oxford Research Awards (statement submitted 26 Oct; decision date unknown).
- Contact Edmund (Oxford AI Safety Initiative), who works on character evaluations.
- Find and contact organisations working on AI character evaluations (her note: "I'm not sure there are any").
- Her model-specs note (`1. Notes & call notes/Model specs and evaluation ideas.md`) lists ideas to develop: experimenter demand effects and the Lucas critique as frames for evaluation awareness, a table of designs that reduce demand effects, and the questions of whether prosociality is desirable and whether it can be evaluated outside controlled experiments.

### 1.3 Ecosystem map `general` `if-time (provisional)`

Map the AI safety landscape: the organisations working on AI and on AI safety, and her own considered views on each. Starting material: four photos of an org chart in `3. Own projects/Ecosystem map/0. Inputs/`. *Claude's suggestion, not hers: this is close to what grantmakers do (forming views on organisations), so it could double as a test of the grantmaking path.*

### 1.4 Blog and website `general` `core (provisional)`

- Build her website. Her signalling ideas: forecasts and how they relate to her theory of change; comparing economics and AI; an online reading list with dates and her take on each.
- Write a reflection post for each week of BlueDot reading.
- Send her articles and views to Nowe for review (Nowe offered).

------------------------------------------------------------------------

## 2. Learning

- Coursera, The Economics of AI (University of Virginia), in her own time. Course page: `0. Inputs & context/3. Courses & reading lists/Course pages/`. `econ` `if-time`
- From her transition plan, two lines to clarify: "Start with evaluations first", and "OpenAI foundations → effect that AI is going to have on the economy". *What these refer to isn't clear from the note.* `evals` `econ`
- LENS Academy and the next BlueDot cohorts: see the deadlines table.

------------------------------------------------------------------------

## 3. Networking

- **Talk to grantmakers** through the BlueDot Slack (Coefficient Giving, CEA, Longview, BlueDot), and compare her skills with what they say matters (Nowe, 7 Oct). `grantmaking` `core`
- Ask the people in the pacing working group who work at Coefficient Giving about grantmaking (Nowe, 7 Oct). `grantmaking` `core`
- Get involved with Successif (career support for AI policy). `governance`
- Follow up the European Commission participant contact (her note; *who this is isn't clear from the note*). `governance`
- Brussels: the Brussels AGI collective and EPC (European Policy Centre) Brussels, from Tom. `governance` `if-time`
- Contact the Oxford Martin AI Governance Initiative about research collaboration (its "Open problems in frontier AI risk management"). `governance` `if-time`
- Book a call with 80,000 Hours to brainstorm next steps (her plan: start of the application phase, November). `general`

------------------------------------------------------------------------

## 4. Path decision

- Optional test of grantmaking: run an AI safety grantmaking workshop herself, teaching others how to make grants; BlueDot could support it with a rapid grant (Nowe, 7 Oct). `grantmaking` `if-time`

------------------------------------------------------------------------

## 5. Folder hygiene

- Rename the two screenshots Claude couldn't read: `3. Own projects/AI character evaluation/0. Inputs/Screenshot 2026-09-27 at 20.10.08.png` and `0. Inputs & context/3. Courses & reading lists/Readings/Screenshot 2026-09-10 at 08.06.03.png`.
- Empty `Archive/_to_delete/` from the Finder when ready (old empty folders and notes-app subfolders from the reorganisation, two `.Rhistory` files).
