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

The mechanism: Chip production ledger.

The passages (each has an identifier, the criterion it was filed under, and its source; some are marked as also about another mechanism):

Filed under Targeting:

- P1 (2402.08797v1.pdf, p. 68): “In particular, as we have discussed, AI-relevant chips are a small and distinct subset of all computer chips. The large-scale computational resources needed for frontier AI systems are both unattainable for virtually all but the wealthiest consumers and reasonably easy to distinguish from other computations with minimally intrusive inspections.”
- P2 (2402.08797v1.pdf, p. 69): “Data-center AI chips are a minor segment of overall and high-end chip production. For 2022, we estimate that the number of high-end data center AI chips constituted less than 1% of all high-end (≤7 nm) chips and less than 1 in 400,000 (0.00026%) of every chip produced.”
- P3 (2402.08797v1.pdf, p. 69): “However, this may not always be the case: there is a risk that consumer-scale and AI computation of concern become less separable over time. AI is not inherently limited to data center-grade AI chips, and the landscape of AI hardware will continually evolve in response to technological advancements, regulatory constraints, and the changing needs of AI applications. No foundational facts rule out the technical possibility of training models by linking together many gaming GPUs, either in a dedicated cluster or via massively decentralized training (which is currently technically infeasible).”
- P4 (2402.08797v1.pdf, p. 41): “It may be possible to limit chip tracking requirements to specific chips (or volumes of chips) where individuals’ privacy interests are less present, while still retaining the possible benefits of chip-tracking.”
- P5 (MIRI agreement.pdf, p. 28): “This threshold has limited impact on hobbyists and consumers. Very few individuals own more than 16 H100s. In mid-2025, a set of 16 H100 chips cost around $500,000.”
- P6 (Building the Pause button.pdf, p. 19): “However, AI chips pose unique challenges: millions are produced annually, they are easily portable, and they power a wide range of civilian and commercial uses.”
- P7 (Pacing The Frontier: An Agenda.webarchive, Considerations for choosing a control surface): “However, these upstream goods, being far removed from the final product which carries the risks, are difficult to precisely target, and so restricting them will affect harmful and beneficial activities alike.”
- P8 (Hardwired Pause.pdf, p. 49): “If states parties had sufficient confidence in the hardware-based guarantees, and the residual training factors of inference-only accelerators were low enough to be considered negligible, then inference-only chips might be exempt from tracking.”
- P9 (Website text.md, Chip production ledger): “Since AI chips are easy to distinguish from other chips, other industries are hardly affected. However, the ledger misses who rents chips through the cloud, as well as gains from better algorithms or training methods.”
- P10 (Website text.md, Chip production ledger): “On its own, a ledger does not slow AI development, since it records chips but limits no training.”

Filed under Verifiability and enforceability:

