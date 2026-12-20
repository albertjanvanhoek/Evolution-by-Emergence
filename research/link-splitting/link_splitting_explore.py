"""Link splitting ("string breaking") on top of the #188 rule.
Exploration, 18 Dec 2026. Not formalised, not reviewed.

Base rule (#188): a node is on next step if active neighbours send >= its threshold;
pairs active together gain g, other links fade by f (floor 0); both updates read the old state.
Extension: a link whose weight exceeds the cap S = H + g - 1 breaks.
  snap:   i-j  ->  i-k  and  l-j   (two new nodes, k and l not linked)
  bridge: i-j  ->  i-k-j
Each new link gets half the old weight minus `cost` (floor 0). New nodes start on or off.
"local": links exist only where created (start: triangle A,B,C); "global": #188 as is, every pair may link.
Start: the AB, -, -, AC schedule of #191 with g=9, f=1, h=5 (drifts to all-on without splitting).
"""
import collections, random

class Net:
    def __init__(s, g, f, h, glob):
        s.g,s.f,s.h,s.glob=g,f,h,glob; s.n=0; s.act={}; s.w={}; s.nbr=collections.defaultdict(set)
    def add(s,on=False):
        k=s.n; s.n+=1; s.act[k]=on
        if s.glob:
            for j in range(k): s.link(j,k,0)
        return k
    def link(s,i,j,w):
        e=(min(i,j),max(i,j)); s.w[e]=w; s.nbr[i].add(j); s.nbr[j].add(i)
    def unlink(s,i,j):
        e=(min(i,j),max(i,j)); s.w.pop(e,None); s.nbr[i].discard(j); s.nbr[j].discard(i)
    def step(s,inp=()):
        d=collections.Counter()
        for (i,j),w in s.w.items():
            if w:
                if s.act[i]: d[j]+=w
                if s.act[j]: d[i]+=w
        new={k:(d[k]>=s.h or k in inp) for k in s.act}
        for e,w in s.w.items():
            i,j=e; s.w[e]= w+s.g if (s.act[i] and s.act[j]) else max(0,w-s.f)
        s.act=new
