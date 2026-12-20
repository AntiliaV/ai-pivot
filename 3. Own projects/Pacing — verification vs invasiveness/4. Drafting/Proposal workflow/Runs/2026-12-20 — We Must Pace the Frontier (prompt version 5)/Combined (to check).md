# We Must Pace the Frontier: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 42 of 43 passages found word for word in the source.
- run-2.json: 34 of 35 passages found word for word in the source.
- run-3.json: 34 of 35 passages found word for word in the source.

Kind of text, as each run gave it: essay; essay; essay.

## To look at first

- run-1.json: passage not found. O6: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-2.json: passage not found. O4: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-3.json: passage not found. O5: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-1.json, O5 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- run-1.json, O6 (Approved training): marked as adopted, and a passage has a word such as "could" or "may"
- run-2.json, O4 (Approved training): marked as adopted, and a passage has a word such as "could" or "may"
- run-2.json, O7 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- run-3.json, O4 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- run-3.json, O5 (Approved training): marked as adopted, and a passage has a word such as "could" or "may"
- Compute cap: raised as an option in 3 of 3 runs, and found as a rule in 0
- Training pause: raised as an option in 3 of 3 runs, and found as a rule in 0
- Approved training: raised as an option in 3 of 3 runs, and found as a rule in 3
- Release gating: raised as an option in 3 of 3 runs, and found as a rule in 3
- Limits on AI improving AI: raised as an option in 3 of 3 runs, and found as a rule in 3
- How it handles physical compute: the runs differ (Kept unconditionally; Kept unconditionally; Kept with restrictions)
- Approved training: found by 3 of 3 runs, not on the site for this proposal
- Compute cap: on the site for this proposal, found by no run
- How it handles physical compute: the site says "Kept unconditionally", 1 of 3 runs say otherwise

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 0 of 3 runs | 0 of 3 runs | main limit |
| Training pause | 0 of 3 runs | 0 of 3 runs | no |
| Approved training | 3 of 3 runs | 3 of 3 runs | no |
| Release gating | 3 of 3 runs | 3 of 3 runs | main limit |
| Limits on AI improving AI | 3 of 3 runs | 3 of 3 runs | main limit |
| Chip production cap | 0 of 3 runs | 0 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O7. [option: option, start, all] Legislation could limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the ingredients of frontier models that could be limited). (p. 1) Raised as an option, so not counted.
- run-1: O16. [option: option, later, all] Participating governments could agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development (Level 4 of global pacing). (p. 1) Filed under Training pause, with this rule as the second fit.
- run-2: O5. [option: option, start, all] Limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the 'ingredients' of frontier models that pacing could limit). (p. 1) Raised as an option, so not counted.
- run-2: O10. [option: option, later, all] Under a global agreement, participating governments agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.
- run-3: O6. [option: option, start, all] Legislation could limit the amount of compute that can be used for AI capabilities R&D (and, per Part 1, the training compute going into frontier models). (p. 1) Raised as an option, so not counted.
- run-3: O12. [option: option, later, all] In a global agreement (Level 4), participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.

### Training pause

- run-1: O16. [option: option, later, all] Participating governments could agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development (Level 4 of global pacing). (p. 1) Raised as an option, so not counted.
- run-2: O10. [option: option, later, all] Under a global agreement, participating governments agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. (p. 1) Raised as an option, so not counted.
- run-3: O12. [option: option, later, all] In a global agreement (Level 4), participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. (p. 1) Raised as an option, so not counted.

### Approved training

