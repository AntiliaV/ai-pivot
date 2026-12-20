# MIRI agreement: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 89 of 89 passages found word for word in the source.
- run-2.json: 75 of 75 passages found word for word in the source.
- run-3.json: 76 of 76 passages found word for word in the source.

## To look at first

- Training pause: found by 2 of 3 runs
- Training pause: found by 2 of 3 runs, not on the site for this proposal
- Chip production cap: found by 3 of 3 runs, not on the site for this proposal

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 3 of 3 runs | 3 of 3 runs | main limit |
| Training pause | 2 of 3 runs | 0 of 3 runs | no |
| Approved training | 3 of 3 runs | 3 of 3 runs | main limit |
| Release gating | 0 of 3 runs | 0 of 3 runs | no |
| Limits on AI improving AI | 0 of 3 runs | 0 of 3 runs | no |
| Chip production cap | 3 of 3 runs | 0 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O2. [main] Each Party bans, does not conduct and does not permit within its jurisdiction any training run above the Strict Threshold of 10^24 FLOP. (p. 23)
- run-1: O3. [main] Each Party bans post-training runs (including of models trained before the agreement) above the Strict Post-training Threshold of 10^23 FLOP. (p. 20)
- run-2: O1. [main] Each Party bans training runs above the Strict Threshold of 10^24 FLOP, and neither conducts them nor permits any entity in its jurisdiction to conduct them. (p. 23)
- run-2: O2. [main] Each Party bans post-training runs (including of models trained before the agreement) above the Strict Post-training Threshold of 10^23 FLOP. (p. 20)
- run-3: O1. [main] Each Party bans and does not conduct or permit any training run above the Strict Threshold of 10^24 FLOP; smaller training continues on the same chips. (p. 23)
- run-3: O2. [main] Each Party bans and does not conduct or permit any post-training run (for example of models trained before the agreement) above the Strict Post-training Threshold of 10^23 FLOP. (p. 20)

### Training pause

- run-1: O15. [secondary] Where the CTB judges that verification cannot give sufficient assurance, AI hardware must be powered off and its non-operation continually verified. (p. 31)
- run-1: O7. [secondary] The CTB can order a pause of a training run or class of training runs when monitoring indicates worrisome AI capabilities or behaviours, until it deems it safe to proceed. (p. 23) Filed under Approved training, with this rule as the second fit.
- run-2: O20. [secondary] Where the CTB judges that verification cannot give enough assurance, AI hardware must be powered off and kept off under continuous verification. (p. 31)
- run-3: O5. [secondary] If monitoring shows worrisome AI capabilities or behaviours, the CTB can order a training run or class of training runs paused until it deems it safe to proceed. (p. 23) Filed under Approved training, with this rule as the second fit.

### Approved training

- run-1: O4. [main] Training runs between the Monitored Threshold of 10^22 FLOP and the Strict Threshold of 10^24 FLOP need explicit written approval from U.S. and PRC inspectors physically present at the training facility, who may withhold approval or require modifications. (p. 23)
- run-1: O6. [secondary] Training runs above the Monitored Threshold of 10^22 FLOP may only use AI methods and techniques on the CTB's AI Technique Whitelist. (p. 24)
- run-1: O7. [secondary] The CTB can order a pause of a training run or class of training runs when monitoring indicates worrisome AI capabilities or behaviours, until it deems it safe to proceed. (p. 23) Also fits: Training pause.
- run-2: O4. [main] Training runs between the Monitored Threshold (10^22 FLOP) and the Strict Threshold (10^24 FLOP) may start only with written approval from U.S. and PRC inspectors physically present at the training facility, who may withhold approval or require modifications. (p. 23)
- run-2: O5. [secondary] Training runs above the Monitored Threshold may use only AI techniques on the AI Technique Whitelist maintained by the CTB. (p. 24)
- run-2: O6. [secondary] Parties provide model checkpoints to the CTB on request and pause a monitored training run, or class of runs, when the CTB orders it because monitoring shows worrisome capabilities or behaviours. (p. 23)
- run-3: O3. [main] Each Party reports every training run above the Monitored Threshold of 10^22 FLOP (and below the Strict Threshold) to the CTB before it starts, with all training code, all training data and a FLOP estimate, and the run may start only with written approval from U.S. and PRC inspectors physically present at the facility. (p. 23)
- run-3: O4. [secondary] Training runs above the Monitored Threshold of 10^22 FLOP may use only the AI methods and techniques on the CTB's AI Technique Whitelist. (p. 24)
- run-3: O5. [secondary] If monitoring shows worrisome AI capabilities or behaviours, the CTB can order a training run or class of training runs paused until it deems it safe to proceed. (p. 23) Also fits: Training pause.

### Limits on AI improving AI

- run-1: O21. Each Party does not conduct, and prohibits and prevents in its jurisdiction, prohibited research: research that would materially advance toward ASI or undermine verification, such as improved general-purpose training methods, distributed training to evade monitoring or thresholds, advances in AI chip fabrication, and more efficient AI chip designs. (p. 34) Filed under none, with this rule as the second fit.
- run-3: O20. Each Party does not conduct, and prohibits and prevents within its jurisdiction, research classified as prohibited: research that would materially advance toward ASI or undermine verification, including better general-purpose training methods, distributed training to evade monitoring or thresholds, advances in AI chip fabrication and more performant or efficient AI chip design. (p. 34) Filed under none, with this rule as the second fit.

### Chip production cap

