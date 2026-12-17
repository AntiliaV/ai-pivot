# Scoring criteria in other projects

*Review by Claude, 17 December 2026, for Antilia, Ernest and Charles. Purpose: compare the project's six scoring criteria (`Scoring method.md`) with how other work assesses verification mechanisms, so that changes to the method rest on something. Nothing here has changed the method or any score. Once the group has decided, the outcome goes into `Scoring method.md` and this file is archived.*

## 1. How this was done, and how far to trust it

Two searches (alphaXiv for AI verification, Consensus for arms control), then reading of twelve sources. **Reading depth differs and matters:**

- **Read in the main text:** Koopmanschap & Barten (2026).
- **Read in part** (summary, method and tables; not the full report): Baker et al. (2025), Harack et al. (2025), Scher & Thiergart (2024), Wasil et al. (2024), Ansari (2026), Hatz & Lundgren (2026).
- **Read through a summarising tool, not directly:** Strait & Edmunds (1991), Bonin et al. (2020), the IPNDV working-group paper (2019), the Y-12 study that applies the Arms Control Evaluation Criteria (2020), the Alva Myrdal Centre scoring page (2026). Details from these should be checked against the PDFs before they are cited anywhere.

The search was not systematic. A source the group already knows may be missing.

## 2. What each source assesses, and how

| Source | What is assessed | Criteria | Scale | Who scores | Combined into one number? |
|----|----|----|----|----|----|
| **Baker et al. 2025** (RAND), six layers of verification | 20+ mechanisms for verifying rules on large-scale AI compute | Which verification subgoals a mechanism completes; probability of detecting a violation quickly; false alarms; confidentiality and security for the party being verified; setup speed; cost | None: prose, and a table of key advantages and disadvantages | The authors, checked in 18 expert interviews; each mechanism assessed, attacked and revised in rounds | No. A regime is as robust as its weakest subgoal |
| **Scher & Thiergart 2024** (MIRI), mechanisms to verify agreements | Several dozen mechanisms | Feasibility only: time to implement, and a rating | High / Medium / Low, each defined (High: no major technological hurdle; Medium: some innovation, under 200 experts for a year; Low: politically intractable or very hard technically). Assumes strong political will | The authors, who state low confidence in most ratings | No |
| **Wasil et al. 2024**, verification methods | 10 methods | For each: description, precedent, one example of evasion; the text says methods differ in feasibility, intrusiveness and effectiveness | None; a table of each method's main limitation and the methods that cover it; a figure ordering methods by research still needed | The authors | No |
| **Koopmanschap & Barten 2026**, taxonomy of verification and enforcement | 34 policy categories drawn from eight proposals | Which of three sub-problems a policy addresses; the "enforcement breaking point", the facility size at which it stops working; what deploying it requires (can be done unilaterally, needs airspace access, needs utility cooperation) | Five levels from "works" to "fails", given for four facility sizes, with and without active concealment | The authors. Technical feasibility only; legal, commercial and sovereignty frictions are left out by design | No |
| **Ansari 2026**, hardware-level feasibility taxonomy | 20 hardware mechanisms, grouped as monitoring, verification, enforcement | Technical feasibility; adversarial vulnerabilities; fit with four governance scenarios (domestic regulation, bilateral agreement, multilateral treaty, industry self-regulation) | Feasibility on four levels (currently deployable, near-term, requires R&D, speculative); fit as ++ / + / − | The author | No |
| **Harack et al. 2025** (Oxford Martin), verification for international AI governance | Families of mechanisms, by agreement type | Ability to verify the agreement; ability to handle the trade-off between transparency and security; robustness against covert circumvention | None; timelines in prose (about one year for a crash programme, one to three for robust systems) | The authors | No |
| **Hatz & Lundgren 2026**, politics of verification | Verification proposals in the literature, coded | Monitoring (what must be disclosed; level of access; who bears the cost), judgement (who decides compliance), response, strategic context | Coding categories; access coded as the highest level a proposal requires | The authors, with AI-assisted coding | No |
| **Arms Control Evaluation Criteria** (US labs, user guide 2018; applied in the Y-12 study 2020) | Candidate measurement technologies | Two groups. Verifying compliance: confidence the technology meets its use; confidence in the accuracy of its information. Deployment at the host's facility: protection of sensitive information; hazard; cost; deployment readiness | 0–5 per criterion, after discussion points marked from "−−" to "++" | A team, by consensus. In the criteria's design, both host and inspector assess, and only the host assesses protection of sensitive information | Yes: a weighted sum, with default weights from a survey of arms-control experts and weights adjustable by the user |
| **Strait & Edmunds 1991** (Livermore), risk analysis of verification regimes | A whole regime, not single measures | The probability that each step of each evasion strategy goes undetected | Probabilities, by expert judgement, ideally agreed among several experts | Experts | Yes, but as a model, not a sum: the least-detectable evasion path, and how it changes when one measure is added or removed |
| **Bonin et al. 2020** (Sandia), metrics framework | A process for deriving metrics, not a finished set | Examples: probability of detection, time to detect, false-alarm rate, timeliness. Cites seven principles of the International Partnership for Nuclear Disarmament Verification: effectiveness, confidence-building, non-proliferation, non-interference, cost-efficiency, determinacy, structure | To be measured quantitatively, per scenario | — | Metrics roll up from components to the whole system |
| **IPNDV working group 2019** | Ways of assessing confidence in verification | Lists the criteria above plus other methods: analysis of alternatives (red / yellow / green), pairwise comparison (the analytic hierarchy process), acquisition-path analysis | — | — | States that combining elements into a single measure of confidence is problematic, because the weights are subjective |
| **Alva Myrdal Centre 2026**, "Trust but Quantify" | 31 arms-control treaties (whole treaties, not mechanisms) | Six coded variables: number of mechanisms, depth of access, independence of inspectors, automatic triggers, provisions for national technical means, phases covered | A composite score | Research-sprint team | Yes, with weights the reader can change |

