# Summary of the runs of 20 December 2026 (prompt version 2)

*The workflow run on the five proposals of the site, after Compute cap and Training pause were reworded by what has to be verified. Three separate runs per proposal, started from the Claude session of 20 December with the model set to Opus; every run reported its model as `claude-opus-5-5` (its own statement, not confirmed otherwise). The site's mapping of proposals to pacing rules is unchanged. No human check has been done; human checks are postponed until the architecture is settled (`Decisions.md`).*

## Sources read

| Proposal | Files | Words |
|----|----|----|
| MIRI agreement | `MIRI agreement.pdf` | about 34,000 |
| AI 2040: Plan A | `AI-2040.pdf`, `Verification Plan - AI 2040 Plan A.pdf` | about 56,000 |
| Building the Pause Button | `Building the Pause button.pdf` | about 16,000 |
| Hardwired Pause | `Hardwired Pause.pdf` | about 86,000 |
| We Must Pace the Frontier | the two essays (part 1 and part 2) | about 8,000 |

The one-page summaries stored beside the proposals were left out, as was the one-page `AI 2040 Plan A.pdf`.

## Results

- **Passages:** 815 across the 15 runs. The script matched 810. The other five are two passages, each checked by Claude: one runs across a page break (Hardwired Pause, pages 45 and 46), one differs from the extracted text by a single character (We Must Pace the Frontier, part 1). Both are in the source.
- **The three filter values:** the three runs agree with each other for every proposal. 13 of the 15 values match the site.
- **The pacing rules:** the site pairs the five proposals with pacing rules ten times. All three runs found eight of the ten and none found the other two. All three runs also found nine pairs that are not on the site.

| Proposal | On the site | Found by all three runs | Difference |
|----|----|----|----|
| MIRI agreement | Compute cap; Approved training | Compute cap; Approved training | None. One run also files under Training pause the duty to switch off hardware whose use cannot be verified. |
| AI 2040: Plan A | Training pause; Release gating | Training pause; Release gating; Compute cap; Approved training; Limits on AI improving AI | Three added. They come from the plan's later phase: research compute is capped, each workload in the verified clusters needs auditors' approval, and the most capable models wait before being used for AI research. |
| Building the Pause Button | Training pause | Compute cap; Release gating | Training pause not found. The runs read the ban on training above a FLOP threshold as a Compute cap, since training below it continues; they add Release gating (model weights stay encrypted until an oversight body grants a key). One run adds Approved training (chip licences). |
| Hardwired Pause | Training pause; Release gating | Training pause; Release gating; Compute cap; Approved training | Two added: each state's training capacity is held under thresholds, and workloads in the scientific preserves must be declared. |
| We Must Pace the Frontier | Compute cap; Release gating; Limits on AI improving AI | Release gating; Limits on AI improving AI; Approved training; Training pause | Compute cap not found. Added: Approved training (an agency blocks training above capability thresholds) and Training pause (the author's company delaying its own next training run; one run also counts a possible full pause under a global agreement). |

The two filter values that differ: AI 2040: Plan A on software progress (the site says not targeted directly; the runs say restricted, citing the ban on training practices judged unsafe) and We Must Pace the Frontier on physical compute (the site says kept unconditionally; the runs say kept with restrictions).

## Observations

These are observations from one round. None has been checked against the literature or reviewed by Ernest or Charles.

1. **The rewording did what it was meant to do for the MIRI agreement,** and it moved Building the Pause Button from Training pause to Compute cap. Under the new wording a ban above a threshold is a Compute cap whenever training below the threshold continues.
2. **The runs find more pacing rules per proposal than the site shows.** The mapping made by hand kept each proposal's main limit; the runs file every obligation, including those of a later phase or of one part of a regime. The site has no rule yet for which of the two it wants.
3. **What counts as the proposal.** The runs count what the author's own company does (We Must Pace the Frontier) and, in one run, an option the text only mentions. The prompt tells them to leave options out; it says nothing about an author's own practice.
4. **Limits outside the six pacing rules that recur.** A cap or halt on chip production appears for four of the five proposals (suggested as a new rule for the MIRI agreement, Building the Pause Button and Hardwired Pause; filed under Compute cap for AI 2040: Plan A). Limits on research or on algorithmic progress appear for the MIRI agreement and AI 2040: Plan A.
5. **The runs were not fully separate.** They shared one temporary folder, and one run of Hardwired Pause reported that another run's working file overwrote its own. The two answers differ (13 and 18 obligations), but the separation of those two runs cannot be claimed.
6. **Cost.** About 3 million tokens for the 15 runs, from about 110,000 per run for the essays to about 340,000 per run for Hardwired Pause. Each run took between one and four minutes.

## What version 2 still does not do

Mark which obligations are a proposal's main limits; match the verification a proposal names to the site's mechanisms; write the proposal's paragraph, its row of strategic differences or its place on the chart; give each run its own working folder; match a passage that runs across a page break.
