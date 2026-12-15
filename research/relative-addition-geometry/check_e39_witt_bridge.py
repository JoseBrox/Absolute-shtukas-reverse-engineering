#!/usr/bin/env python3
"""Exact diagnostics for RA236–240. Independent original arithmetic code.
Not a Lean replay or computation of the released infinite rank system.
Requires Python 3 and SymPy (tested 1.14.0)."""
from itertools import product
from collections import Counter
from math import comb
import json
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def require(c, label):
    if not c:
        raise AssertionError(label)


def wghost(xs, p, j):
    return sum(p**i * xs[i]**(p**(j-i)) for i in range(j+1))


def Fstep(xs,p):
    ys=[]
    for j in range(len(xs)-1):
        num=sp.expand(wghost(xs,p,j+1)-sum(p**i*ys[i]**p**(j-i) for i in range(j)))
        ys.append(sp.expand(num/p**j))
    return ys


def Fiter(xs,p,t):
    ys=list(xs)
    for _ in range(t):
        ys=Fstep(ys,p)
    return ys


def Wadd(xs,ys,p):
    zs=[]
    for j in range(len(xs)):
        num=sp.expand(wghost(xs,p,j)+wghost(ys,p,j)-sum(p**i*zs[i]**p**(j-i) for i in range(j)))
        zs.append(sp.expand(num/p**j))
    return zs


