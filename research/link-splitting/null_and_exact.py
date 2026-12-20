"""Null models and exact shape comparison for the bounded regime of competition_explore.py.
Exploration, 18 Dec 2026. Not reviewed.

Regime under test: bridge splitting, inhibitory variants (sign flip 0.3), threshold mutation 0.05,
at most 60 active nodes per step, gain 9, fade 1, threshold 5, cost 3.

Conditions
  real      : the 60 slots go to the eligible nodes with the highest drive above threshold (ties at random)
  frozen    : as real, but from step 500 no mutation and ties broken by node age: no randomness at all
  random    : the 60 slots go to eligible nodes at random (no ranking by drive)
  noise     : the 60 slots go to any live nodes at random, eligible or not (activity ignores the network)

Counts (exact up to isomorphism, nodes labelled active/inactive and excitatory/inhibitory):
  forms : connected pieces of the live-link graph, sampled every 5 steps
  kinds : the neighbourhood of a node within 1 or 2 links (centre marked), sampled every 25 steps
Exactness: a fast colour-refinement hash (an isomorphism invariant) picks a bucket; within a bucket
networkx's isomorphism test decides. Isomorphic graphs never land in different buckets.
"""
import collections, random, json, sys, time
import networkx as nx

class CNet:
    """#188 rule on explicit possible links, plus: snap splitting above cap, inherited threshold (and sign) variation,
    and one competition rule: 'none' | 'capacity' (node total strength <= L) | 'inhib' (inhibitory nodes) | 'slots' (at most K active)."""
    def __init__(s,g,f,h,comp='none',L=None,K=None,cost=3,mut=0.05,smut=0.05,seed=0):
        s.g,s.f,s.h,s.comp,s.L,s.K,s.cost,s.mut,s.smut=g,f,h,comp,L,K,cost,mut,smut
        s.rng=random.Random(seed); s.n=0; s.act={}; s.th={}; s.sg={}; s.w={}; s.nbr=collections.defaultdict(set)
        s.cap=h+g-1; s.made=0
    def add(s,on,th,sg):
        k=s.n; s.n+=1; s.made+=1; s.act[k]=on; s.th[k]=th; s.sg[k]=sg; return k
    def link(s,i,j,w):
        e=(i,j) if i<j else (j,i); s.w[e]=w; s.nbr[i].add(j); s.nbr[j].add(i)
    def unlink(s,i,j):
        e=(i,j) if i<j else (j,i); s.w.pop(e,None); s.nbr[i].discard(j); s.nbr[j].discard(i)
    def total(s,k):
        return sum(s.w[(k,j) if k<j else (j,k)] for j in s.nbr[k])
    def step(s,inp=()):
        d=collections.Counter()
        for (i,j),w in s.w.items():
            if w:
                if s.act[i]: d[j]+=w*s.sg[i]
                if s.act[j]: d[i]+=w*s.sg[j]
        cand=[k for k in s.act if d[k]>=s.th[k] or k in inp]
        if s.comp=='slots' and len(cand)>s.K:
            s.rng.shuffle(cand); cand.sort(key=lambda k: d[k]-s.th[k], reverse=True); cand=cand[:s.K]
        new=dict.fromkeys(s.act,False)
        for k in cand: new[k]=True
        tot={k:s.total(k) for k in s.act} if s.comp=='capacity' else None
        nw={}
        for e,w in s.w.items():
            i,j=e
            if s.act[i] and s.act[j]:
                if s.comp=='capacity' and (tot[i]+s.g>s.L or tot[j]+s.g>s.L): nw[e]=w
                else: nw[e]=w+s.g
            else: nw[e]=max(0,w-s.f)
        s.w=nw; s.act=new
    def child(s,p):
        th=s.th[p]; sg=s.sg[p]
        if s.rng.random()<s.mut: th=max(1,th+s.rng.choice((-1,1)))
        if s.comp=='inhib' and s.rng.random()<s.smut: sg=-sg
        return s.add(True,th,sg)
    def split(s):
        for (i,j) in [e for e,w in s.w.items() if w>s.cap]:
            w=s.w[(i,j)]; a=max(0,w//2-s.cost); b=max(0,w-w//2-s.cost); s.unlink(i,j)
            k=s.child(i); l=s.child(j); s.link(i,k,a); s.link(l,j,b)
    def prune(s):
        # an inactive node with no positive link can never become active again (no outside input)
        dead=[k for k in s.act if not s.act[k] and all(s.w[(k,j) if k<j else (j,k)]==0 for j in s.nbr[k])]
        for k in dead:
            for j in list(s.nbr[k]): s.unlink(k,j)
            del s.act[k]; del s.th[k]; del s.sg[k]; s.nbr.pop(k,None)
    def shapes(s):
        live=collections.defaultdict(set)
        for (i,j),w in s.w.items():
            if w>0: live[i].add(j); live[j].add(i)
        seen=set(); out=[]
        for k in s.act:
            if k in seen: continue
            comp=[];st=[k];seen.add(k)
            while st:
                x=st.pop();comp.append(x)
                for y in live[x]:
                    if y not in seen: seen.add(y);st.append(y)
            col={x:(s.act[x],s.sg[x],len(live[x])) for x in comp}
            for _ in range(4): col={x:hash((col[x],tuple(sorted(col[y] for y in live[x])))) for x in comp}
            out.append(hash(tuple(sorted(col.values()))))
        return out

def experiment(comp,L=None,K=None,cost=3,mut=0.05,seed=0,T=3000,g=9,f=1,h=5,maxlinks=20000):
    N=CNet(g,f,h,comp,L,K,cost,mut,0.05,seed)
    for _ in range(3): N.add(False,h,1)
    N.link(0,1,0);N.link(0,2,0);N.link(1,2,0); N.act={0:True,1:True,2:False}
    for inp in [set(),set(),{0,2}]: N.step(inp)
    seen=set(); newat=[]; act=[]; status='ran'
    for t in range(T):
        N.split(); N.step(); N.prune()
        a=sum(N.act.values()); act.append(a)
        sh=N.shapes(); nn=[x for x in set(sh) if x not in seen]; seen.update(nn); newat+= [t]*len(nn)
        if a==0: status='extinct'; break
        if len(N.w)>maxlinks: status='exploded'; break
    tail=act[-1000:]
    ths=collections.Counter(N.th[k] for k in N.act if N.act[k])
    inh=sum(1 for k in N.act if N.act[k] and N.sg[k]<0)
    return dict(status=status,steps=len(act),made=N.made,active=act[-1],tail=(min(tail),max(tail)),
                shapes=len(seen),new_late=sum(1 for x in newat if x>=len(act)-1000) if len(act)>=2000 else None,
                thresholds=len(ths),inhib_active=inh)


def bridge_split(s):
    for (i,j) in [e for e,w in s.w.items() if w>s.cap]:
        w=s.w[(i,j)]; a=max(0,w//2-s.cost); b=max(0,w-w//2-s.cost); s.unlink(i,j)
        k=s.child(i); s.link(i,k,a); s.link(k,j,b)
def child_any_sign(s,p):
    th=s.th[p]; sg=s.sg[p]
    if s.rng.random()<s.mut: th=max(1,th+s.rng.choice((-1,1)))
    if s.rng.random()<s.smut: sg=-sg
    return s.add(True,th,sg)

class Test(CNet):
    split=bridge_split; child=child_any_sign
    def __init__(s,mode,seed,**kw):
        super().__init__(9,1,5,'slots',K=60,cost=3,mut=0.05,smut=0.3,seed=seed)
        s.mode=mode; s.det=False
    def step(s,inp=()):
        d=collections.Counter()
        for (i,j),w in s.w.items():
            if w:
                if s.act[i]: d[j]+=w*s.sg[i]
                if s.act[j]: d[i]+=w*s.sg[j]
        elig=[k for k in s.act if d[k]>=s.th[k] or k in inp]
        if s.mode=='noise': pool=list(s.act)
        else: pool=elig
        if len(pool)>s.K:
            if s.mode in ('random','noise'): pool=s.rng.sample(pool,s.K)
            elif s.det: pool=sorted(pool,key=lambda k:(-(d[k]-s.th[k]),k))[:s.K]
            else:
                s.rng.shuffle(pool); pool.sort(key=lambda k: d[k]-s.th[k], reverse=True); pool=pool[:s.K]
        new=dict.fromkeys(s.act,False)
        for k in pool: new[k]=True
        nw={}
        for e,w in s.w.items():
            i,j=e; nw[e]= w+s.g if (s.act[i] and s.act[j]) else max(0,w-s.f)
        s.w=nw; s.act=new

class Exact:
    def __init__(s): s.b=collections.defaultdict(list); s.n=0; s.approx=set()
    def add(s,key,G):
        s.approx.add(key)
        for R in s.b[key]:
            if R.number_of_nodes()==G.number_of_nodes() and R.number_of_edges()==G.number_of_edges() and \
               nx.is_isomorphic(R,G,node_match=lambda a,b:a['l']==b['l']): return False
        s.b[key].append(G); s.n+=1; return True

def live_adj(N):
    live=collections.defaultdict(set)
    for (i,j),w in N.w.items():
        if w>0: live[i].add(j); live[j].add(i)
    return live
def ckey(nodes,adj,lab,rounds=4):
    col={x:lab[x] for x in nodes}
    for _ in range(rounds): col={x:hash((col[x],tuple(sorted(col[y] for y in adj[x] if y in col)))) for x in nodes}
    return hash((len(nodes),tuple(sorted(col.values()))))
def graph(nodes,adj,lab):
    G=nx.Graph()
    for x in nodes: G.add_node(x,l=lab[x])
    for x in nodes:
        for y in adj[x]:
            if y in nodes and x<y: G.add_edge(x,y)
    return G

def run(mode,seed,T=3000,freeze_at=500):
    N=Test('random' if mode=='random' else 'noise' if mode=='noise' else 'rank',seed)
    for _ in range(3): N.add(False,5,1)
    N.link(0,1,0);N.link(0,2,0);N.link(1,2,0); N.act={0:True,1:True,2:False}
    for inp in [set(),set(),{0,2}]: N.step(inp)
    forms=Exact(); kinds={1:Exact(),2:Exact()}
    nf=collections.Counter(); nk={1:collections.Counter(),2:collections.Counter()}; af=collections.Counter()
    act=[]; status='ran'
    for t in range(T):
        if mode=='frozen' and t==freeze_at: N.mut=0; N.smut=0; N.det=True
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
                    comp=set();st=[k];comp.add(k)
                    while st:
                        x=st.pop()
                        for y in adj[x]:
                            if y not in comp: comp.add(y);st.append(y)
                    seen|=comp
                    key=ckey(comp,adj,lab); before=len(forms.approx)
                    if forms.add(key,graph(comp,adj,lab)): nf[t//500]+=1
                    if len(forms.approx)>before: af[t//500]+=1
            if t%25==0:
                for c in N.act:
                    for r in (1,2):
                        ego={c}; fr={c}
                        for _ in range(r):
                            fr={y for x in fr for y in adj[x]}-ego; ego|=fr
                        l2={x:(lab[x],x==c) for x in ego}
                        if kinds[r].add(ckey(ego,adj,l2,rounds=r+1),graph(ego,adj,l2)): nk[r][t//500]+=1
    nb=(len(act)+499)//500
    return dict(mode=mode,seed=seed,status=status,steps=len(act),nodes_made=N.made,live_nodes=len(N.act),
                active_last=act[-1],
                new_forms_exact_per500=[nf[b] for b in range(nb)],
                new_forms_hash_per500=[af[b] for b in range(nb)],
                new_kinds_r1_per500=[nk[1][b] for b in range(nb)],
                new_kinds_r2_per500=[nk[2][b] for b in range(nb)],
                totals=dict(forms=forms.n,forms_hash=len(forms.approx),kinds_r1=kinds[1].n,kinds_r2=kinds[2].n))

if __name__=="__main__":
    mode=sys.argv[1]; seed=int(sys.argv[2]); T=int(sys.argv[3]) if len(sys.argv)>3 else 3000
    t0=time.time(); r=run(mode,seed,T); r['seconds']=round(time.time()-t0)
    print(json.dumps(r),flush=True)
