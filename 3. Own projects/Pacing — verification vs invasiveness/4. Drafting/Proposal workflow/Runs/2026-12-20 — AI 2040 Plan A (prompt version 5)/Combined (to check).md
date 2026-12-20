# AI 2040: Plan A: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 78 of 78 passages found word for word in the source.
- run-2.json: 52 of 52 passages found word for word in the source.
- run-3.json: 65 of 65 passages found word for word in the source.

Kind of text, as each run gave it: plan in phases; plan in phases; plan in phases.

## To look at first

- run-1.json, O16 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- Compute cap: raised as an option in 3 of 3 runs, and found as a rule in 3
- Training pause: raised as an option in 3 of 3 runs, and found as a rule in 3
- Price-based measures: found by 1 of 3 runs
- Price-based measures: found by 1 of 3 runs, not on the site for this proposal

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 3 of 3 runs | 0 of 3 runs | main limit |
| Training pause | 3 of 3 runs | 3 of 3 runs | main limit |
| Approved training | 3 of 3 runs | 0 of 3 runs | main limit |
| Release gating | 3 of 3 runs | 0 of 3 runs | also contains |
| Limits on AI improving AI | 3 of 3 runs | 0 of 3 runs | also contains |
| Chip production cap | 3 of 3 runs | 0 of 3 runs | also contains |
| Price-based measures | 1 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O14. [secondary: adopted, later, all] The speed of resumed R&D is controlled by harsh compute caps on research, combined with ad-hoc rules on what research is allowed. (p. 2) Also fits: Approved training.
- run-1: O22. [option: option, start, all] As a less ambitious incremental step, the fraction of compute that AI companies spend on AI R&D could be limited (for example to 25%). (p. 43) Raised as an option, so not counted.
- run-1: O25. [option: option, start, all] Under the alternative of GPU arms control, countries agree to limit their GPU stock or flow, a special case being that a fixed fraction of GPUs is turned off or kept to verifiable non-AI-R&D uses. (p. 55) Raised as an option, so not counted.
- run-2: O8. [secondary: adopted, later, all] The speed of R&D in the verified clusters is controlled by harsh compute caps plus ad-hoc rules on research. (p. 2) Also fits: Approved training.
- run-2: O16. [option: option, start, all] As an incremental pre-deal measure, the fraction of AI companies' compute spent on AI R&D could be limited (for example to 25%). (p. 43) Raised as an option, so not counted.
- run-2: O17. [option: option, start, all] As an alternative to Plan A, states could agree to limit their GPU stock or flow, analogous to arms reduction agreements. (p. 55) Raised as an option, so not counted.
- run-3: O11. [secondary: adopted, later, all] Resumed AI R&D is held to harsh compute caps (for example caps on experiment compute), supplemented by ad-hoc rules. (p. 2)
- run-3: O21. [option: option, start, all] As a less ambitious measure, AI companies could be limited in the fraction of their compute spent on AI R&D (training frontier models and large experiments). (p. 43) Raised as an option, so not counted.
- run-3: O23. [option: option, start, all] Under the alternative GPU arms control plan, countries agree to limit their GPU stock or flow (a special case being to switch off a fixed fraction of GPUs). (p. 55) Raised as an option, so not counted.

### Training pause

