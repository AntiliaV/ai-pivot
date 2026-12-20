# Building the Pause Button: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 36 of 36 passages found word for word in the source.
- run-2.json: 46 of 46 passages found word for word in the source.
- run-3.json: 47 of 47 passages found word for word in the source.

## To look at first

- Approved training: found by 1 of 3 runs
- Compute cap: found by 3 of 3 runs, not on the site for this proposal
- Approved training: found by 1 of 3 runs, not on the site for this proposal
- Release gating: found by 3 of 3 runs, not on the site for this proposal
- Training pause: on the site for this proposal, found by no run

## The site's pacing rules

| Pacing rule | Found by | On the site for this proposal |
|----|----|----|
| Compute cap | 3 of 3 runs | no |
| Training pause | 0 of 3 runs | yes |
| Approved training | 1 of 3 runs | no |
| Release gating | 3 of 3 runs | no |
| Limits on AI improving AI | 0 of 3 runs | no |
| Price-based measures | 0 of 3 runs | no |

### Compute cap

- run-1: O1. No AI training run may exceed an agreed computational (FLOP) threshold, with the threshold set and revised over time by regulators or an expert panel. (p. 4) Also fits: Training pause.
- run-1: O2. AI chips must carry tamper-proof FLOP caps that monitor how much computation they perform and automatically shut down or block operations once a threshold defined by a governance body is reached, using hardware designs that body certifies. (p. 9)
- run-1: O3. Chips must be given a finite FLOP budget under licences issued by a central authority (national regulator or treaty body), and once the budget is used up their users must obtain a new licence, which can be denied, to continue. (p. 11) Also fits: Approved training.
- run-1: O4. Regulators must mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip manufacturers must produce hardware that enforces them, and data centers must be certified as compliant. (p. 12)
- run-1: O10. Countries or blocs must allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated internationally, and chipmakers must obtain a licence to manufacture above defined thresholds. (p. 20) Filed under none, with this rule as the second fit.
- run-2: O1. No AI training run may exceed a critical compute threshold (measured in FLOP), set and regularly revised by an expert panel or regulators, while training below the threshold continues. (p. 3)
- run-2: O2. AI chips must carry tamper-proof FLOP caps, built in at manufacture or retrofitted, that track compute use and automatically halt a training run that would exceed the FLOP threshold set by a governance body, which also certifies the hardware designs and authorizes firmware updates. (p. 9)
- run-2: O3. Chips must have a finite FLOP budget under an offline license issued by a central authority (national regulator or treaty body), and must stop or slow sharply once the budget is used up until the authority renews the license, which it may deny in high-risk cases; manufacturers would be mandated to build in this capability. (p. 11) Also fits: Approved training.
- run-2: O4. Regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, with chipmakers producing hardware that enforces them and data centers certified as compliant. (p. 12)
- run-3: O1. No AI training run may exceed a critical compute threshold (measured in FLOP, with figures such as 10^25 FLOP cited as an initial ceiling), with the threshold revised regularly by an expert panel calibrated against capability evaluations. (p. 3) Also fits: Training pause.
- run-3: O2. AI chips must carry tamper-proof FLOP caps (built in at manufacture or retrofitted) that track compute use and automatically halt a training run once a threshold set by a governance body is reached, using hardware designs that body certifies. (p. 9)
- run-3: O4. Regulators must mandate limits on inter-chip bandwidth or maximum cluster size for frontier-relevant hardware, chip makers must produce hardware that enforces them, and data centres must be certified as compliant. (p. 12)
- run-3: O3. Chips must carry an offline licensing mechanism that gives each chip a finite FLOP budget, after which its users must obtain a new licence from a central authority (national regulator or treaty body), which may deny renewal. (p. 11) Filed under Approved training, with this rule as the second fit.

### Training pause

- run-1: O1. No AI training run may exceed an agreed computational (FLOP) threshold, with the threshold set and revised over time by regulators or an expert panel. (p. 4) Filed under Compute cap, with this rule as the second fit.
- run-3: O1. No AI training run may exceed a critical compute threshold (measured in FLOP, with figures such as 10^25 FLOP cited as an initial ceiling), with the threshold revised regularly by an expert panel calibrated against capability evaluations. (p. 3) Filed under Compute cap, with this rule as the second fit.

### Approved training

