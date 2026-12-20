# We Must Pace the Frontier: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 34 of 35 passages found word for word in the source.
- run-2.json: 40 of 42 passages found word for word in the source.
- run-3.json: 36 of 37 passages found word for word in the source.

Kind of text, as each run gave it: essay; essay; essay.

## To look at first

- run-1.json: passage not found. O7: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-2.json: passage not found. O6: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-2.json: passage not found. O6 (verification): not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-3.json: passage not found. O4: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-1.json, O5 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- run-1.json, O7 (Approved training): marked as adopted, and a passage has a word such as "could" or "may"
- run-2.json, O5 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- run-2.json, O6 (Approved training): marked as adopted, and a passage has a word such as "could" or "may"
- run-3.json, O4 (Approved training): marked as adopted, and a passage has a word such as "could" or "may"
- run-3.json, O5 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- Compute cap: raised as an option in 3 of 3 runs, and found as a rule in 0
- Training pause: raised as an option in 3 of 3 runs, and found as a rule in 0
- Approved training: raised as an option in 2 of 3 runs, and found as a rule in 3
- Release gating: raised as an option in 3 of 3 runs, and found as a rule in 3
- Limits on AI improving AI: raised as an option in 3 of 3 runs, and found as a rule in 3

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 0 of 3 runs | 0 of 3 runs | no |
| Training pause | 0 of 3 runs | 0 of 3 runs | no |
| Approved training | 3 of 3 runs | 3 of 3 runs | main limit |
| Release gating | 3 of 3 runs | 3 of 3 runs | main limit |
| Limits on AI improving AI | 3 of 3 runs | 3 of 3 runs | main limit |
| Chip production cap | 0 of 3 runs | 0 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O6. [option: option, start, all] Legislation could limit the amount of compute that can be used for AI capabilities R&D (including training compute) to moderate the rate of capability advance. (p. 1) Raised as an option, so not counted.
- run-1: O12. [option: option, later, all] Under an international agreement, participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.
- run-2: O7. [option: option, start, all] Legislation could limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the ingredients of frontier models to limit). (p. 1) Raised as an option, so not counted.
- run-2: O14. [option: option, later, all] Under a possible global agreement, participating governments would agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.
- run-3: O6. [option: option, start, all] Legislation could limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the 'ingredients' that could be limited). (p. 1) Raised as an option, so not counted.
- run-3: O13. [option: option, later, all] Participating governments would agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.

### Training pause

- run-1: O12. [option: option, later, all] Under an international agreement, participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. (p. 1) Raised as an option, so not counted.
- run-2: O14. [option: option, later, all] Under a possible global agreement, participating governments would agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development. (p. 1) Raised as an option, so not counted.
- run-3: O13. [option: option, later, all] Participating governments would agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development. (p. 1) Raised as an option, so not counted.

### Approved training

- run-1: O7. [main: adopted, start, all] A qualified agency (such as CAISSI) sets capability thresholds with corresponding safety and security requirements, and blocks the training or deployment of models that reach a threshold without meeting them (models with capability X need certifications of alignment properties Y and Z). (p. 1) Also fits: Release gating.
- run-1: O3. [main: adopted, start, all] Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-2: O6. [main: adopted, start, all] A qualified agency (such as CAISSI) sets capability thresholds with matching safety and security requirements (e.g. if a model can escape most sandboxing, alignment certifications are required), and blocks the training or deployment of models that reach a threshold without meeting the requirements. (p. 1) Also fits: Release gating.
- run-2: O8. [option: option, later, all] Pacing could limit the nature of training runs of frontier models. (p. 1) Raised as an option, so not counted.
- run-2: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-3: O4. [main: adopted, start, all] A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements and block the training or deployment of models that reach those thresholds without meeting the requirements (the 'checkpoint' approach: a model with capability X needs certified alignment properties Y and Z). (p. 1) Also fits: Release gating.
- run-3: O7. [option: option, start, all] Pacing could limit the nature of frontier training runs (what kinds of training runs may be done). (p. 1) Raised as an option, so not counted.
- run-3: O3. [main: adopted, start, all] Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Filed under Release gating, with this rule as the second fit.

