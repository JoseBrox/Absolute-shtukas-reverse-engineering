"""Finite exact controls for the three scoped CP382 arguments; no A_inf simulation."""
from fractions import Fraction as Q
from itertools import product
from math import comb

# Rounded cyclotomic line, with exact comparisons in Z[6^(2/7)].
def sign(a,b):
    if not b:
        return (a>0)-(a<0)
    if b<0:
        return -sign(-a,-b)
    if a>=0:
        return 1
    a,b=Q(a),Q(b)
    z=36*b**7-(-a)**7
    return (z>0)-(z<0)

def best(rows):
    out=[]
    for label,a,b in rows:
        if not out:
            out=[(label,a,b)]
            continue
        _,u,v=out[0]
        c=sign(a-u,b-v)
        if c<0:
            out=[(label,a,b)]
        elif not c:
            out.append((label,a,b))
    return out

for m,s in product((1,2,3),range(-12,13)):
    def cost(i,j):
        d=i-j; q=i+j
        norm=Q(5,2)*d*d+Q(3,2)*q*q
        penalty=(0,4,6)[(i%2)+(j%2)]
        z=Q(3+m,2)*norm+Q(3-m,2)*penalty
        return (i,j),z-10*s*d,z
    direct=best(cost(i,j) for i,j in product(range(-16,17),repeat=2))
    rounds=best(cost((d+(d%2))//2,((d%2)-d)//2) for d in range(-16,17))
    assert direct[0][1:]==rounds[0][1:]
    if s in (2,3):
        assert direct[0][0]==(0,0)
        def totals(n):
            return {r for r,_,_ in best((b,Q(3+m,2)*b*b+Q(3-m,2)*(b%2)-2*n*b,
                  Q(3+m,2)*b*b+Q(3-m,2)*(b%2)) for b in range(-5,6))}
        assert bool({a+b for a,b in product(totals(s),repeat=2)}&totals(2*s))==(s==2)

def gap(x):
    d=min(x%1,(-x)%1)
    true=min(10*d*d,4-10*d+10*d*d)
    probe=min(10*d*d,1-4*d+10*d*d)
    return 72*true,72*probe

assert [gap(Q(s,6)) for s in range(4)]==[(0,0),(20,20),(80,56),(108,108)]

# Physical tag masks, dyadic half variations and anchored quotient.
for h in range(1,10):
    cutoff=7*h
    src={j for j in (21,23,25) if j<cutoff}
    sat={j for j in range(17,24) if j<cutoff}
    A={j for j in sat if j>=max(17,cutoff-7)}
    srcL=src&{23,25} if h==4 else set()
    satL=A&{22,23}
    assert len(satL)==(2 if h==4 else 0)
    assert src&sat==({21,23} if h>=4 else set())
    if h==4:
        assert 3*len({22,23,25})-len(srcL)==7
        assert 3*len({22,23})-len(satL)==4
        assert 22 in satL and 22 not in srcL and 25 in srcL

for a,b,c in product(range(2),repeat=3):
    assert (a==b==c)==((b-a,c-a)==(0,0))

# Rational slope/shear identities and integer-binomial width checks.
for s in (Q(1,7),Q(-1,13),Q(1,25)):
    l=-3*s/(1+2*s)
    for k,Y,Z in product(range(-12,13),range(-3,4),range(-3,4)):
        ell=-Q(k+2,3)
        assert -3*s*(1-ell*l) == l*(1-k*s)
        assert Y+s*(2*Y-3*Z)==(1+2*s)*(Y+l*Z)
        assert 2*ell+1==-Q(2*k+1,3)
def vp(p,x):
    if not x:
        return float("inf")
    def v(n):
        k=0
        while n%p==0:
            n//=p;k+=1
        return k
    return v(x.numerator)-v(x.denominator)
def binom(c,j):
    b=Q(1)
    for r in range(j):
        b*= (c-r)/(r+1)
    return b
for p,expected in [(5,[3,4,4]),(13,[3,4,5]),(73,[3,4,5])]:
    got=[3+next(k for k in range(N+1) if all(k-j+vp(p,binom(Q(3,2)+k,j))>=0
                                           for j in range(N))) for N in range(1,4)]
    assert got==expected
assert 3 not in {a*a%19 for a in range(19)}
print("CP382 exact scalar rounds, marked cutoff, reciprocal shear and width controls passed.")