## 3. Our criteria against theirs

| Our criterion (`Scoring method.md`) | Closest elsewhere | What differs |
|----|----|----|
| **Relevance to pacing**: how many routes to capability the verified rule would close | Baker: which subgoals a mechanism completes. Arms Control Evaluation Criteria: confidence it meets its use. Harack: ability to verify the agreement | No source scores this. Elsewhere it is a mapping (mechanism to what it verifies), not a point on a scale. Ours also scores the rule's value, not the tool's |
| **Reaches the right actors** | Koopmanschap & Barten's sub-problems (declared versus hidden capacity); Baker's subgoals 2A and 2B | Elsewhere "coverage" is split into declared and undeclared capacity. Ours merges that with spillover onto beneficial work |
| **Detects violations** (verifiability and enforceability) | Nearly every source: probability of detection, time to detect, false alarms (Baker, Bonin, Strait); "early and reliable" warning (Wasil) | Ours merges four things others keep apart: probability of detection, speed, false alarms, and enforcement. Baker and the nuclear practice treat enforcement as a separate step |
| **Holds up over time** (robustness and flexibility) | Koopmanschap & Barten: breaking point as the compute threshold falls. Harack, Ansari: robustness against circumvention | "Robustness" elsewhere means against an adversary. Ours means over time, and adds whether the tool can be lifted cleanly |
| **Burden on government** | Cost and deployment readiness (Arms Control Evaluation Criteria); cost and setup speed (Baker); feasibility (Scher & Thiergart, Ansari) | Others separate cost from readiness. Hatz & Lundgren ask who bears the cost, including firms |
| **Invasiveness for AI labs** | Protection of sensitive information (Arms Control Evaluation Criteria); confidentiality and security (Baker); access level and disclosure (Hatz & Lundgren); non-interference (IPNDV) | The closest match of all. Two differences: others split what is disclosed from how deep the access is; and in the Arms Control Evaluation Criteria this criterion is scored by the inspected party, not by the assessor |
| **Readiness** (recorded, not on the site) | Every source | The sources' scales are defined and could be borrowed as they are |
| **Expected behaviours** of four actors (in words) | Strait: the adversary adapts when a measure is added. Hatz & Lundgren: strategic context | No source states, per mechanism and per actor, whether to expect cooperation, circumvention or undermining |

## 4. Observations (novelty not checked)

