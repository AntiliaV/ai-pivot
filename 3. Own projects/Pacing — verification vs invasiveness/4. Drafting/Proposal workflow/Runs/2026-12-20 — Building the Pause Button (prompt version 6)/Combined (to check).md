# Building the Pause Button: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 45 of 45 passages found word for word in the source.
- run-2.json: 39 of 39 passages found word for word in the source.
- run-3.json: 44 of 44 passages found word for word in the source.

Kind of text, as each run gave it: report or study; report or study; report or study.

## To look at first

- run-1.json, O5 (Release gating): marked as adopted, and a passage has a word such as "could" or "may"
- run-3.json, O5 (Release gating): marked as adopted, and a passage has a word such as "could" or "may"
- Release gating: found by every run, marked as a main limit by 2 of 3

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 3 of 3 runs | 3 of 3 runs | main limit |
| Training pause | 0 of 3 runs | 0 of 3 runs | no |
| Approved training | 3 of 3 runs | 3 of 3 runs | main limit |
| Release gating | 3 of 3 runs | 2 of 3 runs | also contains |
| Limits on AI improving AI | 0 of 3 runs | 0 of 3 runs | no |
| Chip production cap | 3 of 3 runs | 3 of 3 runs | main limit |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O1. [main: adopted, start, all] No actor may run an AI training run beyond a set compute threshold (measured in FLOP), with the threshold revised regularly by an expert panel or empowered regulators as algorithms improve. (p. 4)
- run-1: O2. [secondary: adopted, later, all] Chips must carry tamper-proof FLOP caps, built in at manufacture or retrofitted, that halt or shut down operations once a threshold set by a governance body (which also certifies the hardware designs and authorises firmware updates) is reached. (p. 9)
- run-1: O4. [main: adopted, start, all] Regulators must mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware; chipmakers must build hardware that enforces them and data centres must be certified as compliant (fixed-set mechanisms), used only together with mechanisms that limit total compute. (p. 12)
- run-1: O3. [main: adopted, start, all] Chips must have a finite licensed FLOP budget (offline licensing), set by a central authority such as a national regulator or treaty body; once it is used up, operators must get a renewed licence, which can be refused on grounds of risk, legal status or compliance. (p. 11) Filed under Approved training, with this rule as the second fit.
- run-2: O1. [main: adopted, start, all] No AI training run may exceed an agreed compute (FLOP) threshold, which an expert panel revises over time; the text does not fix the number, citing 10^25 FLOP only as an example from other proposals. (p. 4)
- run-2: O4. [main: adopted, start, all] Regulators must mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware, chipmakers must build hardware enforcing them, and data centers must be certified as compliant. (p. 12)
- run-2: O3. [main: adopted, start, all] Chips must carry offline licences giving a finite FLOP budget, after which their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which can deny renewal in high-risk contexts. (p. 11) Filed under Approved training, with this rule as the second fit.
- run-3: O1. [main: adopted, start, all] No AI training run may exceed a critical compute threshold (measured in FLOP), with regulators empowered to revise the threshold quickly as algorithmic efficiency improves; the proposal fixes no number of its own. (p. 3) Also fits: Training pause.
- run-3: O4. [main: adopted, start, all] Regulators mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip manufacturers must produce hardware that enforces them, and data centres are brought into compliance through certification and oversight. (p. 12)
- run-3: O3. [main: adopted, start, all] Chips are given a finite FLOP budget under offline licensing, so that once it is exhausted their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which may deny renewal in high-risk contexts; training runs above a certain scale are possible only with such renewed, externally validated access. (p. 11) Filed under Approved training, with this rule as the second fit.

### Training pause

- run-3: O1. [main: adopted, start, all] No AI training run may exceed a critical compute threshold (measured in FLOP), with regulators empowered to revise the threshold quickly as algorithmic efficiency improves; the proposal fixes no number of its own. (p. 3) Filed under Compute cap, with this rule as the second fit.

