# Notes on the test of prompt version 4 (20 December 2026)

*A test on the two shortest proposals (Building the Pause Button; We Must Pace the Frontier), three runs each, before deciding whether to rerun all five. Version 4 replaces the judgement "main or secondary" with three questions of fact per obligation (status, phase, coverage) and records an option the text raises instead of leaving it out. Every run reported its model as `claude-opus-5-5` (its own statement). The site is unchanged: its mapping still comes from version 3. No human check has been done.*

## What came out

| Proposal | Version 3 (on the site) | Version 4 (test) |
|----|----|----|
| Building the Pause Button | Main limits: Compute cap; Chip production cap. Also contains: Release gating | Main limits: Compute cap; Chip production cap. Also contains: none. Release gating is a rule in two runs and an option in the third |
| We Must Pace the Frontier | Main limits: Approved training; Release gating; Limits on AI improving AI. Also contains: Training pause | Main limits: Limits on AI improving AI. Also contains: Release gating. Options in all three runs: Compute cap; Training pause; Approved training |

- **Passages:** 282 across the six runs; the script matched 278. The other four are the passage of We Must Pace the Frontier (part 1) that differs from the extracted text by a single character.
- **The flag for words such as "could" or "may"** fired on four obligations marked as adopted.

## Observations

These are observations from one test on two proposals.

1. **The option question did what it was added for.** All three runs now record the pause of We Must Pace the Frontier as an option, so it is no longer listed.
2. **The status question is itself unstable, and it depends on the kind of text.** One run of Building the Pause Button marked four of its limits as options, reasoning that the paper presents each as one candidate mechanism; the other two runs marked them as adopted. For We Must Pace the Frontier, all three runs marked the agency that can block training above capability thresholds as an option, because the essay says legislation "could" direct an agency to do so, although the site's description counts it among the essay's five principles.
3. **Why two runs marked mandatory testing as conditional:** the testing is required of every frontier model, but a release is blocked only if the government finds an unacceptable risk. The runs read the block, not the testing, as the limit.
4. **The phase question changed nothing here.** Working out "main" with or without it gives the same result for both proposals. It has not been tested on a plan with phases.
5. **The five texts are not of one kind:** a treaty text, a plan in phases, a survey of technical mechanisms, a long report from a working group, and two essays. The status of a limit is plain in a treaty text and a matter of reading in an essay or a survey.

## What this suggests

Version 4 should not be run on all five as it stands. A version 5 would tie the status to what the text recommends, not to the mood of its verbs: adopted when the limit is among the things the text recommends or requires, even with "could" or "would"; option only when the text sets it beside alternatives without choosing, or names it as a possible later step. It would also record the kind of text.
