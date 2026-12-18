#!/usr/bin/env python3
"""Native Beal conductor/equalizer controls and finite Kummer grade circuits."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def apply(A,x,n):
    return tuple(sum(a*b for a,b in zip(row,x))%n for row in A)


def image(A,S,n):
    return {apply(A,x,n) for x in S}


def grade(S,l,u):
    d,n=2**l,2**(u-l)
    return {tuple((a//d)%n for a in x) for x in S if all(a%d==0 for a in x)}


def noise(P,B,n):
    return {tuple(2**B*x%n for x in v) for v in P}


def lg(n):
    k=n.bit_length()-1
    assert n==2**k
    return k


def beal_conductors():
    out=[]
    for p,E,a in ((2,-2,(4,-4,1)),(3,-24,(3,-1,0))):
        mod=p**2
        e=lambda f:sum(x*E**i for i,x in enumerate(f))
        assert e(a)==(16 if p==2 else 27)
        assert gcd(E**2,mod)==mod and gcd(E,p**2)==p
        H=((1,0,0),(0,1,0),(1,E,E**2))
        receiver=image(H,set(product(range(mod),repeat=3)),mod)
        assert receiver=={(a,b,(a+E*b)%mod) for a,b in product(range(mod),repeat=2)}
        # The intrinsic band has a full Q kernel in its embedded receiver band.
        assert mod**3//len(receiver)==mod
        Q2=set(product(range(mod),repeat=2))
        for u in range(1,mod):
            if gcd(u,p)!=1:
                continue
            ui=pow(u,-1,mod)
            low=(2*u*(1+E) if p==2 else u*(3+E))%mod
            high=(p*ui)%mod
            L={( (-low*t)%mod,t ) for t in range(mod)}
            U={( t,(-high*t)%mod ) for t in range(mod)}
            assert L&U=={(0,0)}
            assert {((x+a)%mod,(y+b)%mod) for (x,y),(a,b) in product(L,U)}==Q2
            assert (low*high-1)%mod==((-5 if p==2 else -64)%mod)
            # Raw common noise: diagonal Q^2, both marginals full, hidden Q^2.
            raw={(t,t) for t in Q2}
            assert {x for x,y in raw}==Q2=={y for x,y in raw}
            assert len(Q2)**2//len(raw)==len(Q2)
            # After marked line restriction the equalizer in the link is zero.
            assert {(x,y) for x,y in product(L,U) if x==y}=={((0,0),(0,0))}
        out.append((p,len(receiver),len(Q2)))
    # CP-258's exact lower-zero and upper-nonzero coefficients, with s symbolic.
    assert 84*F(-1,12)+7==0
    assert 84*F(-5,126)-40*F(-1,12)==0
    assert 432*F(73,84)+7==F(2677,7)
    return out


def check_reset():
    checks=0
    for h in range(1,7):
        for s,B,l,u in product(range(h+1),repeat=4):
            if u<l:
                continue
            P={(a,) for a in range(0,2**h,2**s)}
            K=noise(P,B,2**h)
            GP,GK=grade(P,l,u),grade(K,l,u)
            newB=min(u-l,max(0,B-l))
            proxy=noise(GP,newB,2**(u-l))
            ca=lambda x:min(u-l,max(0,x-l))
            loss=ca(s+B)-min(u-l,ca(s)+newB)
            assert GK<=proxy<=GP and len(proxy)//len(GK)==2**loss
            assert 0<=loss<=min(s,B,l)
            if r:=s:
                if s==B==l and u>=2*r:
                    assert loss==r
            checks+=1
    return checks


def compound_packet():
    v=(2,3,5)
    gram=tuple(tuple(int(i==j)+a*b for j,b in enumerate(v)) for i,a in enumerate(v))
    assert gram==((5,6,10),(6,10,15),(10,15,26))
    det=lambda x:sum(x[0][i]*(x[1][(i+1)%3]*x[2][(i+2)%3]-x[1][(i+2)%3]*x[2][(i+1)%3]) for i in range(3))
    assert det(gram)==39==1+sum(a*a for a in v)
    T1=((1,0,0),(1,2,0),(0,1,1)); assert det(T1)==2
    T2=((1,1,0),(0,1,1))
    h=4
    P=set(product(range(2**h),repeat=3)); K=noise(P,2,2**h)
    P,K=image(T1,P,2**h),image(T1,K,2**h)
    P,K=grade(P,1,4),grade(K,1,4)
    Kx=noise(P,1,8)
    assert K<=Kx and len(Kx)==2*len(K)
    P,K,Kx=[image(T2,x,8) for x in (P,K,Kx)]
    assert K<=Kx and lg(len(Kx)//len(K))<=1
    P,K,Kx=[grade(x,1,3) for x in (P,K,Kx)]
    assert K<=Kx and lg(len(Kx)//len(K))<=1
    f=((1,2),(1,-1),(0,1))
    result=[]
    for row in [(i,) for i in f]+[f]:
        p,k,kx=[image(row,S,4) for S in (P,K,Kx)]
        assert k<=kx<=p
        result.append((lg(len(p)//len(k)),lg(len(p)//len(kx))))
    # The simultaneous three-row image is not replaced by separate marginals.
    assert len(image(f,P,4))==len(P)
    return gram,result


if __name__=='__main__':
    print('genuine Beal p/receiver/visible counts:',beal_conductors(),'; exact grade resets:',check_reset(),
          '; actual relation Gram and compound output pairs:',compound_packet())
