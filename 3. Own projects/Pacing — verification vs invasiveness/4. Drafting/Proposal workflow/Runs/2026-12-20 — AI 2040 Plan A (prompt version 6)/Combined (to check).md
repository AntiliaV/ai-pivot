# AI 2040: Plan A: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 57 of 57 passages found word for word in the source.
- run-2.json: 57 of 57 passages found word for word in the source.
- run-3.json: 54 of 54 passages found word for word in the source.

Kind of text, as each run gave it: plan in phases; plan in phases; plan in phases.

## To look at first

- Compute cap: raised as an option in 3 of 3 runs, and found as a rule in 3
- Training pause: raised as an option in 2 of 3 runs, and found as a rule in 3

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 3 of 3 runs | 0 of 3 runs | also contains |
| Training pause | 3 of 3 runs | 3 of 3 runs | main limit |
| Approved training | 3 of 3 runs | 0 of 3 runs | also contains |
| Release gating | 3 of 3 runs | 0 of 3 runs | also contains |
| Limits on AI improving AI | 3 of 3 runs | 0 of 3 runs | also contains |
| Chip production cap | 3 of 3 runs | 0 of 3 runs | also contains |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O10. [secondary: adopted, later, all] R&D progress in the verified clusters is controlled by harsh compute caps plus ad hoc rules. (p. 2)
- run-1: O19. [option: option, start, all] As a less ambitious measure, the fraction of compute that AI companies spend on AI R&D could be limited (e.g. to 25%). (p. 43) Raised as an option, so not counted.
- run-1: O20. [option: option, start, all] As an alternative plan, countries could agree to limit their GPU stock or flow, as in arms reduction agreements. (p. 55) Raised as an option, so not counted.
- run-2: O12. [secondary: adopted, later, all] Algorithmic progress is limited by steering improvement towards training-compute scaling, using harsh compute caps on R&D experiments followed by ad-hoc research rules. (p. 10) Also fits: Approved training.
- run-2: O19. [option: option, start, all] As a less ambitious interim measure, the fraction of compute AI companies spend on AI R&D could be limited. (p. 43) Raised as an option, so not counted.
- run-2: O21. [option: option, start, all] Alternative GPU arms control: international agreements for countries to limit their GPU stock or flow, possibly by requiring a fixed fraction of GPUs to be turned off or used for non-AI purposes. (p. 55) Raised as an option, so not counted.
- run-3: O9. [secondary: adopted, later, all] Once R&D resumes, the speed of AI R&D is controlled with harsh compute caps on R&D (e.g. experiment compute caps) plus ad-hoc rules, with the overall compute cap possibly set lower to limit the verification burden. (p. 2)
- run-3: O18. [option: option, start, all] As a less ambitious incremental measure, the share of AI companies' compute spent on AI R&D (training and large experiments) could be limited (e.g. to 25%). (p. 43) Raised as an option, so not counted.

### Training pause

- run-1: O3. [main: adopted, start, all] For the rest of 2029, AI companies stop all AI R&D, including new training runs, experiments that involve training and in-process training runs, while existing models may still run inference. (p. 7)
- run-1: O5. [secondary: conditional, start, all] If no inference-only verification solution is ready, the parties either shut down the compute or rely on non-technical measures such as embedded auditors until a better solution is in place. (p. 1)
- run-1: O21. [option: option, start, all] As an alternative plan (Plan S), all frontier AI capabilities progress could be halted worldwide for at least a few years, with AI research to find better algorithms banned. (p. 55) Raised as an option, so not counted.
- run-2: O2. [main: adopted, start, all] For the rest of 2029 all new AI training runs, including research experiments that involve training, are paused (in-process runs stopped), with datacenters allowed only to run existing models for inference, and only datacenters with agreed functioning verification may keep providing AI services. (p. 7)
- run-2: O3. [main: adopted, start, all] While the inference-only retrofit is rolled out, small clusters under 10K H100e are powered off entirely and 80% of the compute in larger datacenters is powered off. (p. 1)
- run-2: O20. [option: option, start, all] Alternative Plan S: an indefinite global halt on frontier AI capabilities progress, with chips verified not to run large training runs and AI algorithms research banned. (p. 86) Raised as an option, so not counted.
- run-2: O13. [secondary: adopted, later, all] From 2035 the Consortium holds AI capabilities at the top-human-expert level, the most that control-based safety cases can support, until alignment-based safety cases justify going further (around 2040). (p. 23) Filed under Approved training, with this rule as the second fit.
- run-3: O5. [main: adopted, start, all] From early 2029, AI companies stop all AI R&D, including all new training runs, in-process training runs and training experiments, for a temporary pause (the rest of 2029) while existing models keep running for inference. (p. 7)
- run-3: O6. [main: adopted, start, all] While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) are powered off entirely and 80% of the compute in larger datacenters is powered off. (p. 1)