- P11 (2402.08797v1.pdf, p. 40): “Policymakers could require chip producers, sellers, and resellers to report transfers of AI chips. These transfers could be registered in a ledger, which could then be audited to detect and assign liability for diversion (Fist and Grunewald 2023; Shavit 2023).”
- P12 (2402.08797v1.pdf, p. 41): “One might still worry that unscrupulous fabs might not properly register all of their output. While in practice it seems unlikely that fabs would underreport their output to manufacture “ghost chips,” there are mechanisms to detect such underreporting.”
- P13 (Building the Pause button.pdf, p. 17): “While the registry itself would not control exports, it would feed into risk flags, compliance checks, and sanctions regimes that make up enforcement. Governments could use registry data to deny licenses to exporters with suspicious reporting patterns, investigate diversion risks from downstream clients, and coordinate trade restrictions against violators.”
- P14 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “Our covert project supplement estimates that even a competently-executed covert diversion effort would net a median of about 0.5% of the world’s AI-relevant compute (80% CI: 0.1% to 1.4%) as ‘dark compute’ at the start of the deal, 7 which given the likelihood of compute-dependence of frontier progress, should buy the deal a lot of time and stability.”
- P15 (MIRI agreement.pdf, p. 28) [also about: Physical chip inspection]: “One significant challenge is providing justified confidence that one Party is not doing a secret AI project with non-declared AI chips. Chip centralization provides some assurance, but it may not be sufficient if some country could purposefully undermine its own domestic centralization efforts.”
- P16 (MIRI agreement.pdf, p. 52): “For international verification, this data provides some assurance against state-run secret projects; even classified government programs will likely have sourced their chips through traceable channels at some point in the supply chain.”
- P17 (Hardwired Pause.pdf, p. 78): “If either state refused to cooperate with the census, it is unlikely the other could force it to make any meaningful attempt to locate pre-pause hardware, much less to register it with the regime.”
- P18 (Hardwired Pause.pdf, p. 82): “The various sources of evidence listed in this section would provide multiple lines of defense against a thorough census missing pre-pause chips.”
- P19 (Hardwired Pause.pdf, p. 84): “Table 5.1 illustrates the calculation, giving conservative estimates of 12k total H100e in the U.S. and 11k H100e in China.”
- P20 (Hardwired Pause.pdf, p. 114): “In this case, China might conceal an amount roughly equal to its pre-pause diverted stock; in the U.S., it would likely be more difficult to conceal a large stock owing to the relatively greater difficulty of keeping secrets.”
- P21 (Hardwired Pause.pdf, p. 50): “State requisition and concealment of pre-pause chips would be visible primarily as gaps in the census.”
- P22 (AI-2040.pdf, p. 47): “The US knows that 3M H100-equivalents of chips were smuggled into China during 2028 because of the declarations from Nvidia, TSMC, and others in the Western supply chain. 2M of these are traced to their end location in China by sales records through various southeast Asian intermediaries, leaving 1M unaccounted for, more than the US would expect if China was being honest.10 The US now has circumstantial evidence that China is doing a covert project.”

Filed under Regulatory burden:

- P23 (2402.08797v1.pdf, p. 40): “Implementing an international AI chip registry could involve cooperation from players in the AI chip value chain. Semiconductor fabs, assembly and test firms, and end users (especially cloud providers) could track these chips to ensure a chain of custody and a secure supply chain without diversion or smuggling. A physical unique identifier could be added to each AI chip during production.”
- P24 (Building the Pause button.pdf, p. 17): “All manufacturers of qualifying chips would be required to register their facilities and report production volumes and destinations. This registry would be maintained by an international technical oversight body, which could operate similarly to the Nuclear Suppliers Group or Wassenaar Arrangement, providing shared visibility and signaling potential risks to national regulators.”
- P25 (Building the Pause button.pdf, p. 17): “Verification would involve regular and surprise audits of chip production and distribution records. Inspectors, who would be appointed by an international oversight body or national regulators, would cross-check registry entries with fab output logs and facility-level records, customs and shipping documents, and purchase and deployment data from major cloud or compute users.”
- P26 (Building the Pause button.pdf, p. 19): “However, AI chips pose unique challenges: millions are produced annually, they are easily portable, and they power a wide range of civilian and commercial uses. As such, this mechanism must be automated, scalable, and globally coordinated to be effective.”
- P27 (Building the Pause button.pdf, p. 19): “To account for global scalability, particularly in countries with limited regulatory capacity, international funding or technical support may be needed to build out verification infrastructure. Without routine and credible verification, chain-of-custody systems risk becoming symbolic rather than operational.”
- P28 (Building the Pause button.pdf, p. 28): “Certain mechanisms of compute governance that we have proposed (such as a global compute supply registry for advanced chips) could be launched through voluntary coordination and soft-law incentives, creating early visibility into compute flows without requiring immediate legal mandates.”
- P29 (Hardwired Pause.pdf, p. 61): “For example, treaty authorities will require sufficient human resources, data processing and analysis, and accounting procedures to manage the compute ledger with fairness, accessibility, and transparency.”
- P30 (Hardwired Pause.pdf, p. 79): “Most accelerators would be voluntarily declared by their owners, for a variety of reasons: failing to do so would be illegal and ownership is concentrated among a few large businesses (see Section 5.5.1); registering chips for transitional inference service would likely be the most lucrative use for them; and most owners would already have declared their accelerators as a tax writeoff at the time of purchase, making it unlikely that they could get away with evasion.”
- P31 (MIRI agreement.pdf, p. 26): “Within 120 days of the Agreement entering into force, Parties submit to the CTB a register of their CCCs. The register must include the location, type, quantity, serial or other unique identifiers where available, and associated interconnects of all AI chips in the CCCs. Each Party provides the CTB with an updated and accurate register no later than every 90 days.”
- P32 (MIRI agreement.pdf, p. 52): “International inspectors could conduct spot checks on limited samples of sales data rather than reviewing complete records.”
- P33 (AI-2040.pdf, p. 8): “The initial chip declaration would only involve companies whose purchases exceed 10k H100e (which costs ~$100M). Within a year, every company owning above 0.001% of the world’s compute (~2,800 H100e, costing ~$18M at the time) has its holdings accounted for.”
- P34 (Website text.md, Chip production ledger): “It builds on export-control licensing and on records firms already keep (for example for tax deductions and warranties), although tracking millions of chips a year by serial number must be automated.”

