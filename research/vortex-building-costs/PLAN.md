# Before the search · a finite test

13 December 2026. A designed mathematical example search, with a stated primary case and sensitivity checks. No independent confirmation or claim about the frequency of these conditions in nature. The algebra motivating this design was known before enumeration. Retain the first result even if the primary case fails.

## Question

Starting from a given small transport network, can earlier improvements be necessary both to **pay for** the next link and to **lower its construction cost**, even allowing the best competing build order? Can this happen at two successive decisions? A reduction in the price assigned to a static state would not answer either question.

## Rules

* All 125 labelled trees on vertices 0 through 4, each edge a unit conductance. This is a finite census. Symmetric labelings are repetitions, not independent samples. The same service between 0 and 4 is required throughout. No special sequence of target links.
* Three construction dates. At each date choose any missing edge, or wait. No parallel edges or removal. All designs can see the full future and optimize. No charge for planning. Input is a connected network in working order. Evaluate the reserve needed at date one.
* An upgrade installs one unit of conductance. Its material cost is 1/2. For each small increment, an additional unit-rate flow between the endpoints runs through the current network for a time equal to the increment, in separate construction time. Its work is the integral of effective resistance. Partly completed links can carry this flow. This assumption makes the work the log ratio of spanning tree counts. It is a choice to challenge, not a law of construction.
* Between dates the same unit service runs for one unit of time. A fixed contract covers its initial dissipation. Added edges cost 1/10 each per interval in upkeep. Net change in spendable reserve is original service resistance less current service resistance less this upkeep. Losses must be covered. No loans, resale, extra rewards, or early use of future savings. Service settles net. The last build receives no credit for future service.
* The goal at the third date is the **lowest possible worst pair resistance** reachable with up to three additions if funds were unlimited on that starting graph. This is the ability to handle any one unit demand, including pairs never used for ordinary service. Only the two service intervals pay. We test an achieved capability, not perpetual maintenance. Report the final ordinary service margin separately.

## Outcomes and controls

For each path, take the maximum reserve required across all prefixes, including waits. Minimize over all paths reaching the same goal. For each intervention reoptimize from scratch. Prices and account changes outside the stated intervention are left as in the full model.

1. **Both mechanisms together.** Compare full access with (i) construction always priced at each link's stand-alone cost on the starting network, (ii) all positive operating margins set aside and unavailable before the deadline, (iii) both changes. Negative operating margins are always charged. A positive interval of opening reserves in which only the full system succeeds against all three is a joint effect.
2. **Two consecutive decisions.** At date two or three separately, either (i) compute that build's cost on the network just before the previous action, or (ii) withhold just the positive increase in operating margin due to that action for that interval. Later purchases and cash flows use the actual network. Withheld funds remain unavailable until after the test. A delay is avoided if the previous action was a wait. Require the full threshold strictly below all four reoptimized thresholds AND the three controls in 1. Require a successful route whose net service margin increases strictly with every addition. If only 1 passes, say so. If ties matter, report them. A zero-width interval fails.
3. **Sensitivity.** Keep the same trees and controls. Vary service duration over 1/4, 1/2, 1, 2 and 4 with upkeep per interval held fixed. Also check zero and high upkeep (1/2) at duration 1. Test the alternative where an entire edge must be built using the old network, costing 1/2 plus the pre-build resistance. Report these as separate tests.
4. **Integrity.** Check resistance by a second route, the log cost identity over different orders and a degenerate case where a link has no effect on a second price. Use exact graph quantities. Check any strict numerical boundaries with intervals or equivalent exact comparisons. Give a counterexample to claims of unlimited growth.

The pre-search prediction is that total construction work under the incremental protocol depends only on the final graph, while operating margins depend on the states traversed. We do not know whether the strict two-decision criterion has any witness in this census. This is exploratory model design. The same author is doing the calculation.
