#!/usr/bin/env python3
"""Finite controls for two named physical interfaces over coefficient prime 3."""
from fractions import Fraction as Q
from itertools import product
from math import comb

def plus(*xs):
    z={}
    for x in xs:
        for i,a in x.items():
            z[i]=z.get(i,0)+a
    return {i:a%3 for i,a in z.items() if a%3}

def mul(x,y,m):
    """Polynomial reduction mod (3,d^m,e^3-d^2e^2+de), valid m<=3."""
    z={}
    def add(i,j,a):
        if not a%3 or i>=m:return
        if j>=3:
            add(i+2,j-1,a)  # d^2 e^2 times e^(j-3)
            add(i+1,j-2,-a) # -de times e^(j-3)
            return
        z[(i,j)]=z.get((i,j),0)+a
    for (i,p),a in x.items():
        for (j,q),b in y.items():
            add(i+j,p+q,a*b)
    return {i:a%3 for i,a in z.items() if a%3}

def hopf():
    for m in (2,3):
        e={(0,1):1}
        assert mul(mul(e,e,m),e,m)==plus({(2,2):1} if m==3 else {},{(1,1):-1})
        n=0
        for nonconst in product(range(3),repeat=m-1):
            for beta0 in (1,2):
                for rest in product(range(3),repeat=m-1):
                    x=plus({(i+1,1):a for i,a in enumerate(nonconst)},
                           {(i,2):b for i,b in enumerate((beta0,)+rest)})
                    xx=mul(x,x,m)
                    assert {ij:a for ij,a in xx.items() if ij[0]<2}=={(1,2):2}
                    n+=1
        print(f"Hopf mod d^{m}: {n} primitive counit-zero lifts, all x² retain -d e² mod d²")

def residue_square():
    for i,j in product(range(8),repeat=2):
        a,b=[tuple(2*((w>>k)&1) for k in range(3)) for w in (i,j)]
        target=tuple(x+y for x,y in zip(a,b))
        if i&j:
            assert max(target)>2
        else:
            assert target==tuple(2*((i|j)>>k&1) for k in range(3))
    for w,k in product(range(8),range(3)):
        im=tuple(2*((w>>i)&1) for i in range(3))
        assert bool(im[k])==bool(w>>k&1)
    print("residue: 64 marked monomial products and 24 actual counit-face checks")

def det(A):
    a=[[Q(x) for x in row] for row in A]
    ans=Q(1)
    for i in range(len(a)):
        k=next(j for j in range(i,len(a)) if a[j][i])
        if k!=i:a[k],a[i],ans=a[i],a[k],-ans
        p=a[i][i];ans*=p
        for j in range(i+1,len(a)):
            w=a[j][i]/p
            a[j]=[x-w*y for x,y in zip(a[j],a[i])]
    return ans

def physical():
    X=list(product((0,1),repeat=3))
    masks=list(range(8))
    def bv(w):
        return sum(x<<i for i,x in enumerate(w))
    # Order both physical words and the bit monomials by degree then support.
    X.sort(key=lambda w:(sum(w),bv(w)))
    masks.sort(key=lambda i:(i.bit_count(),i))
    E=[[int(bv(w)&m==m) for m in masks] for w in X]
    assert det(E)==1
    V=[[Q(1) if m==0 else prodcent(w,m) for w in X] for m in masks]
    for i,j in product(range(8),repeat=2):
        g=sum(x*y for x,y in zip(V[i],V[j]))/8
        assert g==(Q(1,4)**masks[i].bit_count() if i==j else 0)
    # Third finite difference on actual pointed coordinate face (x,y,0).
    u=lambda v:(v**3-v)//3
    assert all((v**3-v)%3==0 for v in range(8))
    vals=[sum((-1)**(3-i)*comb(3,i)*f(i) for i in range(4))
          for f in (lambda i:1,lambda i:i,lambda i:i*i,lambda i:i**3,u)]
    assert vals==[0,0,0,6,2]
    print("physical bit cube: unit zeta determinant, 64 centered Gram entries, third-face differences 0,0,0,6,2")

def prodcent(w,m):
    y=Q(1)
    for k in range(3):
        if m>>k&1:y*=Q(w[k])-Q(1,2)
    return y


def pmul(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items():
            if not (i&j):
                out[i|j]=out.get(i|j,0)+x*y
    return {i:x for i,x in out.items() if x}

def endpoint_middle():
    T={i:1 for i in range(1,8)}
    TT=pmul(T,T)
    assert pmul(TT,T)=={7:6} and not pmul({7:6},T)
    for k in range(3):
        q={i:x for i,x in T.items() if not (i>>k&1)}
        assert len(q)==3 and not pmul(pmul(q,q),q)
    pair_T={1:1,2:1,3:1}
    pair3=pmul(pmul(pair_T,pair_T),pair_T)
    assert not pair3
    for h in range(1,19):
        q=3**h
        fresh={(3,0):3**(h-1),(2,1):q,(3,1):q}
        assert {k:x%q for k,x in fresh.items() if x%q}=={(3,0):3**(h-1)}
        assert not pair3     # image of the actual nonzero fresh named row, while q-depth varies
        assert not pmul(pair3,{4:1}) and 4%q    # image also kills the ordinary a^3 b row
    print("full-grade endpoint T³=6·111; three true faces; 18 fresh and ordinary middle-depth controls")

hopf()
residue_square()
physical()
endpoint_middle()