1. **Nobody in the AI verification literature publishes 1–5 scores.** Assessment is ordinal with defined levels (three, four or five), or prose. The one numeric scheme, the Arms Control Evaluation Criteria, scores 0–5 by team consensus after written discussion points, with weights from an expert survey.
2. **Sources that combine criteria let the reader change the weights**, and the IPNDV paper warns against a single measure of confidence. The package builder's "fit" is a weighted average with a fixed threshold; its priorities already act as adjustable weights, but the threshold is ours.
3. **Our criteria that merge several things** ("Detects violations", "Holds up over time", "Reaches the right actors") are the ones where a score is hardest to defend, because two scorers can mean different things by the same number.
4. **Three things others assess and we do not:** false alarms (Baker, Bonin); how a tool degrades as the compute needed for a violation shrinks (Koopmanschap & Barten); whether the evidence is independent of the party being verified, or can be gathered unilaterally (Koopmanschap & Barten's deployment requirement; inspector independence in the Alva Myrdal coding).
5. **Two things we assess and others do not:** expected behaviours by actor, and relevance to pacing. The first looks like the project's distinctive contribution, and it is where an economist's view of incentives adds something. The second may be better expressed as the objectives mapping (see `Verification objectives by rule (draft for review).md`).
6. **Regime-level assessment exists** (Strait & Edmunds; Baker's weakest subgoal). Scoring tools one at a time cannot show that two tools fail together.
7. **The process in `Scoring method.md` is not what happened.** It says two team members score independently and reconcile, and that each score carries a confidence level. The scores on the site were produced by Antilia with Claude, and the mappings record no confidence level for them.

## 5. Options for the group to decide

Not decided, and in no order of preference.

- **A. Keep six criteria, tighten the scales.** Define all five levels of each scale in words (today only 1, 3 and 5 are defined), in the style of Scher & Thiergart's and Koopmanschap & Barten's levels.
- **B. Split the merged criteria.** "Detects violations" into detection (probability and speed) and enforcement; "Holds up over time" into degradation as the threshold falls and reversibility.
- **C. Add tags rather than scores** for independence of evidence (reported by the developer, observed by a third party, physical) and for deployment requirement (unilateral or needing cooperation).
- **D. Turn "Relevance to pacing" into the objectives mapping** and drop it as a score.
- **E. Change who scores.** Antilia, Ernest and Charles score independently against the written scales, then reconcile in writing; the reconciliation notes become the justifications. Consider asking one person with lab-side experience to score invasiveness, as the Arms Control Evaluation Criteria have the inspected party do.
- **F. Show confidence** (low, medium, high) next to each score, as the method already requires.

## 6. Sources

In `0. Inputs/*Readings/` already: Baker et al. (2025); Scher & Thiergart (2024); Wasil et al. (2024).

To add (Antilia to save the PDFs):

- Koopmanschap, R. & Barten, O. (2026). *How to Catch a GPU: A Taxonomy of Verification and Enforcement Mechanisms for International AI Agreements.* arXiv:2607.22619.
- Harack, B. et al. (2025). *Verification for International AI Governance.* Oxford Martin AI Governance Initiative. https://aigi.ox.ac.uk/wp-content/uploads/2025/07/Verification-for-International-AI-Governance.pdf
- Ansari, S. (2026). *Hardware-Level Governance of AI Compute: A Feasibility Taxonomy for Regulatory Compliance and Treaty Verification.* arXiv:2604.04712. (The "Ansari (2026)" of the research plan's reading list.)
- Hatz, S. & Lundgren, M. (2026). *The Politics of Verification in Frontier AI Governance.* arXiv:2612.24531.
- Strait, R. S. & Edmunds, T. A. (1991). *Evaluating Arms Control Treaty Verification Regimes: A Risk Analysis Approach.* Lawrence Livermore National Laboratory, UCRL-JC-104584. https://www.osti.gov/biblio/6453409
- Bonin, B., Uribe, E., Reinhardt, J. & Hamel, M. (2020). *Facilitating International Cooperation through a Metrics Framework for Comparative Assessment of Nuclear Arms Control Verification Methods.* Sandia National Laboratories, INMM 61st Annual Meeting. https://www.osti.gov/servlets/purl/1798426
- International Partnership for Nuclear Disarmament Verification, Working Group 4 (2019). *Deliverable Part IV, Papers 1–4.* https://www.ipndv.org/wp-content/uploads/2020/04/WG4-Part-IV-Papers-1-4.pdf
- Y-12 National Security Complex (2020). *Uranium Mass Attribute System (UMAS) Study: Evaluation of Options against the Arms Control Evaluation Criteria.* Y/PM-20-005. https://www.osti.gov/biblio/1608124. It cites the criteria's user guide: Turpin, D. et al. (2018), *Arms Control Evaluation Criteria and Application Approach: User Guide*, Y/PM-18-149 (not found online).
- Alva Myrdal Centre (2026). *Trust but Quantify: A Composite Scoring Approach to Verification Intensity Across Global Arms Control Treaties.* https://www.uu.se/en/centre/alva-myrdal/research/amc-data/trust-but-quantify (web page).
