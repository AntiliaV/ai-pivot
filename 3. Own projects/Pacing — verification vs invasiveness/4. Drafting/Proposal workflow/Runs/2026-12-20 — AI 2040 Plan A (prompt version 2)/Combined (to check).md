# AI 2040: Plan A: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 50 of 50 passages found word for word in the source.
- run-2.json: 62 of 62 passages found word for word in the source.
- run-3.json: 53 of 53 passages found word for word in the source.

## To look at first

- Compute cap: found by 3 of 3 runs, not on the site for this proposal
- Approved training: found by 3 of 3 runs, not on the site for this proposal
- Limits on AI improving AI: found by 3 of 3 runs, not on the site for this proposal
- How it handles software progress: the site says "Not targeted directly", 3 of 3 runs say otherwise

## The site's pacing rules

| Pacing rule | Found by | On the site for this proposal |
|----|----|----|
| Compute cap | 3 of 3 runs | no |
| Training pause | 3 of 3 runs | yes |
| Approved training | 3 of 3 runs | no |
| Release gating | 3 of 3 runs | yes |
| Limits on AI improving AI | 3 of 3 runs | no |
| Price-based measures | 0 of 3 runs | no |

### Compute cap

- run-1: O9. The speed of AI R&D must be held down by harsh compute caps on research plus ad-hoc rules, steering progress towards added training compute rather than algorithmic advances. (p. 2) Also fits: Approved training.
- run-1: O14. From 2032, total AI chip and robot production must be capped through tradeable permits to about 4x growth per year (doubling around every 6 months), e.g. a 2032 US cap of 5 billion H100-equivalents, with slower growth after 2035. (p. 65) Also fits: Price-based measures.
- run-2: O12. AI R&D progress in the verified clusters is controlled by harsh compute caps, combined with ad-hoc rules. (p. 2)
- run-2: O21. From 2032, total AI chip (and robot) production is capped through cap-and-trade permits so that global compute grows at most 4x per year (doubling about every 6 months) until 2035 and more slowly after; for example the US cap in 2032 is 5 billion H100-equivalent GPUs. (p. 65) Also fits: Price-based measures.
- run-3: O11. The speed of AI R&D is controlled by harsh compute caps on research, then by ad-hoc rules. (p. 2) Also fits: Approved training.
- run-3: O19. From 2032, AI-enabled industry is confined to monitored special economic zones and total robot and AI chip production is capped at about 4x growth a year (slower after 2035), allocated through tradeable permits sold to the highest bidder; the US cap in 2032 is 80M robots and 5 billion H100-equivalent GPUs. (p. 17) Also fits: Price-based measures.

### Training pause

- run-1: O5. For the rest of 2029, all new frontier training runs (including in-process runs and R&D experiments) must stop, while existing models may still be run for inference. (p. 7)
- run-1: O6. While the inference-only retrofit is rolled out, all small clusters under 10K H100e must be fully powered off and 80% of larger datacenters powered off. (p. 1)
- run-2: O7. Once the deal is agreed, AI companies stop all AI R&D, including new training runs, experiments that involve training and in-process training runs, for a temporary pause lasting the rest of 2029, while existing models may still be run for inference. (p. 7)
- run-2: O8. While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) are powered off completely and all larger datacenters are 80% powered off. (p. 1)
- run-3: O6. For the rest of 2029 the US and China halt all new AI training runs (including training experiments), and AI companies stop AI R&D immediately, pausing in-process runs, while existing models may still be run for inference. (p. 7)
- run-3: O7. While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) are powered off completely and all larger datacenters are 80% powered off. (p. 1)

### Approved training

