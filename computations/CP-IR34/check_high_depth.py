"""Exact finite checks of IR34 (19)-(21) and the matrix factorization using check_disjoint.py."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CP-IR33"))
from check_disjoint import boundary, coeffs, mod


def bernoulli(n):
    b = [F(1)]
    for i in range(1, n+1):
        b.append(-sum(comb(i+1, j)*y for j,y in enumerate(b))/(i+1))
    return b


def mask(d, a, q):
    return (2*d*a//q)%2 - 2*a//q


def unit_moment(i, p, r, d, bern):
    q = p**r
    primitive = next(a for a in range(2,p) if len({pow(a,j,p) for j in range(p-1)}) == p-1)
    colem = F(0)
    full = F(0)
    for j in range(1,r+1):
        n = j*(p-1) - (i-1)
        b = (-1)**(j-1)*comb(r,j)*(1-p**(n-1))*bern[n]/n
        colem += b*(primitive**n - 1)
        full += b*(F(2)**(1-n)-2)*(1-F(d)**(1-n))
    unsmoothed = colem/(F(primitive)**(1-i)-1)
    assert mod((2**i-2)*(1-d**i)*unsmoothed-full,q)==0
    return mod(full,q),mod(unsmoothed,q)


def pair_series(c, u, i, r, q, sign):
    # Taylor coefficients of the regular part at c. Convention in check_disjoint.ev.
    return [comb(i+j-1,j)*( (-1)**j*pow(c+u,-i-j,q) if c!=-u else 0 )
            + sign*comb(i+j-1,j)*( pow(u-c,-i-j,q) if c!=u else 0 )
            for j in range(r)]


def check_case(p, r, d, m, bern, stats):
    q = p**r
    s, h, w = 7, 3, 1
    assert 2*d*m<p and 2<s<p-1
    weights = [mask(d,t,q) for t in range(q)]
    prev = [mask(d,j,q//p) for j in range(q//p)]
    for j,t in enumerate(prev):
        assert sum(weights[j::q//p])==t
        for c in range(-m,m+1):
            assert weights[(c+p*j)%q]==t
            stats["translations"] += 1
    for i in range(1,s+1):
        power = sum(v*pow(t,i,q) for t,v in enumerate(weights) if v) % q
        if i%2:
            exact=(F(2)**(-i)-2)*(1-F(d)**(-i))*bern[i+1]/(i+1)
            assert power == mod(exact,q)
        else:
            assert power==0
        stats["positive_moments"] += 1
    inverse = [0]*(s+1)
    active = [(t,v) for t,v in enumerate(weights) if v and t%p]
    for i in range(1,s+1):
        inverse[i]=sum(v*pow(t,-i,q) for t,v in active)%q
        if i%2==0:
            assert inverse[i]==0
        elif i>=3:
            mom,g=unit_moment(i,p,r,d,bern)
            assert inverse[i]==mom
            stats["inverse_moments"]+=1
            if g%p==0:
                stats["irregular"]+=1
                assert (p,i)==(37,5)
    shifts = {}
    for u in range(1,m+1):
        active = [(t+u,v) for t,v in enumerate(weights) if v and (t+u)%p]
        for i in range(1,s+1):
            shifts[u,i]=sum(v*pow(t,-i,q) for t,v in active)%q
            assert shifts[u,i]==(inverse[i]+mod(boundary(u,i,d),q))%q
            stats["shifted_terms"]+=1
    # Common pole moments and every positive nonpole class.
    allm = [sum(v*pow(t,j,q) for t,v in enumerate(weights) if v)%q for j in range(r)]
    local = {c:[sum(v*pow(z,j,q) for z,v in enumerate(weights[c::p]) if v)%q
                for j in range(r)] for c in range(m+1,p//2+1)}
    for a in range(w+1,m+1):
        for r0 in range(1,s+1):
            for b in range(1,w+1):
                for l in range(1,h+1):
                    co=coeffs(a,r0,b,l)
                    value=sum(mod(v,q)*shifts[u,i] for (u,i),v in co.items())%q
                    rational=sum(v*boundary(u,i,d) for (u,i),v in co.items())
                    body=sum(mod(v,q)*inverse[i] for (u,i),v in co.items() if i>=3 and i%2)
                    assert value==(mod(rational,q)+body)%q
                    pole=0
                    for c in range(-m,m+1):
                        for (u,i),v in co.items():
                            rr=pair_series(c,u,i,r,q,-1)
                            pole+=mod(v,q)*sum(p**j*rr[j]*allm[j] for j in range(1,r,2))
                    regular=0
                    for c,cp in local.items():
                        e=pair_series(c,a,r0,r,q,1)
                        o=pair_series(c,b,l,r,q,-1)
                        for j in range(r):
                            col=sum(o[t]*p**t*cp[j+t] for t in range(r-j))
                            regular+=p**j*e[j]*col
                    assert value==(pole*pow(2,-1,q)+regular)%q
                    stats["factorizations"]+=1


if __name__=="__main__":
    cases=[(13,4,3,2),(17,3,3,2),(23,3,5,2),(23,3,3,3),
           (29,3,7,2),(31,3,5,3),(37,3,3,4),(37,3,5,3),
           (43,2,7,3),(47,2,5,4)]
    bern=bernoulli(max(r*(p-1) for p,r,d,m in cases))
    stats={k:0 for k in ("translations","positive_moments","inverse_moments","irregular",
                          "shifted_terms","factorizations")}
    for case in cases:
        check_case(*case,bern,stats)
    print(stats)
