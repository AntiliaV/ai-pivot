# Verification objectives by rule

*Draft by Claude, 17 December 2026, for Antilia's review. Not checked by Antilia or Ernest, and nothing here is on the site. Step 1 of the package builder's second version (`Decisions.md`, 17 Dec 2026). Once agreed, the tables move into `Website text.md` and this file is archived.*

## 1. What this adds

The site's rules table (Table 3) says that a tool "directly verifies" a rule or is "complementary", without saying why. This draft puts a layer in between. Verifying a rule means establishing several separate things, called **objectives** here. A tool is then matched to the objective it can establish, and a rule is verified only as far as its objectives are covered.

**Where the idea comes from (read off the sources).** Baker et al. (2025, in `0. Inputs/*Readings/`) split verification into four subgoals, adapted from a framework used by the International Atomic Energy Agency: declared uses are accurate; declared uses have the required properties; no undeclared use of declared clusters; no undeclared clusters. They add that a regime is only as robust as its weakest subgoal. Koopmanschap and Barten (2026) split it into three sub-problems: prevent escape from the control regime, prevent uncontrolled acquisition of chips, detect hidden capacity. Harack et al. (2025) give the reason the split matters: showing that something declared exists is easy, showing that nothing undeclared exists is hard, so verification is anchored on declared sites and the rest needs other evidence.

**What is ours (inference).** The six types below merge those two splits; the objectives listed for each pacing rule are my construction; the tool named against each objective is read from the tool pages in `Website text.md`. Novelty not checked: applying subgoals to pacing rules may already exist in work the group knows.

## 2. Six types of objective

Every rule is broken down with the same six questions, so that a new rule can be added the same way.

| Type | The question it answers | Closest in the sources |
|----|----|----|
| Inventory | What capacity, or which models, fall under the rule, and who holds them? | Koopmanschap & Barten: prevent uncontrolled acquisition |
| Declared activity | Is what covered actors declare accurate? | Baker: subgoal 1A |
| Compliance | Does the declared activity meet the rule's condition (a threshold, a test, an approval)? | Baker: subgoal 1B |
| Completeness at declared sites | Is there activity at known sites that was not declared? | Baker: subgoal 2A; Koopmanschap & Barten: prevent escape |
| Completeness elsewhere | Is there capacity or activity nobody declared? | Baker: subgoal 2B; Koopmanschap & Barten: detect hidden capacity |
| Outcome | Does an independent check on the result agree (no more capable model appeared)? | Not in either source |

## 3. The objectives, rule by rule

"Established by": the tool can establish the objective on its own, within the actors and sites it reaches. "Helped by": it supplies evidence but cannot establish the objective alone. The last column gives the reason for a gap, from the tool pages.

### Compute cap

| What must be established | Type | Established by | Helped by | What stays open |
|----|----|----|----|----|
| How much computing power each covered actor holds, and where | Inventory | Chip production ledger | Physical chip inspection (checks declared sites against the ledger) | Existing stock that was never registered |
| How much compute each training project used | Declared activity | Cloud workload metering | — | Labs' own data centres, where provider and developer are the same company |
| That the compute counted was training or AI research, not another use | Declared activity | — | Cloud workload metering | Billing records show how much, not what for; classifiers are about 95% accurate, too unreliable for enforcement |
| That no project passes the cap by splitting work across accounts, providers or sites | Completeness at declared sites | — | Cloud workload metering (identity checks, project labels); Interconnect bandwidth cap (limits how chips are combined) | Splitting across many providers or countries |
| That no chips are used outside the count | Completeness elsewhere | — | Chip production ledger (a shortfall shows chips are missing, not where they are) | Undeclared sites: inspections only reach declared ones |

### Training pause

| What must be established | Type | Established by | Helped by | What stays open |
|----|----|----|----|----|
| Where every chip able to train a frontier model is | Inventory | Chip production ledger | Physical chip inspection | Existing stock that was never registered |
| That chips at declared sites are in the declared state: off, sealed, or serving existing models only | Declared activity | Physical chip inspection | — | The state of a site between visits |
| That connected chips cannot train at scale | Compliance | Interconnect bandwidth cap | Physical chip inspection (checks network layout and pod size) | Training inside one pod; methods that need less communication |
| That declared sites are not altered between checks | Completeness at declared sites | — | Physical chip inspection (seals, cameras, surprise visits); Cloud workload metering (reports large new projects) | Seals can be defeated; cables are quickly reconnected |
| That no training happens at undeclared sites | Completeness elsewhere | — | Chip production ledger | Undeclared sites |
| That no more capable model appears during the pause | Outcome | — | Independent capability evaluation | Only models that are submitted get tested |

### Approved training

