# When does a retained result pay for the next discovery?

**Evolution by Emergence · Research note · 13 December 2026**

There are two ways to get a difficult result cheaply tomorrow. Today’s work may already contain much of what tomorrow’s customer asks for. Or today’s work may have taught the system a method it can use again and again. An experiment that ends after the first success can confuse these mechanisms.

**Proposed test.** After a successful delivery, measure what the system can still do. Charge it for restoring any capacity it spent. Then ask whether more resources remain for exploration and whether the system can reach a genuinely new, independently checked target. Run the same history with the newly acquired method removed and with its upkeep refunded.

The deductions below are conditional on the stated assumptions. The two starting tensors and the stability inequality come from the [December OpenAI manuscript][dec]. The proposed experiments have not been run. No claim of novelty or independent Lean certification is made.

## 1. Where this reaches the current EbE thesis

The [core account][core] asks whether a kept change raises slack and widens future search. The [working theory, §19][working] gives a concrete test for an unvisited target. With equal gross resources, keeping an item must save more in future work than its marginal upkeep. The Lean files distinguish [paid transfer][paid] from [a vortex turn][turn].

| Evidence | What it establishes | What remains to test |
|---|---|---|
| [PR #167][bridge] | In the stated wire model, an unchanged geometric price can hide a positive copying cost. A retained bridge can lower later costs. | Can a useful bound survive a change in how accurately the target must be produced? |
| [PR #169][p169] | The primary comparison passed in 24 of 24 seeds even with new rules disabled. Only one of 93 solved untrained tasks used a rule learned after the sources. | How much does a method acquired during the run contribute? |
| [PR #170][p170] | At budget 128 and upkeep 0.1, the growing dictionary beat the fixed one by the required two tasks in 0 of 24 seeds. At 256, fresh elimination averaged 7.92 of 8 reuse tasks. | Can new methods beat both a good initial repertoire and competent recomputation after paying their costs? |

These were open branches on 13 December 2026. Their original verdicts stand. The proposed experiment would need its own registered plan. The most useful mathematical contribution of the December release is the ability to exclude some conversions even when two kinds of error are permitted. The Lean sources offer a separate place to study whether acquiring a method changes later search.

### The last losing round

The [abc paper][cutoff] distinguishes proving that only finitely many exceptions occur from locating a boundary beyond which none can occur. For EbE this suggests asking two questions about a specific method. When can we be certain it has permanently paid for itself? How much reserve must the network have to survive until then? The following derivation is elementary. It borrows the question from abc and uses no number theory.

Take a solvent baseline with zero surplus. A new method costs $A\ge0$ to acquire immediately, costs $h\ge0$ per round to keep and saves $g>0$ whenever used. Savings and upkeep settle together at the end of each round. There is no borrowing. Assume at least $k$ uses in each consecutive, aligned block of $m$ rounds, with at most one use per round and $1\le k\le m$. The advantage over the baseline by round $t$ is

$$
F(t)=-A+gN(t)-ht,
$$

where $N(t)$ counts uses through round $t$. Write $\delta=kg-mh$. If $\delta\le0$, exactly $k$ uses per block can leave the learner behind or tied indefinitely. If $\delta>0$, then for **every** permitted schedule the following bounds are sharp.

- The least reserve guaranteeing survival, including acquisition, is $R=A+h(m-k)$.
- Put $j=\lfloor R/\delta\rfloor$. The last round at which any permitted history can still be behind or tied is

$$
t_{\rm last}=jm+(m-k)+
\left\lfloor\frac{R-j\delta}{g-h}\right\rfloor.
$$

**Proof.** Delay all $k$ uses to the end of each block. This minimizes the cumulative number of uses at every prefix simultaneously. In block $i$, numbered from zero, the lowest balance is $i\delta-R$, attained just before the uses. The first low determines the reserve. Block $j$ is the last with a nonpositive low. Each of its final $k$ rounds then gains $g-h>0$. Since $0\le R-j\delta<\delta\le k(g-h)$, the displayed expression is the last nonpositive time. This also handles a tie exactly at a block boundary.

With $A=3$, $h=1$, $g=8$ and two uses per ten rounds, both histories below earn six net units per full block after acquisition.

| Uses in each ten-round block | Minimum reserve for that history | Permanently ahead from round |
|---|---:|---:|
| 5 and 10 | 7 | 15 |
| 9 and 10 | 11 | 19 |

**Prediction.** Give each learner a reserve of nine. The first survives. The second exhausts its reserve before the first use, despite identical long-run reuse frequency and savings per use. The dates in the last column describe uninterrupted histories with sufficient reserve. The accompanying script checked 7,615 small periodic parameter and schedule combinations. The proof covers nonperiodic schedules satisfying the block guarantee as well.

The block guarantee is substantial. A long-run average permits an arbitrarily long initial wait. To test the claim, randomize timing while keeping overall opportunities and difficulty fixed. Record actual uses, any substitute solution and when upkeep is due. Estimate costs independently. The empirical question is whether these measured inputs predict which learner runs out of resources. Forcing a simulated balance to obey the equation checks the arithmetic alone.

## 2. A worked example with the same three cut ranks

Put three sites at the corners of a unit equilateral triangle. The only paid input is a shared binary index on one edge, called a wire, at cost one. A site may apply any complex linear map to its own factors for free. Give the system no other cross-site resources. A wire is a tensor resource consumed by the construction. It has no automatic renewal. These assumptions follow the procurement model of [PR #167][proc]. They assign no cost to finding the right maps.

Consider the [two states in the manuscript][pair].

$$
D_d=\sum_{i=1}^{d} e_i\otimes e_i\otimes e_i,
\qquad
U_d=\sum_{i=2}^{d}\bigl(
e_1\otimes e_i\otimes e_i+
e_i\otimes e_1\otimes e_i+
e_i\otimes e_i\otimes e_1\bigr).
$$

In $D_d$ the same index appears at all three sites. In each term of $U_d$ one site has a fixed coordinate. The three types of terms are added algebraically. Treating them as three independent channels would change the problem.

Flatten each state into a matrix with one site indexing the rows and the other two indexing the columns. For either tensor and any choice of site, there are $d$ nonempty rows with disjoint supports. All three matrix ranks are $d$. These measurements miss a difference that matters to a future task.

**Exact task.** Start with one state of size 256 and deliver $D_{512}$. The following costs count only new wires.

| Starting state | Cost | Reason |
|---|---:|---|
| $D_{256}$ | Exactly 2 | Buy two edges with a common endpoint. There keep the two bit labels only when they agree. This gives $D_2$, hence $D_{256}\otimes D_2\cong D_{512}$. One edge leaves one cut unchanged. |
| $U_{256}$ | At least 8 | The tensor is a sum of three slices. Each binary wire at most doubles the number of slices, while the target needs 512. |

For the second row, a slice separates one site from the other two. Local linear maps preserve that form. Expanding one binary wire into two simple terms gives the factor of two. For the [diagonal slice-rank fact][tao], suppose a decomposition has $r_i$ slices singling out site $i$. Contract the first site against a functional that annihilates its $r_1$ singled-out vectors and has at least $d-r_1$ nonzero coordinates. Such a choice exists by taking pivot coordinates in the annihilator. The diagonal contracts to a matrix of rank at least $d-r_1$. The remaining slices contribute rank at most $r_2+r_3$. Thus $r_1+r_2+r_3\ge d$, so $3\cdot 2^7<512$ excludes seven wires.

**Control.** Ask each state $X$ to deliver $X\otimes D_2$. Both cost exactly two wires, since every nonzero cut rank must double and two wires suffice. The construction uses the same star as in the table. The advantage in the first table partly reflects what the requested output already contains. A claim of general superiority would fail this control.

## 3. Where December adds leverage

The exact example has a short proof. What if the judge accepts an approximation? Use the manuscript’s [two-error theorem][bound]. A candidate $Z$ is accepted for target $Y$ if

$$
Y=Z+G+L,\qquad
Z\in 2^{-b}\mathbb Z,\quad G\in 2^q\mathbb Z
\ \text{entrywise},\qquad
\lVert L\rVert_F\le\epsilon\lVert Y\rVert_F.
$$

The Frobenius norm is the square root of the sum of squared entries. The divisible error $G$ can be large. This is a particular arithmetic tolerance. No measurement model for biological noise, fallible beliefs or social coordination is assumed.

Write $a=\log_2(1+3\epsilon)+b/(b+q)<1$. Each compatible logarithmic functional $H$ is additive on tensor products and nonincreasing under local maps. Each unit wire contributes one. The manuscript bounds every such $H(U_d)$ by $u_d=\log_2(d-1)+\tfrac32\log_2 3$. For $Y=D_m^{\otimes n}$, every $H(Y)=\tfrac32 n\log_2 m$.

Starting from $U_d^{\otimes n}$ and buying $B$ wires gives $H(Z)\le n u_d+B$ for every $H$. This upper bound also holds for their supremum. The theorem supplies a lower bound for that supremum, using the $m^{3n}$ entries of $Y$. Combining the bounds gives

$$
B\ \ge\ n\bigl(\tfrac32\log_2 m-u_d\bigr)
-\frac{3an\log_2 m+\tfrac32\log_2 3}{1-a}.
$$

This argument does not assume that taking a supremum preserves additivity. A lower bound gives a budget at which all routes fail. A feasible construction is needed on the other side of a comparison.

**Finite check.** I chose $d=256$, $n=10$, $b=1$, $q=128$ and $\epsilon=0.001$ to exhibit a gap. These are illustrative parameters. The ten copies may be processed together.

| Ten-copy target | Starting with ten $D_{256}$ | Starting with ten $U_{256}$ |
|---|---:|---:|
| Restore ten $D_{256}$ | 0 by identity | At least 11 wires |
| Deliver ten $D_{512}$ | At most 20 wires by the exact construction | At least 26 wires |

One can check the rounding with integers. From $3^5<2^8$ and $1003^{220}<2\cdot1000^{220}$ we get $u_{256}<10.4$ and $a<1/80$. The lower bounds are strictly above $832/79$ and $1987/79$, respectively. Integrality gives the table. The repair row is a conditional floor for an imposed replacement of one state by another. How often such a replacement occurs, and what causes it, are additional model choices.

**What comparison is legitimate?** Comparing the two starting states controls cut ranks. For a separate, literal deletion experiment, give both arms a common paid history that produced both batches. Both keep $U_{256}^{\otimes 10}$. One also keeps $D_{256}^{\otimes 10}$ for a total extra charge of five, the other loses it and keeps its money. A gross budget of 25 after common costs lets the first arm succeed and rules out the other. The extra state can be consumed. In this deletion experiment the arms have different cut ranks. Neither comparison explains how the system learned what to keep. Acquisition costs cancel only when the paid history really is common.

## 4. A first success can spend nearly the whole stock

Let $S_t$ be all shared structure still inside the system, $W_t$ the paid wires of cost $B_t$, and $O_t$ a delivered output. Require a local conversion

$$
S_t\otimes W_t\longrightarrow S_{t+1}\otimes O_t.
$$

Delivery means that the recipient receives a separate tensor factor and the producer cannot use it again. With a single fixed compatible $H$, summing the one-step inequalities gives

$$
\sum_{t=0}^{N-1} H(O_t)+H(S_N)
\le H(S_0)+\sum_{t=0}^{N-1}B_t.
$$

Thus any saving below the output price must draw on shared structure, or on an additional input that must appear in this accounting. Nonzero residual states have nonnegative price because they can be restricted to a nonzero simple tensor.

**One delivery versus two.** Start with $D_{256}$, worth 12, and buy two wires per round. Each independent $D_{512}$ is worth 13.5. One delivery is constructive. Two would need 27 units while only $12+4=16$ are available. The first delivery leaves at most 0.5 units of tensor price. Calling the first delivery evidence of sustained growth would give the wrong answer.

**Return from the environment.** Suppose each verified delivery buys an additional integer $r$ wires for the next round, on top of two per round, with no other inputs. Then $13.5N\le 12+2N+r(N-1)$. Indefinite production requires $r\ge12$. A return of 16 suffices by rebuilding each nine-bit shared label from 18 wires on a star. These arguments leave 12 through 15 unresolved. Even a sustainable factory may repeat a single routine forever.

**Approximate batch check.** If the whole sequence collapses to a local conversion from one $D_{256}$ plus $B$ wires into an approximation of $D_{512}^{\otimes N}$, the same two-error theorem yields

$$
B>\bigl(13.5-27/79\bigr)N-12-192/79.
$$

Use the tolerances of §3 on the joint output. The coefficient exceeds 13, so the necessary integer return remains at least 12. Separate error guarantees per delivery do not imply this joint guarantee.

**Why a reusable proof is different.** A scaffold $R$ that is returned intact and independently on the output side contributes the same $H(R)$ to each side. Its contribution cancels. It could still enable an efficient route. The price inequality alone cannot measure that advantage. In particular, the wire model grants all local maps for free. Discovering, storing, retrieving and checking a proof method require separate measurements. A public lemma can be read repeatedly, while a delivered tensor leaves the system.

## 5. A prospective test in a proof library

The [source map and evidence](evidence/README.md) document the paths used here. In the December code, compare [ERH, line 20][erh] with [abc, line 71][abc]. Both invoke the same [height obstruction][height] via `exists_of_heightObstruction`. In the first branch the field already contains $i$. The second embeds a field, adjoins $i$, uses the shared result and restricts back. That extra adaptation is the interesting unit to study.

The [252 shared files](evidence/shared.csv) count transitive imports. The [12 paths](evidence/paths.csv) include variants of the same result. The traced theorem references show that particular proofs use a shared result. Neither records who discovered it first, how much search failed, or what a competent solver could have produced without it. The [formalization scope][scope] also distinguishes the downstream challenge statements from the general tensor bounds used in this note.

### Study design

1. **Start small.** Use the two branches to design a set of tractable proof families. Include tasks where a lemma proved under stronger assumptions can be transported back, similar-looking tasks where that move fails, and unrelated tasks. Use new held-out statements, independent solution checks and a frozen initial library. Distinguish variants of one theorem from independent families. Keep the official final proofs and their downstream lemmas out of search.
2. **Make acquisition observable.** In phase A let the solver propose, prove and retain intermediate lemmas. In B require a new adaptation. In C test a further family hidden until B has ended. The solver must choose what to keep before seeing the next task. A separate arm supplied the useful lemma in advance measures the value of availability. It cannot establish that the learner would invent it.
3. **Run matched alternatives.** Use the same solver, starting library, training problems and gross resources. Compare new reusable lemmas with a fixed library, a cache of final answers and a strong solver that recomputes from scratch. Use the same retrieval machinery. Include cases with little shared structure. Freeze the budget range, cost schedule, retention policy, minimum effect and independent family count before judging the results.
4. **Intervene twice.** At the A to B boundary fork a common history. Remove the newly acquired lemma and block any descendants that would leak it, refund future maintenance, and allow the solver to find another proof. Compare with restoration and removal of an unrelated size-matched lemma. Repeat the intervention on the B adaptation before C. Count failures as well as successes. Breaking imports in a finished proof tests compilation.
5. **Account for the whole run.** Measure discovery, rejected attempts, verification, storage, retrieval, rebuilding and maintenance. Use a fixed external payment per independently checked task. In a separate comparison replay the same payment schedule independently of the learner’s own success. Keep starting grants equal. Use a second timing or compute measure to check sensitivity to the cost model.

**An extra control for being told versus being taught.** Give two solvers exactly the same verified earlier theorem. Only one retains the procedure it developed for transporting the result to a new setting. Ask both to solve unseen variants, permitting either to rediscover the procedure. Charge its development and storage. This measures the extra value of keeping a way of working when the earlier conclusion is already common knowledge.

For a concrete calibration family, start with a solver learning to pull a certificate back along an injective map. Next use a case requiring an extension before the pullback. Finally change which properties must survive the return to the smaller setting. Include goals where an apparent shortcut is invalid, such as inferring that a square root in a field extension must already exist in its base field. This hand-designed family is suitable for testing the apparatus. It should be excluded from a confirmatory evaluation of spontaneous discovery.

### Criteria that can fail

Estimate paired differences by independent problem family. Publish the entire budget curve including saturated and bankrupt runs. Use a fixed service quota when comparing surplus, so skipping work cannot look like increased efficiency. Measure the effect of deleting a method at equal gross budget separately from the effect of allowing earned resources to feed later work.

| Outcome | Interpretation within this study |
|---|---|
| The initial library or the final-answer cache performs equally well. | The additional methods have not earned their keep. |
| Removing A hurts B, but removing B leaves C unchanged. | One transfer event. The chain stops. |
| Both interventions matter, but full costs eliminate the surplus. | Cumulative reuse occurs under subsidy. Self-financing remains open. |
| More resources remain, but the same task families are reachable. | Efficiency improved. The search repertoire has yet to widen. |
| Both interventions matter, surplus survives replenishment, and reinvesting it opens further independently checked families. | Evidence for a finite sequence of turns under the tested conditions. Open-ended or cross-domain growth requires further evidence. |

**My first decision would be to fund the smallest A → B → C test that can fail.** Check that a strong solver has room to improve, that substitute proofs are possible and that proof search can be costed. Use the calibration families only for design. If these conditions fail, fix the measurement problem before scaling up. An independent reviewer should try to break the model mapping and the proposed controls before any confirmatory run.

## Reproduction and sources

Run `python3 check_ebe_tensor.py` from this folder with Python 3.10 or later. See the [check script](check_ebe_tensor.py) and [full reproduction guide](evidence/README.md). An optional path to a local OpenAI math Git clone checks the two theorem calls and the paper’s source locations at the pinned revision. The script checks the timing examples, sparse ranks, the star construction and the arithmetic with exact rational inequalities. It neither searches for an optimal network nor rechecks the paper’s proof.

- [EbE core][core], [working theory][working], [paid retention][paid] and [dynamic vortex][turn].
- [Tensor-price synthesis][synth], [procurement model][proc], [predictive pilot][p169] and [cumulative-compression study][p170].
- OpenAI, [Arithmetic tensor geometry][dec], [stability inequality][bound] and [triangle example][pair]. The exact price rests on [the November geometry paper][nov].
- [Diagonal slice-rank argument][tao], [LeanDojo and premise retrieval][dojo], [ERH][erh] and [abc][abc] uses of the [shared theorem][height], and [formal coverage][scope].

[core]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/CORE.md#L61-L71
[working]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/research/network-vortex-theory/WORKING_THEORY.md#L1216-L1268
[paid]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/PaidRetentionTransfer.lean#L67-L92
[turn]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean#L42-L60
[bridge]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/d3045bd77e2e95ac3cb8d4535db533e31b8b1dc7/research/tensor-prices-vortex/NOTE.md#L106-L140
[synth]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/d3045bd77e2e95ac3cb8d4535db533e31b8b1dc7/research/tensor-prices-vortex/SYNTHESIS.md#L58-L82
[proc]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/d3045bd77e2e95ac3cb8d4535db533e31b8b1dc7/research/tensor-prices-vortex/BRIDGE.md#L14-L27
[p169]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/a54fefb3e1ec631e19a07c3acb0996dfb56807d4/research/predictive-vortex/RESULTS.md#L13-L25
[p170]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/d0483ca195ce3c227ec6cdc3358e709f26277814/research/cumulative-compression/RESULTS.md#L8-L44
[dec]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf
[bound]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268
[pair]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L303-L334
[nov]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md
[erh]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Height/Close.lean#L18-L21
[abc]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/HeightPrice/Close.lean#L54-L73
[height]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/TensorHeight.lean#L46-L52
[scope]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md
[tao]: https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/
[dojo]: https://proceedings.neurips.cc/paper_files/paper/2023/hash/4441469427094f8873d0fecb0c4e1cee-Abstract-Datasets_and_Benchmarks.html
[cutoff]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L119-L147
