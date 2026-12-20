# Structural epistemic dynamics: networks changing networks

**13 December 2026. Status: proposed modelling abstraction, not a result, a Lean formalization, or a validated account of human relationships.** This note records a discussion about relational epistemic harm and extends it to interacting adaptive networks. Its purpose is to make a subsequent model possible, not to stipulate its findings.

## 1. Starting point

Two individuals exchange information about the world and each other, select what to share and when, and may expose or sustain each other's errors. Harm need not involve physical or overt verbal aggression. Withholding relevant evidence or obstructing correction can leave another individual making decisions on a false account. Conversely, withholding can protect privacy or safety, and disagreement can be productive.

The author adds two crucial points:

> the worldmodel has a two way relation with reality - as the observation is not neutral - the worldmodel paints also the reality the world model observes. That is why two models can tell a very different story about the same events

> I like to create a model in which the dynamic is between networks with intenarnal structure - where structure can change structure. As the feedback loop ought to be in the structure of the networks.

The first point has two distinct mechanisms: existing structure shapes what is sampled and how it is interpreted; action also changes what subsequently happens. The second point requires more than agents with a belief variable and an externally assigned tendency to learn. The capacity to observe, interpret, communicate, act and revise must depend on retained organization, and interaction must be able to change that organization.

**Working proposition:** the structure of a learning network determines which feedback it can acquire, propagate and retain; feedback carried by interactions can in turn change that structure, including the routes by which future feedback arrives.

This is a candidate architecture, not a claim that every network learns, that feedback improves its models, or that all such processes reduce to synaptic weight changes.

## 1a. The forward evolution of structure

The author further clarifies:

> But what we have is a forward loop in structure, which creates structure, which creates structure. Which means there is an evolution in structure - and there must be stable and less stable structure. etcetera

The primary object is the forward history of organization, not a feedback controller with a belief state. Existing structures, together with accessible inputs and resources, give rise to structures that can participate in producing further structures. Feedback is a causal process inside that history; consequences at one time affect later organization. The epistemic case is a specialization in which some of the organization supports inference and testing.

### Generativity, inheritance and differential persistence

Let \(S_t\) denote retained organization at the chosen boundary (one network or a collective). A general transition kernel is

\[
S_{t+1}\sim \mathsf{T}(\cdot\mid S_t,E_t,K_t,C_t,b_t),
\qquad
\mathcal{A}_t(S_t)=\operatorname{supp}\mathsf{T}(\cdot\mid S_t,E_t,K_t,C_t,b_t).
\]

For a finite model, \(\mathcal A_t\) is the set of one-step successors with positive probability. Accessibility depends on the environment and resources, not just the graph. For continuous models use an appropriate reachable set or probability of reaching a neighbourhood. A structure may change the probability of a successor or make a previously inaccessible successor possible. Longer-horizon accessibility must propagate the joint state.

Distinguish generation (organization makes candidate organization possible), retention (products remain available), and use (products become inputs, tools, channels or constraints on subsequent generation). These operations need not be disjoint or sequential. If \(S=(X,\Gamma)\), where \(X\) are available structures and \(\Gamma\) their realized generative mechanisms, a transition can change both \(X\) and \(\Gamma\). A fixed microscopic transition law is compatible with evolving effective generators. No change of physical law is required.

A small witness: suppose the only allowed combinations are \(a+b\to c\) and \(c+d\to e\), with \(a,b,d\) initially available. If the first operation generates a retained \(c\), the second becomes accessible; if \(c\) cannot be generated or retained until the second operation, that route to \(e\) is unavailable. This is a conditional example, not a proof of open-ended accumulation. General histories branch and recombine. Record causal enabling dependencies rather than treating temporal succession as parentage.

### What is stable?

Specify a unit \(m\) (motif, relation, function or recurrent process), a detection criterion \(\phi_m(S)\), a perturbation distribution, boundary and timescale. Define

\[
\tau_m=\inf\{k\geq1:\phi_m(S_{t+k})=0\},\qquad
P_m(h)=\Pr(\tau_m>h\mid\phi_m(S_t)=1).
\]

