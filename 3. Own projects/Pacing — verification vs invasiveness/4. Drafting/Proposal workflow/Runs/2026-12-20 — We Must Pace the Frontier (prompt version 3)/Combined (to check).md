# We Must Pace the Frontier: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 25 of 26 passages found word for word in the source.
- run-2.json: 27 of 28 passages found word for word in the source.
- run-3.json: 27 of 29 passages found word for word in the source.

## To look at first

- run-1.json: passage not found. O5: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-2.json: passage not found. O5: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-3.json: passage not found. O5: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-3.json: passage not found. O5 (verification): not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- Training pause: found by 3 of 3 runs, not on the site for this proposal
- Approved training: found by 3 of 3 runs, not on the site for this proposal
- Compute cap: on the site for this proposal, found by no run
- How it handles physical compute: the site says "Kept unconditionally", 3 of 3 runs say otherwise

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 0 of 3 runs | 0 of 3 runs | main limit |
| Training pause | 3 of 3 runs | 0 of 3 runs | no |
| Approved training | 3 of 3 runs | 3 of 3 runs | no |
| Release gating | 3 of 3 runs | 3 of 3 runs | main limit |
| Limits on AI improving AI | 3 of 3 runs | 3 of 3 runs | main limit |
| Chip production cap | 0 of 3 runs | 0 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O10. [secondary] Under a global agreement (Level 4), participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.
- run-2: O9. [secondary] Under an international agreement, participating governments agree to a full pacing or even a pause that substantially limits the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.
- run-3: O10. [secondary] Under a global agreement, participating governments would substantially limit the overall rate of AI development, possibly as a full pause. (p. 1) Filed under Training pause, with this rule as the second fit.

### Training pause

- run-1: O10. [secondary] Under a global agreement (Level 4), participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. (p. 1) Also fits: Compute cap.
- run-2: O9. [secondary] Under an international agreement, participating governments agree to a full pacing or even a pause that substantially limits the overall rate of AI development. (p. 1) Also fits: Compute cap.
- run-2: O11. [secondary] Anthropic delays the pretraining of its next model by at least six weeks, from November to January, until it meets a higher standard of alignment and weight security, and will extend the delay if not satisfied by January (smaller-scale internal R&D continues). (p. 1) Also fits: Approved training.
- run-3: O10. [secondary] Under a global agreement, participating governments would substantially limit the overall rate of AI development, possibly as a full pause. (p. 1) Also fits: Compute cap.

### Approved training

- run-1: O5. [main] A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting those requirements. (p. 1) Also fits: Release gating.
- run-1: O3. [main] Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-2: O5. [main] A qualified agency (such as CAISSI) must set capability thresholds with corresponding safety and security requirements and block the training or deployment of frontier models that reach those thresholds without meeting the requirements (for example, a model able to defeat most common sandboxing methods must come with certified alignment properties). (p. 1) Also fits: Release gating.
- run-2: O3. [main] Frontier AI models must go through rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-2: O11. [secondary] Anthropic delays the pretraining of its next model by at least six weeks, from November to January, until it meets a higher standard of alignment and weight security, and will extend the delay if not satisfied by January (smaller-scale internal R&D continues). (p. 1) Filed under Training pause, with this rule as the second fit.
- run-3: O5. [main] A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting the requirements. (p. 1) Also fits: Release gating.
- run-3: O3. [main] Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Filed under Release gating, with this rule as the second fit.

### Release gating

