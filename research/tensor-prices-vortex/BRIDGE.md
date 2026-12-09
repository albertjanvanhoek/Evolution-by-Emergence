# Task 5: the bridge and the gap, in a declared cost model

8 December 2026. **Status: a result in one declared model, checked on small cases. Not a result about science.**

The question (H6 in [BRIEF.md](BRIEF.md)): after a bridge between two fields, does each step into the space between them cost less than it would have without the bridge? [NOTE.md](NOTE.md) showed that the tensor prices cannot answer this, because a price that does not rise is not a free step. So this note uses actual costs in an operational model, and keeps the prices only as lower bounds.

**Short answer, in this model:**
1. The first site that combines the two fields costs **at least the distance between the fields**, whatever route is taken. Small steps do not avoid this leap; they only spread its cost.
2. After that site exists and is kept, a nearby combination costs **at most twice its distance to the bridge site**.
3. So costs come on two scales: the spacing inside a field, and the distance between fields. Keeping the bridge pays once enough combinations follow. That condition has the same form as the repetition threshold of the vortex model, now with costs derived from geometry, plus one upkeep term that is still declared.

The model is a strong simplification. A field is one shared bit, distance between sites stands for difference, and upkeep is not derived. Section 6 lists the limits.

## 1. The model

This is the procurement model of [NOTE.md](NOTE.md) section 3, extended to two labels.

- **Sites:** a finite set V of points in the plane. It contains the holders, the target site z, and any other site that may serve as a relay.
- **Start:** field A shares one bit among its holders H_A; field B shares one bit among its holders H_B. As tensors: X = Δ_{H_A}(2) ⊗ Δ_{H_B}(2). Every other site holds nothing.
- **Free:** local linear maps at each site.
- **Paid:** a binary wire between two distinct sites of V, at its Euclidean length.
- **Goal:** z holds both labels and the holders keep theirs: Y = Δ_{H_A∪{z}}(2) ⊗ Δ_{H_B∪{z}}(2).
- **Cost** K(X→Y): the least total length of wires bought, over every sequence of purchases and local maps. Purchases and maps can be reordered (buy all wires first, then apply the combined local maps), so one purchase set W and one set of maps cover every history, including routes through relays and intermediate copies.

Write d(z,H) for the distance from z to the nearest site in H, and d(H_A,H_B) for the shortest distance between a site of H_A and a site of H_B.

## 2. The result

**Lemma (one label).** Copying one shared bit from holders H to a new site z costs exactly d(z,H). This generalizes the midpoint witness of NOTE.md (cost 1 there) and has the same proof as the theorem below, with one label instead of two.

**Theorem (combining two fields at one site).** In the model of section 1,

  K(X→Y) = d(z,H_A) + d(z,H_B).

**Proof, lower bound.** Take any cut C of the sites with z in C.
- *Rank count.* The rank of a tensor flattened across C cannot rise under local maps. A product's rank is the product of the ranks. A binary wire multiplies the rank by 2 if it crosses C, and by 1 if not. A shared bit Δ_S has rank 2 across C exactly when C splits S. So with w(C) wires crossing C, rank_C(Y) ≤ rank_C(X)·2^{w(C)}.
- Since z is in C, label A is split in Y but not in X exactly when C contains no holder of A. The same holds for B. So every cut C containing z needs

  w(C) ≥ [C contains no holder of A] + [C contains no holder of B].

- *Two paths.* Add three auxiliary nodes: t_A, joined to every holder of A with unlimited capacity; t_B, the same for B; and T, joined to t_A and to t_B with capacity 1 each. A cut that separates z from T has capacity at least w(C) + [C meets H_A] + [C meets H_B], which is at least 2 by the inequality above. By max-flow min-cut with integer capacities, there are two edge-disjoint paths from z to T. One passes t_A, the other t_B. So the bought wires contain a path from z to a holder of A and a path from z to a holder of B that share no wire.
- *Length.* Each path is at least as long as the straight line from z to where it ends. So the wires cost at least d(z,H_A) + d(z,H_B).

**Proof, upper bound.** Buy one wire from z to the nearest holder of A and one to the nearest holder of B. At each of those two holders, map (label ⊗ wire end) to the label, keeping only the matching values. This gives Y exactly.

**What the checks confirm** ([scripts/check_bridge.py](scripts/check_bridge.py), saved output in [results/bridge_checks.json](results/bridge_checks.json)):
- at five sites, the exact flattening ranks across all fifteen cuts containing z match the cut inequality above, and two wires with two copy maps produce Y exactly;
- on five small configurations, including one where a relay site is available and one where a site already holds both labels, a brute-force search over all sets of up to three wires that meet the cut conditions finds the least cost d(z,H_A) + d(z,H_B). This checks the step from cuts to cost on these cases; the general step is the proof.

## 3. Consequences in the model

**The leap cannot be avoided.** By the triangle inequality, d(z,H_A) + d(z,H_B) ≥ d(H_A,H_B). So the first site that holds both labels costs at least the distance between the fields, wherever it is. Because the theorem counts every route, including copying one label in small steps across the gap first, small steps do not avoid this cost; they spread it over several purchases. Example from the checks: two fields 10 apart. The cheapest first combination costs 10.20. A route of small steps across the gap, then a final combination, costs 10.83.

