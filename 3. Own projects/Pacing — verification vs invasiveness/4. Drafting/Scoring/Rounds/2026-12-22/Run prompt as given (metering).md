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

The mechanism: Cloud workload metering.

The passages (each has an identifier, the criterion it was filed under, and its source; some are marked as also about another mechanism):

Filed under Targeting:

- P1 (Website text.md, Cloud workload metering, Under ideal conditions): “Within the cloud, coverage is broad, extending to every customer above a threshold, including small and foreign ones. As a result, metering bites hardest on smaller labs and academics who depend on the cloud, rather than on leading labs with their own data centres.”
- P2 (Website text.md, Cloud workload metering, Under ideal conditions): “billing records show how much computing power was used but not what for: research classifiers distinguish training from other work with about 95% accuracy, which is too unreliable for enforcement.”
- P3 (2403.08501v2.pdf, p. 9): “The intent of the proposed regulatory frameworks is not to encompass the entirety of compute providers' customer base indiscriminately. Rather, the focus is limited to those actors who are in a position to develop or deploy frontier AI systems—based on their compute usage—warranting closer scrutiny and potential regulation. This targeted approach ensures that regulatory measures are both effective and proportional, avoiding unnecessary encumbrances on smaller entities or individual users who do not fall within the relevant frontier AI activities.”
- P4 (2403.08501v2.pdf, p. 16): “AI safety regulations could be applied only to those using large amounts of compute and waived for smaller customers.”
- P5 (2403.08501v2.pdf, p. 23): “Given the large scale of the frontier AI workloads we are interested in detecting and classifying, we can place a strong initial filter on which specific workloads warrant attention, ignoring the vast majority of workloads run on a compute provider’s infrastructure.”
- P6 (2403.08501v2.pdf, p. 25): “Lastly, even a 5% error rate may be prohibitively high in production, given the potential consequences of reporting a false positive to a regulator.”
- P7 (2403.08501v2.pdf, p. 39): “Increasing regulatory requirements on both compute providers and customers can increase the barriers to entry, preventing smaller, less well-resourced actors from entering the market. This risks intensifying power concentration among hyperscalers.”
- P8 (2402.08797v1.pdf, p. 63): “A skeptic might worry that even a presently high threshold for KYC checks will ultimately cover a sizable portion of the AI industry as compute usage increases, causing significant frictions to economic activity.”
- P9 (2402.08797v1.pdf, p. 68): “For example, the executive order directs the U.S. Department of Commerce to establish Know-YourCustomer requirements for the provision to foreigners of enough compute to train a 1026 operations model.132 Buying that amount of compute from a cloud compute provider would currently cost no less than $100 million at on-demand prices.133 No individual consumer, or even university lab or start-up, is going to be operating at that level, only large companies.”
- P10 (2402.08797v1.pdf, p. 40): “As a risk-reducing policy, reporting compute usage critically relies on compute usage as a proxy for risk. But, as we discuss in Section 3.A, compute usage is a good high-level proxy for risk for general-purpose frontier AI systems, but not necessarily for some narrow AI capabilities.”
- P11 (Building the Pause button.pdf, p. 17): “By tying compute access to verified identities, declared project purposes, and auditable records, this approach creates a transparent, traceable system that deters misuse. It ensures that high-risk actors (such as sanctioned entities or anonymous users seeking to train powerful models) are blocked or flagged.”
- P12 (Issue Brief: Measuring Training Compute - Frontier Model Forum.pdf, p. 1): “Developing principled standards for measuring training compute is essential for ensuring that safety measures are applied in a proportionate and appropriate way.”

Filed under Verifiability and enforceability:

- P13 (Website text.md, Cloud workload metering, Under ideal conditions): “leading labs increasingly train on their own or partners' hardware, which falls outside metering unless on-site reporting is added;”
- P14 (Website text.md, Cloud workload metering, Under ideal conditions): “With honest providers, identity checks that stop customers from splitting work across accounts, and labels linking all the training runs of one model, a limit on training can be enforced for cloud customers; evading a reporting threshold for the very largest training runs would require spreading the work across more than ten providers.”
- P15 (2403.08501v2.pdf, p. 9): “Several of these techniques could be used in real-time to establish whether a customer is engaging in an activity that might be subject to regulatory oversight.”
- P16 (2403.08501v2.pdf, p. 25): “The difficulty of classifying workloads increases if a compute customer is actively trying to disguise the nature of their workload. This kind of obfuscation may become likely in cases where a customer has a strong financial, criminal, or political incentive to avoid regulatory oversight.”
- P17 (2403.08501v2.pdf, p. 38): “Detecting training runs distributed across the data centers of a single provider is relatively straightforward due to the provider’s consolidated insight into infrastructure and relevant customer metrics. However, when workloads are distributed across multiple providers, compute providers face significant challenges in consolidating data for analysis.”
- P18 (2403.08501v2.pdf, p. 33): “It could be desirable to be able to prevent or pause runs if the total amount of compute used exceeds the limit permitted by present approvals, if deployed models are actively causing harm, or if the developer is on the Entity List. Compute providers already have the ability to ration or cut off compute access to their customers.”
- P19 (2403.08501v2.pdf, p. 39): “Since the AI developer and the compute provider are essentially the same entity, they may be incentivized to collude, weakening the verification and enforcement capabilities provided by an independent compute provider. In such cases, prudential regulations, whistleblower schemes, or even direct inspections by the regulator may be necessary to ensure adequate supervision.”
- P20 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 83): “A key issue is that an adversary could split a single workload so that it appears to be multiple workloads. Know Your Customer (KYC) rules are a step toward such a registry, but they are unlikely to be applicable in the context of international verification.”
- P21 (Building the Pause button.pdf, p. 18): “Cloud providers would log all access and usage patterns, tied to unique user identities and then be required to deny compute access above regulatory thresholds to unverified users. They would also report suspicious activity or unauthorized requests to regulators.”
- P22 (MIRI agreement.pdf, p. 31): “On its own, this does not prevent non-parties from accessing AI chips in Parties remotely (i.e., cloud computing, or Infrastructure-as-a-Service), but such chips would be under CTB monitoring to ensure they are not being used in violation of Article IV.”
- P23 (Hardwired Pause.pdf, p. 51): “Inference traffic and power usage would be reported per cluster and reconciled to power station and inference provider records.”
- P24 (Pacing The Frontier: An Agenda.webarchive, §4.5): “Continued access to compute may be contingent on the developer granting third-party evaluators visibility into every run, which can be evidenced by logs of compute usage obtained from the compute provider.”

Filed under Regulatory burden:

- P25 (Website text.md, Cloud workload metering, Introduction): “It requires no new technology and exposes relatively little, because providers report numbers they already hold.”
- P26 (Website text.md, Cloud workload metering, Regulatory burden): “Regulators set common counting rules and thresholds, receive providers' reports, and audit their records and identity checks. Most of the work therefore falls on providers and reuses billing and customer checks that already exist for export controls, while agreed counting conventions avoid disputes about what counts.”
- P27 (Website text.md, Cloud workload metering, Regulatory burden): “Reconciling reports across countries would, however, require an international body, for example one modelled on the Financial Action Task Force against money laundering.”
- P28 (2403.08501v2.pdf, p. 14): “Compute providers are inherently record keepers by virtue of their role and technical necessity. They store and process valuable technical data during large AI deployments and training runs for billing purposes, resource management, and service-level agreement tracking (see Section 3 for more detail).”
- P29 (2403.08501v2.pdf, p. 11): “Leveraging compute in this manner can help reduce regulatory burdens because each compute provider (i) typically services multiple AI firms,12 thereby streamlining the regulatory process, and (ii) screens potential targets for regulation by the scale of compute usage (which can be supplemented by further criteria), whether it is used for training or deployment.”
- P30 (2403.08501v2.pdf, p. 28): “While strict internal policies are necessary to ensure the integrity of such metadata, this kind of usage policy would likely not require any significant deviation from existing policies for sensitive customer data handling, or deviation from the kinds of data that are already often collected (AWS, 2024g; CoreWeave, 2022; FluidStack, 2022; Google Cloud, 2024c; Lambda Labs, 2022; Microsoft, 2024a).”
- P31 (2403.08501v2.pdf, p. 34): “Ongoing training and government and industry engagement could help ensure expectations are clear and requirements are met in a way that minimizes regulatory burden. Additional government capacity would likely be required to ensure appropriate spot checks and investigations can be carried out.”
- P32 (2403.08501v2.pdf, p. 34): “Building on existing efforts, the US could establish a centralized authority within the Department of Commerce responsible for AI risk management and engagement with compute providers and AI developers.”
- P33 (2403.08501v2.pdf, p. 36): “International compute oversight coordination could be developed in a similar form to the Financial Action Task Force, which currently works to achieve international consistency in the application of anti-money laundering and counter-terrorism financing (AML/CTF) safeguards and regulations (Financial Action Task Force, 2024b). A similar body for compute oversight could facilitate information sharing and help align regulatory approaches and enforcement between international jurisdictions (Egan & Heim, 2023).”
- P34 (Building the Pause button.pdf, p. 18): “Governance would require governments or an international regulatory body to mandate that largescale compute providers (e.g. AWS, Microsoft Azure, Google Cloud) implement KYC protocols for users exceeding defined compute thresholds. This would include identity verification, documentation of intended AI projects, and confirmation of compliance with safety regulations. Cloud providers would be legally obligated to collect and maintain these records and report suspicious activity to oversight bodies.”
- P35 (Building the Pause button.pdf, p. 18): “Regulators would inspect cloud providers’ KYC records, usage logs, and system configurations to ensure proper implementation. Identity checks would be cross-referenced with global watchlists to flag unauthorized users.”
- P36 (Issue Brief: Measuring Training Compute - Frontier Model Forum.pdf, p. 1): “Comprehensively assessing and reporting on every variant would be extremely expensive and provide limited additional information.”

