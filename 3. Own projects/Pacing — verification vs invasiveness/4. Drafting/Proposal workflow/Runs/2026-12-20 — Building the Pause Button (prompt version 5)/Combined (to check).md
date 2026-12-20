# Building the Pause Button: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 48 of 48 passages found word for word in the source.
- run-2.json: 53 of 53 passages found word for word in the source.
- run-3.json: 46 of 46 passages found word for word in the source.

Kind of text, as each run gave it: report or study; report or study; report or study.

## To look at first

- run-1.json, O5 (Release gating): marked as adopted, and a passage has a word such as "could" or "may"
- run-2.json, O6 (Release gating): marked as adopted, and a passage has a word such as "could" or "may"
- run-3.json, O5 (Release gating): marked as adopted, and a passage has a word such as "could" or "may"
- Training pause: found by 1 of 3 runs
- Compute cap: found by 3 of 3 runs, not on the site for this proposal
- Approved training: found by 3 of 3 runs, not on the site for this proposal
- Release gating: found by 3 of 3 runs, not on the site for this proposal
- Chip production cap: found by 3 of 3 runs, not on the site for this proposal

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 3 of 3 runs | 3 of 3 runs | no |
| Training pause | 1 of 3 runs | 0 of 3 runs | main limit |
| Approved training | 3 of 3 runs | 3 of 3 runs | no |
| Release gating | 3 of 3 runs | 0 of 3 runs | no |
| Limits on AI improving AI | 0 of 3 runs | 0 of 3 runs | no |
| Chip production cap | 3 of 3 runs | 3 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O1. [main: adopted, start, all] States would prevent (temporarily halt) AI training runs that exceed a critical compute threshold measured in FLOP (regulatory proposals cite figures such as 10^25 FLOP as an initial ceiling), with the threshold revised over time by an expert panel or regulators. (p. 3) Also fits: Training pause.
- run-1: O2. [secondary: adopted, later, all] A governance body would define allowable FLOP thresholds and certify hardware with tamper-proof FLOP caps, built in at manufacture or retrofitted, that automatically halt a training run about to exceed its authorised compute limit. (p. 9)
- run-1: O4. [main: adopted, start, all] Regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip manufacturers would have to produce hardware enforcing them, and data centres would be brought into compliance through certification. (p. 12)
- run-1: O3. [main: adopted, start, all] A central authority (national regulator or treaty body) would define FLOP quotas and issue time-limited licences to hardware operators, so that a chip that exhausts its compute budget cannot keep running until a new licence is approved, and renewals can be denied in high-risk contexts. (p. 11) Filed under Approved training, with this rule as the second fit.
- run-2: O1. [main: adopted, start, all] No AI training run may exceed an agreed compute threshold (measured in FLOP), with regulators empowered to revise the threshold quickly as algorithms improve. (p. 4) Also fits: Training pause.
- run-2: O2. [secondary: adopted, later, all] AI chips must carry tamper-proof FLOP caps that track compute use and automatically halt or shut down operations once a threshold set by a governance body is reached, using hardware designs that body certifies. (p. 9)
- run-2: O5. [main: adopted, start, all] Regulators must mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware, chipmakers must build hardware that enforces them, and data centres must be certified as compliant. (p. 12)
- run-2: O3. [main: adopted, start, all] Chips must have a finite FLOP budget under offline licensing: a central authority sets FLOP quotas and issues time-limited licenses, and once a chip's budget is used up its users must obtain a new license to continue. (p. 11) Filed under Approved training, with this rule as the second fit.
- run-3: O1. [main: adopted, start, all] No AI training run may exceed a predefined compute threshold measured in FLOP (the text cites 10^25 FLOP as an example initial ceiling), with the threshold revised regularly by an expert panel calibrated against capability evaluations. (p. 4)
- run-3: O2. [secondary: adopted, later, all] Chips must carry tamper-proof FLOP caps that monitor compute use and automatically halt or shut down operations once a threshold set and certified by a governance body is reached. (p. 9)
- run-3: O4. [main: adopted, start, all] Regulators must mandate limits on inter-chip interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip makers must build hardware enforcing them, and data centers must be certified as compliant. (p. 12)
- run-3: O3. [main: adopted, start, all] Chips get a finite FLOP budget under offline licensing: a central authority sets FLOP quotas and issues time-limited licenses, and once the budget is used the chip shuts down or slows until a renewal is approved, which may be denied in high-risk contexts. (p. 11) Filed under Approved training, with this rule as the second fit.

