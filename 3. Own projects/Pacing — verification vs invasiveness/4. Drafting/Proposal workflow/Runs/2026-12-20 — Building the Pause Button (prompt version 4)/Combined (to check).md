# Building the Pause Button: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 51 of 51 passages found word for word in the source.
- run-2.json: 45 of 45 passages found word for word in the source.
- run-3.json: 51 of 51 passages found word for word in the source.

## To look at first

- run-2.json, O5 (Release gating): marked as adopted, and a passage has a word such as "could" or "may"
- Compute cap: raised as an option in 1 of 3 runs, and found as a rule in 3
- Approved training: raised as an option in 2 of 3 runs, and found as a rule in 1
- Release gating: raised as an option in 1 of 3 runs, and found as a rule in 2
- Training pause: found by 1 of 3 runs
- Approved training: found by 1 of 3 runs
- Release gating: found by 2 of 3 runs
- Compute cap: found by 3 of 3 runs, not on the site for this proposal
- Approved training: found by 1 of 3 runs, not on the site for this proposal
- Release gating: found by 2 of 3 runs, not on the site for this proposal
- Chip production cap: found by 3 of 3 runs, not on the site for this proposal

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 3 of 3 runs | 3 of 3 runs | no |
| Training pause | 1 of 3 runs | 0 of 3 runs | main limit |
| Approved training | 1 of 3 runs | 1 of 3 runs | no |
| Release gating | 2 of 3 runs | 0 of 3 runs | no |
| Limits on AI improving AI | 0 of 3 runs | 0 of 3 runs | no |
| Chip production cap | 3 of 3 runs | 3 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O1. [main: adopted, start, all] No AI training run may exceed a predefined critical compute threshold measured in FLOP (an initial ceiling such as 10^25 FLOP is cited as an example), with the threshold revised regularly by an expert panel or regulators; training below it continues. (p. 3)
- run-1: O2. [secondary: adopted, later, all] A governance body would define allowable FLOP thresholds and certify hardware designs with tamper-proof FLOP caps (built into new chips or retrofitted) that automatically halt or shut down a training run once it would exceed its authorized compute limit. (p. 9)
- run-1: O5. [main: adopted, start, all] International or national regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chipmakers would build hardware enforcing them, and data centers would be certified as compliant, capping the compute concentrated in any single training run. (p. 12)
- run-1: O3. [main: adopted, start, all] A central authority (national regulator or treaty body) would set FLOP quotas and issue time-limited licenses so that each chip has a finite compute budget, after which its users must obtain a renewed license, so training above a certain scale needs renewed external approval. (p. 11) Filed under Approved training, with this rule as the second fit.
- run-2: O1. [main: adopted, start, all] No AI training run may exceed an agreed compute (FLOP) threshold, which an expert panel or regulator revises regularly to account for algorithmic progress. (p. 4) Also fits: Training pause.
- run-2: O2. [secondary: adopted, later, all] AI chips must carry tamper-proof hardware FLOP caps, with thresholds set and hardware designs certified by a governance body, that automatically halt or shut down operations once the threshold is reached. (p. 9)
- run-2: O3. [main: adopted, start, all] Chips must have a finite licensed compute budget (FLOP quota) under offline licensing, after which users need a renewed licence from a central authority, which can deny renewals. (p. 11) Also fits: Approved training.
- run-2: O4. [main: adopted, start, all] Regulators must mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, with chips built to enforce them and data centres certified as compliant. (p. 12)
- run-3: O1. [main: adopted, start, all] Training runs above an agreed compute threshold (the paper cites 10^25 FLOP as an example initial ceiling) are to be halted worldwide, with the threshold revised over time, while smaller training continues. (p. 3)
- run-3: O2. [option: option, later, all] AI chips are to carry tamper-proof FLOP caps that count compute and automatically halt operations once a predefined threshold is reached, with a governance body defining the allowable thresholds, certifying hardware designs and authorising firmware updates. (p. 9) Raised as an option, so not counted.
- run-3: O4. [option: option, start, all] Regulators are to mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware, with chipmakers building hardware that enforces them and data centres certified as compliant. (p. 12) Raised as an option, so not counted.
- run-3: O3. [option: option, start, all] Chips are to have a finite FLOP budget under offline licensing, so that once the budget is used their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which may deny renewal. (p. 11) Filed under Approved training, with this rule as the second fit.

