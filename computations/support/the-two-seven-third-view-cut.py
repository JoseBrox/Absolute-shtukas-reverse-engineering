#!/usr/bin/env python3
"""Replay the literal AP26c.2 third-view cut and absolute marked cap obstruction."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd

q, b = 14, -4441
shift = {"L":F(4), "M":F(4), "H":F(1,2), "K":F(1,2)}
v = {"L":(1,0), "M":(0,1), "H":(7,2)}
A, B = dict(v, K=(2,7)), dict(v, K=(2,7*b))
offer = ("LL MM LK HL KH".split(), "LL MM MH KM HK".split())
removed = ("KH", "HK")
poles = (-7,-5)
eps = F(1,100)

def tensor(x,y):
    return tuple(a*b for a in x for b in y)

def determinant(cols):
    return sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
               *product(cols[i][p[i]] for i in range(4))
               for p in permutations(range(4)))

def product(xs):
    ans=1
    for x in xs:
        ans*=x
    return ans

clipped=[]
for k in range(2):
    bank={}
    for i,j in offer[k]:
        r=shift[i]+2*shift[j]+poles[k]
        lo,hi=r-3*eps,r+3*eps
        assert lo>=-3 or hi<-3
        if lo>=-3:
            native=tensor(A[i],B[j]) if k==0 else tensor(A[j],B[i])
            scale=q**((i in "LM")+(j in "LM"))
            bank[i+j]=tuple(scale*z for z in native)
    assert list(bank)==[w for w in offer[k] if w!=removed[k]]
    assert abs(determinant(list(bank.values())))==(abs(b) if k==0 else 1)*q**7
    clipped.append(bank)
assert list(clipped[0].values())==[(196,0,0,0),(0,0,0,196),(28,98*b,0,0),(98,0,28,0)]
assert list(clipped[1].values())==[(196,0,0,0),(0,0,0,196),(0,98,0,28),(0,0,28,98*b)]
print("actual cut R>=-3: A",*clipped[0],"B",*clipped[1],"no other active offers")

def subgroup(d,m):
    return set(range(0,m,gcd(d,m)))

def true_marked_quadrants(k,m):
    # Solve exact mod m middle rows, with neither saturation nor division of a class.
    left_axis,right_axis=subgroup(q*q,m),subgroup(q*q,m)
    _,_,colf,colg=list(clipped[k].values())
    cross=set()
    for s in range(0,m,m//gcd(colf[1],m)):
        for t in range(0,m,m//gcd(colg[2],m)):
            cross.add((s*colf[0]+t*colg[0]+s*colf[3]+t*colg[3])%m)
    if k==0:
        left_axis={(x+y)%m for x in left_axis for y in cross}
    else:
        right_axis={(x+y)%m for x in right_axis for y in cross}
    return left_axis,right_axis

def old_marked_quadrants(k,m):
    # Old whole retained target: u0 plus four diagonal factors.
    u=(14,4,49,14)
    ds=(q,q,q,q*q) if k==0 else (q*q,q,q,q)
    g=tuple(gcd(x,m) for x in ds)
    shifts={(z*u[0]%g[0],z*u[3]%g[3]) for z in range(m)
            if z*u[1]%g[1]==0 and z*u[2]%g[2]==0}
    assert shifts=={(0,0)}
    return subgroup(ds[0],m),subgroup(ds[3],m)

for p in (2,7):
    captures=[]
    for h in range(1,7):
        m=p**h
        views=[true_marked_quadrants(k,m) for k in range(2)]
        base=subgroup(q*q,m)
        expected=[(base,base),(base,base)]
        if h==2:
            extra=subgroup(q,m)
            expected=[(extra,base),(base,extra)]
        assert views==expected
        captures.append(views)
        for k in range(2):
            now=old_marked_quadrants(k,m)
            if h>1:
                assert old_marked_quadrants(k,m//p)==tuple({t%(m//p) for t in S} for S in now)
    c2,c3=captures[1:3]
    assert all(len(S)==p for view in c3 for S in view)  # nonzero before reduction
    assert all({z%(p*p) for z in S}=={0} for view in c3 for S in view)
    assert len(c2[0][0])==len(c2[1][1])==p
    for k in range(2):
        f,g=list(clipped[k].values())[2:]
        axis,spill=(0 if k==0 else 3),(2 if p==2 else 1)
        lifts=0
        for s in range(p*p):
            for t in range(p*p):
                z=tuple(s*a+t*b for a,b in zip(f,g))
                expected=tuple(q%(p*p) if j==axis else 0 for j in range(4))
                # Both literal paid q² columns vanish at p² and never alter spill rows.
                if tuple(j%(p*p) for j in z)==expected:
                    assert z[spill]%(p*p)==0 and z[spill]%(p**3)!=0
                    lifts+=1
        assert lifts>0
    print("p=",p,": clipped marked cap transitions h3->h2 zero; target size",p*p,
          "; every full lift of marked q has forced spill v_p=2")
print("exact distinct checks: ordinary marked D, fresh absolute depth two, old cap reductions onto")
