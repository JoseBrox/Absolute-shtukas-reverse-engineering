"""Independent identity tests for IR46, §§1–5.

Run python3 -B check_local.py alongside check_first.py.
Construct proper odd rational F, obtain all positive and negative principal
parts exactly, test the p-adic local decomposition modulo p² by an independently
computed integral. Also compare local Lambda moments with the determinant checker.
"""
from math import comb
from fractions import Fraction as R
from functools import lru_cache

import check_first as ext

MASK=((R(1,4),1),(R(1,3),-1))

def val(a,p):
    if not a:
        return 10**8
    a=R(a)
    k=0
    x,y=a.numerator,a.denominator
    while x%p==0:
        k+=1
        x//=p
    while y%p==0:
        k-=1
        y//=p
    return k

@lru_cache(None)
def bern(n):
    if n==0: return R(1)
    return -sum(comb(n+1,i)*bern(i) for i in range(n))/R(n+1)

def plain(n):
    if n%2==0: return R(0)
    return (R(3)**-n+R(2)**-n-R(4)**-n-1)*bern(n+1)/(n+1)

@lru_cache(None)
def unit_moment(p,i,N):
    assert i%2==1
    raw=R(0)
    for c in range(1,(p+1)//2):
        for n in range(N):
            m=plain(n)+sum(h*(-x)**n for x,h in MASK if p*x<c)
            assert val(m,p)>=0
            raw+=2*comb(i+n-1,n)*(-p)**n*R(c)**(-i-n)*m
    assert val(raw,p)>=0
    mod=p**N
    return raw.numerator*pow(raw.denominator,-1,mod)%mod

def series(factors,center,N):
    # Taylor coefficients of product_(root,power) (t-root)^power
    # at center. Roots at center must have nonnegative powers.
    if N<0:
        return []
    out=[R(1)]+[R(0)]*N
    for root,power in factors:
        if power==0: continue
        diff=R(center-root)
        if diff==0:
            assert power>0
            out=([R(0)]*power+out)[:N+1]
            continue
        if power>0:
            ps=[comb(power,k)*diff**(power-k) for k in range(min(power,N)+1)]
        else:
            ps=[(-1)**k*comb(-power+k-1,k)*diff**(power-k) for k in range(N+1)]
        out=[sum(ps[j]*out[i-j] for j in range(min(i+1,len(ps)))) for i in range(N+1)]
    return out

@lru_cache(None)
def gj(j,n):
    if j<0: return (-1)**n*gj(-j,n)
    # Independent formula in absolute distances.
    return (-1)**n*sum(h*abs(x-k)**(-1-n)
                       for k in range(-j,j+1) for x,h in MASK if abs(x-k)<j)

def local_jets(shape,L):
    ss,ee,mask=shape
    poles=[(R(j),-w) for j,w in ss]
    factors=poles+[(e,1) for e in ee]
    mat=[]
    for i in range(L):
        ff=factors+[(R(0),i)]
        atoms=sum(h*series(ff,-x,0)[0] for x,h in MASK[:mask])
        co=[atoms,R(0),R(0)]
        for j,w in ss:
            jet=series([f for f in ff if f!=(j,-w)],j,w-1)
            co[0]-=sum(gj(j,r)*jet[w-1-r] for r in range(w))
            if w>=3: co[1]+=jet[w-3]
            if w>=5: co[2]-=jet[w-5]
        mat.append(tuple(co))
    return mat

def check_shape(shape,mom):
    M,N,nums=ext.moments(shape)
    data=list(zip(*nums))
    if len(mom)<len(data):
        mom=local_jets(shape,len(data))
    ratio=None
    for i,row in enumerate(data):
        for a,b in zip(mom[i],row):
            assert bool(a)==bool(b),(shape,i,a,b)
            if a:
                if ratio is None: ratio=R(a,b)
                assert a==b*ratio,(shape,i,a,b,ratio)

def check(p,poles,zeros,power):
    # F=t^(1+2*power) Z(t²)/P(t²)^2
    signed=[(R(sign*a),-w) for (a,w) in poles for sign in (-1,1)]
    signedz=[(sign*b,1) for b in zeros for sign in (-1,1)]
    full=signed+signedz+[(R(0),2*power+1)]
    assert sum(k for a,k in full)<=-3
    d={}
    for u,z in signed:
        w=-z
        u=int(u)
        jet=series([f for f in full if f!=(u,-w)],u,w-1)
        for i in range(1,w+1):
            d[u,i]=jet[w-i]

    def C(i):
        return sum(d.get((a,i),R(0)) for a,w in poles)
    assert C(1)==0
    A=-sum(d[a,i]*gj(a,i-1) for a,w in poles for i in range(1,w+1))
    digits=3-max(0,min(val(C(i),p) for i in (3,5)))
    digits=max(digits,3,3-min(0,min(val(m,p) for m in d.values())))
    unit3=unit_moment(p,3,digits)
    unit5=unit_moment(p,5,digits)
    assert unit5%p==(-750*bern(p-5)/(p-5)).numerator*pow((-750*bern(p-5)/(p-5)).denominator,-1,p)%p
    # L(F)=A+T C3 at T=M3+p^-3.
    lhs=A+R(unit3*p**3+1,p**3)*C(3)
    rhs=R(0)
    # class zero by direct signed principal parts
    for (a,i),x in d.items():
        if a%p: continue
        rhs+=R(x,2*p**i)*(-gj(a//p,i-1)+(i==3)-(i==5)*p**5*unit5)

    touched=0
    for c in range(1,(p+1)//2):
        hit=lambda a: val(a-c,p)>=1
        ss=tuple((int((u-c)/p),-z) for u,z in signed if hit(u))
        ee=tuple((b-c)/p for b,z in signedz if hit(b))
        mask=sum(c>x*p for x,h in MASK)
        W=sum(w for j,w in ss)
        assert W+1<p-1
        M=W-len(ee)
        shape=(ss,ee,mask)
        # Truncation depth depends on unscaled valuation -M.
        jet=series([f for f in full if not hit(f[0])],c,M+1)
        mm=local_jets(shape,max(len(jet),2*(W+2)-1))
        check_shape(shape,mm)
        if ss and ee: touched+=1
        for i,v in enumerate(jet):
            a,b,k=mm[i]
            rhs+=v*R(p)**(i-M)*(a+b+p**5*unit5*k)
    error=val(lhs-rhs,p)
    assert error>=2,(p,zeros,power,lhs,rhs,error)
    return (touched,val(lhs,p),error)

if __name__=='__main__':
    cases=[]
    for p in (31,37,41,43,47,53,59):
        # Both signed classes c≈p/4 and c≈p/3 include positive, negative
        # and large signed pole indices, and one or more zeros.
        c1=p//4+1
        c2=p//3+1
        poles=[(p,6),(2*p,4),(c1,6),(p-c1,6),(p+c1,4),(2*p-c1,4),
               (c2,4),(p-c2,6),(2*p+c2,2),(c2+p,4)]
        zeros=[R(a)+x for a in range(4) for x,h in MASK]+[R(a+1)-x for a in range(3) for x,h in MASK]
        for power in (0,7,18):
            cases.append(check(p,poles,zeros,power))


    print("decompositions", len(cases), "shared classes", sorted(set(c[0] for c in cases)),
          "left valuations", sorted(set(c[1] for c in cases)),
          "minimum error valuation", min(c[2] for c in cases))
    shapes={s for _,pieces in ext.chambers(R(3,10),ext.END) for s in pieces}
    for shape in sorted(shapes):
        check_shape(shape,[])
    print("all local moment arrays", len(shapes))