### Training pause

- run-1: O4. [secondary: conditional, start, part] The licensing authority may deny license renewals in high-risk contexts (e.g. a chip moved to a prohibited jurisdiction or linked to a disallowed actor), halting compute-intensive AI development on the affected chips. (p. 12)
- run-2: O1. [main: adopted, start, all] No AI training run may exceed an agreed compute (FLOP) threshold, which an expert panel or regulator revises regularly to account for algorithmic progress. (p. 4) Filed under Compute cap, with this rule as the second fit.

### Approved training

- run-1: O3. [main: adopted, start, all] A central authority (national regulator or treaty body) would set FLOP quotas and issue time-limited licenses so that each chip has a finite compute budget, after which its users must obtain a renewed license, so training above a certain scale needs renewed external approval. (p. 11) Also fits: Compute cap.
- run-1: O10. [option: option, start, part] Access to the levels of compute needed to train frontier AI systems could be restricted to verified and approved users by tying KYC to a compute licensing regime. (p. 18) Raised as an option, so not counted.
- run-2: O3. [main: adopted, start, all] Chips must have a finite licensed compute budget (FLOP quota) under offline licensing, after which users need a renewed licence from a central authority, which can deny renewals. (p. 11) Filed under Compute cap, with this rule as the second fit.
- run-3: O3. [option: option, start, all] Chips are to have a finite FLOP budget under offline licensing, so that once the budget is used their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which may deny renewal. (p. 11) Raised as an option, so not counted.

### Release gating

- run-1: O6. [secondary: adopted, later, part] Large-scale or high-risk training must use chips with model locking that encrypt model weights, so the trained model cannot be deployed or transferred without a decryption key granted by an oversight body after assessing its risks. (p. 13)
- run-2: O5. [secondary: adopted, later, part] Large-scale or high-risk training must be done on chips that encrypt model weights, so that a model cannot be deployed or transferred until an oversight body has assessed its risks and issued a decryption key. (p. 13)
- run-3: O5. [option: option, later, part] Large-scale or high-risk training is to be done only on chips that encrypt model weights, so that a trained model cannot be deployed or transferred until an oversight body that assesses its risks grants the decryption key. (p. 13) Raised as an option, so not counted.

### Chip production cap

- run-1: O12. [main: adopted, start, all] Countries or blocs would allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated through an international agreement, and chipmakers would need a license to manufacture above defined thresholds. (p. 20)
- run-2: O10. [main: adopted, start, all] States must cap the production of high-performance AI chips through quotas allocated to domestic manufacturers under an international agreement, with a licence needed to manufacture above defined thresholds. (p. 20)
- run-3: O10. [main: adopted, start, all] Countries or blocs are to allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, with chipmakers needing a licence to manufacture above defined thresholds. (p. 20)

## Obligations filed under no pacing rule