### Release gating

- run-1: O3. [main: adopted, start, all] Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Also fits: Approved training.
- run-1: O10. [option: option, later, all] Under an international agreement, both sides (the US and China) would test their models before release for acute risks in cybersecurity, biology and alignment. (p. 1) Raised as an option, so not counted.
- run-1: O7. [main: adopted, start, all] A qualified agency (such as CAISSI) sets capability thresholds with corresponding safety and security requirements, and blocks the training or deployment of models that reach a threshold without meeting them (models with capability X need certifications of alignment properties Y and Z). (p. 1) Filed under Approved training, with this rule as the second fit.
- run-2: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. (p. 1) Also fits: Approved training.
- run-2: O12. [option: option, later, all] Under a possible global agreement, the US and China would each test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. (p. 1) Raised as an option, so not counted.
- run-2: O6. [main: adopted, start, all] A qualified agency (such as CAISSI) sets capability thresholds with matching safety and security requirements (e.g. if a model can escape most sandboxing, alignment certifications are required), and blocks the training or deployment of models that reach a threshold without meeting the requirements. (p. 1) Filed under Approved training, with this rule as the second fit.
- run-3: O3. [main: adopted, start, all] Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Also fits: Approved training.
- run-3: O11. [option: option, later, all] The US and China (and other states) would agree to test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. (p. 1) Raised as an option, so not counted.
- run-3: O4. [main: adopted, start, all] A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements and block the training or deployment of models that reach those thresholds without meeting the requirements (the 'checkpoint' approach: a model with capability X needs certified alignment properties Y and Z). (p. 1) Filed under Approved training, with this rule as the second fit.
- run-3: O5. [main: adopted, start, all] Legislation should impose a 'waiting period', initially perhaps 60 to 90 days and extendable substantially by a qualified agency, during which a frontier model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). (p. 1) Filed under Limits on AI improving AI, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O5. [main: adopted, start, all] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially. (p. 1)
- run-1: O11. [option: option, later, all] Under an international agreement, states would set some kind of speed limit on the rate of recursive self-improvement. (p. 1) Raised as an option, so not counted.
- run-2: O5. [main: adopted, start, all] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier AI models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially (with narrow exceptions for alignment, security and safety testing). (p. 1)
- run-2: O13. [option: option, later, all] Under a possible global agreement, states would set a 'speed limit' on the rate of recursive self-improvement, the process of models building future models. (p. 1) Raised as an option, so not counted.
- run-3: O5. [main: adopted, start, all] Legislation should impose a 'waiting period', initially perhaps 60 to 90 days and extendable substantially by a qualified agency, during which a frontier model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). (p. 1) Also fits: Release gating.
- run-3: O12. [option: option, later, all] States would agree to a 'speed limit' on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. (p. 1) Raised as an option, so not counted.

## Obligations filed under no pacing rule

