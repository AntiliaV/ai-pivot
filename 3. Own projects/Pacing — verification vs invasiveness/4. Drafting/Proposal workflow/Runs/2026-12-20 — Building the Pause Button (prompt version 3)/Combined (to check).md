# Building the Pause Button: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 40 of 40 passages found word for word in the source.
- run-2.json: 41 of 41 passages found word for word in the source.
- run-3.json: 43 of 43 passages found word for word in the source.

## To look at first

- Approved training: found by 2 of 3 runs
- Compute cap: found by 3 of 3 runs, not on the site for this proposal
- Approved training: found by 2 of 3 runs, not on the site for this proposal
- Release gating: found by 3 of 3 runs, not on the site for this proposal
- Chip production cap: found by 3 of 3 runs, not on the site for this proposal
- Training pause: on the site for this proposal, found by no run

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 3 of 3 runs | 3 of 3 runs | no |
| Training pause | 0 of 3 runs | 0 of 3 runs | main limit |
| Approved training | 2 of 3 runs | 2 of 3 runs | no |
| Release gating | 3 of 3 runs | 0 of 3 runs | no |
| Limits on AI improving AI | 0 of 3 runs | 0 of 3 runs | no |
| Chip production cap | 3 of 3 runs | 3 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O1. [main] Halt the training of AI models beyond a predefined compute threshold (measured in FLOP), with the threshold revised regularly by an expert panel, while training below it continues. (p. 4)
- run-1: O2. [main] Chips must carry tamper-proof FLOP caps (built in at manufacture or retrofitted) that halt a training run about to exceed its authorised compute limit, with a governance body defining allowable FLOP thresholds, certifying hardware designs and authorising firmware updates. (p. 11)
- run-1: O4. [secondary] Regulators must mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware, chip manufacturers must produce hardware that enforces them, and data centres must be certified as compliant. (p. 12)
- run-1: O3. [main] Chips must have a finite FLOP budget under offline licensing: once exhausted, users must obtain a new licence from a central authority (national regulator or treaty body), which can deny renewal, and manufacturers would be mandated to build this capability into hardware. (p. 11) Filed under Approved training, with this rule as the second fit.
- run-2: O1. [main] Training of AI models beyond an agreed computational (FLOP) threshold would be halted, with training below the threshold continuing; the threshold is set and regularly revised by an expert panel or regulator. (p. 4) Also fits: Training pause.
- run-2: O2. [secondary] AI chips would carry tamper-proof FLOP caps, with a governance body defining allowable FLOP thresholds and certifying hardware designs that automatically halt a training run about to exceed its authorized compute limit. (p. 11)
- run-2: O3. [main] Chips would be given a finite FLOP budget under offline licences issued by a central authority, so that users must obtain a renewed licence to keep computing, with renewals deniable in high-risk contexts; manufacturers would be mandated to build in this capability. (p. 11) Also fits: Approved training.
- run-2: O4. [secondary] Regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chipmakers would build hardware enforcing them, and data centers would be brought into compliance through certification. (p. 12)
- run-3: O1. [main] AI training runs beyond a critical compute threshold (measured in FLOP, e.g. 10^25 FLOP cited as an initial ceiling) would be prevented, with the threshold revised over time by an expert panel or regulator. (p. 3) Also fits: Training pause.
- run-3: O2. [secondary] AI chips would carry tamper-proof FLOP caps, built in at manufacture or retrofitted, that halt a training run once it would exceed its authorized compute limit, with a governance body defining the allowable FLOP thresholds and certifying the hardware designs and firmware updates. (p. 9)
- run-3: O4. [secondary] Regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip manufacturers would have to produce hardware that enforces these limits, and data centers would be certified as compliant. (p. 12)
- run-3: O3. [main] Chips would be given a finite FLOP budget under an offline licence issued by a central authority (national regulator or treaty body), and users would need a renewed licence to continue once the budget is used up, which the authority may deny. (p. 11) Filed under Approved training, with this rule as the second fit.

### Training pause

- run-2: O1. [main] Training of AI models beyond an agreed computational (FLOP) threshold would be halted, with training below the threshold continuing; the threshold is set and regularly revised by an expert panel or regulator. (p. 4) Filed under Compute cap, with this rule as the second fit.
- run-3: O1. [main] AI training runs beyond a critical compute threshold (measured in FLOP, e.g. 10^25 FLOP cited as an initial ceiling) would be prevented, with the threshold revised over time by an expert panel or regulator. (p. 3) Filed under Compute cap, with this rule as the second fit.

