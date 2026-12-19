#!/usr/bin/env python3
"""Exact relative monic-order, conductor and marked long-saturation fixtures."""

from itertools import product
from math import gcd


def cap(h,n):
    return min(h,max(0,n))


def ideal(h,k,scale=1):
    return tuple(cap(h,scale*max(0,(k-r+6)//7)) for r in range(7))


def weights(p):
    return tuple((p*j)//7 for j in range(7))


def image(p,h,x):
    out=[h]*7
    for j,w in enumerate(weights(p)):
        out[p*j%7]=cap(h,x[j]+w)
    return tuple(out)


def shift(h,k,x):
    out=[h]*7
    for j,w in enumerate(x):
        out[(k+j)%7]=cap(h,w+(k+j)//7)
    return tuple(out)


def add_ideals(*xx):
    return tuple(min(y) for y in zip(*xx))


def join_correction(p,h,k,source=True):
    s=p if source else 1
    # In the target, k and the total exponent are both shifted by p.
    m=k if source else p*k
    q=7 if source else 7*p
    a=1 if p==2 else 0
    return add_ideals(tuple(cap(h,x+a) for x in ideal(h,2*m,s)),ideal(h,m+q,s))


def conductor(h,B):
    return tuple(max(0,max(B[(r+j)%7]-(r+j)//7 for j in range(7))) for r in range(7))


def compare(p,h,loS,hiS,loT,hiT):
    # (source ideal / source denominator) to (target ideal / target denominator).
    ns=sum(b-a for a,b in zip(loS,hiS))
    nt=sum(b-a for a,b in zip(loT,hiT))
    wi=weights(p)
    for j in range(7):
        r=p*j%7
        assert min(h,loS[j]+wi[j])>=loT[r]
        assert min(h,hiS[j]+wi[j])>=hiT[r]
    im=sum(max(0,hiT[p*j%7]-min(h,loS[j]+wi[j])) for j in range(7))
    return ns-im,nt-im


def comparison_table(p,h):
    z=(0,)*7
    m=max(0,h-p)
    if not m: return ((0,0),)*6
    sd=add_ideals(tuple(cap(m,x+(p==2)) for x in ideal(m,1,p)),ideal(m,4,p))
    sc=add_ideals(tuple(cap(m,x+(p==2)) for x in ideal(m,3,p)),ideal(m,5,p))
    a,b=(8,10) if p==2 else (3,9)
    td,tc=ideal(m,a),ideal(m,b)
    B=image(p,m,z)
    ed,ec=image(p,m,sd),image(p,m,sc)
    Src=(compare(p,m,z,sc,z,tc),compare(p,m,z,sd,z,td),compare(p,m,sd,sc,td,tc))
    toE=(compare(p,m,z,sc,B,ec),compare(p,m,z,sd,B,ed),compare(p,m,sd,sc,ed,ec))
    E=( (sum(y-x for x,y in zip(B,ec))-(sum(y-x for x,y in zip(z,tc)) - Src[0][1]),Src[0][1]),
        (sum(y-x for x,y in zip(B,ed))-(sum(y-x for x,y in zip(z,td)) - Src[1][1]),Src[1][1]),
        (sum(y-x for x,y in zip(ed,ec))-(sum(y-x for x,y in zip(td,tc)) - Src[2][1]),Src[2][1]) )
    assert all(Src[i][0]==toE[i][0]+E[i][0] and toE[i][1]==0 for i in range(3))
    if p==2:
        assert Src==((1,3),(0,3),(1,0))
        assert toE==(((1,0),(0,0),(1,0)) if m==1 else ((0,0),)*3)
    else:
        expected=(((0,4),(0,2),(0,2)) if m==1 else
                  ((2,5),(1,2),(2,4)) if m==2 else ((5,5),(2,2),(4,4)))
        assert Src==expected and toE==((0,0),)*3
    return Src+E


def finite_checks():
    for p,h in product((2,3),range(1,10)):
        B=image(p,h,(0,)*7)
        expected=(0,1,0,1,0,1,0) if p==2 else (0,2,1,0,2,1,0)
        assert tuple(cap(h,x) for x in expected)==B
        assert conductor(h,B)==ideal(h,6 if p==2 or h==1 else 12)
        for k in (0,4,5,7,8,11,12):
            assert image(p,h,ideal(h,k,p))==shift(h,p*k,B)
            # Exact physical restriction kernel in each source V slot:
            # lower ideal step, then add the absolute image wrap step.
            I=ideal(h,k,p)
            assert all((h-max(I[j],cap(h,h-w)))==
                       ((h-I[j])-(h-cap(h,I[j]+w))) for j,w in enumerate(weights(p)))
        J4,J5=(image(p,h,join_correction(p,h,k)) for k in (4,5))
        if p==2:
            extra=(0,1,0,0,0,0,0)
            assert J4==ideal(h,22)
            assert J5==shift(h,24,tuple(cap(h,y) for y in extra))
        else:
            assert J4==shift(h,24,B) and J5==shift(h,30,B)
        comparison_table(p,h)
        # First omitted coarse total U^(7p+1) is live for h>=p+1.
        r=(7*p+1)%7; val=(7*p+1)//7
        if h>p:
            assert val<shift(h,7*p,B)[r]
            assert val<join_correction(p,h,4,False)[r]

    # Normalized field valuations for actual full O_3 coefficient order.
    ev=[6*j+7*k for j,k in product(range(7),(0,1))]
    assert len({x%14 for x in ev})==14 and sum(x//14 for x in ev)==15
    vals={j for j in range(48) if any(j>=x and (j-x)%14==0 for x in ev)}
    assert 29 not in vals and all(n in vals for n in range(30,48))


def reciprocal_and_omissions():
    word=lambda pi,x:sum(((x>>(3-j))&1)<<(3-pi[j]) for j in range(4))
    # CP373/374 marked long second word d on both charts, old slot 11.
    assert word((0,1,3,2),10)==word((0,2,3,1),10)==9
    # p2 h>=4: 6V^9 maps to U^25. p3 h>=5: 3V^8 maps to U^31/2.
    for p,h,exponent,coefficient,j in ((2,4,25,6,9),(3,5,31,3,8)):
        assert p*j+7==exponent
        r=exponent%7; val=exponent//7
        B=image(p,h,(0,)*7)
        J5=image(p,h,join_correction(p,h,5))
        assert val<J5[r] and val>=join_correction(p,h,5,False)[r]
        assert val>=shift(h,7*p,B)[r]
        # Removing the actual shifted reciprocal k=5 leaves the same source
        # coefficient and the expected exponent, not the unshifted old gauge.
        assert exponent-p*5==p*(j-5)+7
        assert gcd(coefficient,p**h)==p
    # Retaining saturated p3 U^25 remains outside the embedded short correction.
    assert 25//7<image(3,5,join_correction(3,5,4))[25%7]
    assert 25//7>=join_correction(3,5,4,False)[25%7]


if __name__=="__main__":
    finite_checks()
    reciprocal_and_omissions()
    print("Both relative monic lattices, conductor masks and native/image/saturated quotients passed.")
    print("All finite heights 1..9, actual shifted long reciprocal losses and p3 normalization passed.")

