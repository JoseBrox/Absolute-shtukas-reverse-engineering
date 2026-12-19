"""Actual CP395 window placements, packet cutoffs, and formal clocks."""
from fractions import Fraction as Q
from math import comb, inf
from pathlib import Path
from runpy import run_path
from collections import Counter

A=run_path(str(Path(__file__).with_name('check_common_active_filtered_comparison.py')))
ds=((0,1,2,3),(0,1,3,2),(0,2,1,3),(0,2,3,1),(0,3,1,2),(0,3,2,1))
N=frozenset(map(frozenset,((0,1),(2,3))))
foreign=[]
assert len({A['src168'](d) for d in ds})==6
for d in ds:
    r,m,_,_=d
    assert r==0 and d in A['tags'] and A['src168'](d)[0]==(1,-1,-1,-1)
    owner=A['p390']['mat'](d)
    assert owner in A['reps'] and A['mn'](owner,r)==m
    ell=int(A['targ168'](d,m,1)[0]==A['targ168'](d,1,1)[0])
    assert ell==int(owner==N)
    if ell==0: foreign.append(d)
assert foreign==list(ds[2:])

def mass(xs): return max(sum(x for x in xs if x>0),-sum(x for x in xs if x<0))
for h in range(6):
    for k in range(6):
        a,b=2**h,2**k; n0=min(a,3*b)
        w=(a,-a,0) if a<=3*b else (b,b,b)
        assert mass(w)==n0 and (w[0]-w[2])%a==(w[1]-w[2])%a==sum(w)%b==0
        for x in range(1-n0,n0):
            same=range(x+a*((1-n0-x+a-1)//a),n0,a)
            for y in same:
                for z in same:
                    if (x or y or z) and (x+y+z)%b==0: assert mass((x,y,z))>=n0

def types(n):
    return [(x,y,z) for x in range(n+1) for y in range(n-x+1) for z in range(n-x-y+1)]
def reading(c,h,k):
    x,y,z=c
    return ((x-z)%2**h,(y-z)%2**h,(x+y+z)%2**k)
for n in range(1,13):
    cs=types(n)
    assert len(cs)==comb(n+3,3)
    assert len({(x-z,y-z) for x,y,z in cs})==(3*n*n+3*n+2)//2
    for h in range(6):
        for k in range(6):
            assert (len({reading(c,h,k) for c in cs})==len(cs))==(n<min(2**h,3*2**k))
assert Counter(Counter(reading(c,3,1) for c in types(6)).values())=={1:76,2:4}
for i in range(4):
    assert reading(tuple(6 if j==i else 0 for j in (1,2,3)),3,1)==reading(
        tuple(0 if j==i else 2 for j in (1,2,3)),3,1)

def v2(n):
    n=abs(n)
    return (n & -n).bit_length()-1 if n else inf
def clock(b,cap,a,d,m,mode,L=0):
    assert 0<cap<b*b
    mu=nu=inf
    for i in range(1,cap+1):
        for r in range(1,i+1):
            j=i-r
            if mode=='label': moment=0
            elif mode=='trace': moment=m if j==0 else 0
            else: moment=L if j==0 else inf
            w=i*a+j*d+v2(comb(i,r))+moment
            if r%3: mu=min(mu,w)
            else: nu=min(nu,w)
    return mu,nu
checks=0
for b in (2,3,4,5):
    m=(b*b-1).bit_length()
    assert b*b<=2**m<=2*b*b
    for mm in range(m,m+1+(2**m==b*b)):
        for a in map(Q,('1/4','3/4','1','2')):
            for d in map(Q,('1/10','1/2','1/4','4')):
                mu=min(a+mm,2*a+d+1,3*a+d)
                terms=(3*a+mm,4*a+d+2,5*a+2*d+1,7*a+d)
                for cap in range(3,b*b):
                    nu=min(z for z,i in zip(terms,(3,4,5,7)) if i<=cap)
                    assert clock(b,cap,a,d,mm,'trace')==(mu,nu)
                    assert clock(b,cap,a,d,mm,'label')==(a,3*a)
                    assert clock(b,cap,a,d,mm,'dedup',3)==(a+3,3*a+3)
                    checks+=1
a,d=Q(1,4),Q(1,2)
assert [clock(3,i,a,d,4,'trace') for i in range(3,9)]==[
    (Q(5,4),z) for z in (Q(19,4),Q(7,2),Q(13,4),Q(13,4),Q(9,4),Q(9,4))]
phases=((Q(1),Q(4)),(Q(1),Q(1,4)),(Q(3,4),Q(1,10)),(Q(1,4),Q(1,2)))
for j,(a,d) in enumerate(phases):
    c=(3*a+4,4*a+d+2,5*a+2*d+1,7*a+d)
    assert c[j]<min(z for k,z in enumerate(c) if k!=j)
print('six verified old placements, packet collisions, and',checks,'power/weight chambers PASS')
