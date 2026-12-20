# AI 2040: Plan A: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 66 of 66 passages found word for word in the source.
- run-2.json: 65 of 65 passages found word for word in the source.
- run-3.json: 52 of 52 passages found word for word in the source.

## To look at first

- Release gating: found by every run, marked as a main limit by 2 of 3
- Limits on AI improving AI: found by every run, marked as a main limit by 2 of 3
- Compute cap: found by 3 of 3 runs, not on the site for this proposal
- Approved training: found by 3 of 3 runs, not on the site for this proposal
- Limits on AI improving AI: found by 3 of 3 runs, not on the site for this proposal
- Chip production cap: found by 3 of 3 runs, not on the site for this proposal
- How it handles software progress: the site says "Not targeted directly", 3 of 3 runs say otherwise

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 3 of 3 runs | 3 of 3 runs | no |
| Training pause | 3 of 3 runs | 3 of 3 runs | main limit |
| Approved training | 3 of 3 runs | 3 of 3 runs | no |
| Release gating | 3 of 3 runs | 2 of 3 runs | main limit |
| Limits on AI improving AI | 3 of 3 runs | 2 of 3 runs | no |
| Chip production cap | 3 of 3 runs | 0 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O11. [main] AI R&D in the verified clusters is held to harsh compute caps (e.g. experiment compute caps), supplemented by ad-hoc rules, to control the speed of progress. (p. 2)
- run-2: O10. [main] The speed of AI R&D is controlled through harsh compute caps on R&D workloads (with ad-hoc rules on top), scaling capabilities mostly with hardware. (p. 2)
- run-3: O10. [main] AI R&D in the verified clusters must stay within harsh compute caps (supplemented by ad-hoc rules) set to control the speed of capability progress. (p. 2)
- run-3: O5. [secondary] While inference-only verification is being installed, small clusters (under 10K H100e) must be 100% powered off and larger datacenters 80% powered off. (p. 1) Filed under Training pause, with this rule as the second fit.

### Training pause

- run-1: O5. [main] For the rest of 2029, all new AI training runs, including research experiments that involve training, are paused; datacenters may only run inference on existing models. (p. 8)
- run-1: O7. [secondary] While the inference-only retrofit is rolled out, clusters under 10K H100e must be 100% powered off and larger datacenters 80% powered off. (p. 1)
- run-1: O14. From 2035 AI capabilities are paused at top-human-expert level, the maximum at which control-based safety cases hold, until alignment is solid enough to scale further (around 2040). (p. 23) Filed under none, with this rule as the second fit.
- run-2: O4. [main] For the rest of 2029, AI companies must stop all new training runs and training experiments, including in-process runs; datacenters may only run existing models (inference). (p. 8)
- run-2: O5. [secondary] While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) must be fully powered off and 80% of the compute in larger datacenters powered off. (p. 1)
- run-3: O4. [main] AI companies must immediately stop AI R&D, including new training runs, in-process training runs and research experiments that involve training, for a temporary pause (the rest of 2029) while existing models keep running for inference. (p. 7)
- run-3: O5. [secondary] While inference-only verification is being installed, small clusters (under 10K H100e) must be 100% powered off and larger datacenters 80% powered off. (p. 1) Also fits: Compute cap.

### Approved training

- run-1: O10. [main] When training and experiments resume, AI companies must declare each workload in full (code, algorithms) and may run it only after auditors approve it against the R&D rules. (p. 2)
- run-1: O12. [secondary] AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as the continual-learning direction in the example, are banned everywhere. (p. 15)
- run-1: O13. [main] Companies must write safety cases arguing their new AIs will not cause irreversible catastrophe, and capabilities may only be scaled as far as control-based safety cases reliably support. (p. 14) Also fits: Release gating.
- run-2: O9. [main] When R&D resumes, every declared workload must be approved by auditors in the R&D clusters before it runs; at first only very small experiments are approved, and major training runs only once the transparency measures are in place. (p. 2)
- run-2: O11. [main] Governments require companies to write safety cases arguing that their new AIs won't cause an irreversible catastrophe, which must withstand criticism before development proceeds. (p. 14) Also fits: Release gating.
- run-2: O13. [secondary] AI training practices or research directions that a majority of nations (weighted by bargaining clout) agree are unsafe are banned everywhere, as with the US-China ban on continual learning. (p. 15)
- run-3: O8. [main] When R&D resumes, AI R&D must run in purpose-built secure R&D clusters, where companies declare each workload with full transparency on code and algorithms and may run it only after auditors approve it. (p. 2)
- run-3: O11. [secondary] AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new continual-learning paradigm, must be banned everywhere. (p. 15)