This measures uninterrupted persistence under the chosen criterion. Recovery, recurrence, robustness and reproduction into other carriers require distinct measurements. A dynamic pattern can persist while its components change; an exact graph can remain unchanged while its function is lost. Stability is not the absence of structural change. Differential persistence compares \(P_m(h)\) for variants under matched conditions. Selection requires variation and differential contribution to subsequent organization; persistence bias and differential reproduction are distinct routes. The model permits but does not guarantee variation or differential stability. Equal stability is a valid null case.

| Property | Question |
|---|---|
| Persistence | Does the structure or process remain available? |
| Generativity | What new structures, functions or routes does it make accessible, at what cost? |
| Correctability | Can relevant errors still be detected and revised? |
| Epistemic performance | Does it improve inference or action on independently assessed tasks? |

A stable structure can be sterile; a short-lived structure can be a necessary scaffold; a generative structure can spread errors; an accurate structure can be expensive to maintain. There is no general monotone ordering of these properties. Stability in a present niche does not guarantee stability under change. Stability can be collective: structures may maintain one another in a cycle without being independently stable. The resource ledger must include supporting processes.

### Consequence for research

First investigate what the networks generate and retain, before labelling any transition learning. Measure survival curves of identifiable motifs or functions, descendants and recombination, retained capacity after activity reset, conditional accessibility with and without an enabling structure, and full maintenance and generation costs. Targeted removal or replacement, with sham controls and matched resources, can distinguish causal enabling dependencies from temporal succession. Include transient scaffolds and stable but unproductive organization as controls. Compare with a fixed effective generator under matched capacity; a model whose successor structure is fully pre-scripted has not demonstrated endogenous generative dynamics.

Then investigate epistemically constructive or destructive interactions. An inaccurate account may be structurally stable because its surrounding network regenerates it or because correction pathways disappear. A corrective procedure may become a retained generator of future corrections. The unit that persists may be a pattern distributed across people, tools and records.

This connects to the EbE vortex: a retained product becomes parent material and can change what can be tried next. A vortex turn additionally requires paid-for gains in slack and accessibility as specified in the core. Structural succession alone proves neither learning nor cumulative progress; selection alone proves neither accuracy nor self-financing. Whether these properties arise together is the research question.

## 2. Epistemic distinctions

| Object | Role |
|---|---|
| Reality | What occurs, including the physical networks and their interactions. It is not identical to any account of it. |
| Observation | A partial record or signal obtained through a sampling and measurement process; not necessarily an unbiased record. |
| World model | The retained organization insofar as it supports inference about the world, together with relevant current state. The whole network need not be a world model. |
| Narrative | An account produced from observations, retained organization and present state; not a direct copy of reality. |
| Epistemic commons | Shared or accessible records, methods, references, contributors and correction routes. It can contain errors and contested accounts. |
| Action | A network output which can alter the environment, other networks, or access to the commons. |

Reality is not outside the universe of networks. For modelling convenience, partition the joint system into focal networks and the remainder of their environment. The partition is a modelling choice, fixed for each experiment. The actions of one network are real events for another. Reality remains independent of the *truth of the claims* made about it, not independent of causal intervention.

Two networks may observe different aspects of one event, attach different meanings, and report different accounts sincerely. Some aspects (e.g. their own experience) may be distinct facts, not contradictions. The Room applies to claims that exclude one another under a common scope, not to all differences. Agreement is neither necessary nor sufficient for accuracy. Shared evidence need not be agreed interpretation.

## 3. First abstraction: interacting adaptive networks

Use discrete time initially. Let the full configuration be

\[
Y_t=(E_t,N_{1,t},\ldots,N_{n,t},K_t,C_t).
\]

- \(E_t\): environmental state outside the focal networks, including exogenous event variables.
- \(N_{i,t}=(G_{i,t},\theta_{i,t},x_{i,t},b_{i,t})\): graph, retained parameters, fast activity, and resources of network \(i\).
- \(G_i=(V_i,A_i)\): directed, possibly typed graph; \(A_i\) is its adjacency structure; weights, gates and local plasticity parameters are in \(\theta_i\). A fixed graph with mutable weights is already a changing effective structure.
- \(K_t\): inter-network and environment-facing links, including their direction, accessibility, capacity and cost. A link can be present without being usable.
- \(C_t\): shared records, tools and methods, with provenance and access rules. These may themselves be implemented by networks; do not count their physical carriers twice.

