#!/usr/bin/env python3
"""Exact checks for the chart cocycle, orbit reduction and overlap curvature.
Finite split models test identities, not global descent or positivity.
"""
from fractions import Fraction as Q
from math import gcd,isqrt
import sympy as sp


def symbolic():
    a,b,c,d,e,l=sp.symbols('a b c d e l')
    U=sp.zeros(3); U[1,0]=1
    V=sp.zeros(3); V[2,1]=1
    W=sp.zeros(3); W[2,0]=1
    Id=sp.eye(3)
    R=sp.Matrix([[0,-1,0],[-1,0,0],[0,0,-1]])
    I=sp.Matrix([[1,1,0],[0,-1,0],[0,0,-1]])
    assert R**2==I**2==(R*I)**3==Id
    def to_exp(M):
        x,y,z=M[1,0],M[2,1],M[2,0]
        return sp.Matrix([x,y,z-x*y/2])
    def raw(v):
        x,y,w=v
        return Id+x*U+y*V+(w+x*y/2)*W
    def auto(M,H):return raw(H*to_exp(M)).applyfunc(sp.expand)
    A=Id+a*U+b*V; G=Id-d*U-e*W
    assert auto(A,R)==Id-b*U-a*V+a*b*W
    assert auto(A,I)==Id+(a+b)*U-b*V-b*b*W/2
    assert auto(G,R)==Id+d*V+e*W
    assert auto(G,I)==Id-d*U+e*W
    C=Id+b*U/2
    Ainv=Id+(a+b)*U-b*V
    assert (C.inv()*Ainv*C-auto(A,I)).applyfunc(sp.simplify)==sp.zeros(3)
    D=sp.diag(1,l,l*l)
    # Un-divided gauge intertwines the raw modification even at l=0.
    assert (D*C-C.subs(b,l*b)*D).applyfunc(sp.expand)==sp.zeros(3)
    # Curvature in a common frame with two independent shift directions.
    A2=Id-b*U-c*V+b*c*W
    comm=A.inv()*A2.inv()*A*A2
    assert (comm-Id-(a*c-b*b)*W).applyfunc(sp.simplify)==sp.zeros(3)
    # Centered 4-coordinate representation is integral with doubled center.
    def left(x,y,w):return sp.Matrix([[1,0,0,0],[x,1,0,0],[y,0,1,0],[w,y,-x,1]])
    x,y,z=sp.symbols('x y z'); M=left(a,b,c)
    assert (M*left(x,y,z)-left(a+x,b+y,c+z+b*x-a*y)).applyfunc(sp.expand)==sp.zeros(4)
    for H in (R,I):
        H4=sp.diag(1,H)
        assert (H4*M*H4.inv()-left(*(H*sp.Matrix([a,b,c])))).applyfunc(sp.expand)==sp.zeros(4)
    print('symbolic chart, central gauge and curvature identities: passed')


def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def root(d,P):
    ls=[l for l in range(2,d+1) if prime(l) and d%l==0]
    return next(z for z in range(2,P) if pow(z,d,P)==1 and all(pow(z,d//l,P)!=1 for l in ls))


def orbit_tests():
    cases=0; overlaps=0
    # ell auxiliary, p Frobenius prime, n group order, d root order.
    for ell,p,n,d in ((5,2,5,5),(5,3,5,5),(7,5,7,7),(5,5,5,5),(5,5,25,25),(5,5,25,5),(7,7,49,7)):
        L=n*p
        P=next(P for P in range(20*L+1,200*L+1,L) if prime(P))
        q=root(d,P); b=(q-1)%P
        def inv(a):return pow(a,-1,P)
        def B(x):
            v=x*inv(1-x)%P
            if p!=ell:v=(v-pow(x,n,P)*inv(1-pow(x,n,P)))%P
            return v
        def R(a):return [inv(n)*sum((j-(n-1)//2)*a[(i+j)%n] for j in range(n))%P for i in range(n)]
        def avg(a):return inv(n)*sum(a)%P
        def delta(a,i):return (a[(i+1)%n]-a[i])%P
        def depleted(x,s):
            out=0
            for m in range(1,L):
                if m%p==0 or (p!=ell and m%n==0):continue
                qm=(pow(q,m,P)-1)*inv(q-1)%P
                out=(out+pow(x,m,P)*pow(qm,-s,P))%P
            return out*inv(1-pow(x,L,P))%P
        xs=[x for x in range(2,P) if pow(x,L,P)!=1][:12]
        for x in xs:
            vals=[x*pow(q,i,P)%P for i in range(n)]
            Bs=[B(v) for v in vals]; Bps=[B(pow(v,p,P)) for v in vals]
            D1=[depleted(v,1) for v in vals]; D2=[depleted(v,2) for v in vals]
            assert avg(D1)==avg(D2)==0
            H=R(Bs); J=R(H); Hp=R(Bps); Jp=R(Hp)
            assert avg(H)==avg(J)==0
            assert avg(Bs)==(0 if p!=ell else pow(x,d,P)*inv(1-pow(x,d,P))%P)
            for i in range(n):
                assert delta(H,i)==(Bs[i]-avg(Bs))%P and delta(J,i)==H[i]
                assert delta(D1,i)==b*(Bs[i]-Bps[i])%P and delta(D2,i)==b*D1[i]%P
                assert b*(H[i]-Hp[i])%P==D1[i]
                assert b*b*(J[i]-Jp[i])%P==D2[i]
                cases+=1
        # On the common unit overlap choose d-th powers u,v with u+v=1.
        roots={pow(x,d,P):x for x in range(1,P)}
        for u,x in list((u,x) for u,x in roots.items() if (1-u)%P in roots)[:16]:
            y=roots[(1-u)%P]
            if pow(x,L,P)==1 or pow(y,L,P)==1:continue
            Bx=avg([B(x*pow(q,i,P)%P) for i in range(n)])
            By=avg([B(y*pow(q,i,P)%P) for i in range(n)])
            Bi=avg([B(inv(x)*pow(q,i,P)%P) for i in range(n)])
            assert b*b*(Bx*By-1)%P==(0 if p==ell else -b*b%P)
            # Inversion first-graded vector vs inverse product of two legs.
            assert (b*(Bi+Bx))%P==(0 if p!=ell else -b%P)
            assert (-b*By)%P==(0 if p!=ell else -b*By%P)
            overlaps+=1
    print('noncollapsed orbit gauge/Frobenius cases:',cases,'overlap curvature cases:',overlaps)


def lengths():
    count=0
    for p in (5,7,11):
        for r in range(1,5):
            n=p**r
            for k in range(r,r+10):
                dims=[1]+[p**i-p**(i-1) for i in range(1,k+1)]
                w=sum(dims[:k-r+1])
                val=sum(Q(dims[i],p**(r-k+i)-p**(r-k+i-1)) for i in range(k-r+1,k+1))
                assert val==r*w and Q(w,sum(dims))==Q(1,n)
                count+=1
    print('central cohomology determinant checks:',count)

if __name__=='__main__':
    symbolic();orbit_tests();lengths()
