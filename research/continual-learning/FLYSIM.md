# Can a learner keep finding out when it is wrong?

**Evolution by Emergence · Working note · 15 December 2026**

In [EbE #181](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/181) the lead from keeping the first test eventually vanished because the other machine could catch up. The fly suggests a different experiment. Keep the world changing. Compare the value of one memory with the value of retaining the capacity to acquire and correct memories.

**A record can lose control of action while it is still stored.** If the record directed the learner toward its next observation, losing control can break the renewal of evidence. A second route to fresh evidence then matters.

[The finite calculation](README.md) implements a related comparison with explicit damage and repair. The observation rates, payoffs and damage process in that calculation are assumptions.

## Which part of the simulator learns?

I checked [FlySim at 47b7efd](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/README.md). The [CPU model](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/brain.py#L115-L148) and [GPU implementation](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/brain_warp.py#L69-L85) propagate spikes. The model [initializes weights from connectivity](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/brain.py#L164-L172). It also permits [externally controlled gain changes](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/pharma.py#L314-L332). I found no rule in these paths that makes a lasting synaptic change contingent on experience. Fixed weights still permit a transient internal state to affect later responses.

The [separate memory module](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/memory.py#L1-L28) keeps places, confidence and episodes. It can revise a belief and compete to control movement. The language model has a further route to action. A change in the behaviour of the whole machine leaves open which component carried the effect.

There is a complementary research route. [Shiu et al.](https://doi.org/10.1038/s41586-024-07763-9) model sensorimotor processing. [Huang et al.](https://doi.org/10.1038/s41586-024-07819-w) examine interactions between short- and long-term memory in flies. A [preprint by Daniel F. Asis](https://arxiv.org/abs/2611.09930) reports odour-specific conditioning and reversal in a whole-brain simulation with an added learning rule at connections from Kenyon cells to mushroom-body output neurons. This supports a test of plasticity in a different model. Acquiring a second association leaves open whether the first improved the ability to learn the second.

## A controlled counterfactual using the published logic

Suppose a hungry fly saw sugar four millimetres straight ahead in daylight. At the second observation keep the pose, hunger, sensory inputs, elapsed time and light identical across the two histories. Change only whether the sugar remains present. The fixture has no taste signal or obstacle. At a light level of 0.04, [perception](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/memory.py#L82-L109) gives sugar a visual range of $8(0.3+0.7\times0.04)=2.624$ mm.

| Second observation | Sugar remains | Sugar removed |
|---|---|---|
| Dim, 4 mm | Nothing seen. Location remembered. Memory wins the idle gate. | Nothing seen. Location marked missing. No memory bid. |
| Bright, 4 mm | Sugar seen. Location refreshed. | Nothing seen. Location marked missing. |
| Dim, 6 mm | Nothing seen. Location remembered. | Nothing seen. Location remembered. |

The distinction at 4 mm in dim light is supplied by the program. The [snapshot](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/app.py#L926-L940) includes the complete scene. The [absence check](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/memory.py#L226-L247) uses a separate 5.6 mm range for sugar and consults that scene directly. It does not apply the dimming factor. These are isolated updates with synthetic snapshots. No claim follows about which cues a real fly would have.

A testable requirement for an observation-based learner is

$$
M_{t+1}=U(M_t,O_{t+1},a_t,\epsilon_t).
$$

If the prior memory $M_t$, permitted observations $O_{t+1}$, action $a_t$ and random draw $\epsilon_t$ are identical, the resulting memories must agree. Here the two results disagree when permitted observations are restricted to the returned perception, pose, light and needs. To make the test interpretable, either include a separately justified absence sensor in $O$ or require that the remembered object would actually have been detectable at its old position before treating absence as evidence. Until then, a negative observation in this range cannot be credited to a learned inference.

## Three times for the same memory

The [memory update](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/memory.py#L212-L247) gives confidence $c(a)=2^{-a/90}$ at age $a$ in simulated seconds. The [proposal](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/memory.py#L273-L309) rounds urgency and confidence to two decimals **before** computing its bid. With a single remembered food source, maximum urgency and weight 0.5, the bid is $0.5\,\mathrm{round}(c(a),2)$. The [motor gate](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/cognition.py#L1803-L1830) favours an existing motor command on a tie. Assume no override, reflex, explicit order, redetection or disconfirmation.

| Event | Decision boundary | Approximate time | Snapshot check |
|---|---|---:|---|
| Loses to an ordinary motor command | Rounded confidence must exceed 0.70 to win | 45.39 s | Wins at 45, loses at 46 |
| Cannot submit an action even with an idle motor layer | Rounded confidence must be at least 0.24 | 188.03 s | Wins at 188, inactive at 189 |
| Entry deleted from the location map | Unrounded confidence below 0.08 | 327.95 s | Present at 327, absent at 328 |

The boundaries are $90\log_2(1/x)$ for $x=0.705,0.235,0.08$. Exact rounding ties and discrete update timing matter near a boundary. These are opportunities for direct control immediately after an update. Other components can still read the stored information. The food record can also be corrected much earlier on new evidence.

## A proposed model of continual learning

The following assumptions are mine. FlySim supplies the example action windows. It supplies **none** of the rates below.

Let $T$ be the time for which a fresh record can direct an action. While it can, let the next verified observation arrive at rate $\lambda>0$ per second, with exponential waiting times independent of past checks. Each verification establishes the current correct location and resets age to zero. If this route closes and there is no other exploration, the chance of renewing an observation before its influence ends is

$$
p=1-e^{-\lambda T},\qquad \Pr(N\ge n)=p^n,\qquad \mathbb{E}N=e^{\lambda T}-1.
$$

Here $N$ counts consecutive successful renewals before the first missed deadline. The formula follows by multiplying independent success probabilities and summing the geometric tail. For any finite positive $\lambda T$, an uninterrupted chain ends with probability one. Counting all renewals in a long chain as direct offspring of the first observation would confuse persistence with reproduction.

**Example.** Assume a mean waiting time of 30 seconds. At the 45.39-second window the mean chain has 3.54 renewals. At 188.03 seconds it has about 526. Both eventually break. A long finite run can give a misleading impression of permanence.

### Allow independent rediscovery and a changing world

Now let checks arrive at a baseline rate $\rho>0$ after the active window closes. A spontaneous discovery reopens the cycle. Let the true target move independently at rate $\mu$, each move invalidating the old location until a successful check. Assume every check can establish the new answer, even after a move. This is optimistic. Seeing that a source is missing can be much easier than locating it again.

In one interval between verifications, the expected active time $A$, active time with a correct record $C$, and total time $D$ are

$$
A=\frac{1-e^{-\lambda T}}{\lambda},\qquad
C=\frac{1-e^{-(\lambda+\mu)T}}{\lambda+\mu},\qquad
D=A+\frac{e^{-\lambda T}}{\rho}.
$$

For $0<a<T$ the probability of still waiting is $e^{-\lambda a}$. A correct active record also requires no relocation, adding the factor $e^{-\mu a}$. Integrate each probability up to $T$. After a missed deadline the extra wait has mean $1/\rho$. Over repeated independent cycles the fractions of time correct and active, stale and active, and inactive are respectively $C/D$, $(A-C)/D$ and $1-A/D$.

| Direct influence window | Correct and active | Stale and active | Inactive |
|---|---:|---:|---:|
| 45.39 s | 22.8% | 3.4% | 73.9% |
| 188.03 s | 78.6% | 19.5% | 1.9% |

Illustrative rates per simulated second are $\lambda=1/30$, $\rho=1/300$, $\mu=1/120$. Rows use rounded percentages. Longer influence increases both correct guidance and misplaced confidence here.

If correct action earns $b$ per second above baseline, stale action loses $\ell$ per second and each verification costs $k$, the long-run net benefit per second is

$$
V(T)=\frac{bC-\ell(A-C)-k}{D}.
$$

This model gives the system a reason to keep revising its beliefs after the first observation has lost every trace of influence. Its value depends on how quickly the world changes, what mistakes cost and whether the agent can regain access to evidence. Prices for building or preserving the checking machinery would have to be charged separately.

### When should a memory stop guiding action?

Differentiate the quotient while holding the rates and prices fixed. Since $D'=e^{-\lambda T}(1-\lambda/\rho)$,

$$
V'(T)=\frac{e^{-\lambda T}}{D}
\left[(b+\ell)e^{-\mu T}-\ell+
\left(\frac{\lambda}{\rho}-1\right)V(T)\right].
$$

The first two terms inside the brackets are the expected payoff from acting on a record of age $T$. The final term values the change in access to fresh evidence.

With equal checking rates, $\rho=\lambda$, and positive $b,\ell,\mu$, the optimum among these policies is $T^*=\log(1+b/\ell)/\mu$. The derivative changes sign from positive to negative there. With equal reward and loss, a record should guide action until its chance of still being correct falls to one half.

If following the record makes verification more likely ($\lambda>\rho$) and the process has positive net value, extending the window at that same threshold now **increases** net return. Even a doubtful record can be worth following when it takes the learner to a place where it can discover its own error. This prediction requires a genuine route to correction. A return to the old site that merely repeats the earlier assumption would violate the model.

## Proposed full-simulator experiment

Use the same changing resource schedule, initial reserves and random inputs in every branch. Keep sensory access identical at a given pose. Once action differs, the resulting differences in observations are part of the effect.

1. **Keep the record and the updating process.** Continue normally.
2. **Erase the record once.** Preserve the ability to reacquire and correct it. Count the initial cost of catching up.
3. **Freeze updating.** Start with the same record as the first branch. Allow ageing and movement, block only further calibration. Credit the saved costs. Compare later performance with the first branch.
4. **Separate choice from observation.** Replay a matched sequence of observations across the controllers. Compare with free movement to quantify how much the memory changes access to the next evidence.

Using the built-in memory-off switch as the sole control would confound this test. [The controller also changes which objects are visible to higher layers](https://github.com/pskeough/flysim/blob/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim/cognition.py#L1865-L1872). Use selective removal and check for other records in episodes, prompts, recent plans and the environment. A test of synaptic retention must isolate the simulated neural circuit from those channels and include an otherwise identical frozen-weight control.

With a predeclared net return $J_H$ over $H$ rounds, measure the effect of deleting one record and the effect of suppressing future corrections separately. Both differences should include the costs of keeping and using the selected mechanism. Include failures, using a fixed horizon and zero further harvest after death. A vanishing per-round cost of deleting one record can coexist with a strictly positive long-run cost of losing the updating process. To test second-order learning, also ask whether earlier training improves subsequent acquisition of a **new** relation at equal work after the old answer is removed.

## Reproduction and limits

The companion Python check gives the analytic numbers without a simulator. With NumPy and a checkout at the pinned revision it also runs the specific source definitions for perception, memory and arbitration, verifying each source file by SHA-256 first. The actuator is a recorder. The test supplies synthetic snapshots, fixes hunger to 0.85 and disables detours. It runs no brain, language model, MuJoCo dynamics or background threads. It checks logical availability of an action, leaving actual movement, sensory acquisition rates and survival for a separate experiment.

```sh
python3 flysim_check.py
python3 flysim_check.py /path/to/flysim
```