Write \(Z_i=(G_i,\theta_i)\) for retained structure, distinct from transient activation \(x_i\). A retained change is defined relative to a declared timescale and reset protocol; external memory and a maintainer may belong inside the focal boundary if they carry the capacity. No assumption of permanent individual identity is needed.

At this level the previous black-box model becomes:

\[
\begin{aligned}
q_{i,t}&=Q_i(Z_{i,t},x_{i,t},K_t),\\
o_{i,t}&=H_i(E_t,C_t,q_{i,t},K_t,\epsilon_{i,t}),\\
s_{i,t}&=S_i(Z_{i,t},x_{i,t},o_{i,t}),\\
m_{i,t}&=\operatorname{Route}_i(K_t,s_{1,t},\ldots,s_{n,t},C_t,\nu_t),\\
x^+_{i,t}&=D_i(Z_{i,t},x_{i,t},o_{i,t},m_{i,t}),\\
a_{i,t}&=P_i(Z_{i,t},x^+_{i,t}),\\
(E_{t+1},C_{t+1},K_{t+1})&=F(E_t,C_t,K_t,a_{1,t},\ldots,a_{n,t},\xi_t).
\end{aligned}
\]

Here \(q\) selects what to inspect; \(o\) is the sampled signal; \(s\) an emitted report; \(m\) incoming messages; \(x^+\) integrated activity; \(a\) an action. Noise terms need not be independent unless declared. Messages are generated before receipt in this schedule, preventing instantaneous circularity. Delays, asynchronous updates and other schedules are legitimate variants. Access to a record is not equivalent to observing it; observing it is not equivalent to interpreting it correctly.

A feedback signal \(f_{i,t}\) can arrive through local sensors, consequences of action or another network, including delayed consequences. Define

\[
\begin{aligned}
f_{i,t}&=J_i(Y_t,Y_{t+1}^{-},a_{i,t},m_{i,t},\zeta_{i,t}),\\
Z_{i,t+1}&=U_i(Z_{i,t},x_{i,t},x^+_{i,t},f_{i,t};b_{i,t}),\\
x_{i,t+1}&=T_i(Z_{i,t+1},x^+_{i,t},f_{i,t}).
\end{aligned}
\]

\(Y_{t+1}^{-}\) contains the updated environment, commons and links, but the focal networks' pre-plasticity structure and integrated activity; this avoids defining feedback through a future structure that itself needs the feedback. \(J_i\) must use accessible channels only, not simulator truth. Resources update by an explicit ledger (section 8).

The model-dependent sampling and interpretation appear in \(Q_i,H_i,D_i\); action-dependent changes to reality in \(P_i,F\); structure-dependent feedback and revision in \(J_i,U_i\). This notation alone does **not** solve the author's requirement: arbitrary black-box functions could hide the entire mechanism. The next section states a concrete implementation constraint.

## 4. Put the feedback loop inside the network

An illustrative substrate is a directed recurrent weighted network with sensor, message, feedback and action ports. Ports are boundary interfaces, not fixed psychological traits. For a first implementation, each agent can have the same topology and local update rules, different initial weights and histories. Let fast microsteps \(k\) within time \(t\) be

\[
x_i^{k+1}=\sigma(W_i x_i^k+B_i u_i^k),\qquad
y_i^k=P_i^{out}x_i^k.
\]

\(u_i^k\) contains accessible sensor and message signals and, in feedback phases, feedback inputs. \(W_i\) is a masked weighted adjacency matrix. Output coordinates may control attention, messages, action, access requests or revision gates. Different functions need not occupy distinct modules; the port partition is just a convenient test design.

A minimal local structural update candidate is

\[
\begin{aligned}
e_{i,uv}^{k+1}&=\lambda e_{i,uv}^k+x_{i,u}^{k+1}x_{i,v}^k,\\
d_{i,u}^{k+1}&=\sigma_d\left(\sum_v D_{i,uv}d_{i,v}^k+
                     (B_i^f f_i^k)_u\right),\\
w_{i,uv}^{k+1}&=\Pi\left[(1-\delta)w_{i,uv}^k+
                  \eta\,d_{i,u}^{k+1}e_{i,uv}^{k+1}\right].
\end{aligned}
\]