Filed under Robustness and flexibility:

- P37 (Website text.md, Cloud workload metering, Failure scenarios): “Thresholds and counting rules are easy to update, and metering can be lifted without leaving anything behind. However, its coverage erodes as frontier training moves off the cloud.”
- P38 (Website text.md, Cloud workload metering, Failure scenarios): “Leading labs move frontier training to their own data centres, where provider and developer are the same company.”
- P39 (Website text.md, Cloud workload metering, Failure scenarios): “Work is split across accounts, shell companies, providers or countries to stay under the limit; identity checks and project labels make this costly, but not impossible.”
- P40 (2403.08501v2.pdf, p. 33): “Furthermore, the threshold should be constantly re-evaluated as frontier AI evolves and algorithmic innovations reduce the cost of training powerful systems and if our understanding of how to predict risks from compute in particular systems grows (Pilz et al., 2024).”
- P41 (2403.08501v2.pdf, p. 37): “In order to ensure that infrastructure governance measures are effective, regulators and compute providers need to be kept aware of how the state-of-the-art algorithms and hardware are changing; classification techniques need to be updated over time to track these advancements.”
- P42 (2403.08501v2.pdf, p. 38): “Practically, this leads to the necessity of involving more than ten compute providers to distribute the workload sufficiently to circumvent the threshold. This requirement imposes substantial logistical and performance challenges.”
- P43 (2403.08501v2.pdf, p. 36): “Unilateral action by any one country—even those with a significant IaaS market share like the US—also risks incentivizing compute providers and customers to shift to lower regulatory environments.”
- P44 (2403.08501v2.pdf, p. 40): “Moreover, the viability of compute as a governance node may be challenged by developments in hardware and software, which could reduce the need for large-scale data center usage (Sastry et al., 2024; Pilz et al., 2024). These proposals should therefore be complemented by other regulatory measures as required.”
- P45 (2402.08797v1.pdf, p. 60): “This method allows for more flexible and context-sensitive regulation than broad brush policies (like denying chips). Regulation could adapt to the rapidly evolving landscape of AI development and deployment while ensuring compliance with established legal and ethical standards.”
- P46 (2402.08797v1.pdf, p. 71): “Regulatory thresholds (like a training compute threshold of 1026 operations) or listbased controls on technologies, such as those used in export controls, can become outdated fairly quickly. This applies in both directions: changing circumstances might mean that controls are either too loose—e.g., because a new technology has not yet been controlled, or an old technology has become newly riskier—or too strict—e.g., because a controlled item is freely attainable on the open market (Mastanduno 1992).”
- P47 (Pacing The Frontier: An Agenda.webarchive, §5.1): “If compute providers become enforcement points (see §4.5 ), a developer might opt to integrate vertically, building its own datacenters or moving to compute providers in jurisdictions where it expects favorable enforcement.”
- P48 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “Then keeping tabs on the rest of the smaller clusters and taking measures to avoid them being possibly used in a covert project. We are not confident in the modelling of this concentration in datacenter sizes, so the exact cutoffs and interventions may need to be different.”

