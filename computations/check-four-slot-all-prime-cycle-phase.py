#!/usr/bin/env python3
"""Exact support-span, determinant phase, and common-lattice gluing controls."""
from itertools import combinations, permutations, product
from math import prod
from random import Random
from pathlib import Path
from runpy import run_path

EDGES=((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
TRIADS=((0,1,3),(0,2,4),(1,2,5),(3,4,5))
SQUARES=((0,3,5,2),(0,4,5,1),(1,3,4,2))
MATCHINGS=((0,5),(1,4),(2,3))
MASK=lambda it:sum(1<<j for j in it)
TM=tuple(map(MASK,TRIADS))
SM=tuple(map(MASK,SQUARES))
TOTAL=(1<<6)-1
INF=10**9


def val(x,p,e=1):
    if not x:
        return INF
    j=0
    while x%p==0:
        x//=p; j+=1
    return e*j


def active(support,weights,N,k):
    def weight(mask):
        return sum(weights[j] for j in range(6) if mask>>j&1)
    span={0}
    for tri in TM:
        if not (tri&~support) and weight(tri)<N:
            span|={a^tri for a in span}
    return tuple(c for c in SM if not (c&~support) and weight(c)<k and c not in span)


def diagdet(d,b,sub=None):
    m=[[0]*4 for _ in range(4)]
    for j in range(4): m[j][j]=d[j]
    for (i,j),v in zip(EDGES,b):m[i][j]=m[j][i]=v
    S=tuple(range(4)) if sub is None else sub
    return sum((-1)**sum(order[i]>order[j] for i,j in combinations(range(len(order)),2)) *
               prod(m[i][j] for i,j in zip(S,order))
               for order in permutations(S))


def fastdet(d,b):
    a,z,c,f,h,j=b
    return (prod(d) - sum(b[k]**2*prod(d[v] for v in range(4) if v not in edge)
                          for k,edge in enumerate(EDGES))
            +sum(prod(b[k]**2 for k in m) for m in MATCHINGS)
            +2*(a*z*f*d[3]+a*c*h*d[2]+z*c*j*d[1]+f*h*j*d[0])
            -2*sum(prod(b[k] for k in m) for m in SQUARES))


def signed(b,s):
    return tuple(-x if s>>j&1 else x for j,x in enumerate(b))


def pure_span_checks():
    cases=0
    for weights in product((-1,0,1,2,3),repeat=6):
        support=MASK([j for j,v in enumerate(weights) if v>=0])
        for k in range(1,11):
            for N in (k,k+2):
                bits=active(support,weights,N,k)
                assert len(bits)<=1
                cases+=1
    return cases


def finite_inverse_checks():
    rng=Random(1703)
    cases=0
    for _ in range(150):
        p=rng.choice((2,3,5));e=rng.choice((1,2)) if p==2 else 1
        b=tuple(rng.choice((0,1,2,3,4,5,8,9,16,25)) for j in range(6))
        d=tuple(rng.randrange(-4,7) for j in range(4))
        support=MASK([j for j,v in enumerate(b) if v])
        weights=tuple(val(x,p,e) for x in b)
        k=rng.randrange(1,9);N=k+rng.randrange(3)
        wild=2*val(2,p,e)
        extra=active(support,weights,N-wild,k-wild)
        A,B=p**((k+e-1)//e),p**((N+e-1)//e)
        group={}
        tri_sub=tuple(combinations(range(4),3))
        for t in range(64):
            edge=signed(b,t)
            label=tuple(diagdet(d,edge,S)%B for S in tri_sub)
            D=fastdet(d,edge)
            if t==0:
                assert D==diagdet(d,edge)
            group.setdefault(label,set()).add(D%A)
        assert all(len(vals)==1+len(extra) for vals in group.values()), (d,b,p,e,N,k,extra)
        cases+=1
    return cases


def pattern_bits(p,b,d,N,k,given,compare_tri_vals=False,wild=False):
    # Evaluate all eight forest-normalized candidates; star at vertex zero.
    e=2 if wild else 1
    tri_sub=tuple(combinations(range(4),3))
    M=p**((N+e-1)//e)
    def measurements(edge):
        T=tuple(diagdet(d,edge,S) for S in tri_sub)
        tri=tuple(min(N,val(x,p,e)) for x in T) if compare_tri_vals else tuple(x%M for x in T)
        return tri,min(k,val(fastdet(d,edge),p,e))
    target=measurements(signed(b,given))
    return {i for i in range(8) if measurements(signed(b,i<<3))==target}


def minimal_unsat(sets):
    assert not set.intersection(*sets)
    for i in range(len(sets)):
        assert set.intersection(*(s for j,s in enumerate(sets) if i!=j))


def common_lattice_checks():
    # Diagonals globally fixed in Z[i]; rational coefficients exact.
    # At (1+i), (3), and (2+i), respectively, the three square signs are -++.
    b=tuple((2,3,5)[next(i for i,m in enumerate(MATCHINGS) if j in m)]**4 for j in range(6))
    d=(30**5,)*4
    sets=[]
    for p,s in ((2,1<<1),(3,0),(5,0)):
        k=5 if p==2 else 1
        sets.append(pattern_bits(p,b,d,k,k,s,True,p==2))
        assert len(sets[-1])==4
    minimal_unsat(sets)
    # Every square character is now irrelevant; the four opposite triangle
    # characters have odd total. Failure cannot be witnessed by three primes.
    pp=(2,3,5,7)
    d=(1,)*4
    b=tuple((pp[i]*pp[j])**12 for i,j in EDGES)
    sets=[]
    for i,p in enumerate(pp):
        k=5 if p==2 else 1
        s=1<<3 if i==0 else 0  # edge 23 in 1-based notation belongs to opposite triangle
        sets.append(pattern_bits(p,b,d,k,k,s,True,p==2))
        assert len(sets[-1])==4
    minimal_unsat(sets)


def wild_checks():
    data=run_path(str(Path(__file__).with_name("check-witt-ramified-triangle-phase.py")))
    add,mul,scale,integer,norm,order=data["wa"],data["wm"],data["ws"],data["wi"],data["wn"],data["wv"]
    pi=((1,1),(0,0));omega=((0,0),(1,0));t=integer(1)
    for H in range(1,8):
        t=mul(t,pi)
        if H<3:
            continue
        # A true W(F4)[i] unit times pi^H; reduction to the Gaussian subcase
        # also checked. All entries are from the single ring Z[i,omega].
        for a in (t,mul(t,omega)):
            d=mul(pi,a)
            unit=integer(1)
            b=(unit,a,unit,unit,a,unit)
            def equiv(edge,S):
                M=[[d if i==j else integer(0) for j in range(4)] for i in range(4)]
                for (i,j),v in zip(EDGES,edge):
                    M[i][j]=M[j][i]=v
                total=integer(0)
                for order_ in permutations(S):
                    term=integer((-1)**sum(order_[i]>order_[j] for i,j in combinations(range(len(S)),2)))
                    for i,j in zip(S,order_):
                        term=mul(term,M[i][j])
                    total=add(total,term)
                return total
            neg=(integer(-1),)+b[1:]
            r=tuple(range(4))
            assert (order(equiv(b,r),2),order(equiv(neg,r),2))==(2*H+4,4)
            for S in combinations(r,3):
                x,y=equiv(b,S),equiv(neg,S)
                assert order(x,2)==order(y,2)==H+2
                assert order(add(x,scale(y,-1)),2)==(H+4 if 0 in S and 1 in S else float("inf"))
            # The aggregate chord divisor equals the actual phase loss at the
            # ramified prime because both high chords have exact depth H.
            weights=tuple(order(x,2) for x in b)
            assert len(active(TOTAL,weights,H,1))==1
            assert not active(TOTAL,weights,H+1,1)
            assert norm(a)==2**(2*H)


if __name__=="__main__":
    n=pure_span_checks()
    m=finite_inverse_checks()
    common_lattice_checks()
    wild_checks()
    print(f"PASS: {n} weighted support/depth systems, {m} exact finite determinant reconstructions, "
          "minimal 3-prime square and 4-prime triangle conflicts, 10 wild precision examples")
