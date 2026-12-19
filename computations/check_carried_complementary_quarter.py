#!/usr/bin/env python3
"""Independent CP408 literal carry and shifted dyadic directional checks."""
from itertools import product

WORDS={"a":(2,3),"b":(1,3),"c":(1,2),"d":(0,3),"e":(0,2),"f":(0,1)}
WHICH={i:w for w,i in WORDS.items()}

def moved(P,i,j):
    return tuple(sorted(j if x==i else i if x==j else x for x in P))

def route():
    Q=(WORDS["d"],WORDS["c"])
    result=[tuple(WHICH[c] for c in Q)]
    for i,j in [(1,2),(2,3),(1,3)]:
        Q=tuple(moved(c,i,j) for c in Q)
        result.append(tuple(WHICH[c] for c in Q))
    assert tuple(result)==(("d","c"),("d","c"),("e","b"),("e","b"))
    assert set(result[-1]).isdisjoint(result[0])

# Shifted monic physical arithmetic in an integer coefficient slice of T.
MOD=2**8
zero=(0,)*7
def monomial(c,e):
    d,r=divmod(e,7)
    return tuple((c*6**d)%MOD if j==r else 0 for j in range(7))
def add(x,y):
    return tuple((a+b)%MOD for a,b in zip(x,y))
def neg(x):
    return tuple(-a%MOD for a in x)
def multiply(x,y):
    z=zero
    for i,j in product(range(7),repeat=2):
        z=add(z,monomial(x[i]*y[j],i+j))
    return z
def clip(x,N):
    return tuple(a%2**max(0,(N-j+6)//7) for j,a in enumerate(x))

def actual_fixture():
    a=b=monomial(1,8)
    base_e=multiply(a,neg(b))
    base_b=multiply(b,neg(a))
    new_e=multiply(a,neg(b))
    new_b=multiply(b,add(monomial(1,15),neg(a)))
    delta=add(new_b,neg(base_b))
    assert base_e==base_b==new_e==monomial(-1,16)
    assert delta==monomial(1,23)
    assert clip(delta,23)==zero and clip(delta,24)!=zero
    assert clip(monomial(1,15),15)==zero
    assert add(monomial(1,23),monomial(-2,16))==monomial(4,16)
    # e23 is not in the true saturated J5 = I12 = U^24 T.
    assert clip(monomial(1,23),24)!=zero
    # Lower singleton cap: adding the same thing to b and S
    # cancels out even beyond the first visible product phase.
    h=monomial(1,15)
    low_new_b=add(b,h)
    assert multiply(a,add(h,neg(low_new_b)))==base_e
    assert add(multiply(low_new_b,neg(a)),neg(base_b))==monomial(-1,23)

# Independent coefficient combinations over one true F16 CRT factor.
def mul(x,y):
    z=0
    while y:
        if y&1: z ^= x
        y>>=1; x<<=1
        if x&16: x^=0b10011
    return z
A=set(range(16))

def directional():
    n=0
    for a0,b0,MA,MB,Pe,Pb in product(
          (0,1,7,10),(0,1,7,10),(15,16),(15,16),
          (0,22,23,24,25,30),(0,22,23,24,25,30)):
        taus=A if MA==15 else {0}
        sigmas=A if MB==15 else {0}
        values=set()
        for tau,sigma in product(taus,sigmas):
            x,y=mul(a0,sigma),mul(b0,tau)
            if Pe>23 and x: continue
            if Pb>23 and y: continue
            values.add(x^y)
        expected=(A if (Pe<=23 and MB==15 and a0) or
                       (Pb<=23 and MA==15 and b0) else {0})
        assert values==expected
        n+=1
    return n


def lowered():
    n=0
    for EE,DD,JJ,e_seen,b_seen in product((False,True),repeat=5):
        E,D,J=(A if x else {0} for x in (EE,DD,JJ))
        vals={x^y for x,y,z in product(E,D,J)
              if (not e_seen or x==z) and (not b_seen or y==z)}
        if e_seen and b_seen: target={0}
        elif e_seen: target={x^y for x,y in product(E&J,D)}
        elif b_seen: target={x^y for x,y in product(E,D&J)}
        else: target={x^y for x,y in product(E,D)}
        assert vals==target
        n+=1
    return n

if __name__=="__main__":
    route()
    actual_fixture()
    print("PASS: CP402 quarter route, genuine monic U^23 fixture,",
          directional(), "F16 directional cap profiles")
    print("PASS:", lowered(), "lowered singleton cap and common raw correction patterns")