- run-1: O18. [secondary] The Executive Council may impose limits on total annual production of AI chips, allowing replacement of aging chips and modest expansion but preventing stockpiling. (p. 30)
- run-2: O15. [secondary] AI chip production is halted at facilities where tracking and monitoring is not feasible or not implemented, until the CTB declares acceptable measures are in place. (p. 29)
- run-2: O16. [secondary] The Executive Council may impose limits on total annual production of AI chips to prevent stockpiling that would shorten breakout time. (p. 30)
- run-3: O19. [secondary] The Executive Council may impose limits on total annual production of AI chips to prevent stockpiling that would shorten breakout time. (p. 30)

## Obligations filed under no pacing rule

- run-1: O1. Each Party does not develop or deploy ASI, prohibits and prevents its development within its jurisdiction, and does not engage in or permit activities that materially advance toward ASI. (p. 18) Limit on pace that fits none of the rules: a general ban on developing ASI, made concrete by the later articles. Suggested rule: Ban on ASI development.
- run-1: O5. Each Party reports to the CTB, before it starts, any training run above the Monitored Threshold of 10^22 FLOP by the Party or any entity in its jurisdiction, including all training code, all training data and an estimate of total FLOP, and gives CTB staff supervised access to the data. (p. 23) Makes the limit checkable: a duty to report training runs before they start.
- run-1: O8. A Party that discovers a training run above the thresholds must report it to the CTB and halt it if ongoing; it may resume only with CTB approval. (p. 23) Enforces the training thresholds: a duty to report and halt violations.
- run-1: O9. Each Party ensures that all covered chip clusters (sets of AI chips above 16 H100-equivalents) in its jurisdiction are located, inventoried and consolidated within 120 days into facilities declared to the CTB and subject to monitoring, further consolidating if the CTB requests. (p. 25) Makes the training limits checkable by gathering chips where their use can be monitored.
- run-1: O10. Parties submit to the CTB within 120 days a register of their covered chip clusters (location, type, quantity, serial numbers, interconnects) and update it at least every 90 days. (p. 26) A register that makes the limits checkable.
- run-1: O11. AI chips outside covered clusters (below 16 H100-equivalents) must not be aggregated or networked into a cluster, rotated to defeat monitoring or used for prohibited training, and Parties make reasonable efforts to monitor chip sales and aggregation. (p. 25) Makes the limits checkable by preventing unmonitored clusters.
- run-1: O12. Parties give the CTB at least 14 days' notice of any planned domestic or international transfer of AI chips, which needs CTB approval and may be observed by inspectors. (p. 26) A control on transfers that keeps chips under monitoring.
- run-1: O13. Broken, surplus or decommissioned AI chips are treated as functional until their destruction is certified, and are destroyed only under oversight with CTB-approved methods. (p. 26) Keeps the chip register complete, making the limits checkable.
- run-1: O14. Parties accept continuous on-site verification of chip usage at declared covered chip clusters, by methods the CTB sets (inspectors, tamper-proof cameras, power/thermal/network measurements, on-chip mechanisms, workload declarations and reruns). (p. 31) Makes the training limits checkable: monitoring of chip use.
- run-1: O16. The CTB may restrict how chips operate (inter-chip bandwidth and latency, FLOP/s or memory bandwidth, numerical precision) so that permitted inference can be told apart from prohibited training. (p. 31) Makes the training limits checkable by shaping chip operation.
- run-1: O17. AI chip production facilities and key inputs are monitored so that all new AI chips are tracked until installed in declared clusters, and production halts at facilities where tracking and monitoring are not feasible or implemented. (p. 29) Makes the limits checkable: tracks new chips; the halt applies only to unmonitored facilities.
- run-1: O19. No Party sells or transfers AI chips or AI chip manufacturing equipment except as authorised and tracked by the CTB; transfers of manufacturing equipment need Executive Council consensus, and transfers to non-Parties are presumed denied. (p. 29) A control on transfers.
- run-1: O20. No Party sells or transfers non-AI advanced computer chips (28 nm or more advanced) or their manufacturing equipment to non-Parties except as authorised and tracked by the CTB. (p. 29) A control on transfers.
- run-1: O21. Each Party does not conduct, and prohibits and prevents in its jurisdiction, prohibited research: research that would materially advance toward ASI or undermine verification, such as improved general-purpose training methods, distributed training to evade monitoring or thresholds, advances in AI chip fabrication, and more efficient AI chip designs. (p. 34) Limit on pace that fits none of the rules: a direct ban on algorithmic and chip research by people, not on using AI for research. Suggested rule: Research restrictions.
- run-1: O22. Each Party monitors controlled research in its jurisdiction and makes it available to the CTB's Research Controls division for review. (p. 34) Makes the research restriction checkable: monitoring and disclosure of controlled research.
- run-1: O23. Parties must not assist, encourage or share prohibited research, including by funding, hosting, teaching, publishing or providing controlled tools or chips. (p. 34) Limit on pace that fits none of the rules: extends the research ban to spreading and supporting research. Suggested rule: Research restrictions.
- run-1: O24. Each Party creates or empowers a domestic agency that keeps contact with researchers in adjacent areas, imposes deterrent penalties for restricted research (enacting laws as needed), and runs secure reporting of inadvertent discoveries. (p. 36) Makes the research restriction enforceable.
- run-1: O25. Parties support research-ban verification: interviews of researchers by the U.S. and China, monitoring of researchers' employment, and embedded U.S. and Chinese auditors in selected high-risk organisations. (p. 36) Makes the research restriction checkable.
- run-1: O26. Each Party uses its National Technical Means of verification, does not interfere with other Parties' NTM, and does not use deliberate concealment to impede verification. (p. 39) Makes the limits checkable through national intelligence.
- run-1: O27. Parties protect whistleblowers who report violations, prohibit retaliation, void contracts that limit disclosures, maintain reporting channels and offer asylum. (p. 39) Makes the limits checkable through whistleblowing.
- run-1: O28. A Party must grant access to a suspected site within 24 hours of the Executive Council calling for a challenge inspection, up to 20 inspections per year in its territory. (p. 40) Makes the limits checkable.
- run-1: O29. Parties accept necessary and proportionate Protective Actions (from sanctions to cyber or military action disabling AI hardware) against actors developing ASI, and do not treat measured Protective Actions as provocative or retaliate. (p. 43) Makes the limits enforceable.
- run-1: O30. For AI models from declared training or post-training within the limits, the CTB may require evaluations and tests, run at CTB facilities or monitored clusters, to inform whether thresholds need revision. (p. 45) Not a limit itself: evaluations that inform where the limits are set.
- run-1: O31. All entities must report chip clusters above the 16 H100-equivalent threshold to domestic authorities. (p. 51) A duty to report that makes the limits checkable.
- run-1: O32. A firmware update requirement mandates location tracking for any AI chips receiving performance or security patches. (p. 55) Makes the limits checkable by tracking chip locations.
- run-2: O3. Each Party reports any training run above the Monitored Threshold of 10^22 FLOP to the CTB before it starts, including all training code, all training data and an estimate of total FLOP. (p. 23) A duty to report that makes the approval regime and thresholds checkable.
- run-2: O7. A Party that discovers a training run above the thresholds reports it to the CTB and halts it; it may resume only with CTB approval. (p. 23) A duty to report and halt that enforces the training thresholds.
- run-2: O8. Each Party ensures that all covered chip clusters (more than 16 H100-equivalents) in its jurisdiction are located, inventoried and consolidated within 120 days into facilities declared to the CTB, where they are monitored, and consolidates further if the CTB requests. (p. 25) Consolidation and declaration make the training limits checkable; they do not themselves limit pace.
- run-2: O9. Each Party submits to the CTB within 120 days a register of its covered chip clusters (location, type, quantity, serial numbers where available, interconnects) and updates it at least every 90 days. (p. 26) A register that makes the limits checkable.
- run-2: O10. Parties give the CTB at least 14 days' notice of any planned domestic or international transfer of AI chips, and the CTB must approve it before it proceeds. (p. 26) A control on transfers.
- run-2: O11. Broken or decommissioned AI chips are treated as functional until their destruction is certified, and destruction is carried out only under oversight with CTB-approved methods. (p. 26) Keeps the chip register complete; not itself a limit on pace.
- run-2: O12. Parties make reasonable efforts to monitor the sale and aggregation of AI chips below the covered-cluster size, which must not be aggregated, networked or rotated to evade monitoring. (p. 25) Monitoring that keeps the consolidation regime checkable.
- run-2: O13. A firmware update requirement mandates location tracking for any chips receiving performance or security patches. (p. 55) A tracking measure that supports verification.
- run-2: O14. AI chip production facilities and key inputs are monitored, coordinated by the CTB, so that every newly produced AI chip is tracked from fabrication until installed in a declared covered cluster. (p. 29) Production monitoring makes the chip limits checkable; it does not cap output.
- run-2: O17. No Party sells or transfers AI chips or AI chip manufacturing equipment except as authorized and tracked by the CTB; transfers to non-Parties are presumed denied, and only Parties may own or operate such chips and manufacturing capabilities. (p. 29) A control on transfers.
- run-2: O18. No Party sells or transfers non-AI advanced computer chips (28 nm or more advanced) or their manufacturing equipment to non-Parties except as authorized and tracked by the CTB. (p. 29) A control on transfers.
- run-2: O19. Parties accept continuous on-site verification of total chip usage at declared covered clusters, by methods set by the CTB. (p. 31) Chip-use verification makes the training limits checkable.
- run-2: O21. The CTB may impose restrictions on how chips operate (inter-chip bandwidth and latency, FLOP/s or memory bandwidth, numerical precision) so that permitted inference can be told apart from prohibited training. (p. 31) Operating restrictions imposed to make chip-use verification possible.
- run-2: O22. Each Party does not conduct, and prohibits and prevents within its jurisdiction, prohibited research that would materially advance toward ASI, such as improvements to general-purpose training methods that greatly raise capabilities or cut the compute needed, and distributed training methods that evade monitoring or the thresholds. (p. 34) A limit on pace through algorithmic research by people, which fits none of the rules. Suggested rule: Algorithmic research restrictions.
- run-2: O23. Research into advances in fabricating AI-relevant chips or chip components, and into designing more performant or efficient AI chips, is restricted. (p. 34) A limit on hardware progress that fits none of the rules. Suggested rule: Hardware research restrictions.
- run-2: O24. Each Party monitors controlled research in its jurisdiction and makes it available to the CTB's Research Controls division for review. (p. 34) Monitoring that makes the research restrictions checkable.
- run-2: O25. Parties must not assist, encourage or share prohibited research, including by funding, hosting, teaching, publishing or providing controlled tools or chips. (p. 34) A control on spreading prohibited research that enforces the research ban.
- run-2: O26. Each Party creates or empowers a domestic agency that keeps in contact with researchers near restricted areas, imposes deterrent penalties for restricted research (enacting laws as needed), and runs secure reporting of inadvertent discoveries. (p. 36) Domestic enforcement of the research restrictions.
- run-2: O27. Each Party does not interfere with other Parties' National Technical Means of verification and does not use deliberate concealment that impedes them. (p. 39) Supports verification by national technical means.
- run-2: O28. Parties prohibit and prevent retaliation against whistleblowers who report violations, void contractual terms limiting such disclosures, and offer them asylum. (p. 39) Whistleblower protection makes violations detectable.
- run-2: O29. A Party grants access to a suspected site within 24 hours of the Executive Council calling for a challenge inspection, up to 20 inspections per Party per year. (p. 40) An inspection right that makes the limits checkable.
- run-2: O30. Models from declared training or post-training must undergo evaluations and tests the CTB requires, to inform whether thresholds need revising. (p. 45) Evaluations inform threshold setting; they do not gate release.
- run-2: O31. Parties do not treat measured Protective Actions (from sanctions up to cyber or military action against AI hardware) taken by another Party to stop ASI development as provocative, and do not retaliate against them. (p. 44) An enforcement mechanism for the agreement's limits.
- run-2: O32. Each Party does not develop or deploy ASI, prohibits and prevents its development within its jurisdiction, and does not engage in or permit activities that materially advance toward ASI. (p. 18) An umbrella limit on pace made concrete by the specific limits; it fits none of the rules by itself. Suggested rule: General ban on advancing toward ASI.
- run-3: O6. A Party that discovers a training run above the thresholds must report it to the CTB and halt it; it may resume only with CTB approval. (p. 23) duty to report and halt that enforces the training thresholds
- run-3: O7. Within 120 days each Party locates, inventories and consolidates all covered chip clusters (more than 16 H100-equivalents) into facilities declared to the CTB, where the chips are subject to monitoring, and does not disaggregate or conceal chips to evade this. (p. 25) consolidation makes the training limits checkable
- run-3: O8. Declared facilities must be accessible to physical inspection, and Parties must not spread AI chips over so many locations that monitoring is infeasible, consolidating further if the CTB asks. (p. 25) supports monitoring of chips
- run-3: O9. Chips outside covered clusters (under 16 H100-equivalents) must not be aggregated, networked or rotated to defeat monitoring, and Parties make reasonable efforts to monitor the sale and aggregation of AI chips to detect new covered clusters. (p. 25) keeps chips within reach of monitoring
- run-3: O10. Within 120 days Parties submit to the CTB a register of their covered chip clusters (location, type, quantity, serial numbers, interconnects), updated at least every 90 days. (p. 26) a register
- run-3: O11. Parties give the CTB at least 14 days' notice of any planned domestic or international transfer of AI chips, which needs CTB approval and may be observed by inspectors. (p. 26) a control on transfers
- run-3: O12. Broken, surplus or decommissioned AI chips are treated as functional until their destruction is certified under CTB-approved oversight, and salvage or resale of their components is prohibited unless the CTB authorises it. (p. 26) keeps chip accounting complete
- run-3: O13. Parties accept continuous on-site verification of chip usage at declared covered chip clusters, by methods the CTB sets (inspectors, tamper-proof cameras, power/thermal/network measurements, on-chip mechanisms including remote deactivation, workload declarations and reruns). (p. 31) verification duty that makes the training limits checkable
- run-3: O14. Where the CTB judges that verification cannot give sufficient assurance, AI hardware must be powered off and its non-operation continually verified. (p. 31) a fallback that makes the training limits enforceable where they cannot be verified
- run-3: O15. The CTB may restrict how chips operate (inter-chip bandwidth and latency, FLOP/s or memory bandwidth, numerical precision) to distinguish permitted inference from prohibited training. (p. 31) restrictions imposed to make verification possible
- run-3: O16. All AI chip production facilities and key inputs are monitored so that new AI chips are tracked until installed in declared clusters, and production halts at any facility where tracking and monitoring is not in place. (p. 29) tracking of production that keeps new chips under monitoring
- run-3: O17. No Party sells or transfers AI chips or chip manufacturing equipment except as authorised and tracked by the CTB; transfers of manufacturing equipment need Executive Council consensus, and transfers to non-Parties are presumed denied. (p. 29) a control on transfers
- run-3: O18. No Party sells or transfers non-AI advanced computer chips (28 nm or better) or their manufacturing equipment to non-Parties except as authorised and tracked by the CTB. (p. 29) a control on transfers
- run-3: O20. Each Party does not conduct, and prohibits and prevents within its jurisdiction, research classified as prohibited: research that would materially advance toward ASI or undermine verification, including better general-purpose training methods, distributed training to evade monitoring or thresholds, advances in AI chip fabrication and more performant or efficient AI chip design. (p. 34) a limit on pace that fits none of the rules: it restricts algorithmic and chip research directly, not AI's use in research Suggested rule: Research restrictions.
- run-3: O21. Each Party monitors any research classified as controlled within its jurisdiction and makes it available to the CTB's Research Controls division for review. (p. 34) a monitoring and reporting duty
- run-3: O22. Parties must not assist, encourage or share prohibited research, including by funding, hosting, teaching, publishing or providing controlled tools or chips. (p. 34) a limit on pace that fits none of the rules (extends the research ban across jurisdictions) Suggested rule: Research restrictions.
- run-3: O23. Each Party creates or empowers a domestic agency that keeps relationships with researchers near restricted areas, imposes deterrent penalties for restricted research (enacting laws as needed), and runs secure reporting and containment of inadvertent discoveries. (p. 36) enforcement machinery for the research restrictions
- run-3: O24. Parties, in particular the U.S. and China, assist research-verification mechanisms such as researcher interviews, monitoring of researchers' employment and embedded auditors in high-risk organisations. (p. 37) a verification duty
- run-3: O25. Each Party does not interfere with other Parties' National Technical Means of verification and does not use deliberate concealment that impedes them. (p. 39) supports verification
- run-3: O26. Parties protect whistleblowers who report violations: they prohibit retaliation, void contrary contracts, keep identities confidential, run reporting channels and offer asylum. (p. 39) supports detection of violations
- run-3: O27. A Party must grant access to a suspected site within 24 hours of the Executive Council calling a challenge inspection (at most 20 per Party per year). (p. 40) a verification duty
- run-3: O28. The U.S. and PRC each run an independent verification effort, and the CTB passes them all information it receives or generates without filtering. (p. 40) verification arrangement
- run-3: O29. A Party raised with a compliance concern must acknowledge it within 36 hours and clarify within 5 days, and the Executive Council may require additional monitoring or restrictions, relinquishment of AI hardware or sanctions after a violation. (p. 42) enforcement
- run-3: O30. Parties do not treat measured Protective Actions (from sanctions to cyber or military action disabling AI hardware) taken by another Party against ASI development as provocative and do not retaliate. (p. 44) enforcement
- run-3: O31. Each Party does not develop or seek to develop ASI, prohibits it within its jurisdiction, and does not engage in or permit activities that materially advance toward ASI; only Parties may own or operate AI chips and manufacturing capabilities, non-Parties being denied access. (p. 18) an umbrella commitment implemented through the specific limits and controls above, not a separate limit
- run-3: O32. All entities must report clusters above the covered-cluster threshold to domestic authorities, and a firmware update requirement mandates location tracking for chips receiving performance or security patches. (p. 55) a duty to report and a tracking measure

