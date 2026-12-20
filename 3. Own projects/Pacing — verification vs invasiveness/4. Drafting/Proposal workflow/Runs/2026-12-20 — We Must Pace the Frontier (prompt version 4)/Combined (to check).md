# We Must Pace the Frontier: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 43 of 45 passages found word for word in the source.
- run-2.json: 47 of 48 passages found word for word in the source.
- run-3.json: 41 of 42 passages found word for word in the source.

## To look at first

- run-1.json: passage not found. O5: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-1.json: passage not found. O5 (verification): not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-2.json: passage not found. O6: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-3.json: passage not found. O3: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-1.json, O4 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- run-2.json, O5 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- run-3.json, O6 (Limits on AI improving AI): marked as adopted, and a passage has a word such as "could" or "may"
- Compute cap: raised as an option in 3 of 3 runs, and found as a rule in 0
- Training pause: raised as an option in 3 of 3 runs, and found as a rule in 0
- Approved training: raised as an option in 3 of 3 runs, and found as a rule in 0
- Release gating: raised as an option in 3 of 3 runs, and found as a rule in 3
- Limits on AI improving AI: raised as an option in 3 of 3 runs, and found as a rule in 3
- Release gating: found by every run, marked as a main limit by 1 of 3
- Compute cap: on the site for this proposal, found by no run
- How it handles physical compute: the site says "Kept unconditionally", 3 of 3 runs say otherwise

## The site's pacing rules

| Pacing rule | Found by | Main limit in | On the site for this proposal |
|----|----|----|----|
| Compute cap | 0 of 3 runs | 0 of 3 runs | main limit |
| Training pause | 0 of 3 runs | 0 of 3 runs | no |
| Approved training | 0 of 3 runs | 0 of 3 runs | no |
| Release gating | 3 of 3 runs | 1 of 3 runs | main limit |
| Limits on AI improving AI | 3 of 3 runs | 3 of 3 runs | main limit |
| Chip production cap | 0 of 3 runs | 0 of 3 runs | no |
| Price-based measures | 0 of 3 runs | 0 of 3 runs | no |

### Compute cap

- run-1: O6. [option: option, start, all] Legislation could limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the ingredients of frontier models that could be limited). (p. 1) Raised as an option, so not counted.
- run-1: O14. [option: option, later, all] Under a global agreement (Level 4), participating governments would agree to a full pacing or even a pause, substantially limiting the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.
- run-2: O7. [option: option, start, all] Legislation could limit the amount of compute that can be used for AI capabilities R&D (including training compute for frontier models). (p. 1) Raised as an option, so not counted.
- run-2: O15. [option: option, later, all] Participating governments would agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.
- run-3: O4. [option: option, start, all] Legislation could limit the amount of compute that may be used for AI capabilities R&D (training compute). (p. 1) Raised as an option, so not counted.
- run-3: O15. [option: option, later, all] Participating governments would agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. (p. 1) Filed under Training pause, with this rule as the second fit.

### Training pause

- run-1: O14. [option: option, later, all] Under a global agreement (Level 4), participating governments would agree to a full pacing or even a pause, substantially limiting the overall rate of AI development. (p. 1) Raised as an option, so not counted.
- run-2: O15. [option: option, later, all] Participating governments would agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. (p. 1) Raised as an option, so not counted.
- run-3: O15. [option: option, later, all] Participating governments would agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. (p. 1) Raised as an option, so not counted.

### Approved training

