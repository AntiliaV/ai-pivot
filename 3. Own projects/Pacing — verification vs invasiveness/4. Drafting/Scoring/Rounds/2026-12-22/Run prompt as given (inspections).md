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

The mechanism: Physical chip inspection.

The passages (each has an identifier, the criterion it was filed under, and its source; some are marked as also about another mechanism):

Filed under Targeting:

- P1 (Website text.md, Under ideal conditions, how does this contribute to pacing?) [also about: Chip production ledger]: “On its own, inspection does little to slow AI development, as it verifies hardware rather than what the hardware is used for; its main value lies in making the ledger credible.”
- P2 (Website text.md, Under ideal conditions, how does this contribute to pacing?) [also about: Interconnect bandwidth cap]: “Inspectors can check physical limits on training, such as how chips are cabled together, or devices that let a data centre run models but not train them.”
- P3 (Website text.md, Under ideal conditions, how does this contribute to pacing?): “Importantly, inspections do not stop chips from being used, and monitored data centres can keep serving AI models.”
- P4 (2402.08797v1.pdf, p. 68): “The large-scale computational resources needed for frontier AI systems are both unattainable for virtually all but the wealthiest consumers and reasonably easy to distinguish from other computations with minimally intrusive inspections.”
- P5 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 143): “Even if physical inspections are permitted, they will end up focusing on whether there are AI chips present and what those AI chips are doing (as this is what’s relevant to the AI-related international agreement).”
- P6 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 143): “Unfortunately, this might include data centers that are highly sensitive (e.g., running the government’s classified networks), so it may be politically difficult to have physical inspections. As mentioned, there are hundreds or thousands of such data centers, so inspecting them all is difficult.”
- P7 (CSET-Tracking-AI-Chips.pdf, p. 45): “They are also intrusive and disruptive as they require temporarily deactivating and removing chips from server racks to attest their authenticity.”
- P8 (MIRI agreement.pdf, p. 54): “AI companies aware of the impending agreement can preemptively implement security measures, allowing inspectors to verify rather than install monitoring systems. These efforts can help ensure minimal disruption to everyday use of AI systems.”
- P9 (MIRI agreement.pdf, p. 6): “The coalition works to develop tamper-resistant on-chip mechanisms for such purposes, as finer-grained control permits greater use of AI chips for safe applications, with fewer inspections.”
- P10 (Hardwired Pause.pdf, p. 141): “On the other hand, a hardwired pause would involve imposing new constraints on liberties that individuals and businesses currently enjoy, such as the liberty to buy an unrestricted number of accelerator GPUs, to train AI models of unlimited size, or to operate chip fabs and data centers without being subject to inspections.”

Filed under Verifiability and enforceability:

- P11 (Website text.md, Introduction): “An inspection shows which chips were present, absent or altered at one moment, but says nothing about what the chips computed before or after the visit, nor about sites nobody declared.”
- P12 (Website text.md, Failure scenarios): “States refuse foreign inspectors at strategic or military sites, or delay access to run down the clock. Without a response agreed in advance, inspection rights fail precisely where suspicion is highest.”
- P13 (CSET-Tracking-AI-Chips.pdf, p. 40): “This case illustrates why physical inspections of packaging or serial numbers are insufficient as a verification mechanism. The smugglers successfully deceived auditors who conducted on-site inspections with relatively unsophisticated measures such as transferring labels and serial numbers to dummy servers and repackaging them in authentic boxes.”
- P14 (CSET-Tracking-AI-Chips.pdf, p. 15): “Proper physical inspections are more accurate, and potentially more secure, than PLV. Detecting diversion with physical inspections has greater value than detecting the same diversion with PLV because physical inspections provide more detailed information and are more likely to directly prove that diversion has occurred.”
- P15 (CSET-Tracking-AI-Chips.pdf, p. 85): “IAPS estimates that physical checks would cost about $2.5 million per million chips per year to detect 95% of chip diversion within 6 months. We estimate that at least 3 million controlled data center chips would be subject to location verification.”
- P16 (CNAS-Report-Tech-Secure-Chips-Jan-24-finalb.pdf, p. 32): “While inspecting all chips presumably would involve unacceptable overhead, inspections of a small number of random and/or risk-based inspections should be sufficient to achieve statistical confidence that large-scale tampering of chips is not occurring.”
- P17 (Hardwired Pause.pdf, p. 78): “Conservatively, if treaty authorities sampled and inspected 2400 chips in each production line per year, then even if there were only a one in four chance of their inspection recognizing a chip as an illicit chip, a diversion of 1% of production in that line would be recognized within six months with 95% probability.”
- P18 (AI-2040.pdf, p. 45): “The CCP agrees to Plan A: Chinese compute vendors declare their sales, and China allows in-person inspections from US auditors into their datacenters and semiconductor supply chain. The PRC does not declare its hidden stockpile of $8B smuggled chips.”
- P19 (Verification Plan - AI 2040 Plan A.pdf, p. 1): “Within a week of starting Plan A negotiations, the US and China have carried out a compute declaration and supply chain record audit, allowing each other to send a few hundred people into each other’s countries to inspect and audit records. This lets them reduce their already relatively small uncertainties over each other’s compute. Each side’s best guess is now that the other could have hidden at most around 1.5M H100e from the declaration (with the 80% CI reaching about 4M), which is about 4% of the leading AI company’s R&D compute and about 0.5% of total world compute.”
- P20 (MIRI agreement.pdf, p. 52): “Many of the other verification methods can identify sites that may potentially house AI chips. Inspections can then be used to confirm or disprove these suspicions. This will be a necessary part of both domestic and international verification efforts.”
- P21 (MIRI agreement.pdf, p. 40): “Access to a suspected site must be granted by the nation in which the site is present within 24 hours of the Executive Council calling for a challenge inspection. During this time, the site may be surveilled, and any people or vehicles leaving the site may be inspected by officials from a Party.”
- P22 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 15): “If there is a worry that routine physical inspections would not be frequent enough to detect chips being moved and used, it may be necessary for reported data centers to have security to prevent chip theft and undergo continuous monitoring—security cameras watching chips and perimeter controls—in order to prevent chip smuggling.”