### Approved training

- run-1: O3. [main: adopted, start, all] Chips must have a finite licensed FLOP budget (offline licensing), set by a central authority such as a national regulator or treaty body; once it is used up, operators must get a renewed licence, which can be refused on grounds of risk, legal status or compliance. (p. 11) Also fits: Compute cap.
- run-2: O3. [main: adopted, start, all] Chips must carry offline licences giving a finite FLOP budget, after which their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which can deny renewal in high-risk contexts. (p. 11) Also fits: Compute cap.
- run-3: O3. [main: adopted, start, all] Chips are given a finite FLOP budget under offline licensing, so that once it is exhausted their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which may deny renewal in high-risk contexts; training runs above a certain scale are possible only with such renewed, externally validated access. (p. 11) Also fits: Compute cap.

### Release gating

- run-1: O5. [secondary: adopted, later, all] Large-scale or high-risk training must use chips that encrypt model weights (model locking), so a model cannot be deployed or transferred until an oversight body that assesses its risks issues a decryption key. (p. 13)
- run-2: O5. [main: adopted, start, all] Large-scale or high-risk training must use chips that encrypt model weights, so that a model cannot be deployed or transferred until an oversight body that assesses its risks issues a decryption key. (p. 13)
- run-3: O5. [main: adopted, start, all] Large-scale or high-risk training must use chips that encrypt model weights (model locking), so that a model cannot be deployed or transferred until an oversight body has assessed its risks and issued a decryption key. (p. 13)

### Chip production cap

- run-1: O10. [main: adopted, start, all] High-performance AI chip production must stay within quotas allocated by countries or blocs to domestic manufacturers and coordinated internationally, with chipmakers needing a licence to manufacture above defined thresholds. (p. 20)
- run-2: O10. [main: adopted, start, all] Producing countries must cap high-performance AI chip output through production quotas allocated to domestic manufacturers and coordinated internationally, with chipmakers needing a licence to manufacture above defined thresholds. (p. 20)
- run-3: O10. [main: adopted, start, all] Countries or blocs allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated internationally, so that chip output is capped and chipmakers need a licence to manufacture above defined thresholds. (p. 20)

## Obligations filed under no pacing rule

