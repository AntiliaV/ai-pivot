# Summary of the runs of 20 December 2026 (prompt version 5)

*The workflow on the five proposals with prompt version 5, which is now the version in force: the site's mapping of proposals to pacing rules was filled from these runs. Three separate runs per proposal, each with a working folder of its own, started from the Claude session of 20 December with the model set to Opus; every run reported its model as `claude-opus-5-5` (its own statement, not confirmed otherwise). The six runs for Building the Pause Button and We Must Pace the Frontier are those of the test made earlier the same day with the same prompt; the other nine were made after Antilia asked for the full rerun. No human check has been done; human checks are postponed until the architecture is settled (`Decisions.md`).*

## The rule used to fill the site

For each obligation filed under a pacing rule, a run answers three questions: its status (adopted, conditional or option), its phase (from the start, or later) and its coverage (all, or part of the regime). A pacing rule is listed for a proposal when all three runs find it as adopted or conditional. It is a main limit when all three runs find an obligation under it that is adopted, applies from the start and applies to all; otherwise the proposal "also contains" it. An option is not listed, and neither is a pacing rule found by one or two runs.

## Results

- **Passages:** 887 across the 15 runs. The script matched 884. The other three are the passage of We Must Pace the Frontier (part 1) that differs from the extracted text by a single character.
- **The three filter values:** 14 of the 15 are given by all three runs and match the site. For We Must Pace the Frontier on physical compute, two runs give the site's value ("Kept unconditionally") and one gives "Kept with restrictions".
- **Kind of text,** the same in all three runs: agreement or treaty text (MIRI agreement); plan in phases (AI 2040: Plan A); report or study (Building the Pause Button; Hardwired Pause); essay (We Must Pace the Frontier).

| Proposal | Main limits | Also contains | Not listed |
|----|----|----|----|
| MIRI agreement | Compute cap | Training pause; Approved training; Chip production cap | None |
| AI 2040: Plan A | Training pause | Compute cap; Approved training; Release gating; Limits on AI improving AI; Chip production cap | Price-based measures (one run) |
| Building the Pause Button | Compute cap; Approved training; Chip production cap | Release gating | Training pause (one run) |
| Hardwired Pause | Training pause; Release gating; Chip production cap | Approved training | Compute cap (two runs) |
| We Must Pace the Frontier | Approved training; Release gating; Limits on AI improving AI | None | Compute cap and Training pause (options in all three runs) |

## What changed on the site, against version 3

- **MIRI agreement:** Approved training moves from main limit to "also contains"; Training pause is added under "also contains".
- **AI 2040: Plan A:** Compute cap and Approved training move from main limit to "also contains". Its one main limit is now Training pause.
- **Building the Pause Button:** Approved training is added as a main limit.
- **Hardwired Pause:** Compute cap is removed; Approved training is added under "also contains".
- **We Must Pace the Frontier:** Training pause is removed.

## To look at first

Two entries turn on one run out of three, and in both the reason is the wording of a question, not the text of the proposal.

1. **MIRI agreement, Approved training.** Two runs mark it as a main limit. The third answers "part" to the coverage question because approval applies only to training runs between two thresholds. Any rule with a threshold applies to some runs only, so that answer reads the question in a way it was not meant.
2. **Hardwired Pause, Compute cap.** Two runs file the ban on training models above a threshold, and the cap on each state's training capacity, under Compute cap, as main limits. The third files neither under Compute cap.

## Observations

These are observations from this round. None has been checked against the literature or reviewed by Ernest or Charles.

1. **Agreement between the runs.** Of the 35 pairs of a proposal and a pacing rule, the three runs agree on whether the proposal contains the rule for 32, as in the round with version 3.
2. **The phase question decides AI 2040: Plan A.** The plan opens with a pause and brings in its other limits when training resumes. With the phase question, its one main limit is the pause; without it, all six pacing rules it contains would be main limits. No other proposal is affected by that question.
3. **Options are now recorded, not dropped.** For Hardwired Pause the runs record as options a sovereign fleet of chips and scientific preserves; for We Must Pace the Frontier, a limit on research compute and the levels of a global agreement.
4. **Conditional rules are listed.** The MIRI agreement's rule that hardware is switched off where its use cannot be verified is found by all three runs, as conditional, and is now listed under "also contains".
5. **Limits outside the seven pacing rules:** bans or limits on research and on algorithmic and hardware progress (MIRI agreement, AI 2040: Plan A); the general ban on developing superintelligence (MIRI agreement); a ceiling on capability and limits on military use (AI 2040: Plan A); a phase-out of chips able to train and a standard for chips that can only run models (Hardwired Pause).
6. **Cost.** About 3.1 million tokens for the 15 runs.

## What version 5 still does not do

Match the verification a proposal names to the site's mechanisms; write the proposal's paragraph, its row of strategic differences or its place on the chart; write a proposal as one data file the site reads; run a challenge against the three answers.