### Approved training

- run-1: O9. [secondary: adopted, later, all] When R&D resumes (from late 2029 and 2030), training and experiments run only in verified R&D clusters, where companies declare each workload with full transparency on code and algorithms and run it only after auditors approve it, starting with very small experiments. (p. 2)
- run-1: O13. [secondary: conditional, later, all] AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as particular new paradigms, are banned everywhere, so as to limit algorithmic progress. (p. 15)
- run-2: O8. [secondary: adopted, later, all] When training resumes (from 2030), companies must declare every R&D workload in full and may run it only after auditors approve it against the agreed R&D rules. (p. 2)
- run-2: O11. [secondary: conditional, later, all] AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new paradigm like continual learning, are banned everywhere. (p. 15) Also fits: Limits on AI improving AI.
- run-2: O13. [secondary: adopted, later, all] From 2035 the Consortium holds AI capabilities at the top-human-expert level, the most that control-based safety cases can support, until alignment-based safety cases justify going further (around 2040). (p. 23) Also fits: Training pause.
- run-2: O12. [secondary: adopted, later, all] Algorithmic progress is limited by steering improvement towards training-compute scaling, using harsh compute caps on R&D experiments followed by ad-hoc research rules. (p. 10) Filed under Compute cap, with this rule as the second fit.
- run-3: O8. [secondary: adopted, later, all] AI companies must declare each R&D workload (code, algorithms) in full and may run it only after auditors check it against the R&D rules and approve it. (p. 2)
- run-3: O10. [secondary: conditional, later, all] AI training practices or research directions that a majority of nations (weighted by bargaining clout) agree are unsafe, such as continual learning, are banned everywhere. (p. 11)

### Release gating

- run-1: O11. [secondary: adopted, later, all] Companies must write safety cases for new AIs, and final training runs must pass evaluations verified for correctness and receive final model approval before the weights are moved to inference clusters for release. (p. 14)
- run-1: O12. [secondary: adopted, later, all] The smartest models face long delays before they are cleared for use in AI R&D, are released to the public before internal use for AI research, and recursive self-improvement is (approximately) banned. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.
- run-2: O9. [secondary: adopted, later, all] A model from a final training run may be released only after verified evaluations and final model approval, with companies required to present safety cases arguing that the model will not cause an irreversible catastrophe. (p. 2)
- run-3: O12. [secondary: adopted, later, all] Before new AIs are approved, companies must give regulators safety cases (arguments that the AI will not cause an irreversible catastrophe), and final models need approval after verified evaluations before release to inference clusters. (p. 14)
- run-3: O13. [secondary: adopted, later, all] The most capable models may be used in AI R&D only after long delays, and fast recursive self-improvement is (approximately) banned. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O12. [secondary: adopted, later, all] The smartest models face long delays before they are cleared for use in AI R&D, are released to the public before internal use for AI research, and recursive self-improvement is (approximately) banned. (p. 14) Also fits: Release gating.
- run-2: O10. [secondary: adopted, later, all] The smartest models are cleared for use in AI R&D only after long delays, so that models are released to the public before they are used internally for AI research. (p. 14)
- run-2: O11. [secondary: conditional, later, all] AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new paradigm like continual learning, are banned everywhere. (p. 15) Filed under Approved training, with this rule as the second fit.
- run-3: O13. [secondary: adopted, later, all] The most capable models may be used in AI R&D only after long delays, and fast recursive self-improvement is (approximately) banned. (p. 14) Also fits: Release gating.