- run-1: O6. [secondary] Firms in chip-tool manufacturing, component production and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical to frontier chip production. (p. 15) Not itself a limit on pace: a declaration and tracking duty that makes production limits checkable.
- run-1: O7. [secondary] All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. (p. 17) Not itself a limit on pace: a register and reporting duty.
- run-1: O8. [secondary] Large-scale compute providers must apply know-your-customer checks to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity. (p. 18) Not itself a limit on pace: an access control and reporting duty that makes limits enforceable.
- run-1: O9. [secondary] Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier in a central registry of ownership, transfers, location and declared use, with customs inspecting shipments and seizing undeclared hardware. (p. 19) Not itself a limit on pace: a chip register and tracking duty.
- run-1: O11. [secondary] Sales and transfers of high-performance AI chips across borders must go through export controls with control lists, pre-approval and buyer-specific quotas, licensed by national agencies under parameters set by a multilateral body. (p. 21) Not itself a limit on pace: a control on transfers of chips.
- run-1: O12. [secondary] Operators must make mandatory declarations of their data centre infrastructure to a dedicated AI oversight body. (p. 25) Not itself a limit on pace: a duty to declare that makes limits checkable.
- run-2: O2. [secondary] AI chips must carry tamper-proof FLOP caps, built in at manufacture or retrofitted, in hardware designs certified by a governance body, that halt a training run about to exceed its authorised compute limit. (p. 9) Not a separate limit on pace: it enforces the compute threshold (O1) in the chip hardware.
- run-2: O6. [secondary] Firms making chip-making tools, critical components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of regulated components. (p. 15) Not a limit on pace: a register and declaration duty that makes chip production traceable.
- run-2: O7. [secondary] All manufacturers of qualifying high-performance AI chips must register their facilities with an international registry and report production volumes, technical specifications, sales records and destinations. (p. 17) Not a limit on pace: a register and reporting duty.
- run-2: O8. [secondary] Large-scale compute providers must apply KYC to users exceeding defined compute thresholds, log all access and usage by identity, deny compute above regulatory thresholds to unverified users, and report suspicious activity. (p. 18) Not a limit on pace: identity checks, logging and reporting that make compute limits enforceable.
- run-2: O9. [secondary] Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier, and its ownership, transfers, usage location and declared purpose logged in a central registry. (p. 19) Not a limit on pace: a chip register that makes the compute limits checkable.
- run-2: O11. [secondary] Sales and transfers of high-performance AI chips must go only to approved buyers through export licences, control lists, pre-approval and buyer-specific quotas set by a multilateral body and enforced by national export agencies. (p. 21) Not a limit on pace in itself: a control on transfers of chips to other actors.
- run-2: O12. [secondary] Operators must make mandatory declarations of their data center infrastructure to a dedicated AI oversight body. (p. 25) Not a limit on pace: a declaration duty that makes compute limits checkable.
- run-3: O2. [secondary] AI chips must carry tamper-proof FLOP caps (built in at manufacture or retrofitted) that automatically halt or shut down operations once a predefined compute threshold is reached, with a governance body defining the allowable thresholds, certifying the hardware designs and authorising firmware updates. (p. 9) Not itself a limit on pace: a hardware mechanism that enforces the compute threshold of O1.
- run-3: O6. [secondary] Firms making chip tools, components and advanced fabs must declare and record transfers of items on a regularly updated register of regulated components critical for frontier chip production, under an international oversight body. (p. 15) Not itself a limit on pace: a register and declaration duty that makes the limits checkable and prevents illicit chip production.
- run-3: O7. [secondary] All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. (p. 16) Not itself a limit on pace: a registry and reporting duty that makes production and export limits checkable.
- run-3: O8. [secondary] Large-scale compute providers must apply KYC to users exceeding defined compute thresholds, log all access and usage tied to user identities, deny compute above regulatory thresholds to unverified users and report suspicious activity to regulators. (p. 18) Not itself a limit on pace: an identity, logging and reporting duty that makes the compute limit enforceable for cloud access.
- run-3: O9. [secondary] All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier, and a central tamper-proof registry must record their ownership, transfers, usage location and declared purposes. (p. 19) Not itself a limit on pace: a chip register and tracking duty that lets regulators detect hidden clusters and violations.
- run-3: O11. [secondary] A global export control regime restricts sales and transfers of high-performance AI chips to approved actors and destinations through control lists, pre-approval and buyer-specific quotas, with national agencies issuing or denying export licences. (p. 21) Not itself a limit on pace: a control on transfers that keeps frontier compute from unregulated actors.
- run-3: O12. [secondary] States make mandatory declarations of their data centre infrastructure to a dedicated AI oversight body and accept challenge inspections of facilities suspected of exceeding compute thresholds. (p. 25) Not itself a limit on pace: a declaration and inspection duty that makes the compute threshold checkable.

## The verification the proposal names

### run-1