## The verification the proposal names

### run-1

- Each Party does not develop or deploy ASI, prohibits and prevents its development within its jurisdiction, and does not engage in or permit activities that materially advance toward ASI. → ?
- Each Party bans, does not conduct and does not permit within its jurisdiction any training run above the Strict Threshold of 10^24 FLOP. → continuous on-site verification of chip use at declared covered chip clusters
- Each Party bans post-training runs (including of models trained before the agreement) above the Strict Post-training Threshold of 10^23 FLOP. → continuous on-site verification of chip use at declared covered chip clusters
- Training runs between the Monitored Threshold of 10^22 FLOP and the Strict Threshold of 10^24 FLOP need explicit written approval from U.S. and PRC inspectors physically present at the training facility, who may withhold approval or require modifications. → inspectors physically present at the training facility; CTB monitoring and provision of model checkpoints on request
- Each Party reports to the CTB, before it starts, any training run above the Monitored Threshold of 10^22 FLOP by the Party or any entity in its jurisdiction, including all training code, all training data and an estimate of total FLOP, and gives CTB staff supervised access to the data. → CTB review of the data and code on-site or through secure mechanisms; failure to give access is grounds for denial
- Training runs above the Monitored Threshold of 10^22 FLOP may only use AI methods and techniques on the CTB's AI Technique Whitelist. → inspectors verify that the training code uses only whitelisted techniques
- The CTB can order a pause of a training run or class of training runs when monitoring indicates worrisome AI capabilities or behaviours, until it deems it safe to proceed. → CTB monitoring of the training run
- A Party that discovers a training run above the thresholds must report it to the CTB and halt it if ongoing; it may resume only with CTB approval. → ?
- Each Party ensures that all covered chip clusters (sets of AI chips above 16 H100-equivalents) in its jurisdiction are located, inventoried and consolidated within 120 days into facilities declared to the CTB and subject to monitoring, further consolidating if the CTB requests. → on-site inspections, document and inventory verification, accompaniment of transfers, chain-of-custody records and challenge inspections
- Parties submit to the CTB within 120 days a register of their covered chip clusters (location, type, quantity, serial numbers, interconnects) and update it at least every 90 days. → ?
- AI chips outside covered clusters (below 16 H100-equivalents) must not be aggregated or networked into a cluster, rotated to defeat monitoring or used for prohibited training, and Parties make reasonable efforts to monitor chip sales and aggregation. → Party monitoring of chip sales and aggregation
- Parties give the CTB at least 14 days' notice of any planned domestic or international transfer of AI chips, which needs CTB approval and may be observed by inspectors. → inspectors may observe the transfer; CTB verifies emergency transfers
- Broken, surplus or decommissioned AI chips are treated as functional until their destruction is certified, and are destroyed only under oversight with CTB-approved methods. → oversight of destruction and a destruction certificate submitted to the CTB
- Parties accept continuous on-site verification of chip usage at declared covered chip clusters, by methods the CTB sets (inspectors, tamper-proof cameras, power/thermal/network measurements, on-chip mechanisms, workload declarations and reruns). → in-person inspectors, tamper-proof cameras, off-chip and on-chip mechanisms, workload declarations and reruns
- Where the CTB judges that verification cannot give sufficient assurance, AI hardware must be powered off and its non-operation continually verified. → continual verification of non-operation by in-person inspectors or other CTB-approved mechanisms
- The CTB may restrict how chips operate (inter-chip bandwidth and latency, FLOP/s or memory bandwidth, numerical precision) so that permitted inference can be told apart from prohibited training. → ?
- AI chip production facilities and key inputs are monitored so that all new AI chips are tracked until installed in declared clusters, and production halts at facilities where tracking and monitoring are not feasible or implemented. → CTB-coordinated monitoring of production, sale, transfer and installation, starting with fabrication
- The Executive Council may impose limits on total annual production of AI chips, allowing replacement of aging chips and modest expansion but preventing stockpiling. → CTB-coordinated monitoring of AI chip production facilities
- No Party sells or transfers AI chips or AI chip manufacturing equipment except as authorised and tracked by the CTB; transfers of manufacturing equipment need Executive Council consensus, and transfers to non-Parties are presumed denied. → CTB tracking of sales and transfers
- No Party sells or transfers non-AI advanced computer chips (28 nm or more advanced) or their manufacturing equipment to non-Parties except as authorised and tracked by the CTB. → CTB tracking of transfers
- Each Party does not conduct, and prohibits and prevents in its jurisdiction, prohibited research: research that would materially advance toward ASI or undermine verification, such as improved general-purpose training methods, distributed training to evade monitoring or thresholds, advances in AI chip fabrication, and more efficient AI chip designs. → interviews of researchers, monitoring of researchers' employment, embedded auditors, and inspectors checking that monitored training uses only approved methods
- Each Party monitors controlled research in its jurisdiction and makes it available to the CTB's Research Controls division for review. → review by the Research Controls division
- Parties must not assist, encourage or share prohibited research, including by funding, hosting, teaching, publishing or providing controlled tools or chips. → ?
- Each Party creates or empowers a domestic agency that keeps contact with researchers in adjacent areas, imposes deterrent penalties for restricted research (enacting laws as needed), and runs secure reporting of inadvertent discoveries. → ?
- Parties support research-ban verification: interviews of researchers by the U.S. and China, monitoring of researchers' employment, and embedded U.S. and Chinese auditors in selected high-risk organisations. → interviews, employment monitoring and embedded auditors
- Each Party uses its National Technical Means of verification, does not interfere with other Parties' NTM, and does not use deliberate concealment to impede verification. → ?
- Parties protect whistleblowers who report violations, prohibit retaliation, void contracts that limit disclosures, maintain reporting channels and offer asylum. → ?
- A Party must grant access to a suspected site within 24 hours of the Executive Council calling for a challenge inspection, up to 20 inspections per year in its territory. → challenge inspections by approved inspectors
- Parties accept necessary and proportionate Protective Actions (from sanctions to cyber or military action disabling AI hardware) against actors developing ASI, and do not treat measured Protective Actions as provocative or retaliate. → ?
- For AI models from declared training or post-training within the limits, the CTB may require evaluations and tests, run at CTB facilities or monitored clusters, to inform whether thresholds need revision. → evaluations by CTB officials at CTB facilities or monitored CCCs
- All entities must report chip clusters above the 16 H100-equivalent threshold to domestic authorities. → supply chain tracking of sales records to check that reporting is complete
- A firmware update requirement mandates location tracking for any AI chips receiving performance or security patches. → ?

