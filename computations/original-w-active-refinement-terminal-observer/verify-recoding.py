#!/usr/bin/env python3
"""Exact AP28I literal recoding and log-tail algebra controls; SymPy."""
import hashlib
import itertools
import json
import random
import sys
from sympy import Matrix, Rational as R, eye, zeros, diag

src=json.load(sys.stdin)
assert set(src)==set('wghr')
assert hashlib.sha256(src['h'].encode()).hexdigest()=='2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92'
for key,sha in [('w','4ec4ba21b29038f0eb9bf2f54962922378587d44'),('g','8bfba0a55128c5005aa668121edff18e87274af9'),('r','25923205a278c5986edac3827ad7a55a7655f6f2')]:
    x=src[key].encode()
    assert hashlib.sha1(f'blob {len(x)}'.encode()+b'\0'+x).hexdigest()==sha
assert 'same all-ones paths' in src['r'] and 'gR(v)=Q(v)' in src['r']

def move(x,y): return x,x^y
for x,y in itertools.product(range(2),repeat=2):
    a,b=move(x,y)
    assert a==x and b==(x^y) and (a^b)==y and move(a,b)==(x,y)

def at(a,ids): return a.extract(ids,ids)
rng=random.Random(310)
for _ in range(24):
    ks=[R(rng.randrange(2,7),rng.randrange(1,3)) for j in range(4)]
    gs=[Matrix([[1,k-1/k],[0,-1]]) for k in ks]
    g=diag(*gs)
    assert g*g==eye(8)
    for k,j in zip(ks,gs):
        assert (j.T*j).charpoly().all_coeffs()==[1,-k*k-k**-2,1]
    Q=g.T*g
    Didx=[2*j+rng.randrange(2) for j in range(4)]
    Cidx=[j for j in range(8) if j not in Didx]
    fD=g[:,Didx];fC=g[:,Cidx]
    A=at(Q,Didx);B=at(Q,Cidx)
    T=fD*eye(8)[Didx,:]*g
    M=A*at(Q.inv(),Didx)
    schur=A-Q.extract(Didx,Cidx)*B.inv()*Q.extract(Cidx,Didx)
    assert schur.inv()==at(Q.inv(),Didx)
    assert T*T==T and T*fD==fD and T*fC==zeros(8,4)
    assert (T*T.T).charpoly().all_coeffs()[:5]==M.charpoly().all_coeffs()
    assert A.det()*B.det()/Q.det()==M.det()
    kmax=max(ks);bound=((kmax**2+kmax**-2)/2)**2
    amp=sorted([1+(k-1/k)**2 for k in ks],reverse=True)
    pk=sorted([k**4 for k in ks],reverse=True)
    assert M==diag(*(1+(k-1/k)**2 for k in ks))
    pp=qq=R(1)
    for x,y in zip(amp,pk):
        pp*=x;qq*=y
        assert pp<=qq and x<=bound
    # Compare exact products for exp(2 sum (log singular - cap)+).
    for cap_exp in (R(1),R(5,4),R(2),R(3),R(9),R(20)):
        left=right=R(1)
        for x,y in zip(amp,pk):
            left*=max(1,x/cap_exp**2)
            right*=max(1,y/cap_exp**2)
        assert left<=right

# An exact worst-angle matrix test away from the zero offdiagonal case.
for a,b in [(R(1,9),9),(R(1,4),4),(R(1,25),25)]:
    for s in [R(1,3),R(2,3),R(1,2)]:
        Q=Matrix([[s*a+(1-s)*b,2*s*(1-s)*(a-b)],[2*s*(1-s)*(a-b),(1-s)*a+s*b]])
        # General spectrum of this rational algebra control may be intermediate.
        for X in (Q-a*eye(2),b*eye(2)-Q):
            assert all(X[i,i]>=0 for i in range(2)) and X.det()>=0
        assert Q[0,0]*Q.inv()[0,0] <= (a+b)**2/(4*a*b)
print('W, GC, AP28H and literal physical recoding: exact pins')
print('4 original bit actions preserve x and swap y with x+y')
print('24 orthogonal recoding controls: observer Gram and volume')
print('144 exact capped-tail products and 9 quadratic bound controls')
