# Power and correction

D124 · 28 December 2026 · [The paradox of waiting for certainty](THE_PARADOX_OF_WAITING.md) · [Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PowerAndCorrection.lean) · [Dialogue](../../DIALOGUE.md)

**Someone who wants certainty before making it safe to speak may wait for ever.** In the model, the only sure way to learn what anyone would say without fear is one opening in which speaking carries no price.

## The argument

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

## Checks

The module needs Lean 4.33.0 and no Mathlib. It has 84 theorems, no `sorry`, and uses only the standard axioms. It was also replayed with `leanchecker`.