### run-2

- Each Party bans training runs above the Strict Threshold of 10^24 FLOP, and neither conducts them nor permits any entity in its jurisdiction to conduct them. → chip tracking and continuous chip-use verification at declared clusters
- Each Party bans post-training runs (including of models trained before the agreement) above the Strict Post-training Threshold of 10^23 FLOP. → continuous chip-use verification at declared clusters
- Each Party reports any training run above the Monitored Threshold of 10^22 FLOP to the CTB before it starts, including all training code, all training data and an estimate of total FLOP. → supervised CTB access to data and code, on-site or through approved secure mechanisms
- Training runs between the Monitored Threshold (10^22 FLOP) and the Strict Threshold (10^24 FLOP) may start only with written approval from U.S. and PRC inspectors physically present at the training facility, who may withhold approval or require modifications. → U.S. and PRC inspectors physically present at the training facility
- Training runs above the Monitored Threshold may use only AI techniques on the AI Technique Whitelist maintained by the CTB. → inspectors check the training code against the Whitelist
- Parties provide model checkpoints to the CTB on request and pause a monitored training run, or class of runs, when the CTB orders it because monitoring shows worrisome capabilities or behaviours. → CTB monitoring of the training run, including checkpoints
- A Party that discovers a training run above the thresholds reports it to the CTB and halts it; it may resume only with CTB approval. → ?
- Each Party ensures that all covered chip clusters (more than 16 H100-equivalents) in its jurisdiction are located, inventoried and consolidated within 120 days into facilities declared to the CTB, where they are monitored, and consolidates further if the CTB requests. → on-site inspections, document and inventory verification, accompaniment of transfers, chain-of-custody records and challenge inspections
- Each Party submits to the CTB within 120 days a register of its covered chip clusters (location, type, quantity, serial numbers where available, interconnects) and updates it at least every 90 days. → supply chain tracking against declared clusters
- Parties give the CTB at least 14 days' notice of any planned domestic or international transfer of AI chips, and the CTB must approve it before it proceeds. → inspectors may observe the transfer
- Broken or decommissioned AI chips are treated as functional until their destruction is certified, and destruction is carried out only under oversight with CTB-approved methods. → oversight of destruction and a destruction certificate submitted to the CTB
- Parties make reasonable efforts to monitor the sale and aggregation of AI chips below the covered-cluster size, which must not be aggregated, networked or rotated to evade monitoring. → ?
- A firmware update requirement mandates location tracking for any chips receiving performance or security patches. → ?
- AI chip production facilities and key inputs are monitored, coordinated by the CTB, so that every newly produced AI chip is tracked from fabrication until installed in a declared covered cluster. → monitoring of production, sale, transfer and installation, starting with fabrication
- AI chip production is halted at facilities where tracking and monitoring is not feasible or not implemented, until the CTB declares acceptable measures are in place. → ?
- The Executive Council may impose limits on total annual production of AI chips to prevent stockpiling that would shorten breakout time. → ?
- No Party sells or transfers AI chips or AI chip manufacturing equipment except as authorized and tracked by the CTB; transfers to non-Parties are presumed denied, and only Parties may own or operate such chips and manufacturing capabilities. → CTB tracking of sales and transfers
- No Party sells or transfers non-AI advanced computer chips (28 nm or more advanced) or their manufacturing equipment to non-Parties except as authorized and tracked by the CTB. → CTB tracking of the transfers
- Parties accept continuous on-site verification of total chip usage at declared covered clusters, by methods set by the CTB. → inspectors, tamper-proof cameras, power/thermal/network measurements, on-chip mechanisms, workload declarations and reruns
- Where the CTB judges that verification cannot give enough assurance, AI hardware must be powered off and kept off under continuous verification. → in-person inspectors or other CTB-approved mechanisms verify non-operation
- The CTB may impose restrictions on how chips operate (inter-chip bandwidth and latency, FLOP/s or memory bandwidth, numerical precision) so that permitted inference can be told apart from prohibited training. → ?
- Each Party does not conduct, and prohibits and prevents within its jurisdiction, prohibited research that would materially advance toward ASI, such as improvements to general-purpose training methods that greatly raise capabilities or cut the compute needed, and distributed training methods that evade monitoring or the thresholds. → interviews of researchers, monitoring of researchers' employment and embedded auditors, plus intelligence gathering and whistleblowers
- Research into advances in fabricating AI-relevant chips or chip components, and into designing more performant or efficient AI chips, is restricted. → verification mechanisms for research bans developed by the Research Controls division
- Each Party monitors controlled research in its jurisdiction and makes it available to the CTB's Research Controls division for review. → review by the Research Controls division
- Parties must not assist, encourage or share prohibited research, including by funding, hosting, teaching, publishing or providing controlled tools or chips. → ?
- Each Party creates or empowers a domestic agency that keeps in contact with researchers near restricted areas, imposes deterrent penalties for restricted research (enacting laws as needed), and runs secure reporting of inadvertent discoveries. → ?
- Each Party does not interfere with other Parties' National Technical Means of verification and does not use deliberate concealment that impedes them. → ?
- Parties prohibit and prevent retaliation against whistleblowers who report violations, void contractual terms limiting such disclosures, and offer them asylum. → ?
- A Party grants access to a suspected site within 24 hours of the Executive Council calling for a challenge inspection, up to 20 inspections per Party per year. → surveillance of the site and inspection of people and vehicles leaving it while access is pending
- Models from declared training or post-training must undergo evaluations and tests the CTB requires, to inform whether thresholds need revising. → evaluations conducted by CTB officials at CTB facilities or monitored clusters
- Parties do not treat measured Protective Actions (from sanctions up to cyber or military action against AI hardware) taken by another Party to stop ASI development as provocative, and do not retaliate against them. → ?
- Each Party does not develop or deploy ASI, prohibits and prevents its development within its jurisdiction, and does not engage in or permit activities that materially advance toward ASI. → the agreement's verification arrangements as a whole

