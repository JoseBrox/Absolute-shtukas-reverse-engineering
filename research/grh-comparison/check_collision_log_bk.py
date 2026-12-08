"""CP-045 exact finite checks: arithmetic models, ghost identities, synthetic BK matrices.
Not a computation of actual Eisenstein classes, q-Witt orders or period rings.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
import sys
import sympy as sp


def factors(n):
    n = abs(n); out = {}; p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: out[n] = 1
    return out


def v(n,p):
    n = Q(n)
    if n == 0: return float('inf')
    a,b = abs(n.numerator), n.denominator; t = 0
    while a%p == 0: a//=p; t+=1
    while b%p == 0: b//=p; t-=1
    return t


def check_collision():
    count=0; crt=0
    for a,b in product(range(1,51),repeat=2):
        if gcd(a,b)!=1: continue
        c=a+b; s=min(a,b); x=Q(a,c)
        j=256*(1-x+x*x)**3/(x*x*(1-x)**2)
        disc=Q(1,256)*x*x*(1-x)**2
        for p in set(factors(2*a*b*c)):
            d=v(a*b*c,p); delta=max(0,-v(j,p))
            v_omega2=Q(delta-v(disc,p),6)
            v_sigma=v(Q(s,c),p)+v_omega2
            err=Q(max(0,8-2*d),6) if p==2 else 0
            assert v_sigma==v(s,p)+err
            m=v_sigma.numerator//v_sigma.denominator
            if m and delta>0:
                assert s%p==0
            count+=1
        if c<=32: continue
        def active(n): return prod(p for p,d in factors(n).items() if d>4*(p==2))
        A0,B,C=map(active,(s,max(a,b),c)); A=s* (2 if v(a*b*c,2)==1 else 1)
        assert gcd(A,B*C)==1
        assert A%A0==0
        # In coordinates (alpha,t=A*beta): alpha divisible by A0,
        # t=-A*alpha mod B and t=A*alpha mod C.
        t=(A*A0 + C*((-2*A*A0*pow(C,-1,B))%B))%(B*C)
        if 2*t>B*C: t-=B*C
        assert (A*A0+t)%B==(A*A0-t)%C==0
        assert abs(2*t)<=B*C
        assert sp.Matrix([[A0,0],[Q(t,A),Q(B*C,A)]]).det()==Q(A0*B*C,A)
        crt+=1
    return count,crt


def check_mean():
    count=0
    # Characteristic distinct from ell: exact model of a characteristic-zero ghost,
    # not a calculation in a residue ring of characteristic ell.
    for ell,d in [(3,3),(3,9),(5,5),(5,25),(7,7),(11,11)]:
        q=next(q for q in sp.primerange(d+1,100*d+100) if (q-1)%d==0 and q!=ell)
        root=pow(int(sp.primitive_root(q)),(q-1)//d,q)
        for x in range(1,q):
            t=pow(x,d,q)
            if t==1: continue
            def B(z): return z*pow((1-z)%q,-1,q)%q
            mu=sum(B(x*pow(root,j,q)%q) for j in range(d))*pow(d,-1,q)%q
            assert mu==B(t)
            mup=sum(B(pow(x*pow(root,j,q)%q,ell,q)) for j in range(d))*pow(d,-1,q)%q
            assert mup==mu
            assert sum((B(x*pow(root,j,q)%q)-mu)%q for j in range(d))%q==0
            count+=1
    return count


def check_matrices():
    b,a,D1,D2,l,a1=sp.symbols('b a D1 D2 l a1')
    I=sp.eye(3); U=sp.zeros(3); V=sp.zeros(3); W=sp.zeros(3)
    U[1,0]=V[2,1]=W[2,0]=1
    A=I+a*U+b*V; G=I-D1*U-D2*W; F=sp.diag(1,l,l*l)*G
    # sigma D1=D1+a-a1, sigma D2=D2+bD1
    Fs=F.subs({D1:D1+a-a1,D2:D2+b*D1},simultaneous=True)
    assert (Fs*A-(I+l*a1*U+l*b*V)*F).applyfunc(sp.expand)==sp.zeros(3)
    Ax=I+b*V; Ay=I-b*U; Ai=I+b*U-b*V-b*b*W/2
    S=Ax.inv(); T=Ay.inv()
    assert (S*T*(T*S).inv()).applyfunc(sp.expand)==I-b*b*W
    assert Ai==(I-b*b*W/2)*(Ax*Ay).inv()
    assert sp.diag(1,l,l*l)*W==l*l*W*sp.diag(1,l,l*l)
    return 4


def check_bk():
    count=0
    for p,r in product((2,3,5),range(1,7)):
        # E(u)=u-p; B(u) is phi-pullback of an unshifted matrix.
        def B(u):
            d=(u**p-p)**r
            return sp.Matrix([[Q(1,d),Q(1+u**p,d)],[0,1]])
        C=sp.eye(2); Ci=sp.eye(2); P=sp.eye(2); P0=sp.eye(2)
        for j in range(4):
            P=P*B(p**(p**j)); P0=P0*B(0)
            N=P*P0.inv(); Ni=P0*P.inv()
            bound=p**j-r*(j+1)
            assert all(v(z,p)>=bound for z in N-C)
            assert all(v(z,p)>=bound for z in Ni-Ci)
            assert N*Ni==sp.eye(2)
            C,Ci=N,Ni; count+=1
    # Exact location of maximum of r(j+1)-p^j/e, for many e,p,r.
    ranges=0
    for p,e,r in product((2,3,5,7,11,13,17),(1,2,3,4,8,16,24,48),range(1,41)):
        j=0
        while (p-1)*p**j<e*r: j+=1
        B=max(Q(0),Q(r*(j+1))-Q(p**j,e))
        assert all(Q(r*(i+1))-Q(p**i,e)<=B for i in range(50))
        ranges+=1
    return count,ranges


if __name__=='__main__':
    print(sys.version.split()[0], 'SymPy',sp.__version__)
    a,b=check_collision(); c=check_mean(); d=check_matrices(); e,f=check_bk()
    print(dict(collision=a,crt=b,ghost=c,matrices=d,bk_matrix=e,bk_bound=f))
    print('exact total',a+b+c+d+e+f)