### Training pause

- run-1: O1. [main: adopted, start, all] States would prevent (temporarily halt) AI training runs that exceed a critical compute threshold measured in FLOP (regulatory proposals cite figures such as 10^25 FLOP as an initial ceiling), with the threshold revised over time by an expert panel or regulators. (p. 3) Filed under Compute cap, with this rule as the second fit.
- run-2: O4. [secondary: conditional, start, all] Governments or international bodies may deny license renewals, for example for prohibited jurisdictions or disallowed actors, to halt compute-intensive AI development even on chips already deployed. (p. 12)
- run-2: O1. [main: adopted, start, all] No AI training run may exceed an agreed compute threshold (measured in FLOP), with regulators empowered to revise the threshold quickly as algorithms improve. (p. 4) Filed under Compute cap, with this rule as the second fit.

### Approved training

- run-1: O3. [main: adopted, start, all] A central authority (national regulator or treaty body) would define FLOP quotas and issue time-limited licences to hardware operators, so that a chip that exhausts its compute budget cannot keep running until a new licence is approved, and renewals can be denied in high-risk contexts. (p. 11) Also fits: Compute cap.
- run-2: O3. [main: adopted, start, all] Chips must have a finite FLOP budget under offline licensing: a central authority sets FLOP quotas and issues time-limited licenses, and once a chip's budget is used up its users must obtain a new license to continue. (p. 11) Also fits: Compute cap.
- run-3: O3. [main: adopted, start, all] Chips get a finite FLOP budget under offline licensing: a central authority sets FLOP quotas and issues time-limited licenses, and once the budget is used the chip shuts down or slows until a renewal is approved, which may be denied in high-risk contexts. (p. 11) Also fits: Compute cap.

### Release gating

- run-1: O5. [secondary: adopted, later, part] Large-scale or high-risk training would be restricted to chips that encrypt model weights, so that a trained model cannot be deployed or transferred until an oversight body that assesses its risks grants a decryption key. (p. 13)
- run-2: O6. [secondary: adopted, later, part] Large-scale or high-risk training must run on chips that encrypt model weights, so a model cannot be deployed or transferred until an oversight body that assesses its risks grants a decryption key. (p. 13)
- run-3: O5. [secondary: adopted, start, part] Large-scale or high-risk training must use chips that encrypt model weights, so a model cannot be deployed or transferred until an oversight body that assesses its risks grants a decryption key. (p. 13)

### Chip production cap

- run-1: O10. [main: adopted, start, all] Countries or blocs would allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated through an international agreement, and chipmakers would need a licence to manufacture above defined thresholds. (p. 20)
- run-2: O11. [main: adopted, start, all] Countries or blocs must allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, and chipmakers need a license to manufacture above defined thresholds. (p. 20)
- run-3: O10. [main: adopted, start, all] Countries or blocs must allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated internationally, and chipmakers need a licence to manufacture above defined thresholds. (p. 20)

## Obligations filed under no pacing rule

