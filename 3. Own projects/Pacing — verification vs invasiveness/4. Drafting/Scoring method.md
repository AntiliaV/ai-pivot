# Scoring method for the intervention mappings

*Agreed 12 November 2026; effectiveness yardstick and lifecycle tag revised 22 November 2026; effectiveness reframed as relevance to pacing 23 November 2026. Applies to the "Step 1" scores table in every background mapping in this folder.*

## Common yardstick

Effectiveness is scored as **relevance to pacing**. A verification tool does not itself slow AI development; what matters is whether the rule it lets us check would slow it if fully respected. The yardstick is the **routes to frontier capability progress**: *Pacing the Frontier* (Douglas et al. 2026, §3.2) lists four, namely more training compute, better algorithms, more elaborate post-training, and better elicitation of existing models. An intervention scores by how many routes the rule it verifies would close, net of what developers recover by substituting another route. A tool is therefore not penalised for only providing information; it scores low when what it verifies has little bearing on pacing.

The list of routes can grow as new routes appear (the Agenda flags continual learning, where models keep improving after deployment). A new intervention is scored by asking the same two questions: which routes would the rule it verifies close, and how easily can developers substitute another?

Each intervention is scored once, in the configuration the pacing proposals use it (e.g. FlexHEGs enforcing a cap or licence; inspections of declared sites backed by the ledger). Where another configuration would score differently, the note under the table says so.

## Criteria and anchors

5 = best, except **regulatory burden** and **invasiveness**, where 5 = heaviest.

| Criterion | 1 | 3 | 5 |
|----|----|----|----|
| Pacing effectiveness (relevance to pacing) | What it verifies has little bearing on pacing; 2 = verifies a rule that partly closes one route, or only at some sites | Verifies a rule that directly closes one route; others stay open and substitution is easy; 4 = verifies rules that close one route with little room to substitute, or several routes partly | Verifies rules that close most routes, with little room to substitute |
| Coverage and targeting | Reaches few relevant actors, or hits mainly beneficial work | Reaches declared or large actors; some spillover onto beneficial work | Reaches nearly all relevant actors, with little spillover |
| Verifiability and enforceability | Violations mostly undetectable | Detectable for declared or large activity; blind to undeclared activity | Detected quickly and with confidence; enforcement credible or automatic |
| Regulatory burden | Light reporting on records firms already keep | A new body plus periodic audits | A standing international inspectorate or new hardware standards |
| Robustness and flexibility | Breaks when circumstances shift; hard to lift | Degrades gracefully but needs active revision | Adapts by design; can be lifted without an overhang |
| Invasiveness for labs | Negligible effort; reveals nothing proprietary; no loss of control | Noticeable effort, or reveals strategically sensitive information | Major disruption, deep access to proprietary information, or others can stop labs' chips |

Invasiveness follows the project's definition (compliance effort; proprietary information revealed), extended with **loss of control** (who can stop or limit a lab's chips), which matters for hardware-enforced tools.

## Not scored on 1–5

- **Incentive compatibility:** stated in words, as *cooperate*, *circumvent* or *undermine*, for each of four actors: AI labs; chip and cloud firms; the leading state; the trailing state.
- **Readiness:** available now; in 1–3 years; in 3+ years.
- **Lifecycle stage (tag):** where the intervention acts in the Agenda's AI lifecycle (§3.1): *inputs and infrastructure*, *capability development*, or *use and distribution*. One or two stages per intervention. Upstream tools tend to be easier to observe but blunter; downstream tools more targeted but easier to circumvent.

## Process

1.  Each score gets a one-sentence justification (the bullets under each table) and a confidence level (low, medium, high).
2.  Two team members score independently, then reconcile differences and record the reason for any change.
3.  Scores are the authors' judgements, labelled as such wherever they appear.

## Display to policymakers

Scores are shown as 5-dot meters with a word, not as raw numbers: Low / Medium / High for effectiveness, coverage, verifiability and robustness (1–2, 3, 4–5); Light / Moderate / Heavy for burden and invasiveness. The justification is one click away.

------------------------------------------------------------------------

## Proposed revision (draft, not in force)

*Draft by Claude, 17 December 2026, for Antilia, then Ernest and Charles. Nothing above this line has changed, and the scores on the site still follow it. The reasons for each change are in `Scoring criteria in other projects (review).md`. In the scales below, levels 1, 3 and 5 keep the agreed wording (for targeting, the half of it about spillover); levels 2 and 4, and the invasiveness and readiness scales, are new.*

### 1. The setting, fixed before any score

Every score answers one question:

> How does this tool perform as part of verifying an agreement between states to pace frontier AI development, where each state applies the tool on its own territory and the other parties must be able to rely on the result?

A tool that also works under one state's law alone gets a tag saying so (below). It is not scored a second time.

### 2. Tags (facts, not scores)

