# We Must Pace the Frontier: the runs side by side, for the one human check

*Made by `proposals.py combine` from 3 runs of claude-opus-5-5. Nothing here is on the site until a person has checked it.*

## Passages

- run-1.json: 38 of 39 passages found word for word in the source.
- run-2.json: 40 of 40 passages found word for word in the source.
- run-3.json: 38 of 39 passages found word for word in the source.

## To look at first

- run-1.json: passage not found. O5: not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- run-3.json: passage not found. O10 (verification): not in Dario Amodei — We Must Pace the Frontier.pdf: For example, one possible scheme might be a series of “checkpoints”: i...
- Training pause: found by 3 of 3 runs, not on the site for this proposal
- Approved training: found by 3 of 3 runs, not on the site for this proposal
- Compute cap: on the site for this proposal, found by no run
- How it handles physical compute: the site says "Kept unconditionally", 3 of 3 runs say otherwise

## The site's pacing rules

| Pacing rule | Found by | On the site for this proposal |
|----|----|----|
| Compute cap | 0 of 3 runs | yes |
| Training pause | 3 of 3 runs | no |
| Approved training | 3 of 3 runs | no |
| Release gating | 3 of 3 runs | yes |
| Limits on AI improving AI | 3 of 3 runs | yes |
| Price-based measures | 0 of 3 runs | no |

### Compute cap

- run-1: O12. In a global agreement, participating governments would substantially limit the overall rate of AI development, possibly as a full pause. (p. 1) Filed under Training pause, with this rule as the second fit.

### Training pause

- run-1: O12. In a global agreement, participating governments would substantially limit the overall rate of AI development, possibly as a full pause. (p. 1) Also fits: Compute cap.
- run-1: O16. Anthropic delays pretraining of its next model by at least six weeks, from November to January, and will extend the delay if its safety and security progress is not satisfactory by January (smaller-scale internal R&D continues). (p. 1) Also fits: Approved training.
- run-2: O16. Anthropic delays pretraining its next frontier model by at least six weeks (November to January), and extends the delay if it is not satisfied with its safety and security progress by January; smaller-scale internal R&D continues. (p. 1) Also fits: Approved training.
- run-2: O12. Participating governments would agree to a full pacing, or even a pause, that substantially limits the overall rate of AI development. (p. 1) Filed under none, with this rule as the second fit.
- run-3: O11. Anthropic delayed the pretraining of its next frontier model by at least six weeks, from November to January, and will extend the delay if it is not satisfied with its safety and security progress by January (smaller-scale internal R&D continues). (p. 1) Also fits: Approved training.

### Approved training

- run-1: O5. Legislation should direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and to block the training or deployment of models that reach the thresholds without meeting the requirements. (p. 1) Also fits: Release gating.
- run-1: O13. Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these by its Responsible Scaling Officer gates substantially more powerful training runs or deployments (aiming for independent audit before proceeding). (p. 1) Also fits: Release gating.
- run-1: O17. Anthropic assesses every new significant algorithmic advance for alignment and monitorability before including it in model training. (p. 1)
- run-1: O3. Frontier AI models must undergo mandatory testing by government agencies or licensed third parties (for biology, cybersecurity, loss of control and other national security risks, including red teaming of weight and secret protection), and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-1: O16. Anthropic delays pretraining of its next model by at least six weeks, from November to January, and will extend the delay if its safety and security progress is not satisfactory by January (smaller-scale internal R&D continues). (p. 1) Filed under Training pause, with this rule as the second fit.
- run-2: O6. A qualified agency (such as CAISSI) must set capability thresholds and safety/security requirements, and block the training or deployment of models that reach those thresholds without meeting the requirements. (p. 1) Also fits: Release gating.
- run-2: O13. Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these reports by its Responsible Scaling Officer gates substantially more powerful training runs or deployments. (p. 1) Also fits: Release gating.
- run-2: O17. Anthropic assesses every new significant algorithmic advance for alignment and monitorability before including it in model training. (p. 1)
- run-2: O3. Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-2: O16. Anthropic delays pretraining its next frontier model by at least six weeks (November to January), and extends the delay if it is not satisfied with its safety and security progress by January; smaller-scale internal R&D continues. (p. 1) Filed under Training pause, with this rule as the second fit.
- run-3: O3. Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these reports by its Responsible Scaling Officer is required before substantially more powerful training runs or deployments proceed. (p. 1) Also fits: Release gating.
- run-3: O10. Legislation should direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and to block the training or deployment of models that reach a threshold without meeting the requirements. (p. 1) Also fits: Release gating.
- run-3: O13. Anthropic makes alignment and monitorability safety assessments of every new significant algorithmic advance before including it in model training. (p. 1)
- run-3: O4. Frontier AI models must undergo rigorous mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government must be able to block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. (p. 1) Filed under Release gating, with this rule as the second fit.
- run-3: O11. Anthropic delayed the pretraining of its next frontier model by at least six weeks, from November to January, and will extend the delay if it is not satisfied with its safety and security progress by January (smaller-scale internal R&D continues). (p. 1) Filed under Training pause, with this rule as the second fit.