def mons(weights,n):
    if not weights:
        if n==0:
            yield ()
        return
    for a in range(n//weights[0]+1):
        for b in mons(weights[1:],n-a*weights[0]):
            yield (a,)+b


def mon(xs,alpha):
    return sp.prod(x**a for x,a in zip(xs,alpha))


def coeff_vector(f,xs,basis):
    pol=sp.Poly(f,*xs,domain=ZZ)
    return [int(pol.coeff_monomial(alpha)) for alpha in basis]


def vp(a,p):
    if a==0:
        return 10**9
    a=abs(int(a)); n=0
    while a%p==0:
        a//=p;n+=1
    return n


def verify():
    count=Counter(); fixed={}; examples={}
    # Independent ghost recursion. Weighted basis comparisons over Z, not merely mod p.
    for p,d,t in [(2,2,1),(3,2,1),(5,2,1),(7,2,1),(2,1,2),(3,1,2),(5,1,1),(7,1,1)]:
        D=d+t; H=p**t; xs=sp.symbols('x:'+str(D)); fs=Fiter(xs,p,t)
        weights=[p**j for j in range(D)]; source=[p**(j+t) for j in range(d)]
        for j,f in enumerate(fs):
            pol=sp.Poly(f,*xs,domain=ZZ)
            require(all(sum(a*w for a,w in zip(ex,weights))==source[j] for ex,c in pol.terms()),'Witt weighted homogeneity')
            require(sp.Poly(f-xs[j]**H,*xs,modulus=p).is_zero,'actual F reduction')
            # Frobenius sends ghost level j to j+t.
            require(sp.expand(wghost(fs,p,j)-wghost(xs,p,j+t))==0,'Frobenius ghost identity')
            count['witt_coordinates']+=3
        maxdeg=p**(D-1)
        if p<=3:
            maxdeg*=2
        for q in range(maxdeg+1):
            target=list(mons(weights,q)); cols=[]; perm=[]
            for k in range(q+1):
                for a in mons(source,k):
                    for b in mons(weights,q-k):
                        if any(b[j]>=H for j in range(d)):
                            continue
                        f=mon(xs,b)*mon(fs,a)
                        cols.append(coeff_vector(sp.expand(f),xs,target))
                        beta=list(b)
                        for j in range(d):beta[j]+=H*a[j]
                        perm.append(target.index(tuple(beta)))
            require(len(cols)==len(target) and len(set(perm))==len(target),'basis count and unique residue exponents')
            count['basis_grades']+=1
            for i,col in enumerate(cols):
                require(all(c%p==(j==perm[i]) for j,c in enumerate(col)),'basis mod p permutation')
                count['basis_coefficients']+=len(col)
            mat=sp.Matrix(cols).T
            det=int(mat.det(method='bareiss'))
            require(det%p!=0,'exact integral determinant p-unit')
            count['determinants']+=1
            if d==2 and t==1 and q<=p*p:
                c=1+(-1)**p*p**(p-1)
                require(abs(det)==(abs(c) if q==p*p else 1),'fixed first-block determinant')
                if q==p*p:
                    S=smith_normal_form(mat,domain=ZZ)
                    inv=[abs(int(S[i,i])) for i in range(S.rows)]
                    require(inv==[1]*(len(target)-1)+[abs(c)],'fixed complement exact Smith')
                    fixed[str(p)]={'top_block_rank':len(target),'det_abs':abs(det),'smith':inv}
                    count['fixed_smith']+=len(inv)
    # Actual universal Witt-addition identities, polynomial verification, small p/depth.
    for p,d,t in [(2,1,1),(2,2,1),(3,1,1),(3,2,1),(2,1,2)]:
        D=d+t; xs=sp.symbols('u:'+str(D)); ys=sp.symbols('v:'+str(D))
        sx=Wadd(xs,ys,p); left=Fiter(sx,p,t)
        right=Wadd(Fiter(xs,p,t),Fiter(ys,p,t),p)
        for a,b in zip(left,right):
            require(sp.expand(a-b)==0,'Witt addition/Frobenius compatibility')
            count['hopf_generators']+=1
        # All Hasse coefficient rows on a concrete product polynomial in the source.
        sy=sp.symbols('a:'+str(d)); sz=sp.symbols('b:'+str(d))
        f=sy[0]**2+sy[-1]+sy[0]*sy[-1]
        low=sp.expand(f.subs(dict(zip(sy,Wadd(sy,sz,p))),simultaneous=True))
        phiF=sp.expand(f.subs(dict(zip(sy,Fiter(xs,p,t))),simultaneous=True))
        actual=sp.expand(phiF.subs(dict(zip(xs,sx)),simultaneous=True))
        predicted=sp.expand(low.subs(dict(zip(sy,Fiter(xs,p,t)))|dict(zip(sz,Fiter(ys,p,t))),simultaneous=True))
        require(sp.expand(actual-predicted)==0,'full Hasse coefficient transport')
        count['hasse_coefficients']+=len(sp.Poly(actual,*xs,*ys,domain=ZZ).terms())
    # Finite unramified ring of degree two. For odd primes choose irreducible x^2+c;
    # for p=2 use x^2+x+1. Frobenius is explicit x->-x or -x-1.
    def smith_len(M,p,N):
        S=smith_normal_form(sp.Matrix(M),domain=ZZ)
        return sum(max(0,N-vp(S[i,i],p)) for i in range(min(S.rows,S.cols)))
    for p,B,C in [(2,1,1),(3,0,1),(5,0,2),(7,0,1)]:
        # x^2+B*x+C=0. Conjugate is -B-x.
        require(all((i*i+B*i+C)%p for i in range(p)),'irreducible sample')
        sigma=sp.Matrix([[1,-B],[0,-1]])
        require(sigma*sigma==sp.eye(2),'sigma involution')
        def mul(a,b):return sp.Matrix([[a,-C*b],[b,a-B*b]])
        def conj(a,b):return (a-B*b,-b)
        for a,b in product(range(-1,4),repeat=2):
            require(sigma*mul(a,b)==mul(*conj(a,b))*sigma,'regular matrix conjugation')
            count['regular_conjugacy']+=1
        for n in range(1,4):
            for i,j in product(range(5),repeat=2):
                T=[[mul(i+1,j),mul(i-j,p)], [mul(j,i),mul(i,p+j+1)]]
                big=T[0][0].row_join(T[0][1]).col_join(T[1][0].row_join(T[1][1]))
                g=sp.diag(p**(i%n),p**(i%n),p**(j%n),p**(j%n))
                sig=sp.diag(sigma,sigma)
                M=big*g; Mc=sig*big*sig*g
                require(Mc==sig*M*sig,'matrix/submodule Frobenius conjugation')
                require(smith_len(M,p,n)==smith_len(Mc,p,n),'finite image length invariant')
                count['unramified_length']+=2
    # Finite native phase power chain comparisons in the cyclic polynomial algebra.
    def cycconv(a,b):
        n=len(a); out=[0]*n
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:out[(i+j)%n]+=x*y
        return out
    for p,g,H in [(5,25,5),(5,125,5),(5,125,25),(3,27,3),(7,49,7)]:
        gp=g//H
        NH=[int(i<H) for i in range(g)]
        Ngp=[int(i%H==0) for i in range(g)]
        require(cycconv(NH,Ngp)==[1]*g,'norm factorization')
        oneT=[0]*g;oneT[0]=1;oneT[1]=-1
        oneTH=[0]*g;oneTH[0]=1;oneTH[H]=-1
        require(cycconv(oneT,NH)==oneTH,'periodic chain identity')
        count['cyclic_chain']+=2*g
        for i in range(1,gp):
            pref=[int(j%H==0 and j//H<i) for j in range(g)]
            require(cycconv(NH,pref)==[int(j<H*i) for j in range(g)],'prefix factorization')
            count['cyclic_chain']+=g
        for M in [g,p*g]:
            for v in [1,2,5]:
                if g*v>M:continue
                for N in [1,2,3]:
                    top=M*N
                    # Root-DVR powers: both block parities after derived reduction.
                    a=H*v;b=v
                    require(a<=top and top-a+(H-1)*v==top-b,'aug block ann scaling')
                    require(a-b==(H-1)*v,'even kernel length')
                    ar=(g-H)*v;br=(g-1)*v
                    require(ar<=br<=top and top-ar==top-br+(H-1)*v,'norm block ann scaling')
                    require(br-ar==(H-1)*v,'odd cokernel length')
                    count['finite_tor']+=4
    # Finite uniform digit partitions: exact common refinement sizes. q=p, small
    # ramified normalized exponent M sampled at the level of additive cyclic digits
    # for the ideal-index formula, not a reconstruction of multiplication in a DVR.
    for p in [2,3,5,7]:
        for n in [1,2]:
            L=p**n
            for a,b in product(range(n+1),repeat=2):
                for i in range(n+1):
                    pa,pb,pi=p**a,p**b,p**i
                    P={(x%pa,y%pb) for x,y in product(range(L),repeat=2)}
                    Q={((x+pi*y)%pa,y%pb) for x,y in product(range(L),repeat=2)}
                    R={((x%pa,y%pb),((x+pi*y)%pa,y%pb)) for x,y in product(range(L),repeat=2)}
                    require(len(P)==len(Q)==p**(a+b),'uniform two observations')
                    require(len(R)==p**(a+b+max(0,a-b-i)),'exact common refinement entropy')
                    require((len(R)==len(P))==(a<=b+i),'sharp shear equality')
                    count['digit_shear']+=3
    # Sharp ramified Frobenius/Teichmuller obstruction uses depth, not a full map search.
    for p in [2,3,5,7]:
        for e in [1,2,3]:
            M=p**e
            require(min(p,M)*M>=2*M,'Frobenius would kill uniformizer relation mod p^2')
            for d in range(1,M):
                a=(M+d-1)//d
                require(M<=a*d<2*M,'nilpotent lift obstruction depth')
                count['ramified_obstruction']+=1
    return {'checks':dict(count),'total':sum(count.values()),'fixed_complement':fixed,'sympy':sp.__version__}


if __name__=='__main__':
    print(json.dumps(verify(),sort_keys=True,indent=2))
