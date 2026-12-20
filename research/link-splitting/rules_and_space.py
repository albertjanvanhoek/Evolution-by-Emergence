"""Two extensions of the bounded regime of null_and_exact.py, each against the same null conditions.
Exploration, 18 Dec 2026. Not reviewed.

rules : every node carries its own gain, fade and split cost (start 9, 1, 3) next to its threshold (start 5)
        and sign. A child inherits all of them; each shifts by one with probability 0.05 (gain >= 1,
        fade >= 0, cost >= 0, threshold >= 1); the sign flips with probability 0.3.
        A link uses the mean of its endpoints: gain = floor mean, fade = ceiling mean, cost = floor mean,
        and splits above max(thresholds) + its gain - 1 (the cap of #191, per link).
        At most 60 nodes active per step, globally.
space : rules as in null_and_exact.py (gain 9, fade 1, cost 3), but nodes sit on a ring of 400 sites.
        A child is placed within 3 sites of its parent. The ring is cut into 20 blocks of 20 sites,
        and at most 3 nodes may be active in each block (60 in all).
Conditions, as before:
  real   : slots go to eligible nodes with the highest drive above threshold (ties at random)
  random : slots go to eligible nodes at random
  noise  : slots go to any live nodes at random (activity ignores the network)
Counts are exact up to isomorphism (see null_and_exact.py). 'kinds' label nodes by active/sign only;
'trait kinds' (rules only) also carry each node's gain, fade, cost and threshold.

Warm-up (run_warm): every run first repeats the first 500 steps of null_and_exact.py's 'real' condition
with the same seed, so all conditions of one seed start from the same established population.
Then the population is converted (gain 9, fade 1, cost 3 for every node; for space, every existing
node gets a site in breadth-first order over its links) and runs 2,500 more steps under the condition. Novelty is counted from then on.
A run that exceeds 20,000 links or 3,000 live nodes is stopped as exploded.
"""
import collections, random, json, sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from null_and_exact import Exact, live_adj, ckey, graph, bridge_split, Test

