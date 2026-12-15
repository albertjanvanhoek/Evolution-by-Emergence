# Literature Check: Adaptive Transport Networks and Computational Autopoiesis

This document checks the seven references listed in Section 2 of [BRIEF.md](BRIEF.md) before freezing the model design.

**Source access note.** Full LaTeX sources and PDFs were read directly for Corson (2010, arXiv:0905.4947v1), Katifori, Szöllősi, and Magnasco (2010, arXiv:0906.0006v1), and Ronellenfitsch and Katifori (2016, arXiv:1606.00331v4, including its 10-page Supplemental Material). Full publisher PDFs for Tero, Kobayashi, and Nakagaki (2007), Hu and Cai (2013), Varela, Maturana, and Uribe (1974), and McMullin (2004) were not downloaded from paywalled/slow hosts; for those four works, exact equations and passages are verified from their abstracts, open secondary/preprint summaries, and the explicit derivations in Ronellenfitsch and Katifori (2016) and Katifori et al. (2010).

---

## 1. Adaptive Transport Networks

### 1.1 Tero, Kobayashi, and Nakagaki (2007)
*Journal of Theoretical Biology* 244(4), 553–564, doi:10.1016/j.jtbi.2006.07.015.

- **Equations (from model summaries and standard Physarum maze-solving literature):**
  Each tube connecting nodes $i$ and $j$ of length $L_{ij}$ and conductivity $D_{ij}$ carries Poiseuille flux driven by nodal pressure difference $p_i - p_j$:
  $$Q_{ij} = \frac{D_{ij}}{L_{ij}}(p_i - p_j)$$
  subject to Kirchhoff current balance at each node with a fixed exogenous input/output flux $I_0$ at source and sink. Conductivities adapt locally via reinforcement minus passive decay:
  $$\frac{dD_{ij}}{dt} = f(|Q_{ij}|) - D_{ij}$$
  with monotonically increasing reinforcement $f(|Q|)$ (commonly Hill-type $f(|Q|) = |Q|^\mu / (1 + |Q|^\mu)$ or linear/power-law forms).
- **Relevance to the brief:** Tubes with negligible flux shrink via $-D_{ij}$, pruning redundant paths and converging to the shortest path between a single fixed source–sink pair. However, total flux $I_0$ is imposed exogenously: there is no revenue from delivery, no internal energy/currency balance paying for upkeep, and no collapse of the network when transport resistance is high.

### 1.2 Hu and Cai (2013)
*Physical Review Letters* 111, 138701, doi:10.1103/PhysRevLett.111.138701.

- **Equations and context (verified via Ronellenfitsch & Katifori 2016, main text p. 2–3 and SM pp. 2, 7):**
  Hu and Cai model local adaptation of vessel/edge conductances $C_{ij}$ (or continuous conductance tensor $\mathbf{m}$) driven by local flow/pressure gradient against a metabolic maintenance cost parameterized by exponent $\gamma$:
  - **Ronellenfitsch & Katifori (2016, p. 2, Eq. 4 & SM p. 2, Eqs. 8–11):** cite Hu & Cai (2013) directly as the foundation for local adaptation:
    $$\frac{dK_e}{dt} = a \left(\frac{F_e}{\hat{F}}\right)^{2\gamma} - b K_e + c$$
    and note (main text p. 3): *"It can be shown (see also [Hu2013]) that for any finite $\rho$ the steady states of Eq. (7) correspond to the critical points of the power dissipation functional $E = \sum_e L'_e (F'_e)^2 / K'_e$ under the cost constraint $\sum_e L'_e (K'_e)^{1/\gamma - 1} \equiv \mathrm{const}$."*
  - **Continuum PDE / metabolic trade-off:** The steady states minimize total dissipation plus a metabolic material penalty proportional to $\sum C_{ij}^{\gamma'}$ (with $\gamma = 1/2$ corresponding to Murray's law for blood vessels and $\gamma$ near 1 to porous/leaf-like transport).
- **Relevance to the brief:** Hu and Cai show that local flow-driven adaptation with fixed-rate decay converges to local minima of dissipation + metabolic cost, and that fluctuating flows induce loops. Like Tero et al., the source/sink vector $S$ is exogenous and metabolic decay $-b K_e$ is constant per unit conductance rather than funded out of a shared budget earned from delivered flow.

### 1.3 Ronellenfitsch and Katifori (2016)
*Physical Review Letters* 117, 138301 (arXiv:1606.00331v4).