### Approved training

- run-1: O3. [main] Chips must have a finite FLOP budget under offline licensing: once exhausted, users must obtain a new licence from a central authority (national regulator or treaty body), which can deny renewal, and manufacturers would be mandated to build this capability into hardware. (p. 11) Also fits: Compute cap.
- run-2: O3. [main] Chips would be given a finite FLOP budget under offline licences issued by a central authority, so that users must obtain a renewed licence to keep computing, with renewals deniable in high-risk contexts; manufacturers would be mandated to build in this capability. (p. 11) Filed under Compute cap, with this rule as the second fit.
- run-3: O3. [main] Chips would be given a finite FLOP budget under an offline licence issued by a central authority (national regulator or treaty body), and users would need a renewed licence to continue once the budget is used up, which the authority may deny. (p. 11) Also fits: Compute cap.

### Release gating

- run-1: O5. [secondary] Large-scale or high-risk training must use chips that encrypt model weights, so that a model cannot be deployed or transferred without a decryption key issued by an oversight body after assessing its risks. (p. 13)
- run-2: O5. [secondary] Large-scale or high-risk training would be restricted to chips that encrypt model weights, so that a trained model cannot be deployed or transferred until an oversight body approves its release and grants a decryption key. (p. 13)
- run-3: O5. [secondary] Large-scale or high-risk training would be restricted to chips that encrypt model weights, so that a trained model cannot be deployed or transferred until an oversight body that assesses its risks grants a decryption key. (p. 13)

### Chip production cap

- run-1: O10. [main] Countries or blocs must allocate quotas capping production of high-performance AI chips, coordinated through an international agreement, with chipmakers needing a licence to manufacture above defined thresholds. (p. 20)
- run-2: O10. [main] Countries would allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, with chipmakers needing a licence to manufacture above defined thresholds. (p. 20)
- run-3: O10. [main] Countries or blocs would allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, and chipmakers would need a licence to manufacture above defined thresholds. (p. 20)

## Obligations filed under no pacing rule

- run-1: O6. Firms in chip-tool manufacturing, component production and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a register of regulated components critical to frontier chip production. (p. 15) Makes limits checkable (tracking of manufacturing inputs); not itself a limit on pace.
- run-1: O7. Manufacturers of qualifying high-performance AI chips must register their facilities with an international body and report production volumes, technical specifications, sales records and destinations. (p. 17) A register and duty to report; makes limits checkable rather than limiting pace.
- run-1: O8. Large-scale compute providers must apply KYC to users exceeding defined compute thresholds, log all access and usage tied to identities, deny compute above regulatory thresholds to unverified users and report suspicious activity to regulators. (p. 18) Access vetting and reporting that makes compute limits enforceable; not itself a limit on pace.
- run-1: O9. All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier, and their ownership, transfers, usage location and declared purposes recorded in a central registry. (p. 19) A register and tracking of chips; makes limits checkable rather than limiting pace.
- run-1: O11. Exports of high-performance AI chips must require licences under shared control lists, restricted to approved buyers and destinations and subject to buyer-specific quotas. (p. 21) A control on transfers that makes the limits enforceable; not itself a limit on pace.
- run-2: O6. Firms making chip tools, components and advanced fabs would make mandatory declarations and keep tamper-resistant transfer records for a regularly updated register of components critical to frontier chip production. (p. 15) Makes a limit checkable: a register and duty to declare, not itself a limit on pace.
- run-2: O7. All manufacturers of qualifying high-performance AI chips would register their facilities with an international body and report production volumes, technical specifications, sales records and destinations. (p. 17) Makes a limit checkable: a register and duty to report.
- run-2: O8. Large-scale compute providers would apply KYC to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity to regulators. (p. 18) Makes a limit checkable and enforceable: identity checks, logging and reporting on compute access.
- run-2: O9. All high-performance AI chips above a compute threshold would be registered at manufacture with a cryptographic identifier, and their ownership, transfers, usage location and declared purposes recorded in a central registry. (p. 19) Makes a limit checkable: a chip register and tracking of transfers.
- run-2: O11. High-performance AI chips could be sold or transferred across borders only under export licences issued against control lists, buyer classifications and buyer-specific quotas set by a multilateral body. (p. 21) A control on transfers that makes the limit enforceable, not itself a limit on pace.
- run-3: O6. Firms involved in chip tool manufacturing, component production and advanced fab operations would make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical to frontier chip production. (p. 15) Not itself a limit on pace: a register and declaration duty that makes illicit chip production detectable.
- run-3: O7. All manufacturers of qualifying high-performance AI chips would register their facilities with an international body and report production volumes, technical specifications, sales records and destinations. (p. 17) Not itself a limit on pace: a register and reporting duty.
- run-3: O8. Large-scale compute providers would implement Know Your Customer checks for users exceeding defined compute thresholds, log access tied to user identities, report suspicious activity, and deny compute above regulatory thresholds to unverified users. (p. 18) Not itself a limit on pace: a vetting and reporting duty that makes compute access traceable.
- run-3: O9. All high-performance AI chips above a compute threshold would be registered at the point of manufacture with a cryptographic identifier, and a central registry would record their ownership, transfers, usage location and declared purposes. (p. 19) Not itself a limit on pace: a register that makes hidden compute detectable.
- run-3: O11. National export control agencies would license exports of high-performance AI chips according to chip specifications, buyer classification, end use and volume, under control lists set by a multilateral body, with quotas on how many chips a buyer may purchase. (p. 21) Not itself a limit on pace: a control on transfers that keeps chips from unregulated actors.