def split_pass(N,S,mode,newon,cost):
    big=[e for e,w in N.w.items() if w>S]
    for (i,j) in big:
        w=N.w[(i,j)]; a=max(0,w//2-cost); b=max(0,w-w//2-cost); N.unlink(i,j)
        if mode=="bridge":
            k=N.add(newon); N.link(i,k,a); N.link(k,j,b)
        else:
            k=N.add(newon); l=N.add(newon); N.link(i,k,a); N.link(l,j,b)
    return len(big)
def ntype(N,k):
    live=[j for j in N.nbr[k] if N.w[(min(j,k),max(j,k))]>0]
    return (N.act[k],len(live),sum(N.act[j] for j in live))
def run(g,f,h,glob,mode,S,newon=True,cost=0,T=300,maxn=2000):
    N=Net(g,f,h,glob)
    for _ in range(3): N.add(False)
    if not glob:
        N.link(0,1,0);N.link(0,2,0);N.link(1,2,0)
    sched=[{0,1},set(),set(),{0,2}]
    N.act={k:(k in sched[0]) for k in N.act}
    for s in sched[1:]: N.step(inp=s)
    hist=[];seen=set()
    for t in range(T):
        nb=split_pass(N,S,mode,newon,cost) if mode else 0
        N.step()
        ty=collections.Counter(ntype(N,k) for k in N.act); nt=set(ty)-seen; seen|=set(ty)
        hist.append(dict(t=t,n=N.n,active=sum(N.act.values()),splits=nb,ntypes=len(ty),new=len(nt),
                         live=sum(1 for w in N.w.values() if w>0)))
        if N.n>maxn: break
    return N,hist,seen


class VNet(Net):
    """Per-node thresholds, for inherited variation."""
    def __init__(s,*a,**k):
        super().__init__(*a,**k); s.th={}
    def add(s,on=False,th=None):
        k=super().add(on); s.th[k]=s.h if th is None else th; return k
    def step(s,inp=()):
        d=collections.Counter()
        for (i,j),w in s.w.items():
            if w:
                if s.act[i]: d[j]+=w
                if s.act[j]: d[i]+=w
        new={k:(d[k]>=s.th[k] or k in inp) for k in s.act}
        for e,w in s.w.items():
            i,j=e; s.w[e]= w+s.g if (s.act[i] and s.act[j]) else max(0,w-s.f)
        s.act=new

def form_signature(N,rounds=6):
    """Shape of the live structure up to relabelling (colour refinement per component)."""
    th=getattr(N,'th',None)
    live=collections.defaultdict(dict)
    for (i,j),w in N.w.items():
        if w>0: live[i][j]=w; live[j][i]=w
    nodes=[k for k in N.act if N.act[k] or k in live]; seen=set(); comps=[]
    for k in nodes:
        if k in seen: continue
        comp=[];st=[k];seen.add(k)
        while st:
            x=st.pop();comp.append(x)
            for y in live[x]:
                if y not in seen: seen.add(y);st.append(y)
        col={x:(N.act[x],th[x] if th else N.h,tuple(sorted(live[x].values()))) for x in comp}
        for _ in range(rounds): col={x:hash((col[x],tuple(sorted(col[y] for y in live[x])))) for x in comp}
        comps.append(tuple(sorted(col.values())))
    return tuple(sorted(comps))

def turnover(cost,mut=0.0,seed=0,T=3000,g=9,f=1,h=5):
    rng=random.Random(seed); cap=h+g-1
    N=VNet(g,f,h,False)
    for _ in range(3): N.add(False)
    N.link(0,1,0);N.link(0,2,0);N.link(1,2,0); N.act={0:True,1:True,2:False}
    for s in [set(),set(),{0,2}]: N.step(inp=s)
    first={}; act=[]
    for t in range(T):
        big=[e for e,w in N.w.items() if w>cap]
        for (i,j) in big:
            w=N.w[(i,j)]; a=max(0,w//2-cost); b=max(0,w-w//2-cost); N.unlink(i,j)
            def child(p):
                t_=N.th[p]
                if rng.random()<mut: t_=max(1,t_+rng.choice((-1,1)))
                return N.add(True,t_)
            k=child(i); l=child(j); N.link(i,k,a); N.link(l,j,b)
        N.step()
        first.setdefault(form_signature(N),t); act.append(sum(N.act.values()))
        if act[-1]==0 or sum(1 for w in N.w.values() if w>0)>20000: break
    return dict(steps=len(act),nodes_made=N.n,active_now=act[-1],
                active_last500=(min(act[-500:]),max(act[-500:])),
                distinct_forms=len(first),last_new_form=max(first.values()))

if __name__=="__main__":
    g,f,h=9,1,5; cap=h+g-1
    print("1) Regimes (local links, snap/bridge, new nodes on/off, cost 0-6), 600 steps or 3000 nodes:")
    for mode in ("bridge","snap"):
        for newon in (True,False):
            out=[]
            for cost in range(7):
                N,hh,_=run(g,f,h,False,mode,cap,newon,cost=cost,T=600,maxn=3000)
                L=hh[-1]; out.append(f"c{cost}:{'EXPLODE' if L['active']>1000 else ('dead' if L['active']==0 else 'turnover' if L['n']>3000 else 'alive')}({L['active']} active)")
            print(f"   {mode:6s} new={'on ' if newon else 'off'}  "+"  ".join(out))
    print("2) Turnover regime (snap, new on): parts keep changing, form repeats")
    for cost in (3,4): print("  ",cost,turnover(cost))
    print("3) Inherited threshold variation (+-1, prob 0.05), cost 3: ")
    print("  ",turnover(3,0.05,1))
