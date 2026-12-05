"""Recompute the counterexamples in REVIEW.md (findings R1, R2, R4, R5, R6, R8).

Needs numpy and networkx. Makes no network requests. Prints JSON.
Written by the assistant to check the review independently; the reviewer's own
script (pr159_counterexamples.py) was not shared with this repository.
"""
import numpy as np, networkx as nx, math, json
r={}
J=np.array([[-1,2],[2,-1]]); r['R1_eigs']=sorted(np.linalg.eigvals(J).real.round(6).tolist())
B=np.array([[0,2,1],[1,0,2],[2,1,0]]); r['R2_B_eigs']=[complex(round(z.real,4),round(z.imag,4)) for z in np.linalg.eigvals(B)]
A=np.array([[0,1],[1,0]]); I=np.eye(2)
r['R4_component']=sorted(np.linalg.eigvals(A-1.5*I).real.tolist())
P=np.kron(A,I)+np.kron(I,A); r['R4_product_sameDamping_max']=float(max(np.linalg.eigvals(P-1.5*np.eye(4)).real))
r['R4_kronsum_max']=float(max(np.linalg.eigvals(np.kron(A-1.5*I,I)+np.kron(I,A-1.5*I)).real))
for m in [2,4,8]:
    G=nx.hypercube_graph(m); L=nx.normalized_laplacian_matrix(G).toarray(); ev=sorted(np.linalg.eigvalsh(L)); r[f'R4_hypercube_gap_m{m}']=round(ev[1],4)
def ring(n,k):
    G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from((i,(i+k)%n) for i in range(n)); return G
ok_gcd=ok_iso=True
for n in range(2,41):
    for k in range(1,n):
        G=ring(n,k)
        if nx.number_connected_components(G)!=math.gcd(n,k): ok_gcd=False
        if math.gcd(n,k)==1 and n>2 and not nx.is_isomorphic(G,nx.cycle_graph(n)): ok_iso=False
r['R5_gcd_all']=ok_gcd; r['R5_coprime_isomorphic_to_cycle']=ok_iso
for n,k in [(12,1),(12,5),(12,4),(13,1),(13,4)]:
    ev=sorted(np.linalg.eigvalsh(nx.laplacian_matrix(ring(n,k)).toarray().astype(float))); r[f'R5_gap_{n}_{k}']=round(ev[1],10)
K=nx.complete_bipartite_graph(3,3); r['R6_K33_eigs']=sorted(np.round(np.linalg.eigvalsh(nx.adjacency_matrix(K).toarray().astype(float)),6).tolist())
r['R8_unitary_eigs']=[str(z) for z in np.linalg.eigvals(np.array([[0,-1],[1,0]]))]
r['R8_poly_roots']=sorted(np.roots([1,-1,0.25-1/16]).tolist())
print(json.dumps(r,indent=1,default=str))