Filed under Robustness and flexibility:

- P35 (MIRI agreement.pdf, p. 8): “First, the fast grind of algorithmic progress: historical trends in AI algorithmic progress indicate that the number of operations used to train an AI to a given capability level drops by 3× each year [50]. This means that each year, the threshold size of AI chip clusters that must be monitored to maintain the same level of verification of final AI capabilities would also decrease by 3×. If such trends are not interrupted, widespread consumer computers would eventually become dangerous, and it would be insufficient to monitor data center AI chip use.”
- P36 (MIRI agreement.pdf, p. 28): “Despite potential enforcement challenges, it is possible that this definition would need to be revised and the threshold brought lower (e.g., 8 H100-equivalents). In our agreement, the CTB would be tasked with assessing this definition and changing it as needed.”
- P37 (MIRI agreement.pdf, p. 28): “Consolidating AI chips gets harder as the allowable quantity shrinks. Finding data centers with 100,000 chips is easy; finding those with 10,000 is likely also relatively easy; with 1,000 it’s unclear; and below 100, it may start to become quite difficult.”
- P38 (MIRI agreement.pdf, p. 9): “Simply monitoring newly produced chips is insufficient for our goals due to the existing chip stock. One might argue that new chips will comprise a much larger fraction of the world’s computing power than existing chips. However, risk derives from the absolute number of unmonitored chips, not just their proportion in the total chip stock.”
- P39 (Hardwired Pause.pdf, p. 81): “Most units remain with their first owner; over 95% of the world stock by computing power is less than three years old (Epoch AI 2026c,d), shorter than enterprise chips are usually deployed (see Footnote 68), and demand for compute has been quite high for their entire lifespan. As a result, their chains of custody over their entire lifespans would be relatively simple for the census to track through sales records, with multiple data sources giving additional entry points to discover those for which a sale was for some reason not recorded.”
- P40 (Hardwired Pause.pdf, p. 121): “If they could not do better than our nondeniable concealment scenario, for example, the covert evasion ledger could survive roughly six-fold training efficiency gains before China’s covert capacity exceeded the fleet threshold. Achieving the low-cooperation scenario would be sufficient to get both states through the first order of magnitude of training efficiency gains, and achieving the high-cooperation scenario would be sufficient to achieve two orders of magnitude at a 25% allowance.”
- P41 (Hardwired Pause.pdf, p. 121): “Thus, a thorough global accelerator census would not be absolutely required on day one, but would need to be completed shortly after the first order of magnitude of training efficiency gains. However, we do not suggest this to encourage complacency, as an initial failed accelerator census could make it more difficult for a second census to succeed.”
- P42 (Hardwired Pause.pdf, p. 122): “Missing lithography machines, supported by a complete indigenous covert supply chain, could significantly undermine the regime over a period of years by creating a continuous inflow of dark compute into one state.”
- P43 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “This bound should also tighten as the deal goes on, as detection efforts accumulate and more compute is brought under verification.”
- P44 (AI-2040.pdf, p. 50): “Auditors have verified the location of 99% of the compute produced before the deal, and see encouraging signs that the remainder is mostly accounting errors and random low-level smuggling. But they cannot rule out that one or both powers have shipped on the order of 1% of world compute to hidden locations where they intend to defect on the deal and race to superintelligence alone.”
- P45 (Website text.md, Chip production ledger): “When one country uses the ledger to enforce export controls, it pushes rivals to build their own chip supply chain, which then sits outside any future ledger.”