Filed under Regulatory burden:

- P23 (Website text.md, Regulatory burden): “Inspection requires an inspectorate of trained, security-vetted staff, with rights of access and agreed rules for warrants, disputes and inspections of suspected hidden sites.”
- P24 (Website text.md, Regulatory burden): “While periodic visits to declared sites represent a moderate effort, continuous monitoring (cameras, seals, sensors) and short-notice inspections of suspected sites would require a standing international body, comparable to nuclear safeguards. Automated location checks on chips could lighten this load, with inspectors sent only to investigate alerts.”
- P25 (Website text.md, Under ideal conditions, how does this contribute to pacing?): “Additionally, costs grow with the number of sites, at roughly \$9–49 per chip inspected plus \$2,600–6,000 per visit to a cluster (CSET estimate), so that in practice inspections focus on large facilities and chip factories, chosen according to risk.”
- P26 (CSET-Tracking-AI-Chips.pdf, p. 45): “While reliable, physical checks are resource-intensive because they require many auditors counting large quantities of chips across geographically dispersed data centers.”
- P27 (CSET-Tracking-AI-Chips.pdf, p. 15): “However, while physical inspections can be repeatable (multiple times a year), they cannot be conducted at the same rate as PLV without incurring significant additional costs from auditor salaries and travel expenditures. Poor repeatability and high cost-per-chip are the greatest limitations of physical inspections.”
- P28 (CNAS-Report-Tech-Secure-Chips-Jan-24-finalb.pdf, p. 32): “Such a program could be implemented at a fairly low cost compared to the existing budget of the Bureau of Industry and Security, but likely would require additional funding beyond the Bureau’s current budget to scale to global stocks of tens of millions of controlled AI chips.”
- P29 (Hardwired Pause.pdf, p. 61): “Additionally, we predict the need for a substantial international inspection process to verify a number of the treaty’s provisions. How that inspection cadre is recruited, trained, deployed, and retained implies a potentially large standing unit of inspectors, support personnel, and associated technical verification equipment or procedures.”
- P30 (MIRI agreement.pdf, p. 40): “The challenge inspection will be conducted by a team of inspectors who are approved by both the Party being inspected and the Party that requested the inspection. The CTB is responsible for working with Parties to maintain lists of approved inspectors for this purpose.”
- P31 (Building the Pause button.pdf, p. 17) [also about: Chip production ledger]: “Verification would involve regular and surprise audits of chip production and distribution records. Inspectors, who would be appointed by an international oversight body or national regulators, would cross-check registry entries with fab output logs and facility-level records, customs and shipping documents, and purchase and deployment data from major cloud or compute users.”
- P32 (Verification Plan - AI 2040 Plan A.pdf, p. 1) [also about: Chip production ledger]: “Every major datacenter owner and companies with a major role in the supply chain publicly declare their records about purchases and sales, and allow auditors and inspectors into each other’s countries and companies to verify the records and count of final chips.”
- P33 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 131) [also about: Interconnect bandwidth cap]: “There are some costs in hiring physical inspectors. Poorly set limits could make inference less efficient. Additional physical security could be expensive, depending on the necessary level.”
- P34 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 143): “As mentioned, there are hundreds or thousands of such data centers, so inspecting them all is difficult.”

Filed under Robustness and flexibility:

- P35 (Website text.md, Failure scenarios): “Methods, frequency and scope are easy to adjust, and visits can stop at once when no longer needed. However, access can be withdrawn overnight in a crisis, and restarting inspections after a breakdown is harder than continuing them.”
- P36 (Website text.md, Introduction): “While the methods work today, the obstacle is negotiating access to private and state facilities.”
- P37 (MIRI agreement.pdf, p. 40): “Challenge inspections may be conducted in a given Party’s territory at most 20 times per year, and this limit can be changed by consensus of the Executive Council.”
- P38 (MIRI agreement.pdf, p. 31): “The methods used for verification will be determined and updated by the CTB, in accordance with the process described in Article III.”
- P39 (AI-2040.pdf, p. 66): “So as the war begins, datacenters start going dark to the world–inspectors turned away, monitoring devices unplugged. Now the only people who know what’s happening on them are their owners.”
- P40 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 25): “The quantity and types of chips in a data center can be confirmed with physical inspections and continuous monitoring. These exclusions face one core issue: progress in the field of distributed training may make even small AI compute clusters useful for large training runs when combined together, complicating compute-based verification.”
- P41 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 15) [also about: Chip production ledger]: “The first has the major downside of being politically difficult due to the access requirements for international inspectors or continuous monitoring. However, it is technically feasible today, whereas the second approach will likely not be feasible for at least two years.”
- P42 (CSET-Tracking-AI-Chips.pdf, p. 2): “PLV, relative to physical inspections, is more cost-effective and scales better in the long term as more chips are deployed.”
- P43 (Hardwired Pause.pdf, p. 44): “Because issuance of licenses would depend on satisfying these inequalities, states desiring more licenses would have an incentive to keep their ledgers clean, for example by limiting the rate at which dark compute accumulates in their state, or by agreeing to allow more inspector access to assure other states that a given compute source could contribute very little to covert evasion.”
- P44 (CNAS-Report-Tech-Secure-Chips-Jan-24-finalb.pdf, p. 5): “For subsequent generations of AI chips, hardware security features could be further hardened, working toward full “tamper-proofing” to make physical inspections less necessary.”

Filed under Invasiveness for labs:

- P45 (Website text.md, Failure scenarios): “Inspectors see layouts, security arrangements and customers, so that each side fears what the other's inspectors learn.”
- P46 (Website text.md, Failure scenarios): “Surprise visits, seals and cameras narrow the gap, but require more access.”
- P47 (Website text.md, Expected behaviours (why), AI labs): “At home, if inspectors only count chips.”
- P48 (CSET-Tracking-AI-Chips.pdf, p. 10): “Moreover, physical inspections can be relatively intrusive depending on the number of chips inspected, as proper inspections require deactivating the chips, removing them from server racks, verifying their unique identifiers (e.g., serial numbers), and attesting their authenticity.”
- P49 (CSET-Tracking-AI-Chips.pdf, p. 10): “Less-intrusive physical inspections—for example, only examining the server’s packaging or unpacking the server but not opening the device to view the individual chips—can allow bad actors to trick auditors and are therefore less reliable.”
- P50 (2402.08797v1.pdf, p. 78): “On-site inspections intended to verify the number of chips an actor has access to might inadvertently reveal other sensitive information, and monitoring computational workloads is likely unacceptably intrusive in the international context with current techniques.”
- P51 (MIRI agreement.pdf, p. 6): “Initially inspectors are given ongoing physical access to chips, as is likely needed for robust chip-use verification [1, 55].”
- P52 (MIRI agreement.pdf, p. 32): “More sensitive facilities might have more technical/automated verification methods, less extensive physical access for foreign inspectors, and enhanced security protocols for inspector access.”
- P53 (MIRI agreement.pdf, p. 31): “In cases where the CTB assesses that current verification methods cannot provide sufficient assurance that the AI hardware is not being used for prohibited activities, AI hardware must be powered off, and its non-operation continually verified by in-person inspectors or other CTB-approved verification mechanisms.”
- P54 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 4): “Physical inspections could be implemented immediately but require physical access to data centers, i.e., international inspectors visiting data centers, counting existing chips, and setting up security cameras, with the primary goal of ensuring declared chips do not leave their data centers.”
- P55 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 54): “Verification mechanisms that make use of physical inspections, or compute tracking in general, may be much more difficult if AI data centers are part of military installations, as there is an increased risk of sensitive information leaking.”
- P56 (AI-2040.pdf, p. 81): “Unfortunately the Chinese insist on being able to verify compliance themselves, but allowing Chinese inspectors and monitoring devices into US datacenters is a nonstarter.”

For each criterion:

1. Choose the level whose wording the passages support best. Choose by the wording of the level, not by how good the mechanism seems overall.
2. Name the passages you relied on, by identifier.
3. Give one sentence of justification that a reader can check against those passages.
4. If the passages do not allow a choice between levels, do not guess: answer with no level, and say in a sentence what is missing.
5. For "Verifiability and enforceability", name the failure scenario you scored.
6. Score this mechanism alone. Where a passage is marked as also about another mechanism, do not count what that other mechanism does, asks of anyone or costs.

Return only this, as JSON, and make sure it is valid JSON (no comma before a closing brace):

{"mechanism": "inspections", "run": RUN_NUMBER, "model": "<the exact model name you are running as, if you know it, otherwise \"unknown\">", "scores": {
  "<criterion id>": {"level": 3, "passages": ["P1", "P4"], "justification": "...", "scenario": "..."}
}}

Use "level": null when you cannot score a criterion. Leave out "scenario" except for verifiability. The five criterion ids are: targeting, verifiability-and-enforceability, regulatory-burden, robustness-and-flexibility, invasiveness-for-labs.
