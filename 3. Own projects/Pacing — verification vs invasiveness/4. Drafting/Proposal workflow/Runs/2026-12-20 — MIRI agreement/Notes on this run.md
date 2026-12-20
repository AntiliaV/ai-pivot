# Notes on this run: MIRI agreement, 20 December 2026

*First trial of the proposal workflow (prompt version 1), on a proposal already on the site, so that the runs can be set against the mapping made by hand. The site is unchanged. The human check has not been done.*

## How it was run

- Source: `MIRI agreement.pdf` (55 pages), turned into text with a marker at the start of each page by `proposals.py new-run`.
- Three separate runs, started from the Claude session of 20 December with the model set to Opus. Each run reported its model as `claude-opus-5-5`; this is the run's own statement and was not confirmed otherwise.
- Each run was given `Prompt as given.md` and told to open only the prompt and the source text, and to write its answer to a folder of its own. The runs could not see each other's answers or the site's tables.
- `proposals.py combine` then checked every passage and put the runs side by side: `Combined (to check).md`.

## What came out

- **Passages:** 83 of 83, 80 of 80 and 64 of 64 found word for word in the source.
- **Obligations listed:** 34, 30 and 27. The site's table shows five for this proposal.
- **The three classifications:** the three runs agree with each other and with the site (kept with restrictions; restricted; agreement between states).
- **The site's pacing rules:** the three runs agree with each other. They agree with the site on Approved training and differ from it on the other rule (first observation below).

## Observations

These are observations from one trial. None has been checked against the literature or reviewed by Ernest or Charles.

1. **The ban on training runs above 10²⁴ FLOP.** The site files it under Compute cap. All three runs file it under Training pause; two name Compute cap as the second fit. A ban on runs above a compute threshold meets both meanings as the site words them, so the two meanings do not separate this case.
2. **The limit on training techniques.** The site shows no check named ("?"). All three runs found one, in the same sentence on page 23: inspectors verify that the training code uses only techniques on the whitelist.
3. **Limits on pace that fit none of the six pacing rules,** in all three runs: the general ban on developing superintelligence; the ban on research that would advance capabilities; and a limit the Executive Council may place on yearly chip production. The site records the research ban only through the filter "How it handles software progress".
4. **How many obligations to show.** Most of the obligations the runs list make a limit checkable or enforceable (registers, transfers, inspections, whistleblowers). The prompt does not say which of them belong in the site's table, so choosing them is still done by hand.

## Not covered by version 1

The proposal's paragraph on the site; its row in the table of strategic differences; its position on the chart; a page for the human check like the one for scores; a trial on a proposal that is not yet on the site.