- run-1: O1. [secondary] Every frontier AI company must grant ongoing, roughly employee-like access to embedded third-party (or government) evaluators who verify adherence to safety practices and commitments and report incidents. (p. 1) Not itself a limit on pace; it makes pacing commitments verifiable.
- run-1: O2. [secondary] Frontier AI companies must complete risk assessments (alignment, monitoring, security) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents, and share key sensitive information with independent evaluators and/or regulators. (p. 1) Not itself a limit on pace; a duty to assess and report that makes limits checkable.
- run-1: O4. [secondary] AI companies must strengthen security to prevent theft of model weights and algorithmic secrets, with their protections red-teamed as part of mandatory testing and auditing. (p. 1) Not itself a limit on pace; it protects the lead that makes pacing enforceable and prevents its circumvention by theft.
- run-1: O8. [secondary] The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must block remote access by China to data centres, and must crack down on chip smuggling. (p. 1) Not itself a limit on pace; a control on transfers that protects the lead pacing relies on.
- run-1: O9. [secondary] Companies and the US government must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. (p. 1) Not itself a limit on pace; a control on transfer of capabilities that protects the lead pacing relies on.
- run-2: O1. [secondary] Every frontier AI company must give a team of embedded third-party evaluators (from government or licensed by government) ongoing, roughly employee-like access, so they can verify adherence to safety practices and commitments, assess whether risk controls are adequate, and report incidents. (p. 1) Not itself a limit on pace: it is the verification mechanism that makes pacing commitments checkable.
- run-2: O2. [secondary] Frontier AI companies must complete risk assessments (including alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. (p. 1) Not itself a limit on pace: a duty to assess and report that makes training and deployment decisions checkable.
- run-2: O4. [secondary] Frontier AI companies must protect model weights and algorithmic secrets against theft, and this protection must be red-teamed as part of mandatory testing and auditing. (p. 1) Not itself a limit on pace: a control on unauthorised transfer of weights that keeps the lead needed for pacing.
- run-2: O9. [secondary] Frontier AI companies in democratic countries coordinate to set common safety standards and limits on the rate of unchecked AI progress, with the US government mediating or issuing a narrow antitrust waiver for these safety discussions. (p. 1) A limit on pace that fits none of the rules: an unspecified industry-agreed limit on the rate of progress, whose form is left to the coordination. Suggested rule: Industry-agreed rate limit.
- run-2: O10. [secondary] The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, and must crack down on chip smuggling and on Chinese remote access to data centres. (p. 1) Not itself a limit on the pace of the actors it binds: a control on transfers to China that keeps the lead needed for pacing.
- run-2: O11. [secondary] Unauthorized distillation of frontier models by companies in authoritarian countries must be cracked down on. (p. 1) Not itself a limit on pace of the bound actors: a control on unauthorised transfer of model capabilities to rivals.
- run-3: O1. [secondary] Every frontier AI company must give a team of embedded third-party or government evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments and report incidents. (p. 1) Not itself a limit on pace: it gives evaluators access so that pacing commitments can be checked.
- run-3: O2. [secondary] Frontier AI companies must complete risk assessments (including alignment, monitoring and security risks) each time they begin training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators or regulators. (p. 1) Not itself a limit on pace: a duty to assess and report that makes training and deployment checkable.
- run-3: O8. [secondary] The US and other governments must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and on remote access to data centers by China, and should pass the MATCH, AI OVERWATCH and Chip Security acts to strengthen these controls. (p. 1) Not itself a limit on pace of those bound: a control on transfers that preserves the lead needed for pacing.
- run-3: O9. [secondary] Governments and companies must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. (p. 1) Not itself a limit on pace: a control on transfer of capabilities that keeps the democratic lead.
- run-3: O10. [secondary] AI companies must strengthen security to protect model weights and algorithmic secrets and prevent model weight theft. (p. 1) Not itself a limit on pace: a control against unauthorised transfer of models that keeps the lead.

## The verification the proposal names

### run-1

- Every frontier AI company must grant ongoing, roughly employee-like access to embedded third-party (or government) evaluators who verify adherence to safety practices and commitments and report incidents. → evaluators may publish findings, including on the access they received or did not receive
- Frontier AI companies must complete risk assessments (alignment, monitoring, security) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents, and share key sensitive information with independent evaluators and/or regulators. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. → mandatory testing by government agencies and/or licensed third-party organisations
- AI companies must strengthen security to prevent theft of model weights and algorithmic secrets, with their protections red-teamed as part of mandatory testing and auditing. → red teaming of companies' weight and secret protection within testing and auditing
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially. → an evaluator could help determine what counts as capabilities work
- Legislation could limit the amount of compute that can be used for AI capabilities R&D (including training compute) to moderate the rate of capability advance. → ?
- A qualified agency (such as CAISSI) sets capability thresholds with corresponding safety and security requirements, and blocks the training or deployment of models that reach a threshold without meeting them (models with capability X need certifications of alignment properties Y and Z). → extension of the mandatory testing and auditing process; certifications from evaluations, interpretability analyses and audits of training environments
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must block remote access by China to data centres, and must crack down on chip smuggling. → ?
- Companies and the US government must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. → ?
- Under an international agreement, both sides (the US and China) would test their models before release for acute risks in cybersecurity, biology and alignment. → testing through a global standards body
- Under an international agreement, states would set some kind of speed limit on the rate of recursive self-improvement. → ?
- Under an international agreement, participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. → monitoring, not specified, with very high required confidence

### run-2

- Every frontier AI company must give a team of embedded third-party evaluators (from government or licensed by government) ongoing, roughly employee-like access, so they can verify adherence to safety practices and commitments, assess whether risk controls are adequate, and report incidents. → embedded evaluators themselves are the check; they may publish key findings without editorial control
- Frontier AI companies must complete risk assessments (including alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. → mandatory testing by government agencies or licensed third parties
- Frontier AI companies must protect model weights and algorithmic secrets against theft, and this protection must be red-teamed as part of mandatory testing and auditing. → red teaming (strong adversarial testing) of weight and secret protection
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier AI models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially (with narrow exceptions for alignment, security and safety testing). → ?
- A qualified agency (such as CAISSI) sets capability thresholds with matching safety and security requirements (e.g. if a model can escape most sandboxing, alignment certifications are required), and blocks the training or deployment of models that reach a threshold without meeting the requirements. → certifications through evaluations, interpretability analyses and audits of training environments, as an extension of the testing and auditing process
- Legislation could limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the ingredients of frontier models to limit). → ?
- Pacing could limit the nature of training runs of frontier models. → ?
- Frontier AI companies in democratic countries coordinate to set common safety standards and limits on the rate of unchecked AI progress, with the US government mediating or issuing a narrow antitrust waiver for these safety discussions. → verifiability provided by permanent embedded evaluators
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, and must crack down on chip smuggling and on Chinese remote access to data centres. → ?
- Unauthorized distillation of frontier models by companies in authoritarian countries must be cracked down on. → ?
- Under a possible global agreement, the US and China would each test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. → testing through a global standards body; the text notes verifying that no secret untested models exist would be the difficulty
- Under a possible global agreement, states would set a 'speed limit' on the rate of recursive self-improvement, the process of models building future models. → ?
- Under a possible global agreement, participating governments would agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development. → monitoring, with a very high level of confidence in verification needed

### run-3

- Every frontier AI company must give a team of embedded third-party or government evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments and report incidents. → embedded evaluators are themselves the verification mechanism, with a right to publish findings
- Frontier AI companies must complete risk assessments (including alignment, monitoring and security risks) each time they begin training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators or regulators. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. → mandatory testing by government agencies or licensed third parties, including red teaming of weight security
- A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements and block the training or deployment of models that reach those thresholds without meeting the requirements (the 'checkpoint' approach: a model with capability X needs certified alignment properties Y and Z). → certifications from evaluations, interpretability analyses and audits of training environments; extension of the agency testing and auditing process
- Legislation should impose a 'waiting period', initially perhaps 60 to 90 days and extendable substantially by a qualified agency, during which a frontier model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). → ?
- Legislation could limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the 'ingredients' that could be limited). → ?
- Pacing could limit the nature of frontier training runs (what kinds of training runs may be done). → ?
- The US and other governments must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and on remote access to data centers by China, and should pass the MATCH, AI OVERWATCH and Chip Security acts to strengthen these controls. → ?
- Governments and companies must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. → ?
- AI companies must strengthen security to protect model weights and algorithmic secrets and prevent model weight theft. → red teaming of weight and secret protection as part of mandatory testing
- The US and China (and other states) would agree to test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. → a global standards body (verification of secret untested models acknowledged as difficult)
- States would agree to a 'speed limit' on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. → ?
- Participating governments would agree to a full pacing or even a 'pause', substantially limiting the overall rate of AI development. → monitoring (unspecified), requiring very high confidence in verification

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
| How it handles physical compute | Kept unconditionally | Kept unconditionally | Kept unconditionally | Kept unconditionally |
| How it handles software progress | Restricted | Restricted | Restricted | Restricted |
| Who it binds | National law | National law | National law | National law |