- run-1: O8. When training resumes, companies may run training and experiment workloads only in the verified R&D clusters after declaring them in full and receiving auditors' approval. (p. 2)
- run-1: O10. AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as continual learning in the example, must be banned everywhere. (p. 15)
- run-1: O9. The speed of AI R&D must be held down by harsh compute caps on research plus ad-hoc rules, steering progress towards added training compute rather than algorithmic advances. (p. 2) Filed under Compute cap, with this rule as the second fit.
- run-1: O11. Companies must write safety cases arguing their new AIs won't cause irreversible catastrophe, and a model from a final training run may be released only after verified evaluations and final approval. (p. 14) Filed under Release gating, with this rule as the second fit.
- run-1: O13. From 2035, AI capabilities must be capped at the highest level for which control-based safety cases remain solid (top-human-expert level), pausing further capability scaling until alignment-based safety cases are ready. (p. 23) Filed under none, with this rule as the second fit.
- run-2: O11. When R&D resumes, it happens only in mutually constructed, verified SL5 R&D clusters, where AI companies must declare each workload with full transparency on code and algorithms and may run it only after auditors approve it. (p. 1)
- run-2: O13. AI training practices or research directions that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new continual-learning paradigm, are banned everywhere in the Consortium. (p. 15)
- run-2: O15. Governments require AI companies to write safety cases (arguments that their new AIs won't cause an irreversible catastrophe) that must withstand criticism before development proceeds. (p. 14) Also fits: Release gating.
- run-2: O18. AI capabilities are scaled only up to the maximum level for which control-based safety cases can be made (top-human-expert level, from 2035) and then paused there until alignment-based safety cases justify going further (around 2040). (p. 23) Filed under none, with this rule as the second fit.
- run-3: O10. Each training or experiment workload in the R&D clusters must be declared in advance with full code and algorithms and approved by auditors before it runs. (p. 2)
- run-3: O13. AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe are banned everywhere, as with the agreed US-China ban on a continual-learning research direction. (p. 15)
- run-3: O11. The speed of AI R&D is controlled by harsh compute caps on research, then by ad-hoc rules. (p. 2) Filed under Compute cap, with this rule as the second fit.
- run-3: O14. Companies must write safety cases arguing that their new AIs won't cause an irreversible catastrophe before those AIs are approved. (p. 14) Filed under Release gating, with this rule as the second fit.

### Release gating

- run-1: O11. Companies must write safety cases arguing their new AIs won't cause irreversible catastrophe, and a model from a final training run may be released only after verified evaluations and final approval. (p. 14) Also fits: Approved training.
- run-1: O12. The smartest models must wait through long delays before being cleared for use in the highest-risk domains, especially AI R&D. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.
- run-2: O16. A model from a final training run may be released only after verified evaluations and final approval, and is then deployed only on secure inference-only clusters. (p. 2)
- run-2: O15. Governments require AI companies to write safety cases (arguments that their new AIs won't cause an irreversible catastrophe) that must withstand criticism before development proceeds. (p. 14) Filed under Approved training, with this rule as the second fit.
- run-2: O17. The smartest models may be used in the highest-risk domains, especially AI R&D, only after long delays (models are released to the public before being used internally for AI research). (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.
- run-3: O14. Companies must write safety cases arguing that their new AIs won't cause an irreversible catastrophe before those AIs are approved. (p. 14) Also fits: Approved training.
- run-3: O15. A final trained model is released to the inference clusters only after verified evaluations and final model approval. (p. 2)
- run-3: O16. The most capable models are cleared for use in the highest-risk domains, especially AI R&D, only after long delays. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O12. The smartest models must wait through long delays before being cleared for use in the highest-risk domains, especially AI R&D. (p. 14) Also fits: Release gating.
- run-1: O16. Hardware manufacturing must stay under human oversight so chip design improves only at the historical pace, and high-risk hardware research must happen in mutually verified labs under titration rules. (p. 64) Filed under none, with this rule as the second fit.
- run-2: O17. The smartest models may be used in the highest-risk domains, especially AI R&D, only after long delays (models are released to the public before being used internally for AI research). (p. 14) Also fits: Release gating.
- run-3: O16. The most capable models are cleared for use in the highest-risk domains, especially AI R&D, only after long delays. (p. 14) Also fits: Release gating.

### Price-based measures

- run-1: O14. From 2032, total AI chip and robot production must be capped through tradeable permits to about 4x growth per year (doubling around every 6 months), e.g. a 2032 US cap of 5 billion H100-equivalents, with slower growth after 2035. (p. 65) Filed under Compute cap, with this rule as the second fit.
- run-2: O21. From 2032, total AI chip (and robot) production is capped through cap-and-trade permits so that global compute grows at most 4x per year (doubling about every 6 months) until 2035 and more slowly after; for example the US cap in 2032 is 5 billion H100-equivalent GPUs. (p. 65) Filed under Compute cap, with this rule as the second fit.
- run-3: O19. From 2032, AI-enabled industry is confined to monitored special economic zones and total robot and AI chip production is capped at about 4x growth a year (slower after 2035), allocated through tradeable permits sold to the highest bidder; the US cap in 2032 is 80M robots and 5 billion H100-equivalent GPUs. (p. 17) Filed under Compute cap, with this rule as the second fit.

## Obligations filed under no pacing rule

- run-1: O1. Each major datacenter owner and its upstream suppliers, including chip fabs, must publicly declare their major AI chip purchases and sales (initially companies with purchases above 10k H100e), so that existing compute is counted. (p. 1) Not itself a limit on pace: a declaration (register) of compute that makes the limits checkable.
- run-1: O2. Before a deal, states (through their intelligence agencies) must track how much AI-relevant compute exists and who owns it, so it cannot later be left out of a declaration. (p. 1) Not itself a limit on pace: tracking of chip stocks that makes the deal's limits checkable.
- run-1: O3. New AI chips above set performance thresholds must be sent to known locations under the verification measures, and existing and new compute must be tracked and guarded against diversion. (p. 1) Not itself a limit on pace: a control on chip flows that makes the limits checkable and enforceable.
- run-1: O4. Smaller clusters (below the 10K H100e retrofit threshold, about 1% of compute) must be kept track of through reporting requirements so they cannot be used for a covert project. (p. 1) Not itself a limit on pace: a reporting duty that makes the limits checkable.
- run-1: O7. Consortium members must make almost all AI research visible to each other and the public (Total Research Transparency): algorithms are open, public access to frontier weights is mandated, and frontier weights may not be openly published. (p. 11) Not itself a limit on pace: a transparency duty that makes the limits on research visible and checkable.
- run-1: O13. From 2035, AI capabilities must be capped at the highest level for which control-based safety cases remain solid (top-human-expert level), pausing further capability scaling until alignment-based safety cases are ready. (p. 23) A limit on pace that fits none of the rules: it caps capability level, while training within that level continues. Suggested rule: Capability ceiling.
- run-1: O15. Unverified edge compute and unmonitored inference must be kept under societal-scale caps allocated by tradeable permits. (p. 2) Not itself a limit on pace: it caps compute outside verification so that the deal's limits stay enforceable.
- run-1: O16. Hardware manufacturing must stay under human oversight so chip design improves only at the historical pace, and high-risk hardware research must happen in mutually verified labs under titration rules. (p. 64) A limit on pace that fits none of the rules: it slows AI hardware progress rather than training. Suggested rule: Hardware progress limit.
- run-1: O17. The US and China must build their new R&D datacenters in third-party countries open to the rival (US in Mongolia, China in Canada), with mechanisms to destroy the compute if the deal breaks down. (p. 13) Not itself a limit on pace: mutually assured compute destruction that makes the limits enforceable.
- run-2: O1. The US and China, then third countries with significant compute ownership or production, carry out a compute declaration and supply chain audit in which every major datacenter owner and major supply-chain company publicly declares its records of purchases and sales (initially companies whose purchases exceed 10k H100e) and lets auditors and inspectors verify the records and count the chips. (p. 1) Not itself a limit on pace: a declaration and register that makes the pause and later limits checkable.
- run-2: O2. All new compute production is closely tracked, and any chips above set performance thresholds of AI relevance must be sent to known locations under the verification measures (the Consortium's secure datacenters). (p. 1) Not itself a limit on pace: a control on where new chips go, which keeps them under verification.
- run-2: O3. Dead AI chips must be stored or verifiably destroyed. (p. 8) Not itself a limit on pace: a control on chip disposal that keeps dead chips from reaching covert projects.
- run-2: O4. Small datacenters (under 10K H100e, about 1% of AI datacenter compute) that are not retrofitted are kept track of through reporting requirements and measures against their use in a covert project. (p. 1) Not itself a limit on pace: a reporting duty that keeps small clusters visible.
- run-2: O5. Before the deal, the US and China invest in compute accounting and tracking (for example by intelligence agencies) to know how much AI-relevant compute exists and who owns it, so that it cannot be left out of a later declaration. (p. 1) Not itself a limit on pace: national tracking of chip stocks that makes a future declaration checkable.
- run-2: O6. Before the deal, the US and China invest in verification R&D, with around 80% of the effort on a secure inference-only retrofitting plan and around 20% on supplementary approaches. (p. 1) Not itself a limit on pace: preparation that makes a later pause verifiable.
- run-2: O9. All medium and large AI datacenters (over 10K H100e, about 99% of world AI compute) and any new compute coming online are retrofitted with inference-only verification devices installed by the other party, and only datacenters with functioning verification may keep providing AI services. (p. 1) Not itself a limit on pace: the monitoring regime that makes the training pause checkable.
- run-2: O10. Under Total Research Transparency, Consortium states let each other (and largely the public) see all AI research: algorithms are mandated to be open, and access to frontier model weights for evaluation is mandated to be open under transparency conditions. (p. 11) Not itself a limit on pace: a transparency duty that makes the R&D rules checkable.
- run-2: O14. The Consortium limits algorithmic progress, steering things so that most capability improvement comes from more training compute rather than from software progress. (p. 10) A limit on pace that fits none of the rules: it targets the rate of algorithmic progress rather than compute, training or release. Suggested rule: Algorithmic progress limit.
- run-2: O18. AI capabilities are scaled only up to the maximum level for which control-based safety cases can be made (top-human-expert level, from 2035) and then paused there until alignment-based safety cases justify going further (around 2040). (p. 23) A limit on pace that fits none of the rules: a ceiling on capability level rather than on compute, training runs or release. Suggested rule: Capability ceiling.
- run-2: O19. New datacenters are built where they can be destroyed if the deal dissolves (China's in Canada, America's in Mongolia, later in international waters), with guarded 'scorched earth' mechanisms and chips that need regular 'continue' messages from each great power to keep working. (p. 13) Not itself a limit on pace: an enforcement measure (mutually assured compute destruction) that deters defection.
- run-2: O20. The US and China keep hardened cold-storage chip banks (5M H100e for the US, 500K H100e for China), open to inspection by the other side, sized larger than any plausible covert project. (p. 2) Not itself a limit on pace: an inspected reserve that stabilises the deal against dissolution and covert projects.
- run-2: O22. AI-enabled industry, including new chip and robot production, is restricted to special economic zones under the same transparency and monitoring schemes as the datacenters. (p. 17) Not itself a limit on pace: a control on where production happens that makes the production cap enforceable.
- run-2: O23. Products and services that are destabilising in unrestricted quantities, notably unverified edge compute and unmonitored inference, are held to societal-scale caps through tradeable permits. (p. 2) Not itself a limit on pace: it caps compute that sits outside verification, keeping covert use small.
- run-2: O24. Hardware R&D is restricted: human oversight is kept over hardware manufacturing (holding chip design progress to the historical Moore's-law pace), and high-stakes hardware research is done in mutually verified labs under titration rules such as safety cases, ad-hoc rules and resource caps. (p. 64) A limit on pace that fits none of the rules: it slows hardware (chip design) progress rather than training or release. Suggested rule: Hardware progress limit.
- run-2: O25. Frontier model weights may not be published openly. (p. 51) Not itself a limit on pace: a control on transfers of weights that keeps covert projects from using frontier models.
- run-3: O1. Before a deal, states (through their intelligence agencies) track how much AI-relevant compute exists in the world and which entities own it. (p. 1) Not itself a limit on pace: tracking that makes later declarations and limits checkable.
- run-3: O2. Every major datacenter owner and supply-chain company (including chip fabs) publicly declares its purchases and sales of AI chips, starting with companies whose purchases exceed 10k H100e and extending within a year to every company owning above 0.001% of world compute (~2,800 H100e). (p. 8) Not itself a limit on pace: a declaration that makes the training pause and later limits checkable.
- run-3: O3. The compute declaration is extended to third countries with significant compute ownership or production, which also allow the inference-only retrofit of their datacenters. (p. 1) Not itself a limit on pace: extends the declaration and verification that make limits checkable.
- run-3: O4. Dead chips are stored or verifiably destroyed. (p. 8) Not itself a limit on pace: closes a route for diverting chips out of the declared stock.
- run-3: O5. All new compute production is closely tracked, and chips above set AI-relevance performance thresholds must be sent to known locations where they fall under the verification measures. (p. 1) Not itself a limit on pace: a control on chip flows that keeps all compute under verification.
- run-3: O8. Smaller clusters not covered by the inference-only retrofit (about 1% of compute) are kept under watch, with reporting requirements and random spot checks, so they cannot be used for a covert project. (p. 1) Not itself a limit on pace: monitoring that makes the pause checkable for small clusters.
- run-3: O9. When R&D resumes, all AI research is made visible to the other Consortium countries (Total Research Transparency), with training and experiments run in new highly secure (SL5) R&D clusters built for the purpose. (p. 11) Not itself a limit on pace: transparency that makes the R&D rules checkable.
- run-3: O12. Algorithmic progress is limited, so that most capability improvement comes from more training compute rather than new algorithms. (p. 10) A limit on pace (on software progress) that fits none of the rules. Suggested rule: Algorithmic progress limit.
- run-3: O17. Approved post-deal models are served only from new secure (SL5) inference-only clusters. (p. 2) Not itself a limit on pace: keeps deployment compute verifiably inference-only.
- run-3: O18. AI capabilities are paused (from 2035) at the highest level for which solid control-based safety cases can be made, top-human-expert level. (p. 23) A limit on pace (a ceiling on capability, with training continuing below it) that fits none of the rules. Suggested rule: Capability ceiling.
- run-3: O20. Hardware and other high-risk scientific R&D is restricted, with high-stakes hardware research done in mutually verified labs under titration rules (safety cases, ad-hoc rules, interpretability requirements and resource caps). (p. 2) A limit on pace (on hardware progress) that fits none of the rules. Suggested rule: Hardware progress limit.
- run-3: O21. New R&D datacenters (and colocated fabs) are built in third-party countries that the rival can easily seize, US clusters in Mongolia and Chinese ones in Canada, with chips that need regular 'continue' messages and mechanisms to destroy them if the deal breaks down. (p. 13) Not itself a limit on pace: an enforcement mechanism (mutually assured compute destruction) that deters breaking the limits.

## The verification the proposal names

### run-1

- Each major datacenter owner and its upstream suppliers, including chip fabs, must publicly declare their major AI chip purchases and sales (initially companies with purchases above 10k H100e), so that existing compute is counted. → public scrutiny of the declarations plus rival inspectors checking the numbers on site
- Before a deal, states (through their intelligence agencies) must track how much AI-relevant compute exists and who owns it, so it cannot later be left out of a declaration. → intelligence-agency tracking of compute production
- New AI chips above set performance thresholds must be sent to known locations under the verification measures, and existing and new compute must be tracked and guarded against diversion. → close tracking and guarding of existing compute and new production
- Smaller clusters (below the 10K H100e retrofit threshold, about 1% of compute) must be kept track of through reporting requirements so they cannot be used for a covert project. → random spot checks
- For the rest of 2029, all new frontier training runs (including in-process runs and R&D experiments) must stop, while existing models may still be run for inference. → inference-only verification retrofitted to existing compute
- While the inference-only retrofit is rolled out, all small clusters under 10K H100e must be fully powered off and 80% of larger datacenters powered off. → ?
- Consortium members must make almost all AI research visible to each other and the public (Total Research Transparency): algorithms are open, public access to frontier weights is mandated, and frontier weights may not be openly published. → R&D verification in secure R&D clusters using network taps and partial recomputation
- When training resumes, companies may run training and experiment workloads only in the verified R&D clusters after declaring them in full and receiving auditors' approval. → auditors collect evidence through network taps and randomly recompute packets
- The speed of AI R&D must be held down by harsh compute caps on research plus ad-hoc rules, steering progress towards added training compute rather than algorithmic advances. → workload verification by network taps and partial recomputation of random packets
- AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as continual learning in the example, must be banned everywhere. → research transparency lets other regulators see any corner-cutting
- Companies must write safety cases arguing their new AIs won't cause irreversible catastrophe, and a model from a final training run may be released only after verified evaluations and final approval. → third-party risk assessors chosen by regulators; release evaluations verified for correctness
- The smartest models must wait through long delays before being cleared for use in the highest-risk domains, especially AI R&D. → ?
- From 2035, AI capabilities must be capped at the highest level for which control-based safety cases remain solid (top-human-expert level), pausing further capability scaling until alignment-based safety cases are ready. → ?
- From 2032, total AI chip and robot production must be capped through tradeable permits to about 4x growth per year (doubling around every 6 months), e.g. a 2032 US cap of 5 billion H100-equivalents, with slower growth after 2035. → concentrating new industrial capacity in monitored special economic zones
- Unverified edge compute and unmonitored inference must be kept under societal-scale caps allocated by tradeable permits. → ?
- Hardware manufacturing must stay under human oversight so chip design improves only at the historical pace, and high-risk hardware research must happen in mutually verified labs under titration rules. → inference refusals and monitoring, and mutual verification of hardware R&D in dedicated labs
- The US and China must build their new R&D datacenters in third-party countries open to the rival (US in Mongolia, China in Canada), with mechanisms to destroy the compute if the deal breaks down. → ?

### run-2

- The US and China, then third countries with significant compute ownership or production, carry out a compute declaration and supply chain audit in which every major datacenter owner and major supply-chain company publicly declares its records of purchases and sales (initially companies whose purchases exceed 10k H100e) and lets auditors and inspectors verify the records and count the chips. → public scrutiny of the declarations by analysts plus on-site inspectors and auditors from the rival power
- All new compute production is closely tracked, and any chips above set performance thresholds of AI relevance must be sent to known locations under the verification measures (the Consortium's secure datacenters). → close tracking and guarding of existing compute and new production
- Dead AI chips must be stored or verifiably destroyed. → ?
- Small datacenters (under 10K H100e, about 1% of AI datacenter compute) that are not retrofitted are kept track of through reporting requirements and measures against their use in a covert project. → random spot checks
- Before the deal, the US and China invest in compute accounting and tracking (for example by intelligence agencies) to know how much AI-relevant compute exists and who owns it, so that it cannot be left out of a later declaration. → ?
- Before the deal, the US and China invest in verification R&D, with around 80% of the effort on a secure inference-only retrofitting plan and around 20% on supplementary approaches. → ?
- Once the deal is agreed, AI companies stop all AI R&D, including new training runs, experiments that involve training and in-process training runs, for a temporary pause lasting the rest of 2029, while existing models may still be run for inference. → inference-only verification (network taps and partial recomputation) on existing compute
- While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) are powered off completely and all larger datacenters are 80% powered off. → ?
- All medium and large AI datacenters (over 10K H100e, about 99% of world AI compute) and any new compute coming online are retrofitted with inference-only verification devices installed by the other party, and only datacenters with functioning verification may keep providing AI services. → network taps feeding verification servers that randomly recompute a share of workloads
- Under Total Research Transparency, Consortium states let each other (and largely the public) see all AI research: algorithms are mandated to be open, and access to frontier model weights for evaluation is mandated to be open under transparency conditions. → workload declaration and verification in the R&D clusters
- When R&D resumes, it happens only in mutually constructed, verified SL5 R&D clusters, where AI companies must declare each workload with full transparency on code and algorithms and may run it only after auditors approve it. → evidence collection through network taps, then random sampling and partial recomputation by auditors
- AI R&D progress in the verified clusters is controlled by harsh compute caps, combined with ad-hoc rules. → workload verification by random sampling and partial recomputation of packets collected by network taps
- AI training practices or research directions that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new continual-learning paradigm, are banned everywhere in the Consortium. → total research transparency makes research and regulatory decisions visible to all
- The Consortium limits algorithmic progress, steering things so that most capability improvement comes from more training compute rather than from software progress. → ?
- Governments require AI companies to write safety cases (arguments that their new AIs won't cause an irreversible catastrophe) that must withstand criticism before development proceeds. → regulator-selected third-party risk assessors who periodically evaluate companies
- A model from a final training run may be released only after verified evaluations and final approval, and is then deployed only on secure inference-only clusters. → evaluations verified for correctness; inference-only clusters verified by network taps and partial recomputation
- The smartest models may be used in the highest-risk domains, especially AI R&D, only after long delays (models are released to the public before being used internally for AI research). → ?
- AI capabilities are scaled only up to the maximum level for which control-based safety cases can be made (top-human-expert level, from 2035) and then paused there until alignment-based safety cases justify going further (around 2040). → ?
- New datacenters are built where they can be destroyed if the deal dissolves (China's in Canada, America's in Mongolia, later in international waters), with guarded 'scorched earth' mechanisms and chips that need regular 'continue' messages from each great power to keep working. → ?
- The US and China keep hardened cold-storage chip banks (5M H100e for the US, 500K H100e for China), open to inspection by the other side, sized larger than any plausible covert project. → inspectors from the other side verify the stash
- From 2032, total AI chip (and robot) production is capped through cap-and-trade permits so that global compute grows at most 4x per year (doubling about every 6 months) until 2035 and more slowly after; for example the US cap in 2032 is 5 billion H100-equivalent GPUs. → centralising new production in special economic zones to enforce the permit rules
- AI-enabled industry, including new chip and robot production, is restricted to special economic zones under the same transparency and monitoring schemes as the datacenters. → transparency and monitoring schemes like those of the datacenters
- Products and services that are destabilising in unrestricted quantities, notably unverified edge compute and unmonitored inference, are held to societal-scale caps through tradeable permits. → ?
- Hardware R&D is restricted: human oversight is kept over hardware manufacturing (holding chip design progress to the historical Moore's-law pace), and high-stakes hardware research is done in mutually verified labs under titration rules such as safety cases, ad-hoc rules and resource caps. → inference refusals and monitoring of public deployment; mutual verification in dedicated research labs
- Frontier model weights may not be published openly. → ?

### run-3

- Before a deal, states (through their intelligence agencies) track how much AI-relevant compute exists in the world and which entities own it. → ?
- Every major datacenter owner and supply-chain company (including chip fabs) publicly declares its purchases and sales of AI chips, starting with companies whose purchases exceed 10k H100e and extending within a year to every company owning above 0.001% of world compute (~2,800 H100e). → Public scrutiny of the declarations by analysts, plus mutual inspectors and auditors checking records and counting chips
- The compute declaration is extended to third countries with significant compute ownership or production, which also allow the inference-only retrofit of their datacenters. → Same declaration audit and inference-only verification as for the US and China
- Dead chips are stored or verifiably destroyed. → ?
- All new compute production is closely tracked, and chips above set AI-relevance performance thresholds must be sent to known locations where they fall under the verification measures. → ?
- For the rest of 2029 the US and China halt all new AI training runs (including training experiments), and AI companies stop AI R&D immediately, pausing in-process runs, while existing models may still be run for inference. → Inference-only verification retrofitted into datacenters: network taps and verification servers that partially recompute sampled workloads
- While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) are powered off completely and all larger datacenters are 80% powered off. → ?
- Smaller clusters not covered by the inference-only retrofit (about 1% of compute) are kept under watch, with reporting requirements and random spot checks, so they cannot be used for a covert project. → Random spot checks
- When R&D resumes, all AI research is made visible to the other Consortium countries (Total Research Transparency), with training and experiments run in new highly secure (SL5) R&D clusters built for the purpose. → Verification in the R&D clusters: network taps collect evidence and partial recomputation checks the workload packets
- Each training or experiment workload in the R&D clusters must be declared in advance with full code and algorithms and approved by auditors before it runs. → Auditors collect evidence through network taps and randomly sample packets for partial recomputation
- The speed of AI R&D is controlled by harsh compute caps on research, then by ad-hoc rules. → Workload verification by network taps and partial recomputation; workload approval by teams of auditors in the R&D clusters
- Algorithmic progress is limited, so that most capability improvement comes from more training compute rather than new algorithms. → ?
- AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe are banned everywhere, as with the agreed US-China ban on a continual-learning research direction. → Total research transparency makes research and regulatory decisions visible to all
- Companies must write safety cases arguing that their new AIs won't cause an irreversible catastrophe before those AIs are approved. → Third-party risk assessors picked by each regulator periodically evaluate companies (example process)
- A final trained model is released to the inference clusters only after verified evaluations and final model approval. → Evaluations verified for correctness
- The most capable models are cleared for use in the highest-risk domains, especially AI R&D, only after long delays. → ?
- Approved post-deal models are served only from new secure (SL5) inference-only clusters. → Network taps and partial recomputation, as in the retrofitted datacenters
- AI capabilities are paused (from 2035) at the highest level for which solid control-based safety cases can be made, top-human-expert level. → ?
- From 2032, AI-enabled industry is confined to monitored special economic zones and total robot and AI chip production is capped at about 4x growth a year (slower after 2035), allocated through tradeable permits sold to the highest bidder; the US cap in 2032 is 80M robots and 5 billion H100-equivalent GPUs. → Production centralised in special economic zones under transparency and monitoring
- Hardware and other high-risk scientific R&D is restricted, with high-stakes hardware research done in mutually verified labs under titration rules (safety cases, ad-hoc rules, interpretability requirements and resource caps). → Mutual verification in dedicated research labs
- New R&D datacenters (and colocated fabs) are built in third-party countries that the rival can easily seize, US clusters in Mongolia and Chinese ones in Canada, with chips that need regular 'continue' messages and mechanisms to destroy them if the deal breaks down. → ?

### On the site

- Pause frontier training after a joint US–China declaration → Chip tracking from the start, so that each side is confident the other hides less than about 1% of computing power
- Convert data centres above 10,000 H100-equivalents to run existing models only → Network taps that copy traffic, and recomputation of samples of the work
- Smaller sites report → Spot checks
- No release without verified evaluations → Third-party assessors chosen by both governments

## The three classifications

| | run-1 | run-2 | run-3 | On the site |
|----|----|----|----|----|
| How it handles physical compute | Kept with restrictions | Kept with restrictions | Kept with restrictions | Kept with restrictions |
| How it handles software progress | Restricted | Restricted | Restricted | Not targeted directly |
| Who it binds | Agreement between states | Agreement between states | Agreement between states | Agreement between states |