- run-1: O3. [main] Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Also fits: Approved training.
- run-1: O8. [secondary] Under a global agreement (Level 2), the US and China would each test their models before release for acute risks such as cybersecurity, biology and alignment. (p. 1)
- run-1: O5. [main] A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting those requirements. (p. 1) Filed under Approved training, with this rule as the second fit.
- run-2: O3. [main] Frontier AI models must go through rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. (p. 1) Also fits: Approved training.
- run-2: O7. [secondary] Under an international agreement, both sides (the US and China) test their models before release for acute risks in areas such as cybersecurity, biology and alignment, possibly through a global standards body. (p. 1)
- run-2: O5. [main] A qualified agency (such as CAISSI) must set capability thresholds with corresponding safety and security requirements and block the training or deployment of frontier models that reach those thresholds without meeting the requirements (for example, a model able to defeat most common sandboxing methods must come with certified alignment properties). (p. 1) Filed under Approved training, with this rule as the second fit.
- run-3: O3. [main] Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Also fits: Approved training.
- run-3: O8. [secondary] Under a global agreement, both sides (the US and China) must test their models before release for acute risks such as cybersecurity, biology and alignment. (p. 1)
- run-3: O5. [main] A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting the requirements. (p. 1) Filed under Approved training, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O4. [main] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially. (p. 1)
- run-1: O9. [secondary] Under a global agreement (Level 3), states would accept a "speed limit" on the rate of recursive self-improvement, where AI models build future models. (p. 1)
- run-2: O4. [main] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier AI models during a waiting period set at perhaps 60 to 90 days initially, which a qualified agency may increase substantially (with narrow exceptions for alignment, security and safety testing). (p. 1)
- run-2: O8. [secondary] Under an international agreement, states accept some kind of speed limit on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. (p. 1)
- run-2: O10. [secondary] Anthropic, as an experiment, will not apply each model that advances the frontier of capabilities to research aimed at improving the capabilities of future AI models for the first 14 days after training it. (p. 1)
- run-3: O4. [main] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially. (p. 1)
- run-3: O9. [secondary] Under a global agreement, states must observe a "speed limit" on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. (p. 1)

## Obligations filed under no pacing rule

