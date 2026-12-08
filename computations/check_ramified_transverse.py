#!/usr/bin/env python3
"""Exact local-ideal and trace checks for F0.5c-A3 (stdlib only).
Trace checks use the actual monogenic extension pi**e=p, not just the
abstract different bound. They are finite tests, not a proof of GP.
"""
from fractions import Fraction as Q
from math import gcd


def vp(n, p):
    n = abs(n)
    assert n != 0
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def trace_exp(n, e, delta):
    return (n + delta) // e


def monogenic_trace_exp(n, p, e):
    # O_E basis pi^0,...,pi^(e-1); P^n basis pi^n,...,pi^(n+e-1).
    # Tr(pi^j)=0 if e does not divide j, else e*p^(j/e).
    return min(vp(e,p) + j//e for j in range(n,n+e) if j%e==0)


def check_local_complex():
    triples = checks = 0
    for a in range(1,31):
        for b in range(1,31):
            if gcd(a,b)!=1:
                continue
            c=a+b
            triples+=1
            for p in (2,3,5,7,11,13):
                k=[vp(n,p) for n in (a,b,c)]
                r=[int(x>0) for x in k]
                assert sum(r)<=1
                for e in (1,2,3,4,5,7,9):
                    delta=e-1+e*vp(e,p)  # pure Eisenstein model
                    # Row (a,b,-c) with reduced inverse radicals is onto O_E.
                    assert min(e*x-y for x,y in zip(k,r))==0
                    # Maximal minors of (additive row; transverse row (1,-1,0)).
                    # They are, up to sign, c times each pair of frame generators.
                    nred=min(e*k[2]-r[i]-r[j] for i,j in ((0,1),(0,2),(1,2)))-delta
                    npull=min(e*k[2]-e*r[i]-e*r[j] for i,j in ((0,1),(0,2),(1,2)))-delta
                    assert nred==e*k[2]-sum(r)-delta
                    assert npull==e*k[2]-e*sum(r)-delta
                    assert nred-npull==(e-1)*sum(r)
                    assert monogenic_trace_exp(nred,p,e)==k[2]-sum(r)
                    assert monogenic_trace_exp(-delta,p,e)==0
                    for x in r:
                        assert monogenic_trace_exp(-x-delta,p,e)==-x
                    # The correction consumes the tame different, with only
                    # excess wild/outside-boundary different surviving.
                    J=nred-e*(k[2]-sum(r))
                    assert J==(e-1)*sum(r)-delta and J<=0
                    checks+=1
    print('primitive triples:',triples,'local correction/trace checks:',checks)


def check_trace_and_character():
    trace_checks=char_checks=tower_checks=0
    for p in (2,3,5,7,11):
        for e in range(1,15):
            delta=e-1+e*vp(e,p)
            for n in range(-50,51):
                assert trace_exp(n,e,delta)==monogenic_trace_exp(n,p,e)
                trace_checks+=1
            for bad in (0,1):
                excess=Q(delta-(e-1)*bad,e)
                assert excess>=0
                for j in range(-3*e,3*e+1):
                    s=Q(j,e)
                    before=(s+Q(delta,e)).__floor__()-s
                    after=(s+excess).__floor__()-s
                    assert before>=0 and after>=-1 and after<=excess
                    if bad and e%p!=0:
                        assert excess==0 and after==s.__floor__()-s
                    char_checks+=1
            for f in (1,2,3,4,5,7):
                delta2=f-1+f*vp(f,p)
                total=delta2+f*delta
                for n in range(-20,21):
                    assert trace_exp(trace_exp(n,f,delta2),e,delta)==trace_exp(n,e*f,total)
                    tower_checks+=1
    print('monogenic trace checks:',trace_checks,'character slope checks:',char_checks,'tower composition checks:',tower_checks)


if __name__=='__main__':
    check_local_complex()
    check_trace_and_character()