- run-1: O4. [main: adopted, start, all] For the rest of 2029 the parties pause all new AI training runs, including research experiments that involve training and in-process runs, while existing models may still be run for inference. (p. 7)
- run-1: O5. [main: adopted, start, all] While the inference-only retrofit is rolled out, all small clusters under 10K H100e are powered off completely and 80% of the compute in larger datacenters is powered off. (p. 1)
- run-1: O23. [secondary: conditional, start, all] If no inference-only verification solution is ready, the parties shut down compute (for example 90% of it) until better verification is available. (p. 1)
- run-1: O24. [option: option, start, all] Under the alternative Plan S, all frontier AI capabilities progress halts for at least a few years: chips are tracked and verified not to run large training runs, and research into better algorithms is banned. (p. 55) Raised as an option, so not counted.
- run-1: O17. [secondary: adopted, later, all] From 2035 AI capabilities are paused at the top-human-expert level, the maximum level for which solid control-based safety cases can be made, until alignment-based safety cases justify going further (in the scenario, 2040). (p. 23) Filed under Approved training, with this rule as the second fit.
- run-2: O3. [main: adopted, start, all] For the rest of 2029, all new training runs and R&D (including in-process training runs and experiments) are halted; existing datacenters may only run inference on existing models. (p. 7)
- run-2: O4. [main: adopted, start, all] While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) are powered off entirely and 80% of the compute in larger datacenters is powered off. (p. 1)
- run-2: O5. [secondary: conditional, start, all] If no inference-only verification solution is ready when the deal starts, the compute is to be shut down (or covered only by embedded auditors) until a better solution is in place. (p. 1)
- run-2: O18. [option: option, start, all] As an alternative (Plan S), all frontier AI capabilities progress could be halted for at least a few years, with large training runs barred and algorithmic research banned. (p. 55) Raised as an option, so not counted.
- run-3: O2. [main: adopted, start, all] For the rest of 2029, AI companies stop all AI R&D, including new training runs, research experiments that involve training and in-process training runs, while datacenters continue to run existing models for inference. (p. 7)
- run-3: O3. [main: adopted, start, all] While the inference-only verification is being installed, all small clusters (under 10K H100e) are powered off completely and all larger datacenters power off 80% of their compute. (p. 1)
- run-3: O22. [option: option, start, all] If inference-only verification is not ready, some fraction of AI compute (for example 90%) is shut down until better verification is ready. (p. 44) Raised as an option, so not counted.
- run-3: O24. [option: option, start, all] Under the alternative Plan S, AI research and development is halted worldwide for at least a few years: existing chips may run existing models but no large training runs, and research into better algorithms is banned. (p. 86) Raised as an option, so not counted.

### Approved training

- run-1: O9. [secondary: adopted, later, all] When training resumes (from 2030), training runs and experiments take place in verified R&D clusters, and each workload must be declared in full to auditors and approved by them before it runs, starting with only very small experiments. (p. 2)
- run-1: O12. [secondary: conditional, later, all] AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as continual learning in the example given, are banned everywhere. (p. 11)
- run-1: O17. [secondary: adopted, later, all] From 2035 AI capabilities are paused at the top-human-expert level, the maximum level for which solid control-based safety cases can be made, until alignment-based safety cases justify going further (in the scenario, 2040). (p. 23) Also fits: Training pause.
- run-1: O14. [secondary: adopted, later, all] The speed of resumed R&D is controlled by harsh compute caps on research, combined with ad-hoc rules on what research is allowed. (p. 2) Filed under Compute cap, with this rule as the second fit.
- run-2: O7. [secondary: adopted, later, all] After the pause, training and experiments resume only in verified R&D clusters, where companies must declare each workload with full code transparency and obtain auditors' approval before running it. (p. 1)
- run-2: O9. [secondary: conditional, later, all] AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new paradigm like continual learning, are banned everywhere. (p. 15) Also fits: Limits on AI improving AI.
- run-2: O8. [secondary: adopted, later, all] The speed of R&D in the verified clusters is controlled by harsh compute caps plus ad-hoc rules on research. (p. 2) Filed under Compute cap, with this rule as the second fit.
- run-2: O10. [secondary: adopted, later, all] Companies must write safety cases for new AIs, and final training runs must pass verified evaluations and receive model approval before release to inference clusters. (p. 14) Filed under Release gating, with this rule as the second fit.
- run-3: O8. [secondary: adopted, later, all] When R&D resumes (from 2030), frontier training and experiments run only in verified R&D clusters, where companies declare each workload with full transparency on code and algorithms and auditors must approve it before it runs. (p. 2)
- run-3: O15. [secondary: conditional, later, all] AI training practices and research directions that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new continual-learning paradigm, are banned everywhere. (p. 15)
- run-3: O13. [secondary: adopted, later, all] Companies must write safety cases for new AIs, and a model from a final training run may be released to the inference clusters only after verified evaluations and final model approval. (p. 14) Filed under Release gating, with this rule as the second fit.

### Release gating