Here \(v\to u\) is a directed edge, \(e\) an eligibility trace, \(d\) a propagated modulatory signal, \(\Pi\) a bounded projection and \(\lambda,\delta,\eta\) declared parameters. Feedback signals may be signed; saturation and noise are permitted. These equations are illustrative local credit assignment, not a learning guarantee or a neuroscience claim. Feedback may reward the wrong thing.

The graph \(D_i\) and its input routes belong to the network's retained organization. They must be exposed to modification too if the model is to study learning to learn or loss of the ability to learn. For example, include modulatory units and their edges in the same graph with their own eligibility traces and apply a declared local update to those edges; use pre-update values throughout a microstep. In a first implementation a fixed physical plasticity rule can be used, but its effective response must vary with the changing routes, gates, eligibility and activities. If feedback input is always broadcast unchanged to every edge by a privileged controller, the central proposed mechanism is bypassed.

Optional extension: activate a candidate dormant edge when a local activity/feedback condition and available resources permit it; prune edges by a declared local criterion and debit their maintenance cost. Treat actual additions/deletions separately from changes in weight. Changes in the graph of communication and commons access can also be retained. Do not prescribe gates called honest, toxic or correctable; infer those properties from measured behaviour and the availability of correction routes.

The same current signal can then produce different updates in two networks, and different histories in one network can change which future signals lead to updates. That is the structural feedback hypothesis in operational form. Structure changes structure by causal signals and local dynamics, not by magically transmitting a graph from one learner to another.

## 5. The three coupled loops

\[
Z_i\longrightarrow(q_i,o_i,x_i^+)\longrightarrow f_i
   \longrightarrow Z_i'
\]

\[
Z_i\longrightarrow a_i\longrightarrow E'\longrightarrow
     o_j\longrightarrow f_j\longrightarrow Z_j'
\]

\[
Z_i\longrightarrow s_i\longrightarrow K,C\longrightarrow
     m_j\longrightarrow f_j\longrightarrow Z_j'.
\]

The first loop is observation, interpretation and retention. The second is action-mediated coupling through reality; the third is informational coupling through messages and shared resources. Both directions exist for each pair but need not have equal strength, cost or reliability. A report is also an action in the full system; the distinction here is analytical.

A fourth, slower loop is possible: changes in \(Z_i,K,C\) alter the mechanism of the three loops themselves. Feedback has changed the channels through which future feedback can travel. A network may increase its capacity for correction, or learn to prevent it. Neither is guaranteed.

## 6. A small witness, not evidence for the theory

To see the distinction from a fixed learning coefficient, consider two parallel sensor routes to a scalar prediction \(p\): a social route \(s\) and a checkable route \(r\), with nonnegative effective feedback gates \(g_s,g_r\). Let \(p\) lie in \([0,1]\).

\[
p'=(1-\eta(g_s+g_r))p+\eta(g_s s+g_r r)
\]

with \(0\leq\eta(g_s+g_r)\leq1\). Suppose a previously received signal changes the retained gate \(g_r\) from 1 to 0; a different history leaves it at 1. Such a gate could be an edge weight updated by local modulation; this witness prescribes its two states, not the dynamics that create them.

With \(p=1,s=1,r=0,\eta=1/2,g_s=1\), the first configuration yields \(p'=1\); the second yields \(p'=1/2\). Both see the same inputs but differ in their effective correction capacity. If \(r\) is the only discriminating signal for a false claim, sealing its route prevents this correction under this update rule. If another route opens, that conclusion no longer follows.

This example establishes only algebraic possibility. It does not show that the gate closure emerges from interaction, is profitable, persists, or is malicious. Those are questions for the model. A structurally open gate can also pass false evidence; openness is not accuracy.

## 7. When two accounts become incompatible

A thinks B cannot be trusted. A's behaviour changes; B responds by withholding more. A's observation of withholding may now be accurate, but A's explanation (B would withhold regardless of A's actions) may be wrong. Both networks may become confident in accounts that omit the other direction of causation. The feedback can strengthen the structures that select or interpret subsequent evidence.