### Chip production cap

- run-1: O15. [secondary: adopted, later, all] From 2032, AI chip (and robot) production is capped through cap-and-trade permits so that compute grows at most about 4x a year (doubling around every 6 months) until 2035, and more slowly after that. (p. 2)
- run-1: O20. [option: option, start, all] As an alternative plan, countries could agree to limit their GPU stock or flow, as in arms reduction agreements. (p. 55) Filed under Compute cap, with this rule as the second fit.
- run-2: O14. [secondary: adopted, later, all] From 2032 total AI chip (and robot) production is capped through tradable cap-and-trade permits so that global compute grows about 4x a year (doubling around every 6 months) until 2035 and more slowly after, with production concentrated in monitored special economic zones. (p. 65) Also fits: Price-based measures.
- run-2: O21. [option: option, start, all] Alternative GPU arms control: international agreements for countries to limit their GPU stock or flow, possibly by requiring a fixed fraction of GPUs to be turned off or used for non-AI purposes. (p. 55) Filed under Compute cap, with this rule as the second fit.
- run-3: O15. [secondary: adopted, later, all] From 2032, AI chip (and robot) production is capped through cap-and-trade permits at about 4x growth a year (doubling around every 6 months) until 2035, and slowed further after that, with AI-enabled industry restricted to monitored special economic zones. (p. 17)

### Price-based measures

- run-2: O14. [secondary: adopted, later, all] From 2032 total AI chip (and robot) production is capped through tradable cap-and-trade permits so that global compute grows about 4x a year (doubling around every 6 months) until 2035 and more slowly after, with production concentrated in monitored special economic zones. (p. 65) Filed under Chip production cap, with this rule as the second fit.

## Obligations filed under no pacing rule