- run-1: O7. [secondary] Firms making chip tools, components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of regulated components (e.g. EUV lithography systems, EDA software, HBM packaging equipment), coordinated by an international oversight body. (p. 15) Not itself a limit on pace: a register and declaration duty that makes chip production limits checkable.
- run-1: O8. [secondary] All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. (p. 17) Not itself a limit on pace: a register and reporting duty.
- run-1: O9. [secondary] Large-scale cloud compute providers must apply Know Your Customer checks to users above defined compute thresholds (identity, intended projects, compliance with safety rules), log all access tied to user identities, deny compute above regulatory thresholds to unverified users and report suspicious activity. (p. 18) Not itself a limit on pace: an identity, logging and reporting duty that makes compute limits enforceable.
- run-1: O11. [secondary] All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier and tracked in a tamper-proof central registry of ownership, transfers, usage location and declared purposes; customs would seize undeclared or blacklisted hardware. (p. 19) Not itself a limit on pace: a chip register and tracking duty that makes compute limits checkable.
- run-1: O13. [secondary] States would run a coordinated export control regime restricting the sale and transfer of high-performance AI chips to approved actors and destinations through control lists, pre-approval (export licenses) and buyer-specific quotas. (p. 21) Not itself a limit on pace: a control on transfers of chips that supports the other limits.
- run-1: O14. [secondary] Data center infrastructure could be subject to mandatory declarations to a dedicated AI oversight body. (p. 25) Not itself a limit on pace: a declaration duty that makes compute limits checkable.
- run-2: O6. [secondary] Firms making critical chip-manufacturing tools and components must be on a register of regulated items, make mandatory declarations and keep tamper-resistant transfer records. (p. 15) Not a limit on pace: a register and declarations that make illicit chip production detectable.
- run-2: O7. [secondary] All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales and destinations. (p. 16) Not a limit on pace: a register and reporting duty that makes production and export limits checkable.
- run-2: O8. [secondary] Large-scale cloud compute providers must apply KYC to users above defined compute thresholds, log all access and usage by identity, deny compute above regulatory thresholds to unverified users, and report suspicious activity. (p. 18) Not itself a limit on pace: identity vetting and logging that make compute limits enforceable.
- run-2: O9. [secondary] Every high-performance AI chip must be registered at manufacture with a cryptographic identifier, and a central registry must track its ownership, transfers, usage location and declared purpose. (p. 19) Not a limit on pace: a chip register and tracking duty that makes compute limits checkable.
- run-2: O11. [secondary] Exports of high-performance AI chips must require licences under shared control lists, with pre-approval and buyer-specific quotas so that only trusted actors buy them in regulated quantities. (p. 21) Not a limit on pace: a control on transfers that keeps compute away from unregulated actors.
- run-2: O12. [secondary] Operators must make mandatory declarations of their data centre infrastructure to a dedicated AI oversight body. (p. 25) Not a limit on pace: a duty to declare that makes limits checkable.
- run-3: O6. [secondary] Firms making chip-making tools, components and advanced fabs are to make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical to frontier chip production. (p. 15) Not itself a limit on pace: a register and declaration duty that makes chip production controls checkable.
- run-3: O7. [secondary] All manufacturers of qualifying high-performance AI chips are to register their facilities and report production volumes, technical specifications, sales and destinations to an internationally coordinated registry. (p. 16) Not itself a limit on pace: a registry and reporting duty that makes production and export limits checkable.
- run-3: O8. [secondary] Large-scale compute providers are to apply KYC to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity. (p. 18) Not itself a limit on pace: an identity, logging and reporting duty that makes compute limits enforceable.
- run-3: O9. [secondary] All high-performance AI chips above a compute threshold are to be registered at manufacture with a cryptographic identifier, and their ownership, transfers, location and declared use logged in a central tamper-proof registry. (p. 19) Not itself a limit on pace: a chip register that makes compute limits checkable.
- run-3: O11. [secondary] High-performance AI chips are to be exported only under national export licences based on multilateral control lists, buyer classification and buyer-specific quotas, so only trusted actors buy them in regulated quantities. (p. 21) Not itself a limit on pace: a control on transfers that keeps chips from unregulated actors.
- run-3: O12. [secondary] States are to make mandatory declarations of their data centre infrastructure to a dedicated AI oversight body. (p. 25) Not itself a limit on pace: a declaration duty that makes compute limits checkable.

## The verification the proposal names

### run-1