- run-1: O6. [secondary] An international oversight body would keep a regularly updated register of components critical to frontier chip production, and firms making chip tools, components and advanced fabs would make mandatory declarations and keep tamper-resistant transfer records. (p. 15) Not a limit on pace: a register and declaration duty that makes illicit chip production detectable.
- run-1: O7. [secondary] All manufacturers of qualifying high-performance AI chips would register their facilities and report production volumes, technical specifications, sales records and destinations to an international registry. (p. 17) Not a limit on pace: a register and reporting duty that supports production and export controls.
- run-1: O8. [secondary] Large-scale compute providers would verify the identity of users above defined compute thresholds, document their intended projects, log all access and usage, deny above-threshold compute to unverified users and report suspicious activity to regulators. (p. 18) Not a limit on pace: identity checks and reporting that make access to compute traceable.
- run-1: O9. [secondary] All high-performance AI chips above a compute threshold would be registered at manufacture with a cryptographic identifier, and a central registry would record their ownership, transfers, usage location and declared purposes. (p. 19) Not a limit on pace: a register that tracks chips so hidden clusters can be detected.
- run-1: O11. [secondary] National export control agencies, under parameters set by a multilateral body, would license exports of high-performance AI chips by chip specification, buyer classification, end-use and volume, deny flagged entities and apply buyer quotas. (p. 21) Not a limit on pace: a control on transfers of chips to other actors.
- run-1: O12. [secondary] Operators would make mandatory declarations of data centre infrastructure to an AI oversight body. (p. 25) Not a limit on pace: a declaration duty that makes compute checkable.
- run-2: O7. [secondary] Firms making critical chip-manufacturing tools and components must declare them against a regularly updated register of regulated items, with tamper-resistant transfer records and customs coordination. (p. 15) Not a limit on pace: a register and declaration duty that makes limits on chip production checkable.
- run-2: O8. [secondary] All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. (p. 17) Not a limit on pace: a register and reporting duty that makes limits checkable.
- run-2: O9. [secondary] Large-scale compute providers must apply KYC to users exceeding defined compute thresholds, log all access tied to identities, report suspicious activity and deny compute above regulatory thresholds to unverified users. (p. 18) Not a limit on pace: an identity and reporting duty that makes compute limits enforceable.
- run-2: O10. [secondary] All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier in a central registry recording ownership, transfers, usage location and declared purposes. (p. 19) Not a limit on pace: a chip register that makes compute limits checkable.
- run-2: O12. [secondary] Export of high-performance AI chips must require licenses from national export control agencies under shared control lists, with buyer classification and buyer-specific quotas. (p. 21) Not a limit on pace: a control on chip transfers that makes limits enforceable.
- run-2: O13. [secondary] States must make mandatory declarations of data centre infrastructure to a dedicated AI oversight body. (p. 25) Not a limit on pace: a declaration duty that makes limits checkable.
- run-3: O6. [secondary] Firms making chip tools, components and advanced fabs must make mandatory declarations to an international oversight body, which keeps a regularly updated register of regulated components and tamper-resistant transfer records. (p. 15) Not itself a limit on pace: a register and declaration duty that makes production limits checkable.
- run-3: O7. [secondary] All manufacturers of qualifying high-performance AI chips must register their facilities and report production volumes, technical specifications, sales and destinations to a global compute supply registry. (p. 17) Not itself a limit on pace: a register and reporting duty that supports production and export controls.
- run-3: O8. [secondary] Large cloud compute providers must apply KYC to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity. (p. 18) Not itself a limit on pace: an identity, logging and reporting duty that makes compute limits enforceable.
- run-3: O9. [secondary] Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier, and a central registry must record its ownership, transfers, usage location and declared purpose. (p. 19) Not itself a limit on pace: a chip register and tracking duty that makes a compute cap or pause checkable.
- run-3: O11. [secondary] Sale and transfer of high-performance AI chips across borders requires an export licence based on chip specifications, buyer classification, end use and volume, with buyer-specific quotas. (p. 21) Not itself a limit on pace: a control on transfers that makes the regime enforceable.
- run-3: O12. [secondary] Operators must make mandatory declarations of their data center infrastructure to a dedicated AI oversight body. (p. 25) Not itself a limit on pace: a duty to declare that makes compute limits checkable.