For a minimal simulator, hold an initial event and its truth fixed, then allow actions to affect subsequent events. Distinguish:
- the accuracy of reports about the initial event;
- prediction of subsequent behaviour under the observed policy;
- prediction of behaviour under a different policy or intervention;
- the ability to recover from error when discriminating evidence becomes accessible.

A model that predicts the world it has helped create may be well calibrated under its current policy and still fail under interventions. Predictive fit is not causal identification. Causal claims need independent variation, interventions or justified identifying assumptions. Two worlds can be observationally indistinguishable under a given policy.

## 8. Learning, harm, and costs: distinguish the quantities

Structural change is adaptation; it is not necessarily epistemic learning. For a declared distribution of tasks, measure whether retained change improves ability to infer, predict or act under independently assessed conditions. A probe must be administered after a declared activity reset to distinguish retained capacity from temporary state. External memory counted inside the system must not be reset away.

For a binary fact with true value \(r\), use Brier loss \((p-r)^2\); for categorical facts use a proper score with conventions fixed before testing. Compare before/after on paired, held-out tasks and report uncertainty across seeds. Evaluate dynamic facts at the correct time, and do not conflate better performance from an easier environment with improved capacity. Score behaviour under a fixed reference policy and separately under realized actions. The simulator may see truth for scoring; the learners must not receive it unless through specified evidence channels.

For one retained network configuration \(Z\), define a scoped correction probe score

\[
\mathcal{C}(Z;\mathcal{P},h,B)=
\Pr_{\mathcal{P}}\{\text{a planted consequential error is detected and revised within }h
                       \text{ at cost }\le B\}.
\]

The probe distribution \(\mathcal{P}\) includes discriminating and misleading feedback and inconclusive cases; report false revision, detection and revision separately. This is a finite empirical measure, not the formal anchor-safety property. Audit causal paths from informative input to possible revision, including alternatives. A route may be present but ineffective; a failed finite probe does not establish impossibility.

A candidate measure of induced epistemic harm is the increase in the recipient's expected loss or reduction in correction capacity under an interaction policy compared with a declared feasible comparator. For instance,

\[
H_{j\to i}(h)=\mathbb E[L_i(t+h)\mid do(\pi_j=\pi)]
             -\mathbb E[L_i(t+h)\mid do(\pi_j=\pi_0)] .
\]

Use matched exogenous seeds or a justified causal design; specify what other policies are held fixed and what is allowed to respond. Positive values indicate damage relative to that comparator on that outcome, not wrongdoing. Report correction capacity and downstream decision loss separately. A counterfactual choice of comparator can determine the sign. Agreement between models, distance between representations (which may have different coordinate systems), and confidence are not substitutes for accuracy.

**Relational epistemic harm:** impairment of another's ability to develop, test or revise their understanding of reality through interaction. It may involve introducing false information, withholding relevant evidence, allowing avoidable error to persist, or obstructing independent checking. Calling an omission misconduct additionally requires a justified scope of informational dependency, feasible sharing and consideration of privacy, safety and costs. Neither the dynamics nor the loss score alone settles that scope. Honest error, disagreement and protective withdrawal are not automatically harmful conduct. Physical and verbal aggression can also impair these mechanisms; this is a distinction of mechanism, not disjoint categories of abuse.

**Epistemically healthy interaction:** preserves or strengthens the capacity to investigate and correct models where networks depend on one another, without requiring agreement or compulsory continued contact. This is a functional proposal, not a clinical classification.

Connect to the EbE ledger without assuming a vortex:

\[
b_{i,t+1}=b_{i,t}+I_{i,t}-M_{i,t}-S_{i,t}-V_{i,t}-U_{i,t}
                +\sum_j(T_{ji,t}-T_{ij,t}).
\]

Here \(I\) is resource uptake or creation within the boundary, \(M\) maintenance, \(S\) sampling and communication, \(V\) verification, \(U\) structural updating, and \(T\) explicit transfers (not the functions of section 3). Choose common units or keep separate resource dimensions. Count an internal transfer once on each side so it cancels in the whole. Include the commons and its maintainers in the ledger if within the study boundary. No free unlimited computation or evidence. A resource constraint can suppress updates; distinguish this from deliberate obstruction. Learning becomes self-financing only if retained changes generate later net savings or gains that cover their full costs and permit further search; compare discounted cumulative costs and task opportunities to a matched alternative. A benefit to one network may be paid for by another. No such inequality is guaranteed here.

