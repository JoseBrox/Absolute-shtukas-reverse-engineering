"""Exact joint -2/+2 repair under physical and full parity-projector constraints."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from check_crossed_gauge_escape import BASIS,EIGHT,FOUR,T,Z,cutoff_x,generators,reflect

def plus_moves():
    out=[]; trans=[]
    for m in range(2):
        v=lambda z,w,h:(1,-1,1,1,z,w,m,1,h)
        for h,j in zip((0,1,4,5),(14,15,6,7)):
            out.append((v(Z[0],Z[1],h),v(Z[1],Z[0],j)))
        for h,j in ((2,8),(3,9)):
            trans.append((v(Z[0],Z[1],h),v(Z[1],Z[1],j)))
        for h,j in ((0,8),(1,9)):
            trans.append((v(Z[0],Z[0],h),v(Z[1],Z[0],j)))
    sym=lambda a:a+[(reflect(v),reflect(w)) for v,w in tuple(a)]
    return sym(out),sym(trans)

P={}; swaps,shears=plus_moves()
for v,w in swaps:
    assert v[:4]==w[:4] and v[6:8]==w[6:8]
    assert v not in P and w not in P
    P[v],P[w]=w,v
Tpos=dict(shears)
assert len(P)==32 and len(Tpos)==16
assert all(v[:4]==w[:4] and v[6:8]==w[6:8] for v,w in shears)
assert not(set(Tpos)&set(Tpos.values()))
assert not(set(P)&(set(Tpos)|set(Tpos.values())))
assert not((set(P)|set(Tpos)|set(Tpos.values()))&(set(T)|set(T.values())))

@lru_cache(None)
def X(t,x):return frozenset(v for v in BASIS if cutoff_x(v,t,x))

@lru_cache(None)
def G(e,y,k):return tuple(generators(e,y,k))

def image_rank(t,e,x,y,k,neg=True,pos=True):
    cut=X(t,x); gs=G(e,y,k); piv={}
    for g in gs:
        v=(P.get(w,w) if pos else w for w in g)
        col={}
        for w in v:
            if w not in cut:col[w]=col.get(w,0)+1
            for flag,M in ((neg,T),(pos,Tpos)):
                if flag and w in M and M[w] not in cut:
                    u=M[w];col[u]=col.get(u,0)+1
        while True:
            u=next((u for u in col if u in piv),None)
            if u is None:break
            mult=col[u]
            for w,a in piv[u].items():
                b=col.get(w,0)-mult*a
                if b:col[w]=b
                else:col.pop(w,None)
        if col:
            u=next(w for w in col if abs(col[w])==1)
            piv[u]={w:a*col[u] for w,a in col.items()}
    return len(gs)-len(piv)

def old_rank(t,e,x,y,k):
    return sum(all(v in X(t,x) for v in g) for g in G(e,y,k))

for k,t,e,x,y in product((2,4),(0,1),(0,1),EIGHT,FOUR):
    assert image_rank(t,e,x,y,k)==old_rank(t,e,x,y,k),(k,t,e,x,y)
print('old 8x4 ranks and saturation retained in both directions/compositions')
x=F(-93,200)
for k,t,y in product((2,4),(0,1),map(F,(-2,2))):
    before=[old_rank(t,e,x,y,k) for e in (t,1-t)]
    after=[image_rank(t,e,x,y,k) for e in (t,1-t)]
    print((k,t,y),before,after)
    assert after[0]==after[1],(k,t,y,after)
    if y==-2:assert before==[280,300] and after==[280,280]
    if y==2:assert before==[1520,1544] and after==[1528,1528]