class Base:
    def __init__(s, seed, mode, K=60):
        s.rng=random.Random(seed); s.mode=mode; s.K=K
        s.n=0; s.made=0; s.act={}; s.w={}; s.nbr=collections.defaultdict(set)
        s.th={}; s.sg={}; s.gn={}; s.fd={}; s.cs={}; s.pos={}
        s.mut=0.05; s.smut=0.3
    def add(s,on,th,sg,gn,fd,cs,pos=0):
        k=s.n; s.n+=1; s.made+=1
        s.act[k]=on; s.th[k]=th; s.sg[k]=sg; s.gn[k]=gn; s.fd[k]=fd; s.cs[k]=cs; s.pos[k]=pos; return k
    def link(s,i,j,w):
        e=(i,j) if i<j else (j,i); s.w[e]=w; s.nbr[i].add(j); s.nbr[j].add(i)
    def unlink(s,i,j):
        e=(i,j) if i<j else (j,i); s.w.pop(e,None); s.nbr[i].discard(j); s.nbr[j].discard(i)
    def eg(s,i,j): return (s.gn[i]+s.gn[j])//2
    def ef(s,i,j): return (s.fd[i]+s.fd[j]+1)//2
    def ec(s,i,j): return (s.cs[i]+s.cs[j])//2
    def cap(s,i,j): return max(s.th[i],s.th[j])+s.eg(i,j)-1
    def choose(s,pool,d):
        if len(pool)<=s.K: return pool
        if s.mode in ('random','noise'): return s.rng.sample(pool,s.K)
        s.rng.shuffle(pool); pool.sort(key=lambda k:d[k]-s.th[k],reverse=True); return pool[:s.K]
    def select(s,elig,d):
        return s.choose(list(s.act) if s.mode=='noise' else elig, d)
    def step(s,inp=()):
        d=collections.Counter()
        for (i,j),w in s.w.items():
            if w:
                if s.act[i]: d[j]+=w*s.sg[i]
                if s.act[j]: d[i]+=w*s.sg[j]
        elig=[k for k in s.act if d[k]>=s.th[k] or k in inp]
        new=dict.fromkeys(s.act,False)
        for k in s.select(elig,d): new[k]=True
        nw={}
        for e,w in s.w.items():
            i,j=e; nw[e]= w+s.eg(i,j) if (s.act[i] and s.act[j]) else max(0,w-s.ef(i,j))
        s.w=nw; s.act=new
    def mutate(s,v,lo):
        return max(lo,v+s.rng.choice((-1,1))) if s.rng.random()<s.mut else v
    def child(s,p):
        sg=-s.sg[p] if s.rng.random()<s.smut else s.sg[p]
        return s.add(True,s.mutate(s.th[p],1),sg,s.gn[p],s.fd[p],s.cs[p],s.pos[p])
    def split(s):
        for (i,j) in [e for e,w in s.w.items() if w>s.cap(*e)]:
            w=s.w[(i,j)]; c=s.ec(i,j); a=max(0,w//2-c); b=max(0,w-w//2-c); s.unlink(i,j)
            k=s.child(i); s.link(i,k,a); s.link(k,j,b)
    def prune(s):
        dead=[k for k in s.act if not s.act[k] and all(s.w[(k,j) if k<j else (j,k)]==0 for j in s.nbr[k])]
        for k in dead:
            for j in list(s.nbr[k]): s.unlink(k,j)
            for D in (s.act,s.th,s.sg,s.gn,s.fd,s.cs,s.pos): del D[k]
            s.nbr.pop(k,None)

class Rules(Base):
    def child(s,p):
        sg=-s.sg[p] if s.rng.random()<s.smut else s.sg[p]
        return s.add(True,s.mutate(s.th[p],1),sg,s.mutate(s.gn[p],1),s.mutate(s.fd[p],0),s.mutate(s.cs[p],0),0)

class Space(Base):
    P=400; B=20; PER=3
    def child(s,p):
        k=super().child(p); s.pos[k]=(s.pos[p]+s.rng.randint(-3,3))%s.P; return k
    def select(s,elig,d):
        pool=list(s.act) if s.mode=='noise' else elig
        byb=collections.defaultdict(list)
        for k in pool: byb[s.pos[k]//s.B].append(k)
        out=[]
        for b,ks in byb.items():
            if len(ks)<=s.PER: out+=ks
            elif s.mode in ('random','noise'): out+=s.rng.sample(ks,s.PER)
            else:
                s.rng.shuffle(ks); ks.sort(key=lambda k:d[k]-s.th[k],reverse=True); out+=ks[:s.PER]
        return out

def run(model,mode,seed,T=3000):
    N=(Rules if model=='rules' else Space)(seed,mode)
    for p in range(3): N.add(False,5,1,9,1,3,p)
    N.link(0,1,0);N.link(0,2,0);N.link(1,2,0); N.act={0:True,1:True,2:False}
    for inp in [set(),set(),{0,2}]: N.step(inp)
    forms=Exact(); kinds={1:Exact(),2:Exact()}; tkinds=Exact()
    nf=collections.Counter(); nk={1:collections.Counter(),2:collections.Counter()}; nt=collections.Counter()
    act=[]; status='ran'
    for t in range(T):
        N.split(); N.step(); N.prune()
        a=sum(N.act.values()); act.append(a)
        if a==0: status='extinct'; break
        if len(N.w)>20000: status='exploded'; break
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
                    if model=='rules':
                        ego={c}|adj[c]
                        l3={x:(lab[x],N.gn[x],N.fd[x],N.cs[x],N.th[x],x==c) for x in ego}
                        if tkinds.add(ckey(ego,adj,l3,rounds=2),graph(ego,adj,l3)): nt[t//500]+=1
    nb=(len(act)+499)//500
    livek=[k for k in N.act if N.act[k]]
    mean=lambda D: round(sum(D[k] for k in livek)/len(livek),2) if livek else None
    return dict(model=model,mode=mode,seed=seed,status=status,steps=len(act),nodes_made=N.made,live_nodes=len(N.act),
                new_forms_per500=[nf[b] for b in range(nb)],new_kinds_r1_per500=[nk[1][b] for b in range(nb)],
                new_kinds_r2_per500=[nk[2][b] for b in range(nb)],
                new_trait_kinds_per500=[nt[b] for b in range(nb)] if model=='rules' else None,
                totals=dict(forms=forms.n,kinds_r1=kinds[1].n,kinds_r2=kinds[2].n,trait_kinds=tkinds.n),
                active_means=dict(gain=mean(N.gn),fade=mean(N.fd),cost=mean(N.cs),threshold=mean(N.th),
                                  inhibitory=round(sum(1 for k in livek if N.sg[k]<0)/len(livek),2) if livek else None))

def warm(model,mode,seed,W=500):
    T0=Test('rank',seed)
    for _ in range(3): T0.add(False,5,1)
    T0.link(0,1,0);T0.link(0,2,0);T0.link(1,2,0); T0.act={0:True,1:True,2:False}
    for inp in [set(),set(),{0,2}]: T0.step(inp)
    for t in range(W):
        T0.split(); T0.step(); T0.prune()
        if sum(T0.act.values())==0: return None
    N=(Rules if model=='rules' else Space)(seed*7919+1,mode)
    N.n=T0.n; N.made=T0.made; N.act=dict(T0.act); N.w=dict(T0.w)
    N.nbr=collections.defaultdict(set,{k:set(v) for k,v in T0.nbr.items()})
    for k in N.act:
        N.th[k]=T0.th[k]; N.sg[k]=T0.sg[k]; N.gn[k]=9; N.fd[k]=1; N.cs[k]=3
        N.pos[k]=0
    if model=='space':
        # lay the population along the ring in breadth-first order over its links,
        # so linked nodes start near each other
        order=[]; seen=set()
        for r in sorted(N.act):
            if r in seen: continue
            q=[r]; seen.add(r)
            while q:
                x=q.pop(0); order.append(x)
                for y in sorted(N.nbr[x]):
                    if y not in seen: seen.add(y); q.append(y)
        for i,k in enumerate(order): N.pos[k]=(i*Space.P)//len(order)
    return N

def run_warm(model,mode,seed,T=2500):
    N=warm(model,mode,seed)
    if N is None: return dict(model=model,mode=mode,seed=seed,status='died in warm-up')
    forms=Exact(); kinds={1:Exact(),2:Exact()}; tkinds=Exact()
    nf=collections.Counter(); nk={1:collections.Counter(),2:collections.Counter()}; nt=collections.Counter()
    act=[]; status='ran'; made0=N.made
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
                    if model=='rules':
                        ego={c}|adj[c]
                        l3={x:(lab[x],N.gn[x],N.fd[x],N.cs[x],N.th[x],x==c) for x in ego}
                        if tkinds.add(ckey(ego,adj,l3,rounds=2),graph(ego,adj,l3)): nt[t//500]+=1
    nb=(len(act)+499)//500
    livek=[k for k in N.act if N.act[k]] or list(N.act)
    mean=lambda D: round(sum(D[k] for k in livek)/len(livek),2) if livek else None
    return dict(model=model,mode=mode,seed=seed,status=status,steps_after_warmup=len(act),nodes_made=N.made-made0,
                live_nodes=len(N.act),new_forms_per500=[nf[b] for b in range(nb)],
                new_kinds_r1_per500=[nk[1][b] for b in range(nb)],new_kinds_r2_per500=[nk[2][b] for b in range(nb)],
                new_trait_kinds_per500=[nt[b] for b in range(nb)] if model=='rules' else None,
                totals=dict(forms=forms.n,kinds_r1=kinds[1].n,kinds_r2=kinds[2].n,trait_kinds=tkinds.n),
                means=dict(gain=mean(N.gn),fade=mean(N.fd),cost=mean(N.cs),threshold=mean(N.th),
                           inhibitory=round(sum(1 for k in livek if N.sg[k]<0)/len(livek),2) if livek else None))

if __name__=="__main__":
    if sys.argv[1]=='warm':
        model,mode,seed=sys.argv[2],sys.argv[3],int(sys.argv[4])
        t0=time.time(); r=run_warm(model,mode,seed); r['seconds']=round(time.time()-t0); print(json.dumps(r),flush=True); sys.exit()
    model,mode,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]); T=int(sys.argv[4]) if len(sys.argv)>4 else 3000
    t0=time.time(); r=run(model,mode,seed,T); r['seconds']=round(time.time()-t0); print(json.dumps(r),flush=True)
