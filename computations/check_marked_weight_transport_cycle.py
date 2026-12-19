#!/usr/bin/env python3
"""Actual marked be edges and finite two-receiver transport checks."""

from itertools import product
from check_literal_bit_pasting import W, W6, P, word, E, mask0, mask3
from check_relative_twisted_monic_order import ideal, image, shift


def state(s):
    return tuple(map(int,s))


def mark(p,pair):
    k,words=next((k,w) for (j,k),w in P[p].items() if j==pair)
    return k,words,tuple(W[p].index(x) for x in words)


def monomial(n,k):
    q,r=divmod(k,7)
    return tuple(6**q%n if i==r else 0 for i in range(7))


def ushift(n,v,k=1):
    out=[0]*7
    for i,x in enumerate(v):
        q,r=divmod(i+k,7)
        out[r]=6**q*x%n
    return tuple(out)


def sub(n,v,w):
    return tuple((a-b)%n for a,b in zip(v,w))


def cardinal_log(mask,h):
    return sum(h-a for a in mask)


def belongs(v,mask,p):
    return all(x%p**m==0 for x,m in zip(v,mask))


def actual_edges():
    m,k,mp=map(state,("0123","0312","0132"))
    # E[2]=be. E[0]=cd. Full tuple read tags follow slot order, not
    # ambiguous stationary use of the matching name M.
    assert E[2]=={5,10} and E[0]=={6,9}
    assert mark(k,2)==mark(mp,2)==(4,(5,10),(1,2))
    assert mark(m,2)==(5,(5,10),(0,3))
    assert mark(mp,0)==(5,(6,9),(0,3))
    last=state("0321") # site move (13) on the first-lap K-to-M' edge
    assert tuple(last[i] for i in k)==mp
    assert all(word(last,x)==x for x in E[2])
    # The full double lap restores order, not merely the matching name.
    states=[m]
    for g in tuple(map(state,("0213","0132","0321")))*2:
        old=states[-1]
        new=tuple(g[i] for i in old)
        common=set(W[old]) & set(W[new])
        assert len(common)==2 and all(word(g,x)==x for x in common)
        assert tuple(i for i,x in enumerate(W[old]) if x in common)==tuple(i for i,x in enumerate(W[new]) if x in common)
        states.append(new)
    assert states[3]==mp and states[6]==m
    rho=state("0132") # whole one-lap return (23), not that last site move
    assert {word(rho,x) for x in E[2]}==E[0]
    assert {word(rho,x) for x in E[0]}==E[2]
    assert tuple(rho[x] for x in rho)==m
    assert mask0&E[2]=={10} and mask3&E[2]=={5}
    assert {word(rho,x) for x in mask3}&E[2]=={10}


def finite_old(p,h):
    n=p**h; z=(0,)*7
    if p in (2,3):
        q4,q5=ideal(h,4),ideal(h,5)
        assert cardinal_log(q4,h)-cardinal_log(q5,h)==1
        # The exact scalar multiplication kernel is not a kernel of the
        # typed Q5 -> Q4 inclusion. Tests use actual U^4-scaled words.
        torsor=tuple(p**(h-1) if i==2 else 0 for i in range(7))
        assert ushift(n,torsor,4)!=z and ushift(n,torsor,5)==z
        assert belongs(ushift(n,torsor,4),q4,p)
        # Ordinary drop on one retained word detects U^4 already at h=1.
        assert not belongs(monomial(n,4),q5,p)
        # Strict support with only that word has B=U^7, no overflow. The
        # normalized scalar mismatch is still U^3-U^2 when B is live.
        s,l=monomial(n,3),monomial(n,2)
        assert ushift(n,s,4)==ushift(n,l,5)==monomial(n,7)
        assert (ushift(n,sub(n,s,l),5)!=z)==(h>=2)
        # Common anti-pair graph: long a=1, short a=U; same physical U^5.
        assert ushift(n,monomial(n,1),4)==ushift(n,monomial(n,0),5)
        assert ushift(n,sub(n,monomial(n,1),monomial(n,0)),5)!=z
    # Same-labelled-scalar agreement at good primes, including the p5 lane.
    allones=(1,)*7
    assert sub(n,ushift(n,allones),allones)==tuple(5%n if i==0 else 0 for i in range(7))
    if p==5:
        exceptional=(5**(h-1),)*7
        assert exceptional!=z and ushift(n,exceptional)==exceptional
    else:
        assert (5*p**(h-1))%n!=0


def shifted(p,h):
    n=p**h; short,long=4*p,5*p
    S4,S5=ideal(h,4,p),ideal(h,5,p)
    B4,B5=image(p,h,S4),image(p,h,S5)
    T4,T5=ideal(h,short),ideal(h,long)
    assert cardinal_log(S4,h)-cardinal_log(S5,h)==min(p,h)
    emb=min(p,max(0,h-1))
    assert cardinal_log(B4,h)-cardinal_log(B5,h)==emb
    assert shift(h,p,B4)==B5
    sat=(0 if h==1 else 2) if p==2 else (0 if h==1 else 2 if h==2 else 3)
    assert cardinal_log(T4,h)-cardinal_log(T5,h)==sat
    hit=sum(max(0,b-a) for a,b in zip(B4,T5))
    assert hit==(0 if h==1 else 1)
    miss=[k for k in range(short,long)
          if (monomial(n,k)!=(0,)*7 and not belongs(monomial(n,k),B4,p))]
    assert miss==([9] if p==2 and h>=2 else
                  [13,14] if p==3 and h>=3 else [13] if p==3 and h==2 else [])
    amb=shift(h,1,B4)
    ker=cardinal_log(B4,h)-cardinal_log(amb,h)
    assert ker==(h>=p+1)
    assert cardinal_log(T4,h)-cardinal_log(shift(h,1,T4),h)==(h>=2)
    if h>=2:
        first=monomial(n,short+1)
        assert not belongs(first,B4,p) and not belongs(first,T5,p)
        # Any putative coefficient representative for that class differs
        # from U only by terms in I_p plus Ann(U^(4p)); mod p both have no U term.
        r=short%7
        assert 7-r>=2 and p>=2
    # The shifted strict support goes live later than the ordinary drop.
    B=monomial(n,7*p)
    assert (B!=(0,)*7)==(h>=p+1)
    assert ushift(n,monomial(n,3*p),4*p)==ushift(n,monomial(n,2*p),5*p)==B
    assert (ushift(n,sub(n,monomial(n,3*p),monomial(n,2*p)),5*p)!=(0,)*7)==(h>=p+1)


if __name__=="__main__":
    actual_edges()
    for p,h in product((2,3,5,7,11),range(1,8)): finite_old(p,h)
    for p,h in product((2,3),range(1,9)): shifted(p,h)
    print("Actual fixed be versus true sheet return, stationary/transported cuts,")
    print("reciprocal graph, exact p5 lane and all shifted finite masks passed.")

