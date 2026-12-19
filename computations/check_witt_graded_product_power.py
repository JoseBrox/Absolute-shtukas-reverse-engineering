"""Exact first-two-ghost identities and physical monic coefficient controls."""
from itertools import product
from math import comb

for p in (2,3):
    for x0,x1,y0,y1 in product(range(-3,4),repeat=4):
        carry=sum(comb(p,j)//p*x0**j*y0**(p-j) for j in range(1,p))
        add0=x0+y0
        add1=x1+y1-carry
        mul0=x0*y0
        mul1=x0**p*y1+y0**p*x1+p*x1*y1
        assert add0**p+p*add1==(x0**p+p*x1)+(y0**p+p*y1)
        assert mul0**p+p*mul1==(x0**p+p*x1)*(y0**p+p*y1)


def I(p,k,cap=80,sat=False):
    if sat:
        return set(range(p*k,cap))
    return {p*(k+i)+7*j for i in range(cap//p+1) for j in range(cap//7+1)
            if p*(k+i)+7*j<cap}


def correction(p,k,sat):
    shift=7 if p==2 else 0
    return {x+shift for x in I(p,2*k,sat=sat)}|I(p,7+k,sat=sat)


for sat in (False,True):
    K=correction(3,4,sat)-correction(3,5,sat)
    got=sorted({x+7 for x in K}&K)
    assert got==([] if sat else [31,34,38,41])
    K2=correction(2,4,sat)-correction(2,5,sat)
    assert not ({x+7 for x in K2}&K2)
    for r in (0,1):
        U={x+2*r for x in I(2,8,sat=sat)}
        V={x+2*r for x in I(2,11,sat=sat)}
        targets=sorted(({x+7 for x in U}|V)&K2)
        full={q:max(([q+1] if q-7 in U else [])+([q+8] if q in V else []))
              for q in targets}
        summed={q:q+8 for q in targets}
        if r==0 and not sat:
            assert full=={22:30,23:24,25:26} and summed=={22:30,23:31,25:33}
        elif r==1 and not sat:
            assert full=={25:26} and summed=={25:33}
        elif r==0:
            assert full=={22:30,23:31} and summed=={22:30,23:31}
        else:
            assert full==summed=={}
    # Actual supported monic slot 16 governs the leading square tag.
    assert 16 in I(2,8,sat=sat)
    assert (2,16+7) in {(2,e) for e in K2}
print("Exact ghost identities; triadic 3K; embedded and saturated full/sum precision clocks.")

# Compare coefficients in the literal old and changed monic bases.
for p,k,j in product((2,3),(4,5),range(7)):
    r=(j+7-k)%7
    quotient=(j+7-k)//7
    assert quotient==int(j>=k)
    assert 6**quotient-(6**p)**quotient == (6-6**p)*int(j>=k)
assert 15 not in I(2,7)
print("Actual monic wrap comparison and first missing physical total lane checked.")
