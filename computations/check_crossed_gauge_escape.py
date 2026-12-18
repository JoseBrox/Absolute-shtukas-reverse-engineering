"""Exact finite private/visible gauge escape and cross-cell radical no-go."""
from fractions import Fraction as F
from itertools import product
from check_crossed_two_thresholds import H,p_lo,p_hi

BITS=(-1,1)
Z=(-F(1,2),F(1,2))
BASIS=tuple(product(BITS,BITS,BITS,BITS,Z,Z,range(2),range(2),range(16)))
CELLS=tuple(product(BITS,repeat=4))
EIGHT=(F(-2915,1000),F(-2619,1000),F(-2431,1000),F(-2322,1000),F(-93,200),
       F(-67,250),F(243,200),F(51,40))
FOUR=(F(-3),-F(1,4),F(3,4),F(3))

def reflect(v):
    a,b,c,d,z,w,m,n,h=v
    return (c,d,a,b,w,z,n,m,h)

def swap_list():
    swaps=[]
    for mu,j in product(range(2),range(3)):
        swaps.append(((-1,1,-1,-1,Z[0],Z[0],mu,1,3+j),
                      (-1,1,-1,-1,Z[0],Z[1],mu,0,j)))
    for zf,m,n in product(Z,range(2),range(2)):
        swaps.append(((-1,-1,1,-1,Z[0],zf,m,n,11),
                      (-1,-1,1,-1,Z[1],zf,m,n,12)))
    return swaps+[(reflect(v),reflect(w)) for v,w in swaps]

SWAPS=swap_list()
P={}
for a,b in SWAPS:
    assert a[:4]==b[:4] and a!=b and a not in P and b not in P
    P[a],P[b]=b,a
assert len(SWAPS)==28 and len(P)==56

def cutoff_x(v,t,x):
    a,b,c,d,*_,h=v
    value=[p*(a+c)+(b if t==0 else d)+H[h] for p in (p_lo,p_hi)]
    assert max(value)<x or min(value)>x,(v,t,x,value)
    return max(value)<x

def ys(v,e,y):
    w=v if e==0 else reflect(v)
    a,b,c,d,z,other,m,n,h=w
    base=F(a+b,2)+c+F(d,2)+other
    return 2 if base+F(1,2)<=y else 1 if base-F(1,2)<=y else 0

def par(v,e,k):
    w=v if e==0 else reflect(v)
    a,b,c,d,z,o,m,n,h=w
    assert a!=b
    ret=(b,a,c,d,z,o,m,n,(h+(k if a<b else -k))%16)
    return ret if e==0 else reflect(ret)

def generators(e,y,k):
    for v in BASIS:
        w=v if e==0 else reflect(v)
        a,b,*_,m,n,h=w
        status=ys(v,e,y)
        if status==2: yield (v,)
        if status==1 and a==b and m==0: yield (v,)
        if status==1 and a<b: yield (v,par(v,e,k))

def rank(t,e,x,y,k,perm):
    included={v for v in BASIS if cutoff_x(v,t,x)}
    return sum(all(perm.get(v,v) in included for v in sup) for sup in generators(e,y,k))

for e,y,k in product(range(2),FOUR,(2,4)):
    g=list(generators(e,y,k))
    marked={frozenset(v) for v in g}
    used=set(v for support in g for v in support)
    assert len(used)==sum(map(len,g))
    assert {frozenset(P.get(v,v) for v in u) for u in g}==marked

x=F(-93,200); y=F(-2)
for t,k in product(range(2),(2,4)):
    before=[rank(t,e,x,y,k,{}) for e in (t,1-t)]
    after=[rank(t,e,x,y,k,P) for e in (t,1-t)]
    assert before==[280,300] and after==[286,286],(t,k,before,after)
print("28 disjoint strict-projector-preserving swaps; old Y cuts fixed literally.")
print("old low/high ranks 280/300 become 286/286 on dimension",len(BASIS))

def d(v,t):
    return sum(cutoff_x(v+(Z[0],Z[0],0,0,h),t,x) for h in range(16))
def cell_ys(v,y):
    return tuple(ys(v+(Z[0],z,0,0,0),0,y) for z in Z)
def cell_partner(v):
    a,b,c,d=v
    return b,a,c,d
def possible(v,t,y):
    states=cell_ys(v,y)
    return (d(v,t)>0 and max(states)>0 and
            (v[0]==v[1] or max(states)==2 or d(cell_partner(v),t)>0))
