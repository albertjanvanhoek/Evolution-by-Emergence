"""Fixed laws, heritable use of links. Exploration, 18 Dec 2026. Not reviewed.

The previous test (rules_and_space.py) let gain, fade, cost and threshold be inherited; thresholds and
fade fell and the network exploded. Here those stay fixed laws: gain 9, fade 1, threshold 5, split cost 3.
Only how an active node distributes its strength may be inherited:

  node i sends to neighbour j:  S_i * w_ij**a_i / sum_k w_ik**a_i,   with S_i = sum_k w_ik.

Its total output stays S_i, as in #188. a_i = 1 gives exactly the #188 drive; a_i > 1 concentrates on the
strongest links; a_i < 1 spreads evenly. A child inherits a_i, shifted by +-0.25 with probability 0.05,
kept within [0, 4]; the sign flips with probability 0.3. Bridge splitting, at most 60 active per step.

Warm-up and counting as in rules_and_space.py: 500 steps of null_and_exact.py's 'real' condition with the
same seed, then 2,500 steps under the condition. Conditions:
  fixed  : a stays 1 (no inheritance of a): the bounded regime itself
  real   : a inherited; slots go to eligible nodes with the highest drive above threshold
  random : a inherited; slots go to eligible nodes at random
  noise  : a inherited; slots go to any live nodes at random
'trait kinds' label each node in a one-link neighbourhood also by its a.
"""
import collections, random, json, sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from null_and_exact import Exact, live_adj, ckey, graph, Test
from rules_and_space import Base

class Use(Base):
    def __init__(s,seed,mode,inherit=True):
        super().__init__(seed,mode); s.al={}; s.inherit=inherit
    def eg(s,i,j): return 9
    def ef(s,i,j): return 1
    def ec(s,i,j): return 3
    def cap(s,i,j): return 5+9-1
    def child(s,p):
        sg=-s.sg[p] if s.rng.random()<s.smut else s.sg[p]
        a=s.al[p]
        if s.inherit and s.rng.random()<s.mut: a=min(4.0,max(0.0,a+s.rng.choice((-0.25,0.25))))
        k=s.add(True,5,sg,9,1,3,0); s.al[k]=a; return k
    def prune(s):
        dead=[k for k in s.act if not s.act[k] and all(s.w[(k,j) if k<j else (j,k)]==0 for j in s.nbr[k])]
        for k in dead:
            for j in list(s.nbr[k]): s.unlink(k,j)
            for D in (s.act,s.th,s.sg,s.gn,s.fd,s.cs,s.pos,s.al): del D[k]
            s.nbr.pop(k,None)
    def step(s,inp=()):
        d=collections.Counter()
        for i in s.act:
            if not s.act[i]: continue
            ws=[(j,s.w[(i,j) if i<j else (j,i)]) for j in s.nbr[i]]
            ws=[(j,w) for j,w in ws if w>0]
            if not ws: continue
            S=sum(w for _,w in ws); a=s.al[i]
            den=sum(w**a for _,w in ws)
            for j,w in ws: d[j]+=s.sg[i]*S*(w**a)/den
        elig=[k for k in s.act if d[k]>=s.th[k]-1e-9 or k in inp]
        new=dict.fromkeys(s.act,False)
        for k in s.select(elig,d): new[k]=True
        nw={}
        for e,w in s.w.items():
            i,j=e; nw[e]= w+9 if (s.act[i] and s.act[j]) else max(0,w-1)
        s.w=nw; s.act=new