- run-1: O5. [option: option, start, all] A qualified agency (such as CAISSI) would set capability thresholds with matching safety and security requirements and block the training or deployment of models that reach a threshold without meeting them (e.g. a model able to escape most sandboxing must come with certified alignment properties). (p. 1) Raised as an option, so not counted.
- run-1: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-2: O6. [option: option, start, all] A qualified agency (such as CAISSI) would set capability thresholds and matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting them (for example, a model able to escape most sandboxing needs certified alignment properties from evaluations, interpretability analyses and audits of training environments). (p. 1) Raised as an option, so not counted.
- run-2: O3. [secondary: conditional, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or third parties they license for biology, cybersecurity, loss-of-control and other national-security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-3: O3. [option: option, start, all] A qualified agency (such as CAISSI) would set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold (for example, able to escape most common sandboxing methods) without certified alignment and security properties. (p. 1) Raised as an option, so not counted.
- run-3: O5. [option: option, later, all] Frontier AI companies could be limited in the nature of their training runs. (p. 1) Raised as an option, so not counted.
- run-3: O8. [secondary: conditional, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. (p. 1) Filed under Release gating, with this rule as the second fit.

### Release gating

- run-1: O3. [main: adopted, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Also fits: Approved training.
- run-1: O12. [option: option, start, all] Under a global agreement (Level 2), the US, China and other parties would each test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. (p. 1) Raised as an option, so not counted.
- run-1: O5. [option: option, start, all] A qualified agency (such as CAISSI) would set capability thresholds with matching safety and security requirements and block the training or deployment of models that reach a threshold without meeting them (e.g. a model able to escape most sandboxing must come with certified alignment properties). (p. 1) Filed under Approved training, with this rule as the second fit.
- run-2: O3. [secondary: conditional, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or third parties they license for biology, cybersecurity, loss-of-control and other national-security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. (p. 1) Also fits: Approved training.
- run-2: O13. [option: option, start, all] The US and China (and other parties) would agree to test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. (p. 1) Raised as an option, so not counted.
- run-2: O6. [option: option, start, all] A qualified agency (such as CAISSI) would set capability thresholds and matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting them (for example, a model able to escape most sandboxing needs certified alignment properties from evaluations, interpretability analyses and audits of training environments). (p. 1) Filed under Approved training, with this rule as the second fit.
- run-3: O8. [secondary: conditional, start, all] Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. (p. 1) Also fits: Approved training.
- run-3: O13. [option: option, later, all] The US, China and other parties would agree to test their models before release for acute risks such as cybersecurity, biology and alignment, possibly through a global standards body. (p. 1) Raised as an option, so not counted.
- run-3: O3. [option: option, start, all] A qualified agency (such as CAISSI) would set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold (for example, able to escape most common sandboxing methods) without certified alignment and security properties. (p. 1) Filed under Approved training, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O4. [main: adopted, start, all] Legislation must impose a speed limit on recursive self-improvement: a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially, during which a frontier model with significantly greater capabilities cannot be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). (p. 1)
- run-1: O13. [option: option, later, all] Under a global agreement (Level 3), states would set a speed limit on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. (p. 1) Raised as an option, so not counted.
- run-2: O5. [main: adopted, start, all] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially, with narrowly scoped exceptions for alignment, security and safety testing. (p. 1)
- run-2: O14. [option: option, later, all] States would agree to some kind of speed limit on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. (p. 1) Raised as an option, so not counted.
- run-3: O6. [main: adopted, start, all] A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially (with narrow exceptions for alignment, security and safety testing). (p. 1)
- run-3: O14. [option: option, later, all] States would agree to some kind of speed limit on the rate of recursive self-improvement. (p. 1) Raised as an option, so not counted.

## Obligations filed under no pacing rule

- run-1: O1. [secondary] Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments, report incidents and assess the alignment of models and training pipelines (a legal requirement in Part 2; Anthropic commits unilaterally). (p. 1) Not itself a limit on pace: it makes pacing commitments checkable (on-site verification and incident reporting).
- run-1: O2. [secondary] Frontier AI companies must complete a risk assessment (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to it, and share key sensitive information with independent evaluators and/or regulators. (p. 1) Not itself a limit on pace: a duty to assess and report that makes limits checkable.
- run-1: O7. [secondary] Pacing could limit the nature of training runs that go into frontier models. (p. 1) A limit on pace (on the kind of training run, not its size or approval) that fits none of the rules; raised only as something to consider. Suggested rule: Limits on training methods.
- run-1: O8. [secondary] Frontier AI companies in democratic countries should coordinate, with a narrow US antitrust waiver or government mediation, to set common safety standards and limits on the rate of unchecked AI progress. (p. 1) A limit on pace whose form is unspecified (an agreed industry rate limit), so it fits none of the rules; its concrete forms are O4 to O7. Suggested rule: Industry-agreed rate limits.
- run-1: O9. [secondary] The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and block remote access by China to data centres, including by passing the MATCH, AI OVERWATCH and Chip Security acts. (p. 1) Not itself a limit on frontier pace in the covered countries: a control on transfers that preserves the lead pacing depends on.
- run-1: O10. [secondary] Governments and companies must crack down on unauthorised distillation of frontier models by companies in authoritarian countries. (p. 1) Not itself a limit on pace: a control on transfers of capability that protects the lead pacing depends on.
- run-1: O11. [secondary] AI companies must strengthen security and prevent model weight theft, with mandatory red-teaming of their protection of model weights and algorithmic secrets. (p. 1) Not itself a limit on pace: a control on transfers (theft) that protects the lead pacing depends on.
- run-2: O1. [secondary] Every frontier AI company must give a team of embedded third-party evaluators (from government or government-licensed private organisations) ongoing, roughly employee-like access, so they can verify adherence to safety practices and commitments, report incidents and publish key findings without the company's editorial control. (p. 1) Not itself a limit on pace: it is the verification mechanism the proposal says makes any pacing commitment checkable.
- run-2: O2. [secondary] Frontier AI companies must complete risk assessments (covering alignment, monitoring and security risks) each time they begin training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. (p. 1) A duty to assess and report: it makes limits checkable but does not itself limit pace.
- run-2: O4. [secondary] Companies' protection of model weights and algorithmic secrets must be red-teamed as part of mandatory testing, and companies must strengthen security to prevent model weight theft. (p. 1) A control on transfers (theft of weights and secrets) that protects the lead pacing depends on; not itself a limit on pace.
- run-2: O8. [secondary] Pacing could limit the nature of frontier training runs. (p. 1) A limit on pace (on training methods rather than amounts) that fits none of the rules, since nothing requires prior approval; raised only as something to consider. Suggested rule: Limits on training methods.
- run-2: O9. [secondary] Frontier AI companies in democratic countries should coordinate, voluntarily and through regulation targeting all US frontier companies, to set common safety standards and limits on the rate of unchecked AI progress, with the US government issuing a narrow antitrust waiver for these safety conversations. (p. 1) A limit on pace whose form is left unspecified (its candidate forms are O5-O8), so it fits none of the rules on its own. Suggested rule: Industry-agreed rate limits (form unspecified).
- run-2: O10. [secondary] The US should not sell powerful AI chips or semiconductor manufacturing equipment to China, should crack down on chip smuggling, and should block remote access by China to data centers. (p. 1) A control on transfers to slow China and protect the lead that pacing depends on; not a limit on the pace of those covered.
- run-2: O11. [secondary] Governments and companies should crack down on unauthorized distillation of frontier models by companies in authoritarian countries. (p. 1) A control on transfers of model capabilities, protecting the lead; not itself a limit on pace.
- run-2: O12. [secondary] States should agree to prohibit certain narrow and obviously dangerous uses of AI, such as using AI to produce biological weapons or allowing users to do so. (p. 1) A ban on particular uses, not on the pace of development; it fits none of the rules. Suggested rule: Prohibition of dangerous uses.
- run-3: O1. [secondary] Every frontier AI company must give a team of embedded third-party evaluators (from government or government-licensed organisations) ongoing, roughly employee-like access to verify its safety practices and commitments and report incidents, with the right to publish key findings without the company's editorial control (Anthropic commits to this unilaterally now). (p. 1) Not itself a limit on pace: it is the verification mechanism that makes pacing commitments checkable.
- run-3: O2. [secondary] Frontier AI companies in democratic countries, with government mediation or an antitrust waiver, must coordinate to set common safety standards and limits on the rate of unchecked AI progress. (p. 1) A limit on pace whose form is left open (the specific forms are recorded separately); fits none of the rules as stated. Suggested rule: Industry-agreed pace limits.
- run-3: O7. [secondary] Frontier AI companies must complete risk assessments (alignment, monitoring, security) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to it, and share key sensitive information with independent evaluators and/or regulators. (p. 1) A duty to assess and report, which makes limits checkable; not itself a limit on pace.
- run-3: O9. [secondary] AI companies must strengthen security to prevent theft of model weights and algorithmic secrets, with red teaming of that protection included in mandatory testing and auditing. (p. 1) A control on transfer of weights and secrets that protects the lead pacing depends on; not itself a limit on pace.
- run-3: O10. [secondary] The US and companies must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling, and must block China's remote access to data centres. (p. 1) A control on transfers of chips and equipment that protects the lead pacing depends on; not itself a limit on pace.
- run-3: O11. [secondary] The US and companies must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. (p. 1) A control on transfer of model capabilities that protects the lead; not itself a limit on pace.
- run-3: O12. [secondary] States would agree to prohibit certain narrow and obviously dangerous uses of AI, such as producing biological weapons or allowing users to do so. (p. 1) Restricts specific uses rather than the pace of development, so it fits none of the rules. Suggested rule: Prohibited uses.

## The verification the proposal names

### run-1

- Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments, report incidents and assess the alignment of models and training pipelines (a legal requirement in Part 2; Anthropic commits unilaterally). → the embedded evaluators themselves check practices on site and may publish findings
- Frontier AI companies must complete a risk assessment (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to it, and share key sensitive information with independent evaluators and/or regulators. → sharing key sensitive information with independent evaluators and/or regulators
- Frontier AI models must undergo rigorous, mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. → mandatory testing by government agencies and/or licensed third-party organisations
- Legislation must impose a speed limit on recursive self-improvement: a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially, during which a frontier model with significantly greater capabilities cannot be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). → an evaluator could help determine what counts as capabilities work (stated for Anthropic's own version of the waiting period)
- A qualified agency (such as CAISSI) would set capability thresholds with matching safety and security requirements and block the training or deployment of models that reach a threshold without meeting them (e.g. a model able to escape most sandboxing must come with certified alignment properties). → certification through evaluations, interpretability analyses and audits of training environments, as an extension of the government testing and auditing process
- Legislation could limit the amount of compute that can be used for AI capabilities R&D (training compute being one of the ingredients of frontier models that could be limited). → ?
- Pacing could limit the nature of training runs that go into frontier models. → ?
- Frontier AI companies in democratic countries should coordinate, with a narrow US antitrust waiver or government mediation, to set common safety standards and limits on the rate of unchecked AI progress. → permanent embedded evaluators
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and block remote access by China to data centres, including by passing the MATCH, AI OVERWATCH and Chip Security acts. → ?
- Governments and companies must crack down on unauthorised distillation of frontier models by companies in authoritarian countries. → ?
- AI companies must strengthen security and prevent model weight theft, with mandatory red-teaming of their protection of model weights and algorithmic secrets. → red teaming of weight and algorithmic-secret protection as part of government testing and auditing
- Under a global agreement (Level 2), the US, China and other parties would each test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. → a global standards body (verification that no untested secret models exist is flagged as the difficulty)
- Under a global agreement (Level 3), states would set a speed limit on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. → ?
- Under a global agreement (Level 4), participating governments would agree to a full pacing or even a pause, substantially limiting the overall rate of AI development. → monitoring, with a very high level of confidence in verification needed

### run-2

- Every frontier AI company must give a team of embedded third-party evaluators (from government or government-licensed private organisations) ongoing, roughly employee-like access, so they can verify adherence to safety practices and commitments, report incidents and publish key findings without the company's editorial control. → the evaluators themselves, with desks, badges, laptops and tool access comparable to internal risk teams, and the right to say publicly if access was withheld or a redaction removed something important
- Frontier AI companies must complete risk assessments (covering alignment, monitoring and security risks) each time they begin training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to that model, and share key sensitive information with independent evaluators and/or regulators. → sharing of key sensitive information with independent evaluators and/or regulators
- Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or third parties they license for biology, cybersecurity, loss-of-control and other national-security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, under a well-defined administrative process. → mandatory testing by government agencies or licensed third-party organisations
- Companies' protection of model weights and algorithmic secrets must be red-teamed as part of mandatory testing, and companies must strengthen security to prevent model weight theft. → red teaming of weight and secret protection by the government testing process
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially, with narrowly scoped exceptions for alignment, security and safety testing. → embedded evaluators, named as the verification for any pacing commitment; nothing specific named for the waiting period
- A qualified agency (such as CAISSI) would set capability thresholds and matching safety and security requirements, and block the training or deployment of models that reach a threshold without meeting them (for example, a model able to escape most sandboxing needs certified alignment properties from evaluations, interpretability analyses and audits of training environments). → certification through evaluations, interpretability analyses and audits of training environments, as an extension of the mandatory testing and auditing process
- Legislation could limit the amount of compute that can be used for AI capabilities R&D (including training compute for frontier models). → embedded evaluators, named as the verification for any pacing commitment
- Pacing could limit the nature of frontier training runs. → embedded evaluators, named as the verification for any pacing commitment
- Frontier AI companies in democratic countries should coordinate, voluntarily and through regulation targeting all US frontier companies, to set common safety standards and limits on the rate of unchecked AI progress, with the US government issuing a narrow antitrust waiver for these safety conversations. → embedded evaluators providing verifiability for the industry standards
- The US should not sell powerful AI chips or semiconductor manufacturing equipment to China, should crack down on chip smuggling, and should block remote access by China to data centers. → ?
- Governments and companies should crack down on unauthorized distillation of frontier models by companies in authoritarian countries. → ?
- States should agree to prohibit certain narrow and obviously dangerous uses of AI, such as using AI to produce biological weapons or allowing users to do so. → ?
- The US and China (and other parties) would agree to test their models before release for acute risks in cybersecurity, biology and alignment, possibly through a global standards body. → a global standards body, with verification against secret untested models named as the difficulty
- States would agree to some kind of speed limit on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. → ?
- Participating governments would agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. → monitoring, at a very high level of confidence

### run-3

- Every frontier AI company must give a team of embedded third-party evaluators (from government or government-licensed organisations) ongoing, roughly employee-like access to verify its safety practices and commitments and report incidents, with the right to publish key findings without the company's editorial control (Anthropic commits to this unilaterally now). → ?
- Frontier AI companies in democratic countries, with government mediation or an antitrust waiver, must coordinate to set common safety standards and limits on the rate of unchecked AI progress. → embedded evaluators
- A qualified agency (such as CAISSI) would set capability thresholds with matching safety and security requirements, and block the training or deployment of models that reach a threshold (for example, able to escape most common sandboxing methods) without certified alignment and security properties. → certifications from evaluations, interpretability analyses and audits of training environments, as an extension of mandatory government or licensed third-party testing and auditing
- Legislation could limit the amount of compute that may be used for AI capabilities R&D (training compute). → ?
- Frontier AI companies could be limited in the nature of their training runs. → ?
- A frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially (with narrow exceptions for alignment, security and safety testing). → ?
- Frontier AI companies must complete risk assessments (alignment, monitoring, security) each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to it, and share key sensitive information with independent evaluators and/or regulators. → sharing key information with independent evaluators and/or regulators
- Frontier AI models must undergo rigorous, mandatory testing by government agencies and/or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. → mandatory testing by government agencies or licensed third parties
- AI companies must strengthen security to prevent theft of model weights and algorithmic secrets, with red teaming of that protection included in mandatory testing and auditing. → red teaming of weight and secret protection
- The US and companies must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling, and must block China's remote access to data centres. → ?
- The US and companies must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. → ?
- States would agree to prohibit certain narrow and obviously dangerous uses of AI, such as producing biological weapons or allowing users to do so. → ?
- The US, China and other parties would agree to test their models before release for acute risks such as cybersecurity, biology and alignment, possibly through a global standards body. → ?
- States would agree to some kind of speed limit on the rate of recursive self-improvement. → ?
- Participating governments would agree to a full pacing, or even a pause, substantially limiting the overall rate of AI development. → monitoring, with very high confidence in verification required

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
