"""Recompute the counterexamples in REVIEW.md and REVIEW_2.md, with assertions.

Needs numpy and networkx. Makes no network requests. Prints JSON and exits
with an error if any assertion fails. Written by the assistant from the
reviews' text; the reviewers' own scripts were not shared with this
repository. Nonlinear stability claims (REVIEW_2, H2) are analytic and are
not checked here: finite trajectories do not prove asymptotic stability.
"""
import json, math
import numpy as np
import networkx as nx

r = {}
def close(a, b, tol=1e-9): return abs(a - b) < tol

# R1: symmetric positive coupling with a brake can still be unstable
ev = sorted(np.linalg.eigvals(np.array([[-1, 2], [2, -1]])).real)
assert close(ev[0], -3) and close(ev[1], 1); r["R1_eigs"] = ev

# R2: two-way but unequal weights -> complex spectrum
evB = np.linalg.eigvals(np.array([[0, 2, 1], [1, 0, 2], [2, 1, 0]]))
assert any(abs(z.imag) > 0.5 for z in evB) and any(close(z.real, 3) and close(z.imag, 0) for z in evB)
r["R2_B_eigs"] = [str(np.round(z, 4)) for z in evB]
# R2: symmetric swap oscillates forever in discrete time
W = np.array([[0, 1], [1, 0]]); x = np.array([1.0, 0.0])
traj = [x.copy()]
for _ in range(6): x = W @ x; traj.append(x.copy())
assert all(np.allclose(traj[t], [1, 0]) if t % 2 == 0 else np.allclose(traj[t], [0, 1]) for t in range(7))
r["R2_swap_oscillates"] = True
# R2: directed three-cycle with W=(I+P)/2 converges to the average
P = np.roll(np.eye(3), 1, axis=0); Wd = (np.eye(3) + P) / 2
x = np.array([3.0, 0.0, 0.0])
for _ in range(200): x = Wd @ x
assert np.allclose(x, 1.0); r["R2_directed_cycle_to_average"] = x.round(6).tolist()

# R4: Cartesian product with the same per-node damping becomes unstable
A = np.array([[0, 1], [1, 0]]); I2 = np.eye(2)
assert max(np.linalg.eigvals(A - 1.5 * I2).real) < 0
prod = np.kron(A, I2) + np.kron(I2, A)
assert close(max(np.linalg.eigvals(prod - 1.5 * np.eye(4)).real), 0.5)
assert close(max(np.linalg.eigvals(np.kron(A - 1.5 * I2, I2) + np.kron(I2, A - 1.5 * I2)).real), -1)
r["R4_product"] = "same damping unstable (+0.5); Kronecker sum stable (-1)"
# R4: hypercube normalised Laplacian gap = 2/m
for m in [2, 4, 8]:
    ev = sorted(np.linalg.eigvalsh(nx.normalized_laplacian_matrix(nx.hypercube_graph(m)).toarray()))
    assert close(ev[1], 2 / m); r[f"R4_hypercube_gap_m{m}"] = round(ev[1], 6)

# R5: gcd component count; coprime rings are isomorphic to the cycle (2<=n<=40)
def ring(n, k):
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from((i, (i + k) % n) for i in range(n)); return G
for n in range(2, 41):
    for k in range(1, n):
        G = ring(n, k)
        assert nx.number_connected_components(G) == math.gcd(n, k)
        if math.gcd(n, k) == 1 and n > 2: assert nx.is_isomorphic(G, nx.cycle_graph(n))
r["R5_gcd_and_isomorphism_n2_40"] = True
def gap(G): return sorted(np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float)))[1]
assert close(gap(ring(12, 1)), gap(ring(12, 5))) and close(gap(ring(13, 1)), gap(ring(13, 4))) and close(gap(ring(12, 4)), 0)
# REVIEW_2 H3: with step 1, gap depends on size: 11 > 12 > 13
g = {n: gap(ring(n, 1)) for n in (11, 12, 13)}
for n in g: assert close(g[n], 2 - 2 * math.cos(2 * math.pi / n))
assert g[11] > g[12] > g[13]; r["H3_cycle_gaps"] = {n: round(v, 10) for n, v in g.items()}
# connectivity probability for a random step: phi(n)/(n-1)
for n in (12, 13):
    frac = sum(math.gcd(n, k) == 1 for k in range(1, n)) / (n - 1)
    r[f"R5_connected_fraction_n{n}"] = round(frac, 4)

# R6: K33 is Ramanujan, walk is periodic, removing a vertex's edges disconnects it
K = nx.complete_bipartite_graph(3, 3)
evK = sorted(np.linalg.eigvalsh(nx.adjacency_matrix(K).toarray().astype(float)))
assert close(evK[0], -3) and close(evK[-1], 3) and all(abs(v) < 1e-9 for v in evK[1:-1])
T = nx.adjacency_matrix(K).toarray() / 3.0; p = np.zeros(6); p[0] = 1
for t in range(1, 8):
    p = p @ T; assert close(0.5 * np.abs(p - 1 / 6).sum(), 0.5)
K2 = K.copy(); K2.remove_edges_from(list(K.edges(0))); assert not nx.is_connected(K2)
r["R6_K33"] = "Ramanujan; TV distance 1/2 at every step; disconnects after removing 3 edges"

# R8: real unitary matrix has eigenvalues +-i; reflection-symmetric polynomial off the line
assert sorted(np.linalg.eigvals(np.array([[0, -1], [1, 0]])).imag.tolist()) == [-1.0, 1.0]
roots = sorted(np.roots([1, -1, 0.25 - 1 / 16]).real); assert close(roots[0], 0.25) and close(roots[1], 0.75)
r["R8"] = "unitary eigs +-i; f(1-s)=f(s) with zeros 1/4, 3/4"

# REVIEW_2 H2: zero eigenvalue at the boundary (Lyapunov but not asymptotic stability of the linear system)
evH2 = sorted(np.linalg.eigvalsh(np.array([[-1.0, 1], [1, -1]]))); assert close(evH2[0], -2) and close(evH2[1], 0)
r["H2_eigs"] = evH2

# REVIEW_2 H4: ordinates equal to a self-adjoint spectrum do not force the critical line
f = np.polynomial.Polynomial([1 / 16 + 1, -0.5, 1]) * np.polynomial.Polynomial([9 / 16 + 1, -1.5, 1])
z = f.roots(); assert all(abs(zz.real - 0.5) > 0.2 for zz in z)
assert sorted(np.round(z.imag, 9).tolist()) == [-1, -1, 1, 1]
for s in [0.3 + 0.7j, -1.2 + 2j]: assert abs(f(s) - f(1 - s)) < 1e-9
r["H4_roots"] = [str(np.round(zz, 6)) for zz in z]

# REVIEW_2 P3: K5 is a prime-order circulant that is not a single-step cycle
assert set(dict(nx.complete_graph(5).degree()).values()) == {4} and set(dict(nx.cycle_graph(5).degree()).values()) == {2}
r["P3_K5_vs_C5_degrees"] = [4, 2]

print(json.dumps(r, indent=1, default=str)); print("ALL ASSERTIONS PASSED")
