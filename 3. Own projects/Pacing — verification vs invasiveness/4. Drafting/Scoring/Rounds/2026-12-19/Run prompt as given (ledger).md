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

The passages (each has an identifier, the criterion it was filed under, and its source):

Filed under Targeting:

- P1 (MIRI agreement.pdf, p. 30): “Monitoring AI chip production would have relatively small spillover effects. While some of the same processes also produce other chips (e.g., smartphone chips), the chips themselves are easily differentiated. Chip design would change over time, but as a snapshot, current AI chips would be identifiable via their large high-bandwidth memory (HBM) capacity and specialized matrix-multiply components, among other factors.”
- P2 (MIRI agreement.pdf, p. 28): “This threshold has limited impact on hobbyists and consumers. Very few individuals own more than 16 H100s.”
- P3 (2402.08797v1.pdf, p. 68): “In particular, as we have discussed, AI-relevant chips are a small and distinct subset of all computer chips. The large-scale computational resources needed for frontier AI systems are both unattainable for virtually all but the wealthiest consumers and reasonably easy to distinguish from other computations with minimally intrusive inspections.”
- P4 (2402.08797v1.pdf, p. 41): “It may be possible to limit chip tracking requirements to specific chips (or volumes of chips) where individuals’ privacy interests are less present, while still retaining the possible benefits of chip-tracking.”
- P5 (2402.08797v1.pdf, p. 41): “For example, what privacy interests could such tracking infringe upon? How could corrupt or oppressive policymakers misuse this information? To what extent could small-scale consumers be exempted, and scrutiny focused only on large operators?”
- P6 (Pacing The Frontier: An Agenda.webarchive, 3.2. Targeting and tradeoffs): “However, these upstream goods, being far removed from the final product which carries the risks, are difficult to precisely target, and so restricting them will affect harmful and beneficial activities alike.”
- P7 (Pacing The Frontier: An Agenda.webarchive, 3. Pace What?): “In general, interventions that target control surfaces earlier in the AI R&D process (e.g. interventions on access to chips) tend to have broader impacts, a higher likelihood of lowering risks, a higher likelihood of harming beneficial progress, and less capacity to leverage information generated in the R&D process. This makes them much less likely to be targeted at very specific harms.”
- P8 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “The chip declaration also involves keeping extremely close tabs on all new compute production, and any chips above certain performance metrics of AIrelevance need to either be directed to known locations to be included under the verification measures. While lower powered consumer compute production can likely remain unrestricted.”
- P9 (AI-2040.pdf, p. 8): “The initial chip declaration would only involve companies whose purchases exceed 10k H100e (which costs ~$100M). Within a year, every company owning above 0.001% of the world’s compute (~2,800 H100e, costing ~$18M at the time) has its holdings accounted for.”
- P10 (Building the Pause button.pdf, p. 19): “However, AI chips pose unique challenges: millions are produced annually, they are easily portable, and they power a wide range of civilian and commercial uses.”
- P11 (MIRI agreement.pdf, p. 8): “This means that each year, the threshold size of AI chip clusters that must be monitored to maintain the same level of verification of final AI capabilities would also decrease by 3×. If such trends are not interrupted, widespread consumer computers would eventually become dangerous, and it would be insufficient to monitor data center AI chip use.”
- P12 (Website text.md, Chip production ledger): “Since AI chips are easy to distinguish from other chips, other industries are hardly affected. However, the ledger misses who rents chips through the cloud, as well as gains from better algorithms or training methods.”

Filed under Verifiability and enforceability:

- P13 (2402.08797v1.pdf, p. 40): “Policymakers could require chip producers, sellers, and resellers to report transfers of AI chips. These transfers could be registered in a ledger, which could then be audited to detect and assign liability for diversion (Fist and Grunewald 2023; Shavit 2023).”
- P14 (2402.08797v1.pdf, p. 41): “One might still worry that unscrupulous fabs might not properly register all of their output. While in practice it seems unlikely that fabs would underreport their output to manufacture “ghost chips,” there are mechanisms to detect such underreporting.”
- P15 (Hardwired Pause.pdf, p. 8): “Because AI chips are expensive capital goods that generate a variety of documentary evidence, we assess that it would be possible for a well-conducted census to locate the vast majority of pre-pause chips in agreement states.”
- P16 (Hardwired Pause.pdf, p. 78): “Many of the records needed for a successful census are internal to governments. If either state refused to cooperate with the census, it is unlikely the other could force it to make any meaningful attempt to locate pre-pause hardware, much less to register it with the regime.”
- P17 (Hardwired Pause.pdf, p. 84): “Table 5.1 illustrates the calculation, giving conservative estimates of 12k total H100e in the U.S. and 11k H100e in China.”
- P18 (Hardwired Pause.pdf, p. 114): “In this case, China might conceal an amount roughly equal to its pre-pause diverted stock; in the U.S., it would likely be more difficult to conceal a large stock owing to the relatively greater difficulty of keeping secrets.”
- P19 (Hardwired Pause.pdf, p. 50): “State requisition and concealment of pre-pause chips would be visible primarily as gaps in the census. If significant residual uncertainty remained about the pre-pause dark compute in a state, parties could arrive at a negotiated estimate based in part on compiling and reconciling the above data, which would factor into the state’s covert evasion and overt breakout ledgers.”
- P20 (MIRI agreement.pdf, p. 28): “One significant challenge is providing justified confidence that one Party is not doing a secret AI project with non-declared AI chips. Chip centralization provides some assurance, but it may not be sufficient if some country could purposefully undermine its own domestic centralization efforts.”
- P21 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “Each side’s best guess is now that the other could have hidden at most around 1.5M H100e from the declaration (with the 80% CI reaching about 4M), which is about 4% of the leading AI company’s R&D compute and about 0.5% of total world compute.”
- P22 (AI-2040.pdf, p. 42): “Epoch estimates that roughly a third of Chinese total compute is acquired via smuggling. Smuggled chips make future agreements based on compute governance more difficult to enforce because it is hard for either the US or the Chinese government to trace smuggled chips.”
- P23 (Building the Pause button.pdf, p. 17): “Governments could use registry data to deny licenses to exporters with suspicious reporting patterns, investigate diversion risks from downstream clients, and coordinate trade restrictions against violators.”
- P24 (Building the Pause button.pdf, p. 19): “Without routine and credible verification, chain-of-custody systems risk becoming symbolic rather than operational.”

Filed under Regulatory burden:

- P25 (Building the Pause button.pdf, p. 17): “This registry would be maintained by an international technical oversight body, which could operate similarly to the Nuclear Suppliers Group or Wassenaar Arrangement, providing shared visibility and signaling potential risks to national regulators.”
- P26 (Building the Pause button.pdf, p. 17): “Verification would involve regular and surprise audits of chip production and distribution records. Inspectors, who would be appointed by an international oversight body or national regulators, would cross-check registry entries with fab output logs and facility-level records, customs and shipping documents, and purchase and deployment data from major cloud or compute users.”
- P27 (Building the Pause button.pdf, p. 19): “However, AI chips pose unique challenges: millions are produced annually, they are easily portable, and they power a wide range of civilian and commercial uses. As such, this mechanism must be automated, scalable, and globally coordinated to be effective.”
- P28 (Building the Pause button.pdf, p. 19): “To account for global scalability, particularly in countries with limited regulatory capacity, international funding or technical support may be needed to build out verification infrastructure.”
- P29 (Hardwired Pause.pdf, p. 61): “For example, treaty authorities will require sufficient human resources, data processing and analysis, and accounting procedures to manage the compute ledger with fairness, accessibility, and transparency.”
- P30 (Hardwired Pause.pdf, p. 61): “Additionally, we predict the need for a substantial international inspection process to verify a number of the treaty’s provisions. How that inspection cadre is recruited, trained, deployed, and retained implies a potentially large standing unit of inspectors, support personnel, and associated technical verification equipment or procedures.”
- P31 (Hardwired Pause.pdf, p. 49): “A census could require declaration of accelerators by current hardware owners and compile information from a variety of sources on the location of each chip, including sales records, tax records of hardware purchasers, inventory records of data center operators, power bills, and chip rental records.”
- P32 (Hardwired Pause.pdf, p. 81): “Most units remain with their first owner; over 95% of the world stock by computing power is less than three years old (Epoch AI 2026c,d), shorter than enterprise chips are usually deployed (see Footnote 68), and demand for compute has been quite high for their entire lifespan. As a result, their chains of custody over their entire lifespans would be relatively simple for the census to track through sales records, with multiple data sources giving additional entry points to discover those for which a sale was for some reason not recorded.”
- P33 (Hardwired Pause.pdf, p. 82): “It would almost certainly be within the collective fiscal capacity of states parties to buy back all existing accelerators even at several times their purchase price.”
- P34 (MIRI agreement.pdf, p. 26): “Within 120 days of the Agreement entering into force, Parties submit to the CTB a register of their CCCs. The register must include the location, type, quantity, serial or other unique identifiers where available, and associated interconnects of all AI chips in the CCCs. Each Party provides the CTB with an updated and accurate register no later than every 90 days.”
- P35 (2402.08797v1.pdf, p. 40): “Semiconductor fabs, assembly and test firms, and end users (especially cloud providers) could track these chips to ensure a chain of custody and a secure supply chain without diversion or smuggling. A physical unique identifier could be added to each AI chip during production.”
- P36 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “Invest in compute accounting and tracking (e.g., carried out by intelligence agencies) to know how much AI relevant compute exists in the world, and which entities are in possession of it.”