| Tag | Values | Where the idea comes from |
|----|----|----|
| Where the evidence comes from | Reported by the party being verified; observed by a third party; read from hardware or the physical world | Koopmanschap & Barten (2026) |
| What deployment requires | One state can do it alone; needs the verified state's cooperation; needs firms' cooperation | Koopmanschap & Barten's "deployment requirement" |
| Works under national law alone | Yes; partly; no | Ansari's mapping of mechanisms to governance scenarios |
| Readiness | Currently deployable; near-term; requires R&D; speculative. Where sources disagree, the more conservative level; where variants of a tool differ, both | Ansari (2026), tied to technology readiness levels 7–9, 4–6, 2–3 and 1. Replaces "available now; in 1–3 years; in 3+ years" |
| Who bears the compliance cost | Governments; firms; both | Hatz & Lundgren's "distribution of burden". Takes over "compliance effort" from the definition of invasiveness (see section 6) |
| Lifecycle stage | Unchanged | — |

Incentive compatibility (expected behaviours of the four actors) is unchanged.

### 3. Five scored criteria, each with five defined levels

"Pacing effectiveness (relevance to pacing)" is no longer scored. The objectives mapping (`Verification objectives by rule (draft for review).md`) says which objectives of which rules a tool establishes.

5 = best, except regulatory burden and invasiveness, where 5 = heaviest.

| Criterion | 1 | 2 | 3 | 4 | 5 |
|----|----|----|----|----|----|
| Targeting | Hits mainly beneficial work | Hits beneficial work about as much as the activity the rule aims at | Some spillover onto beneficial work | Spillover limited to work that closely resembles the activity the rule aims at | Little spillover |
| Verifiability and enforceability | Violations mostly undetectable | Detectable only from the violator's own reports, or too late to act on | Detectable for declared or large activity; blind to undeclared activity | Detected with confidence for declared activity, in time to act; some evidence on undeclared activity | Detected quickly and with confidence; enforcement credible or automatic |
| Regulatory burden | Light reporting on records firms already keep | New records or reports from firms, handled by an existing body | A new body plus periodic audits | National bodies plus a shared international function (common standards, exchange of data, occasional joint checks) | A standing international inspectorate or new hardware standards |
| Robustness and flexibility | Breaks when circumstances shift; hard to lift | Works now but rests on a fixed parameter that is already moving (for example a compute threshold), with no way to revise it | Degrades gracefully but needs active revision | Stays useful if the compute needed for a violation falls tenfold, or has a built-in way to be revised; lifting it takes some unwinding | Adapts by design; can be lifted without an overhang |
| Invasiveness for labs | Self-report: the lab declares, and nobody checks on its premises or systems | Records held by another firm, or monitoring from outside the lab | On-site inspection of declared facilities, at intervals | Continuous observation, or mechanisms built into the lab's hardware | As 4, and another party can stop or limit the lab's chips |

Two rules of use:

- **Verifiability is scored on the easiest listed failure scenario**, not on the typical case, and the justification names that scenario. (Strait & Edmunds assess a regime by its least-detectable evasion path; Baker et al. by its weakest subgoal.)
- **Invasiveness moves one level up** if what is disclosed is among the lab's most sensitive assets in readable form (weights, code, training data), **and one level down** if a privacy-preserving technique limits disclosure to the answer on compliance. Levels 1 to 4 are Hatz & Lundgren's four access levels; level 5 is the project's own "loss of control"; the adjustment follows Hatz & Lundgren and the three factors in Harack et al.

### 4. Who scores, and confidence

1. Antilia, Ernest and Charles each score every tool alone, against the scales, with a one-sentence justification.
2. They reconcile in writing. The reconciliation note becomes the published justification.
3. Confidence is read off the first round: high if all three gave the same level, medium if they were within one level, low otherwise. Where a difference survives reconciliation, the site shows the range, not one score.
4. Invasiveness is also scored by someone with experience inside an AI developer, if one can be found, and shown separately if it differs. (In the Arms Control Evaluation Criteria, protection of sensitive information is the one criterion examined from the inspected side only.)
5. Claude prepares the evidence for each criterion (what the sources and tool pages say) and proposes no scores. (In Hatz & Lundgren, human checking changed 72 of 180 values coded by a language model.)

### 5. First use

The next tool added to the site is scored this way first, before the existing tools are rescored.

### 6. What this changes in what the group agreed

Each change applies one principle: a criterion measures one thing, and nothing is measured twice. Ernest and Charles have not seen them.

1. **Scores apply to one stated setting**, an agreement between states. Before, each tool was scored "in the configuration the pacing proposals use it".
2. **Relevance to pacing is no longer scored.** It rated the rule, not the tool; the objectives mapping now says what a tool establishes.
3. **"Coverage and targeting" becomes "Targeting".** Which actors a tool reaches, declared or not, is what the completeness objectives record. Scoring it as well would count it twice. What is left is spillover onto work the rule does not aim at.
4. **Invasiveness no longer includes compliance effort.** It keeps how far others reach into a lab: access, what is disclosed, and loss of control. Effort is a cost, and is recorded in the tag "Who bears the compliance cost". This changes the project's definition of invasiveness, so it needs the group's agreement more than any other point.
5. **Readiness uses four published levels** in place of three time bands.

The display is unchanged: five dots and a word.