- No actor may run an AI training run beyond a set compute threshold (measured in FLOP), with the threshold revised regularly by an expert panel or empowered regulators as algorithms improve. → chip-level telemetry, compute receipts, cloud usage logs, on-site audits of data centers and challenge inspections
- Chips must carry tamper-proof FLOP caps, built in at manufacture or retrofitted, that halt or shut down operations once a threshold set by a governance body (which also certifies the hardware designs and authorises firmware updates) is reached. → audit of secure hardware compute receipts; physical audits or on-site inspections of large clusters
- Chips must have a finite licensed FLOP budget (offline licensing), set by a central authority such as a national regulator or treaty body; once it is used up, operators must get a renewed licence, which can be refused on grounds of risk, legal status or compliance. → licence renewal check-ins controlled by a trusted authority
- Regulators must mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware; chipmakers must build hardware that enforces them and data centres must be certified as compliant (fixed-set mechanisms), used only together with mechanisms that limit total compute. → in-person audits, cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry
- Large-scale or high-risk training must use chips that encrypt model weights (model locking), so a model cannot be deployed or transferred until an oversight body that assesses its risks issues a decryption key. → audits of training facilities for locking hardware; monitoring of public model releases
- Firms in chip-tool manufacturing, component production and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of components critical to frontier chip production. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs
- All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries with fab logs, customs and buyer data
- Large-scale compute providers must apply know-your-customer checks to users above defined compute thresholds, log identity-linked usage, deny compute above regulatory thresholds to unverified users and report suspicious activity. → regulator inspection of KYC records, usage logs and configurations; watchlist cross-checks
- Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier in a central registry of ownership, transfers, location and declared use, with customs inspecting shipments and seizing undeclared hardware. → routine third-party audits of facilities, anomaly detection and surprise inspections
- High-performance AI chip production must stay within quotas allocated by countries or blocs to domestic manufacturers and coordinated internationally, with chipmakers needing a licence to manufacture above defined thresholds. → tamper-proof ledger of wafer batches checked against factory output and shipping data; audits and random inspections
- Sales and transfers of high-performance AI chips across borders must go through export controls with control lists, pre-approval and buyer-specific quotas, licensed by national agencies under parameters set by a multilateral body. → end-use reporting, on-site inspections of buyers, chip identifiers and information sharing between states
- Operators must make mandatory declarations of their data centre infrastructure to a dedicated AI oversight body. → ?

### run-2

- No AI training run may exceed an agreed compute (FLOP) threshold, which an expert panel revises over time; the text does not fix the number, citing 10^25 FLOP only as an example from other proposals. → chip-level telemetry, secure compute receipts, cloud usage logs linked to KYC, on-site audits of data centers and challenge inspections
- AI chips must carry tamper-proof FLOP caps, built in at manufacture or retrofitted, in hardware designs certified by a governance body, that halt a training run about to exceed its authorised compute limit. → secure hardware receipts audited periodically or in real time, plus physical audits or on-site inspections of high-risk actors
- Chips must carry offline licences giving a finite FLOP budget, after which their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which can deny renewal in high-risk contexts. → chips periodically check in with a trusted authority to request licence extensions
- Regulators must mandate limits on interconnect bandwidth or maximum cluster size for frontier-relevant hardware, chipmakers must build hardware enforcing them, and data centers must be certified as compliant. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and interconnect telemetry
- Large-scale or high-risk training must use chips that encrypt model weights, so that a model cannot be deployed or transferred until an oversight body that assesses its risks issues a decryption key. → audits of training facilities for locking hardware and monitoring of public model releases
- Firms making chip-making tools, critical components and advanced fabs must make mandatory declarations and keep tamper-resistant transfer records for items on a regularly updated register of regulated components. → chain-of-custody tags, supply chain audits, on-site inspections of suppliers and fabs, downstream due diligence
- All manufacturers of qualifying high-performance AI chips must register their facilities with an international registry and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries against fab logs, customs documents and buyer data
- Large-scale compute providers must apply KYC to users exceeding defined compute thresholds, log all access and usage by identity, deny compute above regulatory thresholds to unverified users, and report suspicious activity. → regulators inspect providers' KYC records, usage logs and configurations; cross-checks against watchlists
- Every high-performance AI chip above a compute threshold must be registered at manufacture with a cryptographic identifier, and its ownership, transfers, usage location and declared purpose logged in a central registry. → routine third-party audits of facilities hosting high-risk chips, automated anomaly detection and surprise inspections
- Producing countries must cap high-performance AI chip output through production quotas allocated to domestic manufacturers and coordinated internationally, with chipmakers needing a licence to manufacture above defined thresholds. → wafer batches logged on a tamper-proof ledger and checked by regulators and international inspection teams against factory output and shipping data
- Sales and transfers of high-performance AI chips must go only to approved buyers through export licences, control lists, pre-approval and buyer-specific quotas set by a multilateral body and enforced by national export agencies. → end-use reporting, on-site inspections of buyers, chip-level identifiers and information sharing between states
- Operators must make mandatory declarations of their data center infrastructure to a dedicated AI oversight body. → physical audits of data centers, with possible satellite and energy-use monitoring