- run-1: O6. [main: adopted, start, all] A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach those thresholds without meeting the requirements (the 'checkpoints' scheme: models with capability X need certifications of alignment properties Y and Z). (p. 1) Also fits: Release gating.
- run-1: O8. [option: option, start, all] Pacing could limit the nature of frontier training runs. (p. 1) Raised as an option, so not counted.
- run-1: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases (and internal frontier training or deployments) that present an unacceptable risk, subject to a well-defined administrative process. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-2: O4. [main: adopted, start, all] A qualified agency (such as CAISSI) sets capability thresholds with matching safety and security requirements (certified by evaluations, interpretability analyses and audits of training environments), and the training or deployment of models that reach a threshold without meeting its requirements is blocked. (p. 1) Also fits: Release gating.
- run-2: O6. [option: option, start, all] Limit the nature of frontier training runs as an 'ingredient' of frontier models. (p. 1) Raised as an option, so not counted.
- run-2: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous mandatory testing by government agencies or licensed third parties (including red teaming of weight and algorithmic-secret protection), and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a defined administrative process. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-3: O5. [main: adopted, start, all] Legislation would direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting them (for example, a model able to escape most common sandboxing must come with certified alignment properties). (p. 1) Also fits: Release gating.
- run-3: O7. [option: option, start, all] Pacing could limit the nature of frontier training runs. (p. 1) Raised as an option, so not counted.
- run-3: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national-security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. (p. 1) Filed under Release gating, with this rule as the second fit.

### Release gating

- run-1: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases (and internal frontier training or deployments) that present an unacceptable risk, subject to a well-defined administrative process. (p. 1) Also fits: Approved training.
- run-1: O14. [option: option, later, all] The US and China could agree that both test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body (Level 2 of global pacing). (p. 1) Raised as an option, so not counted.
- run-1: O6. [main: adopted, start, all] A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach those thresholds without meeting the requirements (the 'checkpoints' scheme: models with capability X need certifications of alignment properties Y and Z). (p. 1) Filed under Approved training, with this rule as the second fit.
- run-2: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous mandatory testing by government agencies or licensed third parties (including red teaming of weight and algorithmic-secret protection), and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a defined administrative process. (p. 1) Also fits: Approved training.
- run-2: O8. [option: option, later, all] Under a global agreement, both sides (the US and China) test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. (p. 1) Raised as an option, so not counted.
- run-2: O4. [main: adopted, start, all] A qualified agency (such as CAISSI) sets capability thresholds with matching safety and security requirements (certified by evaluations, interpretability analyses and audits of training environments), and the training or deployment of models that reach a threshold without meeting its requirements is blocked. (p. 1) Filed under Approved training, with this rule as the second fit.
- run-3: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national-security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. (p. 1) Also fits: Approved training.
- run-3: O10. [option: option, later, all] In a global agreement (Level 2), the US and China would both test their models for acute risks in cybersecurity, biology and alignment before release, possibly through a global standards body. (p. 1) Raised as an option, so not counted.
- run-3: O5. [main: adopted, start, all] Legislation would direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting them (for example, a model able to escape most common sandboxing must come with certified alignment properties). (p. 1) Filed under Approved training, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O5. [main: adopted, start, all] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period set at perhaps 60 to 90 days initially, which a qualified agency may increase substantially, with narrow exceptions for alignment, security and safety work. (p. 1)
- run-1: O15. [option: option, later, all] States could agree to some kind of 'speed limit' on the rate of recursive self-improvement, analogous to the SALT caps on missiles (Level 3 of global pacing). (p. 1) Raised as an option, so not counted.
- run-2: O7. [main: adopted, start, all] Impose a waiting period, initially perhaps 60 to 90 days and extendable by a qualified agency, during which a frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). (p. 1)
- run-2: O9. [option: option, later, all] Under a global agreement, set some kind of 'speed limit' on the rate of recursive self-improvement, slowing it from 'extremely fast' to 'only somewhat fast'. (p. 1) Raised as an option, so not counted.
- run-3: O4. [main: adopted, start, all] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier AI models during a waiting period set at perhaps 60 to 90 days initially, which a qualified agency may increase substantially, with narrowly scoped exceptions for alignment, security and safety testing. (p. 1)
- run-3: O11. [option: option, later, all] In a global agreement (Level 3), states would set a “speed limit” on the rate of recursive self-improvement. (p. 1) Raised as an option, so not counted.

