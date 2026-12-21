# Does the rule apply to me?

[D113](../../DIALOGUE.md) · [Five-page note](Does-the-Rule-Apply-to-Me.pdf) · [Lean proofs](../../formalization/cumulative-accessibility/CumulativeAccessibility/RuleReciprocity.lean) · [Finite checks](check.py)

We each used to work four hours on Friday. We introduced some software. Now I have Friday off, the service runs and the shared reserve stays intact. Did the software save four hours, or did you do my work?

| What happened | My hours | Your hours | Hours from the reserve | Do I owe a repair? |
| --- | ---: | ---: | ---: | --- |
| The software saved the work | 0 | 4 | 0 | No |
| You took on my unagreed work | 0 | 8 | 0 | Yes |
| We used up prepared work | 0 | 4 | 4 | Yes |

I see my own hours and the draw on the reserve. In the first two rows I see the same thing. **If I decide when to hear you from that record alone, I cannot hear you only when I am wrong.** My provisional verdict is the same in both rows and correct in exactly one.

## The binary question

Hold fixed the role, ability, agreements and other circumstances relevant to the rule. Change whose conduct I am judging. Write `r(w)` for the duty I would impose on someone else in case `w`, and `a(w)` for the duty I apply to myself. A true verdict requires repair.

- Avoiding self-exemption requires `r(w) → a(w)`. I could meet that condition by giving up every Friday.
- Applying the same rule requires `a(w) = r(w)` in every case. This also protects legitimate time off. Contributions can differ under the same rule.

The choice of rule is an explicit premise here. A mistake alone does not establish a motive. A person unable to contribute can have a zero assignment and full access to the common benefit.

## When evidence is essential

For a fixed rule and a decision based on my private record plus any admitted report, `Review.possible_iff` gives three necessary and jointly sufficient conditions for guaranteed execution over all allowed cases and reports.

1. I can carry out the required decision.
2. Whenever two cases look identical to me and require opposite decisions, their sets of possible reports are disjoint.
3. I admit the report wherever my private record is compatible with opposite decisions.

The second condition permits errors that do not cross a verdict boundary. If the same silence can occur on both sides, a formal right to speak does not ensure correction. The third condition gives the least set of records requiring review. An independent record could supply the distinction. The general existence proof makes no efficiency claim.

Given my initial binary answer, knowing whether it is wrong lets me keep or reverse it. Conversely, knowing the verdict reveals the error. This is `Review.self_audit_iff`. It concerns the information needed for the two questions. With three possible answers, learning that one is wrong may leave two.

In the Friday family only my share can be short and you cover at most the missing work. The baseline already accounts for genuine savings and voluntary changes. My gap equals your unagreed extra work plus the reserve draw. A draw establishes that repair is due. With no draw, one verified bit about your extra hours suffices. `Friday.minimal_access` proves that every balanced private record in this family needs that route. `Friday.veto_defeats_guarantee` allows suppression. `Friday.reviewed_outcome` restores the agreed workloads when repair is due.

## What happens if everybody does it?

Suppose a recurring service needs M units of work after outside support. Assign exactly M in total. Let D be actual work, G the sum of individual gaps and E the sum of extra contributions. Then D + G = M + E. If the same schedule lasts indefinitely with finite reserves, others must collectively cover whatever I leave undone. A running service can conceal an unfair burden.

`Commons.everyone_or_nobody` compares full participation with every positive assignment underfilled and nobody volunteering extra. For a positive requirement and finite stock R, the latter schedule covers exactly ⌊R / (M − D)⌋ complete periods. The conclusion about everybody losing **this particular continuous benefit** assumes that everybody receives it while service continues and everybody depends on continuity. It leaves open private gains and other benefits. `Commons.symmetric_underfunding` shows why an adequate plan matters.

With a four-hour weekly gap, eight extra hours available from a colleague and twelve hours of prepared work, five Fridays can be covered. No split covers a sixth. `Delay.cover_iff` allows the allocation to change each week. It assumes interchangeable units and no replenishment. The calculation does not confer permission to spend another person's time.

## Connections and checks

This develops the question in [D28 on duties to a relationship](../relational-duties/README.md). [Reciprocity](../../formalization/cumulative-accessibility/CumulativeAccessibility/Reciprocity.lean) studies two mutually dependent contributors. [Reflective doubt](../../formalization/cumulative-accessibility/CumulativeAccessibility/ReflectiveDoubt.lean) asks what must be retained for later comparison. [SCAP in time](../anchored-correctability/SCAP_TRANSMISSION.md) treats the routes that carry evidence. Here the decision to admit evidence is itself limited by what the decision maker can already see. The example is constructed and has no empirical or novelty claim.

From the repository root with Lean 4.33.0 and Python 3, the following commands need only the standard libraries.

```bash
lean -DwarningAsError=true formalization/cumulative-accessibility/CumulativeAccessibility/RuleReciprocity.lean
python3 research/rule-reciprocity/check.py
```

The Python checks enumerate 15,625 three-person rosters, 4,550 admissible Friday cases and 43,350 combinations of shortfall, time and reserves. The finite Friday grid has a ceiling. The Lean proof supplies matching cases at every natural number of private hours.

The package [audit](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationSurface.lean) queries all 53 results under `CumulativeAccessibility.RuleReciprocity`. For the full build, follow the [package instructions](../../formalization/cumulative-accessibility/README.md). The 96 core results are unchanged.