## 9. Candidate research programme (not a frozen brief)

Start with two small recurrent networks, a controlled external event, a checkable but costly record, and a simple action-dependent subsequent state. Start with fixed node count and learnable effective connections. Give both networks the same available physical learning rule. Let the learned structure determine the use of channels. Add structural growth only when necessary.

Compare matched architectures and budgets:
1. frozen structure (fast activity only);
2. adaptive predictive weights with fixed observation and feedback routes;
3. adaptive predictive weights and adaptive observation/communication/feedback routes;
4. the third condition with independent checking available or removed.

Where possible match initial capacity, parameter count, training exposure and total computational cost; add controls for extra capacity and unequal evidence access. Randomize interventions on learned routes after training, and compare effects with sham edits. Separate observation-selection feedback from action-mediated changes using replay or interventions. Hold one mechanism fixed at a time; include honest disagreement, correct convergence, false convergence, unresolvable cases, protective disengagement and a reliable independent record. Include misleading feedback and cases where withholding protects against it. Log network states, weight changes, active routes, messages, provenance, observations, actions, outcomes, costs and seeds.

Potential outcomes (hypotheses, not premises):
- interaction can change the recipient's retained structure and future response to the same evidence;
- adaptive feedback routes may allow self-reinforcing errors or improved correctability not explained by changed predictions alone;
- independent discriminating evidence can help where an effective route to revision exists, but need not help if it is blocked;
- maintaining correction may save resources over time, but may be too costly or unnecessary in particular environments.

Evidence against the added structural hypothesis would include a capacity- and budget-matched fixed-route model explaining the same histories, intervention responses and held-out correction outcomes, or an adaptive model in which learned feedback routes have no causal effect under targeted interventions. A model that achieves the outcome only by a manually assigned trust, honesty or obstruction parameter has not demonstrated emergence of that mechanism. A negative result in one small architecture does not refute all adaptive networks.

Before any substantive run, have a different modeller choose the architecture and freeze task distributions, estimands, controls, thresholds, failure criteria and analysis. This note exposes the hypotheses; it must not be substituted for the phenomenon-first [incompatible accounts brief](../incompatible-accounts/BRIEF.md) or given to its blinded modeller before design freeze. No experiment is commissioned by this note.

## 10. Place in EbE and open issues

This note extends, rather than replaces:
- [CORE.md](../../CORE.md): capacity as configuration, feedback plus retention, vortex and dependency.
- [World models](../world-model/WORLD_MODEL.md): scope, evidence not fixed by the claim, calibration, collective combination and correctability. A model-dependent experiment can be informative; evidence need not come from another person, and an external message can be an echo.
- [Health of intelligence](../health-of-intelligence/README.md): correction integrity, resources and health of the commons.
- [Incompatible accounts](../incompatible-accounts/BRIEF.md): phenomenon-first study, with a record and distinct outcomes for accuracy, uncertainty and cooperation.
- [Learning decomposition](../discovarianism/LEARNING_DECOMPOSITION.md): candidate processes of learning. The present architecture is a place to investigate these, not a proof of their number, independence or sufficiency.

**Where the assistant is unsure or disagrees:** the network equations are an illustrative choice, not uniquely required by the author's idea. It is open how much structural plasticity is necessary; fixed topology with learned state or external memory could reproduce the phenomena at a different boundary. It is open how to define structure across scales, identify causal effects with latent states, and distinguish protection from destructive sealing without assigning moral traits. A graph may be connected while its dynamics erase informative signals. A finite correction probe cannot prove indefinite correctability or persistence. The local update is not derived from energy balance and may fail even elementary tasks. The link to the vortex is a question about paid-for retained gains, not a result. The abstract architecture also does not establish obligations beyond actual dependency or prove that a particular relationship should continue. No outside literature audit or independent review of this proposal has been done; related adaptive networks, active sensing, learning rules and causal feedback should be audited before novelty is claimed.

The next step is a small independently designed model, not to add these equations to the checked core. The decisive question is whether changing the routes of feedback changes future learning capacity under controlled conditions, with benefits and costs accounted for.