- run-1: O15. [secondary: adopted, later, all] Companies must write safety cases arguing that their new AIs will not cause irreversible catastrophe, and a model from a final training run is released to inference clusters only after verified evaluations and final approval. (p. 14)
- run-1: O16. [secondary: adopted, later, all] The smartest models face long delays before being cleared for use in the highest-risk domains, especially AI R&D, so models are released to the public before being used internally for AI research. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.
- run-2: O10. [secondary: adopted, later, all] Companies must write safety cases for new AIs, and final training runs must pass verified evaluations and receive model approval before release to inference clusters. (p. 14) Also fits: Approved training.
- run-2: O11. [secondary: adopted, later, all] The smartest models face long delays before being cleared for use in the highest-risk domains, especially AI R&D, so they are released publicly before being used internally for AI research. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.
- run-3: O13. [secondary: adopted, later, all] Companies must write safety cases for new AIs, and a model from a final training run may be released to the inference clusters only after verified evaluations and final model approval. (p. 14) Also fits: Approved training.
- run-3: O14. [secondary: adopted, later, all] The smartest models face long delays before they are cleared for use in the highest-risk domains, especially AI R&D, and once deployed must be monitored by models from other providers. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O16. [secondary: adopted, later, all] The smartest models face long delays before being cleared for use in the highest-risk domains, especially AI R&D, so models are released to the public before being used internally for AI research. (p. 14) Also fits: Release gating.
- run-2: O11. [secondary: adopted, later, all] The smartest models face long delays before being cleared for use in the highest-risk domains, especially AI R&D, so they are released publicly before being used internally for AI research. (p. 14) Also fits: Release gating.
- run-2: O14. [secondary: adopted, later, part] Hardware manufacturing stays under human oversight and hardware R&D follows mutually verified titration rules, so chip design improves only at the historical Moore's-law pace. (p. 64)
- run-2: O9. [secondary: conditional, later, all] AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new paradigm like continual learning, are banned everywhere. (p. 15) Filed under Approved training, with this rule as the second fit.
- run-2: O18. [option: option, start, all] As an alternative (Plan S), all frontier AI capabilities progress could be halted for at least a few years, with large training runs barred and algorithmic research banned. (p. 55) Filed under Training pause, with this rule as the second fit.
- run-3: O14. [secondary: adopted, later, all] The smartest models face long delays before they are cleared for use in the highest-risk domains, especially AI R&D, and once deployed must be monitored by models from other providers. (p. 14) Also fits: Release gating.
- run-3: O24. [option: option, start, all] Under the alternative Plan S, AI research and development is halted worldwide for at least a few years: existing chips may run existing models but no large training runs, and research into better algorithms is banned. (p. 86) Filed under Training pause, with this rule as the second fit.

### Chip production cap

- run-1: O18. [secondary: adopted, later, all] From 2032 total AI chip (and robot) production is capped through cap-and-trade permits so that global compute grows about 4x per year until 2035 and more slowly afterwards (a US cap of 5 billion H100e in 2032), with new industrial capacity confined to monitored special economic zones. (p. 17) Also fits: Price-based measures.
- run-1: O25. [option: option, start, all] Under the alternative of GPU arms control, countries agree to limit their GPU stock or flow, a special case being that a fixed fraction of GPUs is turned off or kept to verifiable non-AI-R&D uses. (p. 55) Filed under Compute cap, with this rule as the second fit.
- run-2: O13. [secondary: adopted, later, all] From 2032, AI chip (compute) and robot production is capped at about 4x annual growth (doubling around every 6 months) through tradeable permits, with the compute cap tightened after 2035. (p. 2)
- run-2: O17. [option: option, start, all] As an alternative to Plan A, states could agree to limit their GPU stock or flow, analogous to arms reduction agreements. (p. 55) Filed under Compute cap, with this rule as the second fit.
- run-3: O18. [secondary: adopted, later, all] From 2032, AI chip (and robot) production is capped through tradeable permits sold to the highest bidder, limiting growth to about 4x a year (a doubling time of about 6 months) until 2035, with a harsher compute cap after that. (p. 2) Also fits: Price-based measures.
- run-3: O23. [option: option, start, all] Under the alternative GPU arms control plan, countries agree to limit their GPU stock or flow (a special case being to switch off a fixed fraction of GPUs). (p. 55) Filed under Compute cap, with this rule as the second fit.

### Price-based measures