### run-3

- Each Party bans and does not conduct or permit any training run above the Strict Threshold of 10^24 FLOP; smaller training continues on the same chips. → continuous on-site chip-use verification at declared covered chip clusters (inspectors, cameras, power/thermal/network measurements, on-chip mechanisms, workload declarations and reruns)
- Each Party bans and does not conduct or permit any post-training run (for example of models trained before the agreement) above the Strict Post-training Threshold of 10^23 FLOP. → continuous on-site chip-use verification at declared covered chip clusters
- Each Party reports every training run above the Monitored Threshold of 10^22 FLOP (and below the Strict Threshold) to the CTB before it starts, with all training code, all training data and a FLOP estimate, and the run may start only with written approval from U.S. and PRC inspectors physically present at the facility. → inspectors present at the facility, CTB supervised access to code and data, CTB monitoring and model checkpoints on request
- Training runs above the Monitored Threshold of 10^22 FLOP may use only the AI methods and techniques on the CTB's AI Technique Whitelist. → inspectors at the training facility check the training code against the Whitelist
- If monitoring shows worrisome AI capabilities or behaviours, the CTB can order a training run or class of training runs paused until it deems it safe to proceed. → CTB monitoring of the training run
- A Party that discovers a training run above the thresholds must report it to the CTB and halt it; it may resume only with CTB approval. → ?
- Within 120 days each Party locates, inventories and consolidates all covered chip clusters (more than 16 H100-equivalents) into facilities declared to the CTB, where the chips are subject to monitoring, and does not disaggregate or conceal chips to evade this. → Parties monitor consolidation, coordinated by the CTB, through on-site inspections, document and inventory checks, accompaniment of transfers, chain-of-custody records and challenge inspections
- Declared facilities must be accessible to physical inspection, and Parties must not spread AI chips over so many locations that monitoring is infeasible, consolidating further if the CTB asks. → ?
- Chips outside covered clusters (under 16 H100-equivalents) must not be aggregated, networked or rotated to defeat monitoring, and Parties make reasonable efforts to monitor the sale and aggregation of AI chips to detect new covered clusters. → Parties monitor sales and aggregation of AI chips
- Within 120 days Parties submit to the CTB a register of their covered chip clusters (location, type, quantity, serial numbers, interconnects), updated at least every 90 days. → ?
- Parties give the CTB at least 14 days' notice of any planned domestic or international transfer of AI chips, which needs CTB approval and may be observed by inspectors. → inspectors may observe the transfer; CTB verifies emergency transfers
- Broken, surplus or decommissioned AI chips are treated as functional until their destruction is certified under CTB-approved oversight, and salvage or resale of their components is prohibited unless the CTB authorises it. → destruction under oversight with a destruction certificate submitted to the CTB
- Parties accept continuous on-site verification of chip usage at declared covered chip clusters, by methods the CTB sets (inspectors, tamper-proof cameras, power/thermal/network measurements, on-chip mechanisms including remote deactivation, workload declarations and reruns). → the listed on-site methods themselves
- Where the CTB judges that verification cannot give sufficient assurance, AI hardware must be powered off and its non-operation continually verified. → in-person inspectors or other CTB-approved mechanisms verify non-operation
- The CTB may restrict how chips operate (inter-chip bandwidth and latency, FLOP/s or memory bandwidth, numerical precision) to distinguish permitted inference from prohibited training. → ?
- All AI chip production facilities and key inputs are monitored so that new AI chips are tracked until installed in declared clusters, and production halts at any facility where tracking and monitoring is not in place. → CTB-coordinated monitoring of production, sale, transfer and installation, starting with fabrication
- No Party sells or transfers AI chips or chip manufacturing equipment except as authorised and tracked by the CTB; transfers of manufacturing equipment need Executive Council consensus, and transfers to non-Parties are presumed denied. → CTB tracking of sales and transfers
- No Party sells or transfers non-AI advanced computer chips (28 nm or better) or their manufacturing equipment to non-Parties except as authorised and tracked by the CTB. → CTB tracking
- The Executive Council may impose limits on total annual production of AI chips to prevent stockpiling that would shorten breakout time. → ?
- Each Party does not conduct, and prohibits and prevents within its jurisdiction, research classified as prohibited: research that would materially advance toward ASI or undermine verification, including better general-purpose training methods, distributed training to evade monitoring or thresholds, advances in AI chip fabrication and more performant or efficient AI chip design. → intelligence gathering, interviews with researchers, monitoring of researchers' employment, embedded auditors and whistleblower programmes
- Each Party monitors any research classified as controlled within its jurisdiction and makes it available to the CTB's Research Controls division for review. → review by the Research Controls division
- Parties must not assist, encourage or share prohibited research, including by funding, hosting, teaching, publishing or providing controlled tools or chips. → ?
- Each Party creates or empowers a domestic agency that keeps relationships with researchers near restricted areas, imposes deterrent penalties for restricted research (enacting laws as needed), and runs secure reporting and containment of inadvertent discoveries. → ?
- Parties, in particular the U.S. and China, assist research-verification mechanisms such as researcher interviews, monitoring of researchers' employment and embedded auditors in high-risk organisations. → the mechanisms themselves
- Each Party does not interfere with other Parties' National Technical Means of verification and does not use deliberate concealment that impedes them. → ?
- Parties protect whistleblowers who report violations: they prohibit retaliation, void contrary contracts, keep identities confidential, run reporting channels and offer asylum. → ?
- A Party must grant access to a suspected site within 24 hours of the Executive Council calling a challenge inspection (at most 20 per Party per year). → challenge inspection by inspectors approved by both Parties
- The U.S. and PRC each run an independent verification effort, and the CTB passes them all information it receives or generates without filtering. → ?
- A Party raised with a compliance concern must acknowledge it within 36 hours and clarify within 5 days, and the Executive Council may require additional monitoring or restrictions, relinquishment of AI hardware or sanctions after a violation. → ?
- Parties do not treat measured Protective Actions (from sanctions to cyber or military action disabling AI hardware) taken by another Party against ASI development as provocative and do not retaliate. → ?
- Each Party does not develop or seek to develop ASI, prohibits it within its jurisdiction, and does not engage in or permit activities that materially advance toward ASI; only Parties may own or operate AI chips and manufacturing capabilities, non-Parties being denied access. → ?
- All entities must report clusters above the covered-cluster threshold to domestic authorities, and a firmware update requirement mandates location tracking for chips receiving performance or security patches. → ?

### On the site

- Register every chip cluster above 16 H100-equivalents, in monitored facilities → A chip register, with declared facilities under monitoring
- Ban training runs above 10²⁴ FLOP → Treaty-body monitoring of how chips are used
- Approve runs between 10²² and 10²⁴ FLOP → Inspectors present during approved runs
- Approve every chip transfer → Treaty-body approval of each transfer
- Limit which training techniques may be used → Inspectors check the training code against a list of approved techniques

## The three classifications

| | run-1 | run-2 | run-3 | On the site |
|----|----|----|----|----|
| How it handles physical compute | Kept with restrictions | Kept with restrictions | Kept with restrictions | Kept with restrictions |
| How it handles software progress | Restricted | Restricted | Restricted | Restricted |
| Who it binds | Agreement between states | Agreement between states | Agreement between states | Agreement between states |
