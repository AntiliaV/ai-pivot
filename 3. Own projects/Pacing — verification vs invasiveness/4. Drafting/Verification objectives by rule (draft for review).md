# Verification objectives by rule

*Draft by Claude, 17 December 2026; revised the same day after Antilia's review. Not checked by Ernest, and nothing here is on the site. Step 1 of the package builder's second version (`Decisions.md`, 17 Dec 2026). Once agreed, the tables move into `Website text.md` and this file is archived.*

## 1. What this adds

The site's rules table (Table 3) says that a tool "directly verifies" a rule or is "complementary", without saying why. This draft puts a layer in between. Verifying a rule means establishing several separate things, called **objectives** here. A tool is then matched to the objective it can establish, and a rule is verified only as far as its objectives are covered.

**Where the idea comes from (read off the sources).** Baker et al. (2025, in `0. Inputs/*Readings/`) split verification into four subgoals, adapted from a framework used by the International Atomic Energy Agency: declared uses are accurate; declared uses have the required properties; no undeclared use of declared clusters; no undeclared clusters. They add that a regime is only as robust as its weakest subgoal. Koopmanschap and Barten (2026) split it into three sub-problems: prevent escape from the control regime, prevent uncontrolled acquisition of chips, detect hidden capacity. Harack et al. (2025) give the reason the split matters: showing that something declared exists is easy, showing that nothing undeclared exists is hard, so verification is anchored on declared sites and the rest needs other evidence.

**What is ours (inference).** The five types below merge those two splits; the objectives listed for each pacing rule are my construction; the tool named against each objective is read from the tool pages in `Website text.md`. Novelty not checked: applying subgoals to pacing rules may already exist in work the group knows.

## 2. Five types of objective

Every rule is broken down with the same five questions, so that a new rule can be added the same way.

| Type | The question it answers | Closest in the sources |
|----|----|----|
| Inventory | What capacity, or which models, fall under the rule, and who holds them? | Koopmanschap & Barten: prevent uncontrolled acquisition |
| Declared activity | Is what covered actors declare accurate? | Baker: subgoal 1A |
| Compliance | Does the declared activity meet the rule's condition (a threshold, a test, an approval)? | Baker: subgoal 1B |
| Completeness at declared sites | Is there activity at known sites that was not declared? | Baker: subgoal 2A; Koopmanschap & Barten: prevent escape |
| Completeness elsewhere | Is there capacity or activity nobody declared? | Baker: subgoal 2B; Koopmanschap & Barten: detect hidden capacity |

An independent check on the result (for example, that no more capable model appeared) is not a type of its own. Where the rule's condition is about the model, it is Compliance. Elsewhere it is evidence about completeness.

## 3. The objectives, rule by rule

The tables are now in `Website text.md`, section 6, "What must be established to verify each rule", which is where the site reads them from. They are changed there, not here. "Established by": the tool can establish the objective on its own, within the actors and sites it reaches, and on the condition given in brackets (the conditions are Claude's wording, to check against the tool pages). "Supported by" (first called "Helped by"): it supplies evidence but cannot establish the objective alone. For inspection the condition is a matter of arithmetic: in the IPNDV working group's example, checking 15 items out of 200 gives about an 80% chance of finding a violation if 10% of items are non-compliant, and 14% if 1% are (IPNDV 2019, Paper 2).

## 4. What the draft shows (observations, novelty not checked)

| Rule | Objectives established | Open types |
|----|----|----|
| Compute cap | 2 of 5 | Completeness (both), what the compute was used for |
| Training pause | 3 of 5 | Completeness (both) |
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

## 6. Questions for Ernest

1. For release gating and for limits on AI improving AI, is an objective missing or wrongly worded? These two lists are the least grounded: the tool pages say little about them.
2. Are the conditions in brackets right?
3. Should one tool that addresses hidden capacity ("detecting undeclared sites": satellite and power monitoring, intelligence, whistleblowers) be the next one added?
