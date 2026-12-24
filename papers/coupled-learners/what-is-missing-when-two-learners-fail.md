# What is missing when two learners fail: deriving corrective behaviour from coupled dynamics

Draft manuscript, part 1 of 2 · 24 December 2026, corrected after an outside review the same day · \[AUTHOR: names, affiliations, contributions\]

## Abstract

Two learners who depend on each other can become trapped in escalation, although neither intends it. We start from such a pair and include no corrective or moral rule. Small errors occur, unrepaired harm accumulates, and each learner forms an account of the other that licenses further harm. The pair fails. We then ask what behaviour is absent.

Two behaviours follow from the dynamics. If harm persists until it is removed, any lasting pair must contain behaviour that removes it. If accounts sustain themselves strongly enough, behaviour that corrects them is also required. How soon that happens depends strongly on whether repaired harm still feeds the account, which we compare in three versions. For our linear model we derive exactly how much of each behaviour is enough. Each person has a floor that the other cannot supply. When failing pairs can separate, both behaviours rise from low levels in simulated populations; when the same number of pairs is replaced at random, they do not.

We propose that these derived behaviours are part of what is usually called ethics. On this reading, ethical behaviour is ordinary behaviour with a function, which can be absent, too weak or lost. The results are mathematical and do not establish that real relationships follow these rules.

## Introduction

A person hurts another and is told so. The report is unpleasant. One response is to repair the harm. Another is to revise the picture of the person who reported it: they are oversensitive, hostile, dangerous. The second response also ends the discomfort, but it leaves the harm in place and makes the next harmful act easier to justify.

This paper treats that sequence as ordinary behaviour of a learning system. We do not begin by asking what people ought to do. We describe two coupled learners, let the pair fail, and ask what behaviour would have to be present for it not to fail. Only at the end do we ask what that behaviour is usually called.

The question arose from an observation in practice. That observation shows that the pattern is worth modelling. It does not show how common it is or what causes it.

A second paper asks how learners can restore the missing behaviour by talking about it, and what keeps them aligned in a changing world ([*Alignment lies in the bounds*](alignment-lies-in-the-bounds.md)).

### What is known