### Release gating

- run-1: O3. Frontier AI models must undergo mandatory testing by government agencies or licensed third parties (for biology, cybersecurity, loss of control and other national security risks, including red teaming of weight and secret protection), and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Also fits: Approved training.
- run-1: O10. In a global agreement, both sides would test their models before release for acute risks such as cybersecurity, biology and alignment. (p. 1)
- run-1: O14. Anthropic holds back general release of new frontier models until its misuse classifiers meet the standard more capable models require, and limits full internal deployment of a frontier model while testing continues. (p. 1)
- run-1: O5. Legislation should direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and to block the training or deployment of models that reach the thresholds without meeting the requirements. (p. 1) Filed under Approved training, with this rule as the second fit.
- run-1: O13. Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these by its Responsible Scaling Officer gates substantially more powerful training runs or deployments (aiming for independent audit before proceeding). (p. 1) Filed under Approved training, with this rule as the second fit.
- run-2: O3. Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. (p. 1) Also fits: Approved training.
- run-2: O10. States (the US and China) would agree to test their models before release for acute risks in areas such as cybersecurity, biology and alignment. (p. 1)
- run-2: O14. Anthropic holds back general release and full internal deployment of new frontier models until its misuse classifiers, monitoring and controls meet the standard more capable models require. (p. 1)
- run-2: O6. A qualified agency (such as CAISSI) must set capability thresholds and safety/security requirements, and block the training or deployment of models that reach those thresholds without meeting the requirements. (p. 1) Filed under Approved training, with this rule as the second fit.
- run-2: O13. Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these reports by its Responsible Scaling Officer gates substantially more powerful training runs or deployments. (p. 1) Filed under Approved training, with this rule as the second fit.
- run-3: O4. Frontier AI models must undergo rigorous mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government must be able to block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. (p. 1) Also fits: Approved training.
- run-3: O12. Anthropic holds back general release and full internal deployment of new frontier models until its misuse classifiers and monitoring meet the standard it sets for more capable models. (p. 1)
- run-3: O15. The US and China (and other states) should agree that each side tests its models before release for acute risks in areas such as cybersecurity, biology and alignment, possibly through a global standards body. (p. 1)
- run-3: O3. Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these reports by its Responsible Scaling Officer is required before substantially more powerful training runs or deployments proceed. (p. 1) Filed under Approved training, with this rule as the second fit.
- run-3: O10. Legislation should direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and to block the training or deployment of models that reach a threshold without meeting the requirements. (p. 1) Filed under Approved training, with this rule as the second fit.

### Limits on AI improving AI

- run-1: O4. Legislation should impose a waiting period, initially perhaps 60 to 90 days and extendable by a qualified agency, during which a frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). (p. 1)
- run-1: O11. In a global agreement, states would accept a speed limit on the rate of recursive self-improvement. (p. 1)
- run-1: O15. For the first 14 days after training each model that advances the frontier, Anthropic will not apply that model to research aimed at improving the capabilities of future AI models. (p. 1)
- run-2: O5. By law, a frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially (with narrow exceptions for alignment, security and safety testing). (p. 1)
- run-2: O11. States would agree to some kind of speed limit on the rate of recursive self-improvement, in which models build future models. (p. 1)
- run-2: O15. For the first 14 days after training each model that advances the frontier, Anthropic does not apply that model to research aimed at improving the capabilities of future AI models (safety work excepted). (p. 1)
- run-3: O8. By law, a frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially, with narrow exceptions for alignment, security and safety testing. (p. 1)
- run-3: O9. For the first 14 days after training each model that advances the frontier, Anthropic will not apply that model to research aimed at improving the capabilities of future AI models (safety work excepted), and will publish updates when it changes the period. (p. 1)
- run-3: O16. States should agree some kind of speed limit on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. (p. 1)

## Obligations filed under no pacing rule

