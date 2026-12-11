#!/usr/bin/env python3
"""CP-H04: independent fixed-point interval AGM certificates for exact scan.
Usage: python cert_scan.py candidates1048576.txt
Only standard library. All intervals outward-rounded; no floating-point arithmetic.
"""
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path
import sys
S=10**36

def floor(a):return a.numerator//a.denominator
class I:
    def __init__(self,a,b=None):
        a=F(a);b=a if b is None else F(b);assert a<=b
        self.lo=floor(a*S);self.hi=-floor(-b*S)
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
    def sqrt(x):
        assert x.lo>=0;return I.raw(isqrt(x.lo*S),isqrt(x.hi*S)+1)
    def abs(x):
        if x.lo<=0<=x.hi:return I.raw(0,max(-x.lo,x.hi))
        return -x if x.hi<0 else x
    def report(x,k=12):
        div=10**(36-k);lo=x.lo//div;hi=-((-x.hi)//div)
        def fmt(n):return ('-' if n<0 else '')+str(abs(n)//10**k)+'.'+str(abs(n)%10**k).zfill(k)
        return '['+fmt(lo)+', '+fmt(hi)+']'
def iv(x):return x if isinstance(x,I) else I(x)
def atan(q):
    v=sum(((-1)**n*q**(2*n+1)/(2*n+1) for n in range(60)),F(0))
    return I(v,v+q**121/121)
PI=16*atan(F(1,5))-4*atan(F(1,239))

def agm(t):
    assert 0<t<1
    a=I(1);b=I(1-t).sqrt();v=I(t/2)
    for n in range(1,15):
        c=((a-b)/2).abs();v+=2**(n-1)*c*c
        a,b=(a+b)/2,(a*b).sqrt()
    M=I.raw(b.lo,a.hi);C=((a-b)/2).abs().hi
    assert C<=b.lo and C>=0
    tail=F(8,7)*2**14*F(C,S)**2
    return M,v+I(0,tail)

def intervals(L,R):
    t=F(L,L+R);M,v=agm(t);Mp,vp=agm(1-t)
    ck=v+vp+2*M*Mp/PI;assert ck.lo<=S<=ck.hi
    f=v+M*Mp/PI;scale=PI/(M*Mp)
    assert (scale*f).lo>S and (scale*(1-f)).lo>S
    return f,scale

def rad(n):
    out=1;p=2
    while p*p<=n:
        if n%p==0:
            out*=p
            while n%p==0:n//=p
        p+=1
    return out*n

def eff(n):
    if n%2:return rad(n)
    if n%16:return 0
    return rad(n)*(4 if n%32==0 else 2)

def pole(L,R,u):
    H=L+R;A=L*(H-u);B=-R*u;C=H*(L-u);g=gcd(A,B)
    assert A+B==C and C!=0
    assert g==gcd(H,u)*gcd(L,u)*gcd(R,H-u)
    P,Q,J=sorted((abs(A)//g,abs(B)//g,abs(C)//g));assert P+Q==J and gcd(P,Q)==1
    return P,Q,J,g

def pole_class(P,Q):
    J=P+Q;dL,dR,dH=map(eff,(P,Q,J))
    if not (dL and dR and dH):return 'low-dyadic'
    D=J//dH;j0=dL*((D*pow(dL,-1,dR))%dR) if dR>1 else 0
    js=range(j0 or dL*dR,D,dL*dR)
    if not js:return 'high-dyadic exterior only'
    f,scale=intervals(P,Q)
    vals=[scale*(f-F(j,D)).abs() for j in js]
    assert all(v.lo>0 and (v.lo>S or v.hi<S) for v in vals)
    m=min(vals,key=lambda v:v.lo)
    if m.hi<S:return 'high-dyadic negative '+m.report()
    return 'high-dyadic positive (all interior >1)'

def run(path):
    groups={};n=0
    for line in Path(path).read_text().splitlines():
        if not line or line.startswith('#'):continue
        L,R,H,j,D,dl,dr,dh=map(int,line.split());assert 0<L<=R and L+R==H and gcd(L,R)==1
        assert (dl,dr,dh)==tuple(map(eff,(L,R,H))) and D==H//dh and H%dh==0
        assert 0<j<D and j%dl==0 and (D-j)%dr==0
        groups.setdefault((L,R,H,D,dl,dr,dh),[]).append(j);n+=1
    negative=[];positive=0
    for (L,R,H,D,dl,dr,dh),js in groups.items():
        j0=dl*((D*pow(dl,-1,dr))%dr) if dr>1 else 0
        assert js==list(range(j0 or dl*dr,D,dl*dr))
        f,scale=intervals(L,R)
        vals=[(scale*(f-F(j,D)).abs(),j) for j in js]
        assert all(v.lo>0 and (v.lo>S or v.hi<S) for v,j in vals)
        best,j=min(vals,key=lambda z:z[0].lo)
        if best.hi<S:
            assert all(best.hi<w.lo for w,k in vals if k!=j)
            negative.append((best,L,R,H,j,D,dl,dr,dh))
        else:positive+=1
    negative.sort(key=lambda z:z[0].lo)
    assert all(negative[0][0].hi<z[0].lo for z in negative[1:])
    overlap=[(negative[i][1:4],negative[i+1][1:4]) for i in range(len(negative)-1) if negative[i][0].hi>=negative[i+1][0].lo]
    print('overlapping nonminimum intervals (no strict rank asserted)',overlap)
    print('interior triples',len(groups),'interior lifts',n,'negative',len(negative),'positive',positive,'no exact splitting')
    print('L R H shadow exp(s) pole triple gcd pole classification')
    grows=0;bad=0;low=0;highneg=0
    for v,L,R,H,j,D,dl,dr,dh in negative:
        u=dh*j;P,Q,J,g=pole(L,R,u);assert g%(dl*dr*dh)==0
        pc=pole_class(P,Q);grows+=J>=H;bad+=pc.startswith('high-dyadic exterior') or pc.startswith('high-dyadic positive');low+=pc.startswith('low-dyadic');highneg+=pc.startswith('high-dyadic negative')
        print(L,R,H,F(j,D),v.report(),(P,Q,J),g,pc)
    print('negative cases with pole height >= original',grows,'pole high-dyadic positive',bad,'pole low-dyadic',low,'pole high-dyadic negative',highneg)
    print('minimum',negative[0][1:4],negative[0][0].report())
if __name__=='__main__':run(sys.argv[1])