- run-1: O3. Chips must be given a finite FLOP budget under licences issued by a central authority (national regulator or treaty body), and once the budget is used up their users must obtain a new licence, which can be denied, to continue. (p. 11) Filed under Compute cap, with this rule as the second fit.
- run-2: O3. Chips must have a finite FLOP budget under an offline license issued by a central authority (national regulator or treaty body), and must stop or slow sharply once the budget is used up until the authority renews the license, which it may deny in high-risk cases; manufacturers would be mandated to build in this capability. (p. 11) Filed under Compute cap, with this rule as the second fit.
- run-3: O3. Chips must carry an offline licensing mechanism that gives each chip a finite FLOP budget, after which its users must obtain a new licence from a central authority (national regulator or treaty body), which may deny renewal. (p. 11) Also fits: Compute cap.

### Release gating

- run-1: O5. Large-scale or high-risk training must take place only on chips that encrypt model weights, so that a model cannot be deployed or transferred without a decryption key granted by an oversight body after it assesses the model. (p. 13)
- run-2: O5. Large-scale or high-risk training must use chips that encrypt model weights, so that a trained model cannot be deployed or transferred without a decryption key from an oversight body that assesses its risks before approving release. (p. 13)
- run-3: O5. Large-scale or high-risk training must use chips that encrypt model weights, so that a model cannot be deployed or transferred until an oversight body grants a decryption key after assessing its risks. (p. 13)

## Obligations filed under no pacing rule

- run-1: O6. Firms making chip tools, components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical for frontier chip production. (p. 15) Not itself a limit on pace: a declaration and tracking duty that makes chip-supply limits checkable.
- run-1: O7. All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. (p. 16) Not itself a limit on pace: a register and reporting duty.
- run-1: O8. Large-scale compute providers must apply KYC checks to users exceeding defined compute thresholds, log usage tied to user identities, deny compute above regulatory thresholds to unverified users, and report suspicious activity to regulators. (p. 18) Not itself a limit on pace: an access-vetting and reporting duty that makes compute limits enforceable.
- run-1: O9. Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier, and its ownership, transfers, usage location and declared purpose recorded in a central registry. (p. 19) Not itself a limit on pace: a register and tracking duty for chips.
- run-1: O10. Countries or blocs must allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated internationally, and chipmakers must obtain a licence to manufacture above defined thresholds. (p. 20) A limit on pace that fits none of the rules: it caps how many chips are made, not how much compute a run or actor uses. Suggested rule: Chip production cap.
- run-1: O11. High-performance AI chips may be exported only under national export licences, using shared control lists, pre-approval requirements and buyer-specific quotas so that only trusted actors buy them and only in regulated quantities. (p. 21) Not itself a limit on pace: a control on transfers of chips.
- run-2: O6. Firms making chip tools, components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical to frontier chip production (e.g. EUV lithography systems, EDA software, HBM and advanced packaging equipment). (p. 15) Not itself a limit on pace: a register and declaration duty that makes illicit chip production detectable.
- run-2: O7. Manufacturers of qualifying high-performance AI chips must register their facilities with an international body and report production volumes, technical specifications, sales records and destinations. (p. 17) Not itself a limit on pace: a registry and reporting duty that makes limits checkable.
- run-2: O8. Large-scale compute providers must run Know Your Customer checks on users exceeding defined compute thresholds, keep identity-linked usage logs, deny compute above regulatory thresholds to unverified users, and report suspicious activity to regulators. (p. 18) Not itself a limit on pace: an identity-checking and reporting duty that makes compute limits enforceable.
- run-2: O9. All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier, and a central registry must record their ownership, transfers, usage location and declared purposes. (p. 19) Not itself a limit on pace: a chip register that makes a compute cap or pause checkable.
- run-2: O10. Countries or blocs would allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, and chipmakers would need a license to manufacture above defined thresholds. (p. 20) A limit on pace that fits none of the rules: it caps how many chips are made, not how they are used. Suggested rule: Chip production cap.
- run-2: O11. Exports of high-performance AI chips would be allowed only under national export licenses, to approved buyers and in buyer-specific quotas, following control lists set by a multilateral body. (p. 21) Not itself a limit on pace: a control on transfers of chips.
- run-2: O12. Data center infrastructure would have to be declared to a dedicated AI oversight body. (p. 25) Not itself a limit on pace: a declaration duty that makes limits checkable.
- run-3: O6. Firms making chip-making tools, components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for components on a regularly updated register of items critical to frontier chip production. (p. 15) Not itself a limit on pace: a register and declaration duty that makes illicit chip production detectable.
- run-3: O7. All manufacturers of qualifying high-performance AI chips must register their facilities with an international body and report production volumes, technical specifications, sales and destinations. (p. 17) Not itself a limit on pace: a register and reporting duty.
- run-3: O8. Large-scale cloud compute providers must apply KYC checks to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity to regulators. (p. 18) Not itself a limit on pace: an identity check and reporting duty that makes compute limits enforceable.
- run-3: O9. Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier, with its ownership, transfers, location and declared use recorded in a central registry. (p. 19) Not itself a limit on pace: a chip register and tracking duty that makes limits checkable.
- run-3: O10. Chip-producing countries must allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, and chipmakers must obtain a licence to manufacture above defined thresholds. (p. 20) A limit on pace that fits none of the rules: it caps the total number of chips produced, not the compute a run or actor uses. Suggested rule: Chip production cap.
- run-3: O11. High-performance AI chips may be exported only under national export licences issued against shared control lists, to approved buyers and within buyer-specific quotas. (p. 21) Not itself a limit on pace: a control on transfers of chips.
- run-3: O12. States must make mandatory declarations of data-centre infrastructure to a dedicated AI oversight body. (p. 25) Not itself a limit on pace: a declaration duty.
- run-3: O13. Facilities suspected of exceeding compute thresholds must be open to challenge inspections. (p. 26) Not itself a limit on pace: an inspection duty that makes compute thresholds checkable.

