# Synthesis: what the work of 8 December 2026 adds to the vortex

**Status: a synthesis note. It adds no new result.** It maps what was proved, assumed, simulated and tested today onto the centre of the [vortex model](../network-vortex-theory/README.md), so the next step can be chosen from the whole picture. Each claim keeps the status it has in its source. Written at the author's request: "So what does this mean? Lets do the synthesis" (D62).

Sources, all open pull requests: this folder (PR #167: NOTE.md, BRIDGE.md, CROSSING.md, DYNAMICS.md), the predictive-vortex pilot (PR #169, [RESULTS.md](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/169)), informing and learning (PR #168), and the loss-of-control note (PR #165).

**How to read the status column:**
- **proved:** a proof in a declared model, with its limits stated in the source;
- **assumed:** a value or rule chosen by hand;
- **simulated:** an outcome of a small deterministic simulation with chosen values;
- **pilot:** an outcome of the frozen #169 pilot, as corrected after its adversarial review;
- **open:** not yet done.

## 1. The vortex centre, link by link

The centre: **retained organization becomes causal structure for future change.** Its spine runs from reorganization to function, evaluation, retention, changed accessibility and further reorganization.

| Link of the spine | What we now have | Status | Where |
|---|---|---|---|
| **Reorganization: a new link** | Copying a shared label to a new site costs its distance to the nearest holder. A price that does not rise is not a free step: the tensor prices are only lower bounds. | proved | BRIDGE.md lemma; NOTE.md |
| **New function: combining two fields** | The first site that combines two fields costs at least the distance between them, by any route. Small steps do not avoid it. After a kept bridge, nearby combinations cost at most twice their distance to it. | proved | BRIDGE.md theorem |
| **Evaluation: what a combination is worth** | In #167, a value per period set by hand. In #169, income earned only by correct predictions of hidden outcomes. | assumed (#167); pilot (#169) | DYNAMICS.md; #169 |
| **Retention: when keeping pays** | Keeping a bridge pays when (n − 1)(D − 2ρ) > h: the repetition threshold, with the inline and reference costs derived from geometry and the upkeep h still chosen. Kept only while it has reuse ahead. In #169: keeping the source rules pays only when tasks share structure and recomputing costs more than the budget allows; rules learned later were almost never reused (1 of 93 solutions). | proved (threshold); simulated (online rule); pilot (#169) | BRIDGE.md; DYNAMICS.md section 5; #169 |
| **Changed accessibility: paid transfer** | The repository's transfer test passes at low upkeep and fails at high upkeep, as it should. In #169 the primary transfer test is positive in 24 of 24 seeds, and fails at high upkeep. | simulated; pilot | DYNAMICS.md section 2; #169 |
| **Further reorganization: the loop** | A leap needs slack that is stored and a horizon long enough; the buying order does not matter. Bridges can pay for later bridges: the chain speeds up, levels off or slows with the spacing, and stops only without positive stored slack or with too short a horizon. That chain is shown only with values set by hand. In #169, earned income funds further computation for any learner that can compute, but a chain of new kept compressions each enabling the next was not shown; one early miss can bankrupt the loop. | simulated; pilot | DYNAMICS.md sections 4 and 6; #169 |
| **Stepping stones** | A field in between does not make the leap cheaper in total, but splits it into steps that can each be afforded and that each earn. | simulated (with the theorem as a bound) | DYNAMICS.md section 7 |
| **What blocks the loop: crossing** | When the ties lost by accepting a fact outweigh the part of being wrong a person carries, not crossing is cheaper for them at every horizon and for any strength of evidence. A shared way of checking claims lowers the price because ties through it survive. | proved (an accounting with assumed values) | CROSSING.md |
| **Lock-in in motion** | Ties through a wrong belief can stop growth before the first bridge. Enough shared method flips the outcome with the same evidence; late facts leave holdouts; seeing others cross makes more cross. | simulated | DYNAMICS.md section 8 |
| **The edges: informing** | A node that only relays cannot improve what it passes on without a new input (the rank argument in NOTE.md is a checked counterpart in its model). Past the crossing threshold, informing better does not help; shared method does. | proved in its model; the general information-theory claim unchecked | #168 section 9 |

## 2. What it means, in plain words

1. **Growth has two speeds, and the leap is forced.** Small steps near what is known are cheap. Combining two separate fields costs at least the distance between them, and no route of small steps avoids that cost. This is now a theorem in a declared model, not a picture.
2. **Leaps run on stored slack and a long view.** What decides whether a leap happens is not the order of spending but whether surplus is kept and whether the horizon is long enough for the leap to pay back. This held in every simulation; in the earned-income pilot, running out of fund early was the main failure.
3. **Keeping pays only with reuse, and only while recomputing is dear.** A kept bridge or rule earns its upkeep only if more steps will use it. In the pilot, an efficient solver that keeps nothing wins as soon as it can afford to work things out fresh, and the rules worth keeping were the early source rules, not later ones. So retention is worth its cost where the world has shared structure and fresh computation is expensive.
4. **The loop can feed itself in the simulations, but it is fragile, and not yet shown on earned income.** With values set by hand, bridges pay for later bridges. With earned income (#169), prediction pays for further computation, but new kept compressions did not go on to enable the next. It stops without positive stored slack, with a short horizon, or after an early miss that spends everything.
5. **The main blocker is ties, not knowledge.** Learning a fact is cheap. What makes it expensive is everything tied to the old belief. Past a threshold, more evidence does not help. What helps is a shared way of checking claims, so ties survive a change of mind.

These five conditions (keep a surplus, look far enough ahead, keep what will be reused, do not push costs onto others, share how you check) line up with the conduct the repository describes as derived (D55). That is a match in words between a derivation and some small models, not a proof that one follows from the other.

## 3. What changed today

- **Before:** the vortex model's costs (c, r, h, M, C_t) were all free parameters.
- **Now:**
  - the cost of a new link, of a first combination and of reuse after a bridge are derived in a declared model;
  - two of the three terms of the repetition threshold are derived;
  - income can be earned by prediction instead of assigned (#169), though in that pilot it funds further computation in general, not a chain of kept compressions.
- **Still chosen:**
  - the values of combinations in #167;
  - the upkeep h;
  - the geometry, meaning where fields sit;
  - the cost machine of #169, which decides where keeping stops paying;
  - the values of ties in CROSSING.md.
- **Corrected on the way:**
  - a zero price increase is not a free step (NOTE.md);
  - "small steps avoid the leap" is false in the model;
  - "a fixed value per gap stops the chain" is false (it only slows it);
  - two simulation bugs were caught before results were recorded.

## 4. What this does not show

- **Anything about real science, people or groups.** Every model is small and declared, and no data were used.
- **That the new tensor theorem is needed.** The prices are valid lower bounds and a valid audit, but in every model so far they play no causal role.
- **That anything is new.** The cut-and-flow argument, the accounting of crossing and the self-financing loop all resemble existing work, and no literature audit has been done (D47).
- **Compressions building on compressions.** The #169 review showed the pilot's positive results hold with no new dictionary entries at all. The follow-up test ([PR #170](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/170)) tested exactly this in a world built for reuse, and its decisive criterion was met: a fixed starting dictionary did just as well (0 of 24 seeds at the primary budget). A newly learned rule did open a task in rare cases (removing it made the task fail), but too rarely to matter, and a solver that keeps nothing solved almost everything once it could afford to compute. So this link of the vortex is, so far, tested and not demonstrated.
- **An independent view.** Every piece was designed, run and summarized by assistants of one model family (working agreement 7).

## 5. Next steps, in the order I would take them

1. **A reader from outside.** Ask a human reader, or a model of another family, to try to break the bridge theorem, the crossing threshold (P3) and the #169 conclusion. This is the cheapest guard against summaries that say more than the results.
2. **A literature audit (D47).** Check the cut-and-flow argument, self-financing growth, punctuated progress in science, and the research on why people resist facts, before calling anything here new.
3. **A data test, if the author agrees.** The sharpest predictions are these:
   - in citation data, first combinations of distant fields should be rarer and later, and followed by bursts of work that cites them;
   - where a shared method links groups, crossing should be faster.
4. **Close the known gaps in the models:**
   - a stopping rule for the search, which removes the bankruptcy failure in #169;
   - a second cost machine for #169, to test how far its crossover depends on the operation counts;
   - groups that respond to crossers;
   - retention that is endogenous and slow.
5. **Lean, last.** Only the small, settled results (the one-label lemma, the leap bound, the derived repetition threshold) are candidates, in core Lean with a witness, following the repository's conventions.

## Where I'm unsure or disagree

The pieces fit together without contradiction, and the plain-language points in section 2 are faithful to their sources. But I wrote, ran and now summarize most of this myself, in one long session, and every earlier audit in this repository found an assistant's summary saying more than its results. Section 2's sentence linking the five conditions to D55 is where that risk is highest. It should be read as a hypothesis for the outside reader in step 1, not as support for D55.