### Release gating

- run-1: O15. [main] A model from a final training run may be released for deployment only after its evaluations are verified and it receives final approval, and only approved frontier models are deployed. (p. 2)
- run-1: O13. [main] Companies must write safety cases arguing their new AIs will not cause irreversible catastrophe, and capabilities may only be scaled as far as control-based safety cases reliably support. (p. 14) Filed under Approved training, with this rule as the second fit.
- run-1: O16. [main] The smartest models face long delays before being cleared for use in AI R&D, so companies release models to the public before using them internally for AI research. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.
- run-2: O16. [secondary] A model from a final training run may be released only after evaluations verified for correctness and final approval, and is then deployed only from secure inference-only clusters. (p. 2)
- run-2: O11. [main] Governments require companies to write safety cases arguing that their new AIs won't cause an irreversible catastrophe, which must withstand criticism before development proceeds. (p. 14) Filed under Approved training, with this rule as the second fit.
- run-3: O13. [main] Companies must submit safety cases (arguments that a new AI will not cause an irreversible catastrophe) and obtain approval, after verified evaluations, before a model is released. (p. 14)
- run-3: O14. [main] The most capable models may be used in the highest-risk domains, especially AI R&D, only after long delays and clearance under safety cases. (p. 14) Filed under Limits on AI improving AI, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O16. [main] The smartest models face long delays before being cleared for use in AI R&D, so companies release models to the public before using them internally for AI research. (p. 14) Also fits: Release gating.
- run-2: O15. [secondary] The smartest models must wait long delays before being cleared for use in the highest-risk domains, especially AI R&D, so models go to the public before they are used internally for AI research. (p. 14)
- run-3: O14. [main] The most capable models may be used in the highest-risk domains, especially AI R&D, only after long delays and clearance under safety cases. (p. 14) Also fits: Release gating.

### Chip production cap

- run-1: O18. [secondary] From 2032, total AI chip (compute) and robot production is capped at about 4x growth a year (doubling around every 6 months) through cap-and-trade production permits, with the compute cap made harsher after 2035. (p. 17)
- run-1: O20. Human oversight is kept over hardware manufacturing so that chip-design improvement stays at the historical Moore's-law pace, and hardware R&D is restricted by titration rules (safety cases, ad-hoc rules, resource caps). (p. 64) Filed under none, with this rule as the second fit.
- run-2: O18. [secondary] From 2032, total AI chip (and robot) production is capped at about 4x annual growth (doubling around every 6 months) until 2035 and more harshly after, with production permits sold and traded (US 2032 cap: 5 billion H100e). (p. 17) Also fits: Price-based measures.
- run-3: O16. [secondary] From 2032, total AI chip (compute) production must be capped, allowing global compute to grow about 4x per year until 2035 and more slowly afterwards, with the cap allocated through tradeable production permits (e.g. a US cap of 5 billion H100-equivalents in 2032). (p. 65)

### Price-based measures

- run-2: O18. [secondary] From 2032, total AI chip (and robot) production is capped at about 4x annual growth (doubling around every 6 months) until 2035 and more harshly after, with production permits sold and traded (US 2032 cap: 5 billion H100e). (p. 17) Filed under Chip production cap, with this rule as the second fit.

## Obligations filed under no pacing rule