- run-1: O1. [secondary] The US and China, and then third countries with significant compute, carry out a compute declaration and supply-chain records audit in which every major datacenter owner and major supply-chain company publicly declares its chip purchases and sales (initially companies whose purchases exceed 10k H100e) and lets the other side's auditors and inspectors in. (p. 1) Not itself a limit on pace: a declaration and register that brings compute under the deal so the pause and later limits can be checked.
- run-1: O2. [secondary] Before a deal, states (e.g. through intelligence agencies) track AI compute so that they know how much AI-relevant compute exists and which entities own it. (p. 1) Not itself a limit on pace: chip tracking so that compute cannot be left out of a later declaration and verification regime.
- run-1: O4. [secondary] While inference-only verification is being installed, parties power off 100% of small clusters (under 10K H100e) and 80% of all larger datacenters. (p. 1) Not itself a separate limit on pace: a temporary power-off that makes the training pause enforceable until verification devices are installed.
- run-1: O6. [secondary] Small datacenters and diffused AI compute (about 1% of AI datacenter compute) are subject to reporting requirements and measures to keep them out of covert projects. (p. 1) Not itself a limit on pace: a reporting duty that keeps small clusters from escaping the regime.
- run-1: O7. [secondary] Existing compute and new compute production are closely tracked and guarded from the deal onward, so that chips cannot be redirected to a covert project. (p. 1) Not itself a limit on pace: a control on chip flows that keeps compute under verification.
- run-1: O8. [secondary] AI companies stop recycling AI chips, and dead chips are stored or verifiably destroyed. (p. 8) Not itself a limit on pace: a control on chip disposal that closes a route to covert compute.
- run-1: O14. [secondary] Consortium countries let each other (and largely the public) see all AI research, with R&D carried out in datacenters built for SL5 weights security and verification integrity. (p. 11) Not itself a limit on pace: a transparency duty that makes the R&D rules checkable.
- run-1: O16. [secondary] Hardware R&D is restricted from 2031: hardware manufacturing stays under human oversight, and high-stakes hardware research is done in mutually verified labs under titration rules (safety cases, ad hoc rules, interpretability requirements and resource caps). (p. 2) A limit on pace that fits none of the rules: it slows improvement in chip design rather than training, chip numbers or releases. Suggested rule: Limits on hardware R&D.
- run-1: O17. [secondary] Frontier AI capabilities are scaled only up to the maximum level that control-based safety cases can support (top-human-expert level, reached in 2035) and then paused until alignment-based safety cases justify going further. (p. 2) A limit on pace that fits none of the rules: a ceiling on capability level, under which training for new skills continues, rather than a compute limit or a halt on all training. Suggested rule: Capability ceiling.
- run-1: O18. [secondary] The US and China build their new datacenters in third countries least secure against the rival (China's in Canada, America's in Mongolia) so that the compute would be destroyed if the deal dissolved (mutually assured compute destruction). (p. 13) Not itself a limit on pace: a deterrent that makes defection from the limits costly and so helps enforce them.
- run-2: O1. [secondary] The US, China and joining states require every major datacenter owner and supply-chain company (including fabs) to publicly declare their chip purchases and sales (initially companies with purchases above 10k H100e, within a year every company owning above 0.001% of world compute, about 2,800 H100e), covering existing compute, compute in transit and new production. (p. 8) Not itself a limit on pace: a declaration and register of chips that makes the training pause and later limits checkable.
- run-2: O4. [secondary] Smaller AI clusters (under about 10K H100e) face reporting requirements and spot checks, and all newly produced chips above AI-relevant performance thresholds must be sent to known locations under the verification measures. (p. 1) Not itself a limit on pace: reporting and controls on where chips go, so the pause and caps can be checked.
- run-2: O5. [secondary] Before a deal, states (through intelligence agencies) track how much AI-relevant compute exists and who owns it, and chips that die are stored or verifiably destroyed rather than recycled. (p. 1) Not itself a limit on pace: chip accounting so that compute cannot be hidden from the declaration and later limits.
- run-2: O6. [secondary] Verification R&D is funded before a deal, with about 80% of effort on a secure inference-only retrofit for 99% of world AI compute. (p. 1) Not itself a limit on pace: preparation that makes the training pause verifiable.
- run-2: O7. [secondary] Under Total Research Transparency, all frontier AI R&D (training and experiments) after the pause is done in newly built, mutually verified SL5 R&D datacenters, with the research visible to the other parties and the public. (p. 11) Not itself a limit on pace: a transparency and monitoring regime that makes the R&D rules checkable.
- run-2: O15. [secondary] Hardware progress is limited: human oversight of hardware manufacturing keeps chip design improvement at the historical Moore's-law pace, and from 2031 hardware R&D runs in mutually verified labs under titration rules (safety cases, ad-hoc rules, resource caps). (p. 64) A limit on pace that fits none of the rules: it slows chip design progress, not chip quantity, training or release. Suggested rule: Limits on hardware progress.
- run-2: O16. [secondary] The US and China build their new datacenters (and colocated fabs) in third countries where the rival can seize them (China's in Canada, America's in Mongolia, later in international waters), with mechanisms to destroy the compute if the deal breaks down. (p. 13) Not itself a limit on pace: mutually assured compute destruction that makes the deal enforceable by deterring defection.
- run-2: O17. [secondary] Products with unverified edge compute and unmonitored inference are allowed only within societal-scale caps allocated through cap-and-trade permits. (p. 2) Not itself a limit on pace: it caps compute that sits outside verification, keeping the regime checkable.
- run-2: O18. [secondary] AI companies are legally compelled to let regulator-selected third-party risk assessors evaluate them and interview their employees. (p. 56) Not itself a limit on pace: an assessment duty that supports the approval and safety-case regime.
- run-3: O1. [secondary] Before any deal, the US and China invest in compute accounting and tracking (e.g. by intelligence agencies) so that at least 99% of the world's AI compute is known to exist and who owns it is known. (p. 1) Not itself a limit on pace: pre-deal chip tracking that makes a later compute declaration and pause checkable.
- run-3: O2. [secondary] Every major datacenter owner and supply-chain company (including chip fabs) publicly declares its records of AI chip purchases and sales, covering existing compute, compute in transit and new production, starting with the US and China and extended to third countries with significant compute. (p. 1) Not itself a limit on pace: a declaration and register that brings compute under the verification regime.
- run-3: O3. [secondary] All new compute production is closely tracked, chips above set AI-relevant performance thresholds must go to known locations under the verification measures, and dead chips are stored or verifiably destroyed. (p. 1) Not itself a limit on pace: a control on where chips may go, so that the limits can be checked.
- run-3: O4. [secondary] Medium and large AI datacenters (>10K H100e) are retrofitted with inference-only verification, while the smaller clusters are kept under reporting requirements and measures against covert use. (p. 1) Not itself a limit on pace: coverage and reporting rules that make the training pause checkable.
- run-3: O7. [secondary] When training resumes, AI R&D is done only in newly built, mutually verified high-security (SL5) R&D clusters under Total Research Transparency, in which all AI research is visible to the other parties. (p. 1) Not itself a limit on pace: transparency and a verified location for R&D, which make the R&D rules checkable.
- run-3: O11. [secondary] The Consortium limits algorithmic (software) progress and steers companies so that most capability gains come from increasing training compute rather than new algorithms. (p. 10) A limit on pace (on software progress) that fits none of the rules. Suggested rule: Algorithmic progress limit.
- run-3: O14. [secondary] AI capabilities are scaled only up to the maximum level for which control-based safety cases can be made (top-human-expert level, from 2035) and then paused there until alignment-based safety cases are good enough. (p. 23) A limit on pace (a ceiling on capability, while training for new skills continues) that fits none of the rules. Suggested rule: Capability ceiling.
- run-3: O16. [secondary] Compute in edge devices and unmonitored inference that cannot be verified is allowed only under societal-scale caps traded through permits. (p. 2) Not itself a limit on frontier pace: a cap on unverified compute that keeps the regime checkable.
- run-3: O17. [secondary] AI hardware R&D is restricted: human oversight of hardware manufacturing keeps chip-design progress to the historical Moore's-law pace, and high-stakes hardware research is done in mutually verified labs under titration rules (safety cases, ad-hoc rules, resource caps). (p. 64) A limit on pace (of AI hardware progress) that fits none of the rules. Suggested rule: Hardware R&D limit.
- run-3: O19. [secondary] US and Chinese AI companies would be legally compelled to let third-party risk assessors, chosen by regulators, interview their employees and evaluate them. (p. 56) Not itself a limit on pace: an inspection duty that supports enforcing the risk thresholds.

