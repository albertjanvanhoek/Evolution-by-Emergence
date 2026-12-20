# Task 8: the price of crossing

8 December 2026. **Status: a result in one declared accounting model, checked on small cases. Not a result about people.** The model is general: no real group, issue or person.

The question (H7 in [BRIEF.md](BRIEF.md)): why can it be the cheaper choice for someone not to accept a fact? [BRIDGE.md](BRIDGE.md) section 7 showed that in the wire model, leaving a belief costs nothing and learning a fact costs no more than any other learning. So the price of crossing has to come from what is lost. This note adds the missing pieces and does the accounting.

**Short answer, in this model:**
1. If the ties a person would lose by crossing are worth more per period than the part of being wrong that they carry themselves, **not crossing is the cheaper choice for them at every horizon and for any strength of evidence**.
2. Ties that run through a **shared way of checking claims** survive the crossing. If everyone shares one, no ties are lost or gained, and the choice turns only on the evidence and the one-off costs.
3. Structure built on a belief grows while it is held, so **the window in which crossing pays closes over time**: hysteresis.
4. The part of being wrong that falls on others can, on its own, turn crossing into the dearer choice for the person.

## 1. The model

One site s holds belief p. It shares the label p with group A (n_A other sites). Group B (n_B sites) holds the label not-p. **The two labels exclude each other**: s holds one or the other.

- **A tie** is another site that shares at least one label with s. Labels can be beliefs (p, not-p) or a **method label** M: a shared way of checking claims, which can be held by members of both groups and does not exclude anything.
- **Crossing** moves s from label p to label not-p. Let ℓ be the number of ties lost and g the number gained. A tie through M survives the crossing.
- **Declared values**, all assumptions:
  - v: the value of one tie per period;
  - w: the loss per period from holding p if p is false; π: the probability that p is false (the strength of the evidence); e: the share of that loss that falls on others;
  - d: the one-off cost of acquiring the new label (in BRIDGE.md's model, its distance);
  - R: the one-off cost of rebuilding what depends on the old belief;
  - T: the horizon in periods (a discount rate works the same way, through an effective horizon).

The net value of crossing for s is

  G = T·[(1 − e)·π·w + v·(g − ℓ)] − (d + R).

Crossing is the cheaper choice for s when G > 0.

## 2. Results

**P1. Without a shared method, crossing costs all of A's ties.** Then ℓ = n_A and g = n_B. *Proof:* s's only tie to A runs through p, and its only tie to B would run through not-p.

**P2. With a method label shared by everyone, crossing costs no ties.** Then ℓ = g = 0, and G = T·(1 − e)·π·w − (d + R): the choice turns on the evidence, the share of the loss s carries, and the one-off costs, not on belonging. *Proof:* every tie runs through M, which crossing does not touch.

**P3. When ties outweigh being wrong, crossing never pays.** If v·(ℓ − g) ≥ (1 − e)·w, then G ≤ 0 for every horizon T ≥ 0 and every π between 0 and 1. *Proof:* the bracket is at most (1 − e)·w − v·(ℓ − g) ≤ 0, since π ≤ 1, and d + R ≥ 0. So in this region **stronger evidence alone cannot change the choice**. It can change only if ties are lost less (larger shared method, smaller ℓ), ties are gained more (larger g), or more of the loss falls on s (smaller e).

**P4. Hysteresis.** Suppose the structure built on p grows with the time held, R = r·t₀. Then G falls as t₀ grows, and crossing pays only while t₀ < [T·((1 − e)·π·w + v·(g − ℓ)) − d] / r. *Proof:* G is linear in t₀ with slope −r. Leaving a belief one has built on for a long time costs more than leaving it early, and more than entering it did.

**P5. Pushing the cost onto others can flip the choice.** G falls as e grows. So there are cases where crossing pays when s carries the whole loss (e = 0) and not when most of it falls on others. *Proof:* G is linear in e with slope −T·π·w.

## 3. A worked example

v = 1, w = 4, π = 1, e = ½, d = 2, R = 3. Group A has 10 other sites, group B has 3.

| Case | Ties lost | Ties gained | Net per period | Crossing pays? |
|---|---:|---:|---:|---|
| No shared method | 10 | 3 | −5 | Never, at any horizon |
| Method shared with 8 of A | 2 | 3 | 3 | Yes, for horizons longer than 5/3 |
| Method shared by everyone | 0 | 0 | 2 | Yes, for horizons longer than 5/2 |

Hysteresis, in the case with a method shared by everyone (T = 10, r = 1): crossing pays only while the belief has been held fewer than 18 periods.

All numbers come from [scripts/check_crossing.py](scripts/check_crossing.py), saved in [results/crossing_checks.json](results/crossing_checks.json). The script also checks P3 on 26,400 combinations of values, horizons and evidence strengths.

## 4. What this means for the theory

- **Denial is about ties, not about facts.** In this model a fact is cheap to learn. What makes it expensive is that one's ties run through the old belief. That fits the repository's view that relationships carry learning: here the same ties also block it.
- **The author's answer to clashing views has a precise role.** He holds that truth moves to the verification procedure, so people need a stance on the procedure, not on p or not-p. In the model, that is a method label shared across groups. P2 and the example show that it is what lowers the price of crossing: ties through it survive. It works by lowering ℓ, not by making evidence louder.
- **It repeats two core patterns.** P3 under a short horizon has the shape of "capture wins under a steep discount", and P5 is cost externalization. P4 is the repository's maintenance debt seen from the inside: the longer a wrong belief is held, the more it costs to correct.
- **"Fallible is not incompetent" and forgiveness as repairing a tie** would act on the same term: if the group keeps its ties with someone who changes their mind, fewer ties are lost.

## 5. Limits

- **Every value is assumed.** Ties are worth the same, linearly; w, π, e, d and R are declared, not derived. The results are inequalities in these values and say nothing about their real sizes.
- **One person decides; groups do not respond.** Real groups may punish or welcome a person who crosses, change their own views, or strengthen ties to keep members. None of that is modelled.
- **No psychology.** The model does not say how people feel or reason; it only does the accounting of one choice.
- **No dynamics, and no data.** A test would need measures of ties and of what rests on a belief. Not run, as the brief requires the author's go.
- **Close to existing work.** Research on identity-protective cognition, cognitive dissonance, sunk costs and opinion dynamics covers much of this ground (named from the assistant's knowledge, unchecked). What this note adds is a simple accounting that ties those ideas to the repository's models; a literature check is needed before claiming more.

## Where I'm unsure or disagree

The accounting is almost trivial once the terms are written down; its value is in which terms it says matter. P3 is the sharp claim: past a threshold, evidence does not change the choice, ties do. That is testable in principle, but the model makes ties and beliefs separable in a way real life may not. A person's ties may also shape what they take as evidence, which this model leaves out. I would not present any of this as an explanation of real cases of denial without that test.