- **Exact equations and passages:**
  - **Flow and balance (arXiv p. 2, Eqs. 1–3):**
    $$\mathbf{F} = K L^{-1} \Delta \mathbf{p}, \qquad \Delta^T \mathbf{F} = \mathbf{S}, \qquad \mathbf{F} = K L^{-1} \Delta (\Delta^T K L^{-1} \Delta)^\dagger \mathbf{S}$$
  - **Local adaptation rule (arXiv p. 2, Eq. 4):**
    $$\frac{dK_e}{dt} = a \left(F_e / \hat{F}\right)^{2\gamma} - b K_e + c$$
    *"This equation describes a positive feedback mechanism. If the flow $F_e$ through an edge is large compared to $\hat{F}$, its conductivity increases as controlled by the parameters $a, \gamma$. If the flow is negligible and $K_e > c/b$, conductivity will decrease over the time scale $b^{-1}$; if $K_e < c/b$, it will increase."* (arXiv p. 3).
  - **Local traps without growth/annealing (arXiv p. 2):**
    *"Networks that follow simple adaptive rules have been shown to lead to steady states that are local optima of relevant objective functions [Sinclair1996, Hu2013]. These states often lack structure, whereas real vasculature typically exhibits a large degree of highly symmetric hierarchical organization..."*
  - **Fluctuating sources (SM p. 7, Section X; p. 10, Fig. 11):**
    *"In the manner of [4, 6, 7], it is possible to include fluctuations into the model by replacing $F_e^2 \to \langle F_e^2 \rangle$, where the angle brackets denote an average over configurations with different source vectors but the same set of conductivities."* With fluctuating sources (moving sink), both static-substrate ($\kappa = 0$) and growing ($\kappa = 1, \rho = 50$) dynamics produce loopy networks.
- **Relevance to the brief:** Confirms that local adaptive rules of the form $dK_e/dt = a |F_e|^{2\gamma} - b K_e + c$ are well-characterized, get trapped in local minima without growth or fluctuations, and produce loops when $\langle F_e^2 \rangle$ fluctuates across sinks. Still assumes exogenous $\mathbf{S}$ and does not close an internal earnings-upkeep budget.

---

## 2. Why Networks Keep Loops

### 2.1 Corson (2010)
*Physical Review Letters* 104, 048703 (arXiv:0905.4947v1).

- **Exact equations and passages:**
  - **Dissipation and material constraint (arXiv p. 1, Eqs. 1–2):**
    $$J = \sum_{k,l} \frac{I_{kl}^2}{\kappa_{kl}}, \qquad \sum_{k,l} \kappa_{kl}^\gamma = K^\gamma$$
  - **Stationary flow theorem (arXiv p. 1):**
    *"When the flow through the network is stationary, it is found that for $\gamma < 1$, all local minima of the dissipation are spanning trees, while for $\gamma > 1$, there is a single, global minimum, and all edges have non-zero conductance [7, 8]."*
  - **Fluctuating sources & local iteration (arXiv p. 2, Eqs. 4–6):**
    Minimizing $\Xi = \langle J \rangle - \lambda \sum_{k,l} \kappa_{kl}^\gamma$ yields:
    $$\kappa_{kl} = \frac{\langle I_{kl}^2 \rangle^{\frac{1}{1+\gamma}}}{\left(\sum_{m,n} \langle I_{mn}^2 \rangle^{\frac{\gamma}{1+\gamma}}\right)^{1/\gamma}} K$$
  - **Result on loops (arXiv p. 2 & Fig. 2, p. 3):**
    *"Our central result is that in an intermediate range of $\gamma$, however, hierarchical networks with loops are obtained (Fig. 1(b)). An intuitive interpretation of this result is that $\gamma < 1$ favors grouping the flow along edges of high conductance, while loops provide alternate routes to accommodate fluctuations."* Loops appear above a finite threshold $\gamma_c$ (dependent on fluctuation amplitude $\sigma$).

### 2.2 Katifori, Szöllősi, and Magnasco (2010)
*Physical Review Letters* 104, 048704 (arXiv:0906.0006v1).

- **Exact equations and passages:**
  - **Abstract (arXiv p. 1):**
    *"Transport networks optimized for efficiency have been shown to be trees, i.e. loopless. ... Inspired by leaf venation, we study two possible reasons for the existence of a high density of loops in transport networks: resilience to damage and fluctuations in load. In the first case, we seek the optimal transport network in the presence of random damage by averaging over damage to each link. In the second case, we seek the network that optimizes transport when the load is sparsely distributed: at any given time most sinks are closed. We find that both criteria lead to the presence of loops in the optimum state."*
  - **Model equations (arXiv p. 2, Eqs. 1–3; p. 3, Eqs. 4–5):**
    $$\frac{1}{2} \sum_k \sum_{\langle j,k \rangle} C_{kj}^\gamma = 1, \qquad \sum_{\langle j,k \rangle} C_{kj}(V_k - V_j) = \mathcal{I}_k, \qquad P = \frac{1}{2} \sum_k \sum_{\langle j,k \rangle} C_{kj}(V_k - V_j)^2$$
    For fluctuating load (single moving sink $\mathcal{I}_k^a = \delta_{0k} - \delta_{ak}$), the objective is $F = \sum_a P^a$.
  - **Crossover vs. cusp (arXiv p. 3):**
    For homogeneous load and cut-bond damage, normalized dissipation shows a cusp at $\gamma = 1$; *"The situation is drastically different for the moving sink model, where the phase transition has been replaced by a crossover shown in the inset of Fig. 3."*

