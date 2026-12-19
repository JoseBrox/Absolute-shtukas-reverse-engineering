#!/usr/bin/env python3
"""Exact placed integral product, tag, and regeneration controls."""

from itertools import product
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_literal_bit_pasting import P, E, mask0, mask3

I = sp.eye(7)
U = sp.Matrix([[int(i == j+1) if j < 6 else 6*int(i == 0)
                for j in range(7)] for i in range(7)])
e = I[:, 0]


def v(x, p):
    x = abs(int(x))
    assert x
    a = 0
    while x % p == 0:
        a += 1
        x //= p
    return a


def cok(C, p):
    return sum(v(x, p) for x in smith_normal_form(C, domain=ZZ).diagonal())


def image(F, w, p):
    return cok(F,p)-cok(F.row_join(w),p)


def cap(p, n):
    return sp.diag(*(p**max(0,(n-i+6)//7) for i in range(7)))


def supports(s,k,n,emb):
    if not emb:
        return set(range(s*k,n))
    return {s*(k+j)+7*h for j in range(7) for h in range(max(n,0))
            if s*(k+j)+7*h<n}


def js(p,s,k,n,emb):
    a=7 if p==2 else 0
    return {x+a for x in supports(s,2*k,n-a,emb)}|supports(s,k+7,n,emb)


def shift_set(S, a, n):
    return {x+a for x in S if x+a<n}


def F81check():
    elements = list(product(range(3), repeat=4))
    z0,z1=(0,0,0,0),(1,0,0,0)
    eps=(2,1,0,0)  # zeta_5 - 1
    def add(a,b):
        return tuple((x+y)%3 for x,y in zip(a,b))
    def mul(a,b):
        t=[0]*7
        for i,j in product(range(4),repeat=2):
            t[i+j]+=a[i]*b[j]
        for j in (6,5,4):
            q=t[j]%3
            for k in range(1,5):
                t[j-k]-=q
        return tuple(x%3 for x in t[:4])
    mt={(a,b):mul(a,b) for a,b in product(elements,repeat=2)}
    inv={x:next(y for y in elements if mt[x,y]==z1) for x in elements if x!=z0}
    assert eps not in {mt[x,x] for x in elements}
    assert len(inv)==80
    for B,C in product(elements,repeat=2):
        ok = all(any(add(mt[B, mt[u,inv[X]]], mt[C,X])==z0
                     for X in inv) for u in (z1,eps))
        assert not ok or B==C==z0
        # The long af constraint u=0, d=1 has a solution exactly if B or C is nonzero.
        long_ok=any(mt[X,Y]==z0 and add(mt[B,Y],mt[C,X])==(2,0,0,0)
                    for X,Y in [(z0,x) for x in elements]+[(x,z0) for x in elements])
        assert long_ok==(B!=z0 or C!=z0)
        assert not (ok and long_ok)


def matrix_model(p,s,emb,N,a,b):
    w=U**s
    B=sp.Matrix.hstack(*(w**j*e for j in range(7))) if emb else I
    j4=(2*w**8*B).row_join(w**11*B)
    j5=(2*w**10*B).row_join(w**12*B)
    d7=w**7*B
    F=cap(p,N)
    sig,lam=w**a,w**b
    base=sp.diag(F,F,F,F).row_join(d7.col_join(d7).col_join(d7).col_join(d7))
    full=base.row_join(sp.diag(j4,j4,j5,j5))
    reg=base.row_join(sp.diag(sig*j4,sig*j4,lam*j5,lam*j5))
    M4=js(p,s,4,N,emb);M5=js(p,s,5,N,emb)
    A=shift_set(M4,s*a,N);D=shift_set(M5,s*b,N)
    assert cok(reg,p)-cok(full,p)==len(M4-A)+len(M5-D)+len(M4-(A|D))
    # Relative product defect at the original common physical output cap.
    C=j5.row_join(F)
    defect=sig*(I-sig)*j4
    expected=(A-M5) if a else set()
    assert cok(C,p)-cok(C.row_join(defect),p)==len(expected)


def common_cap_control():
    # Physical common cap 10, with inverse short/long caps 9 and 8.
    p, N = 3, 10
    j4, j5 = U**8, U**10
    sig, lam = U, U**2
    F = cap(p,N)
    S, L = sig*U**7, lam*U**7
    base = sp.diag(F,F,F,F).row_join(S.col_join(S).col_join(L).col_join(L))
    full = base.row_join(sp.diag(sig*j4,sig*j4,lam*j5,lam*j5))
    reg = base.row_join(sp.diag(sig**2*j4,sig**2*j4,lam**2*j5,lam**2*j5))
    assert cok(reg,p)-cok(full,p)==1
    # Short shape I8/I9; its diagonal is already retimed old E from U8.
    w=U**8*e
    assert sig*w==U**9*e and lam*w==U**10*e
    assert image(F,sig*w,p)==1 and image(F,lam*w,p)==0


def run():
    assert mask0 == {9,10,12} and mask3 == {3,5,9} and mask0 & mask3 == {9}
    assert [j for j,q in enumerate(E) if q<=mask0|mask3]==[1,2]
    assert P[(0,2,3,1)][1,4]==(3,12) # actual short af
    assert P[(0,3,1,2)][2,4]==(5,10) # actual short be
    assert P[(0,3,1,2)][1,5]==(3,12) # actual long af
    F81check()
    common_cap_control()
    cases=((2,1,False),(3,1,False),(2,2,True),
           (2,2,False),(3,3,True),(3,3,False))
    short=({11},{8},{22,23},{22,23},{24,31,38},{24,25,26})
    long=({12},{10},{24,27},{24,25},{30,37,44},{30,31,32})
    rel=(set(),{9},{25},set(),{27,34,41},{27,28,29})
    for (p,s,emb),A,B,C in zip(cases,short,long,rel):
        for N in range(1,57):
            M4=js(p,s,4,N,emb); M5=js(p,s,5,N,emb)
            M4s=shift_set(M4,s,N); M5s=shift_set(M5,s,N)
            assert M5<=M4s
            assert M4-M4s=={x for x in A if x<N}
            assert M5-M5s=={x for x in B if x<N}
            assert M4s-M5=={x for x in C if x<N}
            assert not (shift_set(M4s,s,N)-M5)
        for N in (10,14,24,28,37,45):
            for a,b in ((1,0),(0,1),(2,1)):
                matrix_model(p,s,emb,N,a,b)
        if C:
            N=min(C)+1
            q = 2*U**(8*s)*e
            # Actual signed-row square yields q; its two operations differ here.
            j5=js(p,s,5,N,emb)
            f=(U**s*(I-U**s)*q)
            live={i+7*v(x,p) for i,x in enumerate(f) if x and i+7*v(x,p)<N}
            assert live-j5
    print("Actual visible slots, F81 single-product impossibility, 108 Smith profiles, and product tag masks verified.")


if __name__ == '__main__':
    run()

# Independent shifted coefficient-lane test for product-tag ambiguity.
def exponent_lanes(p,k,cap,sat):
    if sat:
        return set(range(p*k,cap))
    return {p*(k+i)+7*j for i in range(cap//p+1) for j in range(cap//7+1)
            if p*(k+i)+7*j<cap}

predictions={(2,False):{25:9},(2,True):{},
             (3,False):{27:13,34:20,41:27},(3,True):{27:13,28:14,29:15}}
for (p,sat),prediction in predictions.items():
    cap=60
    I=lambda k: exponent_lanes(p,k,cap,sat)
    shift=7 if p==2 else 0
    J4={x+shift for x in I(8)}|I(11)
    J5={x+shift for x in I(10)}|I(12)
    visible={x+p for x in J4 if x+p<cap and x+p not in J5}
    assert visible==set(prediction)
    for layer,first in prediction.items():
        def possible(n):
            G4={x for x in I(4) if x>=n}
            G7={x for x in I(7) if x>=n}
            return any(x+y==layer-p-z for A,B,z in
                       ((I(4),G4,shift),(I(7),G4,0),(I(4),G7,0))
                       for x in A for y in B)
        assert possible(first-1) and not possible(first)
print("Embedded and saturated minimum source precision for the named quadratic tags checked.")
