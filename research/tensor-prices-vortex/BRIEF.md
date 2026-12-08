# Mathematical brief: can tensor prices supply the costs of the vortex model?

**For:** a mathematician or mathematical modeller, human or AI, with some background in tensors, convex geometry or complexity theory.

**Status: a brief only. Nothing is built or claimed.** The link between the two pieces of mathematics below is a hypothesis. It may fail, and a clear "no, and here is why" is a useful result.

**Cost.** The author is cost-conscious. Tasks 1 to 5 are pen-and-paper work plus small scripts. Ask him before running anything large (task 6 or beyond).

## 1. The two pieces

### 1a. The vortex model in this repository

Read [research/network-vortex-theory/README.md](../network-vortex-theory/README.md) first, then sections 1 to 11 of [WORKING_THEORY.md](../network-vortex-theory/WORKING_THEORY.md) and the [theorem notes](../network-vortex-theory/theorem-notes/README.md).

In short, its centre is: **retained organization becomes causal structure for future change.** The objects you need:

- **Organization** as a hypergraph \(G=(V,E,\theta)\). This is a compression of relational organization, not a claim that reality is a graph.
- **Accessibility** \(\mathcal A_T(S\mid G,R,\Gamma,q,B)\): what can be reached within horizon \(T\) given the organization \(G\), what is retained \(R\), the context \(\Gamma\) and a budget \(B\). Costed reachability is one special case: \(K_G(H;c)=\inf_{\pi:G\leadsto H}\mathbb E[\ell_c(\pi)]\).
- **Keeping and using are separate costs:** \(M(R)\), the upkeep of what is retained, and \(K_R(Y)\), the cost of later building or using \(Y\).
- **Paid transfer:** retaining \(X\) costs \(\mu_R(X)=M(R^+)-M(R^-)\), and counts only if it raises accessibility of some unvisited organization \(Y\) despite that cost.
- **Repetition threshold:** a scaffold used \(n\) times, with inline cost \(c\), reference cost \(r\) and retention burden \(h\), pays for itself iff \((n-1)c>nr+h\).
- **The vortex loop:** income \(I_t\), maintenance cost \(C_t\), slack \(L_t=I_t-C_t\); a fraction of slack funds exploration, and the reorganization rate is predicted not to fall as slack grows.

**The gap this brief is about:** the costs \(c\), \(r\), \(h\), \(M\), \(\ell_c\) and \(C_t\) are free parameters. Nothing in the repository derives them from the structure of the organization itself.

### 1b. Euclidean tensor prices

The source is **OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, preprint, 24 November 2026**, in the public repository `github.com/openai/math`, folder `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026` (read at commit `231fff3d`). What follows was checked in its README, abstract and introduction only:

- It builds on **Strassen's asymptotic spectrum of tensors**. A *spectral point* \(F\) assigns a non-negative number to each tensor on a fixed set of sites. It cannot increase under a linear map at each site (a *restriction*), it multiplies under tensor products, it adds under direct sums, and \(F(0)=0\), \(F(1)=1\). A *price* is a positive multiple of \(\log_2 F\).
- **Theorem 1.1:** for tensors whose indices are placed at points of a real Hilbert space, there is a compatible price \(H\) such that a binary wire between \(u\) and \(v\) costs \(\|u-v\|\), and one \(q\)-valued label shared by a finite set of sites \(S\) costs \(W(S)\log_2 q\), where \(W(S)\) is the mean width of the convex hull of \(S\), normalized so a segment gets its length. For a triangle this is half the perimeter. The paper says this shared-label value is forced: every compatible system gives it.
- One shared bit on a triangle costs half the perimeter; three independent bits, one per edge, cost the full perimeter.
- Adding a copy of a shared label at a new site \(z\) raises the price by at most \((W(S\cup\{z\})-W(S))\log_2 q\). So a copy inside the convex hull, for example on a segment between existing copies, does not raise the price. The price is a lower bound: this does not mean the copy costs nothing to make (PR #167).
- Contracting wires gives a tensor whose price is at most the sum of their prices. The companion papers use this to compare a tensor with the networks that produce it, giving lower bounds for arithmetic circuits (the matrix multiplication exponent 9/4) and a bound on sunflower-free set families.
- The price depends on the placement only through distances, and scales linearly with them.
- **Status:** a preprint. No peer review is known to us. Its README says the Lean development covers a restricted case (a convex Euclidean chart with jointly convex diagonal prices). Read the paper itself before relying on any detail; this brief may have the nuances wrong.
- **Earlier work it overlaps with:** mean width as a "diversity", a value on every finite set of points instead of just pairs (Bryant and Tupper, *Diversities and the geometry of hypergraphs*, DMTCS 16:2, 2014).

## 2. The hypotheses

Each is a guess, to be confirmed, sharpened or refuted.

- **H1. Costs from geometry.** Put the parts of an organization (agents, components) at sites in a space, where distance stands for how different they are. Represent an organization as a placed tensor. Its price is then a lower bound on what any network that produces it must spend. That could replace some free cost parameters in 1a with derived ones.
- **H2. A commons is a shared label.** A hyperedge of \(G\) in which many parts share one piece of organization is \(\Delta_S\), priced \(W(S)\). A set of pairwise links is a product of wires, priced by total length. The vortex model treats both as edges. The prices tell them apart.
- **H3. Reuse inside the hull (fails in the minimal model; see the update at the end).** The repetition threshold \((n-1)c>nr+h\) asks when a shared scaffold pays. If the reference cost \(r\) of a new user is the price increase of adding a copy of the label at its site, then \(r=0\) inside the hull and is bounded by the change in mean width outside it. This might derive when hierarchy pays from the placement of the users. *Update after PR #167:* this fails in the minimal model. A zero price increase does not make a copy free: adding a copy at the midpoint of two sites leaves the price unchanged but raises a flattening rank from 1 to q, which local operations cannot do, and in a simple model where wires are bought the copy costs 1. The price is a lower bound, so a zero increase means only that the price finds no obstacle.
- **H4. Monotones as ratchets.** Restrictions cannot raise a price. If free reorganizations are restrictions, organization with a higher price can only be reached by paid steps. That would make "paid retention" a statement about monotones, the way resource theories in physics work.
- **H5. A new layer changes an exponent.** The headline result is a scaling exponent (how cost grows as size doubles). A new layer of organization in the vortex might show up as a change in such an exponent, not only as a lower cost.
- **H6. Small steps and leaps.** Take two fields, each a cluster of sites with its own convex hull. The space between them lies in neither hull, so from inside either field it is not part of anyone's working space. A label shared across both fields has a price set by the width of their joint hull: more than either field alone, growing with the distance between them. That is the bridge. After it, the price does not rise when a site in the space between joins the label. **But a price that does not rise is not a step that is free** (PR #167): the price is a lower bound, and the actual step still costs something. So the hypothesis is now a claim about actual costs, which the prices alone cannot settle: *after a bridge, each step into the space between costs less than the same step would have cost without it.* If that holds, progress has two modes: many small steps, and rare costly bridges that make a whole region cheaper to fill, followed by a burst of results inside it. In vortex terms the bridge is paid retention and the region is unvisited organization whose accessibility rises: the paid-transfer criterion of 1a. The author reads this as a possible explanation of revolutions in science, as a mix of small progress and leaps (D62). Limits: the claim needs an operational cost model (which operations are allowed and what each costs) that the prices do not supply; and not every point between two fields is fertile.
- **H7. The price of crossing.** In the models so far, labels never exclude each other, and leaving one costs nothing ([BRIDGE.md](BRIDGE.md) section 7). But a fact can exclude a belief: a site cannot hold both p and not-p. Then crossing means giving up the old label, and with it every tie that ran through it and every piece of structure built on it, before taking on the new one. The hypothesis: the price of crossing is mostly this loss, not the cost of acquiring the fact; it grows with the number and value of the ties that hang on the old label and with how much structure depends on it; and it is lowered when ties run through something shared across both sides, such as a common way of checking claims, because such ties survive the crossing. If the loss comes now and the cost of being wrong comes later or falls on others, refusing to cross (denial) can be the cheaper choice for the site under a short horizon, while costing more in the long run. In vortex terms, retained organization makes leaving it costly: a form of hysteresis. The author raised this as a question about why some people deny facts (D62).

## 3. Tasks

Do them in order. Stop and report after any task whose answer is "no".

1. **Translation table.** For every object in 1a, give its counterpart in 1b, or write "no counterpart" and why. Be explicit about what a site, a placement, a label, a restriction and a contraction would mean in an organization. Name the choices that are arbitrary.
2. **A minimal model.** A handful of sites in \(\mathbb R^2\) or \(\mathbb R^3\). Organizations built from wires and shared labels only, where the theorem gives exact prices. Compute prices for: all pairwise links; one shared label; mixtures. Say which results are exact and which are only bounds.
3. **The repetition threshold, priced.** Restate \((n-1)c>nr+h\) with \(c\), \(r\), \(h\) replaced by prices where possible (H3). Prove or refute a clean version. Give a witness: a concrete placement where the hypotheses hold and the conclusion is non-trivial.
4. **The price of diversity.** Sharing costs more when the sites are spread out. Spread out sites may also catch more errors. Add a declared, simple benefit model (for example, independent errors detected), and ask whether an optimal spread exists. The benefit model is an assumption; say so.
5. **The bridge and the gap (H6).** Two clusters of sites at distance \(d\). Declare an operational cost model: the allowed operations and the cost of each (for example, buying wires, as in PR #167). In it, compute the cost of a step into the space between the clusters with and without a bridge already in place, and the cost of the bridge itself, as functions of \(d\) and cluster size. Use the prices only as lower bounds, and report how far the actual costs lie above them. State the result as a paid-transfer inequality in the sense of 1a: when does the bridge lower later costs enough to cover its own? Give a witness. Then say what pattern this predicts over time (for example, a burst of results after a bridge) and what data could test it, such as citation records. Do not run that test without the author's go.
6. **Dynamics, only if 1 to 5 work and the author agrees.** The prices give a landscape and bounds, not motion. Propose the smallest dynamic on that landscape that reproduces the vortex loop: slack \(L_t\) pays for steps that raise price. Ask whether retained organization lowers the price of later steps (paid transfer), and whether stable configurations with occasional jumps appear.
7. **Optional Lean.** Small finite results only, in core Lean without Mathlib, following the conventions in [CLAUDE.md](../../CLAUDE.md).
8. **The price of crossing (H7).** Extend the model of BRIDGE.md with labels that exclude each other, and declare: a value per tie (for example, per site a site shares a label with), a set of tasks at a site that need a given label and must be redone without it, and a discount rate or horizon. Compute the cost of crossing for one site: acquiring the new label, plus the value of the ties lost, plus the cost of rebuilding dependent tasks, minus the value of the ties gained. Find when not crossing is the cheaper choice for the site, and how that depends on the number of ties, the dependent structure and the horizon. Then add a third label shared across both groups (standing for a common way of checking claims) and show how ties through it change the price. Every value is an assumption; say so. Check first what existing work already covers: research on identity-protective cognition, cognitive dissonance and sunk costs, and models of opinion dynamics (names from the assistant's knowledge, unchecked). Keep the model general: no real group, issue or person. No test against data without the author's go.

## 4. What would count against the link

- The vortex needs actual costs, and prices only give lower bounds that are far from them.
- Every non-trivial step of the translation needs an arbitrary choice, such as where to put the sites.
- Zero marginal cost inside the hull makes everything collapse to one shared label, so no trade-off is left unless it is put in by hand.
- The bridge cost in task 5 does not grow with distance between fields, or the burst after a bridge is not predicted by the model without extra assumptions.
- Known accounts of how science changes (for example on paradigm change, or on brokers who span gaps between groups) already contain the two-mode picture in a form this adds nothing to. Check before claiming anything here is new.
- The free reorganizations of an organization are not restrictions, so H4 does not apply.
- The asymptotic spectrum literature already contains the result, applied to networks of agents. Then cite it and say so.

## 5. What to deliver

In this folder:
- `TRANSLATION.md`: the table from task 1;
- `NOTE.md`: results of tasks 2 to 5 and 8, with each result's limits in the same sentence as the result;
- scripts with fixed seeds, if any;
- a section "Where I'm unsure or disagree".

## 6. Guardrails

- **Check before claiming.** Every statement about the paper must be checked in the paper. Every claim of novelty needs a literature check first, starting with work on the asymptotic spectrum of tensors and on diversities.
- **Keep the vortex's own guardrail.** A formalization has drifted if it cannot tell apart ordinary state dependence, paid retained causal structure, and positive transfer to later novelty (see the end of the vortex README).
- **Analogy is not result.** A matching word ("cost", "network", "share") is not a matching object. Say which matches are formal and which are only suggestive.
- **Write plainly.** Short sentences. Define every symbol.
