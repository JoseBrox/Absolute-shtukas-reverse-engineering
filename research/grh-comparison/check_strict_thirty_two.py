"""Actual strict order-sixteen class at modulus 32, and its marked Tate normalizations."""
from fractions import Fraction
from itertools import product
from check_strict_sixty_four import PLACES, unit_log, solvable
from check_tame8 import punit, sym4

LAM=Fraction(96,215)
MU=1-LAM
E1=(1,0,0,1)
SWAP=(0,1,1,0)
WITNESSES={3:(10,9,0,8,4),5:(6,7,4,2,1),7:(12,15,8,0,2),
           17:(0,11,0,8,2),43:(10,7,4,10,1)}
DYADIC=(2,9,8,0,0)


def mm(x,y,n=32):
    a,b,c,d=x;e,f,g,h=y
    return tuple(k%n for k in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))


def inv(x,n=32):
    a,b,c,d=x
    t=pow(a*d-b*c,-1,n)
    return tuple(k*t%n for k in (d,-b,-c,a))


def evaluate(B,gb,k,chi,kl,km):
    """Primal c, then (rho-1)/2 in the Tate basis. All values are mod 16."""
    g=mm(mm(inv(B),gb),B)
    if g[3]%4==3:
        g=tuple(-v%32 for v in g)
    assert g[3]%4==1
    x,y=g[2]//2%2,g[1]//2%2
    assert (x,y)==(kl%2,km%2)
    h=(g[3]-1)//4%2
    z=[km,8*h,8*x*y,8*(h^(x*y)),kl]
    z[0]-=2*(3*k(5)+k(7)+3*k(17)+7*k(43))
    z[4]-=2*(6*k(2)+4*k(3))
    z[1]+=8*k(2)
    z[2]+=8*(k(3)+k(7)+k(43))
    z[3]+=8*(k(5)+k(7)+k(17)+k(43))
    value=[sum(v*u for v,u in zip(row,z))%16 for row in sym4(B,16)]
    matrix=[[(chi*w-int(i==j))//2%16 for j,w in enumerate(row)]
            for i,row in enumerate(sym4(gb,32))]
    return value,matrix


def test_tame():
    for p,(cusp,B) in PLACES.items():
        t=cusp/16                    # times a principal sixteenth power
        def unit(d):
            v,b=punit(d,p);_,c=punit(t,p)
            return unit_log(b*pow(c,-v,p)%p,p),v
        for fo in range(1,16,2):
            rows=[];rhs=[]
            for idx,gb,g in ((0,(p,0,0,1),p),(1,(1,2,0,1),1)):
                def k(d):return unit(d)[idx]*(fo if idx==0 else 1)
                R=4*k(2)+idx         # R^2=16t times a principal eighth power.
                if p==3:
                    kl,km=R+g-1,0
                elif p in (7,17):
                    kl,km=g-1,R
                else:
                    kl,km=-R+g-1,-R+(g-1)//2
                val,mat=evaluate(B,gb,k,g,kl,km)
                rhs+=val;rows+=mat
            assert solvable(rows,rhs,16)
            if fo==1:
                assert rhs==[sum(a*b for a,b in zip(row,WITNESSES[p]))%16 for row in rows]


def dyadic_unit(d):
    d=Fraction(d)
    def split(k):
        n=0
        while k%2==0:k//=2;n+=1
        return n,k
    v,m=split(d.numerator);w,n=split(d.denominator)
    u=m*pow(n,-1,64)%64
    s,e=next((s,e) for s,e in product(range(2),range(16)) if (-1)**s*5**e%64==u)
    return s,v-w,e


def test_two():
    inputs=(2,3,5,7,17,43,-1,LAM/16)
    units={d:dyadic_unit(d) for d in inputs}
    assert int(LAM.numerator//16)*pow(LAM.denominator,-1,8)%8==2
    checks=0
    for g,a,b in product(range(1,32,2),range(16),range(16)):
        if a%2!=int(g%8 in (3,5)):
            continue
        def k(d):
            s,v,e=units[d];return s*((g-1)//2)+v*a+e*b
        kt=k(LAM/16)
        kl=4*k(2)+kt+8*k(-1)+g-1
        km=8*k(5)
        val,mat=evaluate(SWAP,(g,2*kt,0,1),k,g,kl,km)
        assert val==[sum(s*t for s,t in zip(row,DYADIC))%16 for row in mat]
        checks+=1
    assert checks==2048


if __name__=="__main__":
    test_tame()
    test_two()
    for kl,km in product(range(0,16,2),repeat=2):
        val,mat=evaluate(E1,(-1,0,0,1),lambda u:0,-1,kl,km)
        assert solvable(mat,val,16)
    print("Strict order-16 generator: five literal tame witnesses, all 40 tame")
    print("orientations, the real representative and all 2,048 dyadic tuples verified.")
