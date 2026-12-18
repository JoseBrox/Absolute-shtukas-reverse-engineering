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