## The verification the proposal names

### run-1

- Halt the training of AI models beyond a predefined compute threshold (measured in FLOP), with the threshold revised regularly by an expert panel, while training below it continues. → chip-level telemetry, compute receipts, KYC-linked cloud usage logs, on-site audits of data centres and challenge inspections of facilities suspected of exceeding thresholds
- Chips must carry tamper-proof FLOP caps (built in at manufacture or retrofitted) that halt a training run about to exceed its authorised compute limit, with a governance body defining allowable FLOP thresholds, certifying hardware designs and authorising firmware updates. → secure hardware receipts audited periodically or in real time, plus physical audits or on-site inspections of large clusters
- Chips must have a finite FLOP budget under offline licensing: once exhausted, users must obtain a new licence from a central authority (national regulator or treaty body), which can deny renewal, and manufacturers would be mandated to build this capability into hardware. → chips periodically check in with a trusted authority to request licence extensions
- Regulators must mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware, chip manufacturers must produce hardware that enforces them, and data centres must be certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and telemetry on interconnect topology
- Large-scale or high-risk training must use chips that encrypt model weights, so that a model cannot be deployed or transferred without a decryption key issued by an oversight body after assessing its risks. → audits of training facilities to confirm locking hardware is used, and monitoring of public model releases
- Firms in chip-tool manufacturing, component production and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a register of regulated components critical to frontier chip production. → chain-of-custody tagging, supply chain audits, on-site inspections of suppliers and fabs, and downstream due diligence
- Manufacturers of qualifying high-performance AI chips must register their facilities with an international body and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries against fab output logs, customs documents and user data
- Large-scale compute providers must apply KYC to users exceeding defined compute thresholds, log all access and usage tied to identities, deny compute above regulatory thresholds to unverified users and report suspicious activity to regulators. → regulators inspect providers' KYC records, usage logs and configurations, with watchlist cross-checks
- All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier, and their ownership, transfers, usage location and declared purposes recorded in a central registry. → routine third-party audits of facilities hosting high-risk chips, automated anomaly detection and surprise inspections
- Countries or blocs must allocate quotas capping production of high-performance AI chips, coordinated through an international agreement, with chipmakers needing a licence to manufacture above defined thresholds. → wafer batches logged on a tamper-proof ledger and checked by regulators and international inspectors against factory output and shipping data
- Exports of high-performance AI chips must require licences under shared control lists, restricted to approved buyers and destinations and subject to buyer-specific quotas. → end-use reporting, on-site inspections of major buyers, chip identifiers and information sharing between states

### run-2

