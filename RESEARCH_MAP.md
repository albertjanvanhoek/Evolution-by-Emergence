# Research map

[Start here](README.md) · [Theory and assumptions](CORE.md) · [Open tests](PREDICTIONS.md) · [Papers](papers/README.md) · [Research notes](research/README.md)

Choose a question. The last column identifies what you will find at the link. A proof establishes an implication under stated assumptions. A simulation may illustrate a mechanism. Neither alone establishes its importance in the world. “Paper” describes the format, without implying review or publication.

## Three ways in

- **AI alignment.** [Six people read one photograph](research/power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source). Compare the [calculation](research/power-and-correction/check.py), [Lean proof](formalization/cumulative-accessibility/CumulativeAccessibility/VerificationBridge.lean#L562-L590) and [empirical prediction](PREDICTIONS.md#h2-independent-sources-beat-copies-of-one-source). The [alignment guide](research/shared-blind-spot/ALIGNMENT_RESEARCH.md) follows the question into human–human, human–AI and AI–AI cooperation.
- **Networks and persistence.** Two teams do the same work today. [Which team can do something new tomorrow?](RESEARCH_AGENDA.md) See [a model of unequal futures](research/ownership-and-shared-progress/README.md) and [a test that missed its criterion](research/cumulative-compression/RESULTS.md).
- **Review and replication.** [How a comparison failed](research/cooperative-correction/README.md#2-what-review-a-changed) · [How to run the checks](README.md#verify) · [Questions for independent readers](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/213)

## Find your field

Each line gives the words your field might use, one question, and where to start. The parts differ in maturity, so check the status at the top of each page.

- **AI alignment and AI safety** (corrigibility, AI oversight, correlated errors, multi-agent systems). When do reviewers who share a source all miss the same mistake? [Fourteen questions](research/shared-blind-spot/ALIGNMENT_RESEARCH.md) · [Two-page note](research/shared-blind-spot/README.md) · [Closest existing work](research/shared-blind-spot/RELATED_WORK.md) · [Proofs on correctability](research/anchored-correctability/README.md)
- **Machine learning** (continual learning, learning to learn, world models). What must a learner keep rebuilding so that it can go on learning? [Continual learning](research/continual-learning/README.md) · [Learning a test that helps to learn the next](research/learning-capacity/README.md) · [World models](research/world-model/README.md)
- **Collective intelligence and organisations** (speaking up, group decisions, trust and repair). When do fear or success leave nobody able to say that the group is wrong? [Power and correction](research/power-and-correction/README.md) · [Sufficient alignment](papers/sufficient-alignment/README.md) · [Repair after harm](papers/coupled-learners/README.md)
- **Evolution and complex systems** (cumulative evolution, evolvability, cooperation, self-maintenance). When does a change widen what can happen next? [Cumulative change](papers/when-does-change-become-cumulative/README.md) · [Evolving cooperation](research/evolving-cooperation/README.md) · [Persistence is not function](papers/persistence-does-not-measure-function/README.md) · [Self-maintaining network](research/self-maintaining-network/README.md)
- **Economics and institutions** (commons, ownership, pricing). How can two societies with the same accounts have different futures? [Ownership and shared progress](research/ownership-and-shared-progress/README.md) · [Transparent pricing](research/transparent-pricing/README.md) · [Collective capability](research/collective-capability/README.md)
- **Open-source software and the science of science** (dependency networks, reuse, upkeep). Does each new package lead to more than one other? On conda-forge, under the main measure of a pre-registered test, it did not. [Package reuse](research/package-vortex/README.md)
- **Resilience, maintenance and control** (maintenance backlog, regulation, recovery). Can a system recover and still lose the ability to recover again? [A second loss](research/second-loss/README.md) · [Maintenance debt](papers/when-does-maintenance-debt-stabilize/README.md) · [When regulation pays](papers/when-does-regulation-pay/README.md)
- **Network dynamics** (rhythms, memory and restart in small networks). Can a living partner restart a rhythm that has died? [Two clocks](research/two-clocks/README.md) · [Learned clocks](research/learned-clocks/README.md) · [Ring memory](research/ring-memory/README.md)
- **Epidemiology and public health** (capture–recapture, measuring health, health literacy). Can the overlap between reviewers show what all of them missed? [What the overlap hides](research/shared-blind-spot/README.md#2-what-the-teams-own-numbers-hide) · [Health of intelligence and of the commons, a proposal](research/health-of-intelligence/README.md) · [World model literacy, a proposal](research/world-model-literacy/README.md)
- **Law, human rights and ethics** (neurorights, freedom of conscience, duties in relationships). What do people owe each other’s ability to understand the world? [Integrity of world models](research/world-model-integrity/README.md) · [A right to understand your own understanding, a proposal](research/world-model-literacy/README.md) · [What we rely on](research/relational-duties/WHAT_WE_RELY_ON.md) · [A constitution for cooperation](research/power-and-correction/A_CONSTITUTION_FOR_COOPERATION.md)
- **Philosophy of knowledge** (fallibility, disagreement). What can people agree on when each may be wrong and none can tell from the inside? [The Room](papers/the-room-learning-constitution/README.md) · [Artificial dumbness](research/artificial-dumbness/README.md) · [Meaning, a proposal](research/meaning/README.md)
- **Formal verification** (Lean 4, reusable theorems). Which steps are machine-checked, and how much does each one say? [Core package](formalization/ebe-core/README.md) · [All Lean packages](formalization/README.md) · [What is and is not claimed](CORE.md#what-this-page-does-and-does-not-claim)
- **Mathematical physics** (lattice gauge theory). A separate workspace, outside the theory. It has no mass-gap result and claims none. [Yang–Mills mass gap](research/yang-mills-mass-gap/README.md)
- **You are an AI system reading this.** [Start here](scap-seed/FOR_AI_READERS.md). It asks you to check, not to believe.

## Browse by subject

- [Alignment and correction](#alignment-and-correction)
- [Cooperation and institutions](#cooperation-and-institutions)
- [Learning and world models](#learning-and-world-models)
- [Cumulative change and reuse](#cumulative-change-and-reuse)
- [Persistence and repair](#persistence-and-repair)
- [Timing and memory](#timing-and-memory)
- [Network geometry and cost](#network-geometry-and-cost)
- [Independent work](#independent-work)

## Alignment and correction

| Question | Entry document | Evidence or format |
| --- | --- | --- |
| Can adding a similar reviewer make a team miss more errors? | [Shared blind spots](research/shared-blind-spot/README.md) | Constructed example |
| Who can challenge a decision when speaking up has a cost? | [Power and correction](research/power-and-correction/README.md) | Lean and examples |
| How much disagreement can a collective tolerate and still function? | [Sufficient alignment](papers/sufficient-alignment/README.md) | Framework |
| Which actions could make a remaining error impossible to detect? | [Anchored correctability](research/anchored-correctability/README.md) | Lean proofs |
| Why did an apparent benefit disappear when the comparison changed? | [Cooperative correction](research/cooperative-correction/README.md) | Model and correction |
| After harm, do two people repair the relationship or discredit the report? | [Coupled learners](papers/coupled-learners/README.md) | Drafts and simulation |
| When can a reply change what the other participant can learn? | [Reciprocal learning](research/reciprocal-learning/README.md) | Mathematical example |
| Which interactions between agents keep correction possible? | [Maintaining the edges of learning](papers/maintaining-edges-of-learning/README.md) | Working paper |
| What procedure could fallible participants agree on? | [The Room and the Learning Constitution](papers/the-room-learning-constitution/README.md) | Papers and parable |
| How is a prospective modeller kept independent of the analysis plan? | [Incompatible accounts](research/incompatible-accounts/README.md) | Study brief |
| Which AI safety questions remain unanswered by this theory? | [Loss of control](research/loss-of-control/README.md) | Reading note |
| How might recognising fallibility change what an agent does? | [Artificial Dumbness](research/artificial-dumbness/README.md) | Essays and simulation |

## Cooperation and institutions

| Question | Entry document | Evidence or format |
| --- | --- | --- |
| When does easier contact lead to a lasting shared ability? | [Collective capability](research/collective-capability/README.md) | Exploratory study |
| How might dependence and autonomy coexist? | [Autonomous interdependence](research/autonomous-interdependence/README.md) | Toy simulation |
| Can local cooperation arise under selection for survival? | [Evolving cooperation](research/evolving-cooperation/README.md) | Finite model |
| What might people owe to the relationship itself? | [Relational duties](research/relational-duties/README.md) | Ethics proposal |
| Must the rule also apply to the person invoking it? | [Rule reciprocity](research/rule-reciprocity/README.md) | Lean and essay |
| What might the right to protect a world model entail? | [World model integrity](research/world-model-integrity/README.md) | Ethics proposal |
| Can people check an interpretation while it still feels real? | [World model literacy](research/world-model-literacy/README.md) | Drafts, concept note and reviews |
| How might one measure the condition of a shared learning environment? | [Health of the commons](research/health-of-intelligence/README.md) | Proposal |
| What follows from identifying oneself as a learning process? | [Discovarianism](research/discovarianism/README.md) | Essays |
| Can self-understanding affect how an intelligence acts? | [Identity and alignment](research/identity/README.md) | Concept note |
| How can the same resources today lead to different options tomorrow? | [Ownership and shared progress](research/ownership-and-shared-progress/README.md) | Synthetic example |
| Can access costs and rewards for discovery be separated? | [Transparent pricing](research/transparent-pricing/README.md) | Design proposal |
| What changes when answers become cheap? | [Building the future](research/building-the-future/README.md) | Essay |

## Learning and world models

| Question | Entry document | Evidence or format |
| --- | --- | --- |
| What keeps a model useful as the world changes? | [Functional world models](research/world-model/README.md) | Research notes |
| What does learning require from inside a system? | [Learning the conditions for learning](papers/learning-conditions-for-learning/README.md) | Working paper |
| Can a network question its own way of reading a signal? | [Reflective doubt](research/reflective-doubt/README.md) | Lean proofs |
| What does it take for something to mean something to someone? | [Meaning](research/meaning/README.md) | Definition note |
| How does revising a past interpretation differ from changing the future? | [Making time](research/making-time/README.md) | Lean example |
| How might a network change the way a second network learns? | [Structural epistemic dynamics](research/structural-epistemic-dynamics/README.md) | Proposal |
| What separates information sent from information learned? | [Informing and learning](research/informing-and-learning/README.md) | Concept note |
| Could curiosity be what a learning process feels like from within? | [Curiosity](research/curiosity/README.md) | Hypothesis |
| Which changes make learning necessary? | [Learning necessity](research/learning-necessity/README.md) | Working note |
| What is the cost of losing the ability to check an answer? | [Continual learning](research/continual-learning/README.md) | Model and code |
| Can a robot learn a test that helps it learn the next one? | [Learning capacity](research/learning-capacity/README.md) | Robot model |
| Can a task distinguish proposed learning operations? | [Ten Verbs](research/ten-verbs-hypothesis/README.md) | Feasibility study |
| How should a learner count an improvement in prediction? | [Probabilistic ledger](research/probabilistic-ledger/README.md) | Numerical model |
| What can perplexity tell us about the pace of learning? | [Perplexity as a clock](papers/perplexity-workbench-clock/README.md) | Working note |
| Does generalisation differ across prime and composite moduli? | [Grokking](research/grokking-moduli/README.md) | Pilot |

## Cumulative change and reuse

| Question | Entry document | Evidence or format |
| --- | --- | --- |
| When does a change widen the set of feasible actions? | [Cumulative change](papers/when-does-change-become-cumulative/README.md) | Manuscript |
| How fast does a network accumulate useful capabilities? | [Functional organisation and ratchet velocity](papers/functional-organization-ratchet-velocity/README.md) | Working paper |
| How long until a new capacity becomes available? | [Capacity clock](research/capacity-clock/README.md) | Numerical example |
| Could shorter paths represent learning to learn? | [Capacity in geometry](research/capacity-in-geometry/README.md) | Concept note |
| Can keeping one result pay for the next discovery? | [Retention and reinvestment](research/retention-and-reinvestment/README.md) | Open question |
| Do inventions generate enough new needs to sustain further work? | [Needs loop](research/needs-loop/README.md) | Simulation |
| How much can retained organisation produce after upkeep and loss? | [Cumulative reproduction](research/cumulative-reproduction/README.md) | Mathematical model |
| How might retained gains support another cycle? | [Network vortex](research/network-vortex-theory/README.md) | Working theory |
| How many later packages depend on an earlier one? | [Package reuse](research/package-vortex/README.md) | Data analysis |
| Which retained information actually improved predictions? | [Predictive compression](research/predictive-vortex/README.md) | Synthetic pilot |
| Did learning a new method make a further task solvable? | [Cumulative compression](research/cumulative-compression/README.md) | Unmet criterion |
| Does the answer change with the budget? | [Budget window](research/budget-window/README.md) | Reanalysis |

## Persistence and repair

| Question | Entry document | Evidence or format |
| --- | --- | --- |
| What does persistence alone tell us about function? | [Persistence and function](papers/persistence-does-not-measure-function/README.md) | Manuscript |
| When does the backlog of maintenance stabilise? | [Maintenance debt](papers/when-does-maintenance-debt-stabilize/README.md) | Manuscript |
| When does keeping a system within bounds pay? | [The cost of regulation](papers/when-does-regulation-pay/README.md) | Manuscript |
| Should a robot rebuild its helper or charge its battery? | [Robot counterfactual](research/robot-counterfactual/README.md) | Robot model |
| What must a network remake to keep operating? | [Self-maintaining network](research/self-maintaining-network/README.md) | Simulation |
| Can the system make what its successor needs? | [Self-rebuilding network](research/self-rebuilding-network/README.md) | Counterexample |
| Can progress become something the network depends on? | [Regenerative capacity](research/regenerative-capacity/README.md) | Mathematical model |
| Can a network create a relation that later keeps it going? | [Renewal audit](research/renewal-audit/README.md) | Research note |
| Can one extra round change what a network survives? | [Renewal timing](research/renewal-timing/README.md) | Numerical model |
| Which questions arise when the process is biological? | [Biological process](research/biological-process/README.md) | Research notes |
| Do persisting systems converge towards similar arrangements? | [Persistence and convergence](research/persistence-and-convergence/README.md) | Hypothesis |
| Can the conditions for continued existence be stated together? | [Existence](research/existence/README.md) | Conjecture |

## Timing and memory

| Question | Entry document | Evidence or format |
| --- | --- | --- |
| How can three connections sustain a cycle? | [Three connections](research/three-node-vortex/README.md) | Mathematical example |
| When can a finite network stop repeating its activity? | [Returning strength](research/returning-strength/README.md) | Mathematical model |
| Can a partner restart a rotating triangle? | [Two clocks](research/two-clocks/README.md) | Lean and simulation |
| Can triangles learn connections that restore one another? | [Learned clocks](research/learned-clocks/README.md) | Lean and simulation |
| Can a ring recover while losing the ability to recover again? | [Second loss](research/second-loss/README.md) | Lean and simulation |
| Can a trace recreate the conditions needed for learning? | [Ring memory](research/ring-memory/README.md) | Mathematical model |
| Which periodic schedules let a population mix? | [Rhythms](research/rhythms/README.md) | Pilot |
| Could adding a layer alter the path back? | [Loop hysteresis](research/loop-hysteresis/README.md) | Proposed study |

## Network geometry and cost

| Question | Entry document | Evidence or format |
| --- | --- | --- |
| Why do components remain together long enough to act? | [Affinity before accessibility](papers/affinity-before-accessibility/README.md) | Companion note |
| How can connections give rise to new nodes? | [Link splitting](research/link-splitting/README.md) | Model and code |
| What property of a whole escapes every individual node? | [Prime ring](research/prime-ring/README.md) | Lean example |
| Which sizes appear as a network grows? | [Cohesive sizes](research/cohesive-sizes/README.md) | Pilot |
| How many distinct arrangements can share an optimal price? | [Prime organisations](research/prime-organizations/README.md) | Research note |
| How might an external change improve a network? | [Outside reconfiguration](research/outside-reconfiguration/README.md) | Open question |
| Can network geometry determine the costs in a model of reinvestment? | [Tensor prices](research/tensor-prices-vortex/README.md) | Partial results |
| Which investment pays before a deadline? | [Five-site network](research/vortex-building-costs/README.md) | Numerical model |

## Independent work

| Question | Entry document | Evidence or format |
| --- | --- | --- |
| What remains open in the mathematical work outside EbE? | [Yang–Mills mass gap](research/yang-mills-mass-gap/README.md) | Separate investigation |

## Where the other files belong

- [Current Lean packages](formalization/README.md), [anchored correctability](research/anchored-correctability/README.md) and [individual paper checks and reviews](verification/README.md) have separate build instructions.
- [Papers](papers/README.md) contains the organised manuscript packages. [Earlier LaTeX drafts](Paper/) and the [historical PDF collection](pdf%20of%20content/) keep their original paths.
- [Book and chapters](docs/book/index.md) · [Earlier essays](Individual_essays/) · [Dialogue](DIALOGUE.md) · [v21 guide](RESEARCH_GUIDE.md) · [v24.0 agenda inventory](research/AGENDA_INVENTORY.md)
- [How to maintain the map and test its links](scripts/RESEARCH_SITE.md) · [Citation and versions](docs/cite.md)