def warm_use(mode,seed,inherit,W=500):
    T0=Test('rank',seed)
    for _ in range(3): T0.add(False,5,1)
    T0.link(0,1,0);T0.link(0,2,0);T0.link(1,2,0); T0.act={0:True,1:True,2:False}
    for inp in [set(),set(),{0,2}]: T0.step(inp)
    for t in range(W):
        T0.split(); T0.step(); T0.prune()
        if sum(T0.act.values())==0: return None
    N=Use(seed*7919+1,mode,inherit)
    N.n=T0.n; N.made=T0.made; N.act=dict(T0.act); N.w=dict(T0.w)
    N.nbr=collections.defaultdict(set,{k:set(v) for k,v in T0.nbr.items()})
    for k in N.act:
        N.th[k]=5; N.sg[k]=T0.sg[k]; N.gn[k]=9; N.fd[k]=1; N.cs[k]=3; N.pos[k]=0; N.al[k]=1.0
    return N

def run(cond,seed,T=2500):
    mode={'fixed':'real','real':'real','random':'random','noise':'noise'}[cond]
    N=warm_use(mode,seed,inherit=(cond!='fixed'))
    if N is None: return dict(cond=cond,seed=seed,status='died in warm-up')
    forms=Exact(); kinds={1:Exact(),2:Exact()}; tk=Exact()
    nf=collections.Counter(); nk={1:collections.Counter(),2:collections.Counter()}; nt=collections.Counter()
    act=[]; status='ran'; made0=N.made; amean=[]
    for t in range(T):
        N.split(); N.step(); N.prune()
        a=sum(N.act.values()); act.append(a)
        if a==0: status='extinct'; break
        if len(N.w)>20000 or len(N.act)>3000: status='exploded'; break
        if t%5==0 or t%25==0:
            adj=live_adj(N); lab={x:(N.act[x],N.sg[x]) for x in N.act}
            if t%5==0:
                seen=set()
                for k in N.act:
                    if k in seen: continue
                    comp={k};st=[k]
                    while st:
                        x=st.pop()
                        for y in adj[x]:
                            if y not in comp: comp.add(y);st.append(y)
                    seen|=comp
                    if forms.add(ckey(comp,adj,lab),graph(comp,adj,lab)): nf[t//500]+=1
            if t%25==0:
                for c in N.act:
                    for r in (1,2):
                        ego={c}; fr={c}
                        for _ in range(r):
                            fr={y for x in fr for y in adj[x]}-ego; ego|=fr
                        l2={x:(lab[x],x==c) for x in ego}
                        if kinds[r].add(ckey(ego,adj,l2,rounds=r+1),graph(ego,adj,l2)): nk[r][t//500]+=1
                    ego={c}|adj[c]
                    l3={x:(lab[x],N.al[x],x==c) for x in ego}
                    if tk.add(ckey(ego,adj,l3,rounds=2),graph(ego,adj,l3)): nt[t//500]+=1
                live=[k for k in N.act if N.act[k]]
                amean.append(round(sum(N.al[k] for k in live)/len(live),3) if live else None)
    nb=(len(act)+499)//500
    live=[k for k in N.act if N.act[k]]
    dist=collections.Counter(N.al[k] for k in live)
    return dict(cond=cond,seed=seed,status=status,steps_after_warmup=len(act),nodes_made=N.made-made0,live_nodes=len(N.act),
                active_last=act[-1] if act else 0,
                new_forms_per500=[nf[b] for b in range(nb)],new_kinds_r1_per500=[nk[1][b] for b in range(nb)],
                new_kinds_r2_per500=[nk[2][b] for b in range(nb)],new_trait_kinds_per500=[nt[b] for b in range(nb)],
                totals=dict(forms=forms.n,kinds_r1=kinds[1].n,kinds_r2=kinds[2].n,trait_kinds=tk.n),
                a_mean_every500=[amean[i] for i in range(0,len(amean),20)],
                a_distribution_active=dict(sorted(dist.items())),
                inhibitory_active=round(sum(1 for k in live if N.sg[k]<0)/len(live),2) if live else None)

if __name__=="__main__":
    cond,seed=sys.argv[1],int(sys.argv[2]); T=int(sys.argv[3]) if len(sys.argv)>3 else 2500
    t0=time.time(); r=run(cond,seed,T); r['seconds']=round(time.time()-t0); print(json.dumps(r),flush=True)
