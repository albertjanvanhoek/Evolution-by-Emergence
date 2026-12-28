# Power and correction

D124 to D128 · 28 December 2026 · [Dialogue](../../DIALOGUE.md)

- **Part I:** [The paradox of waiting for certainty](THE_PARADOX_OF_WAITING.md) · [Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PowerAndCorrection.lean)
- **Part II:** [Can success make us harder to correct?](CAN_SUCCESS_MAKE_US_HARDER_TO_CORRECT.md) · [Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/CollectiveCapacity.lean)
- **Part III:** [The need for verification](THE_NEED_FOR_VERIFICATION.md) · [Lean, checks](../../formalization/cumulative-accessibility/CumulativeAccessibility/Verification.lean) · [Lean, collaborators](../../formalization/cumulative-accessibility/CumulativeAccessibility/IndependentCollaborators.lean) · [Calculator](explore.html), to download and open in a browser
- **Part IV:** [Inside the world](INSIDE_THE_WORLD.md) · [Lean, exact](../../formalization/cumulative-accessibility/CumulativeAccessibility/EmbeddedObservers.lean) · [Lean, in numbers](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationBridge.lean)
- [Finite checks](check.py) for parts II to IV

**The four parts in short.**

1. Power that works through fear makes people silent, and then nobody can tell you that you are wrong.
2. Success can give people that power over each other, even while neither gets far ahead.
3. More voices help only as far as they are separate. An echo taken for a fresh look does harm.
4. A group that does not know that it shares one source stops listening to the one person who could correct it.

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

## Part IV: inside the world

Six people study the same photograph of a lamp and agree that it is on. A seventh has a poor view of the lamp itself. Is it worth asking her?

1. **Being finite is not what makes us fallible.** What matters is what can change in the world while everything we have stays the same (`Capacity.perfect_finite_observer`, `Capacity.free_external_bit`).
2. **A shared source has a limit.** However well the six read the photograph, it can no longer tell them whether the lamp went out since. All further study of it can add only so much (`Bridge.ceiling_bound`). Once they know it well enough, one look at the lamp is worth more than everything left in the photograph, even if she sees less sharply than they do (`Bridge.near_certainty`; `Bridge.near_certainty_any` for a source that errs more in one direction).
3. **Agreement leaves the truth open** exactly when everyone could be wrong in the reversed pattern (`Reports.mirror_iff`). Counting the votes again does not help.
4. **You may need someone who makes another person's correction usable.** In a chain of comparisons no member solves anything alone, and without any one of them the answer is lost (`Team.whole_team_iff`). Paying only whoever delivers the final answer rewards waiting.

### What if they do not know that they share a source?

This is an addition, and it joins parts III and IV. The text assumes that the group knows that all six read one photograph. Suppose they do not know, and take each reader for a separate look at the lamp. Points are as in the text: one point is 0.0001 of expected squared error.

| Readers who said yes | The group believes | Right would be | The seventh person seems worth | She is worth |
| --- | --- | --- | --- | --- |
| 1 | 70.0% | 70.0% | 71.01 | 71.01 |
| 2 | 84.5% | 82.0% | 28.03 | 35.44 |
| 3 | 92.7% | 87.1% | 7.54 | 20.54 |
| 6 | 99.4% | 89.9% | 0.06 | 13.56 |

At a price of 10 points the group turns her down from the third reader on, although she stays worth more than that. This is not a detail of the numbers. Take any price below what she keeps being worth. Once enough readers have agreed, the group turns her down at that price, and stays that way (`Unaware.stops_listening`). If she speaks anyway and says no, the group of six stays above 99%, where 85.6% would be right (`Unaware.after_six`).

The reason is general. **Whoever is nearly certain sees almost no value in any check, whether the certainty is deserved or not** (`Bridge.certainty_sees_no_value`). So the mistake protects itself. It does not only make the group too sure. It also makes the person who could show this look useless.

**What helps, in the model,** is to keep track of where each observation came from. The text proposes this as a practical step. This is a reason for it.

**What people do.** A [meta-analysis of 65 studies](https://journals.sagepub.com/doi/10.1177/1088868311417243) of group decisions (Lu, Yuan and McLeod, published online in 2011) found that groups mention far more of what everyone already knows than of what only one member knows. Groups in which the answer depended on such separate knowledge were eight times less likely to find it than groups in which everyone had all the information. Only the abstract was read here. It fits this picture and does not test this model.

**What was known before.** Point 2 is close to the data processing inequality of information theory: processing a signal [cannot add information](https://arxiv.org/abs/quant-ph/0011036) about what it came from. Point 1 rests on counting. Other parts may have precedents too; that has not been checked.

**Where to be careful with part IV.**

- **To "know" is meant very strictly here:** every other answer is ruled out. People can have good reasons to act long before that.
- **Her view has to stay informative** given everything the group has heard. If she has seen the photograph too, that may no longer hold.
- **The rates are invented,** and the table follows the path on which every reader says yes.
- **For AI this may be the ordinary case.** Models trained on much the same material are readers of much the same photograph. How much they share is a question for measurement. Nothing here measures it.

**What would count against it.** The text proposes to compare, on questions that are settled later, how much a group's estimates improve with one more reader of the old source and with one new source at the same cost. If the new source does no better even when the old one is well known, point 2 fails there. Groups that do not know that they share a source should also turn down good outside advice more often than groups that do. Not run.

## Checks

The six modules need Lean 4.33.0 and no Mathlib. `PowerAndCorrection`, `CollectiveCapacity`, `IndependentCollaborators`, `Verification`, `EmbeddedObservers` and `VerificationBridge` have 84, 81, 80, 54, 57 and 45 theorems, no `sorry`, and use only the standard axioms. All were also replayed with `leanchecker`. [check.py](check.py) checks small cases of parts II to IV without using the proofs. The calculator is the supplied one, unchanged.