- run-1: O1. Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access, so they can verify its safety practices and commitments and report incidents (Anthropic commits to this now; legislation should require it of all frontier companies). (p. 1) Not itself a limit on pace: it makes pacing commitments checkable (an inspection and reporting duty).
- run-1: O2. Frontier AI companies must complete a risk assessment (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to it, and share key sensitive information with independent evaluators and/or regulators. (p. 1) Not itself a limit on pace: a duty to assess and report that makes limits checkable.
- run-1: O6. The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling, and must block China's remote access to data centres, in order to slow China's AI progress. (p. 1) A limit on pace that fits none of the rules: it slows a rival state's AI progress by denying it chips, rather than limiting the regulated actors. Suggested rule: Chip export controls on rivals.
- run-1: O7. AI companies and the US government must crack down on unauthorised distillation of frontier models by companies in authoritarian countries and strengthen security against model weight theft, in order to slow China's catch-up. (p. 1) A limit on pace that fits none of the rules: it slows rivals' progress by denying them access to frontier models. Suggested rule: Anti-distillation and weight security.
- run-2: O1. Each frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access (desks, badges, laptops, tools and permissions comparable to internal risk-assessment teams) to verify adherence to safety practices and commitments and report incidents, with the right to publish key findings without the company's editorial control; Anthropic commits to this unilaterally now and the proposal asks that law require it of all frontier AI companies. (p. 1) Not itself a limit on pace; it is the mechanism that makes pacing commitments verifiable.
- run-2: O2. Frontier AI companies must complete risk assessments (including for alignment, monitoring and security risks) each time they commence training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. (p. 1) A duty to assess and report, which makes limits on training and deployment checkable rather than limiting pace itself.
- run-2: O6. The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling, and must block remote access by China to data centers, to keep democracies' lead and slow China's progress. (p. 1) A control on transfers of chips and equipment (and on remote access), not itself a limit on the pace of the covered actors.
- run-3: O1. Every frontier AI company must give ongoing, roughly employee-like access to embedded third-party evaluators who verify its safety practices and commitments, report incidents and assess its models and training pipelines. (p. 1) Not itself a limit on pace: it is the means of verifying pacing commitments (verification access).
- run-3: O2. Frontier AI companies must complete a risk assessment (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, and publicly disclose serious incidents attributed to that model. (p. 1) Not itself a limit on pace: a duty to assess and report that makes limits checkable.
- run-3: O6. The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, and must crack down on chip smuggling and block Chinese remote access to data centers, in order to slow China's AI progress. (p. 1) A limit on pace (it slows China's progress directly, not by making another limit checkable) that fits none of the rules. Suggested rule: Export controls on rivals.
- run-3: O7. Frontier AI companies, with the US government, must strengthen security to prevent theft of model weights and algorithmic secrets, and crack down on unauthorized distillation by companies in authoritarian countries. (p. 1) A limit on pace aimed at rivals (it denies them the leaders' models and secrets) that fits none of the rules. Suggested rule: Denying rivals model weights and distillation.

## The verification the proposal names

### run-1

- Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access, so they can verify its safety practices and commitments and report incidents (Anthropic commits to this now; legislation should require it of all frontier companies). → evaluators may publish findings, including on the access they received or were denied
- Frontier AI companies must complete a risk assessment (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to it, and share key sensitive information with independent evaluators and/or regulators. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. → mandatory testing by government agencies or licensed third-party organisations, including red teaming
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially. → embedded evaluators, named as the check on any pacing commitment
- A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting those requirements. → the government testing and auditing process, with certifications from evaluations, interpretability analyses and audits of training environments
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling, and must block China's remote access to data centres, in order to slow China's AI progress. → ?
- AI companies and the US government must crack down on unauthorised distillation of frontier models by companies in authoritarian countries and strengthen security against model weight theft, in order to slow China's catch-up. → ?
- Under a global agreement (Level 2), the US and China would each test their models before release for acute risks such as cybersecurity, biology and alignment. → ?
- Under a global agreement (Level 3), states would accept a "speed limit" on the rate of recursive self-improvement, where AI models build future models. → ?
- Under a global agreement (Level 4), participating governments would agree to a full pacing or even a pause that substantially limits the overall rate of AI development. → monitoring (not specified further)

### run-2

- Each frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access (desks, badges, laptops, tools and permissions comparable to internal risk-assessment teams) to verify adherence to safety practices and commitments and report incidents, with the right to publish key findings without the company's editorial control; Anthropic commits to this unilaterally now and the proposal asks that law require it of all frontier AI companies. → the evaluators publish what access they received or did not receive, and say publicly if a redaction removed something important
- Frontier AI companies must complete risk assessments (including for alignment, monitoring and security risks) each time they commence training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must go through rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. → mandatory testing by government agencies or licensed third parties, including red teaming of weight and secret protection
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier AI models during a waiting period set at perhaps 60 to 90 days initially, which a qualified agency may increase substantially (with narrow exceptions for alignment, security and safety testing). → ?
- A qualified agency (such as CAISSI) must set capability thresholds with corresponding safety and security requirements and block the training or deployment of frontier models that reach those thresholds without meeting the requirements (for example, a model able to defeat most common sandboxing methods must come with certified alignment properties). → an extension of the mandatory testing and auditing process; certifications through evaluations, interpretability analyses and audits of training environments
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling, and must block remote access by China to data centers, to keep democracies' lead and slow China's progress. → ?
- Under an international agreement, both sides (the US and China) test their models before release for acute risks in areas such as cybersecurity, biology and alignment, possibly through a global standards body. → ?
- Under an international agreement, states accept some kind of speed limit on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. → ?
- Under an international agreement, participating governments agree to a full pacing or even a pause that substantially limits the overall rate of AI development. → monitoring, which would need very high confidence
- Anthropic, as an experiment, will not apply each model that advances the frontier of capabilities to research aimed at improving the capabilities of future AI models for the first 14 days after training it. → an evaluator could help determine what counts as capabilities work; Anthropic publishes updates
- Anthropic delays the pretraining of its next model by at least six weeks, from November to January, until it meets a higher standard of alignment and weight security, and will extend the delay if not satisfied by January (smaller-scale internal R&D continues). → ?

### run-3

- Every frontier AI company must give ongoing, roughly employee-like access to embedded third-party evaluators who verify its safety practices and commitments, report incidents and assess its models and training pipelines. → evaluators may publish their findings, including on the access they received or were refused
- Frontier AI companies must complete a risk assessment (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, and publicly disclose serious incidents attributed to that model. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. → mandatory testing by government agencies or third parties they license
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially. → ?
- A qualified agency (such as CAISSI) must set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting the requirements. → certifications of alignment properties through evaluations, interpretability analyses and audits of training environments, made verifiable by embedded evaluators
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, and must crack down on chip smuggling and block Chinese remote access to data centers, in order to slow China's AI progress. → ?
- Frontier AI companies, with the US government, must strengthen security to prevent theft of model weights and algorithmic secrets, and crack down on unauthorized distillation by companies in authoritarian countries. → red teaming of companies' protection of model weights and algorithmic secrets as part of mandatory testing
- Under a global agreement, both sides (the US and China) must test their models before release for acute risks such as cybersecurity, biology and alignment. → testing through a global standards body; checking for secret, untested models is named as the unsolved difficulty
- Under a global agreement, states must observe a "speed limit" on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. → ?
- Under a global agreement, participating governments would substantially limit the overall rate of AI development, possibly as a full pause. → monitoring, unspecified, needing very high confidence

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
| How it handles physical compute | Kept with restrictions | Kept with restrictions | Kept with restrictions | Kept unconditionally |
| How it handles software progress | Restricted | Restricted | Restricted | Restricted |
| Who it binds | National law | National law | National law | National law |
