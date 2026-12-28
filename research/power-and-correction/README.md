# Power and correction

D124 to D127 · 28 December 2026 · [Dialogue](../../DIALOGUE.md)

- **Part I:** [The paradox of waiting for certainty](THE_PARADOX_OF_WAITING.md) · [Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PowerAndCorrection.lean)
- **Part II:** [Can success make us harder to correct?](CAN_SUCCESS_MAKE_US_HARDER_TO_CORRECT.md) · [Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/CollectiveCapacity.lean)
- **Part III:** [The need for verification](THE_NEED_FOR_VERIFICATION.md) · [Lean, checks](../../formalization/cumulative-accessibility/CumulativeAccessibility/Verification.lean) · [Lean, collaborators](../../formalization/cumulative-accessibility/CumulativeAccessibility/IndependentCollaborators.lean) · [Calculator](explore.html), to download and open in a browser
- [Finite checks](check.py) for parts II and III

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

## Part III: independent collaborators

When does it pay to help someone else see and speak for themselves?

### Can we be wrong together?

You ask someone to check, and they agree. If you both read the same clock, you have learned little about the clock.

- **A check helps when it can tell the answers apart.** Take everything the group already knows. If a report is then more likely under one answer than under the other, it lowers the expected error of the group's estimate (`gain_iff`). It can do that by making the group less sure.
- **Doubt does not run out, but its price does.** If every report could be wrong, doubt never disappears (`finite_uncertainty`). Still, one question can only pay for so many checks (`budget`). New questions renew the need.
- **How far you move matters as much as whether you ask.** This is an addition. The text assumes that the group knows what a report is worth. Suppose it does not, and moves its estimate too far or not far enough by the same factor whatever the answer. Then a useful report helps as long as the group moves **in the right direction and less than twice as far as it should** (`helps_iff`). Moving too little is safe. Moving more than twice as far is worse than not asking.
- **An echo taken for a fresh look always does harm** on average (`echo_harms`). Even real information can do harm. In the example, C repeats A half of the time and is taken for independent: asking still helps. If C repeats A three times out of four, asking makes the group worse off, although C does add something (`Example.overtrust`).

People make this mistake. In experiments, [many treated related signals as if they were independent](https://www.iza.org/publications/dp7372) and their beliefs swung too far (Enke and Zimmermann, published in 2019 in the Review of Economic Studies; only the abstract was read here).

So a rule of thumb: if you do not know how independent a second opinion is, let it move you less.

### How many separate voices are enough?

1. **A new voice counts when it tells apart what the others cannot.** Take any two worlds that need different answers and count the separately controlled reports that differ between them. The answer survives `r` missing and `f` false reports exactly when that count is always above `r + 2f` (`Evidence.recovery_iff`).
2. **Independence is about who can change or stop a report.** Two sources under one owner count as one (`Evidence.merge_exact`). Many sources behind one gate are lost with that gate (`Routes.common_gate`).
3. **Fear hides itself, and that has a price.** This joins parts I and III. When someone is frightened, silence reads as "nothing is wrong", so nobody knows that a report is missing. Fear only turns an alarm into silence, never the reverse. So it costs at least as much as a missing report and at most as much as a false one. The exact condition: between any two worlds with different answers, more witnesses must raise the alarm in one of them and not in the other than there are frightened ones (`Fear.survives_fear_iff`).
   - **A plain alarm is sturdy.** If the only question is whether something is wrong, one more witness than there are frightened ones is enough (`Fear.alarm_survives_iff`).
   - **Where silence is also an answer, fear costs more.** The three observers of the two devices can lose one report they know is missing. They cannot lose one to fear (`Fear.three_do_not_survive_one`). Five can (`Fear.five_survive_one`).
4. **Spread knowledge evenly.** What survives the worst single withdrawal is also what the best-informed member can still learn from the others (`Specialists.retained_iff`). Cheaper independence favours at least as many members (`Specialists.cheaper_means_at_least_as_many`).
5. **More members can make misuse pay.** If the gain from misuse is fixed and only the person harmed responds, smaller members have less to withhold. One more person responding repairs it in the example (`Incentives.fourth_member`).
6. **That response has a double edge.** If it can also be set off by a correction, it is a price on speaking, as in part I. It must then be strong enough to deter misuse and weak enough not to silence. Both are possible exactly when correcting is worth enough to the speaker (`Incentives.response_window`).
7. **Two can have a reason to pay a third.** Each gains from the third's own view, and together they can cover a cost that neither would pay alone. Nobody can start it alone (`Training.cofinance_iff`, `Training.no_start`).

**What joins the three parts.** Safety and independent voices can partly replace each other. Part I says that one fully safe opening is enough. Part III says that enough independent voices are enough even when some are not safe.

**What was known before.** That free information cannot hurt on average, if one updates correctly, is a result of Savage and Good ([Graves 1989](https://www.cambridge.org/core/journals/philosophy-of-science/article/discussion-the-total-evidence-theorem-for-probability-kinematics/206A0FCB3AB8BB86C2F14E783234F891) states it in the abstract). The conditions in points 1 and 3 are known from the theory of error-correcting codes. Blaum's [short course](https://arxiv.org/abs/1908.09903) (problem 1.1.3) states that the first is sufficient. The second is the condition for errors that go one way only ([Grassl and others](https://arxiv.org/abs/1310.7536), theorem 1.2). The supplied text mentions none of these. What differs is that only worlds with different answers need to be told apart, and that fear is the reason why reports go missing. Other parts may have precedents too; that has not been checked.

**Where to be careful with part III.**

- **Separate control is not separate error.** Witnesses with the same blind spot can all be wrong together. For AI this matters: several assistants from one model family may share their mistakes. Their agreement is then partly an echo, and should move the reader less.
- **The value of a check depends on what the group wants.** In the text's example C cannot change the verdict, only how sure the group is. A group that only wants a verdict has no reason to pay C (`Example.same_verdict`).
- **The chances are taken as known.** Someone has to estimate how good a check is, and that estimate needs checking too.
- **Someone has to decide what counts as misuse.** The text assumes that a correction never sets off the response. Point 6 shows what is at stake if that fails.
- **The gain from misuse is fixed.** If it shrinks with what is shared, more members need not make misuse pay (`Incentives.limited_exposure`).
- **The results about fear keep one promise from part I:** people are truthful once it is safe.
- **All facts are distinct, fresh and worth the same** in points 4 and 5.

**What would count against it.** The supplied package proposes to keep the task and the number of observations the same, vary who controls the sources and the routes, and measure how often a decision can still be corrected after a source disappears. If control makes no difference, the count in point 1 measures the wrong thing. It also proposes to record a group's estimates before and after each report, and to compare their errors on cases that are settled later. If estimates get better after echoes, the first half is wrong. Not run.

## Checks

The four modules need Lean 4.33.0 and no Mathlib. `PowerAndCorrection`, `CollectiveCapacity`, `IndependentCollaborators` and `Verification` have 84, 81, 80 and 54 theorems, no `sorry`, and use only the standard axioms. All were also replayed with `leanchecker`. [check.py](check.py) checks small cases of parts II and III without using the proofs. The calculator is the supplied one, unchanged.