## The verification the proposal names

### run-1

- The US and China, and then third countries with significant compute, carry out a compute declaration and supply-chain records audit in which every major datacenter owner and major supply-chain company publicly declares its chip purchases and sales (initially companies whose purchases exceed 10k H100e) and lets the other side's auditors and inspectors in. → inspectors sent to each other's infrastructure and public scrutiny of the declared lists by analysts
- Before a deal, states (e.g. through intelligence agencies) track AI compute so that they know how much AI-relevant compute exists and which entities own it. → ?
- For the rest of 2029, AI companies stop all AI R&D, including new training runs, experiments that involve training and in-process training runs, while existing models may still run inference. → inference-only verification retrofitted to datacenters: network taps sending traffic to recomputation servers that recompute a random sample of workloads
- While inference-only verification is being installed, parties power off 100% of small clusters (under 10K H100e) and 80% of all larger datacenters. → ?
- If no inference-only verification solution is ready, the parties either shut down the compute or rely on non-technical measures such as embedded auditors until a better solution is in place. → embedded auditors in each other's companies (as the alternative to shutdown)
- Small datacenters and diffused AI compute (about 1% of AI datacenter compute) are subject to reporting requirements and measures to keep them out of covert projects. → random spot checks
- Existing compute and new compute production are closely tracked and guarded from the deal onward, so that chips cannot be redirected to a covert project. → ?
- AI companies stop recycling AI chips, and dead chips are stored or verifiably destroyed. → ?
- When R&D resumes (from late 2029 and 2030), training and experiments run only in verified R&D clusters, where companies declare each workload with full transparency on code and algorithms and run it only after auditors approve it, starting with very small experiments. → auditors collect evidence through network taps and do random partial recomputation of workload packets
- R&D progress in the verified clusters is controlled by harsh compute caps plus ad hoc rules. → workload verification by network taps and random partial recomputation in the R&D clusters
- Companies must write safety cases for new AIs, and final training runs must pass evaluations verified for correctness and receive final model approval before the weights are moved to inference clusters for release. → evaluations verified for correctness by auditors in the R&D clusters
- The smartest models face long delays before they are cleared for use in AI R&D, are released to the public before internal use for AI research, and recursive self-improvement is (approximately) banned. → ?
- AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as particular new paradigms, are banned everywhere, so as to limit algorithmic progress. → total research transparency, which makes compliance visible to other countries and companies
- Consortium countries let each other (and largely the public) see all AI research, with R&D carried out in datacenters built for SL5 weights security and verification integrity. → R&D datacenters with SL5 verification integrity
- From 2032, AI chip (and robot) production is capped through cap-and-trade permits so that compute grows at most about 4x a year (doubling around every 6 months) until 2035, and more slowly after that. → centralising new production in monitored special economic zones
- Hardware R&D is restricted from 2031: hardware manufacturing stays under human oversight, and high-stakes hardware research is done in mutually verified labs under titration rules (safety cases, ad hoc rules, interpretability requirements and resource caps). → mutually verified research labs
- Frontier AI capabilities are scaled only up to the maximum level that control-based safety cases can support (top-human-expert level, reached in 2035) and then paused until alignment-based safety cases justify going further. → ?
- The US and China build their new datacenters in third countries least secure against the rival (China's in Canada, America's in Mongolia) so that the compute would be destroyed if the deal dissolved (mutually assured compute destruction). → ?
- As a less ambitious measure, the fraction of compute that AI companies spend on AI R&D could be limited (e.g. to 25%). → ?
- As an alternative plan, countries could agree to limit their GPU stock or flow, as in arms reduction agreements. → ?
- As an alternative plan (Plan S), all frontier AI capabilities progress could be halted worldwide for at least a few years, with AI research to find better algorithms banned. → tracking and monitoring of chips to verify they run no large training runs, and mutual human and AI auditors