Filed under Robustness and flexibility:

- P37 (MIRI agreement.pdf, p. 8): “First, the fast grind of algorithmic progress: historical trends in AI algorithmic progress indicate that the number of operations used to train an AI to a given capability level drops by 3× each year [50]. This means that each year, the threshold size of AI chip clusters that must be monitored to maintain the same level of verification of final AI capabilities would also decrease by 3×. If such trends are not interrupted, widespread consumer computers would eventually become dangerous, and it would be insufficient to monitor data center AI chip use.”
- P38 (MIRI agreement.pdf, p. 28): “Despite potential enforcement challenges, it is possible that this definition would need to be revised and the threshold brought lower (e.g., 8 H100-equivalents). In our agreement, the CTB would be tasked with assessing this definition and changing it as needed.”
- P39 (MIRI agreement.pdf, p. 28): “Consolidating AI chips gets harder as the allowable quantity shrinks. Finding data centers with 100,000 chips is easy; finding those with 10,000 is likely also relatively easy; with 1,000 it’s unclear; and below 100, it may start to become quite difficult.”
- P40 (MIRI agreement.pdf, p. 9): “Simply monitoring newly produced chips is insufficient for our goals due to the existing chip stock. One might argue that new chips will comprise a much larger fraction of the world’s computing power than existing chips. However, risk derives from the absolute number of unmonitored chips, not just their proportion in the total chip stock.”
- P41 (Hardwired Pause.pdf, p. 7): “For a frontier pause to last for a decade or more, it would need to be robust against the possibility of erosion via gains in training efficiency: advances in algorithms and data that have made each unit of computing capacity grow more effective at AI training over time. If these advances continue, they will make it possible to train more capable models with today’s level of training capacity.”
- P42 (Hardwired Pause.pdf, p. 121): “If they could not do better than our nondeniable concealment scenario, for example, the covert evasion ledger could survive roughly six-fold training efficiency gains before China’s covert capacity exceeded the fleet threshold. Achieving the low-cooperation scenario would be sufficient to get both states through the first order of magnitude of training efficiency gains, and achieving the high-cooperation scenario would be sufficient to achieve two orders of magnitude at a 25% allowance.”
- P43 (Hardwired Pause.pdf, p. 122): “Missing lithography machines, supported by a complete indigenous covert supply chain, could significantly undermine the regime over a period of years by creating a continuous inflow of dark compute into one state.”
- P44 (2402.08797v1.pdf, p. 67): “Restricting Chinese access to AI chips creates even stronger economic incentives to build a supply chain free of U.S. involvement. Though this would be incredibly challenging, over time, this could potentially create a wholly separate supply chain, reducing strategic interdependence and the ability to govern AI using compute—often referred to as “decoupling.””
- P45 (2402.08797v1.pdf, p. 77): “Given ongoing algorithmic and hardware progress, an AI capability that is initially only available to a small number of well-resourced developers will slowly diffuse to increasingly compute-limited actors over time (Pilz, Heim, and N. Brown 2023). This makes it challenging to construct enduring compute-based policy.”
- P46 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “This bound should also tighten as the deal goes on, as detection efforts accumulate and more compute is brought under verification.”
- P47 (Hardwired Pause.pdf, p. 81): “Most units remain with their first owner; over 95% of the world stock by computing power is less than three years old (Epoch AI 2026c,d), shorter than enterprise chips are usually deployed (see Footnote 68), and demand for compute has been quite high for their entire lifespan. As a result, their chains of custody over their entire lifespans would be relatively simple for the census to track through sales records, with multiple data sources giving additional entry points to discover those for which a sale was for some reason not recorded.”
- P48 (MIRI agreement.pdf, p. 31): “Chip sales are likely to have a relatively short-term effect on AI development capacity, as the lifecycle of AI chips is typically only a few years.”

