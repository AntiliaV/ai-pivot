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

The mechanism: Interconnect bandwidth cap.

The passages (each has an identifier, the criterion it was filed under, and its source; some are marked as also about another mechanism):

Filed under Targeting:

- P1 (Website text.md, Under ideal conditions, how does this contribute to pacing?): “The cap is well targeted, sparing most existing AI services, although very large models split across servers, as well as some scientific computing, also need fast links.”
- P2 (Website text.md, Introduction): “A bandwidth cap exploits this gap by limiting how fast chips can communicate, so that large-scale training becomes impractically slow while existing AI services keep running.”
- P3 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Therefore, each inference node can be isolated or limited from other inference nodes so that it can still conduct inference without being able to efficiently conduct training.”
- P4 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Text summarization, text-to-image, and text-to-video all remain below 1 MB/s. Image generation produces the highest sustained traffic (~700 KB/s during generation bursts) but still stays roughly an order of magnitude below training levels.”
- P5 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 2): “But production inference could look different at frontier labs and could have a larger traffic footprint.”
- P6 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “For example, a significant amount of chip use is experimentation (Denain and Wu 2025), not final training runs, and this chip use may involve workloads that look different to production training or production inference.”
- P7 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 2): “As with any alert, the stricter the bandwidth threshold used, the more robust this mechanism is, but if it's too low we run the risk of false positives.”
- P8 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 27): “For example, they may not be robust to shifts in AI development practices, and the relevant limits could be strict enough that they impose costs on permitted AI activity (e.g., only permitting text inference but not inference with bandwidth-heavy modalities such as images or videos).”
- P9 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 131): “Interconnect limits may prohibit the use of models that generate images, audio, or videos, if these require large outputs (above the thresholds).”
- P10 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 132): “However, it may be necessary to block the generation of images and other high-bandwidth-requiring content, which would be costly; this may be an acceptable cost given the high-stakes nature of the situation.”
- P11 (MIRI agreement.pdf, p. 33): “For example, using the algorithms of 2025, AI training requires much higher bandwidth compared to AI inference. Thus, if the chips are connected using low-bandwidth networking cables, they are effectively limited such that they can engage in inference but not training.”
- P12 (Verification Plan - AI 2040 Plan A.pdf, p. 1, footnote 4): “This might allow a lot of inference to continue (less costly), but also might not slow down AI development robustly (inference is used as rollouts for data to be used in federated learning training run elsewhere).”

Filed under Verifiability and enforceability:

- P13 (Website text.md, Under ideal conditions, how does this contribute to pacing?): “Additionally, it only reaches sites where it is installed, so that other mechanisms must find undeclared sites.”
- P14 (Website text.md, Failure scenarios): “Training traffic runs over unmonitored network cards, shared storage or other side channels, or is disguised as loading a model onto chips, which legitimately requires high bandwidth.”
- P15 (Website text.md, Failure scenarios): “Software-only versions can be faked by the operator, who controls the reporting software. The 2026 prototype also sampled traffic only every 15 seconds, leaving room for bursts in between.”
- P16 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “In our software-only implementation, this mechanism runs the prover’s software on the prover’s hardware, giving the prover control over the entire measurement and reporting pipeline.”
- P17 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Even with DiLoCo syncing every 500 steps, the regular spikes of hundreds of MB/s are vastly distinguishable from inference traffic operating at roughly 10 KB/s as shown above. Consequently, our alerting rule configured to flag durable bursts over a low threshold (e.g. 1 MB/s) easily catches the optimized distributed training approach.”
- P18 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 2): “This is also a security issue, since an adversary could set up their violating workflow to run in between the sampling window, and never trigger the alert this way (until the 2GB per 1 hour limit is hit, in which case cumulative bytes alert fires).”
- P19 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “If we were to go beyond alerting, and set a hard limit on internode bandwidth, 1MB/s limit prevents violating training runs to complete in a reasonable time.”
- P20 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 130): “Verification with physical inspections and security cameras appears straightforward. It may be less straightforward to deal with the various security issues with such an approach—namely that pods must only be able to communicate via the throttled channel, and there are no secret communication devices present.”
- P21 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 30): “Fortunately, negative claims may not have this issue: if a pod of chips has interconnect limits placed on them, it is infeasible for them to be acting as part of a larger, parallel training run, regardless of the efficiency or completeness of declared workloads.”
- P22 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 31): “Interconnect bandwidth requirements appear promising for permitting AI inference while blocking large AI training runs, they seem less spoofable than other high-level chip measures, and they could likely be implemented with existing technology, but this approach has numerous drawbacks.”
- P23 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 120): “This can be physically verified without access to details about what the chips are doing (e.g., with security cameras and special networking equipment). While this approach does not make large training impossible, it can make the time cost sufficiently burdensome to act as a strong deterrent.”
- P24 (Building the Pause button.pdf, p. 13): “For example, a training run could be split into many smaller sub-tasks that individually obey cluster limits but collectively perform a thresholdexceeding computation. Without mechanisms to link and audit compute usage across time or across disconnected clusters, such circumvention may be difficult to detect.”