**Justification can enable the next act, but the evidence is modest.** [Mulder and van Dijk 2020](https://doi.org/10.3389/fpsyg.2019.02912) asked participants to argue for or against an earlier questionable act. Arguing for it favoured further unethical choices among people low in moral identity. Two of the three studies used hypothetical scenarios, and several key effects were marginal.

**People overestimate how negatively others see them.** Across seven experiments and a survey, participants overestimated the other group’s negativity in competitive settings, and correcting the error reduced hostile attributions ([Lees and Cikara 2020](https://doi.org/10.1038/s41562-019-0766-4), not read in full). That work concerns groups. We use the same idea for pairs.

**Coupled escalation has a long mathematical history.** Richardson’s arms race model combines a reaction to the other side, fatigue and grievance. A review by [Smith 2020](https://doi.org/10.1007/978-3-030-31589-4_3) notes that very different models can predict the same escalation. Difference equations have also been applied to couples ([Cook et al. 1995](https://doi.org/10.1037/0893-3200.9.2.110), not read in full).

**Apology and exit can sustain cooperation.** In repeated games with errors, costly apology and forgiveness support cooperation when the apology costs more than cooperating would have, but less than the compensation due ([Martinez-Vaquero et al. 2015](https://doi.org/10.1038/srep10639)). Guilty apology evolves more easily in long interactions and when it is hard to fake ([Rosenstock and O’Connor 2018](https://doi.org/10.3389/frobt.2018.00009)). The option to leave can support cooperation by itself if individuals live long enough ([Izquierdo et al. 2014](https://doi.org/10.1016/j.jedc.2014.06.007)). Averaged over one chosen parameter range, it raised cooperation by 42% ([Graser et al. 2025](https://doi.org/10.1371/journal.pcbi.1012810)).

### How the problem divides

Each part of the problem belongs to an existing field. The table shows where, and what this paper adds.

| Part of the problem | Where it is studied | What we add |
| --- | --- | --- |
| A justification makes the next act easier | Moral psychology | The justification as a stock that grows and carries over |
| Expecting the other to be angry | Meta-perception | A source of escalation that needs no act by the other |
| Two sides driving each other up | Models of arms races and couples | A personal floor that the other cannot supply |
| How much correction is enough | Threshold theory in epidemiology | A critical level for behaviour, of the form 1 − 1/λ |
| The effect of being able to leave | Evolution of cooperation | Exit as what maintains costly acknowledgement and revision |
| Why we call it ethical | Morality as cooperation | A derivation from the failure, before the name is given |

### What is missing

The apology models we read treat errors as random and do not represent an accumulating backlog or a story about the other person. A companion manuscript, [*When an explanation enables the next act*](when-an-explanation-enables-the-next-act.pdf), does represent both. It analyses mainly one acting person, and also couples two people who follow identical rules with identical parameters. There, reciprocal influence can destabilise a pair in which each person alone would settle. It also shows that fewer opportunities to act lower the repair required, and that repairing acts and retracting the account must be measured separately.

Those models begin with corrective behaviour as an ingredient. We begin without it and derive it from the way the pair fails. We then let the two people differ, to see what one can achieve if the other does not change, and ask whether the missing behaviour can emerge without being prescribed.

## Two learners without corrective behaviour

People 1 and 2 follow the same rules. Either can harm, and either can be harmed. Each person *i* carries two stocks:

- **P**, the backlog: harm done by *i* that has not been repaired.
- **V**, the account: the part of *i*’s adverse story about the other that independent evidence does not support.

The definition of V matters. A justified warning about real danger does not belong in V and need not be revised. Without this restriction, the model would treat well-founded fear as a defect.

Each step has three parts. First, person *i* adds a small unintended incident *b* and an act licensed by the account:

```math
X_i = P_i + b + k V_i
```

Nothing removes harm, so all of it stays in the backlog:

```math
P_i' = X_i
```

Finally the account is renewed from what remains of it, from one’s own backlog, and from the other’s licensed act:

```math
V_i' = u V_i + (1+q)\, X_i + h k V_j
```

| Symbol | What it does | Illustrative value |
| --- | --- | --- |
| k | **Licenses**: how strongly the account permits a harmful act | 0.3 |
| u | **Retains**: how much of the old account carries over | 0.5 |
| q | **Anticipates**: extra account from expecting the other to be angry about X | 0.2 |
| h | **Reacts**: how strongly the other’s licensed act feeds one’s own account | 0.3 |
| b | **Slips**: small incidents that always occur | 0.05 |
| K | **Breaks**: burden at which the relationship ends | 20 |

The term *q* represents a world model of the other’s world model. Person 1 need not believe they did wrong. It is enough to expect that person 2 believes so, and is therefore angry. This term grows with person 1’s own backlog and requires no action by person 2.

We call P + V a person’s burden. The relationship breaks when either burden exceeds K. K is finite because an account has content. “The other is difficult” is compatible with staying. “The other is a danger” eventually is not.

Three assumptions carry the results. Unrepaired harm persists. A heavier account permits heavier acts. Tolerance is finite. All values in the table are chosen for illustration and none is measured.

**The pair fails.** With these values the stocks grow by a factor of 1.576 per step and the relationship breaks at step 11. No one intended this, and no single rule is unusual. The failure is a property of the coupled system.

## What behaviour is absent?

### The harm budget

Let I be the harm that enters person *i*’s backlog in a step, and R the harm that leaves it. For any model in which harm persists until it is removed,

```math
P(t+1) = P(t) + I(t) - R(t)
```

Averaged over T steps, this gives

```math
\frac{1}{T}\sum_t R(t) = \frac{1}{T}\sum_t I(t) - \frac{P(T)-P(0)}{T}
```

If the pair stays together with a bounded backlog, the last term vanishes as T grows. Average removal must then equal average inflow, which is at least *b*.

**A lasting pair must therefore contain behaviour that removes harm.** The statement is close to bookkeeping; its content lies in the assumption that harm does not fade by itself. It does not depend on our equations for licensing, anticipation or reaction. It follows from two facts: errors occur, and harm does not vanish by itself. Doing nothing is not neutral.

### The account budget

Suppose all harm is repaired immediately but no one corrects their account. In a pair with equal values, the account then grows per step by the factor

```math
g = u + (1+q)k + hk
```

If g ≥ 1, the account grows without bound even though every harm is repaired. **Behaviour that corrects the account is then also required.** If g < 1, enough repair can suffice by itself. With k = 0.3, g is 0.95. With k = 0.5, it is 1.25.

This result depends on a modelling choice. In our equations an act feeds the account in full, even if its consequences are then repaired. The next section but one compares alternatives.

### The two missing behaviours

We can now add what the failure showed to be absent. Let α be the share of outstanding harm removed per step, and ρ the share of the unsupported account corrected per step:

```math
P_i' = (1-\alpha_i)\, X_i
```

```math
V_i' = (1-\rho_i)\,\bigl[\,u V_i + (1+q)\, X_i + h k V_j\,\bigr]
```

We call them **acknowledgement** and **revision**. At this point they are only names for two outflows. Setting both to zero returns the failing pair.

### Does repaired harm still feed the account?

Our equation for V uses X, the harm outstanding *before* repair. A person who repairs everything can therefore still build an account, for example because they expect the other to remain angry. That is a hypothesis, and it is not the only reasonable one. Write f(α) for how strongly one unit of X feeds the account when a share α is repaired:

| What feeds the account | f(α) | Extra licensed act after one unit of harm, fully repaired | Licensing gain from which full repair without revision fails | Critical common level at k = 0.3 |
| --- | --- | --- | --- | --- |
| The whole act (used in this paper) | 1 + q | 0.36 | 0.33 | 0.365 |
| Only what remains unrepaired | (1 + q)(1 − α) | 0 | 1.67 | 0.300 |
| What remains, plus the expected anger | (1 − α) + q | 0.06 | 1.00 | 0.310 |

The licensed act in the third column assumes no revision and k = 0.3. In all three versions acknowledgement stays necessary and each person keeps a floor of their own. **How soon revision becomes necessary as well differs by a factor of five.** The claim that a pair needs both behaviours is therefore much weaker if repaired harm stops feeding the account.

The third version may be the most natural reading of the mechanism: guilt about what is still open, plus the expectation that the other is angry. It also makes *q* testable, because it predicts that the account still grows a little after complete repair. The results below use the first version. They have not been recomputed for the other two.

### Who must supply them?

The harm budget says that harm must leave, not who removes it. In principle the other person could cancel it, for instance by forgiving. At k = 0.3, complete cancellation by person 2 keeps the pair bounded even if person 1 does nothing. At k = 0.5 it does not, because person 1’s account continues to feed itself. In what follows, α is each person’s removal of the harm they caused. This choice matters: it avoids treating unlimited forgiveness by the harmed person as a solution.

### Diagnosing an absence

Because each behaviour is an outflow, its absence can be read from a budget. Compare what enters each stock with what leaves it.

| Absent in person 1 | Backlog at step 20 | Account at step 20 | Pattern |
| --- | --- | --- | --- |
| Nothing | 0.03 | 0.05 | Both remain low |
| Acknowledgement | 1.90 | 0.24 | The backlog leads, and rises slowly at first |
| Revision | 0.38 | 8.09 | The account leads, although most harm is repaired |
| Both | 9,131 | 15,133 | Both grow explosively |

![Two panels showing person 1's backlog and account over time when a behaviour is present or absent](figures/missing-1-diagnosis.png)

Figure 1. Each absent behaviour leaves a different trace. (a) Person 1’s backlog and (b) person 1’s account, on logarithmic scales, with k = 0.5. When one behaviour is absent the other is at 0.9; person 2 has both at 0.7. Paths are deterministic.

The values use k = 0.5. The shape of a rising curve suggests what is absent, but it does not prove it, since each stock eventually pulls the other upwards. The ratio of outflow to inflow is the more reliable measure.

This is a diagnosis of a pattern, not of a person. A behaviour can be absent because it was never learned, because it became too costly, or because the account made it seem unnecessary.

## How much is enough?

The four stocks follow a linear system x’ = Ax + c. All entries of A are nonnegative, so its largest eigenvalue λ is real and is the long-run growth factor per step. The pair settles if λ < 1 and escalates if λ > 1. We write m = 1 + q and β = 1 − ρ throughout.

### Result 1: the exact boundary

Define each person’s margin as

```math
d_i = \alpha_i - (1-\rho_i)\,(m k + \alpha_i u)
```

The pair is stable if and only if all three conditions hold:

```math
d_1 > 0, \qquad d_2 > 0, \qquad d_1 d_2 > \alpha_1 \alpha_2 (1-\rho_1)(1-\rho_2)\, h^2 k^2
```

**In words.** Each person needs a positive margin of their own. After that, the two margins multiplied must outweigh the coupling between the two accounts. One person’s surplus can compensate for the other’s thin margin, but never for a margin that is zero or negative.

**Proof.** For a nonnegative matrix A, λ < 1 exactly when all leading principal minors of I − A are positive ([Berman and Plemmons 1994](https://doi.org/10.1137/1.9781611971262), not read in full). Order the stocks as P₁, V₁, P₂, V₂. The diagonal block of I − A for person *i* is

```math
D_i=\begin{pmatrix} \alpha_i & -(1-\alpha_i)k \\ -\beta_i m & 1-\beta_i(u+mk)\end{pmatrix}, \qquad \det D_i = \alpha_i-\beta_i(mk+\alpha_i u)=d_i
```

The only entries linking the two people are −β₁hk and −β₂hk, between V₁ and V₂. The four minors are therefore α₁, d₁, α₂d₁, and d₁d₂ − α₁α₂β₁β₂h²k². If d₁ > 0 then α₁ > 0, because k > 0 and m > 0. If the last minor is positive and d₁ > 0, then d₂ > 0. The stated conditions and the positive minors are thus equivalent. ∎

**Equal levels.** If both people have the same α and ρ, the conditions reduce to one:

```math
\alpha > (1-\rho)\,\bigl[\,m k + \alpha\,(u + h k)\,\bigr]
```

The two levels are partial substitutes. More revision lowers the acknowledgement required, and the reverse.

| Acknowledgement α | Critical revision ρ, rounded, k = 0.3 | Critical revision ρ, rounded, k = 0.03 |
| --- | --- | --- |
| 0.05 | 0.87 | 0.19 |
| 0.10 | 0.76 | 0 |
| 0.20 | 0.58 | 0 |
| 0.50 | 0.24 | 0 |
| 0.80 | 0.04 | 0 |

**One common level.** If all four levels equal *e*, then A is (1 − *e*) times the matrix with no acknowledgement or revision. With growth factor λ₀ for that matrix, the critical level is

```math
e^{*} = 1 - \frac{1}{\lambda_0}
```

This is the form of the classical critical vaccination coverage, 1 − 1/R₀ ([Fine 1993](https://doi.org/10.1093/oxfordjournals.epirev.a036121), not read in full). In both cases, each unit of a self-reproducing process must on average produce fewer than one successor. With the illustrative values, λ₀ = 1.576 and *e*\* = 0.365.

### Result 2: no one can meet the other’s floor

The condition d₁ > 0 contains only person 1’s own levels. Rearranged, it is a personal floor:

```math
\rho_1 > 1 - \frac{\alpha_1}{m k + \alpha_1 u}
```

At α = ρ and k = 0.3 the floor is 0.348. Below it, the pair escalates even if person 2 acknowledges and revises everything.

**Corrective capacity.** We define person 2’s corrective capacity as the largest reduction in λ that person 2 can achieve by any choice of their own levels. If neither contributes, λ is 1.576. If person 2 contributes fully, λ is 1.534. Person 2’s corrective capacity is therefore 0.042, far less than the 0.576 needed. In this model, person 2 cannot change person 1’s levels directly. Where that is possible, corrective capacity would be larger.

**One person’s change can be enough, but only close to the boundary.** If person 1 stays at 0.36, above their own floor of 0.348 but below the common level of 0.365, the pair escalates when person 2 is also at 0.36 and settles when person 2 moves to 0.50.

![Two panels showing where a pair is stable, by levels of acknowledgement and revision and by the levels of each person](figures/missing-2-boundary.png)

Figure 2. A pair is stable only when both people exceed their own floor. (a) Boundary when both people have the same α and ρ, for three licensing gains; shading marks the stable region at k = 0.3. (b) Boundary when each person has one common level for α and ρ. A full contribution by person 2 does not compensate for person 1 at 0.3. Other values: u = 0.5, q = 0.2, h = 0.3.

### Result 3: without acknowledgement there is no equilibrium

If α₁ = 0, person 1’s backlog never decreases and grows by at least *b* at every step:

```math
P_1(t) \ge t\,b
```

This holds whatever person 2 does, however much person 1 revises, and whatever form the licensing of acts takes. In particular, it also holds if acts have a maximum size. It needs only two assumptions: unrepaired harm persists, and incidents occur. Acknowledgement is therefore necessary. Revision determines how much of it is enough.

### Result 4: below the boundary, the relationship destroys its own condition

Suppose α and ρ are below one for both people. If λ ≥ 1, no finite equilibrium exists. A finite equilibrium would satisfy x = Ax + c with c > 0. Multiplying by the positive left eigenvector y gives (1 − λ) y·x = y·c > 0, which requires λ < 1. Starting from zero, the stocks never decrease, so they grow without bound and the burden passes every finite K.

The process therefore undermines what sustains it. It requires two people who remain coupled, and it produces an account under which they cannot remain coupled.

## Simulations

### Escalation, compensation and late reversal

| Levels (α = ρ) | Growth factor | Outcome at K = 20 |
| --- | --- | --- |
| Neither contributes | 1.576 | Breaks at step 11 |
| Person 2 only, fully | 1.534 | Breaks at step 11 |
| Both 0.3 | 1.103 | Breaks at step 34 |
| 0.3 and 0.5 | 1.076 | Breaks at step 40 |
| 0.35 and 0.6 | 0.999 | Breaks at step 297 |
| Both 0.5 | 0.788 | Persists, burden 0.28 |

The fifth row adds a condition. The pair is mathematically stable, but its equilibrium burden (67.6, if it could continue past the break) lies above the breaking point. Persistence requires levels that are far enough above the boundary, not merely above it.

Reversal is possible late. If both people move from 0 to 0.5 at step 8, three steps before the break, the burden returns to the same low equilibrium.

### Why people stay until it is late

Escalation needs two people who stay together, and its own shape helps to keep them there. Growth by a constant factor looks small for a long time. Without contributions, the burden develops as follows:

| Step | Burden | Share of the breaking point |
| --- | --- | --- |
| 3 | 0.6 | 3% |
| 5 | 1.8 | 9% |
| 6 | 3.0 | 15% |
| 8 | 7.7 | 38% |
| 11 | 30.7 | Beyond it |

Halfway to the break, the burden is about one seventh of what the relationship can bear. Leaving then seems out of proportion, and staying is a reasonable judgement on the evidence available. The same growth factor later produces rapid change. Shared responsibilities can add to this, as can the belief that a pattern that is visible can also be repaired.

This suggests monitoring the growth of the burden rather than its size. The size becomes alarming only when little time remains.

### After the relationship breaks

Separation does not always end the coupling. People may share children, work or property. We represent this as a lower licensing gain *k* and keep both stocks as they were.

| Licensing gain k | Growth factor, no contribution | Doubling time | Critical common level |
| --- | --- | --- | --- |
| 0.30 (together) | 1.576 | 1.5 steps | 0.37 |
| 0.10 | 1.213 | 3.6 steps | 0.18 |
| 0.03 | 1.069 | 10.4 steps | 0.06 |
| 0.01 | 1.024 | 29.7 steps | 0.02 |

As in the companion manuscript, distance lowers the level that is needed but does not replace it. A common level of 0.1 fails when k = 0.3. After a break with k = 0.03, the same level reduces the burden from 30.7 to 10.0 in 40 steps. With no contribution it rises to 515. The same two people, unchanged, can therefore fail as partners and settle as separated parents.

![Two panels showing burden over time, before and after a relationship breaks](figures/missing-3-trajectories.png)

Figure 3. One person’s effort barely delays the break, while a shared change reverses it. (a) Larger personal burden over time on a logarithmic scale; paths stop when the relationship breaks. (b) Burden after the break, starting from the same state, for the original and a reduced licensing gain. Levels are α = ρ for both people. Paths are deterministic.

This assumes that separation lowers *k*. It may not. In a case-control study of 220 women killed by partners and 343 abused controls, separation after living together was associated with higher risk. The adjusted odds ratio was 3.10 (95% CI 1.20 to 8.05) when the abuser was not highly controlling, and 8.98 (3.25 to 24.83) when he was ([Campbell et al. 2003](https://doi.org/10.2105/ajph.93.7.1089)). Our model does not represent violence of this kind and gives no guidance on it.

### Can the missing behaviours emerge without being prescribed?

We simulated 500 pairs for 6,000 steps, in ten runs per rule. Everyone starts near 0.05 for both levels. Holding a level has a cost, represented as a decline of 0.0005 per step. When a pair breaks, both people form new pairs and take over someone else’s levels with small variation.

| Rule | Mean α (range over runs) | Mean ρ (range over runs) | Pairs in the stable region |
| --- | --- | --- | --- |
| Exit possible, copy someone from an intact pair | 0.51 (0.30–0.72) | 0.29 (0.10–0.52) | 40% |
| Exit possible, copy anyone | 0.53 (0.33–0.71) | 0.27 (0.10–0.47) | 37% |
| Exit impossible | 0.00 | 0.00 | 0% |
| Control: random pairs replaced, as many per step as in the second row | 0.02 | 0.02 | 0% |

Three observations follow.

1. **Both levels rise without a rule that prescribes them.** Copying successful pairs is not needed. Pairs below the boundary break and change, while pairs above it stay as they are. Replacing as many pairs at random does not raise the levels, so it matters that *failing* pairs are the ones replaced. This shows increase and persistence, not a first origin: everyone starts near 0.05, and copying with variation is built in.
2. **Selection does not fix the mixture.** Runs end at very different combinations of acknowledgement and revision. Their population means lie near the boundary for equal levels. A mean is not a pair, however: two people at 0.20 and 0.82 have the same mean acknowledgement as two at 0.51, yet with revision at 0.29 the first pair escalates and the second settles.
3. **The result is a balance, not perfection.** Cost pulls levels down until pairs break again. At any moment, most pairs lie below the boundary and are slowly moving towards a break.

![Two panels showing population levels over time and final levels against the stability boundary](figures/missing-4-selection.png)

Figure 4. When exit is possible, both levels rise from near zero, and their population means end near the boundary. (a) Population mean over 6,000 steps; lines are means of ten runs, bands run from the lowest to the highest run. (b) Mean levels over the last 1,000 steps of each run, against the boundary for equal levels at k = 0.3. Each run has 500 pairs.

Without exit, selection has nothing to act on and cost removes both levels. We also tested a rule without exit in which people copy pairs with a lower burden. Levels again fell to zero. That test is inconclusive, because all burdens reached the simulation’s upper limit and no longer differed.

### Do the results depend on the form of the model?

- **Limited acts.** The boundary is necessary for the linear model only. If licensed acts level off at a maximum size, a pair that contributes nothing still escalates without limit, as Result 3 requires. Pairs with partial levels can now settle below the boundary, at a high burden. With a maximum set by s = 5 (Methods), a common level of 0.2 settles at 12.2, below K = 20. Such a pair is stable and stuck.
- **Random variation.** If the licensing gain varies randomly around 0.3, all 400 simulated pairs at a common level of 0.3 broke within 500 steps, 97% did at the critical level, and none did at 0.4.
- **Parameter choice.** The boundary conditions matched the computed eigenvalues in all 100,000 random parameter sets, with different levels for each person.

## What can be measured, and what would refute the theory

### Acknowledgement can be estimated, revision needs its own measurement

If harm, repair and acts are recorded, α follows directly from the drop in backlog. Revision does not. The update rule for V contains only the products (1 − ρ)u, (1 − ρ)m and (1 − ρ)h. A person who revises a lot but retains and anticipates strongly produces exactly the same sequence as one who revises little but retains and anticipates weakly.

The same holds for *q*, the expected anger. A model with q = 0.2, ρ = 0.5, u = 0.5 and h = 0.3 gives exactly the same sequences as one with q = 0, ρ = 0.4, u = 5/12 and h = 0.25. Even a perfect record of both stocks would not show that anticipation plays a role in the version used here.

ρ therefore becomes measurable only if the account is recorded twice within a step, before and after the person considers evidence. This is a requirement on study design, not a statistical refinement.

### Escalation alone is not evidence for this mechanism

In the companion manuscript’s simulations, an ordinary fading memory predicted later acts nearly as well as the backlog did. In a direct comparison of the two, the backlog scored better in 510 of 1,000 panels. Real danger can also produce the same order of events: reports, warnings and stronger precautions. A sequence cannot by itself show who started, whose account is accurate, or who is responsible.

### Predictions

| Prediction | Observation that would count against it |
| --- | --- |
| Repaired harm contributes less to later acts than unrepaired harm. In the version used here it still contributes through the account; if only unrepaired harm feeds the account, it contributes nothing | Repaired and unrepaired harm predict later acts equally well. A first test between the versions: does the account still grow after complete repair? |
| One person’s change in their own levels cannot stabilise the pair while the other stays below their floor | Pairs settle durably after one-sided change, with the other’s levels independently measured as unchanged |
| Less contact lowers the level needed to settle | Pairs with equal levels settle equally often at low and high contact |
| Revising the account while harm remains gives only temporary relief | Relief lasts although harm stays unrepaired |
| Where exit is easier, both levels are higher among lasting pairs | No relation between ease of exit and either level |

The third prediction is the most practical, because contact can sometimes be varied without asking either person to change.

### Suitable data

A test needs many pairs, both sides, dated events and an independent record. Public collaborative records, such as edit disputes with logged reversals and discussion pages, meet these criteria better than private relationships. Coders should not know the hypothesis or the outcome. The analysis should be repeated with the two roles exchanged. If both assignments fit equally well, the data do not determine the roles.

## Discussion

### A name for the missing behaviour

We started with two learners and no rule about how they should behave. The pair failed. The failure identified two absent behaviours: removing the harm one has caused, and correcting an account that evidence does not support. Their critical levels follow from the structure of the coupling.

In everyday language these behaviours have names. The first resembles taking responsibility. The second resembles honesty and fairness towards the other. Making both mutual resembles reciprocity, and keeping the signal open resembles listening. They are usually called ethical.

**The order matters.** Ethics was not an input to the model. We derived what was missing and then recognised it. The recognition itself is not mathematics. It can be tested by describing the derived behaviours neutrally and asking people from different backgrounds what they would call them.

### Ordinary behaviour that can fail

If this reading is right, ethical behaviour is not a separate kind of behaviour. It arises in learning systems like any other behaviour, it has a function, and it can be absent, too weak or lost. When it fails, the result is not random. It is a recognisable dynamical situation, with two people who each find themselves reasonable and the other impossible.

The remedy is also ordinary behaviour. This changes the question from “who is bad?” to “which outflow has stopped, and what would restart it?”

For coupled learners, part of what is called ethics can therefore be described from outside as a rate of repair and correction. Whether such a rate comes from guilt, honesty, support or outside enforcement is a separate question. The model says nothing about what the people experience.

Temperature offers a comparison. Explaining heat as molecular motion did not abolish heat. It said what heat is. In the same way, this reading does not remove ethics. It identifies one part of it with something that can be measured.

One feature separates these parameters from most others. A virus does not choose its reproduction number. A person can notice their own rate of acknowledgement and change it. The system contains components that can represent and adjust the parameter that governs it.

### Avoiding a circular claim

The claim would be empty if ethics were defined as whatever stabilises a relationship. We avoid this by defining α and ρ by what a person does: the share of harm repaired and the share of unsupported account corrected. Whether these levels stabilise a pair is then a result that could have been otherwise. Revision without acknowledgement, for example, does not.

### What the reading does not cover

**Why persistence matters.** The model says which levels allow a pair to persist. It does not say that this particular pair ought to persist. Some relationships should end. The wider theory to which this paper belongs argues that such conduct is derived from the conditions of continued existence of learning processes, not added as a value ([D55](../../DIALOGUE.md)). That argument is about persistence without end. It does not follow from this model of one pair, and it does not say which pairs should last.

**Stable but harmful arrangements.** Where acts are limited in size and levels are partial, a pair can be stable at a high burden. Stability therefore cannot serve as the definition of good. A candidate criterion is the capacity to correct errors, but choosing it is itself a further step.

**Those who cannot respond.** Future generations and others outside any feedback loop have no place in a model of mutual coupling. Obligations towards them need a different account.

### Reciprocity without equal blame

The conditions are the same for both people. This does not mean that both contributed equally to a particular history. A symmetrical rule can be applied to asymmetrical facts. The procedure for examining a conflict should treat both people alike. Its conclusions need not.

The model can also be misused. Each person in a conflict may recognise the other as the one below the floor. The model predicts exactly this, since each account presents its holder as reasonable. It cannot settle the matter, and it applies to whoever is using it.

### Room for reversal

The description contains no villain. Person 1 responds to discomfort in a way that brings relief at each step and becomes more costly to abandon with every act. Seeing this may make acknowledgement easier, because it separates the person from the pattern. That is a psychological hypothesis and we have not tested it. The mathematical point is narrower: the loop can be reversed late, and the required level falls when contact is reduced.

Nothing here implies that the person who was harmed must wait, forgive or remain. Reducing the coupling is a legitimate response that does not depend on the other person changing.

### Relation to earlier work

The third condition of Result 1 resembles the stability condition of coupled escalation models, in which each side’s restraint must jointly outweigh their mutual reaction. What differs here is the personal floor, which arises because each person’s own backlog and account already form a loop. The value of exit agrees with work on repeated games, where leaving a partner supports cooperation. Our simulations add that exit also maintains costly acknowledgement and revision. The contribution is a derivation in the reverse direction, from a failing pair to the behaviour it lacks, with a boundary that can be computed and conditions that can fail.

**The general idea that morality serves cooperation is not new.** [Curry et al. 2019](https://doi.org/10.1086/701478) (not read in full) treat moral rules as solutions to recurrent problems of cooperation.

### Limitations

The model is linear apart from the variants tested. It has two people, no third parties, no institutions, and no unequal power beyond different parameter values. Repair is assumed to remove harm completely, which some harm does not allow. Levels are constant within a relationship, whereas real people may acknowledge less as the backlog grows. That would add a tipping point and make late reversal harder. The unsupported part of an account is assumed to be known, but establishing it is often the core of the dispute. The equation for V also breaks its own definition: through *h*, a real act by the other feeds an account that is defined as unsupported. A warranted response to that act should be left out, and only an unjustified increment should count. As written, the model may treat a justified response by the harmed person as a defect.

## Methods

**Verification of the boundary.** We drew 100,000 parameter sets uniformly: k from 0.01 to 2, u from 0 to 1, q and h from 0 to 2, and all four levels from 0 to 1. The stability conditions were compared with the largest eigenvalue modulus of the 4 × 4 matrix. Cases within 10⁻⁷ of the boundary were left out. There were no disagreements.

**Trajectories.** Paths start from zero with *b* = 0.05. A break is recorded at the first step at which either person’s burden exceeds K = 20. Post-break paths start from the state at step 11 of the pair without contributions, change only *k* and the levels, and run for 40 steps.

**Limited acts.** The licensed act kV was replaced by kV/(1 + V/s), with s = 1 and s = 5, for 4,000 steps.

**Diagnosis.** We used k = 0.5. Person 2 has both levels at 0.7. Person 1 has both at 0.7, or one at 0 and the other at 0.9, or both at 0.

**Random variation.** Each person’s licensing gain was drawn at each step from a lognormal distribution with mean 0.3 and log standard deviation 0.5. We ran 400 pairs per level for up to 500 steps.

**Populations.** Initial levels were drawn from a normal distribution with mean 0.05 and standard deviation 0.03, truncated to between 0 and 1. Incidents were exponential with mean 0.05. Copied levels received normal variation with standard deviation 0.05. Each stock was limited to 50. Reported means cover the last 1,000 steps of each run. The share of stable pairs refers to the final step. The control replaces randomly chosen pairs, as many at each step as broke in the matching run in which people copy anyone, whether or not the chosen pairs were failing.

**Literature.** Sources were found by targeted search, not a systematic review. Where the text says “not read in full”, only the abstract, a bibliographic record or a secondary description was consulted. These must be read before submission.

**Data and ethics.** No personal records were collected or analysed. \[AUTHOR: confirm ethics requirements, funding, competing interests, AI-use statement and target journal.\] The code is in [code/](code/reproduce.py).

## References

- Berman A, Plemmons RJ. *Nonnegative Matrices in the Mathematical Sciences*. SIAM; 1994. [doi:10.1137/1.9781611971262](https://doi.org/10.1137/1.9781611971262) (not read in full)
- Campbell JC, Webster D, Koziol-McLain J, et al. Risk factors for femicide in abusive relationships: results from a multisite case control study. *Am J Public Health* 2003;93(7):1089–1097. [doi:10.2105/ajph.93.7.1089](https://doi.org/10.2105/ajph.93.7.1089)
- Cook J, Tyson R, White J, Rushe R, Gottman J, Murray J. Mathematics of marital conflict: qualitative dynamic mathematical modeling of marital interaction. *J Fam Psychol* 1995;9(2):110–130. [doi:10.1037/0893-3200.9.2.110](https://doi.org/10.1037/0893-3200.9.2.110) (not read in full)
- Curry OS, Mullins DA, Whitehouse H. Is it good to cooperate? Testing the theory of morality-as-cooperation in 60 societies. *Curr Anthropol* 2019;60(1):47–69. [doi:10.1086/701478](https://doi.org/10.1086/701478) (not read in full)
- Fine PEM. Herd immunity: history, theory, practice. *Epidemiol Rev* 1993;15(2):265–302. [doi:10.1093/oxfordjournals.epirev.a036121](https://doi.org/10.1093/oxfordjournals.epirev.a036121) (not read in full)
- Graser C, Fujiwara-Greve T, García J, van Veelen M. Repeated games with partner choice. *PLoS Comput Biol* 2025. [doi:10.1371/journal.pcbi.1012810](https://doi.org/10.1371/journal.pcbi.1012810)
- Izquierdo LR, Izquierdo SS, Vega-Redondo F. Leave and let leave: a sufficient condition to explain the evolutionary emergence of cooperation. *J Econ Dyn Control* 2014;46:91–113. [doi:10.1016/j.jedc.2014.06.007](https://doi.org/10.1016/j.jedc.2014.06.007) (author’s version read)
- Lees J, Cikara M. Inaccurate group meta-perceptions drive negative out-group attributions in competitive contexts. *Nat Hum Behav* 2020;4(3):279–286. [doi:10.1038/s41562-019-0766-4](https://doi.org/10.1038/s41562-019-0766-4) (not read in full)
- Martinez-Vaquero LA, Han TA, Pereira LM, Lenaerts T. Apology and forgiveness evolve to resolve failures in cooperative agreements. *Sci Rep* 2015;5:10639. [doi:10.1038/srep10639](https://doi.org/10.1038/srep10639)
- Mulder LB, van Dijk E. Moral rationalization contributes more strongly to escalation of unethical behavior among low moral identifiers than among high moral identifiers. *Front Psychol* 2020;10:2912. [doi:10.3389/fpsyg.2019.02912](https://doi.org/10.3389/fpsyg.2019.02912)
- Rosenstock S, O’Connor C. When it’s good to feel bad: an evolutionary model of guilt and apology. *Front Robot AI* 2018. [doi:10.3389/frobt.2018.00009](https://doi.org/10.3389/frobt.2018.00009)
- Smith RP. The influence of the Richardson arms race model. Chapter 3. Springer; 2020. [doi:10.1007/978-3-030-31589-4\_3](https://doi.org/10.1007/978-3-030-31589-4_3)
- Companion manuscript: [*When an explanation enables the next act*](when-an-explanation-enables-the-next-act.pdf), draft of 24 December 2026.