- Training of AI models beyond an agreed computational (FLOP) threshold would be halted, with training below the threshold continuing; the threshold is set and regularly revised by an expert panel or regulator. → multilayered verification: chip-level telemetry, secure compute receipts, KYC-linked cloud usage logs, on-site audits of major data centers and challenge inspections
- AI chips would carry tamper-proof FLOP caps, with a governance body defining allowable FLOP thresholds and certifying hardware designs that automatically halt a training run about to exceed its authorized compute limit. → audit of secure hardware compute receipts, plus physical audits or on-site inspections of high-risk actors
- Chips would be given a finite FLOP budget under offline licences issued by a central authority, so that users must obtain a renewed licence to keep computing, with renewals deniable in high-risk contexts; manufacturers would be mandated to build in this capability. → chips periodically check in with a trusted authority to request licence renewal
- Regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chipmakers would build hardware enforcing them, and data centers would be brought into compliance through certification. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry
- Large-scale or high-risk training would be restricted to chips that encrypt model weights, so that a trained model cannot be deployed or transferred until an oversight body approves its release and grants a decryption key. → audits of training facilities to confirm locking hardware is used, and monitoring of public model releases
- Firms making chip tools, components and advanced fabs would make mandatory declarations and keep tamper-resistant transfer records for a regularly updated register of components critical to frontier chip production. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs, and downstream due diligence
- All manufacturers of qualifying high-performance AI chips would register their facilities with an international body and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries with fab logs, customs documents and cloud deployment data
- Large-scale compute providers would apply KYC to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity to regulators. → regulators inspect providers' KYC records, usage logs and system configurations, with watchlist cross-checks
- All high-performance AI chips above a compute threshold would be registered at manufacture with a cryptographic identifier, and their ownership, transfers, usage location and declared purposes recorded in a central registry. → routine third-party audits of facilities hosting chips, automated anomaly detection and surprise inspections; customs inspection of shipments
- Countries would allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, with chipmakers needing a licence to manufacture above defined thresholds. → tamper-proof wafer-batch ledger checked against factory output and shipping data, plus physical audits and random inspections
- High-performance AI chips could be sold or transferred across borders only under export licences issued against control lists, buyer classifications and buyer-specific quotas set by a multilateral body. → end-use and end-user reporting, on-site inspections of major buyers, chip identifiers and information sharing between states

### run-3

- AI training runs beyond a critical compute threshold (measured in FLOP, e.g. 10^25 FLOP cited as an initial ceiling) would be prevented, with the threshold revised over time by an expert panel or regulator. → multilayered verification: chip-level telemetry, secure compute receipts, KYC-linked cloud usage logs, on-site audits of data centers and challenge inspections
- AI chips would carry tamper-proof FLOP caps, built in at manufacture or retrofitted, that halt a training run once it would exceed its authorized compute limit, with a governance body defining the allowable FLOP thresholds and certifying the hardware designs and firmware updates. → secure hardware logging (compute receipts) audited periodically or in real time, plus physical audits or on-site inspections of high-risk actors
- Chips would be given a finite FLOP budget under an offline licence issued by a central authority (national regulator or treaty body), and users would need a renewed licence to continue once the budget is used up, which the authority may deny. → chips periodically check in with a trusted authority to request licence extensions, which can be denied
- Regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip manufacturers would have to produce hardware that enforces these limits, and data centers would be certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and chip telemetry showing interconnect topology
- Large-scale or high-risk training would be restricted to chips that encrypt model weights, so that a trained model cannot be deployed or transferred until an oversight body that assesses its risks grants a decryption key. → audits of training facilities to confirm model-locking hardware is in use, and monitoring of public model releases by known labs
- Firms involved in chip tool manufacturing, component production and advanced fab operations would make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical to frontier chip production. → chain-of-custody tracking of parts, supply chain audits, on-site inspections of suppliers and fabs, and due diligence obligations
- All manufacturers of qualifying high-performance AI chips would register their facilities with an international body and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries against fab output logs, customs and shipping documents and cloud deployment data
- Large-scale compute providers would implement Know Your Customer checks for users exceeding defined compute thresholds, log access tied to user identities, report suspicious activity, and deny compute above regulatory thresholds to unverified users. → regulators inspect KYC records, usage logs and system configurations, with identity checks cross-referenced against watchlists
- All high-performance AI chips above a compute threshold would be registered at the point of manufacture with a cryptographic identifier, and a central registry would record their ownership, transfers, usage location and declared purposes. → routine third-party audits of facilities hosting high-risk chips, automated anomaly detection and surprise inspections
- Countries or blocs would allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, and chipmakers would need a licence to manufacture above defined thresholds. → wafer batches logged on a tamper-proof ledger and checked against factory output and shipping data, with physical audits and random inspections
- National export control agencies would license exports of high-performance AI chips according to chip specifications, buyer classification, end use and volume, under control lists set by a multilateral body, with quotas on how many chips a buyer may purchase. → end-use and end-user reporting, on-site inspections of major buyers, chip-level identifiers and information sharing between states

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