### run-3

- No AI training run may exceed a critical compute threshold (measured in FLOP), with regulators empowered to revise the threshold quickly as algorithmic efficiency improves; the proposal fixes no number of its own. → chip-level telemetry and secure compute receipts audited periodically or in real time, cloud usage logs linked to KYC identities, on-site audits of major data centres and challenge inspections
- AI chips must carry tamper-proof FLOP caps (built in at manufacture or retrofitted) that automatically halt or shut down operations once a predefined compute threshold is reached, with a governance body defining the allowable thresholds, certifying the hardware designs and authorising firmware updates. → secure hardware receipts of computation audited periodically or in real time, plus physical audits or on-site inspections of high-risk actors
- Chips are given a finite FLOP budget under offline licensing, so that once it is exhausted their operators must obtain a renewed licence from a central authority (national regulator or treaty body), which may deny renewal in high-risk contexts; training runs above a certain scale are possible only with such renewed, externally validated access. → chips periodically check in with a trusted authority to request licence extensions, which can be denied
- Regulators mandate limits on interconnect bandwidth or maximum cluster sizes for frontier-relevant hardware, chip manufacturers must produce hardware that enforces them, and data centres are brought into compliance through certification and oversight. → in-person audits, surveillance cameras, cable inspections, tamper-resistant enclosures and telemetry showing interconnect topology
- Large-scale or high-risk training must use chips that encrypt model weights (model locking), so that a model cannot be deployed or transferred until an oversight body has assessed its risks and issued a decryption key. → audits of training facilities to confirm locking hardware is used, and monitoring of public model releases by known labs
- Firms making chip tools, components and advanced fabs must declare and record transfers of items on a regularly updated register of regulated components critical for frontier chip production, under an international oversight body. → chain-of-custody tags on parts, supply chain audits, on-site inspections of suppliers and fabs, and downstream due diligence
- All manufacturers of qualifying high-performance AI chips must register their facilities with a global compute supply registry and report production volumes, technical specifications, sales records and destinations. → regular and surprise audits cross-checking registry entries against fab output logs, customs and shipping documents and cloud purchase data
- Large-scale compute providers must apply KYC to users exceeding defined compute thresholds, log all access and usage tied to user identities, deny compute above regulatory thresholds to unverified users and report suspicious activity to regulators. → regulators inspect providers' KYC records, usage logs and configurations, with watchlist cross-checks
- All high-performance AI chips above a compute threshold must be registered at manufacture with a cryptographic identifier, and a central tamper-proof registry must record their ownership, transfers, usage location and declared purposes. → routine third-party audits of facilities hosting high-risk chips, automated anomaly detection and surprise inspections
- Countries or blocs allocate production quotas for high-performance AI chips to domestic manufacturers, coordinated internationally, so that chip output is capped and chipmakers need a licence to manufacture above defined thresholds. → wafer batches logged on a tamper-proof ledger and checked by regulators and international inspectors against factory output and shipping data
- A global export control regime restricts sales and transfers of high-performance AI chips to approved actors and destinations through control lists, pre-approval and buyer-specific quotas, with national agencies issuing or denying export licences. → end-use and end-user reporting, on-site inspections of major buyers, chip-level identifiers and information sharing between states
- States make mandatory declarations of their data centre infrastructure to a dedicated AI oversight body and accept challenge inspections of facilities suspected of exceeding compute thresholds. → on-site audits of major data centres and challenge inspections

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