Filed under Regulatory burden:

- P25 (Website text.md, Regulatory burden): “Regulators must audit facilities: checking network maps and cabling, approving changes to network layout and procedures for loading models, and inspecting sites at random, including the supply of networking hardware.”
- P26 (Website text.md, Regulatory burden): “While the cap itself is cheap to install, checking that every link is covered requires staff who understand data-centre networks. Caps built into chips would add standards and certification.”
- P27 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Simple software monitors and limiters can be deployed with small investment from the engineering team (on a scale of a couple person weeks). Monitor and limiters are designed to be easily retrofittable with minimal assumptions on underlying hardware and software ecosystems, so can be deployed without modifying core code.”
- P28 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Organizations can initially implement this mechanism as a voluntary measure, and then later regulation could require it, and enforcement could be verified by external parties.”
- P29 (Building the Pause button.pdf, p. 12): “To implement this from a governance perspective, international or national regulators would need to mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware. Chip manufacturers would then be required to produce hardware that enforces these limits, either intrinsically (through chip design) or extrinsically (through facility-level infrastructure constraints). Data centers would need to be brought into compliance through certification and oversight schemes.”
- P30 (Building the Pause button.pdf, p. 12): “These methods are relatively fast to deploy and do not require new hardware, but depend on facility-level integrity and ongoing oversight.”
- P31 (Building the Pause button.pdf, p. 13): “Verification would require ensuring that physical and logical interconnect limits are actually enforced. This could involve active monitoring, such as in-person audits, surveillance cameras, and cable inspections, tamper-resistant enclosures, to prevent reconfiguration of chip clusters after inspection, and intrinsic telemetry or receipts, showing interconnect topology and chip communication logs.”
- P32 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 121): “This mechanism requires physical verification, e.g., regular random physical inspections and security cameras in data centers to detect any modifications to interconnect, and monitoring of the supply chain for interconnect equipment (to ensure the approved low-interconnect cables have not been tampered with to make them too performant).”
- P33 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 131): “There are some costs in hiring physical inspectors. Poorly set limits could make inference less efficient. Additional physical security could be expensive, depending on the necessary level.”
- P34 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 130): “This would require downgrading existing interconnect between pods and likely creating new hardware that can modulate interconnect in a verifiable way (merely plugging/unplugging cables would work but may not be a desirable long-term solution).”
- P35 (MIRI agreement.pdf, p. 54): “Practical preparation includes establishing facilities to receive relocated chips, installing required security infrastructure (tamper-proof cameras, bandwidth limiters), and training personnel for the consolidation process.”
- P36 (Hardwired Pause.pdf, p. 51): “All encrypted traffic from outside the data center would pass through an internationally-operated router machine to small, physically isolated clusters within the data center and connected only to the router.”

Filed under Robustness and flexibility:

- P37 (Website text.md, Failure scenarios): “New methods synchronise rarely and could make a fixed cap obsolete; they also make training easier to spread across many small sites, which are harder to monitor.”
- P38 (Website text.md, Failure scenarios): “Lifting the cap is as easy as reconnecting cables, which also means that training capacity returns at once. A fixed cap must therefore be revised as training methods change.”
- P39 (Building the Pause button.pdf, p. 13): “This undermines the core premise that limiting interconnect bandwidth will significantly delay or degrade frontier model training (Clark, 2025). As distributed training becomes more efficient, the effectiveness of fixed-set mechanisms may rapidly diminish.”
- P40 (Building the Pause button.pdf, p. 13): “While fixed-set mechanisms may offer some near-term benefits, their long-term utility is increasingly questionable due to rapid progress in distributed training methods and the difficulty of reliably detecting task fragmentation. As such, they should be pursued only in combination with other mechanisms that directly track or limit total compute usage over time.”
- P41 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 123): “One potential benefit of this interconnect-restriction approach is that it’s flexible: physically verifiable interconnect limits can be changed relatively easily (rather than manufactured-in limits), so it may not be a major issue that the pod-size limits for training and inference will be very different.”
- P42 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 123): “Flexibility is also convenient if there are changes to the safety landscape and it becomes possible to safely conduct large training runs; it is easy to do this by switching networking equipment. The flexibility also gives treaty signatories an easy out if they choose to leave the treaty and its requirements.”
- P43 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 123): “However, the flexible nature of this mechanism is also a limitation: it would be very easy to break such a treaty agreement if, for instance, there is a domestic change in priorities (e.g., the U.S. pulling out of the JCPOA). If we need mechanisms that are likely to last decades, interconnect bandwidth restrictions would need to be more permanent than just being based on networking equipment.”
- P44 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 130): “We think it is unlikely that improvements here will be sufficient to close the gradient—token gap, so interconnect limits could still be useful. However, this means that the particular interconnect limits used may need to change with time.”
- P45 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 131): “Restricting large AI training runs by using interconnect limits would also be vulnerable to substantial algorithmic progress as the compute requirements for some dangerous level of training may drop over time. Interconnect limits may also lose efficacy if there are certain substantial shifts in training methods or the AI development paradigm.”
- P46 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 131): “The specific implementation details of interconnect limits would have to change in response to changes in AI development practices, and some such changes might render interconnect limits ineffective (e.g., if the between-pod interconnect requirements for training drop below those for inference).”
- P47 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Current distributed training methods are still differentiated from inference, but further advances in distributed training may enable training below the limits.”
- P48 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “The interconnect differences between training and inference are primarily true for full weight pre-training. By contrast, reinforcement learning (RL) involves performing a large amount of inference paired with a small amount of traditional “training”. Another method that deviates from this norm is LoRA, training a small fraction of weights and thus involving less inter-node traffic.”