- run-1: O21. [secondary: adopted, later, part] AI labour applied to persuasion is taxed heavily, at rates that make AI persuasion cost about as much as hiring human professionals (perhaps well above 1000x as AI labour gets cheaper). (p. 62)
- run-1: O18. [secondary: adopted, later, all] From 2032 total AI chip (and robot) production is capped through cap-and-trade permits so that global compute grows about 4x per year until 2035 and more slowly afterwards (a US cap of 5 billion H100e in 2032), with new industrial capacity confined to monitored special economic zones. (p. 17) Filed under Chip production cap, with this rule as the second fit.
- run-3: O18. [secondary: adopted, later, all] From 2032, AI chip (and robot) production is capped through tradeable permits sold to the highest bidder, limiting growth to about 4x a year (a doubling time of about 6 months) until 2035, with a harsher compute cap after that. (p. 2) Filed under Chip production cap, with this rule as the second fit.

## Obligations filed under no pacing rule

- run-1: O1. [secondary] Each major datacenter owner and its upstream suppliers, including chip fabs, must publicly declare major purchases and sales of AI chips (initially companies whose purchases exceed 10k H100e, and within a year every company owning above 0.001% of world compute, about 2,800 H100e), with the declaration extended to third countries with significant compute ownership or production. (p. 8) Not itself a limit on pace: a declaration that makes the pause and later limits checkable.
- run-1: O2. [secondary] All new AI chip production must be closely tracked, and every chip above set AI-relevant performance metrics must be sent to known locations under the verification measures. (p. 1) Not itself a limit on pace: a tracking and transfer control that keeps chips under verification.
- run-1: O3. [secondary] Dead chips must be stored or verifiably destroyed, and AI companies should be directed to stop recycling AI chips. (p. 8) Not itself a limit on pace: a control on the disposal and transfer of chips that closes a route to covert compute.
- run-1: O6. [secondary] Every major datacenter must accept inference-only verification devices (network taps and recomputation servers installed by the other party) on existing and new compute, and only datacenters agreed to have functioning verification may keep providing AI services. (p. 8) Not itself a limit on pace: the duty to host verification devices that makes the training pause checkable.
- run-1: O7. [secondary] Smaller clusters below the retrofit threshold (under 10K H100e) are kept track of and subject to measures to stop them being used in a covert project. (p. 1) Not itself a limit on pace: reporting and spot checks that make the regime enforceable for small clusters.
- run-1: O8. [secondary] Before a deal, states should invest in compute accounting and tracking (for example by intelligence agencies) to know how much AI-relevant compute exists and who owns it. (p. 1) Not itself a limit on pace: preparatory tracking that makes a later compute declaration checkable.
- run-1: O10. [secondary] Under Total Research Transparency, almost all AI research must be visible to the other parties and the public: algorithms are mandated to be open source and access to frontier model weights is mandated to be open, while publishing frontier weights is banned. (p. 10) Not itself a limit on pace: a transparency duty that makes bans and other R&D rules checkable by all parties.
- run-1: O11. [secondary] New R&D datacenters are placed where the rival can easily take them (US clusters in Mongolia, Chinese in Canada, later in international waters), with scorched-earth mechanisms and chips that need regular 'continue' messages, so that compute is destroyed if the deal dissolves. (p. 13) Not itself a limit on pace: an enforcement measure (mutually assured compute destruction) that removes the gain from breaking the deal.
- run-1: O13. [secondary] The Consortium limits algorithmic progress, steering companies so that most capability improvement comes from more training compute rather than from new algorithms. (p. 10) A limit on pace that fits none of the rules: it restricts software progress itself rather than compute, training approval, release or AI's use in research. Suggested rule: Limit on algorithmic progress.
- run-1: O19. [secondary] Human oversight is kept over hardware manufacturing so that chip design improvements stay at the historical Moore's-law pace, with hardware R&D done under titration rules in mutually verified labs. (p. 64) A limit on pace that fits none of the rules: it slows chip design progress, not the number of chips made or how they are used. Suggested rule: Limit on hardware progress.
- run-1: O20. [secondary] States agree to transparency requirements for AI-accelerated R&D in dual-use domains and prohibit military use of AIs significantly above the pre-deal capability level. (p. 65) A limit on pace that fits none of the rules: a standing ban on one use (military) of models above a capability level, rather than a test-based release gate. Suggested rule: Limits on military use of AI.
- run-2: O1. [secondary] Each major datacenter owner and chip supply-chain company (including fabs) must publicly declare its purchases and sales of AI chips, starting with companies whose purchases exceed 10k H100e, and let the other side's auditors and inspectors verify the records and chip counts. (p. 1) Not itself a limit on pace: a declaration register that makes the pause and later limits checkable.
- run-2: O2. [secondary] Existing and new AI chip production must be tracked and guarded from the deal onwards so it cannot be diverted to covert projects, and dead chips must be stored or verifiably destroyed. (p. 1) Not itself a limit on pace: chip tracking and custody that makes the limits enforceable.
- run-2: O6. [secondary] Under Total Research Transparency, consortium states let each other (and largely the public) see all AI research, conducted in verified R&D clusters. (p. 11) Not itself a limit on pace: a transparency duty that makes limits on research checkable.
- run-2: O12. [secondary] From 2035, AI capabilities are capped at the top-human-expert level, the maximum for which control-based safety cases hold, and kept there until alignment-based safety cases justify going further. (p. 23) A limit on pace that fits none of the rules: a ceiling on capability level while training within the level continues. Suggested rule: Capability ceiling.
- run-2: O15. [secondary] New datacenters are sited where the rival can seize them (China's in Canada, America's in Mongolia, later in international waters), with chips that need regular 'continue' messages from the great powers, so compute is destroyed if the deal dissolves. (p. 13) Not itself a limit on pace: mutually assured compute destruction makes the deal's limits enforceable.
- run-3: O1. [secondary] Major datacenter owners and supply-chain companies (including chip fabs) in the US, China and third countries publicly declare their records of AI chip purchases and sales, starting with companies whose purchases exceed 10k H100e, and let the other side's auditors and inspectors verify the records and chip counts. (p. 1) Not itself a limit on pace: a declaration and register that makes the limits checkable.
- run-3: O4. [secondary] Inference-only verification devices are retrofitted to about 99% of world AI datacenter compute (all medium and large datacenters above 10K H100e) and to any new compute coming online. (p. 1) Not itself a limit on pace: the monitoring that makes the training pause checkable.
- run-3: O5. [secondary] All new AI chip production is closely tracked and guarded, chips above set AI-relevance performance metrics must be sent to known locations under the verification measures, and dead chips are stored or verifiably destroyed. (p. 1) Not itself a limit on pace: tracking and control of chip flows that makes the limits enforceable.
- run-3: O6. [secondary] Small datacenters (under 10K H100e, about 1% of compute) that are not retrofitted face reporting requirements for chips above an A100 in AI performance and random spot checks, and intelligence looks for efforts to gather consumer compute. (p. 1) Not itself a limit on pace: a duty to report that keeps small clusters out of covert projects.
- run-3: O7. [secondary] Before the deal, the US and China track (for example through intelligence agencies) how much AI-relevant compute exists and which entities own it, so that it cannot be left out of a later declaration. (p. 1) Not itself a limit on pace: compute accounting that makes the later declaration and limits checkable.
- run-3: O9. [secondary] New R&D datacenters are built with SL5 security in third countries least defensible by their owner (US clusters in Mongolia, Chinese clusters in Canada), with scorched-earth mechanisms to destroy the compute if the deal breaks down. (p. 1) Not itself a limit on pace: mutual deterrence that makes the deal enforceable.
- run-3: O10. [secondary] Consortium countries let each other (and the public) see almost all AI research (Total Research Transparency), as the basis for agreeing to ban practices they dislike. (p. 11) Not itself a limit on pace: a transparency duty that makes limits on research checkable.
- run-3: O12. [secondary] AI capabilities are scaled only to the maximum level that control-based safety cases can support (top-human-expert level, reached in 2035) and then paused there until alignment-based safety cases make further scaling less risky than the deal itself. (p. 2) A limit on pace that fits none of the rules: a ceiling on capability level, while training for new skills and compute growth continue below it. Suggested rule: Capability ceiling.
- run-3: O16. [secondary] The Consortium limits algorithmic progress, steering things so that most capability improvement comes from more training compute rather than new paradigms. (p. 12) A limit on pace that fits none of the rules: a direct limit on the rate of software progress rather than on compute, training approval or releases. Suggested rule: Limit on algorithmic progress.
- run-3: O17. [secondary] From 2031, hardware R&D and other high-risk science are restricted: human oversight is kept over chip design so that Moore's law only continues at its historical pace, and high-stakes hardware research follows titration rules in mutually verified labs. (p. 64) A limit on pace that fits none of the rules: it slows progress in chip design rather than the number of chips made or used. Suggested rule: Limit on hardware progress.
- run-3: O19. [secondary] New AI-enabled industrial capacity, including chip and robot production, is confined to special economic zones under transparency and monitoring similar to the datacenters. (p. 2) Not itself a limit on pace: it makes the production cap enforceable.
- run-3: O20. [secondary] The cap-and-trade principle is extended to unverified edge compute and unmonitored inference, which are allowed only under societal-scale caps. (p. 2) Not itself a limit on pace: it caps compute that sits outside verification, so that the limits stay checkable.

