#!/usr/bin/env python3
"""Replay the literal binary successor and the two cubic compatibility gates."""
from itertools import product

def words(n):
    return tuple(tuple((r >> j) & 1 for j in range(n)) for r in range(1 << n))

def mat(m, n, f):
    return tuple(tuple(f(i, j) for j in range(n)) for i in range(m))

def mul(a,b,q=None):
    rows = mat(len(a),len(b[0]),lambda i,j: sum(x*y for x,y in zip(a[i],(r[j] for r in b))))
    return red(rows,q) if q else rows

def add(a,b):
    return mat(len(a),len(a[0]),lambda i,j:a[i][j]+b[i][j])

def red(a,q):
    return tuple(tuple(x%q for x in row) for row in a)

def scaled(a,c):
    return tuple(tuple(c*x for x in row) for row in a)

def ident(n):
    return mat(n,n,lambda i,j:int(i==j))


def move(n, transform):
    axes=words(n)
    return mat(len(axes),len(axes),lambda i,j:int(axes[i]==transform(axes[j])))

def restrict(n,k,bit=0):
    a,b=words(n-1),words(n)
    return mat(len(a),len(b),lambda i,j:int(b[j][k]==bit and a[i]==b[j][:k]+b[j][k+1:]))

def unit(n):
    return tuple((1,) for _ in words(n))

def delta(n,k):
    return mat(1<<n,1,lambda i,j:int(i==k))

def raising(n,k):
    return move(n,lambda w:None if w[k] else w[:k]+(1,)+w[k+1:])

def lowering(n,k):
    return move(n,lambda w:None if not w[k] else w[:k]+(0,)+w[k+1:])

def squared_norm_uniform(a):
    assert len(a[0])==1
    return sum(r[0]**2 for r in a),len(a)

lift=raising(1,0)
R_x,R_y=restrict(2,0),restrict(2,1)
L=add(raising(2,0),mul(lowering(2,0),raising(2,1)))
axis=words(2)
assert L==move(2,lambda w: axis[axis.index(w)+1] if axis.index(w)<3 else None)
assert mul(R_y,L)==mul(lift,R_y)
D=add(mul(R_x,L),scaled(mul(lift,R_x),-1))
assert D==((0,0,0,0),(-1,1,0,0))
for s in range(4):
    assert sum(L[s]) in (0,1) and sum(r[s] for r in L) in (0,1)
v=unit(2)
[one,b1,b2,b3]=(v,mul(L,v),mul(L,mul(L,v)),mul(L,mul(L,mul(L,v))))
assert (one,b1,b2,b3)==tuple(mat(4,1,lambda i,j:int(i>=r)) for r in range(4))
assert mul(L,b3)==scaled(v,0)
# The defect row has Euclidean squared norm 2, multiplied by 4/2 for the
# normalized 4-word input and 2-word output counts.  Its extremizer is that row.
assert sum(x*x for x in D[1])*len(axis)==4*len(D)
assert squared_norm_uniform(mul(D,((-1,),(1,),(0,),(0,))))==(4,2)
print("literal successor: unimodular cyclic unit; one zero face; defect norm^2 4")

Q=add(restrict(2,1,0),restrict(2,1,1))
K=(add(delta(2,0),scaled(delta(2,2),-1)),add(delta(2,1),scaled(delta(2,3),-1)))
assert [mul(Q,w) for w in K]==[((0,),(0,))]*2
assert [mul(Q,mul(L,w)) for w in K]==[((0,),(0,)),((1,),(0,))]
assert squared_norm_uniform(K[1])==(2,4)
assert squared_norm_uniform(mul(Q,mul(L,K[1])))==(1,2)
print("literal positive tap: kernel defect rank 1, norm 1")