## The verification the proposal names

### run-1

- States would prevent (temporarily halt) AI training runs that exceed a critical compute threshold measured in FLOP (regulatory proposals cite figures such as 10^25 FLOP as an initial ceiling), with the threshold revised over time by an expert panel or regulators. → multilayered compute verification: chip-level telemetry, secure compute receipts, cloud usage logs linked to KYC identities, on-site audits of major data centers, challenge inspections, and possibly satellite and energy-use monitoring
- A governance body would define allowable FLOP thresholds and certify hardware with tamper-proof FLOP caps, built in at manufacture or retrofitted, that automatically halt a training run about to exceed its authorised compute limit. → secure hardware receipts audited periodically or in real time, plus physical audits or on-site inspections of high-risk actors
- A central authority (national regulator or treaty body) would define FLOP quotas and issue time-limited licences to hardware operators, so that a chip that exhausts its compute budget cannot keep running until a new licence is approved, and renewals can be denied in high-risk contexts. → chips periodically check in with a trusted authority to request licence extensions, which can be denied
- Regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip manufacturers would have to produce hardware enforcing them, and data centres would be brought into compliance through certification. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures, and telemetry or receipts of interconnect topology
- Large-scale or high-risk training would be restricted to chips that encrypt model weights, so that a trained model cannot be deployed or transferred until an oversight body that assesses its risks grants a decryption key. → audits of training facilities to confirm model-locking hardware is used, and monitoring of public model releases by known labs
- An international oversight body would keep a regularly updated register of components critical to frontier chip production, and firms making chip tools, components and advanced fabs would make mandatory declarations and keep tamper-resistant transfer records. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs, and downstream due diligence
- All manufacturers of qualifying high-performance AI chips would register their facilities and report production volumes, technical specifications, sales records and destinations to an international registry. → regular and surprise audits cross-checking registry entries with fab output logs, customs and shipping documents, and cloud usage data
- Large-scale compute providers would verify the identity of users above defined compute thresholds, document their intended projects, log all access and usage, deny above-threshold compute to unverified users and report suspicious activity to regulators. → regulators inspect providers' KYC records, usage logs and configurations, cross-checked with watchlists
- All high-performance AI chips above a compute threshold would be registered at manufacture with a cryptographic identifier, and a central registry would record their ownership, transfers, usage location and declared purposes. → routine third-party audits of facilities hosting high-risk chips, automated anomaly detection and surprise inspections
- Countries or blocs would allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated through an international agreement, and chipmakers would need a licence to manufacture above defined thresholds. → wafer batches logged on a tamper-proof ledger and checked by regulators and international inspection teams against factory output and shipping data, with audits and random inspections
- National export control agencies, under parameters set by a multilateral body, would license exports of high-performance AI chips by chip specification, buyer classification, end-use and volume, deny flagged entities and apply buyer quotas. → end-use and end-user reporting, on-site inspections of major buyers, chip-level identifiers and information sharing between states
- Operators would make mandatory declarations of data centre infrastructure to an AI oversight body. → ?

### run-2