- run-1: O1. Each frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments, report incidents and assess training pipelines (Anthropic commits to this unilaterally; legislation should require it of all frontier companies). (p. 1) Not itself a limit on pace: it makes pacing commitments checkable (the proposal calls it the key step for verifiability).
- run-1: O2. Frontier AI companies must complete risk assessments each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to it, and share key sensitive information with independent evaluators and/or regulators. (p. 1) Not itself a limit on pace: a duty to assess and report that makes limits checkable.
- run-1: O6. The US should not sell powerful AI chips or semiconductor manufacturing equipment to China, and should crack down on chip smuggling and on Chinese remote access to data centres. (p. 1) Not itself a limit on the pace of those who pace: a control on transfers that protects the lead needed to pace.
- run-1: O7. Governments and companies should crack down on unauthorised distillation of frontier models by companies in authoritarian countries. (p. 1) Not itself a limit on pace: a control on transfer of capabilities that protects the lead needed to pace.
- run-1: O8. AI companies must strengthen their security and prevent theft of model weights (and algorithmic secrets). (p. 1) Not itself a limit on pace: a control against transfer by theft that keeps a pacing regime enforceable.
- run-1: O9. Frontier AI companies in democratic countries should coordinate, with a narrow US antitrust waiver or government mediation, to set common safety standards and limits on the rate of unchecked AI progress. (p. 1) A limit on pace whose form is left open, so it fits none of the rules. Suggested rule: Coordinated industry rate limit.
- run-2: O1. Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments and report incidents. (p. 1) Not itself a limit on pace; it is the proposal's means of making pacing commitments checkable.
- run-2: O2. Frontier AI companies must complete risk assessments (covering alignment, monitoring and security) each time they start training or internally deploying a new frontier model, and publicly disclose serious incidents attributed to it. (p. 1) Not itself a limit on pace; a duty to assess and report.
- run-2: O4. Frontier AI companies must strengthen their security to prevent theft of model weights and algorithmic secrets. (p. 1) Not itself a limit on pace; it protects the lead that the proposal says pacing depends on and keeps paced models from being stolen.
- run-2: O7. Frontier AI companies in democratic countries must coordinate to set common safety standards and limits on the rate of unchecked AI progress. (p. 1) A limit on pace whose form is left open, so it fits none of the rules. Suggested rule: Agreed industry rate limit (form unspecified).
- run-2: O8. The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, and must crack down on chip smuggling and on Chinese remote access to data centres. (p. 1) Not itself a limit on pace among those pacing; a control on transfers that slows China and protects the lead pacing depends on.
- run-2: O9. Unauthorised distillation of frontier models by companies in authoritarian countries must be cracked down on. (p. 1) Not itself a limit on pace; a control on the transfer of model capabilities that protects the lead pacing depends on.
- run-2: O12. Participating governments would agree to a full pacing, or even a pause, that substantially limits the overall rate of AI development. (p. 1) A limit on pace whose form is left open (pacing or pause), so it fits none of the rules exactly. Suggested rule: Overall rate limit on AI development (form unspecified).
- run-2: O18. Anthropic requires highly restricted computing clusters for inference and training of its most sensitive frontier models, to make model weights harder to steal. (p. 1) Not itself a limit on pace; a security control that keeps paced models from being stolen.
- run-3: O1. Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access (desks, badges, laptops, tools and permissions comparable to internal risk-assessment teams) to verify its safety practices and commitments and report incidents; Anthropic commits to this unilaterally and proposes it be required by law. (p. 1) Not itself a limit on pace: it is the mechanism that makes pacing commitments verifiable.
- run-3: O2. Frontier AI companies must be legally required to complete risk assessments (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, and publicly disclose serious incidents attributed to that model. (p. 1) Not itself a limit on pace: a duty to assess and report.
- run-3: O5. AI companies must strengthen security to prevent theft of model weights and algorithmic secrets, and government testing must include red teaming of that protection. (p. 1) A limit on rivals' pace (stops them catching up by theft) that fits none of the rules. Suggested rule: Weight and secret security against rivals.
- run-3: O6. The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and block Chinese remote access to data centres, and Congress should pass the MATCH, AI OVERWATCH and Chip Security acts to strengthen these controls. (p. 1) A limit on a rival state's pace through denial of chips, fitting none of the rules. Suggested rule: Chip export controls.
- run-3: O7. Governments and companies must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. (p. 1) A limit on rivals' pace (stops them narrowing the gap by distillation) that fits none of the rules. Suggested rule: Anti-distillation measures.
- run-3: O14. Frontier AI companies in democratic countries must coordinate to set common safety standards and limits on the rate of unchecked AI progress, with the US government issuing a narrow antitrust waiver for these safety discussions. (p. 1) A limit on pace whose form is left open, so it fits none of the rules. Suggested rule: Industry-agreed pace limits (form unspecified).

## The verification the proposal names

### run-1

- Each frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments, report incidents and assess training pipelines (Anthropic commits to this unilaterally; legislation should require it of all frontier companies). → evaluators publish their findings, including on the access they did or did not receive
- Frontier AI companies must complete risk assessments each time they start training or internal deployment of a new frontier model, publicly disclose serious incidents attributed to it, and share key sensitive information with independent evaluators and/or regulators. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo mandatory testing by government agencies or licensed third parties (for biology, cybersecurity, loss of control and other national security risks, including red teaming of weight and secret protection), and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. → mandatory testing by government agencies or licensed third-party organisations
- Legislation should impose a waiting period, initially perhaps 60 to 90 days and extendable by a qualified agency, during which a frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models (with narrow exceptions for alignment, security and safety testing). → ?
- Legislation should direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and to block the training or deployment of models that reach the thresholds without meeting the requirements. → certifications through evaluations, interpretability analyses and audits of training environments, as an extension of the testing and auditing process
- The US should not sell powerful AI chips or semiconductor manufacturing equipment to China, and should crack down on chip smuggling and on Chinese remote access to data centres. → ?
- Governments and companies should crack down on unauthorised distillation of frontier models by companies in authoritarian countries. → ?
- AI companies must strengthen their security and prevent theft of model weights (and algorithmic secrets). → red teaming of companies' protection of model weights and algorithmic secrets within mandatory testing and auditing
- Frontier AI companies in democratic countries should coordinate, with a narrow US antitrust waiver or government mediation, to set common safety standards and limits on the rate of unchecked AI progress. → embedded evaluators
- In a global agreement, both sides would test their models before release for acute risks such as cybersecurity, biology and alignment. → possibly a global standards body
- In a global agreement, states would accept a speed limit on the rate of recursive self-improvement. → ?
- In a global agreement, participating governments would substantially limit the overall rate of AI development, possibly as a full pause. → monitoring, needing very high confidence (no mechanism specified)
- Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these by its Responsible Scaling Officer gates substantially more powerful training runs or deployments (aiming for independent audit before proceeding). → risk assessments shared with the board, Long-Term Benefit Trust and external evaluators
- Anthropic holds back general release of new frontier models until its misuse classifiers meet the standard more capable models require, and limits full internal deployment of a frontier model while testing continues. → ?
- For the first 14 days after training each model that advances the frontier, Anthropic will not apply that model to research aimed at improving the capabilities of future AI models. → an evaluator could help determine what counts as capabilities work
- Anthropic delays pretraining of its next model by at least six weeks, from November to January, and will extend the delay if its safety and security progress is not satisfactory by January (smaller-scale internal R&D continues). → ?
- Anthropic assesses every new significant algorithmic advance for alignment and monitorability before including it in model training. → ?

### run-2

- Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access so they can verify its safety practices and commitments and report incidents. → the evaluators' own access, with a right to publish their findings without company editorial control
- Frontier AI companies must complete risk assessments (covering alignment, monitoring and security) each time they start training or internally deploying a new frontier model, and publicly disclose serious incidents attributed to it. → key sensitive information shared with independent evaluators and/or regulators
- Frontier AI models must undergo mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government may block commercial releases and internal frontier training or deployments that present an unacceptable risk. → mandatory testing by government agencies or third-party organisations they license
- Frontier AI companies must strengthen their security to prevent theft of model weights and algorithmic secrets. → red teaming of companies' protection of model weights and algorithmic secrets, as part of mandatory testing and auditing
- By law, a frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially (with narrow exceptions for alignment, security and safety testing). → ?
- A qualified agency (such as CAISSI) must set capability thresholds and safety/security requirements, and block the training or deployment of models that reach those thresholds without meeting the requirements. → an extension of the mandatory testing and auditing process by government agencies or licensed third parties
- Frontier AI companies in democratic countries must coordinate to set common safety standards and limits on the rate of unchecked AI progress. → permanent embedded evaluators
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, and must crack down on chip smuggling and on Chinese remote access to data centres. → ?
- Unauthorised distillation of frontier models by companies in authoritarian countries must be cracked down on. → ?
- States (the US and China) would agree to test their models before release for acute risks in areas such as cybersecurity, biology and alignment. → testing possibly through a global standards body; verifying that neither side has secret untested models is left as an open difficulty
- States would agree to some kind of speed limit on the rate of recursive self-improvement, in which models build future models. → ?
- Participating governments would agree to a full pacing, or even a pause, that substantially limits the overall rate of AI development. → monitoring, not described further
- Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these reports by its Responsible Scaling Officer gates substantially more powerful training runs or deployments. → reports shared with the board, Long-Term Benefit Trust and external evaluators, with independent audit as an aim
- Anthropic holds back general release and full internal deployment of new frontier models until its misuse classifiers, monitoring and controls meet the standard more capable models require. → ?
- For the first 14 days after training each model that advances the frontier, Anthropic does not apply that model to research aimed at improving the capabilities of future AI models (safety work excepted). → an evaluator could help determine what counts as capabilities work; Anthropic publishes updates to the waiting period
- Anthropic delays pretraining its next frontier model by at least six weeks (November to January), and extends the delay if it is not satisfied with its safety and security progress by January; smaller-scale internal R&D continues. → ?
- Anthropic assesses every new significant algorithmic advance for alignment and monitorability before including it in model training. → ?
- Anthropic requires highly restricted computing clusters for inference and training of its most sensitive frontier models, to make model weights harder to steal. → ?

### run-3

- Every frontier AI company must give a team of embedded third-party evaluators ongoing, roughly employee-like access (desks, badges, laptops, tools and permissions comparable to internal risk-assessment teams) to verify its safety practices and commitments and report incidents; Anthropic commits to this unilaterally and proposes it be required by law. → evaluators may publish findings, including the access they did or did not receive, without company editorial control
- Frontier AI companies must be legally required to complete risk assessments (covering alignment, monitoring and security risks) each time they start training or internal deployment of a new frontier model, and publicly disclose serious incidents attributed to that model. → key sensitive information shared with independent evaluators and/or regulators
- Anthropic does risk assessments for internal training and deployment of frontier runs, and approval of these reports by its Responsible Scaling Officer is required before substantially more powerful training runs or deployments proceed. → risk assessments shared with the board, Long-Term Benefit Trust and external evaluators; independent audit as a later aim
- Frontier AI models must undergo rigorous mandatory testing by government agencies or licensed third parties for biology, cybersecurity, loss-of-control and other national security risks, and the government must be able to block commercial releases and internal frontier training or deployments that present an unacceptable risk, through a well-defined administrative process. → mandatory testing by government agencies or licensed third-party organisations
- AI companies must strengthen security to prevent theft of model weights and algorithmic secrets, and government testing must include red teaming of that protection. → red teaming (strong adversarial testing) of companies' weight and secret protection
- The US must not sell powerful AI chips or semiconductor manufacturing equipment to China, must crack down on chip smuggling and block Chinese remote access to data centres, and Congress should pass the MATCH, AI OVERWATCH and Chip Security acts to strengthen these controls. → ?
- Governments and companies must crack down on unauthorized distillation of frontier models by companies in authoritarian countries. → ?
- By law, a frontier AI model with significantly greater capabilities may not be used to enhance the capabilities of future frontier models during a waiting period of perhaps 60 to 90 days initially, which a qualified agency may increase substantially, with narrow exceptions for alignment, security and safety testing. → ?
- For the first 14 days after training each model that advances the frontier, Anthropic will not apply that model to research aimed at improving the capabilities of future AI models (safety work excepted), and will publish updates when it changes the period. → an evaluator could help determine which work counts as capabilities work
- Legislation should direct a qualified agency (such as CAISSI) to set capability thresholds with matching safety and security requirements, and to block the training or deployment of models that reach a threshold without meeting the requirements. → an extension of the mandatory testing and auditing process; certifications from evaluations, interpretability analyses and audits of training environments
- Anthropic delayed the pretraining of its next frontier model by at least six weeks, from November to January, and will extend the delay if it is not satisfied with its safety and security progress by January (smaller-scale internal R&D continues). → ?
- Anthropic holds back general release and full internal deployment of new frontier models until its misuse classifiers and monitoring meet the standard it sets for more capable models. → ?
- Anthropic makes alignment and monitorability safety assessments of every new significant algorithmic advance before including it in model training. → ?
- Frontier AI companies in democratic countries must coordinate to set common safety standards and limits on the rate of unchecked AI progress, with the US government issuing a narrow antitrust waiver for these safety discussions. → verifiability provided by permanent embedded evaluators
- The US and China (and other states) should agree that each side tests its models before release for acute risks in areas such as cybersecurity, biology and alignment, possibly through a global standards body. → ?
- States should agree some kind of speed limit on the rate of recursive self-improvement, slowing it from extremely fast to only somewhat fast. → ?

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