| What must be established | Type | Established by | Helped by | What stays open |
|----|----|----|----|----|
| Who holds enough compute to run above the threshold | Inventory | Chip production ledger | Physical chip inspection | Existing stock that was never registered |
| That every run above the threshold is declared for approval | Declared activity | Cloud workload metering | — | Labs' own data centres |
| That an approved run stays within what was approved: its size and any conditions | Compliance | — | Cloud workload metering (size); Physical chip inspection (the hardware present, not what it computed) | Conditions on training techniques: no tool here observes them |
| That the resulting model stays within the approved capabilities | Outcome | Independent capability evaluation | — | Underperformance under test |
| That no unapproved run happens at undeclared sites | Completeness elsewhere | — | Chip production ledger | Undeclared sites |

### Release gating

| What must be established | Type | Established by | Helped by | What stays open |
|----|----|----|----|----|
| Which models exist that the gate applies to | Inventory | — | Chip production ledger, Cloud workload metering (show that a large run took place) | Models never submitted; models used only inside a developer |
| That the model tested is the model released or used | Declared activity | — | — | The evaluation page calls this the hardest problem; the proposed fixes (weight fingerprints, secure hardware) are outside these tools |
| That the model meets the agreed tests or thresholds | Compliance | Independent capability evaluation | — | Underperformance under test; risks nobody wrote a test for; lenient national evaluators |
| That nothing is released, or used internally, before it passes | Completeness at declared sites | — | — | A public release is visible to all; internal use is not |

### Limits on AI improving AI

| What must be established | Type | Established by | Helped by | What stays open |
|----|----|----|----|----|
| When a significantly more capable model exists (the start of a waiting period) | Inventory | — | Independent capability evaluation; Cloud workload metering (shows a large run finished) | Models not submitted |
| What the developer uses the model for during the period | Declared activity | — | — | Needs access inside the developer; the proposals rely on embedded evaluators, outside these tools |
| That AI's share of research compute stays under a cap (for that variant of the rule) | Compliance | — | Cloud workload metering | Labs' own data centres; telling research from other use |
| That exceptions for safety and security work are not used as cover | Completeness at declared sites | — | — | Needs access inside the developer |

### Price-based measures

| What must be established | Type | Established by | Helped by | What stays open |
|----|----|----|----|----|
| How much compute each actor holds | Inventory | Chip production ledger | Physical chip inspection | Existing stock that was never registered |
| How much compute, or model use, each actor is taxed on | Declared activity | Cloud workload metering | — | Labs' own data centres |
| That taxed and untaxed uses are told apart (research versus serving) | Compliance | — | Cloud workload metering | Relabelling of use |
| That activity does not move to untaxed providers or countries | Completeness elsewhere | — | Chip production ledger (shows where chips are) | Providers outside the agreement |

## 4. What the draft shows (observations, novelty not checked)

| Rule | Objectives established | Open types |
|----|----|----|
| Compute cap | 2 of 5 | Completeness (both), what the compute was used for |
| Training pause | 3 of 6 | Completeness (both), outcome |
| Approved training | 3 of 5 | Compliance with conditions, completeness elsewhere |
| Release gating | 1 of 4 | Inventory, declared activity, completeness |
| Limits on AI improving AI | 0 of 4 | All |
| Price-based measures | 2 of 4 | Compliance, completeness elsewhere |

1. **No tool on the site establishes "completeness elsewhere" for any rule.** Inspection reaches declared sites only, and a ledger shortfall says chips are missing, not where. Koopmanschap and Barten reach the same conclusion by another route (detection of hidden capacity is the first sub-problem to become intractable). The mechanisms that address it (satellite and power monitoring, national intelligence, whistleblower programmes) are in Wasil et al., Baker et al. and Koopmanschap and Barten, and not on the site. This is the clearest argument for which tool to add next.
2. **Labs' own data centres are the recurring gap in "declared activity"** (three rules), because metering only sees rented compute.
3. **The rules that act on models rather than chips are the least covered** (release gating, limits on AI improving AI): one objective established out of eight, by one tool.

## 5. What it would change on the site

- **Table 3's two tool columns would not survive as they are.** No tool "directly verifies" a rule; each establishes one or two of its objectives. Two cells are plainly too strong under this reading: physical chip inspection as directly verifying approved training (it shows which hardware is present, not what a run computed), and cloud workload metering as directly verifying price-based measures (true for rented compute only). Suggested replacement columns: "Objectives established (n of m)" and "What stays open", with the per-rule table one click away.
- **The package builder would report coverage by objective.** For a rule (question 1): the table above for that rule. For a proposal (question 2): the union of its rules' objectives. For a set of constraints (question 3): which objectives are still established once the excluded tools are removed. Following Baker et al., a package is as strong as its weakest objective, which replaces the current "fit" average.

## 6. Questions for Antilia and Ernest

1. Are six types the right split, or should "Outcome" go (it is not in either source)?
2. For each rule, is an objective missing or wrongly worded? The release-gating and AI-improving-AI lists are the least grounded: the tool pages say little about them.
3. "Established" is binary here. Should it carry the tool's own "Detects violations" score, or stay binary with the limits in the last column?
4. Should the tools that address hidden capacity be the next ones added?