### run-2

- The US, China and joining states require every major datacenter owner and supply-chain company (including fabs) to publicly declare their chip purchases and sales (initially companies with purchases above 10k H100e, within a year every company owning above 0.001% of world compute, about 2,800 H100e), covering existing compute, compute in transit and new production. → public scrutiny of the declarations by analysts, plus mutual on-site inspection and supply-chain records audits
- For the rest of 2029 all new AI training runs, including research experiments that involve training, are paused (in-process runs stopped), with datacenters allowed only to run existing models for inference, and only datacenters with agreed functioning verification may keep providing AI services. → inference-only verification devices (network taps and recomputation servers doing random partial recomputation) installed in each other's datacenters
- While the inference-only retrofit is rolled out, small clusters under 10K H100e are powered off entirely and 80% of the compute in larger datacenters is powered off. → ?
- Smaller AI clusters (under about 10K H100e) face reporting requirements and spot checks, and all newly produced chips above AI-relevant performance thresholds must be sent to known locations under the verification measures. → random spot checks of small datacenters
- Before a deal, states (through intelligence agencies) track how much AI-relevant compute exists and who owns it, and chips that die are stored or verifiably destroyed rather than recycled. → ?
- Verification R&D is funded before a deal, with about 80% of effort on a secure inference-only retrofit for 99% of world AI compute. → ?
- Under Total Research Transparency, all frontier AI R&D (training and experiments) after the pause is done in newly built, mutually verified SL5 R&D datacenters, with the research visible to the other parties and the public. → network taps collecting evidence and partial recomputation of packets in the R&D clusters
- When training resumes (from 2030), companies must declare every R&D workload in full and may run it only after auditors approve it against the agreed R&D rules. → auditors in the R&D clusters approve workloads, then sample and partially recompute them to check they match what was declared
- A model from a final training run may be released only after verified evaluations and final model approval, with companies required to present safety cases arguing that the model will not cause an irreversible catastrophe. → evaluations verified for correctness by auditors before release approval
- The smartest models are cleared for use in AI R&D only after long delays, so that models are released to the public before they are used internally for AI research. → ?
- AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new paradigm like continual learning, are banned everywhere. → total research transparency: research and regulatory decisions are visible to all other parties
- Algorithmic progress is limited by steering improvement towards training-compute scaling, using harsh compute caps on R&D experiments followed by ad-hoc research rules. → workload verification in the R&D clusters (network taps and partial recomputation by auditors)
- From 2035 the Consortium holds AI capabilities at the top-human-expert level, the most that control-based safety cases can support, until alignment-based safety cases justify going further (around 2040). → ?
- From 2032 total AI chip (and robot) production is capped through tradable cap-and-trade permits so that global compute grows about 4x a year (doubling around every 6 months) until 2035 and more slowly after, with production concentrated in monitored special economic zones. → centralising new production in monitored special economic zones to enforce the permits
- Hardware progress is limited: human oversight of hardware manufacturing keeps chip design improvement at the historical Moore's-law pace, and from 2031 hardware R&D runs in mutually verified labs under titration rules (safety cases, ad-hoc rules, resource caps). → mutual verification of hardware research in dedicated research labs
- The US and China build their new datacenters (and colocated fabs) in third countries where the rival can seize them (China's in Canada, America's in Mongolia, later in international waters), with mechanisms to destroy the compute if the deal breaks down. → ?
- Products with unverified edge compute and unmonitored inference are allowed only within societal-scale caps allocated through cap-and-trade permits. → ?
- AI companies are legally compelled to let regulator-selected third-party risk assessors evaluate them and interview their employees. → ?
- As a less ambitious interim measure, the fraction of compute AI companies spend on AI R&D could be limited. → ?
- Alternative Plan S: an indefinite global halt on frontier AI capabilities progress, with chips verified not to run large training runs and AI algorithms research banned. → human and AI auditors overseeing each other's AI projects
- Alternative GPU arms control: international agreements for countries to limit their GPU stock or flow, possibly by requiring a fixed fraction of GPUs to be turned off or used for non-AI purposes. → ?