## The verification the proposal names

### run-1

- Each major datacenter owner and its upstream suppliers, including chip fabs, must publicly declare major purchases and sales of AI chips (initially companies whose purchases exceed 10k H100e, and within a year every company owning above 0.001% of world compute, about 2,800 H100e), with the declaration extended to third countries with significant compute ownership or production. → inspectors and auditors from the other side audit the records and count the final chips
- All new AI chip production must be closely tracked, and every chip above set AI-relevant performance metrics must be sent to known locations under the verification measures. → new chips are subject to verification before being sent to the Consortium's secure datacenters
- Dead chips must be stored or verifiably destroyed, and AI companies should be directed to stop recycling AI chips. → ?
- For the rest of 2029 the parties pause all new AI training runs, including research experiments that involve training and in-process runs, while existing models may still be run for inference. → inference-only verification devices in datacenters that recompute a random sample of workloads against approved model weights
- While the inference-only retrofit is rolled out, all small clusters under 10K H100e are powered off completely and 80% of the compute in larger datacenters is powered off. → ?
- Every major datacenter must accept inference-only verification devices (network taps and recomputation servers installed by the other party) on existing and new compute, and only datacenters agreed to have functioning verification may keep providing AI services. → network taps redirect traffic to a recomputation server run by the other party, plus inspector sign-off
- Smaller clusters below the retrofit threshold (under 10K H100e) are kept track of and subject to measures to stop them being used in a covert project. → random spot checks
- Before a deal, states should invest in compute accounting and tracking (for example by intelligence agencies) to know how much AI-relevant compute exists and who owns it. → ?
- When training resumes (from 2030), training runs and experiments take place in verified R&D clusters, and each workload must be declared in full to auditors and approved by them before it runs, starting with only very small experiments. → auditors collect evidence through network taps and do random partial recomputation of workload packets
- Under Total Research Transparency, almost all AI research must be visible to the other parties and the public: algorithms are mandated to be open source and access to frontier model weights is mandated to be open, while publishing frontier weights is banned. → ?
- New R&D datacenters are placed where the rival can easily take them (US clusters in Mongolia, Chinese in Canada, later in international waters), with scorched-earth mechanisms and chips that need regular 'continue' messages, so that compute is destroyed if the deal dissolves. → ?
- AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as continual learning in the example given, are banned everywhere. → total research transparency makes research and regulatory decisions visible to all parties
- The Consortium limits algorithmic progress, steering companies so that most capability improvement comes from more training compute rather than from new algorithms. → ?
- The speed of resumed R&D is controlled by harsh compute caps on research, combined with ad-hoc rules on what research is allowed. → workload verification by network taps and partial recomputation; approval by teams of auditors in the R&D clusters
- Companies must write safety cases arguing that their new AIs will not cause irreversible catastrophe, and a model from a final training run is released to inference clusters only after verified evaluations and final approval. → safety cases scrutinised by the public, scientists, government auditors and rival companies; evaluations verified for correctness
- The smartest models face long delays before being cleared for use in the highest-risk domains, especially AI R&D, so models are released to the public before being used internally for AI research. → ?
- From 2035 AI capabilities are paused at the top-human-expert level, the maximum level for which solid control-based safety cases can be made, until alignment-based safety cases justify going further (in the scenario, 2040). → control techniques and safety cases must satisfy auditors
- From 2032 total AI chip (and robot) production is capped through cap-and-trade permits so that global compute grows about 4x per year until 2035 and more slowly afterwards (a US cap of 5 billion H100e in 2032), with new industrial capacity confined to monitored special economic zones. → production concentrated in tightly monitored special economic zones
- Human oversight is kept over hardware manufacturing so that chip design improvements stay at the historical Moore's-law pace, with hardware R&D done under titration rules in mutually verified labs. → mutually verified research labs checking that companies follow the hardware R&D titration rules
- States agree to transparency requirements for AI-accelerated R&D in dual-use domains and prohibit military use of AIs significantly above the pre-deal capability level. → inference monitoring and the auditing and detection infrastructure for covert projects
- AI labour applied to persuasion is taxed heavily, at rates that make AI persuasion cost about as much as hiring human professionals (perhaps well above 1000x as AI labour gets cheaper). → ?
- As a less ambitious incremental step, the fraction of compute that AI companies spend on AI R&D could be limited (for example to 25%). → ?
- If no inference-only verification solution is ready, the parties shut down compute (for example 90% of it) until better verification is available. → ?
- Under the alternative Plan S, all frontier AI capabilities progress halts for at least a few years: chips are tracked and verified not to run large training runs, and research into better algorithms is banned. → human and AI auditors overseeing each other's AI projects
- Under the alternative of GPU arms control, countries agree to limit their GPU stock or flow, a special case being that a fixed fraction of GPUs is turned off or kept to verifiable non-AI-R&D uses. → ?

