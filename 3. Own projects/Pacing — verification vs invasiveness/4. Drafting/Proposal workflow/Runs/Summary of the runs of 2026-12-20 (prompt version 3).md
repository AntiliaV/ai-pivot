# Summary of the runs of 20 December 2026 (prompt version 3)

*The workflow run again on the five proposals, after Antilia settled the scope: the workflow records every pacing rule a proposal contains and marks each as a main limit or a secondary one; the site lists a proposal's main limits and the pacing rules it also contains. Chip production cap had been added as a seventh pacing rule. Three separate runs per proposal, each with a working folder of its own, started from the Claude session of 20 December with the model set to Opus; every run reported its model as `claude-opus-5-5` (its own statement, not confirmed otherwise). No human check has been done; human checks are postponed until the architecture is settled (`Decisions.md`).*

## The rule used to fill the site

A pacing rule is listed for a proposal when all three runs find it. It is a main limit when all three runs mark an obligation under it as main; otherwise the proposal "also contains" it. A pacing rule found by one or two runs is not listed.

## Results

- **Passages:** 773 across the 15 runs. The script matched 769. The other four are one passage of We Must Pace the Frontier (part 1), quoted by all three runs, which differs from the extracted text by a single character; Claude had checked it in the earlier round. A passage that runs across a page break is now matched.
- **The three filter values:** the three runs agree with each other for every proposal. 13 of the 15 values match the site, the same two differing as in the earlier round.
- **Separation of the runs:** no run wrote outside its own folder.

| Proposal | Main limits (all three runs) | Also contains (all three runs) | Found by one or two runs, not listed |
|----|----|----|----|
| MIRI agreement | Compute cap; Approved training | Chip production cap | Training pause (two runs: hardware switched off where its use cannot be verified) |
| AI 2040: Plan A | Compute cap; Training pause; Approved training | Release gating; Limits on AI improving AI; Chip production cap | None |
| Building the Pause Button | Compute cap; Chip production cap | Release gating | Approved training (two runs) |
| Hardwired Pause | Compute cap; Training pause; Release gating; Chip production cap | None | Approved training (one run) |
| We Must Pace the Frontier | Approved training; Release gating; Limits on AI improving AI | Training pause | None |

For AI 2040: Plan A, Release gating and Limits on AI improving AI are each marked as main by two of the three runs, so they are listed under "also contains".

## What changed on the site

The table of pacing rules was filled from the table above. Against the mapping made by hand:

- **Unchanged as main limits:** MIRI agreement (Compute cap; Approved training); Training pause for AI 2040: Plan A and Hardwired Pause; Release gating for Hardwired Pause and We Must Pace the Frontier; Limits on AI improving AI for We Must Pace the Frontier.
- **Added as main limits:** Compute cap for AI 2040: Plan A, Building the Pause Button and Hardwired Pause; Approved training for AI 2040: Plan A and We Must Pace the Frontier; Chip production cap for Building the Pause Button and Hardwired Pause.
- **Moved from main limit to "also contains":** Release gating for AI 2040: Plan A.
- **Removed:** Training pause for Building the Pause Button (the runs read its ban above a threshold as a Compute cap); Compute cap for We Must Pace the Frontier (no run found one).

The two filter values that differ were left as they are on the site: AI 2040: Plan A on software progress and We Must Pace the Frontier on physical compute.

## Observations

These are observations from this round. None has been checked against the literature or reviewed by Ernest or Charles.

1. **The runs agree with each other on most of it.** Of the 35 pairs of a proposal and a pacing rule, the three runs agree on whether the proposal contains the rule for 32.
2. **Main or secondary is the less stable judgement.** Two pacing rules of AI 2040: Plan A were marked as main by two runs and secondary by the third.
3. **An option still counted.** All three runs list Training pause for We Must Pace the Frontier on the strength of a pause the text presents as one possible form of a global agreement. The prompt tells the runs to leave out options a text does not adopt.
4. **Limits outside the seven pacing rules.** Limits on research or on algorithmic and hardware progress (MIRI agreement, AI 2040: Plan A), a ceiling on capability (AI 2040: Plan A), the general ban on developing superintelligence (MIRI agreement), a phase-out of chips able to train (Hardwired Pause).
5. **Cost.** About 3 million tokens for the 15 runs, as in the earlier round.

## What version 3 still does not do

Match the verification a proposal names to the site's mechanisms; write the proposal's paragraph, its row of strategic differences or its place on the chart; write a proposal as one data file the site reads; run a challenge against the three answers.
