# Follow-up design for D72

15 December 2026. A deterministic modelling exercise, recorded before computing the following comparisons. The earlier reversal, counting and bypass results are already known. Both design and implementation come from the same investigation. This is exploratory work.

## Keep the job fixed

Each cycle begins with all $n$ positions occupied. A shock removes a set of positions. Survivors harvest $h$ each, once. Resources are pooled, with no transfer charge or reserve. Every old robot expires at the deadline. The new generation must occupy **all original positions** and must include the same production capability. No old link, factory or device is carried into the next cycle. An incomplete generation dies. Assume surviving producers hold the complete recipe, with feedstock available and enough parallel capacity to build the assigned copies. The geometry and schedule are known. These assumptions idealize sensing, routing, material supply and coordination.

Charge $b$ for every new body and $w$ per unit of rebuilt boundary length. This pays for all $n$ bodies and the entire perimeter on every successful cycle. A new copy built at a functioning position and deployed a straight distance $d$ adds $a d^2$ in a fixed time slot, $a>0$. This is a chosen transport law. Rebuilding in place adds zero transport. Sites are points and motion is unobstructed. Account for work once in the common pool. There is no independent source of new producers.

- **One slot.** Only pre-shock robots that survived can produce. Each destination uses the closest available producer.
- **Two slots.** A completed replacement can also produce during slot two. Original survivors remain available until the deadline. No additional harvest, decay or idle cost occurs during the extra slot. Minimize over every subset of lost positions to restore in slot one. Positions already occupied by survivors can always be rebuilt in place.

Vary available transport work across **all** thresholds. Enumerate losses of one, two or three sites at nine positions. Include both a uniform subset and a uniformly placed contiguous block. Also compare the two previously identified 21-site shapes for three losses. Couple alternatives by the same indices and keep positions fixed between cycles. Show survival under independent shocks across cycles as a model implication. Examine replacing the distance squared by distance as a sensitivity check.

**What would count against a role for geometry?** Identical budget curves across the different layouts for every loss protocol. If a distinction disappears with a second slot, the deadline limits the claim. If a layout wins only for some budgets, there is no uniform preference. This comparison holds site count fixed, so it cannot estimate a causal effect of primality on survival.

## Charge for changing shape

Separately, start with no failures and allow the next generation to occupy another exact optimum at the same size. Each producer builds one successor, matching cyclic order up to a change of starting point. Allow either handedness of the target and choose its translation and orientation freely. Minimize summed squared travel. Common body and perimeter costs cancel in comparisons. No intermediate service is required. Compare the resulting connectivity ordering to the reversal graph at 15 sites. If the order changes, the reversal budget is a poor proxy for this transport law.

For continuous service, also ask if distinct optimal shapes can be connected while keeping the diameter at most one and the price arbitrarily close to maximum throughout.

## Check the combinatorics separately

Compare the 105-site result with published counts for restricted families via the alternating polynomial description of Reinhardt polygons. This is an internal cross-check. It cannot certify novelty or replace an outside audit.