### run-2

- Each major datacenter owner and chip supply-chain company (including fabs) must publicly declare its purchases and sales of AI chips, starting with companies whose purchases exceed 10k H100e, and let the other side's auditors and inspectors verify the records and chip counts. → public scrutiny of the declared list by analysts, plus mutual on-site inspection and supply-chain records audit
- Existing and new AI chip production must be tracked and guarded from the deal onwards so it cannot be diverted to covert projects, and dead chips must be stored or verifiably destroyed. → ?
- For the rest of 2029, all new training runs and R&D (including in-process training runs and experiments) are halted; existing datacenters may only run inference on existing models. → inference-only verification retrofit of datacenters (network taps feeding recomputation servers that check workloads are inference on approved models)
- While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) are powered off entirely and 80% of the compute in larger datacenters is powered off. → ?
- If no inference-only verification solution is ready when the deal starts, the compute is to be shut down (or covered only by embedded auditors) until a better solution is in place. → embedded auditors in each other's companies
- Under Total Research Transparency, consortium states let each other (and largely the public) see all AI research, conducted in verified R&D clusters. → network taps collecting evidence in R&D clusters with partial recomputation of packets
- After the pause, training and experiments resume only in verified R&D clusters, where companies must declare each workload with full code transparency and obtain auditors' approval before running it. → auditor approval of declared workloads, then evidence collection and random partial recomputation
- The speed of R&D in the verified clusters is controlled by harsh compute caps plus ad-hoc rules on research. → workload verification via network taps and partial recomputation; manual approval by auditors
- AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new paradigm like continual learning, are banned everywhere. → total research transparency, letting rival companies and third-party auditors notice violations
- Companies must write safety cases for new AIs, and final training runs must pass verified evaluations and receive model approval before release to inference clusters. → evaluations verified for correctness; third-party risk assessors picked by regulators
- The smartest models face long delays before being cleared for use in the highest-risk domains, especially AI R&D, so they are released publicly before being used internally for AI research. → ?
- From 2035, AI capabilities are capped at the top-human-expert level, the maximum for which control-based safety cases hold, and kept there until alignment-based safety cases justify going further. → ?
- From 2032, AI chip (compute) and robot production is capped at about 4x annual growth (doubling around every 6 months) through tradeable permits, with the compute cap tightened after 2035. → centralising new production in monitored special economic zones
- Hardware manufacturing stays under human oversight and hardware R&D follows mutually verified titration rules, so chip design improves only at the historical Moore's-law pace. → mutually verified research labs for high-stakes hardware research
- New datacenters are sited where the rival can seize them (China's in Canada, America's in Mongolia, later in international waters), with chips that need regular 'continue' messages from the great powers, so compute is destroyed if the deal dissolves. → ?
- As an incremental pre-deal measure, the fraction of AI companies' compute spent on AI R&D could be limited (for example to 25%). → ?
- As an alternative to Plan A, states could agree to limit their GPU stock or flow, analogous to arms reduction agreements. → ?
- As an alternative (Plan S), all frontier AI capabilities progress could be halted for at least a few years, with large training runs barred and algorithmic research banned. → chips tracked, monitored and verified not to run large training runs; mutual human and AI auditors