## Obligations filed under no pacing rule

- run-1: O1. [secondary] Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access (desks, badges, laptops, tools and permissions comparable to internal risk-assessment teams) so they can verify adherence to safety practices and commitments and report incidents; Anthropic commits to this unilaterally and governments should require it of all frontier companies. (p. 1) Not itself a limit on pace: it is the verification mechanism that makes pacing commitments checkable.
- run-1: O2. [secondary] Frontier AI companies must complete risk assessments (covering alignment, monitoring and security risks) each time they begin training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. (p. 1) Not itself a limit on pace: a duty to assess and report that makes training and deployment checkable.
- run-1: O4. [secondary] Testing and auditing must include red teaming of frontier companies' protection of model weights and algorithmic secrets, and companies must strengthen security to prevent model weight theft. (p. 1) Not itself a limit on pace: security against theft keeps the pace limits from being bypassed by others.
- run-1: O9. [secondary] Frontier AI companies in democratic countries should coordinate, voluntarily and in parallel with regulation, to set common safety standards and limits on the rate of unchecked AI progress. (p. 1) A limit on pace whose form is left open (an agreed industry rate limit), so it fits none of the rules. Suggested rule: Industry-agreed rate limit.
- run-1: O10. [secondary] The US government should issue a narrow antitrust waiver (or otherwise mediate) so that frontier companies can hold safety and pacing discussions. (p. 1) Not itself a limit on pace: it enables industry coordination on pacing to be lawful.
- run-1: O11. [secondary] The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and on remote access by China to data centres, and Congress should pass the MATCH, AI OVERWATCH and Chip Security acts. (p. 1) Not itself a limit on pace: a control on transfers that protects the lead needed for pacing.
- run-1: O12. [secondary] Companies and the US government must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. (p. 1) Not itself a limit on pace: a control on transfer of capabilities that protects the lead needed for pacing.
- run-1: O13. [secondary] States could agree to prohibit certain narrow, obviously dangerous uses of AI, such as using AI to produce biological weapons or allowing users to do so (Level 1 of global pacing). (p. 1) A limit on dangerous uses rather than on development speed; it fits none of the rules (listed only as one level of possible agreement). Suggested rule: Use prohibition.
- run-2: O1. [secondary] Every frontier AI company must give a team of embedded third-party (or government) evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments, report incidents and assess alignment of models and training pipelines; Anthropic commits to this itself and asks governments to require it of the others. (p. 1) Not itself a limit on pace: it is the means of making pacing commitments checkable.
- run-2: O2. [secondary] Frontier AI companies must complete a risk assessment (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. (p. 1) Not itself a limit on pace: a duty to assess and report that makes limits checkable.
- run-2: O11. [secondary] Do not sell powerful AI chips or semiconductor manufacturing equipment to China, and crack down on chip smuggling and on Chinese remote access to data centers, including by passing the MATCH, AI OVERWATCH and Chip Security acts. (p. 1) Not itself a limit on the pace of those bound: a control on transfers that protects the lead the pacing depends on.
- run-2: O12. [secondary] Crack down on unauthorized distillation of frontier models by companies in authoritarian countries. (p. 1) Not itself a limit on the pace of those bound: a control on transfer of capabilities that protects the lead the pacing depends on.
- run-2: O13. [secondary] Strengthen security at AI companies to prevent theft of model weights and algorithmic secrets. (p. 1) Not itself a limit on pace: a control against transfer (theft) that protects the lead the pacing depends on.
- run-3: O1. [secondary] Every frontier AI company must give a team of embedded third-party evaluators (from government or government-licensed organisations) ongoing, roughly employee-like access, so they can verify adherence to safety practices and commitments, assess whether risk controls are adequate, and report incidents. (p. 1) Not itself a limit on pace: it is the means of verifying pacing commitments.
- run-3: O2. [secondary] Frontier AI companies must complete risk assessments (covering alignment, monitoring and security risks) each time they begin training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. (p. 1) Not itself a limit on pace: a duty to assess and report that makes training and deployment decisions checkable.
- run-3: O8. [secondary] The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and on remote access to data centers by China, and Congress should pass the MATCH, AI OVERWATCH and Chip Security acts. (p. 1) Not itself a limit on pace for the bound actors: a control on transfers that preserves the lead needed to pace.
- run-3: O9. [secondary] Governments and companies must crack down on unauthorized distillation of frontier models by companies in authoritarian countries, and frontier companies must strengthen security to prevent theft of model weights and algorithmic secrets. (p. 1) Not itself a limit on pace: a control on transfer of models and secrets that preserves the lead needed to pace.

## The verification the proposal names

### run-1

- Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access (desks, badges, laptops, tools and permissions comparable to internal risk-assessment teams) so they can verify adherence to safety practices and commitments and report incidents; Anthropic commits to this unilaterally and governments should require it of all frontier companies. → evaluators may publish findings, including on the access they did or did not receive, without editorial control
- Frontier AI companies must complete risk assessments (covering alignment, monitoring and security risks) each time they begin training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases (and internal frontier training or deployments) that present an unacceptable risk, subject to a well-defined administrative process. → mandatory testing by government agencies and/or licensed third-party organisations
- Testing and auditing must include red teaming of frontier companies' protection of model weights and algorithmic secrets, and companies must strengthen security to prevent model weight theft. → red teaming (strong adversarial testing) of weight and secret protection
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period set at perhaps 60 to 90 days initially, which a qualified agency may increase substantially, with narrow exceptions for alignment, security and safety work. → embedded evaluators, named as the key to verifying any pacing commitment
- A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach those thresholds without meeting the requirements (the 'checkpoints' scheme: models with capability X need certifications of alignment properties Y and Z). → certifications through evaluations, interpretability analyses and audits of training environments, as an extension of the testing and auditing process
- Legislation could limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the ingredients of frontier models that could be limited). → ?
- Pacing could limit the nature of frontier training runs. → to be discussed with embedded evaluators (no specific check named)
- Frontier AI companies in democratic countries should coordinate, voluntarily and in parallel with regulation, to set common safety standards and limits on the rate of unchecked AI progress. → verifiability provided by permanent embedded evaluators
- The US government should issue a narrow antitrust waiver (or otherwise mediate) so that frontier companies can hold safety and pacing discussions. → ?
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and on remote access by China to data centres, and Congress should pass the MATCH, AI OVERWATCH and Chip Security acts. → ?
- Companies and the US government must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. → ?
- States could agree to prohibit certain narrow, obviously dangerous uses of AI, such as using AI to produce biological weapons or allowing users to do so (Level 1 of global pacing). → ?
- The US and China could agree that both test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body (Level 2 of global pacing). → testing through a global standards body (verifying that no secret untested models exist is named as the difficulty)
- States could agree to some kind of 'speed limit' on the rate of recursive self-improvement, analogous to the SALT caps on missiles (Level 3 of global pacing). → ?
- Participating governments could agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development (Level 4 of global pacing). → monitoring, with a very high level of confidence in verification required