- No AI training run may exceed a predefined critical compute threshold measured in FLOP (an initial ceiling such as 10^25 FLOP is cited as an example), with the threshold revised regularly by an expert panel or regulators; training below it continues. → chip-level telemetry, secure compute receipts, KYC-linked cloud usage logs, on-site audits of data centers and challenge inspections
- A governance body would define allowable FLOP thresholds and certify hardware designs with tamper-proof FLOP caps (built into new chips or retrofitted) that automatically halt or shut down a training run once it would exceed its authorized compute limit. → audit of secure hardware compute receipts, plus physical audits or on-site inspections of high-risk actors
- A central authority (national regulator or treaty body) would set FLOP quotas and issue time-limited licenses so that each chip has a finite compute budget, after which its users must obtain a renewed license, so training above a certain scale needs renewed external approval. → chips periodically check in with a trusted authority to request license renewals
- The licensing authority may deny license renewals in high-risk contexts (e.g. a chip moved to a prohibited jurisdiction or linked to a disallowed actor), halting compute-intensive AI development on the affected chips. → license renewal controlled by a trusted authority
- International or national regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chipmakers would build hardware enforcing them, and data centers would be certified as compliant, capping the compute concentrated in any single training run. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry
- Large-scale or high-risk training must use chips with model locking that encrypt model weights, so the trained model cannot be deployed or transferred without a decryption key granted by an oversight body after assessing its risks. → audits of training facilities for model-locking hardware and monitoring of public model releases
- Firms making chip tools, components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of regulated components (e.g. EUV lithography systems, EDA software, HBM packaging equipment), coordinated by an international oversight body. → chain-of-custody tracking, supply chain audits, on-site inspections of suppliers and fabs, and due diligence obligations
- All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries with fab output logs, customs documents and compute-user data
- Large-scale cloud compute providers must apply Know Your Customer checks to users above defined compute thresholds (identity, intended projects, compliance with safety rules), log all access tied to user identities, deny compute above regulatory thresholds to unverified users and report suspicious activity. → regulator inspection of KYC records, usage logs and system configurations, cross-checked against watchlists
- Access to the levels of compute needed to train frontier AI systems could be restricted to verified and approved users by tying KYC to a compute licensing regime. → ?
- All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier and tracked in a tamper-proof central registry of ownership, transfers, usage location and declared purposes; customs would seize undeclared or blacklisted hardware. → routine third-party audits of facilities hosting high-risk chips, automated anomaly detection and surprise inspections
- Countries or blocs would allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated through an international agreement, and chipmakers would need a license to manufacture above defined thresholds. → wafer batches logged on a tamper-proof ledger, verified by regulators and international inspection teams against factory output and shipping data
- States would run a coordinated export control regime restricting the sale and transfer of high-performance AI chips to approved actors and destinations through control lists, pre-approval (export licenses) and buyer-specific quotas. → end-use and end-user reporting, on-site inspections of buyers, chip identifiers and information sharing between states
- Data center infrastructure could be subject to mandatory declarations to a dedicated AI oversight body. → ?

### run-2

- No AI training run may exceed an agreed compute (FLOP) threshold, which an expert panel or regulator revises regularly to account for algorithmic progress. → chip-level telemetry, secure compute receipts, KYC-linked cloud usage logs, on-site audits of major data centres and challenge inspections of suspect facilities
- AI chips must carry tamper-proof hardware FLOP caps, with thresholds set and hardware designs certified by a governance body, that automatically halt or shut down operations once the threshold is reached. → periodic or real-time audits of secure hardware compute receipts, plus physical audits or on-site inspections of high-risk actors
- Chips must have a finite licensed compute budget (FLOP quota) under offline licensing, after which users need a renewed licence from a central authority, which can deny renewals. → chips periodically check in with a trusted authority to request licence extensions
- Regulators must mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, with chips built to enforce them and data centres certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry or receipts
- Large-scale or high-risk training must be done on chips that encrypt model weights, so that a model cannot be deployed or transferred until an oversight body has assessed its risks and issued a decryption key. → audits of training facilities to confirm locking hardware is used, and monitoring public model releases by known labs
- Firms making critical chip-manufacturing tools and components must be on a register of regulated items, make mandatory declarations and keep tamper-resistant transfer records. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs, and downstream due diligence
- All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales and destinations. → regular and surprise audits cross-checking registry entries against fab logs, customs documents and cloud deployment data
- Large-scale cloud compute providers must apply KYC to users above defined compute thresholds, log all access and usage by identity, deny compute above regulatory thresholds to unverified users, and report suspicious activity. → regulators inspect providers' KYC records, usage logs and configurations, cross-checked against watchlists
- Every high-performance AI chip must be registered at manufacture with a cryptographic identifier, and a central registry must track its ownership, transfers, usage location and declared purpose. → routine third-party audits of facilities hosting high-risk chips, automated anomaly detection and surprise inspections
- States must cap the production of high-performance AI chips through quotas allocated to domestic manufacturers under an international agreement, with a licence needed to manufacture above defined thresholds. → tamper-proof wafer-batch ledger verified by regulators and international inspectors against factory output and shipping data, plus audits
- Exports of high-performance AI chips must require licences under shared control lists, with pre-approval and buyer-specific quotas so that only trusted actors buy them in regulated quantities. → end-use reporting, on-site inspections of major buyers, chip identifiers tracking destinations, and information sharing between states
- Operators must make mandatory declarations of their data centre infrastructure to a dedicated AI oversight body. → ?