### run-3

- Before any deal, the US and China invest in compute accounting and tracking (e.g. by intelligence agencies) so that at least 99% of the world's AI compute is known to exist and who owns it is known. → ?
- Every major datacenter owner and supply-chain company (including chip fabs) publicly declares its records of AI chip purchases and sales, covering existing compute, compute in transit and new production, starting with the US and China and extended to third countries with significant compute. → supply-chain records audit and in-country inspectors counting chips
- All new compute production is closely tracked, chips above set AI-relevant performance thresholds must go to known locations under the verification measures, and dead chips are stored or verifiably destroyed. → close tracking and guarding of existing compute and new production
- Medium and large AI datacenters (>10K H100e) are retrofitted with inference-only verification, while the smaller clusters are kept under reporting requirements and measures against covert use. → random spot checks of small datacenters
- From early 2029, AI companies stop all AI R&D, including all new training runs, in-process training runs and training experiments, for a temporary pause (the rest of 2029) while existing models keep running for inference. → inference-only verification retrofitted to datacenters (network taps and random partial recomputation); failing that, shutting compute down or embedded auditors
- While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) are powered off entirely and 80% of the compute in larger datacenters is powered off. → ?
- When training resumes, AI R&D is done only in newly built, mutually verified high-security (SL5) R&D clusters under Total Research Transparency, in which all AI research is visible to the other parties. → network taps collecting evidence and partial recomputation of workload packets in the R&D clusters
- AI companies must declare each R&D workload (code, algorithms) in full and may run it only after auditors check it against the R&D rules and approve it. → auditors collect evidence through network taps and randomly sample packets for partial recomputation
- Once R&D resumes, the speed of AI R&D is controlled with harsh compute caps on R&D (e.g. experiment compute caps) plus ad-hoc rules, with the overall compute cap possibly set lower to limit the verification burden. → workload verification: declared workloads checked against what is run, via network taps and partial recomputation
- AI training practices or research directions that a majority of nations (weighted by bargaining clout) agree are unsafe, such as continual learning, are banned everywhere. → total research transparency: other regulators see any country's research and respond
- The Consortium limits algorithmic (software) progress and steers companies so that most capability gains come from increasing training compute rather than new algorithms. → ?
- Before new AIs are approved, companies must give regulators safety cases (arguments that the AI will not cause an irreversible catastrophe), and final models need approval after verified evaluations before release to inference clusters. → evaluations of final training runs verified for correctness before final model approval for release
- The most capable models may be used in AI R&D only after long delays, and fast recursive self-improvement is (approximately) banned. → ?
- AI capabilities are scaled only up to the maximum level for which control-based safety cases can be made (top-human-expert level, from 2035) and then paused there until alignment-based safety cases are good enough. → ?
- From 2032, AI chip (and robot) production is capped through cap-and-trade permits at about 4x growth a year (doubling around every 6 months) until 2035, and slowed further after that, with AI-enabled industry restricted to monitored special economic zones. → production centralised in monitored special economic zones; new fabs built with mutual monitoring
- Compute in edge devices and unmonitored inference that cannot be verified is allowed only under societal-scale caps traded through permits. → ?
- AI hardware R&D is restricted: human oversight of hardware manufacturing keeps chip-design progress to the historical Moore's-law pace, and high-stakes hardware research is done in mutually verified labs under titration rules (safety cases, ad-hoc rules, resource caps). → mutually verified research labs for hardware R&D; inference refusals and monitoring on public deployment
- As a less ambitious incremental measure, the share of AI companies' compute spent on AI R&D (training and large experiments) could be limited (e.g. to 25%). → ?
- US and Chinese AI companies would be legally compelled to let third-party risk assessors, chosen by regulators, interview their employees and evaluate them. → ?

### On the site

- Pause frontier training after a joint US–China declaration → Chip tracking from the start, so that each side is confident the other hides less than about 1% of computing power
- Convert data centres above 10,000 H100-equivalents to run existing models only → Network taps that copy traffic, and recomputation of samples of the work
- Smaller sites report → Spot checks
- No release without verified evaluations → Third-party assessors chosen by both governments

## The three classifications

| | run-1 | run-2 | run-3 | On the site |
|----|----|----|----|----|
| How it handles physical compute | Kept with restrictions | Kept with restrictions | Kept with restrictions | Kept with restrictions |
| How it handles software progress | Restricted | Restricted | Restricted | Restricted |
| Who it binds | Agreement between states | Agreement between states | Agreement between states | Agreement between states |
