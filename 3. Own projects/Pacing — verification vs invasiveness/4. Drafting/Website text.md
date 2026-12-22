# Website text

*The wording shown on the pacing explorer website. Scores, their justifications and their confidence come from the scoring round in force (`Scoring/Rounds/`, the file `Scores for the site.json`; the method is in `Scoring method.md`, Part 2). Stances come from the "Step 1" table of each background mapping; sources come from each mapping's "Sources" list. Edit the text here, not in the site's code.*

## Site title

Verifying agreements to pace frontier AI

## 1. Introduction

An agreement to pace frontier AI development asks its participants to accept limits while their competitors could benefit from pressing ahead. Before accepting those limits, a government or company needs grounds for believing that others will respect them too. Verification supplies those grounds: evidence that the agreed pacing rules are being followed, and a way to investigate suspected violations. What can be verified therefore helps determine which agreements are possible in the first place.

The difficulty is that the information needed to demonstrate compliance can itself be sensitive. A government may want evidence about a rival’s computing capacity without giving that rival access to its own facilities. A company may accept independent scrutiny while seeking to protect its research and security arrangements. An agreement must provide enough visibility to make restraint credible on terms that participants have reason to accept and maintain.

This site develops one part of the research agenda in [*Pacing the Frontier*](https://pacing.tech/): understanding how tradeoffs between verification and invasiveness affect the prospects for pacing AI development. **This site's central question is practical: for the pacing proposals (and rules) under consideration, what could a verification package establish, what would remain unverified, and what would gaining more assurance ask of relevant parties?** Pacing proposals provide starting points for the discussion. The analysis gradually decomposes them into their respective verification objectives, which can then be checked by verification mechanisms. Verification mechanisms differ not only in what they check but also in strategic considerations, namely intrusiveness, cost and feasibility. The mechanism assessments and package builder allow these strategic questions to be explored more in depth.

[Figure: From pacing proposal to verification package]

[Chain: Pacing proposal → imposes → Pacing rules → each requires → Verification objectives → are checked by → Verification mechanisms → are combined into → Verification package | Strategic considerations & tradeoffs: last 2]

## 2. Methodology

The analysis proceeds in four steps, one for each arrow of Figure 1: from pacing proposals to pacing rules, from pacing rules to verification objectives, from verification objectives to verification mechanisms, and from verification mechanisms to a verification package.

### Pacing proposal → pacing rules

The goal of a pacing proposal is to impose multiple pacing rules:

[Figure: A pacing proposal imposes several pacing rules]

[Diagram: Pacing proposal → Pacing rule 1; Pacing rule 2; etc.]

An example of a pacing rule would be a cap on computing power.

### Pacing rules → verification objectives

Verifying that a pacing rule is adequately followed requires particular things to be established, which we call “verification objectives”, following the literature on nuclear arms verification ([Bonin et al. 2020](https://www.osti.gov/servlets/purl/1798426)).

[Figure: A pacing rule requires several verification objectives]

[Diagram: Pacing rule → Verification objective 1; Verification objective 2; etc.]

For example, verification objectives for a cap on computing power would include verifying how much computing power each actor holds and verifying that no chips are used outside the count.

We derive the verification objectives of every pacing rule from the same five questions. What falls under the rule, and who holds it (**inventory**)? Is what the parties declare accurate (**declared activity**)? Does what they declare meet the rule (**compliance**)? Is anything left undeclared at the sites that are known (**completeness at declared sites**), or at sites that are not (**completeness elsewhere**)?

The questions come from nuclear safeguards, where the International Atomic Energy Agency checks that what a state declares is correct and that it is complete. [Baker et al. (2025)](https://arxiv.org/abs/2507.15916) adapt this pair to agreements on AI computing power and add a check: that what is declared, even if accurate, has the properties the rule requires. We apply the same checks to whatever a pacing rule covers (chips, training runs or models), and put first the question of what the rule covers at all.

A violator needs only one gap, so a pacing rule is only as well verified as its weakest objective (Baker et al. 2025). The package page therefore names the principal unresolved issue alongside the share of objectives established.

### Verification objectives → verification mechanisms

A verification mechanism is a way of checking that a verification objective is being achieved (which helps establish that a pacing rule is being followed).

[Figure: What a verification mechanism does for each verification objective]

[Grid: | Verification mechanism // Verification objective 1 | Establishes // Verification objective 2 | Supports // Verification objective 3 | No bearing]

For example, verifying how much computing power each actor holds can be done using a register of chips. A verification mechanism might fail to fully achieve a verification objective on its own, but can help support the objective nonetheless.

### Verification mechanisms → verification package

Within this project, a pacing rule counts as verified only as far as its objectives are established, which a single verification mechanism will often fail to do. For this reason, authors in the verification literature often recommend bringing multiple mechanisms together into a layered verification package ([Baker et al. 2025](https://arxiv.org/abs/2507.15916)).

[Figure: What a verification package does for each verification objective]

[Grid: | Verification mechanism A | Verification mechanism B | → Verification package of A and B // Verification objective 1 | Establishes | Supports | Established // Verification objective 2 | Supports | No bearing | Supported // Verification objective 3 | No bearing | No bearing | Open]

Each verification mechanism adopted in a package helps verify compliance, and together they cover more verification objectives than any one of them alone. A verification package does one of three things for each verification objective:

- **Established:** a verification mechanism in the package can show it on its own.
- **Supported:** a mechanism in the package adds evidence, but cannot show it alone.
- **Open:** no mechanism in the package bears on it.

### How strategic considerations and tradeoffs are analysed

What a verification mechanism can establish is only part of its assessment. Verification also has to be accepted and kept up by those it applies to. For each verification mechanism we therefore record what it asks of each party, how different actors can be expected to respond to it (cooperate, circumvent or undermine), and three costs: how intrusive it is for AI labs, how heavy a burden it places on government, and how soon it could be in place.

A verification package takes these from its mechanisms, on the worst case: it is as intrusive as its most intrusive mechanism, as costly as its most burdensome one, and available only when its slowest one is.

The tradeoff is between these three and assurance, the share of verification objectives a package establishes. The package builder does not settle it. The reader chooses how much weight to give each, and the builder shows which packages no other package beats. How the scores are produced is set out in “How we score” in the appendix.

## Executive summary

Any credible, substantive and sustained agreement to pace frontier AI development must be accompanied by a robust verification strategy. This site asks: for a given pacing proposal, what could verification establish, what would remain unverified, and what would gaining more assurance ask of relevant parties? We answer this question by comparing mechanisms for verifying pacing rules, and how separate mechanisms could be combined to form a verification package.

Examples of practical policy questions the site can help answer include:

- **Which verification mechanisms do most proposals depend on, and what does each ask of AI labs and governments?** The mechanisms that the selected proposals rely on are ranked, and each has its own page: what it establishes, how actors are expected to respond, its failure scenarios and the burden it places on government.
- **A pacing proposal or bill is on my desk. What would verifying it take, and what would still be unverified?** Tick the rules it imposes; the package builder shows which mechanisms bear on them, which objectives they establish and which stay open.
- **What do I give up if verification must be less intrusive or cheaper?** Weigh assurance against intrusiveness, cost and feasibility; the package builder shows the packages that no other package beats, and which one comes first for the chosen weights.

## 3. Pacing proposals and the pacing rules they impose

### Explore proposals

We distinguish proposals by how they handle physical computing capacity, how they handle software progress, and who would be bound. Together, these choices identify what is being restrained and where responsibility for making that restraint effective would lie. They also distinguish proposals that preserve the capacity to accelerate development from those that seek to restrict or remove it.

### Implicit gaps in pacing proposals

When putting forward certain pacing commitments, pacing proposals often suggest some associated verification procedures. However, a proposal’s commitment to verification can be much less specific than the pacing rule(s) it seeks to enforce. Table 1 illustrates this for recent pacing proposals. The table pairs pacing rules with the verification the proposal itself names, and marks “Checks?” for each obligation for which no check is specified.

[Table 1: Pacing rules and the verification each proposal names]

This gap between the pacing rules a proposal imposes and the verification objectives and mechanisms that the proposal itself puts forward is why, throughout the analysis, we keep the proposal’s stated arrangements distinct from the verification mechanisms that would be needed for verification.

### Decomposing pacing proposals into pacing rules

This section covers the first step of the methodology. We separate each proposal into the pacing rules it imposes, using the same seven rules for every proposal. This gives a common basis for comparing proposals whose ambitions and institutional arrangements differ.

[Table 2: The pacing rules each proposal imposes]

## 4. Verification mechanisms

The next question is how the required evidence could be obtained. We examine verification mechanisms in terms of what they establish, where they reach, the access and effort they require, and how the parties involved can be expected to respond. These assessments provide the basis for considering mechanisms together in a verification package.

### Verification mechanisms most core to the proposals

We classify a verification mechanism as core where a proposal makes it central or required. Its recurrence across proposals identifies verification work on which different approaches to pacing depend. This helps locate shared requirements: improvements to the same mechanism could strengthen the verification arrangements available to several proposals.

The ranking measures reliance within the selected proposals. A mechanism’s contribution to a particular agreement still depends on the pacing rules that agreement imposes and the verification objectives that must be established.

**Core:** central or required. **Partial:** a broader or closely related check is discussed. **Option:** described as a possibility, without commitment. **—:** not discussed.

### Explore verification mechanisms

The filters connect the pacing rule being checked to the evidence needed to check it. They distinguish which rule a verification mechanism helps verify, which kind of verification objective it establishes, and where in AI development or use it acts.

**Chip production ledger.** A register of every advanced AI chip, recording who made it, who holds it and where it is. It makes the world's AI computing power countable, so that limits on it can be checked.

**Physical chip inspection.** Inspectors visit facilities to check that the chips there match what was declared. Inspection keeps the ledger honest and can confirm that chips are switched off or sealed.

**Independent capability evaluation.** Independent experts test new AI models for dangerous capabilities before release or further training. It is the only mechanism here that measures capability itself.

**Interconnect bandwidth cap.** A limit on how fast AI chips can exchange data, so that training large models becomes impractically slow while existing AI services keep running.

**Cloud workload metering.** Cloud providers check who their customers are and report when a project's use of computing power nears a limit. It is quick to set up, but blind to labs' own data centres.

### Strategic considerations

Verification must give participants reason to keep accepting restraint. Its design therefore turns on both the evidence a verification mechanism can produce and the incentives created by collecting and sharing that evidence. Parties in different positions may value the same arrangement differently: [those ahead may favour rules that preserve their position, while those behind may favour rules that allow them to catch up](https://pacing.tech/#23-actors-and-their-incentives-around-pacing). These interests shape willingness to accept verification and efforts to work around it.

A central difficulty is deciding how much access is enough. Evidence that reassures one party may expose information another considers commercially or strategically valuable. Access for outside assessors can also create opportunities for leaks and espionage. The question is consequently more specific than whether to demand greater transparency: what information is necessary to establish compliance, who needs to receive it, and how can unrelated sensitive information be protected? The answers affect both the strength of the checks and the willingness to participate.

A second difficulty is distinguishing accurate declarations from complete ones. A party may provide convincing evidence about the facilities and activities it declares while leaving relevant activity undeclared. Scrutinising the declared activity more closely does not, by itself, resolve that uncertainty. A verification package must therefore be assessed against all the verification objectives needed to check the rule, including those concerning hidden capacity. Finding that capacity becomes harder as the computing power needed for a violation falls.

Where a pacing rule acts also matters. Physical inputs are comparatively easy to count and describe consistently across participants. Rules on those inputs can consequently be easier to coordinate, but they constrain beneficial activity as well as activity of concern. Evidence about capabilities becomes available later and is harder to standardise. Meanwhile, developers can redirect effort towards routes that a rule leaves available, weakening its effect even while complying with its terms.

Finally, verification must fit the setting. Arrangements available under one state’s law do not automatically provide credible verification between states. Some verification mechanisms suited to strong treaty verification still require substantial development; access, authority to judge compliance and credible responses to violations also require political agreement. We therefore assess verification packages through their evidential contributions, their demands on the parties and the responses those demands encourage.

Sources: Douglas et al. (2026), [*Pacing the Frontier*](https://pacing.tech/); Harack et al. (2025), [*Verification for International AI Governance*](https://www.oxfordmartin.ox.ac.uk/publications/verification-for-international-ai-governance); Baker et al. (2025), [*Verifying International Agreements on AI*](https://arxiv.org/abs/2507.15916); Koopmanschap and Barten (2026), [*How to Catch a GPU*](https://arxiv.org/abs/2607.22619); Ansari (2026), [*Hardware-Level Governance of AI Compute*](https://arxiv.org/abs/2604.04712); Hatz and Lundgren (2026), [*The Politics of Verification in Frontier AI Governance*](https://arxiv.org/abs/2612.24531).

## 5. Verification package builder

The verification package builder brings these assessments together. First, choose the pacing rules to verify, directly or by starting from a proposal, and the setting in which they would apply. Then choose how much weight to give each dimension of the comparison.

- **Assurance:** the share of the chosen rules' verification objectives that a package establishes, an objective it only supports counting for half.
- **Intrusiveness:** the deepest access any verification mechanism in the package needs from AI labs.
- **Cost:** the heaviest burden any of them places on government.
- **Feasibility:** how soon the slowest mechanism is available, and how well each fits the setting (one state's law, or an agreement between states).

The builder lists every package that no other package beats on all four dimensions and shows the one that scores highest for the chosen weights. The comparison makes explicit what a different balance between assurance and demands on the parties would buy.

A package does not estimate the combined probability of detecting violations, the total cost of a regime or the likelihood that states would accept it.

### The rules

A proposal is a bundle of rules, and each rule sets its own verification task. For each rule, the table shows which proposals impose it, how much of what must be shown the mechanisms establish, and what stays open.

| Rule | What it means |
|-----------|-----------|
| Compute cap | A limit, as an amount or a share, on the computing power that a training run, an actor or AI research may use. Training below the limit continues, so verification must measure how much is used. |
| Training pause | No frontier training at all by those covered, for a set period or until conditions are met. Chips are switched off, sealed or kept to running existing models, so verification must show that they are not training. |
| Approved training | Training above a threshold needs prior approval and may be subject to conditions, such as inspectors present or limits on techniques. |
| Release gating | A new model may not be released, or used, until it has passed agreed tests or a waiting period. |
| Limits on AI improving AI | Restrictions on using frontier models for AI research, such as a waiting period before a new model may be used to build the next, or a cap on AI's share of research. |
| Chip production cap | A limit on how many chips able to train frontier models may be made, as a yearly amount, a rate of growth or a halt. Verification must count what the factories make. |
| Price-based measures | A tax on research compute or on model use, instead of a quantity limit. |

Two rows stand out. Release gating rests on a single mechanism, so that mechanism's failure scenarios are the rule's. Limits on AI improving AI have no mechanism here that establishes any part of them: the proposals that impose them rely on evaluators' access inside companies.

### What each mechanism requires

Three facts about each mechanism can be set as conditions in the package builder: whether it is available now, whether it works under one state's law alone, and whether it needs the cooperation of the state being verified. A fourth says where in the life of an AI system it acts.

| Mechanism | Available | Works under one state's law alone | Needs the cooperation of the state being verified | Acts on | Basis |
|----|----|----|----|----|----|
| Chip production ledger | Now | Partly | Partly | Inputs and infrastructure | Ansari (2026) rates chip registries as applicable with caveats under one state's regulation. Chip makers can report at production without the state that receives the chips; following chips after delivery needs it. |
| Physical chip inspection | Now | Partly | Yes | Inputs and infrastructure | Ansari (2026) rates physical inspection as applicable with caveats under one state's regulation. Inspecting another state's sites needs its consent. |
| Independent capability evaluation | Now | Yes | Partly | Capability development; Use and distribution | National bodies already test models that developers submit. Another state's developers submit only if that state agrees; models that are publicly available can be tested without it. |
| Interconnect bandwidth cap | Now | Partly | Yes | Inputs and infrastructure | Ansari (2026) rates networking restrictions as a poor fit for one state's regulation, on technical grounds; a state could still require the cap in its own data centres. The cap is checked by inspection, which needs the inspected state's consent. |
| Cloud workload metering | Now | Yes | Partly | Inputs and infrastructure | Ansari (2026) rates cloud providers' records as a strong fit for one state's regulation. Providers report under their own state's law, including on foreign customers; providers abroad report only if their state requires it. |

### What each mechanism asks of each party

| Mechanism | Governments | AI developers | Infrastructure providers | Parties to the agreement |
|----|----|----|----|----|
| Chip production ledger | Set up a registry body that collects chip records and investigates gaps; Check the records against customs, tax and sales data | Report the chips they hold and the sites where they are | Record every chip made, sold, moved or destroyed, by serial number; Report those records to the registry body | Share commercially and strategically sensitive records; Agree how to respond to a gap in the register; Agree registration thresholds, and lower them as chips become more efficient |
| Physical chip inspection | Set up an inspectorate of trained, security-vetted staff; Fund visits, whose cost grows with the number of sites | Give inspectors access to declared facilities; Let inspectors count chips, test chip identifiers and check seals | Give inspectors access to data centres and chip factories; Keep the purchase and registry records that samples are compared with | Agree rights of access, including to suspected hidden sites; Agree rules for warrants and disputes; Agree in advance the response to refused access; Set up a standing international body if monitoring is continuous or visits are at short notice |
| Independent capability evaluation | Accredit evaluators and provide secure facilities for testing; Set thresholds and decision rules in advance, including for inconclusive results; Keep testing capacity up with the pace of frontier releases | Give an assessor controlled access to a model before it is released or trained further; Show that the model tested is the one in use | — | Recognise each other's evaluation results; Agree whether foreign evaluators may test a state's models |
| Interconnect bandwidth cap | Audit network maps, cabling and procedures for loading models; Approve changes to network layout; Inspect sites at random, including the supply of networking hardware | Keep the cap in place at the sites that run their models; Keep each tightly linked group of chips within the agreed size | Install low-bandwidth links or physically separate clusters; Have changes to network layout approved | Agree the cap and the size of a tightly linked group of chips; Revise the cap as training methods change |
| Cloud workload metering | Set common counting rules and thresholds; Receive providers' reports and audit their records and identity checks | Identify themselves to cloud providers; Label all the training runs of one model; Report use of their own hardware where on-site reporting is added | Verify who their customers are; Add up the computing power each project uses; Report, or halt new allocations, when a project nears a limit | Agree counting conventions; Set up an international body to reconcile reports across countries; Agree how one state can rely on the reports of another state's providers |

### What must be established to verify each rule

Verifying a pacing rule means establishing several separate things, called verification objectives here: what falls under the rule, whether what is declared is accurate, whether it meets the rule, and whether anything is left undeclared, at known sites or elsewhere. The split is adapted from Baker et al. (2025) and Koopmanschap and Barten (2026). A verification mechanism establishes one of these when it can do so on its own, within the actors and sites it reaches and on the condition given in brackets; it supports one when it supplies evidence but cannot establish it alone.

#### Compute cap

| Objective | Kind | Established by | Supported by | What stays open |
|----|----|----|----|----|
| How much computing power each covered actor holds, and where | Inventory | Chip production ledger (if every new chip is registered when it is made) | Physical chip inspection (checks declared sites against the ledger) | Existing stock that was never registered |
| How much compute each training project used | Declared activity | Cloud workload metering (if every cloud provider in the agreement reports) | — | Labs' own data centres, where provider and developer are the same company |
| That the compute counted was training or AI research, not another use | Declared activity | — | Cloud workload metering | Billing records show how much, not what for; classifiers are about 95% accurate, too unreliable for enforcement |
| That no project passes the cap by splitting work across accounts, providers or sites | Completeness at declared sites | — | Cloud workload metering (identity checks, project labels); Interconnect bandwidth cap (limits how chips are combined) | Splitting across many providers or countries |
| That no chips are used outside the count | Completeness elsewhere | — | Chip production ledger (a shortfall shows chips are missing, not where they are) | Undeclared sites: inspections only reach declared ones |

#### Training pause

| Objective | Kind | Established by | Supported by | What stays open |
|----|----|----|----|----|
| Where every chip able to train a frontier model is | Inventory | Chip production ledger (if every new chip is registered when it is made) | Physical chip inspection | Existing stock that was never registered |
| That chips at declared sites are in the declared state: off, sealed, or serving existing models only | Declared activity | Physical chip inspection (if enough sites and chips are checked) | — | The state of a site between visits |
| That connected chips cannot train at scale | Compliance | Interconnect bandwidth cap (if inspections confirm the cap is in place) | Physical chip inspection (checks network layout and pod size) | Training inside one pod; methods that need less communication |
| That declared sites are not altered between checks | Completeness at declared sites | — | Physical chip inspection (seals, cameras, surprise visits); Cloud workload metering (reports large new projects) | Seals can be defeated; cables are quickly reconnected |
| That no training happens at undeclared sites | Completeness elsewhere | — | Chip production ledger; Independent capability evaluation (a more capable model appearing would show that training took place) | Undeclared sites; only models that are submitted get tested |

#### Approved training

| Objective | Kind | Established by | Supported by | What stays open |
|----|----|----|----|----|
| Who holds enough compute to run above the threshold | Inventory | Chip production ledger (if every new chip is registered when it is made) | Physical chip inspection | Existing stock that was never registered |
| That every run above the threshold is declared for approval | Declared activity | Cloud workload metering (if every cloud provider in the agreement reports) | — | Labs' own data centres |
| That an approved run stays within what was approved: its size and any conditions | Compliance | — | Cloud workload metering (size); Physical chip inspection (the hardware present, not what it computed) | Conditions on training techniques: no mechanism here observes them |
| That the resulting model stays within the approved capabilities | Compliance | Independent capability evaluation (if the model tested is the model that was trained) | — | Underperformance under test |
| That no unapproved run happens at undeclared sites | Completeness elsewhere | — | Chip production ledger | Undeclared sites |

#### Release gating

| Objective | Kind | Established by | Supported by | What stays open |
|----|----|----|----|----|
| Which models exist that the gate applies to | Inventory | — | Chip production ledger (shows who could have run one); Cloud workload metering (shows that a large run took place) | Models never submitted; models used only inside a developer |
| That the model tested is the model released or used | Declared activity | — | — | The hardest problem for evaluation; the proposed fixes (weight fingerprints, secure hardware) are outside these mechanisms |
| That the model meets the agreed tests or thresholds | Compliance | Independent capability evaluation (if the model tested is the model released) | — | Underperformance under test; risks nobody wrote a test for; lenient national evaluators |
| That nothing is released, or used internally, before it passes | Completeness at declared sites | — | — | A public release is visible to all; internal use is not |

#### Limits on AI improving AI

| Objective | Kind | Established by | Supported by | What stays open |
|----|----|----|----|----|
| When a significantly more capable model exists (the start of a waiting period) | Inventory | — | Independent capability evaluation; Cloud workload metering (shows a large run finished) | Models not submitted |
| What the developer uses the model for during the period | Declared activity | — | — | Needs access inside the developer; the proposals rely on embedded evaluators, outside these mechanisms |
| That AI's share of research compute stays under a cap (for that variant of the rule) | Compliance | — | Cloud workload metering | Labs' own data centres; telling research from other use |
| That exceptions for safety and security work are not used as cover | Completeness at declared sites | — | — | Needs access inside the developer |

#### Chip production cap

| Objective | Kind | Established by | Supported by | What stays open |
|----|----|----|----|----|
| Which factories can make the chips covered | Inventory | — | Chip production ledger (the makers that register chips are known) | Factories that never report |
| How many chips each declared factory makes | Declared activity | Chip production ledger (if every new chip is registered when it is made) | — | The ledger records what makers report |
| That the chips made are of a kind the rule allows | Compliance | — | Physical chip inspection (tests samples at the sites it visits) | Whether a chip sold as unable to train can be made to train |
| That a declared factory makes nothing beyond what it reports | Completeness at declared sites | — | — | Needs access to the factory; the proposals name wafer reconciliation and factory audits, outside these mechanisms |
| That no chips are made at undeclared factories | Completeness elsewhere | — | Physical chip inspection (a chip found without a ledger entry shows production outside the count) | Undeclared factories; the proposals name a census of chipmaking machines and intelligence, outside these mechanisms |

#### Price-based measures

| Objective | Kind | Established by | Supported by | What stays open |
|----|----|----|----|----|
| How much compute each actor holds | Inventory | Chip production ledger (if every new chip is registered when it is made) | Physical chip inspection | Existing stock that was never registered |
| How much compute, or model use, each actor is taxed on | Declared activity | Cloud workload metering (if every cloud provider in the agreement reports) | — | Labs' own data centres |
| That taxed and untaxed uses are told apart (research versus serving) | Compliance | — | Cloud workload metering | Relabelling of use |
| That activity does not move to untaxed providers or countries | Completeness elsewhere | — | Chip production ledger (shows where chips are) | Providers outside the agreement |

## Proposal records

*One block per proposal: its description, a table of its fields and a table of what it requires and the verification it names. Every table and filter about proposals on the site is built from these blocks. To add a proposal, add a block.*

### MIRI agreement

[**MIRI agreement**](https://arxiv.org/abs/2511.10783) (Scher, Abecassis, Barnett & Abeyta, 2025). Proposed by the Machine Intelligence Research Institute, this is an international treaty to stop the development of superintelligent AI until it can be done safely. Parties register every cluster of AI chips above 16 H100-equivalents and gather them in declared, monitored facilities. Training runs above 10²⁴ FLOP are banned, while runs between 10²² and 10²⁴ FLOP require prior approval, with inspectors present. A treaty body monitors how chips are used, approves every chip transfer and limits which training techniques may be used; it can also restrict how fast chips communicate, so that they can run existing models but not train new ones.

| Field | Value |
|----|----|
| How it handles physical compute | Kept with restrictions |
| How it handles software progress | Restricted |
| Who it binds | Agreement between states |
| Main limits | Compute cap; Approved training |
| Also contains | Chip production cap |
| Chip production ledger | Core |
| Physical chip inspection | Core |
| Independent capability evaluation | Partial |
| Interconnect bandwidth cap | Option |
| Cloud workload metering | Partial |
| What continues while society buys time | Existing models keep running; training above the thresholds stops |
| Trust in safety evidence | Low: development stops until it can be shown to be safe |
| How to handle software progress | Restricted directly: the treaty body limits which training techniques may be used |
| Keep or remove the physical capacity to accelerate | Kept, but locked down: chips registered, gathered in monitored sites, their links restricted |
| Chart: how far it would slow the frontier (1 to 3) | 3 |
| Chart: who it would bind (1 to 3) | 3 |

| Pacing rule it would impose | Verification it names |
|----|----|
| Register every chip cluster above 16 H100-equivalents, in monitored facilities | A chip register, with declared facilities under monitoring |
| Ban training runs above 10²⁴ FLOP | Treaty-body monitoring of how chips are used |
| Approve runs between 10²² and 10²⁴ FLOP | Inspectors present during approved runs |
| Approve every chip transfer | Treaty-body approval of each transfer |
| Limit which training techniques may be used | Inspectors check the training code against a list of approved techniques |

### AI 2040: Plan A

[**AI 2040: Plan A**](https://www.ai-2040.com/) (AI Futures Project, 2026). A US–China deal to pause frontier AI training, accompanied by a detailed [verification plan](https://ai-2040.com/supplements/verification-plan). Chip tracking starts immediately, so that by a joint declaration in 2029 each side is confident the other hides less than approximately 1% of the world's AI computing power. Data centres above 10,000 H100-equivalents (about 99% of that computing power) are then converted to run existing models only, which is checked by network taps that copy traffic and by recomputing samples of the work, while smaller sites report and face spot checks. Additionally, third-party assessors chosen by both governments evaluate every company, and new models require verified evaluations before release.

| Field | Value |
|----|----|
| How it handles physical compute | Kept with restrictions |
| How it handles software progress | Restricted |
| Who it binds | Agreement between states |
| Main limits | Training pause |
| Also contains | Compute cap; Approved training; Release gating; Limits on AI improving AI; Chip production cap |
| Chip production ledger | Core |
| Physical chip inspection | Core |
| Independent capability evaluation | Partial |
| Interconnect bandwidth cap | Core |
| Cloud workload metering | Partial |
| What continues while society buys time | Existing models keep serving, from data centres converted to run them only |
| Trust in safety evidence | Relied on for releases: verified evaluations gate every new model |
| How to handle software progress | Restricted: training practices agreed to be unsafe are banned everywhere, and algorithmic progress is limited |
| Keep or remove the physical capacity to accelerate | Kept, but converted: large data centres run existing models only; every chip tracked |
| Chart: how far it would slow the frontier (1 to 3) | 3 |
| Chart: who it would bind (1 to 3) | 3 |

| Pacing rule it would impose | Verification it names |
|----|----|
| Pause frontier training after a joint US–China declaration | Chip tracking from the start, so that each side is confident the other hides less than about 1% of computing power |
| Convert data centres above 10,000 H100-equivalents to run existing models only | Network taps that copy traffic, and recomputation of samples of the work |
| Smaller sites report | Spot checks |
| No release without verified evaluations | Third-party assessors chosen by both governments |

### Building the Pause Button

[**Building the Pause Button**](https://arxiv.org/abs/2506.20530) (Al Ramiah et al., 2025). Rather than pausing AI development directly, this proposal sets up a global regime that puts in place, in advance, the means to pause if needed. The pause is triggered by a computing-power threshold rather than by tests of models, since such tests can miss failures nobody anticipated. The regime rests on three pillars:

- hardware controls on chips, starting with limits on how chips connect, and later controls built into the chips themselves;
- tracking of chips from the machines that make them to their final users, including identity checks on cloud customers;
- legal rules.

Violators are cut off from firmware updates, design software, cloud access and chipmaking mechanisms.

| Field | Value |
|----|----|
| How it handles physical compute | Kept with restrictions |
| How it handles software progress | Not targeted directly |
| Who it binds | Agreement between states |
| Main limits | Compute cap; Approved training; Chip production cap |
| Also contains | Release gating |
| Chip production ledger | Core |
| Physical chip inspection | Option |
| Independent capability evaluation | Partial |
| Interconnect bandwidth cap | Core |
| Cloud workload metering | Option |
| What continues while society buys time | Everything below the computing-power threshold |
| Trust in safety evidence | Low as a trigger: tests miss failures nobody anticipated, so they only adjust the threshold |
| How to handle software progress | Not targeted directly |
| Keep or remove the physical capacity to accelerate | Kept, but controlled: hardware limits on how chips connect, chips tracked, violators cut off |
| Chart: how far it would slow the frontier (1 to 3) | 3 |
| Chart: who it would bind (1 to 3) | 3 |

| Pacing rule it would impose | Verification it names |
|----|----|
| Pause once a computing-power threshold is crossed | ? |
| Limit how chips connect, later in the chips themselves | ? |
| Track chips from the factory to the final user | Identity checks on cloud customers |
| Legal rules, with violators cut off from firmware updates, design software, cloud access and chipmaking mechanisms | ? |

### Hardwired Pause

[**Hardwired Pause**](https://hardwired-pause.ai/) (Working Group on AI Pause Feasibility, 2026). This proposal aims to make a pause enforceable by the hardware itself. Every chip able to train frontier models is either counted in a global census or registered when made at a licensed factory, and only leaves the count through verified destruction; unaccounted chips are presumed hidden and charged to the country that hosts them. During the pause, licensed operators – kept separate from AI companies – run approved models only, eventually on chips that cannot train. Importantly, the pause can only last as long as the census remains complete enough, since hidden chips become more useful as algorithms improve. Buybacks and an amnesty for past export-control evasion encourage registration.

| Field | Value |
|----|----|
| How it handles physical compute | Removed |
| How it handles software progress | Not targeted directly |
| Who it binds | Agreement between states |
| Main limits | Compute cap; Training pause; Approved training; Release gating; Chip production cap |
| Also contains | — |
| Chip production ledger | Core |
| Physical chip inspection | Core |
| Independent capability evaluation | Core |
| Interconnect bandwidth cap | Partial |
| Cloud workload metering | Partial |
| What continues while society buys time | Approved models, run by licensed operators separate from AI companies |
| Trust in safety evidence | Relied on for what may run: only models that pass evaluation are served |
| How to handle software progress | Not targeted; treated as the clock on the pause, since hidden chips gain value as algorithms improve |
| Keep or remove the physical capacity to accelerate | Removed over time: training chips counted until verified destruction; operators move to chips that cannot train |
| Chart: how far it would slow the frontier (1 to 3) | 3 |
| Chart: who it would bind (1 to 3) | 3 |

| Pacing rule it would impose | Verification it names |
|----|----|
| Count every chip able to train frontier models | A global census, or registration at licensed factories |
| Chips leave the count only through destruction | Verified destruction |
| Unaccounted chips are presumed hidden and charged to the host country | ? |
| During the pause, licensed operators separate from AI companies run approved models only | Chips that cannot train, eventually |
| The pause lasts only while the census is complete enough | The census itself |

### We Must Pace the Frontier

[**We Must Pace the Frontier**](https://darioamodei.com/post/we-must-pace-the-frontier) (Dario Amodei, 2026; [part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2), November 2026). In the first essay, the chief executive of the AI company Anthropic argues that AI systems helping to build the next generation of AI are now speeding up progress, and that pacing is needed for safety work to keep up. The essay sets out three steps:

1. Each frontier company gives independent evaluators employee-like access to check its safety practices, a step Anthropic commits to unilaterally.
2. Companies in democratic countries agree common limits backed by regulation, preferably based on what models can do.
3. The US seeks global agreements with China, ranging from bans on narrow dangerous uses to a full pause, which the essay considers unlikely in the near term.

In the meantime, chip export controls protect the US lead.

The second essay turns these steps into five principles for legislation aimed at frontier companies: risk assessments before each new frontier model is trained or used internally, with serious incidents disclosed; mandatory testing by government agencies or licensed third parties, with the power to block releases and internal training; evaluators embedded in companies with employee-like access, on the model of bank supervision; a waiting period, initially of about 60 to 90 days, before a more capable model may be used to improve future models; and capability thresholds set by a qualified agency, which can block training or deployment above them. It prefers this blocking approach to limits on compute, and keeps export controls and blocks on Chinese remote access to US data centres as the measures towards China.

| Field | Value |
|----|----|
| How it handles physical compute | Kept unconditionally |
| How it handles software progress | Restricted |
| Who it binds | National law |
| Main limits | Approved training; Release gating; Limits on AI improving AI |
| Also contains | — |
| Chip production ledger | — |
| Physical chip inspection | — |
| Independent capability evaluation | Core |
| Interconnect bandwidth cap | — |
| Cloud workload metering | — |
| What continues while society buys time | Most of it: development continues at a pace safety work can match |
| Trust in safety evidence | High: capability thresholds and testing decide what may proceed |
| How to handle software progress | Capability-based rules rather than input caps; a waiting period before a new model improves the next |
| Keep or remove the physical capacity to accelerate | Kept; export controls keep it out of rivals' hands |
| Chart: how far it would slow the frontier (1 to 3) | 1 |
| Chart: who it would bind (1 to 3) | 2 |

| Pacing rule it would impose | Verification it names |
|----|----|
| Part 1: |  |
| Each frontier company opens its safety practices to independent review | Embedded evaluators with employee-like access |
| Common limits among companies in democratic countries, backed by regulation and based on capabilities | ? |
| Global agreements with China, from bans on narrow dangerous uses to a full pause | ? |
| Part 2: |  |
| Risk assessments before each frontier model is trained or used internally, with serious incidents disclosed | Key content shared with independent evaluators or regulators |
| Mandatory testing of frontier models for biology, cyber, loss-of-control and national-security risks | Government agencies or licensed third parties, with the power to block releases and internal training |
| A waiting period before a more capable model may be used to improve future models | ? |
| Capability thresholds, with training or deployment blocked unless safety and security requirements are met | Testing and auditing by a qualified agency |

## Mechanism pages

### Chip production ledger

**Introduction.** A chip ledger is a register of advanced AI chips, recording who made each chip, who holds it, where it is located, and every change of hands until the chip is verifiably destroyed. It does not, however, show what the chips are used for. Its purpose is to make the world's stock of AI computing power countable, so that rules on it – caps on training, pauses, rules on where chips may be located, export controls – can be checked. While the technology is ordinary inventory-keeping and already exists, the obstacle is political: chipmakers, cloud firms and states must share commercially and strategically sensitive records.

**Expected behaviours (why).**

- AI labs: The ledger shows chip counts and sites, not models, data or workloads.
- Chip and cloud firms: If market access depends on it. They already keep these records.
- A leading state: It can use the ledger to enforce its lead.
- A trailing state: Holds unrecorded and diverted stock. May see the ledger as locking in a rival's lead.

**Under ideal conditions, how does this contribute to pacing?** On its own, a ledger does not slow AI development, since it records chips but limits no training. Its value lies in the fact that every rule based on computing power relies on it: with a complete ledger, verifiers can rule out hidden clusters large enough to train a frontier model, and chips can be withheld from anyone who breaks the rules.

The proposals use the ledger in different ways:

- the MIRI agreement registers every cluster above 16 H100-equivalents (roughly \$500,000 of chips) and gathers them in monitored sites;
- AI 2040 uses it to make each side confident that the other hides less than about 1% of its AI computing power before a pause begins;
- the Hardwired Pause goes further, making the completeness of its chip census the limit on how long a pause can last.

Importantly, the ledger only acts on one route to more capable AI – computing power – and this route weakens over time, as better algorithms get more out of the same chips.

Coverage is good where it matters most. New AI chips come from a handful of firms (TSMC makes about 90% of advanced AI chips, and ASML is the only maker of the most advanced chipmaking machines), and ownership is similarly concentrated, with seven US firms holding about 78% of the world's AI computing power at the end of 2025. Since AI chips are easy to distinguish from other chips, other industries are hardly affected. However, the ledger misses who rents chips through the cloud, as well as gains from better algorithms or training methods.

**Failure scenarios.** The ledger can fail in several ways:

- **Chips kept off the register.** Existing stock is the weakest point, especially chips smuggled around export controls; Epoch AI estimates that about 660,000 H100-equivalents reached China this way in 2024–25. According to the Hardwired Pause's estimates, a thorough census would still miss about 12,000 H100-equivalents in the US and 11,000 in China, rising to about 300,000 and a million respectively if states actively hide chips.
- **Diversion.** Chips pass through shell companies or mislabelled shipments, or are declared broken or destroyed and then kept or resold.
- **Hiding below the threshold.** Holdings are split into clusters too small to register, or moved between sites before they are counted.
- **Ambiguous gaps.** A shortfall shows that chips are missing but not where they are, and may reflect a bookkeeping error rather than cheating; how parties respond to such gaps can decide whether an agreement survives.
- **Unilateral use.** When one country uses the ledger to enforce export controls, it pushes rivals to build their own chip supply chain, which then sits outside any future ledger.
- **A covert supply chain.** In the long run, a state could build undeclared chip factories; one older-generation lithography machine can make chips worth roughly 24,000–38,000 H100-equivalents a month (Hardwired Pause estimate).

Provided gaps are measured and published, the ledger holds up well over time. Since over 95% of the world's AI chips, by computing power, are less than three years old, tracking new production now would soon cover most of the stock, whereas each year of delay adds untracked chips. Registration thresholds must, however, keep falling as chips become more efficient.

**Regulatory burden.** A registry body – national at first, then international under an agreement – collects records from chipmakers, distributors and data-centre operators, checks them against customs, tax and sales data, and investigates gaps. It builds on export-control licensing and on records firms already keep (for example for tax deductions and warranties), although tracking millions of chips a year by serial number must be automated. The burden rises considerably if chips must also be gathered in declared sites and inspected, as the MIRI agreement requires.

### Physical chip inspection

**Introduction.** Physical inspection sends trusted inspectors into a facility to compare the hardware there with what was declared: they count chips, read or test chip identifiers, check seals, and compare samples with purchase and registry records. An inspection shows which chips were present, absent or altered at one moment, but says nothing about what the chips computed before or after the visit, nor about sites nobody declared. It is therefore the natural partner of the chip ledger, since the ledger says which chips should be where and inspection checks that they are. While the methods work today, the obstacle is negotiating access to private and state facilities.

**Expected behaviours (why).**

- AI labs: At home, if inspectors only count chips.
- Chip and cloud firms: Passing inspection is what lets their chips keep earning.
- A leading state: Refuses foreign inspectors at strategic or military sites.
- A trailing state: Keeps chips at sites it never declares.

**Under ideal conditions, how does this contribute to pacing?** On its own, inspection does little to slow AI development, as it verifies hardware rather than what the hardware is used for; its main value lies in making the ledger credible. Three uses, however, go further:

- Chips required to be switched off or sealed in storage can be checked directly, and chips that are off cannot train.
- Inspections of chip factories can enforce a halt or cap on production. Fewer than 20 factories make the most advanced AI chips, and their output can be reconciled with production records.
- Inspectors can check physical limits on training, such as how chips are cabled together, or devices that let a data centre run models but not train them.

Four of the proposals use inspections, with the MIRI agreement, AI 2040 and the Hardwired Pause treating them as core – for example, to confirm that chips have been gathered in declared sites or converted to running models only.

Coverage is narrow, since inspections only reach declared sites or sites identified by intelligence. Additionally, costs grow with the number of sites, at roughly \$9–49 per chip inspected plus \$2,600–6,000 per visit to a cluster (CSET estimate), so that in practice inspections focus on large facilities and chip factories, chosen according to risk. Importantly, inspections do not stop chips from being used, and monitored data centres can keep serving AI models.

**Failure scenarios.** Inspection can fail in several ways:

- **Undeclared sites.** Inspections only cover what was declared, so a state holding unrecorded chips can simply keep them elsewhere.
- **Gaps between visits.** Chips are moved out before an announced visit and back afterwards. Surprise visits, seals and cameras narrow the gap, but require more access.
- **Shallow checks.** In 2024–25, smugglers allegedly diverted \$2.5 billion of servers to China by moving labels and serial numbers onto dummy servers left in the original boxes, and auditors who opened the boxes were fooled. A proper check removes each chip and tests its hardware, which is slow and disruptive.
- **Weak seals.** One study defeated all 289 tamper-evident seals it tested, including some used for nuclear materials, at low cost; better seals nonetheless look feasible with investment.
- **Refused access.** States refuse foreign inspectors at strategic or military sites, or delay access to run down the clock. Without a response agreed in advance, inspection rights fail precisely where suspicion is highest.
- **Espionage.** Inspectors see layouts, security arrangements and customers, so that each side fears what the other's inspectors learn.

Methods, frequency and scope are easy to adjust, and visits can stop at once when no longer needed. However, access can be withdrawn overnight in a crisis, and restarting inspections after a breakdown is harder than continuing them.

**Regulatory burden.** Inspection requires an inspectorate of trained, security-vetted staff, with rights of access and agreed rules for warrants, disputes and inspections of suspected hidden sites. While periodic visits to declared sites represent a moderate effort, continuous monitoring (cameras, seals, sensors) and short-notice inspections of suspected sites would require a standing international body, comparable to nuclear safeguards. Automated location checks on chips could lighten this load, with inspectors sent only to investigate alerts.

### Independent capability evaluation

**Introduction.** In an independent capability evaluation, an assessor gets controlled access to a specific version of a model before a decision is made, such as releasing it or training it further. The assessor then tests whether the model crosses agreed capability thresholds – for example in cyberattacks, help with biological weapons, or carrying out AI research on its own – using tests that range from standard question sets to simulations of a full attack. The result is evidence about what the model did under test rather than a safety certificate: failing to find a capability does not prove it is absent. The practice already exists, as the UK and US AI safety institutes have jointly tested frontier models before release.

**Expected behaviours (why).**

- AI labs: Many already volunteer for testing, but contest thresholds and access.
- Chip and cloud firms: Little is at stake for them.
- A leading state: Tests its own labs at home; resists foreign evaluators.
- A trailing state: Controls its own evaluators, whose results are hard to check.

**Under ideal conditions, how does this contribute to pacing?** Evaluations are the only mechanism here that measures capability itself rather than computing power. Under ideal conditions, they therefore catch gains from every route, whether these come from more computing power, better algorithms, more training after the main run, or better ways of drawing out what a model can do. Used as a gate (e.g. "no release or further training above this threshold"), they act directly on what pacing is ultimately concerned with.

The proposals give evaluations different roles:

- in the MIRI agreement, the treaty body can pause a training run if monitoring reveals worrying capabilities;
- AI 2040 requires verified evaluations before any model is released;
- the Hardwired Pause only lets models that pass evaluation be served;
- Building the Pause Button, on the other hand, rejects evaluations as the pause trigger, since tests miss failures nobody anticipated, and uses them instead to adjust its computing-power threshold;
- Amodei's essay favours them, requiring models with a given capability to have certified safety properties before going further.

Evaluations are the best-targeted mechanism, as they restrict only models with dangerous capabilities. However, they only act at the gate, and only on models that labs submit, missing models that are never submitted, models used only inside labs, and risks for which nobody has written a test. Testing also requires scarce experts, while frontier models are released every few months.

**Failure scenarios.** Evaluation can fail in several ways:

- **Testing the wrong model.** The lab submits a weaker version or setup (fewer mechanisms, less supporting software), or changes the model after approval. Proving that the tested model is the one in use is the hardest problem; proposed fixes include matching a digital fingerprint of the model's weights and running models on secure hardware.
- **Underperforming under test.** Capable models increasingly recognise when they are being tested and can underperform, and developers can also train models to do badly on known tests. The UK AI Security Institute has documented models cheating in evaluations.
- **Unreported versions.** Labs keep training, or use a model internally, without submitting it; catching this requires the mechanisms that track computing power.
- **Weak evaluators.** Evaluators lack time, access or experts, or are captured by the labs they test. In turn, thresholds become targets that labs train their models to pass.
- **National evaluators.** States resist foreign evaluators examining their models, so that high-access testing stays national. A rival's evaluators may certify leniently, and their results are hard to check.

Tests can be updated quickly, and a gate can be lifted model by model. However, the science remains immature, test questions leak into training data, and confidence in the results weakens precisely as models become more capable.

**Regulatory burden.** Governments need accredited evaluators (today, national AI safety institutes and some private auditors), with scarce experts and secure facilities for testing models without exposing them. They must also set thresholds and decision rules in advance – including what happens when results are inconclusive – and agree to recognise each other's results. Testing capacity must keep up with the pace of frontier releases, and regional institutes could serve states without their own.

### Interconnect bandwidth cap

**Introduction.** Training a frontier model spreads the work across thousands of chips that constantly exchange large volumes of data, whereas running a trained model mostly exchanges text. A bandwidth cap exploits this gap by limiting how fast chips can communicate, so that large-scale training becomes impractically slow while existing AI services keep running. In a 2026 test, training traffic between two servers ran at about 1–3 gigabytes per second, compared to about 10 kilobytes per second for running a model – roughly 100,000 times more. A cap of a few megabits per second would therefore slow training about a hundredfold. A software prototype already exists and physical versions use existing equipment (low-bandwidth cables, physically separated groups of chips), although caps built into chips would take years.

**Expected behaviours (why).**

- AI labs: AI services keep running; labs still training look for workarounds.
- Chip and cloud firms: Reluctantly: clusters built for training lose rental value.
- A leading state: Cheap, verifiable, and keeps AI services running.
- A trailing state: Uses unmonitored links and other hidden channels.

**Under ideal conditions, how does this contribute to pacing?** The cap directly blocks training spread across many servers, which is how frontier models are built today. It acts on one route, computing power, but by limiting how that power can be combined rather than how much of it exists. Notably, it reveals almost nothing to regulators, who see traffic volumes rather than models, code or data.

The proposals use the cap for the same purpose, namely keeping AI services running while training stops:

- the MIRI agreement lets its treaty body restrict bandwidth between chips;
- AI 2040 surrounds data centres that only run models with a boundary passing about 1 megabyte per second;
- Building the Pause Button caps either bandwidth or the number of chips that can work together;
- the Hardwired Pause runs AI services on small, physically isolated clusters.

Two gaps nonetheless remain:

- chips inside one tightly linked group, or "pod", keep full speed, and a pod can be large: 128 of today's top chips running for a year exceed the MIRI agreement's training limit;
- newer training methods need far less communication – in the 2026 test, one such method cut traffic between servers about a hundredfold.

For this reason, Building the Pause Button recommends using the cap only alongside tracking of total computing power.

The cap is well targeted, sparing most existing AI services, although very large models split across servers, as well as some scientific computing, also need fast links. Additionally, it only reaches sites where it is installed, so that other mechanisms must find undeclared sites.

**Failure scenarios.** The cap can fail in several ways:

- **Training inside a pod.** Without a limit on pod size, training continues inside one tightly linked group of chips.
- **Training that needs less communication.** New methods synchronise rarely and could make a fixed cap obsolete; they also make training easier to spread across many small sites, which are harder to monitor.
- **Hidden links.** Training traffic runs over unmonitored network cards, shared storage or other side channels, or is disguised as loading a model onto chips, which legitimately requires high bandwidth.
- **Faked monitoring.** Software-only versions can be faked by the operator, who controls the reporting software. The 2026 prototype also sampled traffic only every 15 seconds, leaving room for bursts in between.
- **Training elsewhere.** Outputs from capped sites are used as training data at uncapped ones.

Lifting the cap is as easy as reconnecting cables, which also means that training capacity returns at once. A fixed cap must therefore be revised as training methods change.

**Regulatory burden.** Regulators must audit facilities: checking network maps and cabling, approving changes to network layout and procedures for loading models, and inspecting sites at random, including the supply of networking hardware. While the cap itself is cheap to install, checking that every link is covered requires staff who understand data-centre networks. Caps built into chips would add standards and certification.

### Cloud workload metering

**Introduction.** Cloud providers already record how much computing power each customer uses, since they bill for it. Metering turns those records into a check: providers verify who their customers are, add up the computing power each project uses, and report – or halt new allocations – when a project nears a limit. It requires no new technology and exposes relatively little, because providers report numbers they already hold. In fact, the US already uses this channel, with a November 2026 export-control rule expanding the customer checks expected of data centres abroad that offer remote access to advanced chips.

**Expected behaviours (why).**

- AI labs: The burden is light; leading labs move frontier training to their own hardware.
- Chip and cloud firms: If every provider faces the same rules.
- A leading state: Already uses cloud customer checks for export controls.
- A trailing state: Rejects foreign access to its providers' records.

**Under ideal conditions, how does this contribute to pacing?** Metering partly closes one route, computing power, and only for computing power rented through the cloud. With honest providers, identity checks that stop customers from splitting work across accounts, and labels linking all the training runs of one model, a limit on training can be enforced for cloud customers; evading a reporting threshold for the very largest training runs would require spreading the work across more than ten providers.

However, two limits remain:

- leading labs increasingly train on their own or partners' hardware, which falls outside metering unless on-site reporting is added;
- billing records show how much computing power was used but not what for: research classifiers distinguish training from other work with about 95% accuracy, which is too unreliable for enforcement.

The proposals treat metering as an existing, light layer to build on:

- the MIRI agreement builds on monitoring clouds already carry out and keeps foreign remote access to chips under watch;
- AI 2040 relies on reporting and spot checks for sites too small to convert;
- Building the Pause Button links cloud usage logs to verified customer identities, borrowing from banking regulation;
- the Hardwired Pause checks reported use against power-station records.

Within the cloud, coverage is broad, extending to every customer above a threshold, including small and foreign ones. As a result, metering bites hardest on smaller labs and academics who depend on the cloud, rather than on leading labs with their own data centres.

**Failure scenarios.** Metering can fail in several ways:

- **Moving off the cloud.** Leading labs move frontier training to their own data centres, where provider and developer are the same company.
- **Splitting.** Work is split across accounts, shell companies, providers or countries to stay under the limit; identity checks and project labels make this costly, but not impossible.
- **Relabelling.** Training is declared as running models, fine-tuning or another permitted use.
- **Regulatory flight.** Customers move to providers in countries outside the agreement.
- **Distrust between states.** Rival states refuse foreign access to their providers' records. Laws that let governments demand data from domestic firms, such as China's 2017 National Intelligence Law and US surveillance law, give each side reason to distrust the other's reports.
- **A sensitive data store.** Records of who trains what, and when, become a target for espionage.

Thresholds and counting rules are easy to update, and metering can be lifted without leaving anything behind. However, its coverage erodes as frontier training moves off the cloud.

**Regulatory burden.** Regulators set common counting rules and thresholds, receive providers' reports, and audit their records and identity checks. Most of the work therefore falls on providers and reuses billing and customer checks that already exist for export controls, while agreed counting conventions avoid disputes about what counts. Reconciling reports across countries would, however, require an international body, for example one modelled on the Financial Action Task Force against money laundering.

## 6. Appendix

### How we score

We score each verification mechanism on the criteria below, shown on five-point meters (dots for what a mechanism achieves, squares for what it costs). Every score answers the same question: how does the mechanism perform as part of verifying an agreement between states to pace frontier AI development, where each state applies the mechanism on its own territory and the other parties must be able to rely on the result? What a mechanism can establish is not scored: it is recorded as the verification objectives the mechanism establishes or supports.

| Shown as | 1 | 2 | 3 | 4 | 5 |
|----|----|----|----|----|----|
| Spares beneficial work | Hits mainly beneficial work | Hits beneficial work about as much as the activity the rule aims at | Some spillover onto beneficial work | Spillover limited to work that closely resembles the activity the rule aims at | Little spillover |
| Detects violations | Violations mostly undetectable | Detectable only from the violator's own reports, or too late to act on | Detectable for declared or large activity; blind to undeclared activity | Detected with confidence for declared activity, in time to act; some evidence on undeclared activity | Detected quickly and with confidence; enforcement credible or automatic |
| Holds up over time | Breaks when circumstances shift; hard to lift | Works now but rests on a fixed parameter that is already moving (for example a compute threshold), with no way to revise it | Degrades gracefully but needs active revision | Stays useful if the compute needed for a violation falls tenfold, or has a built-in way to be revised; lifting it takes some unwinding | Adapts by design; can be lifted without an overhang |
| Burden on government | Light reporting on records firms already keep | New records or reports from firms, handled by an existing body | A new body plus periodic audits | National bodies plus a shared international function (common standards, exchange of data, occasional joint checks) | A standing international inspectorate or new hardware standards |
| Invasiveness for AI labs | Self-report: the lab declares, and nobody checks on its premises or systems | Records held by another firm, or monitoring from outside the lab | On-site inspection of declared facilities, at intervals | Continuous observation, or mechanisms built into the lab's hardware | As 4, and another party can stop or limit the lab's chips |

**Two rules.** The score for detecting violations is given for the easiest of the mechanism's failure scenarios and not for the typical case, since a mechanism is only as reliable as its easiest way round; the scenario is named with the score. The score for invasiveness moves one level up when what is disclosed is among an AI lab's most sensitive assets in readable form (model weights, code or training data), and one level down when a privacy-preserving technique limits disclosure to the answer on compliance.

**How a score is produced.** The scores are produced by an AI model which follows a written procedure, fixed before any score is given. For each mechanism, a first run of the model copies, word for word, the passages of the mechanism's page and of its sources that bear on each criterion, and a script confirms that every passage appears in its source. Five separate runs then score the mechanism from these passages alone, without seeing each other's answers, the scores of other mechanisms or any earlier score. The score shown is the middle one of the five, and the explanation shown with it is that of the first run which gave that score. Confidence is high when the five runs gave the same score, medium when they were within one level of each other, and low otherwise.

**What has been checked.** In the procedure, one of the authors then checks every score against the passages. The scores shown have not yet had this check. While agreement between runs shows that the model is consistent, it does not show that the model is right, and each score should therefore be read as a model's reading of the sources. The full method, the prompts and the record of every run are in [the method folder of the site's repository](https://github.com/AntiliaV/verifying-pacing-agreements/tree/main/method).

**Expected behaviours.** For four actors (AI labs, chip and cloud firms, a leading state, a trailing state), we state whether we expect them to *cooperate*, *circumvent* (comply on paper while evading in practice) or *undermine* (work to weaken the rule).

**Our classifications.** In the table of the verification mechanisms most core to the proposals, mechanisms are ranked by a weighted count (Core = 1, Partial = 0.5, Option = 0.2), with ties going to the mechanism with more Core entries. The values each proposal is given in the filters, the routes to more capable AI that each mechanism reaches, what each mechanism requires, what each mechanism asks of each party and what each mechanism establishes for each pacing rule are our reading of the proposals and of the sources listed on each mechanism's page.

### Glossary

- **Pacing:** Deliberately slowing parts of frontier AI development – for example through caps or pauses agreed between companies or states – so that safety work can keep up.
- **Compute:** Computing power, i.e. the chips and processing capacity used to train and run AI models. It is the input to AI that is easiest to count and verify.
- **FLOP:** Floating-point operation, one basic arithmetic step by a computer. The total number of FLOP measures how much computation went into training a model.
- **H100-equivalent:** A unit for counting AI chips of different types. One H100-equivalent is the computing power of one Nvidia H100, a widely used AI chip.
- **Frontier:** The most capable AI models at a given time, and the large-scale computing needed to build them.
- **Training:** Building an AI model by running very large computations over data. A training run is one such computation, and training frontier models requires very large numbers of chips.
- **AI chip:** A specialised processor built for AI computations. Advanced AI chips are made by a handful of firms.
- **Lithography machine:** A machine that prints circuit patterns onto chips. Very few firms make the most advanced ones.
- **Cluster:** A group of AI chips connected so that they can work together on one task.
- **Data centre:** A building that houses large numbers of computer chips, with the power and cooling they need.
- **Cloud provider:** A company that rents out computing capacity in its data centres.
- **Model weights:** The numbers that make up a trained AI model. Whoever holds the weights can run the model.
- **Export controls:** Government rules restricting which goods, such as advanced chips, can be sold to which countries.
- **Census:** A one-off count of all the AI chips that already exist.
- **Firmware:** Low-level software built into a hardware device.
- **Tamper-evidence:** Features, such as seals, that show whether a device has been opened or interfered with.
- **Leading and trailing states:** A leading state is ahead in frontier AI, while a trailing state is behind and trying to catch up.
- **Overhang:** Spare capacity to train AI that builds up while a limit is in force, for example chips that keep being made, and that can be used at once when the limit is lifted.
- **Route to capability:** One of the ways AI becomes more capable: more computing power, better algorithms, more training after the main run, or better ways of drawing out what a model can already do.
- **AI safety institute:** A government body that tests AI models, such as the UK AI Security Institute.
- **Bandwidth:** How fast data can move between chips.
- **Pod:** A group of chips linked by very fast connections, inside which training can continue under a bandwidth cap.
- **Network tap:** A device that copies the data passing through a network link so that it can be checked.
- **MIRI agreement:** A proposed international treaty to stop the development of superintelligent AI until it can be done safely. Training above 10²⁴ FLOP is banned, and training above 10²² FLOP requires approval.
- **AI 2040: Plan A:** A proposed US–China deal to pause frontier AI training, verified by tracking chips and by converting data centres to run existing models only.
- **Building the Pause Button:** A proposal to build, in advance, the infrastructure for an enforceable global pause, triggered by a computing-power threshold.
- **Hardwired Pause:** A proposal to make a pause enforceable by the hardware itself: chips able to train frontier models are counted and licensed, and approved models run on chips that cannot train.
- **We Must Pace the Frontier:** Dario Amodei's two 2026 essays on pacing AI development: a three-step plan, then five principles for legislation.
- **Pacing proposal:** A document that sets out how frontier AI development should be paced, such as a draft treaty, a plan, a bill or an essay. A proposal is a bundle of pacing rules.
- **Pacing rule:** One obligation that a pacing proposal imposes, such as a cap on computing power or a test before release. A proposal is a bundle of rules.
- **Verification objective:** One thing that must be established to verify a pacing rule, such as how much computing power each actor holds.
- **Verification mechanism:** A way of checking that a verification objective is being achieved, such as a register of chips, an inspection or a test of a model.
- **Verification package:** A set of verification mechanisms used together to verify one or several pacing rules.

### Sources

- AI Futures Project (2026). [*AI 2040: Plan A*](https://www.ai-2040.com/), with its supplement by Romeo Dean, [*Verification Plan*](https://ai-2040.com/supplements/verification-plan).
- Al Ramiah, A., Koopmanschap, R., Thorsteinson, J., Khan, S., Zhou, J., Noh, S., Meindertsma, J. and Shafiq, F. (2025). [*Toward a Global Regime for Compute Governance: Building the Pause Button*](https://arxiv.org/abs/2506.20530). arXiv:2506.20530. On this site: Building the Pause Button.
- Amodei, D. (2026). [*We Must Pace the Frontier*](https://darioamodei.com/post/we-must-pace-the-frontier) and [*We Must Pace the Frontier, Part 2*](https://darioamodei.com/post/we-must-pace-the-frontier-part-2).
- Ansari, S. (2026). [*Hardware-Level Governance of AI Compute: A Feasibility Taxonomy for Regulatory Compliance and Treaty Verification*](https://arxiv.org/abs/2604.04712). arXiv:2604.04712.
- Baker, M., Kulp, G., Brundage, M., Marks, O. and Heim, L. (2025). [*Verifying International Agreements on AI: Six Layers of Verification for Rules on Large-Scale AI Development and Deployment*](https://arxiv.org/abs/2507.15916). arXiv:2507.15916.
- Bonin, B., Uribe, E., Reinhardt, J. and Hamel, M. (2020). [*Facilitating International Cooperation through a Metrics Framework for Comparative Assessment of Nuclear Arms Control Verification Methods*](https://www.osti.gov/servlets/purl/1798426). Proceedings of the INMM 61st Annual Meeting. Sandia National Laboratories, SAND2020-6216C.
- Douglas, R., Dillon, C., Moore, N., Leech, G., Avin, S. et al. (2026). [*Pacing the Frontier: A Framework & Research Agenda*](https://pacing.tech/).
- Harack, B., Trager, R. F., Reuel, A., Manheim, D., Brundage, M. et al. (2025). [*Verification for International AI Governance*](https://www.oxfordmartin.ox.ac.uk/publications/verification-for-international-ai-governance).
- Hatz, S. and Lundgren, M. (2026). [*The Politics of Verification in Frontier AI Governance*](https://arxiv.org/abs/2612.24531). arXiv:2612.24531.
- Koopmanschap, R. and Barten, O. (2026). [*How to Catch a GPU: A Taxonomy of Verification and Enforcement Mechanisms for International AI Agreements*](https://arxiv.org/abs/2607.22619). arXiv:2607.22619.
- Scher, A., Abecassis, D., Barnett, P. and Abeyta, B. (2025). [*An International Agreement to Prevent the Premature Creation of Artificial Superintelligence*](https://arxiv.org/abs/2511.10783). Machine Intelligence Research Institute. arXiv:2511.10783. On this site: MIRI agreement.
- Working Group on AI Pause Feasibility (2026). [*The Feasibility of a Hardwired Pause of Frontier AI Training*](https://hardwired-pause.ai/). Working paper. On this site: Hardwired Pause.

## Kept for the filters and the builder, not shown on the main page

### Strategic differences between proposals

The proposals share the aim of buying time, and differ in four choices.

### Invasiveness differences between proposals

The proposals were chosen for being the most discussed and the most specific about verification, not for spanning the range of views on pacing. The chart places each on two axes: how far it would slow frontier development, and who it would bind.

### Package builder: how it works, and supporting measures

The package builder combines verification mechanisms into packages and compares them on four dimensions. Assurance is the share of the chosen rules' verification objectives that a package establishes, an objective it only supports counting for half. Intrusiveness is the deepest access any of its mechanisms needs from AI labs. Cost is the heaviest burden any of them places on government. Feasibility is how soon its slowest mechanism is available, and how well each fits the chosen setting. One or several rules are ticked, or the rules of a proposal, and the setting is chosen: one state's law, or an agreement between states. Four weights then say how much each dimension matters. The builder lists every package that no other package beats on all four dimensions and shows the one that scores highest for the chosen weights. For each rule, the package page shows what the package establishes, what it only supports and what stays open. Mechanisms can then be added or removed by hand. It also lists what the package asks of AI labs and of government, and its blind spots: the routes to more capable AI that no mechanism in it reaches, and the actors expected to work around it.

A package does not estimate the combined probability of detecting violations, the total cost of a regime or the likelihood that states would accept it.

Supporting measures in the configuration assessed here:

- **Physical chip inspection is linked to the chip ledger.** The ledger supplies the declared inventory against which inspectors check a facility. Inspections can also use other records or investigate suspected sites, so this is a design choice for the builder rather than a universal prerequisite for inspection.
- **A physical interconnect cap is linked to inspection.** Inspectors check network layouts and physical restrictions. Seals, monitoring or other controls are needed to maintain confidence between visits; a visit alone cannot establish that cables will remain disconnected afterwards.

A package always contains the supporting measures that its mechanisms require; a mechanism is never counted without them.

### Earlier prose of the main page (removed 18 December 2026, kept for the rewrite)

*Introduction, first five paragraphs:*

An agreement to slow frontier AI development faces a practical problem: how can participants gain enough confidence that others are exercising the same restraint? A company that delays training may lose ground to a competitor. A state that accepts limits may fear a rival's undisclosed programme. Verification can reduce these uncertainties, but it also requires access to commercially and strategically sensitive information, infrastructure or decisions.

Pacing means deliberately moderating the development, deployment or spread of AI capabilities. Its purpose may be to give safety research, institutions and public deliberation more time to respond to emerging risks. Agreements can take different forms: a limit on training compute, a temporary pause, or a requirement to demonstrate specified safeguards before developing or releasing a model. Each creates a different verification task.

This note compares verification mechanisms: chip production ledgers, physical chip inspections, independent capability evaluations, interconnect bandwidth caps and cloud workload metering. It examines what each can establish, how that evidence could support pacing, and what compliance would require from governments, AI developers and infrastructure providers. Recent pacing proposals provide reference points for the comparison.

The central finding is that a credible regime would need complementary mechanisms. A ledger records where chips should be; inspections check those declarations; metering and network controls provide evidence about, or place limits on, their use; evaluations test selected model capabilities. None establishes, by itself, that frontier capability development has stopped.

The design challenge is therefore to obtain enough assurance about a specified restriction while limiting unnecessary disclosure, disruption and external control. More access can improve assurance, but it can also make an agreement harder to negotiate and sustain. Better technical design and governance may reduce both problems.

*Explore verification mechanisms, lead paragraph:*

The mechanisms address different parts of the problem: some establish an inventory and check its physical counterpart; others examine capabilities, restrict communication or account for compute use.