def safe(v,t,y):
    states=cell_ys(v,y)
    return (d(v,t)==16 or states==(2,2) or
            (v[0]!=v[1] and min(states)>0 and d(cell_partner(v),t)==16))
def less(v,u):
    return v!=u and all(a<=b for a,b in zip(v,u))
def uncovered(t,y):
    return [(u,v) for u,v in product(CELLS,repeat=2)
            if less(v,u) and possible(u,t,y) and not safe(v,t,y)]

for t,y in product(range(2),map(F,(-2,-1,2))):
    wanted=[] if t or y!=-1 else [
       ((-1,1,-1,1),(-1,1,-1,-1)), ((1,-1,-1,1),(1,-1,-1,-1))]
    assert uncovered(t,y)==wanted,(t,y,uncovered(t,y))
    assert all(safe(v,t,y) for v,u in product(CELLS,repeat=2)
               if less(v,u) and safe(u,t,y))
print("all high-side radical cover certificates passed; low exceptions only two at Y=-1.")

# One truly contrast-changing unit shear, for the two allowed low loss links.
# It is deliberately not the repairing gauge.
for k in (2,4):
    v=(-1,1,-1,1,Z[0],Z[0],0,0,2)
    w=(-1,1,-1,-1,Z[0],Z[1],0,0,12-k)
    assert less(w[:4],v[:4])
    def loses(t,e,x,y):
        U={r for r in BASIS if cutoff_x(r,t,x)}
        G=list(generators(e,y,k))
        gv=next((q for q in G if v in q),())
        gw=next((q for q in G if w in q),())
        assert not gv or not gw or gv!=gw
        return bool(gv and all(r in U for r in gv)
                    and w not in U and not(gw and all(r in U for r in gw if r!=w)))
    for e,y in product(range(2),FOUR):
        G=list(generators(e,y,k))
        gv=next((q for q in G if v in q),())
        gw=next((q for q in G if w in q),())
        assert not gv or gw==(w,)  # radical fixes these old Y subspaces
    actual=[(t,e) for t,e in product(range(2),repeat=2)
            if loses(t,e,F(-93,200),F(-1))]
    assert actual==[(0,0)],actual
print("genuine cross-cell single shear fixes all old Y levels, strictly worsens one low Y=-1 comparison")

# A structurally smaller enlargement: mix visible private z with H only,
# preserving ALL bit and parity-multiplicity projectors, using unipotent shears.
A=[]
for (h,j),ss in [
    ((11,12),list(product(Z,range(2),range(2)))),
    ((10,13),list(product(Z,range(2),range(2)))),
    ((9,14),list(product(Z,(0,),range(2))))]:
    for w,m,n in ss:
        A.append(((-1,-1,1,-1,Z[0],w,m,n,h),
                  (-1,-1,1,-1,Z[1],w,m,n,j)))
A+= [(reflect(v),reflect(w)) for v,w in tuple(A)]
T=dict(A)
assert len(T)==40 and not(set(T)&set(T.values())) and len(set(T.values()))==40
assert all(v[:4]==w[:4] and v[6:8]==w[6:8] for v,w in A)

def image_rank_with_unit_certificate(t,e,x,y,k):
    piv={}
    selected={v for v in BASIS if cutoff_x(v,t,x)}
    ncols=0
    for g in generators(e,y,k):
        col={}
        ncols+=1
        for v in g:
            for w in (v,T.get(v)):
                if w is not None and w not in selected:col[w]=col.get(w,0)+1
        while True:
            u=next((u for u in col if u in piv),None)
            if u is None: break
            mult=col[u]
            for w,a in piv[u].items():
                b=col.get(w,0)-mult*a
                if b:col[w]=b
                else:col.pop(w,None)
        if col:
            u=next(w for w in col if abs(col[w])==1)
            piv[u]={w:a*col[u] for w,a in col.items()}
    return ncols-len(piv)  # dimension of X∩QY, with a unit maximal minor witness

for e,y,k in product(range(2),FOUR,(2,4)):
    g=list(generators(e,y,k))
    coords={v for c in g if len(c)==1 for v in c}
    support={v for c in g for v in c}
    assert all(v not in support or t in coords for v,t in A)

for t,k in product(range(2),(2,4)):
    assert [image_rank_with_unit_certificate(t,e,F(-93,200),F(-2),k) for e in (t,1-t)]==[280,280]

print("40 exterior-private unit shears also repair both comparisons at ranks 280/280, fixing all multiplicity projectors.")