L3=add(raising(3,0),mul(lowering(3,0),raising(3,1)))
Z=raising(3,2)
assert mul(L3,Z)==mul(Z,L3)
F=add(add(L3,Z),mul(L3,Z))
v3=unit(3)
a2=mul(L3,mul(L3,v3))
a3=mul(L3,a2)
a3b=mul(Z,a3)
f3=mul(F,mul(F,mul(F,v3)))
f4=mul(F,f3)
assert a3==add(delta(3,3),delta(3,7)) and a3b==delta(3,7)
assert f3==add(a3,scaled(add(mul(Z,a2),a3b),3))
assert f4==scaled(a3b,4) and mul(F,f4)==scaled(v3,0)
for h in range(1,19):
    q,p=3**h,3**(h-1)
    assert red(scaled(f3,p),q)==scaled(a3,p)!=scaled(v3,0)
    assert red(scaled(f3,q),q)==scaled(v3,0)
    assert red(f4,3)==a3b
    assert (a3[3][0],a3[7][0],a3b[3][0],a3b[7][0])==(1,1,0,1)
    gamma=3**((h+1)//2)
    C=((0,1),(gamma,0))
    csquare=mul(C,C,q)
    assert mul(csquare,csquare,q)==((0,0),(0,0))
    assert mul(csquare,C,q)[0][1]==gamma%q
    if h>=2:
        assert csquare[0][0]!=0
    # Bare two-zero-face realization on basis (1,x,y,xy), with no final leg.
    # x and y both map to (1-gamma/2)xy, and 2xy -> 2gamma xy.
    inv2=pow(2,-1,q)
    S=((0,0,0,0),(1,0,0,0),(1,0,0,0),(1,(1-gamma*inv2)%q,(1-gamma*inv2)%q,gamma%q))
    rx=((1,0,0,0),(0,0,1,0))
    ry=((1,0,0,0),(0,1,0,0))
    assert mul(rx,S,q)==mul(lift,rx,q) and mul(ry,S,q)==mul(lift,ry,q)
    p2=mul(S,S,q)
    assert p2[3][0]==2%q and mul(p2,S,q)[3][0]==2*gamma%q
    assert mul(p2,p2,q)==tuple((0,)*4 for _ in range(4))
print("depths 1--18: independent fresh/ordinary signals and sharp finite gates checked")


# Independently verify the hostile singleton-mixing control on actual words.
U=add(add(raising(3,0),raising(3,1)),mul(raising(3,0),raising(3,1)))
read=(2,-2,-1,1)
MZ=mat(8,8,lambda i,j:read[j%4] if i==7 and j<4 else 0)
mix=add(U,MZ)
mix2=mul(mix,mix)
mix3=mul(mix,mix2)
assert mul(mix,mix3)==scaled(ident(8),0)
assert mul(mix,Z)==mul(Z,mix)
for i in range(2):
    RR=restrict(3,i)
    assert mul(RR,mix)==mul(raising(2,0),RR)
assert mul(restrict(3,2),mix)==mul(add(add(raising(2,0),raising(2,1)),mul(raising(2,0),raising(2,1))),restrict(3,2))
assert mul(mix,v3)==mul(U,v3)
assert mul(mix2,v3)==scaled(a3,2)
assert mul(mix3,v3)==scaled(a3b,2)==mul(mix2,mul(Z,v3))
assert mul(mix3,mul(Z,v3))==scaled(v3,0)
assert mul(restrict(3,2),mul(mix3,v3))==scaled(unit(2),0)
print("mixed singleton: retained raw cubic is the wrong marked column")

# Direct exhaustive 2-by-2 calculation: no use of Cayley--Hamilton formulas.
for h in range(1,4):
    q,step=3**h,3**((h+1)//2)
    accepted=nonzero=0
    for a,b,c,d in product(range(q),repeat=4):
        e,f,g,k=(a*a+b*c)%q,(a*b+b*d)%q,(c*a+d*c)%q,(c*b+d*d)%q
        if any(s%q for s in (e*e+f*g,e*f+f*k,g*e+k*g,g*f+k*k)):
            continue
        accepted+=1
        cube=tuple(s%q for s in (e*a+f*c,e*b+f*d,g*a+k*c,g*b+k*d))
        assert not any(s%step for s in cube)
        nonzero+=any(cube)
    print(f"2-by-2 exhaust mod {q}: {q**4} tried, {accepted} fourth-zero, {nonzero} nonzero cubics")