Filed under Invasiveness for labs:

- P46 (Website text.md, Chip production ledger): “AI labs: The ledger shows chip counts and sites, not models, data or workloads.”
- P47 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “Notably, our recommendation for this early chip tracking doesn’t prioritize knowing where this compute is, or what it is being used for.”
- P48 (2402.08797v1.pdf, p. 41): “An international effort to track AI chips would be a significant expansion of governments’ visibility into computational activities. Before committing to such an effort, it is well worth worrying about how such an effort could be misused. For example, what privacy interests could such tracking infringe upon?”
- P49 (Building the Pause button.pdf, p. 18): “The system would begin with unique chip registration at the point of manufacture and continue through a tamper-resistant, centralized database that logs serial numbers, ownership history, declared end-use, and any transfers across organizations or borders.”
- P50 (Building the Pause button.pdf, p. 19) [also about: Physical chip inspection]: “Facilities hosting high-risk chips (such as AI labs or large datacenters) would undergo routine audits by certified third parties. These audits could review compute utilization logs, chip usage declarations, facility access records, physical security measures (e.g., tamper-proof enclosures, access control systems), and cybersecurity protections (e.g., firmware integrity checks, network segmentation).”
- P51 (Building the Pause button.pdf, p. 19): “Domestically, access to sensitive inputs (such as firmware updates, design software, cloud infrastructure, and even electrical or internet connectivity) could be restricted for non-compliant actors.”
- P52 (MIRI agreement.pdf, p. 26): “Parties provide the CTB with advance notice of any planned transfer of AI chips, whether domestic or international, no less than 14 days before the planned transfer. The CTB must approve any transfer before it proceeds. Inspectors are afforded the opportunity to observe the transfer.”
- P53 (MIRI agreement.pdf, p. 51): “Supply chain tracking can help verify that mandatory reporting has captured all relevant compute resources. It will mainly focus on obtaining sales records from AI chip manufacturers and distributors covering the previous few years.”
- P54 (Hardwired Pause.pdf, p. 49): “A census could require declaration of accelerators by current hardware owners and compile information from a variety of sources on the location of each chip, including sales records, tax records of hardware purchasers, inventory records of data center operators, power bills, and chip rental records.”
- P55 (Hardwired Pause.pdf, p. 50): “Transfer of ownership, location, or jurisdiction would require re-registration.”
- P56 (AI-2040.pdf, p. 8): “The US and China negotiate with the countries that have a major role in the chip supply chain, and they require each major datacenter owner (and their upstream suppliers, including chip fabs) to publicly declare their major purchases and sales.26”
- P57 (Verification Plan - AI 2040 Plan A.pdf, p. 1) [also about: Physical chip inspection]: “Every major datacenter owner and companies with a major role in the supply chain publicly declare their records about purchases and sales, and allow auditors and inspectors into each other’s countries and companies to verify the records and count of final chips.”

For each criterion:

1. Choose the level whose wording the passages support best. Choose by the wording of the level, not by how good the mechanism seems overall.
2. Name the passages you relied on, by identifier.
3. Give one sentence of justification that a reader can check against those passages.
4. If the passages do not allow a choice between levels, do not guess: answer with no level, and say in a sentence what is missing.
5. For "Verifiability and enforceability", name the failure scenario you scored.
6. Score this mechanism alone. Where a passage is marked as also about another mechanism, do not count what that other mechanism does, asks of anyone or costs.

Return only this, as JSON, and make sure it is valid JSON (no comma before a closing brace):

{"mechanism": "ledger", "run": RUN_NUMBER, "model": "<the exact model name you are running as, if you know it, otherwise \"unknown\">", "scores": {
  "<criterion id>": {"level": 3, "passages": ["P1", "P4"], "justification": "...", "scenario": "..."}
}}

Use "level": null when you cannot score a criterion. Leave out "scenario" except for verifiability. The five criterion ids are: targeting, verifiability-and-enforceability, regulatory-burden, robustness-and-flexibility, invasiveness-for-labs.