Filed under Invasiveness for labs:

- P49 (Website text.md, Chip production ledger): “AI labs: The ledger shows chip counts and sites, not models, data or workloads.”
- P50 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “Notably, our recommendation for this early chip tracking doesn’t prioritize knowing where this compute is, or what it is being used for.”
- P51 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “Every major datacenter owner and companies with a major role in the supply chain publicly declare their records about purchases and sales, and allow auditors and inspectors into each other’s countries and companies to verify the records and count of final chips.”
- P52 (MIRI agreement.pdf, p. 26): “Parties provide the CTB with advance notice of any planned transfer of AI chips, whether domestic or international, no less than 14 days before the planned transfer. The CTB must approve any transfer before it proceeds. Inspectors are afforded the opportunity to observe the transfer.”
- P53 (MIRI agreement.pdf, p. 25): “Parties to the Agreement monitor the domestic consolidation process, coordinated by the CTB, including through on-site inspections, document and inventory verification, accompaniment of domestic authorities during transfers and inspection, and information sharing with Parties under Article X. The CTB may require chain-of-custody records for transfers.”
- P54 (Hardwired Pause.pdf, p. 50): “Licensed hardware systems would come equipped with (or, in the case of pre-pause hardware, be retrofitted for) on-chip location attestation (e.g., latencybased location; Brass and Aarne 2024) to ensure that they remained at their registered location and visible to treaty authorities. Transfer of ownership, location, or jurisdiction would require re-registration.”
- P55 (Hardwired Pause.pdf, p. 50): “A state’s willingness to furnish data on request, to permit inspector visits to commercial data centers, and generally to assure other parties of its accounting transparency would likely be a factor in the negotiated estimate.”
- P56 (Building the Pause button.pdf, p. 19): “Facilities hosting high-risk chips (such as AI labs or large datacenters) would undergo routine audits by certified third parties. These audits could review compute utilization logs, chip usage declarations, facility access records, physical security measures (e.g., tamper-proof enclosures, access control systems), and cybersecurity protections (e.g., firmware integrity checks, network segmentation).”
- P57 (Building the Pause button.pdf, p. 19): “Facilities might also be subject to surprise inspections to check for hidden or diverted chips.”
- P58 (2402.08797v1.pdf, p. 68): “In particular, as we have discussed, AI-relevant chips are a small and distinct subset of all computer chips. The large-scale computational resources needed for frontier AI systems are both unattainable for virtually all but the wealthiest consumers and reasonably easy to distinguish from other computations with minimally intrusive inspections.”
- P59 (Pacing The Frontier: An Agenda.webarchive, 5.5.2 Political norms and culture): “With greater visibility on frontier labs’ compute usage will come opportunities for espionage. Actors who are not meant to have access to the records of frontier labs’ training runs may attempt to gain access and steal trade secrets via this mechanism.”
- P60 (CNAS-Report-Tech-Secure-Chips-Jan-24-finalb.pdf, p. 12): “These technical features ideally would be supported by robust supply chain tracking and “Know Your Customer” policies for AI chip exports/sales, which would allow the controller to know which chips are being used by which actors.”

For each criterion:

1. Choose the level whose wording the passages support best. Choose by the wording of the level, not by how good the mechanism seems overall.
2. Name the passages you relied on, by identifier.
3. Give one sentence of justification that a reader can check against those passages.
4. If the passages do not allow a choice between levels, do not guess: answer with no level, and say in a sentence what is missing.
5. For "Verifiability and enforceability", name the failure scenario you scored.

Return only this, as JSON:

{"mechanism": "ledger", "run": RUN_NUMBER, "model": "<the exact model name you are running as, if you know it, otherwise \"unknown\">", "scores": {
  "<criterion id>": {"level": 3, "passages": ["P1", "P4"], "justification": "...", "scenario": "..."}
}}

Use "level": null when you cannot score a criterion. Leave out "scenario" except for verifiability. The five criterion ids are: targeting, verifiability-and-enforceability, regulatory-burden, robustness-and-flexibility, invasiveness-for-labs.
