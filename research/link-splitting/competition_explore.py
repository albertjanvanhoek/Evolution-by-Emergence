"""Competition rules on top of link splitting (#188 rule). Exploration, 18 Dec 2026. Not formalised, not reviewed.

Base: #188 update (threshold h, gain g, fade f, both updates read old state) on explicit possible links,
starting from the AB,-,-,AC schedule with g=9, f=1, h=5. A link above cap = h+g-1 = 13 splits:
  snap   : i-j -> i-k, l-j (two new nodes, fragments separate)
  bridge : i-j -> i-k-j    (one new node, fragments stay connected)
New links get half the old strength minus cost=3. New nodes start on and inherit the parent's threshold
(+-1 with prob. 0.05) and, where inhibition is allowed, its sign (flipped with prob. smut).
Inactive nodes with no positive link are removed: without outside input they can never switch on again.
Competition rules:
  capacity L : a link only strengthens while both endpoints hold <= L total strength after the gain
  inhib      : inhibitory nodes send negative drive
  slots K    : at most K nodes active per step (highest drive above threshold wins, ties at random)
"""

import collections, random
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

class Bridged(CNet):
    split=bridge_split; child=child_any_sign

def run_net(N,T):
    for _ in range(3): N.add(False,5,1)
    N.link(0,1,0);N.link(0,2,0);N.link(1,2,0); N.act={0:True,1:True,2:False}
    for inp in [set(),set(),{0,2}]: N.step(inp)
    seen=set(); newat=[]; act=[]; status='ran'
    loc={1:set(),2:set()}; locnew={1:collections.Counter(),2:collections.Counter()}
    for t in range(T):
        N.split(); N.step(); N.prune(); a=sum(N.act.values()); act.append(a)
        sh=N.shapes(); nn=[x for x in set(sh) if x not in seen]; seen.update(nn); newat+=[t]*len(nn)
        live=collections.defaultdict(set)
        for (i,j),w in N.w.items():
            if w>0: live[i].add(j); live[j].add(i)
        col={x:(N.act[x],N.sg[x],len(live[x])) for x in N.act}
        for r in (1,2):
            col={x:hash((col[x],tuple(sorted(col[y] for y in live[x])))) for x in N.act}
            m=set(col.values()); nm=m-loc[r]; loc[r]|=nm; locnew[r][t//1000]+=len(nm)
        if a==0: status='extinct'; break
        if len(N.w)>20000: status='exploded'; break
    nb=max(1,(len(act)+999)//1000)
    return dict(status=status,steps=len(act),nodes_made=N.made,active_now=act[-1],
                new_forms_per_1000=[sum(1 for x in newat if b*1000<=x<(b+1)*1000) for b in range(nb)],
                new_local_kinds_per_1000_r1=[locnew[1][b] for b in range(nb)],
                new_local_kinds_per_1000_r2=[locnew[2][b] for b in range(nb)],
                active_thresholds=len(set(N.th[k] for k in N.act if N.act[k])),
                inhibitory_active=sum(1 for k in N.act if N.act[k] and N.sg[k]<0))

if __name__=="__main__":
    T=4000
    cases=[("none (snap)",lambda s:CNet(9,1,5,'none',cost=3,mut=0.05,seed=s)),
           ("capacity L=20 (snap)",lambda s:CNet(9,1,5,'capacity',L=20,cost=3,mut=0.05,seed=s)),
           ("capacity L=26 (snap)",lambda s:CNet(9,1,5,'capacity',L=26,cost=3,mut=0.05,seed=s)),
           ("capacity L=28 (snap)",lambda s:CNet(9,1,5,'capacity',L=28,cost=3,mut=0.05,seed=s)),
           ("inhibition (snap)",lambda s:CNet(9,1,5,'inhib',cost=3,mut=0.05,smut=0.05,seed=s)),
           ("slots K=60 (snap)",lambda s:CNet(9,1,5,'slots',K=60,cost=3,mut=0.05,seed=s)),
           ("inhibition, connected (bridge)",lambda s:Bridged(9,1,5,'inhib',cost=3,mut=0.05,smut=0.2,seed=s)),
           ("inhibition + slots K=60, connected (bridge)",lambda s:Bridged(9,1,5,'slots',K=60,cost=3,mut=0.05,smut=0.3,seed=s))]
    for name,mk in cases:
        for seed in (1,2):
            print(f"{name} | seed {seed}: {run_net(mk(seed),T)}",flush=True)