**After the bridge, nearby steps are cheap.** Let a site c hold both labels and be kept. Apply the theorem with c added to both holder sets: a new site z then costs d(z, H_A ∪ {c}) + d(z, H_B ∪ {c}), which is at most 2|z − c|. In the example, four sites next to the bridge cost 2.00 each, against 10.00 to 10.21 without it.

**When keeping the bridge pays (paid transfer).** Suppose n combined sites are wanted: the bridge c and n − 1 sites within distance ρ of it. Kept, the bridge costs its own price once, plus an upkeep h, plus at most 2ρ per later site. Not kept (no combined site can serve as a source), each later site costs at least D = d(H_A,H_B). So keeping pays whenever

  (n − 1)(D − 2ρ) > h.

This has the form of the vortex model's repetition threshold, (n − 1)c > nr + h, with the inline cost c = D (the distance between fields) and the reference cost r = 2ρ (twice the distance to the bridge) now derived from the geometry. The upkeep h is still declared, not derived. In the example (D = 10, ρ = 1), keeping pays from n = 2 when h is 0 or 5, and from n = 4 when h = 20. This is also the paid-transfer criterion of the vortex README: retaining c raises the accessibility of unvisited combinations near it, after paying for c and its upkeep.

**Two scales of cost.** Joining a label inside or near a field costs about the spacing between sites there (the lemma). Combining two fields costs at least the distance between them the first time (the leap), and about the local spacing afterwards near the bridge. That is the two-mode picture of H6, in this model.

## 4. The prices as lower bounds

Wires have prices equal to their lengths, prices add under products and cannot rise under local maps, so the rise in price from X to Y is a lower bound on K. The checks confirm this. It can be tight: when each field is a single site, the price rise equals the actual cost. It can also be loose: in the example with two-site fields, the price rise for the first combination is 8.20 against an actual cost of 10.20. So the prices give a correct floor but do not give the cost. This agrees with NOTE.md.

## 5. What it predicts, and how that could be tested (not run)

If the model's two scales carry over, and if a budget per period b must be saved up to pay a leap larger than b, then:
- leaps between fields wait at least D/b periods, so they get rarer as fields lie further apart;
- after a leap, many combinations near the bridge become affordable at once: a burst;
- later combinations draw on the bridge, so they should cite it.

The saving rule is an assumption, and no dynamic is simulated here (that is task 6). A test against data would need a measure of distance between fields (for example from citation patterns) and the timing of the first paper that combines two fields against later ones that cite it. Work on novelty as unusual combinations of references already exists and must be checked first (named from the assistant's knowledge, unchecked: Uzzi and colleagues). **Not run,** as the brief requires the author's go.

## 6. Limits

- **A field is one shared bit.** Real fields hold many ideas and methods. The theorem is for one label per field, binary. For a label with q values, the same argument gives a factor of ⌈log₂ q⌉ on each term; that is not checked here.
- **Distance is a modelling choice.** Placing fields as points in the plane, with distance standing for difference, is arbitrary. The results hold for whatever placement is chosen, but say nothing about how to choose it.
- **Only wires are bought.** A model that lets a site tap a passing wire, or that charges for local maps, or for time, could give different costs.
- **Upkeep is declared.** The term h is not derived. Neither are the vortex's requirements that retention be endogenous and slow; the model covers retention that is paid, reused and transferred to unvisited sites.
- **Labels here never exclude each other, and ties have no value.** So the model cannot express the price of crossing (section 7).
- **No dynamics.** Section 5 is a prediction from the costs plus an assumed saving rule, not a simulation.
- **Not new as mathematics.** The lower bound is a cut-and-flow argument of a standard kind, and the cost is a shortest-connection cost. What is specific here is the reading: the leap is forced, and its cost repeats the repetition threshold. A literature check is still needed before anything here is called new.

## 7. What this model says about crossing, and what it cannot say

The author asked what it costs to cross, since some people deny facts "to prevent something to be true or real" (D62).

In this model, taking on a new label costs its distance, like any other learning, and **leaving a label costs nothing**: a local map at the site removes it, and the others keep sharing it (checked in `leaving_is_free`). So in this model, crossing to a fact that excludes an old belief costs no more than learning anything else. **Denial cannot be explained by the cost of acquiring a fact.** If there is a price of crossing, it lies in what is lost: the value of the ties that ran through the old label, and the structure that was built on it. The model has no value for ties and no structure that depends on a label, so it cannot price either. That is what H7 and task 8 of the brief add; the result is in [CROSSING.md](CROSSING.md).

## Where I'm unsure or disagree

The model gives the author's two-mode picture a precise form, and the leap result is clean. But the model builds in a lot: a field as one bit, a chosen geometry, wires as the only resource. The result that "small steps do not avoid the leap" depends on counting the whole route in one model. A real field may get partway across a gap for reasons the model does not price, such as a third field in between. That case can be tested in the same model by adding a third field. Whether real revolutions in science look like this is not tested at all.
