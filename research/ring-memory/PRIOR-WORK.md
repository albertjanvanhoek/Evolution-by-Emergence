# What was already known?

*D98 · Targeted comparison, 19 December 2026. No claim of priority. [Model](README.md) · [Repair and renewal](RENEWAL.md)*

**The ingredients have precedents.** The useful contribution here is a small example in which we can follow the path from an individual pulse to a change in the network, intervene on that change and prove an exact recovery time. The checks concern the stated model. They do not establish that its rules operate in a tissue or a language model.

## The closest mathematical comparison

At a four-tick deadline, each active weight in the renewal example makes every other weight writable. After deriving that relation from the walks, we have a *disjunctive Boolean network*. Each bit takes the logical OR of its incoming bits. The graph of these dependencies has one vertex per writable **weight**. It differs from the ten-site graph carrying the pulses.

- [Jarrah, Laubenbacher and Veliz-Cuba (2010)](https://doi.org/10.1007/s11538-010-9501-z) study how cycle lengths constrain Boolean network dynamics. See also [the preprint, section 2.3](https://arxiv.org/pdf/0805.0275) on the loop number.
- [Gadouleau (2021), Theorem 5 and Corollary 2](https://arxiv.org/pdf/2104.04403) characterises the periodic points of a strongly connected disjunctive network. The relevant number is the greatest common divisor of directed cycle lengths. With two mutually supporting bits and no self-loops, the only elementary cycle has length two. With three bits, our dependency graph has cycles of lengths two and three. Their gcd is one. The only periodic states of this latter graph are all off and all on. Nonempty activity cannot disappear here because every vertex has an outgoing edge.

Thus the alternation at two and convergence at three fit existing theory. The exact two-pulse trajectory follows by applying the OR rule twice. The separate lower bound in `three_needed` also covers update maps outside the OR class. It is an elementary observation about how few states are left when zero stays fixed and a singleton cannot reproduce itself. Its scope is the full set of **binary** positions with no hidden changing state.

The number theory behind [the prime ring](../prime-ring/README.md) is standard too. See [Ellis, Theorem 4.2 and Corollary 4](https://math.iit.edu/~rellis/teaching/430S11/groupWork/ch4BCyclic.pdf) for cyclic groups. [Kanter et al. (2011)](https://arxiv.org/pdf/1103.3634) connect the gcd of loop lengths to clusters of synchronised activity after stimulation of neural circuits. Their observable is synchronisation. Ours is whether an arrival coincides with a prescribed gate and can change a future route.

## Repair, timing and memory

- [Dugan, Bavuso and Boyd (1992), section 2](https://doi.org/10.1109/24.159800) give a reliability example in which reversing the order of two failures changes the outcome. Order dependence by itself is established. Here the width of the interval where order matters follows from two directed path lengths.
- [Robertson and Murre (1999), pp. 549–551](https://professorianrobertson.wordpress.com/wp-content/uploads/2016/01/robertson-and-murre-psychological-bulletin.pdf) discuss activity-dependent reconnection and the serial lesion effect. Their comparison concerns staged damage versus the same total damage delivered at once. Our order test holds the interval and the two erasures fixed and reverses which one comes first. This is a mathematical comparison, with no inference about injury or treatment.
- [Hopfield and Brody (2004), discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC314186/) derive a timing-dependent repair rule from the activity of a working recognition network and use it to learn new odours. This is a close precedent for linking learning with repair. Their test includes recognition performance. Our test checks whether specific weights are written, including across alternative histories and targeted erasures. It supplies the coincidence rule from the start.
- [Fauth and van Rossum (2019), abstract](https://elifesciences.org/articles/43717) model spontaneous reactivation of cell assemblies during rest and preservation of memories under synaptic turnover. In our example each episode requires an externally supplied pulse. The comparison makes that dependency important.

## Which part of the feedback loop is explained?

[Gross and Blasius (2008)](https://arxiv.org/abs/0709.1858) review adaptive networks in which activity and topology affect one another. [Montévil and Mossio (2015)](https://montevil.org/assets/pdf/2015-MM-Organisation-Closure-Constraints.pdf) describe biological organisation in terms of mutually maintained constraints. Our active weights affect the routes that write later weights. They leave the source, the ordinary edges, the gate, the writable positions and the mechanism of writing unaccounted for. This is a limited instance of mutual support. It establishes no full biological closure or independent maintenance of a substrate.

**What an independent review should check.** Does an earlier model already derive the same single-shortcut deadline from a clocked walk, or implement the same renewal rule with a transient seed and fixed reinforcement sites? The search here covered timing-based repair, serial lesions, failure ordering, cyclic groups, adaptive networks and Boolean dynamics. It is neither exhaustive nor an independent audit. Failure to find the identical example cannot establish originality.