Filed under Invasiveness for labs:

- P49 (Website text.md, Cloud workload metering, Introduction): “It requires no new technology and exposes relatively little, because providers report numbers they already hold.”
- P50 (Website text.md, Cloud workload metering, Failure scenarios): “Records of who trains what, and when, become a target for espionage.”
- P51 (2403.08501v2.pdf, p. 15): “For example, high-level compute utilization data could be made available to regulators upon request, while detailed retained information may be kept confidential unless required for enforcement or legal proceedings.”
- P52 (2403.08501v2.pdf, p. 16): “Spot checks (including those triggered by reports or events that raise suspicion) may be adequate for less risky activities, while continuous monitoring to ensure that customer-submitted records are accurate may be mandated for riskier ones.”
- P53 (2403.08501v2.pdf, p. 17): “On the most basic level, regulation could be crafted to require providers to refrain from providing compute to developers to train a model above a certain threshold until the developer proves they have taken appropriate regulatory steps, such as notifying the government of a large training run or obtaining relevant approvals.”
- P54 (2403.08501v2.pdf, p. 33): “For example, rather than reporting all metrics to the US government, compute providers could instead only report when they have reasonable grounds to suspect a violation of regulations or standards has occurred.”
- P55 (2403.08501v2.pdf, p. 39): “Since the AI developer and the compute provider are essentially the same entity, they may be incentivized to collude, weakening the verification and enforcement capabilities provided by an independent compute provider. In such cases, prudential regulations, whistleblower schemes, or even direct inspections by the regulator may be necessary to ensure adequate supervision.”
- P56 (2402.08797v1.pdf, p. 40): “We note that this information would likely be both strategically and commercially sensitive. A regulator aggregating such information would have great insight into the state of frontier capabilities and their attendant commercial and national security opportunities and risks. This information would be a uniquely attractive target for commercial and sovereign espionage.”
- P57 (2402.08797v1.pdf, p. 62): “For example, required reporting from cloud providers on customer usage could reveal sensitive information about companies or individuals. This visibility may reveal information about computational activities in which individuals have a legitimate privacy interest,121 or in which companies have a trade secret interest.”
- P58 (2402.08797v1.pdf, p. 70): “Take KYC for cloud AI training: applying KYC only to direct purchasers of large amounts of cloud AI compute capacity (as Executive Order 14110 proposes) would impose almost no privacy burdens on consumers. KYC could also feasibly draw on indicators already readily available—such as chip hours, types of chips, and how GPUs are networked—preserving privacy for compute providers and consumers (Egan and Heim 2023).”
- P59 (MIRI agreement.pdf, p. 32): “Depending on the mix of verification methods adopted, some Parties may use analogous methods, building on the light-touch monitoring that is common practice for cloud computing providers to collect about customer workloads.”

For each criterion:

1. Choose the level whose wording the passages support best. Choose by the wording of the level, not by how good the mechanism seems overall.
2. Name the passages you relied on, by identifier.
3. Give one sentence of justification that a reader can check against those passages.
4. If the passages do not allow a choice between levels, do not guess: answer with no level, and say in a sentence what is missing.
5. For "Verifiability and enforceability", name the failure scenario you scored.
6. Score this mechanism alone. Where a passage is marked as also about another mechanism, do not count what that other mechanism does, asks of anyone or costs.

Return only this, as JSON, and make sure it is valid JSON (no comma before a closing brace):

{"mechanism": "metering", "run": RUN_NUMBER, "model": "<the exact model name you are running as, if you know it, otherwise \"unknown\">", "scores": {
  "<criterion id>": {"level": 3, "passages": ["P1", "P4"], "justification": "...", "scenario": "..."}
}}

Use "level": null when you cannot score a criterion. Leave out "scenario" except for verifiability. The five criterion ids are: targeting, verifiability-and-enforceability, regulatory-burden, robustness-and-flexibility, invasiveness-for-labs.