### run-2

- Every frontier AI company must give a team of embedded third-party (or government) evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments, report incidents and assess alignment of models and training pipelines; Anthropic commits to this itself and asks governments to require it of the others. → the embedded evaluators themselves check practices on site
- Frontier AI companies must complete a risk assessment (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. → key information shared with independent evaluators and/or regulators
- Frontier AI models must undergo rigorous mandatory testing by government agencies or licensed third parties (including red teaming of weight and algorithmic-secret protection), and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a defined administrative process. → mandatory testing by government agencies or licensed third parties, including red teaming
- A qualified agency (such as CAISSI) sets capability thresholds with matching safety and security requirements (certified by evaluations, interpretability analyses and audits of training environments), and the training or deployment of models that reach a threshold without meeting its requirements is blocked. → certifications from evaluations, interpretability analyses and training-environment audits, as an extension of government testing and auditing
- Limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the 'ingredients' of frontier models that pacing could limit). → ?
- Limit the nature of frontier training runs as an 'ingredient' of frontier models. → ?
- Impose a waiting period, initially perhaps 60 to 90 days and extendable by a qualified agency, during which a frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). → ?
- Under a global agreement, both sides (the US and China) test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. → a global standards body, with verification of untested secret models flagged as the difficulty
- Under a global agreement, set some kind of 'speed limit' on the rate of recursive self-improvement, slowing it from 'extremely fast' to 'only somewhat fast'. → ?
- Under a global agreement, participating governments agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. → monitoring, unspecified, needing very high confidence
- Do not sell powerful AI chips or semiconductor manufacturing equipment to China, and crack down on chip smuggling and on Chinese remote access to data centers, including by passing the MATCH, AI OVERWATCH and Chip Security acts. → ?
- Crack down on unauthorized distillation of frontier models by companies in authoritarian countries. → ?
- Strengthen security at AI companies to prevent theft of model weights and algorithmic secrets. → red teaming of companies' protection of weights and algorithmic secrets

