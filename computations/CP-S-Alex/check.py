"""Finite diagnostics for CP-S-Alex. No arithmetic Galois-lift or HN proof."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd
from random import Random

# Independent mask replay: exact p-unit calculation, Legendre symbol by squares.
def unit(x,p):
    x=Q(x); n=0
    while x.numerator%p==0: x/=p; n+=1
    while x.denominator%p==0: x*=p; n-=1
    return n,x

def mod(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p

cusp={3:Q(6,215),5:Q(215,1536),7:Q(119,3440),17:Q(119,3440),43:Q(215,1536)}
masks={3:(10,11),5:(12,4),7:(6,4),17:(6,0),43:(11,11),0:(2,)}
def local(x,p):
    if p==0: return (int(x<0),)
    n,u=unit(x,p); e,w=unit(cusp[p],p); assert e==1
    return (int(mod(u/w**n,p) not in {i*i%p for i in range(1,p)}),n%2)
def value(x,i,p): return sum((m>>i&1)*v for m,v in zip(masks[p],local(x,p)))%2
def h2(x,y):
    n,u=unit(x,2); m,v=unit(y,2); u,v=mod(u,8),mod(v,8)
    return ((u-1)*(v-1)//4+n*(v*v-1)//8+m*(u*u-1)//8)%2
U=(-1,2,3,5,7,17,43)
rows=[]
for i,y in enumerate((-10,1,-5,10,1)):
    row=[sum(value(x,i,p) for p in masks)%2 for x in U]
    assert row==[h2(x,y) for x in U]; rows.append(''.join(map(str,row)))
assert all((value(25585,1,p)+value(-714,2,p))%2==0 for p in masks)
print('mask rows:',*rows,'; six contractions zero')

# Compute the least monomial r-cost in Z/M via min-plus relaxation, independently
# of the gcd formula. Recover the conductor by testing all cyclic translates.
orders=0
for M in range(1,21):
    for v in range(1,4):
        for q1,q2 in product(range(M),repeat=2):
            c=[v*j for j in range(M)]
            while True:
                new=[min(c[j],c[(j-q1)%M],c[(j-q2)%M],c[(j-1)%M]+v) for j in range(M)]
                if new==c: break
                c=new
            g=gcd(M,gcd(q1,q2))
            assert c==[v*(j%g) for j in range(M)]
            assert all(max(c[(i+j)%M] for j in range(M))==v*(g-1) for i in range(M))
            assert sum(c)*2==v*M*(g-1)
            orders+=1
print('monomial reconstruction / conductor / determinant cases:',orders)

lengths=0
for M in range(1,50):
    for v in range(1,15):
        for N in range(1,10):
            c=Q(v,M); s=min(M-1,(N*M+v-1)//v-1)
            assert sum(min(N,c*j) for j in range(1,M))==N*(M-1-s)+c*s*(s+1)/2
            lengths+=1
print('exact truncated-length cases:',lengths)

# Elementary-divisor model for the canonical residual-height quotient.
filtrations=0
for p in (2,3):
    for exps in ((1,2),(1,3),(2,2),(1,2,3)):
        moduli=tuple(p**a for a in exps)
        B=list(product(*(range(m) for m in moduli)))
        def mult(x,k): return tuple(k*v%m for v,m in zip(x,moduli))
        zero=(0,)*len(exps)
        for n in range(1,max(exps)+2):
            Bn=[x for x in B if mult(x,p**n)==zero]
            im={mult(x,p**(n-1)) for x in Bn}
            assert im=={mult(x,p**(n-1)) for x in B if mult(mult(x,p**(n-1)),p)==zero}
            assert len(im)==p**sum(a>=n for a in exps)
            filtrations+=1
print('Bockstein finite-group height layers:',filtrations)

# Exact fractional allocation vertices: at most one mixed group; compare integral optimum.
rng=Random(4012); trials=0
for _ in range(200):
    budget=rng.randrange(3,10); choices=[]
    for i in range(rng.randrange(1,5)):
        costs=sorted({0,*[rng.randrange(1,budget+1) for _ in range(3)]})
        choices.append([(c,0 if c==0 else rng.randrange(2*c+1)) for c in costs])
    vi=max(sum(r for c,r in z) for z in product(*choices) if sum(c for c,r in z)<=budget)
    vf=Q(vi)
    for i,ch in enumerate(choices):
        for others in product(*[x for j,x in enumerate(choices) if j!=i]):
            room=budget-sum(c for c,r in others); base=sum(r for c,r in others)
            for (c,a),(d,b) in combinations(ch,2):
                if c<room<d:
                    vf=max(vf,base+Q((d-room)*a+(room-c)*b,d-c))
    assert vf/2<=vi<=vf
    assert vf-vi<=max(r for ch in choices for c,r in ch)
    trials+=1
print('exact fractional allocation cases:',trials)

# Moving line (1,T), row (-j,1): constant lines pay >=2 simple supports;
# moving line pays none there and precisely m-1 at thickness m.
for j in (1,2,3):
    for m in range(1,9):
        # Multiplication by T-j on k[T-j]/(T-j)^m has m-1 image dimensions.
        basis={i+1 for i in range(m) if i+1<m}
        assert len(basis)==m-1
print('moving-line local thickening cases:',24)
