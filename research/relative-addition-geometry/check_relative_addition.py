"""CP-048 exact tests of transported-addition defects and fixed pole costs.
Finite integer-power cases; no computation in Gestalten or period rings.
"""
from math import gcd
from fractions import Fraction

def vp(n,p):
    if n==0: return float('inf')
    n=abs(n); d=0
    while n%p==0: n//=p; d+=1
    return d

def transport_int(x,p,s):
    if not x: return 0
    k=vp(x,p); u=x//(p**k)
    # Here s is a nonnegative multiple of p-1 (even at p=2),
    # so the torsion component raised to s is 1.
    return p**k*u**(1+s)

def check_finite():
    counts={'odd':0,'dyadic_deep':0,'dyadic_shallow':0,'dyadic_zero':0}
    for a in range(1,51):
        for b in range(1,51):
            if gcd(a,b)!=1: continue
            c=a+b
            for p in (2,3,5,7,11,13):
                d=vp(a*b*c,p)
                if d==0: continue
                if p!=2:
                    expected=d; key='odd'; ss=[(p-1)*p, (p-1)*p*p]
                else:
                    ss=[2,4,8,16]
                    if d>=2: expected=d; key='dyadic_deep'
                    else:
                        # signed relation A+B=C with A even, B,C odd
                        A,B=(a,b) if a%2==0 else ((b,a) if b%2==0 else (-c,a))
                        assert vp(A,2)==1 and B%2==1
                        expected=2*(vp(A+2*B,2)-1)
                        key='dyadic_zero' if expected==float('inf') else 'dyadic_shallow'
                for s in ss:
                    delta=transport_int(a,p,s)+transport_int(b,p,s)-transport_int(c,p,s)
                    assert vp(delta,p)==expected+vp(s,p),(a,b,c,p,s,expected,vp(delta,p))
                    counts[key]+=1
    return counts

def check_dyadic_family():
    for m in range(2,31):
        a,b,c=2,2**m-1,2**m+1
        assert vp(a*b*c,2)==1
        for s in (2,4,8):
            d=transport_int(a,2,s)+transport_int(b,2,s)-transport_int(c,2,s)
            assert vp(d,2)==2*m+vp(s,2)
    return 29*3

def vr(x,p):
    return vp(x.numerator,p)-vp(x.denominator,p)

def check_poles():
    # Map 1 -> f in the constant frame of O({0}). Local generator
    # of partial saturation carries v=-v_p(x) near 0; reduced support
    # multiplies once by p at a cusp. Track valuation of f times that generator.
    count=0
    for p in (3,5,7,11):
        for n in range(2,11):
            q=p**n
            for m in (1,2,3):
                for cusp in (0,1,'infty'):
                    if cusp==0:
                        x=Fraction(q,5*q+1); f=x**(1-m)
                    elif cusp==1:
                        x=Fraction(q+1,5*q+1); f=(1-x)**(-m)
                    else:
                        x=Fraction(q+1,4*q); f=x**m
                    assert 0<x<Fraction(1,2)
                    local_gen_val=1-max(vr(x,p),0)
                    assert -(vr(f,p)+local_gen_val)==m*n-1
                    count+=1
    # Interior algebraic pole at a root of X^2+1; p=5. Lift root 2.
    p=5; root=2; modulus=5
    for n in range(1,12):
        assert (root*root+1)%modulus==0
        c=5*modulus+1
        x=Fraction((root*c)%modulus+modulus,c)
        assert 0<x<Fraction(1,2) and vr(x,p)==vr(1-x,p)==0
        assert vr(x*x+1,p)>=n
        for m in (1,2,3):
            assert -vr((x*x+1)**(-m),p)>=m*n
            count+=1
        root=next(root+j*modulus for j in range(p) if ((root+j*modulus)**2+1)%(p*modulus)==0)
        modulus*=p
    return count

if __name__=='__main__':
    import sys
    print('Python',sys.version.split()[0])
    c=check_finite(); c['dyadic_family']=check_dyadic_family(); c['pole_cases']=check_poles()
    print(c); print('total',sum(c.values()))