- run-1: O1. Every major datacenter owner and supply-chain company (including chip fabs) in the US, China and joining third countries must publicly declare its records of AI chip purchases and sales and let the other side's auditors and inspectors verify them, starting with companies whose purchases exceed 10k H100e and, within a year, every company owning above 0.001% of world compute (~2,800 H100e). (p. 1) Not itself a limit on pace; it makes the limits checkable or enforceable.
- run-1: O2. From the declaration onward, existing compute and all new compute production must be closely tracked and guarded, and new chips above set AI-relevance performance thresholds must be sent to known locations covered by the verification measures. (p. 1) Not itself a limit on pace; it makes the limits checkable or enforceable.
- run-1: O3. Dead (decommissioned) AI chips must be stored or verifiably destroyed rather than leaving the accounted stock. (p. 8) Not itself a limit on pace; it makes the limits checkable or enforceable.
- run-1: O4. Before a deal, the US and China should invest in compute accounting and tracking (e.g. by intelligence agencies) so that at least 99% of the world's AI compute, and who owns it, is known and cannot be hidden from a future declaration. (p. 1) Not itself a limit on pace; it makes the limits checkable or enforceable.
- run-1: O6. Inference-only verification devices must be retrofitted to all medium and large AI datacenters (>10K H100e, ~99% of world AI compute) and to new compute coming online, and only datacenters agreed to have functioning verification may keep providing AI services. (p. 1) Not itself a limit on pace; it makes the limits checkable or enforceable.
- run-1: O8. Smaller clusters and diffused AI compute not covered by the retrofit (about 1% of world AI compute) must be kept track of, with measures to stop their use in a covert project. (p. 1) Not itself a limit on pace; it makes the limits checkable or enforceable.
- run-1: O9. Under Total Research Transparency, almost all AI research must be visible to the other parties and the public, and AI R&D must run in newly built, highly secure (SL5) R&D clusters under verification. (p. 11) Not itself a limit on pace; it makes the limits checkable or enforceable.
- run-1: O14. From 2035 AI capabilities are paused at top-human-expert level, the maximum at which control-based safety cases hold, until alignment is solid enough to scale further (around 2040). (p. 23) A limit on pace that fits none of the rules: a ceiling on capability level rather than on compute or on all training. Suggested rule: Capability ceiling.
- run-1: O17. Algorithmic (software) progress is to be limited, with regulations steering companies so that most capability gains come from more training compute rather than new algorithms. (p. 10) A limit on pace that fits none of the rules: it targets the rate of algorithmic progress itself. Suggested rule: Algorithmic progress limit.
- run-1: O19. AI-enabled industry, including new chip and robot production capacity, must be located in special economic zones subject to transparency and monitoring like the datacenters, and new fabs are built with mutual monitoring. (p. 2) Not itself a limit on pace; it makes the limits checkable or enforceable.
- run-1: O20. Human oversight is kept over hardware manufacturing so that chip-design improvement stays at the historical Moore's-law pace, and hardware R&D is restricted by titration rules (safety cases, ad-hoc rules, resource caps). (p. 64) A limit on pace that fits none of the rules: it slows hardware design progress rather than chip quantities or training. Suggested rule: Hardware progress limit.
- run-1: O21. New datacenters must be built where the rival can destroy them if the deal dissolves (China's in Canada, America's in Mongolia, later at sea), with chips that need regular 'continue' messages from each great power (Mutually Assured Compute Destruction). (p. 13) Not itself a limit on pace; it enforces the deal by making defection with the compute self-defeating.
- run-2: O1. Before the deal (2026-2028), the US and China track AI compute through their intelligence agencies so they know how much AI-relevant compute exists and who owns it, so it cannot be left out of a later declaration. (p. 1) Not itself a limit on pace: a tracking duty that makes the later declaration and limits checkable.
- run-2: O2. Every major datacenter owner and their upstream suppliers, including chip fabs, must publicly declare their major purchases and sales (initially companies buying over 10k H100e, within a year every company owning over 0.001% of world compute, about 2,800 H100e), with a supply chain audit extended to third countries. (p. 8) Not itself a limit on pace: a declaration and register that makes the pause and later limits checkable.
- run-2: O3. New compute production must be closely tracked and guarded, chips above set AI-relevance performance thresholds must go to known locations under the verification measures, and dead chips must be stored or verifiably destroyed. (p. 1) Not itself a limit on pace: a control on where chips go that keeps them under verification.
- run-2: O6. Datacenters must accept inference-only verification on existing and new compute, and only datacenters that both the US and China agree have functioning verification may keep providing AI services. (p. 8) Not itself a limit on pace: a duty to accept monitoring that makes the training pause checkable.
- run-2: O7. Smaller datacenters not retrofitted (under 10K H100e, about 1% of AI compute) are kept track of through reporting requirements and measures against their use in a covert project. (p. 1) Not itself a limit on pace: a reporting duty that makes the limits checkable for small clusters.
- run-2: O8. Under Total Research Transparency, almost all AI research must be visible to the other parties and the public, with AI companies declaring each workload they want to run with full transparency on code and algorithms, run in the verified R&D clusters. (p. 11) Not itself a limit on pace: a transparency and declaration duty that makes the R&D rules checkable.
- run-2: O12. From 2035 AI capabilities are paused at top-human-expert level, the maximum level at which control-based safety cases hold, until alignment is solved (around 2040). (p. 23) A limit on pace that fits none of the rules: a ceiling on capability level rather than on compute or training as such. Suggested rule: Capability ceiling.
- run-2: O14. The Consortium limits algorithmic (software) progress so that most capability improvement comes from scaling training compute rather than new algorithms. (p. 10) A limit on pace that fits none of the rules: it targets algorithmic progress directly rather than compute or AI's use in research. Suggested rule: Limit on algorithmic progress.
- run-2: O17. New datacenters are built where they can be destroyed if the deal dissolves (US clusters in Mongolia, Chinese in Canada, later in international waters), with mechanisms to destroy the compute and chips that need regular 'continue' messages from the great powers. (p. 13) Not itself a limit on pace: an enforcement measure that removes the gain from leaving the deal.
- run-2: O19. New AI-enabled industrial capacity, including AI compute production, is centralised in special economic zones under the same transparency and monitoring as the datacenters. (p. 2) Not itself a limit on pace: it concentrates production so the chip production cap can be enforced.
- run-2: O20. Unverified edge compute and unmonitored inference are capped at safe societal-scale levels under cap and trade. (p. 2) Not itself a limit on pace: it limits compute that sits outside verification, keeping the regime checkable.
- run-2: O21. Human oversight is kept over hardware manufacturing so that chip design improvements are held to the historical pace of Moore's law, with hardware R&D subject to titration rules. (p. 64) A limit on pace that fits none of the rules: it slows chip design improvement rather than the number of chips made. Suggested rule: Limit on hardware design progress.
- run-3: O1. Major datacenter owners and chip supply-chain companies (initially those whose purchases exceed 10k H100e, about $100M) must publicly declare their chip purchases and sales and let auditors and inspectors from the other side verify the records and count the chips. (p. 1) Not itself a limit on pace: a declaration and register that makes the pause and later limits checkable.
- run-3: O2. Before a deal, states (e.g. through intelligence agencies) must track how much AI-relevant compute exists in the world and which entities own it. (p. 1) Not itself a limit on pace: compute accounting that keeps chips from being hidden from a later declaration.
- run-3: O3. All new compute production must be closely tracked, and chips above certain AI-relevance performance metrics must be sent to known locations where they fall under the verification measures. (p. 1) Not itself a limit on pace: a control on chip flows that keeps all capable chips under verification.
- run-3: O6. Inference-only verification devices must be installed on existing compute (medium and large datacenters above 10K H100e, about 99% of world AI compute) and on any new compute coming online. (p. 1) Not itself a limit on pace: the monitoring regime that makes the training pause checkable.
- run-3: O7. Smaller datacenters below the retrofit threshold (about 1% of compute) must be kept under watch, with reporting requirements, so they cannot be used in a covert project. (p. 1) Not itself a limit on pace: reporting duties that keep small clusters out of covert projects.
- run-3: O9. Consortium states must let each other (and largely the public) see all AI research: algorithms are mandated to be open source and access to frontier model weights is mandated to be open for evaluation, while weights themselves may not be published. (p. 11) Not itself a limit on pace: a transparency duty that makes the research rules checkable.
- run-3: O12. Regulation must limit algorithmic progress, steering companies so that most capability improvement comes from more training compute rather than from new algorithms that diffuse easily. (p. 10) A limit on pace that fits none of the rules: it targets the rate of algorithmic progress, not compute, training approval or release. Suggested rule: Algorithmic progress limit.
- run-3: O15. From 2035, AI capabilities must be held (paused) at the highest level for which control-based safety cases are solid, top-human-expert level, until alignment-based safety cases justify scaling further (around 2040). (p. 23) A limit on pace that fits none of the rules: a ceiling defined by capability level rather than compute, training approval or release tests. Suggested rule: Capability ceiling.
- run-3: O17. AI-enabled industry, including compute production, must be confined to special economic zones subject to transparency and monitoring like the datacenters. (p. 17) Not itself a limit on pace: a location and monitoring requirement that makes the production cap enforceable.
- run-3: O18. Hardware manufacturing and hardware R&D must stay under human oversight and mutually verified titration rules, so that chip design improves only at about the historical (Moore's law) pace. (p. 64) A limit on pace that fits none of the rules: it slows chip design progress rather than chip quantity or training. Suggested rule: Hardware progress limit.
- run-3: O19. New datacenters must be built in third-party countries least defensible by their owner (US in Mongolia, China in Canada), with chips that need regular 'continue' messages from each great power, so that compute is destroyed if the deal dissolves. (p. 13) Not itself a limit on pace: a deterrence mechanism (mutually assured compute destruction) that makes the limits enforceable.

## The verification the proposal names

### run-1

- Every major datacenter owner and supply-chain company (including chip fabs) in the US, China and joining third countries must publicly declare its records of AI chip purchases and sales and let the other side's auditors and inspectors verify them, starting with companies whose purchases exceed 10k H100e and, within a year, every company owning above 0.001% of world compute (~2,800 H100e). → public scrutiny of the declarations by analysts, and on-site inspection and audit of records and chip counts by the rival power's inspectors
- From the declaration onward, existing compute and all new compute production must be closely tracked and guarded, and new chips above set AI-relevance performance thresholds must be sent to known locations covered by the verification measures. → monitoring and accounting of all sources of new compute production
- Dead (decommissioned) AI chips must be stored or verifiably destroyed rather than leaving the accounted stock. → verified destruction (method not described)
- Before a deal, the US and China should invest in compute accounting and tracking (e.g. by intelligence agencies) so that at least 99% of the world's AI compute, and who owns it, is known and cannot be hidden from a future declaration. → ?
- For the rest of 2029, all new AI training runs, including research experiments that involve training, are paused; datacenters may only run inference on existing models. → inference-only verification: network taps send datacenter traffic to recomputation servers installed by the other party, which recompute a random sample of workloads against approved model weights
- Inference-only verification devices must be retrofitted to all medium and large AI datacenters (>10K H100e, ~99% of world AI compute) and to new compute coming online, and only datacenters agreed to have functioning verification may keep providing AI services. → inspectors from both countries sign off on the installed devices
- While the inference-only retrofit is rolled out, clusters under 10K H100e must be 100% powered off and larger datacenters 80% powered off. → ?
- Smaller clusters and diffused AI compute not covered by the retrofit (about 1% of world AI compute) must be kept track of, with measures to stop their use in a covert project. → random spot checks
- Under Total Research Transparency, almost all AI research must be visible to the other parties and the public, and AI R&D must run in newly built, highly secure (SL5) R&D clusters under verification. → network taps collect evidence and partial recomputation checks the workload packets in the R&D clusters
- When training and experiments resume, AI companies must declare each workload in full (code, algorithms) and may run it only after auditors approve it against the R&D rules. → workload verification: auditors log the workload through network taps and randomly recompute packets to check it matches the declaration
- AI R&D in the verified clusters is held to harsh compute caps (e.g. experiment compute caps), supplemented by ad-hoc rules, to control the speed of progress. → workload verification that declared workloads match what is run (network taps and partial recomputation)
- AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as the continual-learning direction in the example, are banned everywhere. → research transparency lets other regulators see what each country's companies do
- Companies must write safety cases arguing their new AIs will not cause irreversible catastrophe, and capabilities may only be scaled as far as control-based safety cases reliably support. → scrutiny of the safety cases by the public, scientists, government auditors and rival companies
- From 2035 AI capabilities are paused at top-human-expert level, the maximum at which control-based safety cases hold, until alignment is solid enough to scale further (around 2040). → ?
- A model from a final training run may be released for deployment only after its evaluations are verified and it receives final approval, and only approved frontier models are deployed. → evaluations verified for correctness before release approval
- The smartest models face long delays before being cleared for use in AI R&D, so companies release models to the public before using them internally for AI research. → ?
- Algorithmic (software) progress is to be limited, with regulations steering companies so that most capability gains come from more training compute rather than new algorithms. → research transparency, which makes compliance with regulations easier to verify
- From 2032, total AI chip (compute) and robot production is capped at about 4x growth a year (doubling around every 6 months) through cap-and-trade production permits, with the compute cap made harsher after 2035. → monitoring of production concentrated in special economic zones
- AI-enabled industry, including new chip and robot production capacity, must be located in special economic zones subject to transparency and monitoring like the datacenters, and new fabs are built with mutual monitoring. → transparency and monitoring schemes like those on the datacenters
- Human oversight is kept over hardware manufacturing so that chip-design improvement stays at the historical Moore's-law pace, and hardware R&D is restricted by titration rules (safety cases, ad-hoc rules, resource caps). → high-stakes hardware research done in mutually verified research labs
- New datacenters must be built where the rival can destroy them if the deal dissolves (China's in Canada, America's in Mongolia, later at sea), with chips that need regular 'continue' messages from each great power (Mutually Assured Compute Destruction). → ?

### run-2

- Before the deal (2026-2028), the US and China track AI compute through their intelligence agencies so they know how much AI-relevant compute exists and who owns it, so it cannot be left out of a later declaration. → ?
- Every major datacenter owner and their upstream suppliers, including chip fabs, must publicly declare their major purchases and sales (initially companies buying over 10k H100e, within a year every company owning over 0.001% of world compute, about 2,800 H100e), with a supply chain audit extended to third countries. → inspectors and auditors from each side check the records and count the chips; analysts challenge anomalies in the public list
- New compute production must be closely tracked and guarded, chips above set AI-relevance performance thresholds must go to known locations under the verification measures, and dead chips must be stored or verifiably destroyed. → monitoring of all potential sources of new compute
- For the rest of 2029, AI companies must stop all new training runs and training experiments, including in-process runs; datacenters may only run existing models (inference). → inference-only verification devices (network taps and recomputation servers) installed in each other's datacenters, randomly recomputing a sample of workloads
- While the inference-only retrofit is rolled out, all small clusters (under 10K H100e) must be fully powered off and 80% of the compute in larger datacenters powered off. → ?
- Datacenters must accept inference-only verification on existing and new compute, and only datacenters that both the US and China agree have functioning verification may keep providing AI services. → inspectors from both countries sign off on the installed verification devices
- Smaller datacenters not retrofitted (under 10K H100e, about 1% of AI compute) are kept track of through reporting requirements and measures against their use in a covert project. → random spot checks
- Under Total Research Transparency, almost all AI research must be visible to the other parties and the public, with AI companies declaring each workload they want to run with full transparency on code and algorithms, run in the verified R&D clusters. → auditors collect evidence through network taps and randomly recompute packets to check that declared workloads match what is run
- When R&D resumes, every declared workload must be approved by auditors in the R&D clusters before it runs; at first only very small experiments are approved, and major training runs only once the transparency measures are in place. → auditors in the R&D clusters approve workloads, then verify by network-tap evidence and partial recomputation
- The speed of AI R&D is controlled through harsh compute caps on R&D workloads (with ad-hoc rules on top), scaling capabilities mostly with hardware. → workload approval against the rules and workload verification by auditors
- Governments require companies to write safety cases arguing that their new AIs won't cause an irreversible catastrophe, which must withstand criticism before development proceeds. → safety cases scrutinised by the public, scientists, government auditors and rival companies
- From 2035 AI capabilities are paused at top-human-expert level, the maximum level at which control-based safety cases hold, until alignment is solved (around 2040). → control techniques must satisfy auditors
- AI training practices or research directions that a majority of nations (weighted by bargaining clout) agree are unsafe are banned everywhere, as with the US-China ban on continual learning. → total research transparency makes research and regulatory decisions visible to all
- The Consortium limits algorithmic (software) progress so that most capability improvement comes from scaling training compute rather than new algorithms. → ?
- The smartest models must wait long delays before being cleared for use in the highest-risk domains, especially AI R&D, so models go to the public before they are used internally for AI research. → ?
- A model from a final training run may be released only after evaluations verified for correctness and final approval, and is then deployed only from secure inference-only clusters. → evaluations verified for correctness before final approval
- New datacenters are built where they can be destroyed if the deal dissolves (US clusters in Mongolia, Chinese in Canada, later in international waters), with mechanisms to destroy the compute and chips that need regular 'continue' messages from the great powers. → ?
- From 2032, total AI chip (and robot) production is capped at about 4x annual growth (doubling around every 6 months) until 2035 and more harshly after, with production permits sold and traded (US 2032 cap: 5 billion H100e). → monitoring of the special economic zones where production is concentrated
- New AI-enabled industrial capacity, including AI compute production, is centralised in special economic zones under the same transparency and monitoring as the datacenters. → tight monitoring of the zones
- Unverified edge compute and unmonitored inference are capped at safe societal-scale levels under cap and trade. → ?
- Human oversight is kept over hardware manufacturing so that chip design improvements are held to the historical pace of Moore's law, with hardware R&D subject to titration rules. → inference refusals and monitoring, and mutually verified research labs for high-stakes hardware research

### run-3

- Major datacenter owners and chip supply-chain companies (initially those whose purchases exceed 10k H100e, about $100M) must publicly declare their chip purchases and sales and let auditors and inspectors from the other side verify the records and count the chips. → supply-chain record audit, analysts challenging anomalies and on-site inspectors
- Before a deal, states (e.g. through intelligence agencies) must track how much AI-relevant compute exists in the world and which entities own it. → ?
- All new compute production must be closely tracked, and chips above certain AI-relevance performance metrics must be sent to known locations where they fall under the verification measures. → ?
- AI companies must immediately stop AI R&D, including new training runs, in-process training runs and research experiments that involve training, for a temporary pause (the rest of 2029) while existing models keep running for inference. → inference-only verification: network taps and recomputation servers doing random partial recomputation in each datacenter
- While inference-only verification is being installed, small clusters (under 10K H100e) must be 100% powered off and larger datacenters 80% powered off. → ?
- Inference-only verification devices must be installed on existing compute (medium and large datacenters above 10K H100e, about 99% of world AI compute) and on any new compute coming online. → network taps and verification servers performing random partial recomputation, installed by the other party
- Smaller datacenters below the retrofit threshold (about 1% of compute) must be kept under watch, with reporting requirements, so they cannot be used in a covert project. → random spot checks
- When R&D resumes, AI R&D must run in purpose-built secure R&D clusters, where companies declare each workload with full transparency on code and algorithms and may run it only after auditors approve it. → auditors collect evidence through network taps and recompute random samples of workload packets
- Consortium states must let each other (and largely the public) see all AI research: algorithms are mandated to be open source and access to frontier model weights is mandated to be open for evaluation, while weights themselves may not be published. → scrutiny by rival companies, third-party auditors and the public
- AI R&D in the verified clusters must stay within harsh compute caps (supplemented by ad-hoc rules) set to control the speed of capability progress. → workload verification through network taps and partial recomputation, with workload approval by auditors in the R&D clusters
- AI training practices that a majority of nations (weighted by bargaining clout) agree are unsafe, such as a new continual-learning paradigm, must be banned everywhere. → research transparency makes each country's research and regulatory decisions visible to the others
- Regulation must limit algorithmic progress, steering companies so that most capability improvement comes from more training compute rather than from new algorithms that diffuse easily. → ?
- Companies must submit safety cases (arguments that a new AI will not cause an irreversible catastrophe) and obtain approval, after verified evaluations, before a model is released. → verified evaluations before final model approval for release
- The most capable models may be used in the highest-risk domains, especially AI R&D, only after long delays and clearance under safety cases. → ?
- From 2035, AI capabilities must be held (paused) at the highest level for which control-based safety cases are solid, top-human-expert level, until alignment-based safety cases justify scaling further (around 2040). → ?
- From 2032, total AI chip (compute) production must be capped, allowing global compute to grow about 4x per year until 2035 and more slowly afterwards, with the cap allocated through tradeable production permits (e.g. a US cap of 5 billion H100-equivalents in 2032). → production centralised in monitored special economic zones and new fabs built with mutual monitoring
- AI-enabled industry, including compute production, must be confined to special economic zones subject to transparency and monitoring like the datacenters. → ?
- Hardware manufacturing and hardware R&D must stay under human oversight and mutually verified titration rules, so that chip design improves only at about the historical (Moore's law) pace. → mutual verification in dedicated research labs
- New datacenters must be built in third-party countries least defensible by their owner (US in Mongolia, China in Canada), with chips that need regular 'continue' messages from each great power, so that compute is destroyed if the deal dissolves. → ?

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
