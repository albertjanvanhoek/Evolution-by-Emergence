# Plain verbs: what the named methods do, and who does what in the vortex

9 December 2026. **A reading aid, not a result.** Mathematics often names an operation after a person ("Gaussian elimination"), which tells a reader nothing about what it does. The author asked for "a proper verb assignment ... a more functional language" (D62). This page gives each named method used in this folder a plain verb, then sorts the vortex's own verbs by what carries them.

**How each verb is described.** A verb is pinned down by two things: what it changes, and what it leaves the same. The name of the person stays as a footnote, for precision and credit. A plain verb can hide a condition, so the "Watch out" column says when it does.

## 1. Named methods, as plain verbs

| Name used | Plain verb | What changes | What stays the same | Watch out |
|---|---|---|---|---|
| Gaussian elimination | *cancel unknowns one at a time* | the equations, into a staircase form | the set of solutions | over 0/1 values (as in the #169 pilot) "add" means "flip" |
| Max-flow min-cut; Menger's theorem | *count separate routes* | nothing; a fact about a network | the number of routes that share no link equals the fewest links you must cut to separate two places | needs whole-number link capacities to give whole routes |
| Triangle inequality | *no shortcut through a third place* | — | going from A to C directly is never longer than going via B | holds for straight-line distance; not for every cost |
| Convex hull | *stretch a rubber band around* | a set of points becomes the smallest shape with no dents that holds them all | every point inside | — |
| Mean width | *average the width over every direction* | — | for a flat shape: half its perimeter; for a segment: its length | this is the "price" of one shared bit in the preprint |
| Diversity (Bryant and Tupper) | *measure a group, not just a pair* | a distance becomes a value for every group of points | it never falls when the group grows | — |
| Flattening rank | *count how much two sides of a cut share* | a tensor is split into "this side" and "that side" | no move made on one side alone can raise it | the core of NOTE.md's result |
| Hadamard map | *mix into sum and difference* | each site's two values become their sum and their difference | it can be undone, so a price before equals the price after | over whole numbers; the scale factor 2 must be tracked |
| Asymptotic spectrum (Strassen) | *list every fair price* | — | prices that never rise under free moves, add up when things sit side by side, multiply when they are combined | the new preprint picks out one such price by geometry |
| Minimum spanning tree (Prim) | *connect everything with the least wire, one nearest step at a time* | a set of points gets the cheapest tree of links | every point is reached | the cheapest tree, not the cheapest network with extra junction points |
| Data processing inequality | *a relay cannot add news* | a message passes through a node | what it tells about the source cannot grow | the general form is unchecked in this repository; NOTE.md has a checked counterpart |
| Log loss | *score a forecast by its surprise* | — | a confident wrong answer costs a lot; a fair coin-flip costs 1 bit per outcome | lower is better |
| Identity-protective cognition (Kahan); cognitive dissonance (Festinger) | *defend a belief that one's ties run through* | — | — | named from memory; not checked here |
| Paradigm change (Kuhn) | *replace a view after it fails* | — | — | named from memory; differs from bridging two fields |
| Structural holes (Burt) | *span a gap between groups* | — | — | named from memory; not checked here |

## 2. The vortex's own verbs, by what carries them

A network has more than one kind of part, and each moves differently. Keeping the carriers apart shows which part does the work and which part pays.

| Carrier | Verb | What changes | What stays the same | Where |
|---|---|---|---|---|
| **Node** | *keep* (retain) | the node holds something for later use, and pays upkeep | — | DYNAMICS.md section 5 |
| Node | *release* | the node stops holding it; upkeep stops | what others share is not affected | BRIDGE.md section 7 |
| Node | *save* | unspent surplus is carried to the next period | — | DYNAMICS.md section 4 |
| Node | *check* | a candidate rule is tested against labelled data | the data | #169 pilot |
| Node | *predict* | the node commits to forecasts before seeing outcomes | the hidden outcomes | #169 pilot |
| Node | *change belief* | the node drops one label and takes up one that excludes it | — | CROSSING.md |
| **Edge** | *connect* | a new link exists, at a cost equal to its length | — | BRIDGE.md lemma |
| Edge | *carry* | something passes along a link | the link itself | #168 |
| Edge | *cut* | a tie is lost | — | CROSSING.md |
| Edge | *repair* | a lost tie is restored | — | creed; not modelled here |
| **Group** | *share* | many nodes hold the same label at once (a commons) | — | NOTE.md, BRIDGE.md |
| Group | *join* | one more node shares the label | the price, if it lies inside the group's hull (but it still costs something to do) | NOTE.md |
| Group | *check together* | ties run through a common way of testing claims | those ties survive a change of belief | CROSSING.md P2 |
| **Whole network** | *bridge* | the first combination of two fields | at least the distance between them is paid, by any route | BRIDGE.md theorem |
| Whole network | *spread* | combinations fill a region step by step | — | DYNAMICS.md section 2 |
| Whole network | *tip* | once some cross, crossing becomes cheaper for others | — | DYNAMICS.md section 8 |
| Whole network | *lock in* | ties through a wrong belief stop crossing, and with it growth | — | DYNAMICS.md section 8 |

## 3. How the carriers connect

- **The balance rule.** What arrives and leaves along a node's links changes what the node holds. In the vortex: income along links, minus upkeep, changes a node's fund (the slack).
- **What a node cannot do alone.** A move made at one node never raises what is shared across a cut. Only a link can. This is a result in the wire model (NOTE.md, by flattening rank), not only a naming choice.
- **Most real movements are compounds.** Writing them out shows which part pays.
  - *inform* = connect (edge) + copy (node): in the model, a copy needs both a wire and a local map at the sender;
  - *cross* = cut ties (edge) + change belief (node) + join another commons (group): in CROSSING.md almost the whole price sits in the cut ties;
  - *bridge* = connect across a gap (edge) + combine (node) + keep (node): BRIDGE.md prices each part.
- **Learning and informing.** #168 puts it as: learning is about nodes, informing is about edges. Section 2 agrees with that, and adds group and whole-network verbs as two further carriers.

## Where I'm unsure or disagree

A plain verb is easier to follow but can lose precision. The "Watch out" column is there for that, and the name stays in the first column so a reader can look up the exact definition. Section 2 is an organizing choice for this folder, not a claim that every network movement fits one carrier: some verbs (*share*, *bridge*) only make sense across carriers.
