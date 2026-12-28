# Power and correction

D124 and D125 · 28 December 2026 · [Dialogue](../../DIALOGUE.md)

- **Part I:** [The paradox of waiting for certainty](THE_PARADOX_OF_WAITING.md) · [Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PowerAndCorrection.lean)
- **Part II:** [Can success make us harder to correct?](CAN_SUCCESS_MAKE_US_HARDER_TO_CORRECT.md) · [Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/CollectiveCapacity.lean) · [Finite checks](check.py)

**Someone who wants certainty before making it safe to speak may wait for ever.** In the model, the only sure way to learn what anyone would say without fear is one opening in which speaking carries no price.

## Part I: the argument

1. **Fear makes silence empty.** A person speaks when speaking is worth more than it costs. Once fear costs at least that much, and silence is free, people are silent whether you are right or wrong (`fear_blinds`).
2. **Knowing the facts does not repair this.** Two people saw your mistake and said nothing. An audit can show the mistake and the silence. It cannot show which of the two would have told you had it been safe (`verified_omission`).
3. **So waiting can go on for ever.** If two possibilities answer every permitted test alike and differ only once it is safe, a listener who waits for certainty never makes it safe (`certainty_trap`).
4. **The way out is a different test, not more of the same.** With finitely many possibilities, waiting ends exactly when each pair that differs can be told apart by some permitted test (`release_iff`).
5. **Reform can be invisible.** In one model people expect the last penalty they saw. After one punishment everyone stays silent, so nobody sees that the listener has changed (`reform_is_invisible`).
6. **The one who can silence the other has to open the channel.** That need not be the one with more power (`who_can_restore_both`, `smaller_power_can_be_pivotal`).

## How much protection is enough?

| What you may assume about people | What at least one test must offer |
| --- | --- |
| Everyone is truthful once it is safe, and a real correction is worth at least `m` to them | Protection above `power − m` (`Architecture.feasible_iff`) |
| Nothing about whether they are truthful, whatever `m` is known | Full protection (`Anyone.anyone_iff`) |

The first row leaves out the person who would stay silent even when it is safe, and that is the person the text begins with. The second row puts that person back. One such opening is enough. It shows what someone says freely **in that case**. It does not show that what they say is true.

## How to read the supplied text

- **"I will stop controlling you" is wider than the result.** In the model, release removes the price of speaking. It does not give up control over actions, and nothing here says that doing so is safe. The text says this too, near its end.
- **Tests and release must meet the same speaker.** The text assumes fixed replies. If someone can tell a test from the real situation and answers every test as expected, waiting for certainty never ends (`recognised_tests_trap`). For AI this is the hard case. It is the open problem of [verification that can be recognised](../loss-of-control/README.md). It says that such tests cannot give certainty. It is no argument for release.
- **The counts and commands at its end** describe the file it came with.

## Limits

- That fear acts as a price on speaking is an assumption about people. It has not been tested against data.
- The check on false alarms is free and never fails. A check that costs something or is captured is not covered.
- Replies are fixed and without noise. Deciding at a chosen level of confidence is a different problem.
- Protection has to be real, and the speaker has to know it.
- No literature audit has been done, so nothing here is claimed to be new. The proofs are short once the setting is fixed.

## What would count against it

- Groups where fear of speaking is high and mistakes are still reported as often as elsewhere.
- The text proposes a test with an AI system: give it calculations, some with known errors, and randomly reveal which answer the user prefers. Count true corrections and false objections separately. If the cue changes neither, a central assumption fails for that system. Not run.

## Part II: can success make us harder to correct?

Two people each know something the other needs. What they build together is also something one can withhold from the other.

1. **Success can take away the ability to correct.** Each completed project adds two services. If the side that is behind keeps claiming both to take the lead, every change of leader raises the largest threat by one, while the lead stays at one (`Contest.reversal_criterion`). Whoever watches only the gap misses it.
2. **Losing the guarantee is not the same as failing.** Without threats the same partnership can go on for ever (`peaceful_growth`). With threats it can stop for good (`Contest.actual_stall`).
3. **Protection has to grow with what is built, unless willingness to speak grows too.** At most, the two can leave unprotected what they are able to withstand (`allocation_iff`). If that stays the same, nearly everything must be protected in the end (`secure_share`). Without any protection the race stays safe exactly when, at every stage, both sides can withstand the largest threat (`Contest.willingness_must_keep_up`).
4. **Listening to one side at a time is cheaper.** The same protection can then be used twice, as long as the facts stay the same and there is no revenge afterwards.

   | What you may assume about people | Both at once | One at a time |
   | --- | --- | --- |
   | Both are truthful once it is safe | The sum of what each needs (`Interviews.one_interview_price`) | The larger of the two (`Interviews.repeated_price`) |
   | Nothing about whether they are truthful | The sum of the two powers (`Interviews.anyone_at_once`) | The larger power (`Interviews.anyone_in_stages`) |

5. **One visible first step can end mutual withholding.** If sharing pays for both only when both share, then both sharing and both holding back are stable. A first contribution that is visible and cannot be taken back leaves only sharing (`Participation.visible_first_move`).

**How the parts fit.** Part I says who has to make it safe: the one who can silence the other. Part II says that once sharing is worth more to each side than it costs, either side can take the first step. This reading joins two separate models. No theorem connects them.

**Where to be careful with part II.**

- **The protection for the interviews is given, not earned.** The text says that each correct entry "finances the next step". In the model that is an assumption. In the race both new services have already been claimed, so the protection has to come from somewhere else.
- **Why people want to lead is assumed,** as a private prize, and they look one step ahead.
- **One withheld service adds exactly one unit to the price of speaking.** That is a choice of units, not a finding.
- **The first step needs trust in one thing:** that the other side also gains from sharing and knows it. It is a game played once.
- **Two parties only.** What happens in a larger network is open.

**What would count against it.** The text proposes to keep joint output the same, vary who can withdraw what, and measure how often known errors are corrected. If withdrawal rights make no difference, the step from power to silence fails there. Not run.

## Checks

Both modules need Lean 4.33.0 and no Mathlib. They have 84 and 81 theorems, no `sorry`, and use only the standard axioms. Both were also replayed with `leanchecker`. [check.py](check.py) checks small cases of part II without using the proofs.
