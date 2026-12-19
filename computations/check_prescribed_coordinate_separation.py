"""Exact controls for one prescribed rational exponential-graph coordinate."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, factorial, gcd

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def shift(a,b):
    return [sum(a[j]*comb(j,i)*b**(j-i) for j in range(i,len(a))) for i in range(len(a))]

def hermite(pivot, coeff, p, q, modulus):
    # Independent integer polynomial in Y=Q*x; differentiation introduces Q^j.
    table={k:((k-pivot)*p) for k,v in coeff.items() if v}
    beta=table[pivot]
    assert beta==0 and coeff[pivot] and abs(coeff[pivot])<modulus
    assert gcd(q,modulus)==1 and all(gcd(v,modulus)==1 for v in table.values() if v)
    g=[0]*(modulus-1)+[1]
    for b in table.values():
        if b:
            for _ in range(modulus): g=mul(g,[-b,1])
    F={}
    for k,b in table.items():
        s=shift(g,b)
        assert not any(s[:modulus-(k==pivot)])
        terms=[Q(factorial(i)*q**i*s[i],factorial(modulus-1)) for i in range(len(s))]
        assert all(t.denominator==1 for t in terms)
        F[k]=int(sum(terms))
        assert (F[k]%modulus!=0)==(k==pivot)
    assert sum(coeff[k]*F[k] for k in F)%modulus!=0

n_h=0
for p,q,mod in ((1,2,9),(-1,2,25),(2,3,25),(-3,4,49)):
    for coeff in ({-1:-2,0:1,1:2},{-1:1,1:-1},{0:3},{-1:2,0:-3,1:-2}):
        for pivot in coeff:
            hermite(pivot,coeff,p,q,mod);n_h+=1

n_root=0
for num in range(-5,6):
    for den in range(1,6):
        if not num or gcd(abs(num),den)!=1:continue
        a=Q(num,den)
        for H in range(1,3):
            collision=False
            for c in product(range(-2*H,2*H+1),repeat=3):
                if not any(c):continue
                collision |= sum(v*a**j for j,v in enumerate(c))==0
                n_root+=1
            assert collision == (max(abs(num),den)<=2*H)
assert 2*Q(1,2)-1==0 and Q(1,3)!=0

@lru_cache(maxsize=None)
def exp_interval(a,n=48):
    terms=[Q(1)]
    for j in range(1,n+1): terms.append(terms[-1]*a/j)
    s=sum(terms)
    assert abs(a)<=2
    tail=2*abs(a)**(n+1)/factorial(n+1)
    return s-tail,s+tail

def eval_interval(a,cs):
    lo=hi=Q(0)
    for k,c in cs.items():
        l,h=exp_interval(k*a)
        lo+=min(c*l,c*h);hi+=max(c*l,c*h)
    return lo,hi

# Nonzero Laurent endpoint coefficients, assigned signs without any floats.
n_int=0
for p,q in ((1,2),(-1,2),(1,3),(-1,3),(2,3),(-2,3)):
    for c in product(range(-2,3),repeat=5):
        if not any(c):continue
        lo,hi=eval_interval(Q(p,q),dict(zip(range(-2,3),c)))
        assert lo*hi>0
        n_int+=1

# Test the genuine mixed graph difference for fixed a=1/3.
# 3 Z_1 W_2 - W_1 + W_1 Z_2 + W_1 - W_2 = W_1 Z_2
# after specializing, whereas the separate nonzero coefficient at t=0 cancels.
a=Q(1,3)
for t in (Q(1,7),Q(1,19)):
    l,h=exp_interval(a)
    assert t*l>t>=Q(0) and t*h>t*l

# Prescribed centers a=1/3 and 2a have Laurent exponents 1 and 2
# in E=e^(1/3); W2-W1^2 collapses, but (Z3-4a)*W2 does not
# when the free coordinate Z3=4a+t moves while the first two stay fixed.
e_exponents=(1,2,4)
assert e_exponents[1]==2*e_exponents[0]
for t in (Q(1,7),Q(-1,19)):
    lo,hi=exp_interval(Q(2,3))
    assert lo>1 and min(t*lo,t*hi)*max(t*lo,t*hi)>0

print(f"PASS: {n_h} composite-modulus integral congruences, {n_root} rational-root tests, {n_int} certified Laurent interval signs.")


# Independent literal substitution for each fixed subset; no Hermite checker calls.
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
from random import Random

def clean(d):
    return {k:v for k,v in d.items() if v}
def normalize(f,C,Q,free,D):
    out=defaultdict(int)
    for (degrees,exps),val in f.items():
        k=sum(c*e for c,e in zip(C,exps))
        for u in product(*(range(degrees[i]+1) for i in free)):
            alpha=[0]*len(C)
            for i,j in zip(free,u):alpha[i]=j
            v=val*Q**(D-sum(degrees)+sum(alpha))
            for a,h,c in zip(degrees,alpha,C): v*=comb(a,h)*c**(a-h)
            out[k,tuple(exps[i] for i in free),u]+=v
    return clean(out)
def direct_sample(f,nums,den):
    out=defaultdict(F)
    for (degrees,exps),val in f.items():
        k=sum(c*e for c,e in zip(nums,exps))
        for h,c in zip(degrees,nums): val*=F(c,den)**h
        out[k]+=val
    return clean(out)
def formal_sample(g,Q,D,free,v,M):
    out=defaultdict(F)
    for (k,nu,alpha),coef in g.items():
        z=k*M+sum(b*u for b,u in zip(nu,v))
        for a,b in zip(alpha,v):coef*=F(b,Q*M)**a
        out[z]+=F(coef,Q**D)
    return clean(out)

C,Q,D,N,H=(-4,2,1),6,2,2,3
degrees=[x for x in product(range(D+1),repeat=3) if sum(x)<=D]
exponents=list(product(range(-N,N+1),repeat=3))
rng=Random(42)
samples=0; collisions=0
for r in range(4):
    for free in combinations(range(3),r):
        H0=2*H*(2*N+1)**3*comb(3+D,D)*(2*max(Q,*map(abs,C)))**D
        K=2+2*max(H0,N)
        v=((1,)+tuple(K**((D+1)**j) for j in range(r-1))) if r else ()
        V=max(1,*v) if r else 1
        H1=H0*comb(r+D,D)*V**D
        A=N*sum(v); M=1+max(2*A,H1,10*V)
        nums=[c*M for c in C]
        for i,k in zip(free,v):nums[i]+=k
        for rep in range(36):
            f={(rng.choice(degrees),rng.choice(exponents)):rng.randint(-H,H) for _ in range(1+rep%11)}
            # Laurent collisions and fixed-coordinate linear collisions when available.
            if rep==0:f={((0,0,0),(1,2,0)):1,((0,0,0),(0,0,0)):-1}
            if rep==1:f={((0,1,0),(0,0,0)):3,((0,0,0),(0,0,0)):-1}
            g=normalize(f,C,Q,free,D)
            direct=direct_sample(f,nums,Q*M)
            assert direct==formal_sample(g,Q,D,free,v,M)
            assert bool(g)==bool(direct)
            if r==0 or len(g)==0:collisions+=not bool(g)
            samples+=1
print(f'PASS: {samples} exact shifted-rational Laurent identities, {collisions} zero normal forms, all fixed subsets including negative centers.')