### run-3

- Training runs above an agreed compute threshold (the paper cites 10^25 FLOP as an example initial ceiling) are to be halted worldwide, with the threshold revised over time, while smaller training continues. → audits, inspections and supply chain reviews, including chip telemetry, compute receipts, cloud usage logs, on-site audits of data centres and challenge inspections
- AI chips are to carry tamper-proof FLOP caps that count compute and automatically halt operations once a predefined threshold is reached, with a governance body defining the allowable thresholds, certifying hardware designs and authorising firmware updates. → audit of secure hardware compute receipts, plus physical audits or on-site inspections of high-risk actors
- Chips are to have a finite FLOP budget under offline licensing, so that once the budget is used their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which may deny renewal. → chips periodically check in with a trusted authority that controls licence renewals
- Regulators are to mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware, with chipmakers building hardware that enforces them and data centres certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry
- Large-scale or high-risk training is to be done only on chips that encrypt model weights, so that a trained model cannot be deployed or transferred until an oversight body that assesses its risks grants the decryption key. → audits of training facilities for model-locking hardware and monitoring of public model releases
- Firms making chip-making tools, components and advanced fabs are to make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical to frontier chip production. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs, and downstream due diligence
- All manufacturers of qualifying high-performance AI chips are to register their facilities and report production volumes, technical specifications, sales and destinations to an internationally coordinated registry. → regular and surprise audits cross-checking registry entries with fab logs, shipping documents and user data
- Large-scale compute providers are to apply KYC to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity. → regulators inspect providers' KYC records, usage logs and configurations, with watchlist cross-checks
- All high-performance AI chips above a compute threshold are to be registered at manufacture with a cryptographic identifier, and their ownership, transfers, location and declared use logged in a central tamper-proof registry. → routine third-party audits of facilities hosting high-risk chips, anomaly detection and surprise inspections
- Countries or blocs are to allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, with chipmakers needing a licence to manufacture above defined thresholds. → tamper-proof ledger of wafer batches checked by regulators and international inspection teams against factory output and shipping data
- High-performance AI chips are to be exported only under national export licences based on multilateral control lists, buyer classification and buyer-specific quotas, so only trusted actors buy them in regulated quantities. → end-use reporting, on-site inspections of major buyers, chip identifiers tracking destinations, and information sharing between states
- States are to make mandatory declarations of their data centre infrastructure to a dedicated AI oversight body. → ?

### On the site

- Pause once a computing-power threshold is crossed → ?
- Limit how chips connect, later in the chips themselves → ?
- Track chips from the factory to the final user → Identity checks on cloud customers
- Legal rules, with violators cut off from firmware updates, design software, cloud access and chipmaking mechanisms → ?

## The three classifications

| | run-1 | run-2 | run-3 | On the site |
|----|----|----|----|----|
| How it handles physical compute | Kept with restrictions | Kept with restrictions | Kept with restrictions | Kept with restrictions |
| How it handles software progress | Not targeted directly | Not targeted directly | Not targeted directly | Not targeted directly |
| Who it binds | Agreement between states | Agreement between states | Agreement between states | Agreement between states |
