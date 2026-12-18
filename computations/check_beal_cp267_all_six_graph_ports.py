#!/usr/bin/env python3
"""Independent all-six count, cyclotomic units, and both actual port directions."""
from collections import Counter,deque
from itertools import combinations,product
from fractions import Fraction


colors=tuple((1<<i)^(1<<j) for i,j in combinations(range(4),2))
stats=Counter()
for g,h,k in product(colors,repeat=3):
    same_middle=(g==h)
    cross=k not in {0,g,h,g^h}
    if not same_middle and cross: n=1
    elif same_middle and k==h: n=3
    else: n=2
    stats[n]+=1
assert stats=={1:96,2:114,3:6}
assert sum(1 for g,h,k in product(colors,repeat=3) if len({g,h,k})==3 and k==g^h)==24

# Phi_30=x^8+x^7-x^5-x^4-x^3+x+1, in ascending powers.
phi=(1,1,0,-1,-1,-1,0,1,1)
zero=(0,)*8
one=(1,)+(0,)*7


def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def sub(a,b): return add(a,neg(b))

def mul(a,b):
    v=[0]*15
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                v[i+j]+=x*y
    for i in range(14,7,-1):
        for j,c in enumerate(phi):
            if j<8: v[i-8+j]-=v[i]*c
    return tuple(v[:8])


def det(A):
    A=[list(map(Fraction,r)) for r in A]
    ans=Fraction(1)
    for k in range(len(A)):
        i=next((i for i in range(k,len(A)) if A[i][k]),None)
        if i is None: return 0
        if i!=k: A[i],A[k]=A[k],A[i]; ans=-ans
        ans*=A[k][k]
        for j in range(k+1,len(A)):
            c=A[j][k]/A[k][k]
            for t in range(k,len(A)): A[j][t]-=c*A[k][t]
    return ans


z=(0,1)+(0,)*6
powers=[one]
for k in range(30): powers.append(mul(powers[-1],z))
assert powers[30]==one and all(powers[k]!=one for k in range(1,30))
palette=[zero]+powers[:5]
for u,v in combinations(palette,2):
    jump=sub(u,v)
    cols=[mul(jump,tuple(int(i==j) for i in range(8))) for j in range(8)]
    assert abs(det(zip(*cols)))==1

# Actual physical site arcs, one representative source row per cell and
# two targets with different copy indices, plus one passive copy.
arcs=((0,8),(9,13),(4,6),(10,11))
m=3
words=tuple(range(16))
def parity(w): return w.bit_count()%2
def pos(w,r): return 16*r+w
read_keys=[(r,w,w^g) for r in range(m) for g in colors for w in words if w<(w^g)]
pos_keys={(r,i,j):k for k,(r,i,j) in enumerate(read_keys)}
spare=(3,1)
assert all(w not in list(sum(arcs,())) for w in spare)
assert all(parity(w)==p for p,w in enumerate(spare))

def matrix_data(dual):
    # Include both low orientations for the actual same-orientation relative jumps.
    ops=[]
    for src,dst in arcs:
        for i in (0,1):
            a,b=pos(src,0),pos(dst,i)
            if dual: a,b=b,a
            ops.append((a,b))
    active=sorted({(a//16,parity(a%16)) for a,b in ops})
    pins=[pos(spare[p],r) for r,p in active]
    assert len(pins)==(4 if dual else 2)
    return ops,active,pins


def read(v,pins):
    return [add(v[pos(i,t)],v[pos(j,t)]) for t,i,j in read_keys]+[v[i] for i in pins]

def recover(w,read_index,pin_index):
    r,i=divmod(w,16)
    p=parity(i)
    root=spare[p]
    lifts={root:read_index[len(read_keys)+pin_index[(r,p)]]}
    visit=deque([root])
    while visit:
        u=visit.popleft()
        for g in colors:
            q=u^g
            if q in lifts: continue
            lifts[q]=sub(read_index[pos_keys[r,min(u,q),max(u,q)]],lifts[u])
            visit.append(q)
    return lifts[i]


diagrams=kernel_tests=0
for dual in (False,True):
    ops,active,pins=matrix_data(dual)
    pin_index={a:i for i,a in enumerate(active)}
    for a,b in ops:
        for coeff in palette:
            for test in (tuple(one if k==a else zero for k in range(16*m)),
                         tuple(powers[(k*7+3)%30] for k in range(16*m))):
                R=read(test,pins)
                x=recover(a,R,pin_index)
                assert x==test[a]
                upd=[zero]*(16*m)
                upd[b]=mul(coeff,x)
                actual=read(tuple(add(x,y) for x,y in zip(test,upd)),pins)
                ext=list(map(lambda ab:add(*ab),zip(R,read(upd,pins))))
                assert actual==ext
                assert recover(a,ext,pin_index)==x  # nilpotent correction
                diagrams+=1
    for tags in product((0,1),repeat=2*m):
        vec=[one if tags[2*r+parity(w)] else zero for r in range(m) for w in words]
        assert all(not any(x%2 for x in a) for a in read(vec,[]))
        detected=False
        for a,b in ops:
            N=[zero]*(16*m)
            N[b]=vec[a] # relative unit 1 suffices on an ordinary packet
            if any(any(x%2 for x in v) for v in read(N,[])): detected=True
        assert detected==any(tags[2*r+p] for r,p in active)
        kernel_tests+=1

# Same fixed graph color 12 obstructs one raw word at each actual source cell.
for src,dst in arcs:
    mate=src^(8+4)
    assert mate not in [ss for ss,tt in arcs]
    ell=lambda v: int(v==dst)-int(v==(dst^(8+4)))
    assert ell(src)+ell(mate)==0
    assert ell(src)+ell(mate)+ell(dst)==1
print(f"216 ordered color triples; 15 integral status units; {diagrams} exact augmented identities, "
      f"{kernel_tests} active-lane kernel tests; four unit word failures")
