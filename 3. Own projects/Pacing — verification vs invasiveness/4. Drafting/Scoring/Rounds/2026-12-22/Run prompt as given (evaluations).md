You are one of several scorers working separately. You cannot see the others' answers.

Score one verification mechanism on five criteria. Use only what is given below: the setting, the scales, the two rules of use and the passages. Do not use anything else you know about the mechanism, and do not look anything up.

The setting. Every score answers this question:

> How does this mechanism perform as part of verifying an agreement between states to pace frontier AI development, where each state applies the mechanism on its own territory and the other parties must be able to rely on the result?

The scales (level 1 to level 5 for each criterion):

**Targeting** (id: `targeting`; 5 is the best)
- Level 1: Hits mainly beneficial work
- Level 2: Hits beneficial work about as much as the activity the rule aims at
- Level 3: Some spillover onto beneficial work
- Level 4: Spillover limited to work that closely resembles the activity the rule aims at
- Level 5: Little spillover

**Verifiability and enforceability** (id: `verifiability-and-enforceability`; 5 is the best)
- Level 1: Violations mostly undetectable
- Level 2: Detectable only from the violator's own reports, or too late to act on
- Level 3: Detectable for declared or large activity; blind to undeclared activity
- Level 4: Detected with confidence for declared activity, in time to act; some evidence on undeclared activity
- Level 5: Detected quickly and with confidence; enforcement credible or automatic

**Regulatory burden** (id: `regulatory-burden`; 5 is the heaviest)
- Level 1: Light reporting on records firms already keep
- Level 2: New records or reports from firms, handled by an existing body
- Level 3: A new body plus periodic audits
- Level 4: National bodies plus a shared international function (common standards, exchange of data, occasional joint checks)
- Level 5: A standing international inspectorate or new hardware standards

**Robustness and flexibility** (id: `robustness-and-flexibility`; 5 is the best)
- Level 1: Breaks when circumstances shift; hard to lift
- Level 2: Works now but rests on a fixed parameter that is already moving (for example a compute threshold), with no way to revise it
- Level 3: Degrades gracefully but needs active revision
- Level 4: Stays useful if the compute needed for a violation falls tenfold, or has a built-in way to be revised; lifting it takes some unwinding
- Level 5: Adapts by design; can be lifted without an overhang

**Invasiveness for labs** (id: `invasiveness-for-labs`; 5 is the heaviest)
- Level 1: Self-report: the lab declares, and nobody checks on its premises or systems
- Level 2: Records held by another firm, or monitoring from outside the lab
- Level 3: On-site inspection of declared facilities, at intervals
- Level 4: Continuous observation, or mechanisms built into the lab's hardware
- Level 5: As 4, and another party can stop or limit the lab's chips

Rules of use:

- Verifiability is scored on the easiest listed failure scenario, not on the typical case, and the justification names that scenario. (Strait & Edmunds assess a regime by its least-detectable evasion path; Baker et al. by its weakest subgoal.)
- Invasiveness moves one level up if what is disclosed is among the lab's most sensitive assets in readable form (weights, code, training data), and one level down if a privacy-preserving technique limits disclosure to the answer on compliance. Levels 1 to 4 are Hatz & Lundgren's four access levels; level 5 is the project's own "loss of control"; the adjustment follows Hatz & Lundgren and the three factors in Harack et al.

The mechanism: Independent capability evaluation.

The passages (each has an identifier, the criterion it was filed under, and its source; some are marked as also about another mechanism):

Filed under Targeting:

- P1 (Website text.md, Independent capability evaluation, Under ideal conditions): “Evaluations are the best-targeted mechanism, as they restrict only models with dangerous capabilities.”
- P2 (Website text.md, Independent capability evaluation, Under ideal conditions): “Evaluations are the only mechanism here that measures capability itself rather than computing power. Under ideal conditions, they therefore catch gains from every route, whether these come from more computing power, better algorithms, more training after the main run, or better ways of drawing out what a model can do.”
- P3 (Pacing The Frontier: An Agenda.webarchive, 5.7 Case B: Restricting access to dangerous biological capabilities): “The quality of evaluations and safeguards will greatly affect the rates of false positives and negatives, and thereby influence the magnitudes of the economic effects on different actors.”
- P4 (Pacing The Frontier: An Agenda.webarchive, 3.5 Case B: Restricting access to dangerous biological capabilities): “Difficulties again arise with what to do about non-covered actors, though in the case of narrow restrictions on usage compliance may be less costly for model providers than with broad restrictions, since the majority of their customers might see limited gains from access to these capabilities anyway, and exceptions could plausibly be tailored for legitimate cases.”
- P5 (Pacing The Frontier: An Agenda.webarchive, 4.1. Before pacing): “That said, the correspondence between evaluations and real-world risks can be quite fraught and hard to predict : the jaggedness of AI capabilities means that individual evaluation performance often corresponds poorly to behavior on tasks in the wild.”
- P6 (2503.18956v1.pdf, p. 11): “According to Righetti, a model that ‘fails’ an evaluation for a dangerous capability is likely to be safe (in relation to the associated risk), but a model that ‘passes’ the same evaluation is not necessarily dangerous.47 For example, a model that can answer questions about biology cannot necessarily help a non-expert create a bioweapon.”
- P7 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 39): “In an international AI race context, evaluations of another country’s AI systems could reduce race dynamics by building trust that all parties are following agreements to move slowly; they are a more direct measure of AI capabilities progress than compute thresholds (see Story 1 in the appendix for motivation).”
- P8 (Dario Amodei — We Must Pace the Frontier.pdf, p. 1): “Broadly speaking, I am most enthusiastic about pacing based on what a given frontier AI system can do, and how safe we observe it to be. For example, one possible scheme might be a series of “checkpoints”: if models have capability X, then they need to be accompanied by certifications of alignment properties Y and Z — such as some combination of evaluations, interpretability analyses, and audits of training environments — which demonstrate their alignment properties.”
- P9 (Dario Amodei — We Must Pace the Frontier.pdf, p. 1): “Once embedded evaluators are operating within a critical mass of US AI companies, then verifiable pacing becomes more viable. In particular, it becomes possible to pace based on detailed properties of models or training pipelines.”
- P10 (MIRI agreement.pdf, p. 24): “We would prefer to limit training based on the capabilities of the trained system. But no one has the technical ability to confidently predict what a new AI will or won’t be able to do before it is trained. Computational resources are an available proxy.”
- P11 (MIRI agreement.pdf, p. 45): “We envision CTB reviews that also involve capability evaluations to make sure AIs aren’t getting dangerously capable in specific domains. They could also look at the training data to ensure AIs aren’t being trained for specifically dangerous tasks (like automating AI research), or to test for unexpected AI behavior.”
- P12 (2310.20563v2.pdf, p. 5): “Under the RSP framework, AI development should be allowed to continue until auditors have clear evidence that models already possess dangerous capabilities.”

Filed under Verifiability and enforceability:

- P13 (Website text.md, Independent capability evaluation, Under ideal conditions): “However, they only act at the gate, and only on models that labs submit, missing models that are never submitted, models used only inside labs, and risks for which nobody has written a test.”
- P14 (Website text.md, Independent capability evaluation, Failure scenarios): “The lab submits a weaker version or setup (fewer mechanisms, less supporting software), or changes the model after approval. Proving that the tested model is the one in use is the hardest problem; proposed fixes include matching a digital fingerprint of the model's weights and running models on secure hardware.”
- P15 (Website text.md, Independent capability evaluation, Failure scenarios): “Labs keep training, or use a model internally, without submitting it; catching this requires the mechanisms that track computing power.”
- P16 (Pacing The Frontier: An Agenda.webarchive, 4.1. Before pacing): “Furthermore, evaluations can generally only set a lower bound on capability, because of the challenges of elicitation and the risk that models alter their behavior in response to recognizing they are being evaluated.”
- P17 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 41): “Currently, external evaluations rely almost entirely on trust that AI developers are not acting adversarially. Given that the present threat model and international verification context involve a substantial departure from this assumption, significant changes are needed.”
- P18 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 41): “Existing problems include: Evaluators may not be able to elicit the highest level of capability that could occur in deployment, e.g., due to lack of evaluation resources or access (Casper et al., 2024; METR, 2024), undiscovered capability elicitation techniques (Davidson et al., 2023), or either model developers or models themselves purposefully underperforming (Greenblatt, Roger, et al., 2024; Weij et al., 2024).”
- P19 (2503.18956v1.pdf, p. 10): “It is also impossible to anticipate all the scenarios in which AI could cause harm, and all the dangerous capabilities that could enable those scenarios.44 Therefore, evaluations cannot provide total confidence in a model’s safety—nor do researchers claim they can. As the UK AISI has stated, evaluations cannot currently ‘act as a ”certification” function (i.e., provide confident assurances that a particular system is ”safe”).’”
- P20 (Dario Amodei — We Must Pace the Frontier.pdf, p. 1): “Embedded evaluators can check at the level of nuts and bolts whether an AI company is actually following the training, deployment, operational, and safeguards practices they claim to be following. Any pacing commitments will inevitably involve a lot of ambiguity, judgement calls, and “letter of the law vs spirit of the law”, and it seems vital to have a neutral third party who can actually see the details.”
- P21 (2310.20563v2.pdf, p. 6): “This approach relies on having an exhaustive list of scenarios, an exhaustive list of dangerous capabilities, and an exhaustive set of evaluations that can track those capabilities with proven accuracy. None of these exist. Neither experts nor RSP proposals have concrete or comprehensive lists of dangerous scenarios, exhaustive lists of dangerous capabilities, or reliable evaluations for those capabilities.”
- P22 (MIRI agreement.pdf, p. 23): “(e) In the event that monitoring indicates worrisome AI capabilities or behaviors, the CTB can issue an order to pause a training run or class of training runs until it deems it safe for the training run to proceed.”
- P23 (Verification Plan - AI 2040 Plan A.pdf, p. 2): “For workloads that consist of final training runs there can be an extra step that involves running evaluations that also get verified for correctness, and then final model approval for release leads to the model weights being downloaded from the opaque internal database and transported to the inference-only clusters.”
- P24 (Hardwired Pause.pdf, p. 145): “Existing methods of evaluating models are imperfect and could misestimate critical safety-relevant properties, leading to a false sense of security regarding whitelisted models.”

Filed under Regulatory burden:

- P25 (Website text.md, Independent capability evaluation, Regulatory burden): “Governments need accredited evaluators (today, national AI safety institutes and some private auditors), with scarce experts and secure facilities for testing models without exposing them. They must also set thresholds and decision rules in advance – including what happens when results are inconclusive – and agree to recognise each other's results.”
- P26 (Website text.md, Independent capability evaluation, Regulatory burden): “Testing capacity must keep up with the pace of frontier releases, and regional institutes could serve states without their own.”
- P27 (Website text.md, Independent capability evaluation, Under ideal conditions): “Testing also requires scarce experts, while frontier models are released every few months.”
- P28 (2503.18956v1.pdf, p. 20): “Under an international agreement, AISIs would likely need to be able to mutually recognise each other’s evaluation results. As Ziosi and others explain, this is because AISIs may only be able to conduct evaluations requiring high levels of model access and security clearance on models developed in their jurisdiction.”
- P29 (2503.18956v1.pdf, p. 20): “They also recommend establishing ‘regional AISIs’ to support states that lack AISIs or the expertise and resources necessary for auditing.”
- P30 (2503.18956v1.pdf, p. 24): “The joint testing of Anthropic and OpenAI’s models by the UK and US AISIs demonstrates the viability of third-party audits by public bodies and information sharing among international AISIs.”
- P31 (Pacing The Frontier: An Agenda.webarchive, 3.5 Case B: Restricting access to dangerous biological capabilities): “Coordination: The control surface here is less widely legible than in the compute cap example, and relies upon the existence of a trustworthy evaluator with sufficient expertise to make determinations. Participating governments would need to agree on evaluation standards, and recognize qualified evaluators.”
- P32 (Pacing The Frontier: An Agenda.webarchive, 5.1. Covered developers): “They may have to document all training runs, run intense evaluations at each checkpoint, host auditors, and await legal review for deployments. This is both a burden and a source of a potential moat: the fixed cost of establishing such a function is a barrier to new entrants.”
- P33 (MIRI agreement.pdf, p. 45): “Evaluations are conducted at CTB facilities or monitored CCCs, by CTB officials. Officials from Parties to the Agreement may be informed which tests are conducted, and the CTB may provide a summary of the test results. Parties will not gain access to AI models they did not train, except when granted access by the model owner, and the CTB will take steps to ensure the security of sensitive information.”
- P34 (AI-2040.pdf, p. 56): “Concretely, we could have a system where the US and Chinese regulators each pick third-party risk assessors who periodically evaluate companies and assess the level of extreme risk (or precursors to extreme risk) over that period. The regu‐lators would decide on risk thresholds for what is allowed.”
- P35 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 41): “If there are irreparable vulnerabilities in existing AI hardware, it could take multiple years before the seemingly simple guarantees necessary for authentic model evaluations—the correct model is evaluated, and sensitive information is not leaked—can be achieved with high confidence.”
- P36 (Dario Amodei — We Must Pace the Frontier.pdf, p. 1): “I believe all frontier labs should partner with government to formalize the idea of permanent embedded evaluators to better prevent and document internal alignment incidents like those that have occurred in the last few months, and to implement regulation focused on keeping capabilities in balance with safety.”