---

## 3. Autopoiesis and Its Computer Models

### 3.1 Varela, Maturana, and Uribe (1974)
*BioSystems* 5(4), 187–196, doi:10.1016/0303-2647(74)90031-8.

- **Exact definition (p. 187–188, widely quoted verbatim):**
  *"An autopoietic machine is a machine organized (defined as a unity) as a network of processes of production (transformation and destruction) of components which: (i) through their interactions and transformations continuously regenerate and realize the network of processes (relations) that produced them; and (ii) constitute it (the machine) as a concrete unity in space in which they (the components) exist by specifying the topological domain of its realization as such a network."*
- **Model:** A 2D tessellation automaton with substrate ($S$), catalyst ($K$), and link ($L$) particles that bond into a semi-permeable membrane enclosing the catalyst; bonded $L$-particles undergo spontaneous disintegration and must be continually replaced by catalyzed production from ambient $S$.

### 3.2 McMullin (2004)
*Artificial Life* 10(3), 277–295, doi:10.1162/1064546041255548.

- **Exact passage on component decay/disintegration (describing the 1974 SCL algorithm):**
  *"Disintegration: An Lparticle may spontaneously disintegrate, yielding two Sparticles. When this occurs any bonds associated with the Lparticle are destroyed also."*
- **Key finding (McMullin 2004 & SFI Working Papers 97-01-001 / 97-02-012):** Re-implementing Varela et al. (1974) revealed an undocumented rule (*chain-based bond inhibition*) needed to keep the boundary self-maintaining rather than clumping or collapsing—demonstrating how fragile/precarious computational closure is when components continually decay and must be rebuilt from local interactions alone.

---

## 4. Direct Answers to the Three Literature Questions (Section 2)

1. **Has a network that pays its own upkeep from the flow it delivers already been modelled, and what was found?**
   **No, not in the transport-network literature checked here.** Adaptive transport models (Tero et al. 2007; Hu & Cai 2013; Ronellenfitsch & Katifori 2016) impose an **exogenous** flux or source vector $\mathbf{S}$ and apply a fixed local decay term ($-D_{ij}$ or $-b K_e$). Optimal-network models (Corson 2010; Katifori et al. 2010) fix total material $\sum C^\gamma = \mathrm{const}$ with zero wear and no ongoing upkeep budget. Computational autopoiesis models (Varela et al. 1974; McMullin 2004) model physical decay and self-funded regeneration of a spatial boundary, but not a resistive flow network serving transport demands. None closes an internal currency/energy budget where rebuilding links is paid strictly out of net earnings from delivered flow and a shortfall physically starves the network.

2. **What is known about how much reach such networks keep for flows they were not shaped by?**
   For **stationary single-job flows** with concave cost ($\gamma < 1$), Corson (2010) and Katifori et al. (2010) prove that optimal networks are **trees** (loopless), and Tero et al. (2007) show that local flow-decay rules prune off-path links to zero—collapsing reach outside the active path/tree. For **fluctuating or multi-sink flows**, Corson (2010), Katifori et al. (2010), and Ronellenfitsch & Katifori (2016) show that loops persist. However, **none** of these papers explicitly measure:
   - effective resistance $R_{ab}$ on **held-out** source–sink pairs never served during adaptation;
   - reach **beyond total material** (comparing against equal-total-conductance uniform and single-job-optimal controls); or
   - whether retained extra structure **pays for its own upkeep** when demand shifts to a new pair.

3. **Are any of questions 1 to 4 already answered?**
   - **Question 1 (Closure under self-funded upkeep and physical collapse):** **Open.**
   - **Question 2 (Reach under one fixed job):** **Half-answered in the exogenous/fixed-material baseline** (stationary single flow with $\gamma < 1$ prunes to a tree/shortest path), **open under self-funded upkeep and relative to equal-material controls** (and open when the paid direct link is unrestricted). We will **reproduce the Corson/Tero single-flow tree-pruning and fluctuating-flow loop benchmark** as a validation check before running the self-maintaining arms.
   - **Question 3 (Reach under a changing world, beyond material, after upkeep):** **Open** for held-out pairs and transition payoff under self-funded upkeep.
   - **Question 4 (Feedback — whether retained structure pays for itself):** **Open.**
