#!/usr/bin/env python3
"""Exact bounded controls for original projective faces of the q=1 cubic carry."""
from itertools import product

def plus(*xs):
    z={}
    for x in xs:
        for i,a in x.items():
            z[i]=z.get(i,0)+a
    return {i:a for i,a in z.items() if a}

def scale(c,x):
    return {i:c*a for i,a in x.items() if c*a}

def mul(x,y,cap):
    out={}
    for i,a in x.items():
        for j,b in y.items():
            k=tuple(c+d for c,d in zip(i,j))
            if all(l<r for l,r in zip(k,cap)):
                out[k]=out.get(k,0)+a*b
    return {i:a for i,a in out.items() if a}

def mod(x,m):
    return {i:a%m for i,a in x.items() if a%m}

def unit(n):
    return {(0,)*n:1}

def var(n,j):
    return {tuple(int(i==j) for i in range(n)):1}

def power(x,n,cap):
    z=unit(len(cap))
    for _ in range(n):
        z=mul(z,x,cap)
    return z

def subst(x,ys,cap):
    terms=[]
    for ex,a in x.items():
        z=unit(len(cap))
        for y,n in zip(ys,ex):
            z=mul(z,power(y,n,cap),cap)
        terms.append(scale(a,z))
    return plus(*terms)

def squarefree_shift(a,b,cap):
    return plus(a,b,mul(a,b,cap))

def face(x,i):
    return {j[:i]+j[i+1:]:a for j,a in x.items() if j[i]==0}

def ell2(x):
    return (2*x.get((0,1,0),0)-2*x.get((1,1,0),0)-2*x.get((0,1,1),0)
            +x.get((1,0,1),0)+x.get((1,1,1),0))

def w2sum(x,y,cap,M):
    a,b=x;c,d=y
    c1=plus(b,d,scale(-1,mul(power(a,2,cap),c,cap)),scale(-1,mul(a,power(c,2,cap),cap)))
    return mod(plus(a,c),M),mod(c1,M)

def w2prod(x,y,cap,M):
    a,b=x;c,d=y
    c1=plus(mul(power(a,3,cap),d,cap),mul(power(c,3,cap),b,cap),scale(3,mul(b,d,cap)))
    return mod(mul(a,c,cap),M),mod(c1,M)

def base_test():
    C=(2,2,2)
    U=unit(3)
    v=tuple(var(3,i) for i in range(3))
    uvw={(1,1,1):1}
    t=plus(mul(mul(plus(U,v[0]),plus(U,v[1]),C),plus(U,v[2]),C),scale(-1,U))
    source=var(1,0)
    MC=(4,2)
    middle=squarefree_shift(var(2,0),var(2,1),MC)
    L=(squarefree_shift(v[0],v[1],C),v[2])
    R=(squarefree_shift(v[1],v[2],C),v[0])
    for s in range(8):
        middle_s=power(middle,s,MC)
        actual=power(t,s,C)
        assert subst(middle_s,L,C)==actual==subst(middle_s,R,C)
        assert subst(power(source,s,(8,)),(t,),C)==actual
        for i in range(3):
            assert face(actual,i)==power(face(t,i),s,(2,2))
    assert power(t,3,C)==scale(6,uvw) and not power(t,4,C)
    assert ell2(scale(2,uvw))==2 and all(face(uvw,i)=={} for i in range(3))
    for i in range(3):
        F=face(t,i)
        assert F=={(1,0):1,(0,1):1,(1,1):1}
        assert power(F,2,(2,2))=={(1,1):2} and not power(F,3,(2,2))
    print("both original bracketings and all 24 marked face squares verified")
    tests=0
    for h in range(1,4):
        M=3**h
        admitted=[]
        for c in range(M):
            out=mod(scale(c,power(t,3,C)),M)
            assert all(not face(out,i) for i in range(3))
            if not out:
                admitted.append(c)
            tests+=1
        assert admitted==[0,3**(h-1),2*3**(h-1)]
        obs={tuple(sorted(mod(scale(c,power(t,3,C)),M).items())) for c in range(M)}
        assert len(obs)==3**(h-1)
        assert all(not mod({(3,):3**h},M) for _ in range(2))
        d={(3,):3**(h-1)}
        assert mod(d,M)==d
        assert not mod(subst(d,(t,),C),M)
        dface=subst(d,(source,),(4,))
        assert dface==d and mod(dface,M)==dface
        assert not subst(dface,(face(t,0),),(2,2))
        for aa,bb in product((0,1,2),repeat=2):
            A=({},d)
            B=({(0,):aa},{(1,):bb})
            restrict=lambda x:tuple(subst(y,(source,),(4,)) for y in x)
            assert restrict(w2sum(A,B,(8,),M))==w2sum(restrict(A),restrict(B),(4,),M)
            assert restrict(w2prod(A,B,(8,),M))==w2prod(restrict(A),restrict(B),(4,),M)
        assert all(not mod(y,M) for y in ({},{(3,):3**h}))
        print(f"h={h}: boundary/full quotient order {len(obs)}; degree-three carry order {len(admitted)}; face relative class 0")
    assert tests==39
    print("39 exact cubic residues and 27 two-digit Witt sum/product checks; no physical overlap or Lean execution")

if __name__=="__main__":
    base_test()
