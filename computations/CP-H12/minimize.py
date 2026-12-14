#!/usr/bin/env python3
"""Exact closest-vector certificates on actual rational Hodge symmetric lattices.
All interval arithmetic uses rational endpoints on a fixed grid. No floating-point
ranking is used to prove uniqueness. Formulas use AHE14/15/41/48.
"""
from fractions import Fraction as F
from math import comb, gcd, isqrt
import sympy as sp
S=10**60

def floor(a): return a.numerator//a.denominator
class I:
    def __init__(self,a,b=None):
        a=F(a);b=a if b is None else F(b);assert a<=b
        self.lo=floor(a*S); self.hi=-floor(-b*S)
    @classmethod
    def raw(cls,lo,hi):
        z=cls.__new__(cls);z.lo=lo;z.hi=hi;assert lo<=hi;return z
    def __add__(x,y):
        y=iv(y);return I.raw(x.lo+y.lo,x.hi+y.hi)
    __radd__=__add__
    def __neg__(x):return I.raw(-x.hi,-x.lo)
    def __sub__(x,y):return x+-iv(y)
    def __rsub__(x,y):return iv(y)+-x
    def __mul__(x,y):
        y=iv(y);v=[a*b for a in (x.lo,x.hi) for b in (y.lo,y.hi)]
        return I.raw(min(v)//S,-((-max(v))//S))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=iv(y);assert y.lo*y.hi>0
        return x*I(F(S,y.hi),F(S,y.lo))
    def __rtruediv__(x,y):return iv(y)/x
    def __pow__(x,n):
        if n==0:return I(1)
        if n==2:return x.abs()*x.abs()
        return x*(x**(n-1))
    def abs(x):
        if x.lo<=0<=x.hi:return I.raw(0,max(-x.lo,x.hi))
        return -x if x.hi<0 else x
    def sqrt(x):
        assert x.lo>=0;return I.raw(isqrt(x.lo*S),isqrt(x.hi*S)+1)
    def mid(x):return F(x.lo+x.hi,2*S)
    def report(x,k=15):
        d=10**(60-k);a=x.lo//d;b=-((-x.hi)//d)
        def fmt(n):return ('-' if n<0 else '')+str(abs(n)//10**k)+'.'+str(abs(n)%10**k).zfill(k)
        return '['+fmt(a)+', '+fmt(b)+']'
def iv(x):return x if isinstance(x,I) else I(x)
def atan(q):
    # even number of terms: lower endpoint by alternating-series theorem.
    v=sum(((-1)**n*q**(2*n+1)/(2*n+1) for n in range(100)),F(0))
    return I(v,v+q**201/201)
PI=16*atan(F(1,5))-4*atan(F(1,239))

def agm(t):
    a=I(1);b=I(1-t).sqrt();v=I(t/2)
    for n in range(1,21):
        c=((a-b)/2).abs();v+=2**(n-1)*c*c
        a,b=(a+b)/2,(a*b).sqrt()
    M=I.raw(b.lo,a.hi);C=((a-b)/2).abs().hi
    assert C<=b.lo and C>=0
    tail=F(8,7)*2**20*F(C,S)**2
    return M,v+I(0,tail)

def intervals(L,R):
    t=F(L,L+R);M,v=agm(t);Mp,vp=agm(1-t)
    ck=v+vp+2*M*Mp/PI;assert ck.lo<=S<=ck.hi
    return v+M*Mp/PI,PI/(M*Mp)

def exact_min(k,theta,y,tau,N):
    c=[-((-i*theta.numerator)//theta.denominator) for i in range(k+1)]
    steps=[tau**i * N**c[i] for i in range(k+1)]
    # Physical coefficient of W^i V^(k-i), after actual primitive frame shear.
    def coeff(i,vs):
        return sum((comb(k-j,i-j)*y**(i-j)*steps[j]*vs[j] for j in range(i)),I(0))
    def full(vs):
        return sum(((coeff(i,vs[:i])+steps[i]*vs[i])**2/comb(k,i) for i in range(1,k+1)),I(0))
    babai=[1]
    for i in range(1,k+1):babai.append(round((-coeff(i,babai)/steps[i]).mid()))
    upper=full(babai).hi
    candidates=[];nodes=0
    def dfs(vs,partial):
        nonlocal nodes,upper
        i=len(vs);nodes+=1
        if i>k:
            if partial.lo<=upper:
                candidates.append((tuple(vs),partial));upper=min(upper,partial.hi)
            return
        if partial.lo>upper:return
        offset=coeff(i,vs)
        budget=I.raw(0,(upper-partial.lo)*comb(k,i)).sqrt()
        # Necessary interval for integer coefficient (covers all feasible real values).
        lo=(-offset-budget)/steps[i];hi=(-offset+budget)/steps[i]
        left=-((-lo.lo)//S);right=hi.hi//S
        for m in range(left,right+1):
            value=offset+steps[i]*m
            new=partial+value**2/comb(k,i)
            if new.lo<=upper:dfs(vs+[m],new)
    dfs([1],I(0))
    best,bestnorm=min(candidates,key=lambda v:v[1].hi)
    assert all(bestnorm.hi<norm.lo for v,norm in candidates if v!=best)
    assert full(best).lo==bestnorm.lo and full(best).hi==bestnorm.hi
    polycoeff=[(-1)**i * best[i] * N**c[i] for i in range(k+1)]
    X=sp.symbols('X');f=sp.Poly.from_list(polycoeff,X)
    print('k',k,'theta',theta,'exponents',c,'unique grid',best[1:],'nodes',nodes,'leaves',len(candidates))
    print('  size',bestnorm.sqrt().report(24),'shift polynomial',f.as_expr(),'factorization',sp.factor_list(f.as_expr()))
    disc=sp.discriminant(f)
    print('  polynomial discriminant',disc)
    if f.as_expr()!=X**k:
        witness=next(q for q in sp.primerange(2,1000) if sp.Poly(f,X,modulus=q).is_irreducible)
        modf=sp.Poly(f,X,modulus=witness);xx=sp.Poly(X,X,modulus=witness)
        def powmod(x,n):
            v=sp.Poly(1,X,modulus=witness)
            while n:
                if n&1:v=(v*x).rem(modf)
                x=(x*x).rem(modf);n//=2
            return v
        assert (powmod(xx,witness**k)-xx).rem(modf).is_zero
        for q in sp.factorint(k):
            assert sp.gcd(powmod(xx,witness**(k//q))-xx,modf).degree()==0
        print('  certified irreducible reduction prime',witness)
        if k==3:
            from sympy.polys.numberfields import round_two
            _,field_disc=round_two(f)
            ratio=disc//field_disc;index=isqrt(int(ratio))
            assert disc==field_disc*index**2
            print('  SymPy round_two field discriminant',field_disc,'order index',index)
    # Record Newton polygons via lower convex hull, exact valuations at conductor primes.
    for p in sp.factorint(N):
        pts=[]
        for i in range(k+1):
            n=abs(int(f.nth(i)))
            if n==0:continue
            v=0
            while n%p==0:n//=p;v+=1
            while len(pts)>=2:
                a,b=pts[-2:];s1=F(b[1]-a[1],b[0]-a[0]);s2=F(v-b[1],i-b[0])
                if s2<=s1:pts.pop()
                else:break
            pts.append((i,v))
        slopes=[(b[0]-a[0],str(F(b[1]-a[1],b[0]-a[0]))) for a,b in zip(pts,pts[1:])]
        print('  p',p,'Newton slopes (length,slope)',slopes)
    return f,bestnorm

def sample():
    L,R,H=121,48234375,48234496; N=53130;u=4*766084
    assert L+R==H and gcd(L,R)==1
    a,b=-L,H;c=a+b;a2=(b-a-1)//4;a4=-a*b//16
    assert (1,a2,0,a4,0)==(1,12058654,0,364773376,0)
    Delta=(a*b*c)**2//256;c4=(1+4*a2)**2-48*a4
    assert gcd(c4,Delta)==1 and sp.factorint(abs(a*b*c)).keys()==sp.factorint(N).keys()
    m=u//4
    for p in sp.factorint(N):
        X=0 if p==2 or a*b%p==0 else a*pow(4,-1,p)%p
        Y=0 if p==2 else -X*pow(2,-1,p)%p
        assert (Y*Y+X*Y-X**3-a2*X**2-a4*X)%p==0
        assert (Y-3*X**2-2*a2*X-a4)%p==0 and (2*Y+X)%p==0 and (m+X)%p==0
    f,scale=intervals(L,R);y=scale*(F(u,H)-f);tau=scale*F(4,H);x=N*tau
    assert (2*y.abs()).hi<x.lo and (x*PI).hi<S
    print('actual deficit',L,R,H,'N',N,'m',m,'y',y.report(45),'step',x.report(45))
    for k in (3,4):
        for theta in (F(1,5),F(1,2),F(4,5)):
            exact_min(k,theta,y,tau,N)

if __name__=='__main__':sample()