## The verification the proposal names

### run-1

- No AI training run may exceed an agreed computational (FLOP) threshold, with the threshold set and revised over time by regulators or an expert panel. → multilayered verification: chip-level telemetry, secure compute receipts, cloud-provider usage logs linked to KYC identities, on-site audits of major data centers, and challenge inspections
- AI chips must carry tamper-proof FLOP caps that monitor how much computation they perform and automatically shut down or block operations once a threshold defined by a governance body is reached, using hardware designs that body certifies. → secure hardware receipts audited periodically or in real time, plus physical audits or on-site inspections of high-risk actors
- Chips must be given a finite FLOP budget under licences issued by a central authority (national regulator or treaty body), and once the budget is used up their users must obtain a new licence, which can be denied, to continue. → chips periodically check in with a trusted authority that controls licence renewal
- Regulators must mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip manufacturers must produce hardware that enforces them, and data centers must be certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures, and interconnect telemetry or receipts
- Large-scale or high-risk training must take place only on chips that encrypt model weights, so that a model cannot be deployed or transferred without a decryption key granted by an oversight body after it assesses the model. → audits of training facilities to confirm locking hardware is used, and monitoring of public model releases
- Firms making chip tools, components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical for frontier chip production. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs, and downstream due diligence
- All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries against fab logs, customs documents and cloud deployment data
- Large-scale compute providers must apply KYC checks to users exceeding defined compute thresholds, log usage tied to user identities, deny compute above regulatory thresholds to unverified users, and report suspicious activity to regulators. → regulators inspect providers' KYC records, usage logs and system configurations, with cross-checks against watchlists
- Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier, and its ownership, transfers, usage location and declared purpose recorded in a central registry. → routine third-party audits of facilities hosting high-risk chips, automated anomaly detection, and surprise inspections
- Countries or blocs must allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated internationally, and chipmakers must obtain a licence to manufacture above defined thresholds. → wafer batches logged on a tamper-proof ledger, verified by regulators and international inspection teams against factory output and shipping data
- High-performance AI chips may be exported only under national export licences, using shared control lists, pre-approval requirements and buyer-specific quotas so that only trusted actors buy them and only in regulated quantities. → end-use and end-user reporting, on-site inspections of major buyers, chip-level identifiers, and information sharing between states

### run-2