Filed under Robustness and flexibility:

- P37 (Website text.md, Independent capability evaluation, Failure scenarios): “Tests can be updated quickly, and a gate can be lifted model by model. However, the science remains immature, test questions leak into training data, and confidence in the results weakens precisely as models become more capable.”
- P38 (Website text.md, Independent capability evaluation, Under ideal conditions): “Under ideal conditions, they therefore catch gains from every route, whether these come from more computing power, better algorithms, more training after the main run, or better ways of drawing out what a model can do. Used as a gate (e.g. "no release or further training above this threshold"), they act directly on what pacing is ultimately concerned with.”
- P39 (Website text.md, Independent capability evaluation, Failure scenarios): “Evaluators lack time, access or experts, or are captured by the labs they test. In turn, thresholds become targets that labs train their models to pass.”
- P40 (Building the Pause button.pdf, p. 3): “Yet dangerous capability evaluations fail to address unknown failure modes.”
- P41 (Building the Pause button.pdf, p. 4): “The threshold can be adjusted when a model reaches a given level of performance using fewer computational resources than the previous state of the art. While evaluations are not sufficient as a direct primary trigger for a pause due to unknown risks, they are valuable for calibrating the compute threshold itself over time against known capability benchmarks.”
- P42 (Building the Pause button.pdf, p. 4): “And until the science of evaluations progresses (Apollo Research, 2024), a substantial safety margin to account for their imprecision would be necessary.”
- P43 (Dario Amodei — We Must Pace the Frontier.pdf, p. 1): “Testing and evaluation of AI models becomes more diﬃcult as they increase in capabilities. More intelligent models are more capable of deceiving tests, and thus may appear aligned while having serious problems that go undetected.”
- P44 (MIRI agreement.pdf, p. 45): “These tests will inform whether the thresholds set in Article IV, Article V, Article VII, and Article VIII need to be revised. The methods used for reviews will be determined by the CTB and may be updated.”
- P45 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 42): “Due to the risk of under-eliciting capabilities, model evaluations may not be able to assess risks from advanced AI systems, including in a verification context.”
- P46 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 144): “For instance, techniques for capability elicitation (assisting with evaluation efficacy) may benefit from work by automated researchers.”
- P47 (Hardwired Pause.pdf, p. 46): “As such, whitelisting processes may evolve over time in response to input from improved understanding of AI safety, newly discovered adversarial methods for jailbreaking or eliciting dangerous capabilities, empirical evidence about AI models’ effects on society, or input from affected constituencies.”
- P48 (2310.20563v2.pdf, p. 6): “Looking for an exhaustive list of scenarios is a flawed exercise in itself, in a domain where capabilities of AI systems are regularly discovered long after they are deployed to millions of people.”

Filed under Invasiveness for labs:

- P49 (Website text.md, Independent capability evaluation, Introduction): “In an independent capability evaluation, an assessor gets controlled access to a specific version of a model before a decision is made, such as releasing it or training it further.”
- P50 (Dario Amodei — We Must Pace the Frontier.pdf, p. 1): “Each frontier AI company commits to giving ongoing, employee-like access to a team of embedded third-party evaluators (such as METR), whose role is to verify adherence to safety practices and commitments, report incidents, and help assess the alignment of not just completed AI models but training pipelines and processes.”
- P51 (Dario Amodei — We Must Pace the Frontier.pdf, p. 1): “Access to workspaces, tools, and permissions mostly comparable to what internal risk assessment teams have. We’ll make some exceptions, such as where the law or our contracts require it, or to protect customers’ and partners’ private information. We’ll also establish strong internal norms reinforcing reviewers’ access to relevant information, including through live conversations with employees.”
- P52 (2503.18956v1.pdf, p. 20): “These auditors would only require black-box access, whereby they interact with a model like a normal user and assess its outputs.”
- P53 (2503.18956v1.pdf, p. 20): “Other evaluations require grey or white-box access, allowing auditors to examine a model’s ‘inner workings’.95 At most, this includes weights, activations, and gradients, and the ability to fine-tune the model.”
- P54 (2503.18956v1.pdf, p. 26): “These audits should include evaluations conducted by AISIs or other public bodies with grey or white box access to models. Evaluations should occur during development at intervals approved by AISIs.”
- P55 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 42): “While evaluations are sometimes conceptualized as a static set of questions to which a model generates responses, effective evaluations may require more access, such as fine-tuning or access to model internals (Bucknall & Trager, 2023; Casper et al., 2024). In that case, lower-tech approaches, such as using inspectors in a mutually trusted data center with strong security, may be desirable, as they allow evaluators substantial access.”
- P56 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 100): “On-chip and data center-level security mechanisms allow for secure external evaluations. The model remains with the developer, an inspector can be confident that the evaluations were properly run and not spoofed, and the developer cannot see what evaluations were run.”
- P57 (Pacing The Frontier: An Agenda.webarchive, 4.3. During pacing): “Mandatory evaluation by third parties may increase the risk of leaks and industrial espionage.”
- P58 (Pacing The Frontier: An Agenda.webarchive, 4.5 Case A: A cap on frontier training) [also about: Cloud workload metering]: “Continued access to compute may be contingent on the developer granting third-party evaluators visibility into every run, which can be evidenced by logs of compute usage obtained from the compute provider.”
- P59 (MIRI agreement.pdf, p. 23): “(d) The CTB may monitor such training runs, and the Party will provide checkpoints of the model to the CTB upon request, including the final trained model [initial details for such monitoring would need to be described in an Annex].”
- P60 (AI-2040.pdf, p. 56): “Ideally: (1) each risk assessor would evaluate all relevant AI companies in both the US and China, (2) AI companies from both countries would be legally compelled to let risk assessors interview their employees, and (3) the risk assessors would aim to be transparent in their methodology.”

For each criterion:

1. Choose the level whose wording the passages support best. Choose by the wording of the level, not by how good the mechanism seems overall.
2. Name the passages you relied on, by identifier.
3. Give one sentence of justification that a reader can check against those passages.
4. If the passages do not allow a choice between levels, do not guess: answer with no level, and say in a sentence what is missing.
5. For "Verifiability and enforceability", name the failure scenario you scored.
6. Score this mechanism alone. Where a passage is marked as also about another mechanism, do not count what that other mechanism does, asks of anyone or costs.

Return only this, as JSON, and make sure it is valid JSON (no comma before a closing brace):

{"mechanism": "evaluations", "run": RUN_NUMBER, "model": "<the exact model name you are running as, if you know it, otherwise \"unknown\">", "scores": {
  "<criterion id>": {"level": 3, "passages": ["P1", "P4"], "justification": "...", "scenario": "..."}
}}

Use "level": null when you cannot score a criterion. Leave out "scenario" except for verifiability. The five criterion ids are: targeting, verifiability-and-enforceability, regulatory-burden, robustness-and-flexibility, invasiveness-for-labs.
