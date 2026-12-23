#!/usr/bin/env python3
"""Finite original-source graph, relative quotient, and primal-tree controls.

The 18-coordinate right physical model is the literal compensated-cube graph control
with q=(2,3,7,2,3,7). One fixed left-axis charge mask is used. It is not a
finite Gaussian approximation or a proof of conditional centering.
"""
from collections import Counter
from itertools import product, permutations
from sympy import Matrix, ZZ, diag, eye, kronecker_product
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form

names=('1+','1-','2+','2-','3+','3-')
q=dict(zip(names,(2,3,7,2,3,7)))
rv=dict(zip(names,((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))))
sz=18
e=[eye(sz)[:,j] for j in range(sz)]
r={j:e[j]+e[sz-1-j] for j in range(10,sz)}
r[15]+=e[12]
r[16]+=e[10]
mask={1,3}
points=((10,12,15),(10,13,15),(11,14,16),(11,15,16))

def local_integral(A,p):
    return all(z.q%p for z in A)

def integral(A):
    assert all(z.q==1 for z in A)
    return A.applyfunc(int)

def valuation(z,p):
    zn,zd=abs(int(z.p)),int(z.q)
    assert zn
    k=0
    while not zn%p:
        k+=1
        zn//=p
    while not zd%p:
        k-=1
        zd//=p
    return k

def vdet(A,p):
    return valuation(A.det(),p)

def local(A,p,a):
    return hnf(Matrix.hstack(A,p**a*eye(A.rows)))

def sources(t):
    x,y,z=t
    data=( [('e',j) for j in range(x)], [('r',j) for j in range(x,sz)],
           [('e',j) for j in range(y)], [('r',j) for j in range(y,sz)],
           [('e',j) for j in range(z)], [('e',j) for j in range(z,sz)] )
    return [(nm,b,i) for nm,terms in zip(names,data) for b,i in terms]

def right_col(nm,b,i):
    v=e[i] if b=='e' else r[i]
    scale=q[nm] if int(nm[0]) in mask else 1
    return Matrix.vstack(*(scale*s*v for s in rv[nm]))

def actual(source):
    return Matrix.hstack(*(right_col(*tag) for tag in source))

def quotient(P,C,k,p):
    return vdet(C,p)-vdet(hnf(Matrix.hstack(C,p**k*P)),p)

def relative(P,C,p,a):
    # Edge source = parent P. Child C is first moved by the conductor
    # to permit the graph from the child source into the parent source.
    H=integral(p**a*P.inv()*C)
    assert P*H==p**a*C
    assert local_integral(p**(2*a)*H.inv(),p)
    D=smith_normal_form(H,domain=ZZ)
    z=tuple(valuation(D[j,j],p)-a for j in range(P.rows))
    assert min(z)>=-a and max(z)<=a
    return z

def meet(As,p,cut):
    # An independent finite matrix computation of an ordinary meet.
    B=hnf(Matrix.hstack(*(integral(p**cut*A.inv().T) for A in As)))
    K=integral(p**cut*B.inv().T)
    assert all(integral(A.inv()*K) is not None for A in As)
    return K

def envelope(i,others,A,s,p,a):
    common=set.intersection(*(set(s[j]) for j in others))
    beta=sum(tag not in common for tag in s[i])
    return A[i]*diag(*(1 if t in common else p**a for t in s[i])),beta

def middle(nms):
    return Matrix.hstack(*(Matrix(rv[nm])*(q[nm] if int(nm[0]) in mask else 1) for nm in nms))

def pow_matrix(A,n):
    out=Matrix([[1]])
    for _ in range(n):
        out=kronecker_product(out,A)
    return out

def main():
    s=tuple(map(sources,points))
    A=tuple(map(actual,s))
    a=2
    p=3
    L=[local(P,p,a) for P in A]
    assert len({vdet(P,p) for P in L})==1
    M=L[0].rows
    pairs, caps, trees=0,0,0
    for i,j in permutations(range(len(L)),2):
        bad=len(set(s[i])-set(s[j]))
        assert bad==sum(abs(x-y) for x,y in zip(points[i],points[j]))
        assert local_integral(9*A[i].inv()*A[j],3)
        z=relative(L[i],L[j],p,a)
        assert sum(z)==0 and sum(max(0,x) for x in z)<=a*bad
        assert sum(x*x for x in z)<=2*a*a*bad
        for k in range(4):
            assert quotient(L[i],L[j],k,p)==sum(max(0,x-k) for x in z)
            caps+=1
        pairs+=1

    groups=((0,1),(2,3))
    E=[]
    for group in groups:
        B,bad=envelope(group[0],group,A,s,p,a)
        B=local(B,p,2*a)
        assert all(integral(L[j].inv()*B) is not None for j in group)
        assert vdet(B,p)-vdet(L[group[0]],p)==a*bad
        E.append(B)
    K=meet(E,p,4)
    for k,j in product(range(3),repeat=2):
        H0=L[0]
        H1=meet((p**k*H0,L[0],L[2]),p,4+k)
        H2=meet((p**j*H1,*E),p,4+k+j)
        edge1=sum(quotient(H0,P,k,p) for P in (L[0],L[2]))
        edge2=sum(quotient(P,B,j,p) for P,B in zip((L[0],L[2]),E))
        assert integral(K.inv()*H2)
        assert vdet(K,p)<=vdet(H2,p)<=vdet(H0,p)+(k+j)*M+edge1+edge2
        trees+=1

    # Elementary 2/7 control on the two genuine middle readings with the
    # terminal held fixed. The all-cube balance is proved in the article.
    for p in (2,7):
        La,Lb=(local(P,p,1) for P in A[:2])
        z=relative(La,Lb,p,1)
        assert sum(z)==0
        for k in range(3):
            assert quotient(La,Lb,k,p)==sum(max(0,x-k) for x in z)
            caps+=1
        pairs+=1

    P0=local(middle(('1-','2-','3+')),3,2)
    C0=local(middle(('1-','2+','3+')),3,2)
    z0=relative(P0,C0,3,2)
    for N in (1,2,3):
        P,C=pow_matrix(P0,N),pow_matrix(C0,N)
        T=pow_matrix(9*P0.inv()*C0,N)
        assert T==3**(2*N)*P.inv()*C
        expected=Counter(sum(zz) for zz in product(z0,repeat=N))
        assert Counter(relative(P,C,3,2*N))==expected
        for k in range(2*N+2):
            assert quotient(P,C,k,3)==sum(qn*max(0,zz-k) for zz,qn in expected.items())
            caps+=1
    print(pairs,"literal native right-graph edge checks (12 moving 3-adic)")
    print(caps,"ordinary relative cap/tensor-floor checks")
    print(trees,"primal tree telescopes with true original source envelopes")

if __name__=="__main__":
    main()