### run-3

- Every frontier AI company must give a team of embedded third-party evaluators (from government or government-licensed organisations) ongoing, roughly employee-like access, so they can verify adherence to safety practices and commitments, assess whether risk controls are adequate, and report incidents. → ?
- Frontier AI companies must complete risk assessments (covering alignment, monitoring and security risks) each time they begin training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national-security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. → mandatory testing by government agencies or licensed third parties, including red teaming of weight and algorithmic-secret protection
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier AI models during a waiting period set at perhaps 60 to 90 days initially, which a qualified agency may increase substantially, with narrowly scoped exceptions for alignment, security and safety testing. → embedded evaluators, named as the means of verifying any pacing commitments
- Legislation would direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting them (for example, a model able to escape most common sandboxing must come with certified alignment properties). → certifications from evaluations, interpretability analyses and audits of training environments, as an extension of the agency's testing and auditing process
- Legislation could limit the amount of compute that can be used for AI capabilities R&D (and, per Part 1, the training compute going into frontier models). → ?
- Pacing could limit the nature of frontier training runs. → ?
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and on remote access to data centers by China, and Congress should pass the MATCH, AI OVERWATCH and Chip Security acts. → ?
- Governments and companies must crack down on unauthorized distillation of frontier models by companies in authoritarian countries, and frontier companies must strengthen security to prevent theft of model weights and algorithmic secrets. → ?
- In a global agreement (Level 2), the US and China would both test their models for acute risks in cybersecurity, biology and alignment before release, possibly through a global standards body. → a global standards body
- In a global agreement (Level 3), states would set a “speed limit” on the rate of recursive self-improvement. → ?
- In a global agreement (Level 4), participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. → monitoring (not specified)

### On the site

- Part 1:
- Each frontier company opens its safety practices to independent review → Embedded evaluators with employee-like access
- Common limits among companies in democratic countries, backed by regulation and based on capabilities → ?
- Global agreements with China, from bans on narrow dangerous uses to a full pause → ?
- Part 2:
- Risk assessments before each frontier model is trained or used internally, with serious incidents disclosed → Key content shared with independent evaluators or regulators
- Mandatory testing of frontier models for biology, cyber, loss-of-control and national-security risks → Government agencies or licensed third parties, with the power to block releases and internal training
- A waiting period before a more capable model may be used to improve future models → ?
- Capability thresholds, with training or deployment blocked unless safety and security requirements are met → Testing and auditing by a qualified agency

## The three classifications

| | run-1 | run-2 | run-3 | On the site |
|----|----|----|----|----|
| How it handles physical compute | Kept unconditionally | Kept unconditionally | Kept with restrictions | Kept unconditionally |
| How it handles software progress | Restricted | Restricted | Restricted | Restricted |
| Who it binds | National law | National law | National law | National law |