### run-3

- Major datacenter owners and supply-chain companies (including chip fabs) in the US, China and third countries publicly declare their records of AI chip purchases and sales, starting with companies whose purchases exceed 10k H100e, and let the other side's auditors and inspectors verify the records and chip counts. → inspectors from each side audit supply chain records and inspect infrastructure; analysts challenge anomalies
- For the rest of 2029, AI companies stop all AI R&D, including new training runs, research experiments that involve training and in-process training runs, while datacenters continue to run existing models for inference. → inference-only verification retrofit of datacenters (network taps feeding recomputation servers that recompute a random sample of workloads)
- While the inference-only verification is being installed, all small clusters (under 10K H100e) are powered off completely and all larger datacenters power off 80% of their compute. → ?
- Inference-only verification devices are retrofitted to about 99% of world AI datacenter compute (all medium and large datacenters above 10K H100e) and to any new compute coming online. → network taps, recomputation servers, physical guarding and monitoring
- All new AI chip production is closely tracked and guarded, chips above set AI-relevance performance metrics must be sent to known locations under the verification measures, and dead chips are stored or verifiably destroyed. → ?
- Small datacenters (under 10K H100e, about 1% of compute) that are not retrofitted face reporting requirements for chips above an A100 in AI performance and random spot checks, and intelligence looks for efforts to gather consumer compute. → random spot checks
- Before the deal, the US and China track (for example through intelligence agencies) how much AI-relevant compute exists and which entities own it, so that it cannot be left out of a later declaration. → ?
- When R&D resumes (from 2030), frontier training and experiments run only in verified R&D clusters, where companies declare each workload with full transparency on code and algorithms and auditors must approve it before it runs. → auditors collect evidence through network taps and do random partial recomputation of workload packets
- New R&D datacenters are built with SL5 security in third countries least defensible by their owner (US clusters in Mongolia, Chinese clusters in Canada), with scorched-earth mechanisms to destroy the compute if the deal breaks down. → ?
- Consortium countries let each other (and the public) see almost all AI research (Total Research Transparency), as the basis for agreeing to ban practices they dislike. → ?
- Resumed AI R&D is held to harsh compute caps (for example caps on experiment compute), supplemented by ad-hoc rules. → workload verification by network-tap evidence collection and partial recomputation of random packets
- AI capabilities are scaled only to the maximum level that control-based safety cases can support (top-human-expert level, reached in 2035) and then paused there until alignment-based safety cases make further scaling less risky than the deal itself. → ?
- Companies must write safety cases for new AIs, and a model from a final training run may be released to the inference clusters only after verified evaluations and final model approval. → evaluations verified for correctness by auditors
- The smartest models face long delays before they are cleared for use in the highest-risk domains, especially AI R&D, and once deployed must be monitored by models from other providers. → ?
- AI training practices and research directions that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new continual-learning paradigm, are banned everywhere. → total research transparency makes research and regulatory decisions visible to all
- The Consortium limits algorithmic progress, steering things so that most capability improvement comes from more training compute rather than new paradigms. → ?
- From 2031, hardware R&D and other high-risk science are restricted: human oversight is kept over chip design so that Moore's law only continues at its historical pace, and high-stakes hardware research follows titration rules in mutually verified labs. → inference refusals and monitoring; mutually verified research labs
- From 2032, AI chip (and robot) production is capped through tradeable permits sold to the highest bidder, limiting growth to about 4x a year (a doubling time of about 6 months) until 2035, with a harsher compute cap after that. → centralising production in monitored special economic zones
- New AI-enabled industrial capacity, including chip and robot production, is confined to special economic zones under transparency and monitoring similar to the datacenters. → ?
- The cap-and-trade principle is extended to unverified edge compute and unmonitored inference, which are allowed only under societal-scale caps. → ?
- As a less ambitious measure, AI companies could be limited in the fraction of their compute spent on AI R&D (training frontier models and large experiments). → ?
- If inference-only verification is not ready, some fraction of AI compute (for example 90%) is shut down until better verification is ready. → ?
- Under the alternative GPU arms control plan, countries agree to limit their GPU stock or flow (a special case being to switch off a fixed fraction of GPUs). → ?
- Under the alternative Plan S, AI research and development is halted worldwide for at least a few years: existing chips may run existing models but no large training runs, and research into better algorithms is banned. → chips tracked, monitored and verified; human and AI auditors oversee each other's AI projects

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