- No AI training run may exceed an agreed compute threshold (measured in FLOP), with regulators empowered to revise the threshold quickly as algorithms improve. → chip telemetry, compute receipts, KYC-linked cloud usage logs, on-site audits of data centres and challenge inspections
- AI chips must carry tamper-proof FLOP caps that track compute use and automatically halt or shut down operations once a threshold set by a governance body is reached, using hardware designs that body certifies. → audit of secure hardware compute receipts, plus physical audits or on-site inspections of high-risk actors
- Chips must have a finite FLOP budget under offline licensing: a central authority sets FLOP quotas and issues time-limited licenses, and once a chip's budget is used up its users must obtain a new license to continue. → periodic chip check-ins with a trusted authority for license renewal
- Governments or international bodies may deny license renewals, for example for prohibited jurisdictions or disallowed actors, to halt compute-intensive AI development even on chips already deployed. → periodic chip check-ins for license renewal
- Regulators must mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware, chipmakers must build hardware that enforces them, and data centres must be certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry
- Large-scale or high-risk training must run on chips that encrypt model weights, so a model cannot be deployed or transferred until an oversight body that assesses its risks grants a decryption key. → audits of training facilities for model-locking hardware and monitoring of public model releases
- Firms making critical chip-manufacturing tools and components must declare them against a regularly updated register of regulated items, with tamper-resistant transfer records and customs coordination. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs, downstream due diligence
- All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries with fab logs, customs documents and user data
- Large-scale compute providers must apply KYC to users exceeding defined compute thresholds, log all access tied to identities, report suspicious activity and deny compute above regulatory thresholds to unverified users. → regulator inspection of KYC records, usage logs and configurations; watchlist cross-checks
- All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier in a central registry recording ownership, transfers, usage location and declared purposes. → routine third-party audits of facilities, anomaly detection and surprise inspections
- Countries or blocs must allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, and chipmakers need a license to manufacture above defined thresholds. → wafer-batch logging on a tamper-proof ledger checked by regulators and international inspection teams against output and shipping data
- Export of high-performance AI chips must require licenses from national export control agencies under shared control lists, with buyer classification and buyer-specific quotas. → end-use reporting, on-site inspections of major buyers, chip identifiers and information sharing between states
- States must make mandatory declarations of data centre infrastructure to a dedicated AI oversight body. → on-site audits of major data centres and challenge inspections

### run-3

- No AI training run may exceed a predefined compute threshold measured in FLOP (the text cites 10^25 FLOP as an example initial ceiling), with the threshold revised regularly by an expert panel calibrated against capability evaluations. → chip-level telemetry, secure compute receipts, KYC-linked cloud usage logs, on-site data-center audits and challenge inspections
- Chips must carry tamper-proof FLOP caps that monitor compute use and automatically halt or shut down operations once a threshold set and certified by a governance body is reached. → audit of secure hardware receipts; physical audits or on-site inspections for high-risk actors
- Chips get a finite FLOP budget under offline licensing: a central authority sets FLOP quotas and issues time-limited licenses, and once the budget is used the chip shuts down or slows until a renewal is approved, which may be denied in high-risk contexts. → periodic license renewal check-ins controlled by a trusted authority
- Regulators must mandate limits on inter-chip interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip makers must build hardware enforcing them, and data centers must be certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry
- Large-scale or high-risk training must use chips that encrypt model weights, so a model cannot be deployed or transferred until an oversight body that assesses its risks grants a decryption key. → audits of training facilities for locking hardware; monitoring public model releases by known labs
- Firms making chip tools, components and advanced fabs must make mandatory declarations to an international oversight body, which keeps a regularly updated register of regulated components and tamper-resistant transfer records. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs, downstream due diligence
- All manufacturers of qualifying high-performance AI chips must register their facilities and report production volumes, technical specifications, sales and destinations to a global compute supply registry. → regular and surprise audits cross-checking registry entries with fab logs, customs and buyer data
- Large cloud compute providers must apply KYC to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity. → regulator inspection of KYC records, usage logs and configurations; watchlist cross-checks
- Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier, and a central registry must record its ownership, transfers, usage location and declared purpose. → routine third-party facility audits, automated anomaly detection and surprise inspections
- Countries or blocs must allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated internationally, and chipmakers need a licence to manufacture above defined thresholds. → tamper-proof wafer-batch ledger checked by regulators and international inspectors against factory output and shipping data; audits and random inspections
- Sale and transfer of high-performance AI chips across borders requires an export licence based on chip specifications, buyer classification, end use and volume, with buyer-specific quotas. → end-use reporting, on-site inspections of major buyers, chip-level identifiers and information sharing between states
- Operators must make mandatory declarations of their data center infrastructure to a dedicated AI oversight body. → ?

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