- No AI training run may exceed a critical compute threshold (measured in FLOP), set and regularly revised by an expert panel or regulators, while training below the threshold continues. → Audits, inspections and supply chain reviews, including on-site audits of major data centers and challenge inspections of facilities suspected of exceeding compute thresholds
- AI chips must carry tamper-proof FLOP caps, built in at manufacture or retrofitted, that track compute use and automatically halt a training run that would exceed the FLOP threshold set by a governance body, which also certifies the hardware designs and authorizes firmware updates. → Secure hardware receipts of computation audited periodically or in real time, plus physical audits or on-site inspections of high-risk actors
- Chips must have a finite FLOP budget under an offline license issued by a central authority (national regulator or treaty body), and must stop or slow sharply once the budget is used up until the authority renews the license, which it may deny in high-risk cases; manufacturers would be mandated to build in this capability. → License renewal controlled by a trusted authority, with chips periodically checking in to request extensions
- Regulators would mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, with chipmakers producing hardware that enforces them and data centers certified as compliant. → In-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and chip telemetry showing interconnect topology
- Large-scale or high-risk training must use chips that encrypt model weights, so that a trained model cannot be deployed or transferred without a decryption key from an oversight body that assesses its risks before approving release. → Audits of training facilities to confirm model-locking hardware is used, and monitoring of public model releases by known labs
- Firms making chip tools, components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical to frontier chip production (e.g. EUV lithography systems, EDA software, HBM and advanced packaging equipment). → Chain-of-custody tracking of parts, supply chain audits, on-site inspections of suppliers and fabs, and due diligence obligations for downstream firms
- Manufacturers of qualifying high-performance AI chips must register their facilities with an international body and report production volumes, technical specifications, sales records and destinations. → Regular and surprise audits cross-checking registry entries against fab output logs, customs and shipping documents, and cloud purchase and deployment data
- Large-scale compute providers must run Know Your Customer checks on users exceeding defined compute thresholds, keep identity-linked usage logs, deny compute above regulatory thresholds to unverified users, and report suspicious activity to regulators. → Regulator inspection of providers' KYC records, usage logs and system configurations, with identity checks cross-referenced against watchlists
- All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier, and a central registry must record their ownership, transfers, usage location and declared purposes. → Routine third-party audits of facilities hosting high-risk chips, automated anomaly detection and surprise inspections
- Countries or blocs would allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, and chipmakers would need a license to manufacture above defined thresholds. → Tamper-proof ledger of each wafer batch checked by national regulators and international inspection teams against factory output and shipping data, plus physical audits
- Exports of high-performance AI chips would be allowed only under national export licenses, to approved buyers and in buyer-specific quotas, following control lists set by a multilateral body. → End-use and end-user reporting, on-site inspections of major buyers, chip-level identifiers and information sharing between states
- Data center infrastructure would have to be declared to a dedicated AI oversight body. → ?

### run-3

- No AI training run may exceed a critical compute threshold (measured in FLOP, with figures such as 10^25 FLOP cited as an initial ceiling), with the threshold revised regularly by an expert panel calibrated against capability evaluations. → chip-level telemetry, secure compute receipts, cloud usage logs linked to KYC, on-site audits of data centres and challenge inspections
- AI chips must carry tamper-proof FLOP caps (built in at manufacture or retrofitted) that track compute use and automatically halt a training run once a threshold set by a governance body is reached, using hardware designs that body certifies. → secure hardware receipts audited periodically or in real time, plus physical audits or on-site inspections of high-risk actors
- Chips must carry an offline licensing mechanism that gives each chip a finite FLOP budget, after which its users must obtain a new licence from a central authority (national regulator or treaty body), which may deny renewal. → licence renewal controlled by a trusted authority, with chips periodically checking in
- Regulators must mandate limits on inter-chip bandwidth or maximum cluster size for frontier-relevant hardware, chip makers must produce hardware that enforces them, and data centres must be certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry
- Large-scale or high-risk training must use chips that encrypt model weights, so that a model cannot be deployed or transferred until an oversight body grants a decryption key after assessing its risks. → audits of training facilities for model-locking hardware and monitoring of public model releases
- Firms making chip-making tools, components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for components on a regularly updated register of items critical to frontier chip production. → tagging of parts, supply-chain audits, on-site inspections of suppliers and fabs, downstream due diligence
- All manufacturers of qualifying high-performance AI chips must register their facilities with an international body and report production volumes, technical specifications, sales and destinations. → regular and surprise audits cross-checking registry entries against fab logs, shipping documents and customer data
- Large-scale cloud compute providers must apply KYC checks to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity to regulators. → regulator inspection of KYC records, usage logs and system configurations, cross-checked against watchlists
- Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier, with its ownership, transfers, location and declared use recorded in a central registry. → routine third-party audits of facilities, automated anomaly detection, surprise inspections and customs checks
- Chip-producing countries must allocate production quotas for high-performance AI chips to domestic manufacturers under an international agreement, and chipmakers must obtain a licence to manufacture above defined thresholds. → wafer batches logged on a tamper-proof ledger, verified by regulators and international inspection teams against factory output and shipping data
- High-performance AI chips may be exported only under national export licences issued against shared control lists, to approved buyers and within buyer-specific quotas. → end-use reporting, on-site inspections of major buyers, chip identifiers and information sharing between states
- States must make mandatory declarations of data-centre infrastructure to a dedicated AI oversight body. → ?
- Facilities suspected of exceeding compute thresholds must be open to challenge inspections. → challenge inspections (the obligation is itself the check)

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