Filed under Invasiveness for labs:

- P49 (Website text.md, Under ideal conditions, how does this contribute to pacing?): “Notably, it reveals almost nothing to regulators, who see traffic volumes rather than models, code or data.”
- P50 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Network traffic reports of bandwidth size and flows do not disclose PII or sensitive company data. Depending on who the information is accessible to, it could leak some information about the AI models running, but this risk could be mitigated easily.”
- P51 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Interconnect limits analyze only metadata about communication—specifically, the amount and rate of communication—whereas network taps typically collect and analyze the actual content of communication.”
- P52 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Prover installs the verifier-provided monitoring agent on their infrastructure to export inter-node communication metrics.”
- P53 (De-risking Interconnect Limits for AI Verification | MIRI TGT.pdf, p. 1): “Minimal: Trust-based attestation — the prover asserts compliance without independent verification.”
- P54 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 5): “This is likely implementable with minor modifications to existing technology, physical access and monitoring of compute, but without any code access; this approach is discussed in the appendix.”
- P55 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 121): “This equipment’s presence and switch state can be verified through occasional physical inspections and security cameras. This is a convenient verification mechanism because the regulator does not need to access the most sensitive information: the algorithms, weights, and data being used.”
- P56 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 121): “This mechanism requires physical verification, e.g., regular random physical inspections and security cameras in data centers to detect any modifications to interconnect, and monitoring of the supply chain for interconnect equipment (to ensure the approved low-interconnect cables have not been tampered with to make them too performant).”
- P57 (Scher & Thiergart 2024 — Mechanisms to verify international agreements about AI development.pdf, p. 120): “It is distinct because it can be retrofitted to chips already in use via networking equipment, but it requires physical access to data centers for verification.”
- P58 (Building the Pause button.pdf, p. 13): “Verification would require ensuring that physical and logical interconnect limits are actually enforced. This could involve active monitoring, such as in-person audits, surveillance cameras, and cable inspections, tamper-resistant enclosures, to prevent reconfiguration of chip clusters after inspection, and intrinsic telemetry or receipts, showing interconnect topology and chip communication logs.”
- P59 (MIRI agreement.pdf, p. 32): “Restrictions on the bandwidth and latency between different chips, or between chips and their data center network, in order to distinguish permitted inference from prohibited training.”
- P60 (Hardwired Pause.pdf, p. 51): “All encrypted traffic from outside the data center would pass through an internationally-operated router machine to small, physically isolated clusters within the data center and connected only to the router.”

For each criterion:

1. Choose the level whose wording the passages support best. Choose by the wording of the level, not by how good the mechanism seems overall.
2. Name the passages you relied on, by identifier.
3. Give one sentence of justification that a reader can check against those passages.
4. If the passages do not allow a choice between levels, do not guess: answer with no level, and say in a sentence what is missing.
5. For "Verifiability and enforceability", name the failure scenario you scored.
6. Score this mechanism alone. Where a passage is marked as also about another mechanism, do not count what that other mechanism does, asks of anyone or costs.

Return only this, as JSON, and make sure it is valid JSON (no comma before a closing brace):

{"mechanism": "bandwidth", "run": RUN_NUMBER, "model": "<the exact model name you are running as, if you know it, otherwise \"unknown\">", "scores": {
  "<criterion id>": {"level": 3, "passages": ["P1", "P4"], "justification": "...", "scenario": "..."}
}}

Use "level": null when you cannot score a criterion. Leave out "scenario" except for verifiability. The five criterion ids are: targeting, verifiability-and-enforceability, regulatory-burden, robustness-and-flexibility, invasiveness-for-labs.
