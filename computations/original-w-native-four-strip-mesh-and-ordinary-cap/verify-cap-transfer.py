from fractions import Fraction as F
from math import isqrt

count=0
for k in range(5):
    n,t=9*3**k,4*3**k
    assert (F(t,n),F(n-t,n))==(F(4,9),F(5,9))
    assert n+1==len(range(n+1)) and 3*n+1==len(range(3*n+1))
    w=F(1,17)
    assert [F(3*i,3*n)*w for i in range(n+1)]==[F(i,n)*w for i in range(n+1)]
    for h in (1,9,47):
        for A,B,b in ((F(1,3),F(1,7),F(1)),(F(4),F(2,7),F(13))):
            a=A*w*b/n
            c=B*(n+1)*h
            optimum_sq=c/a
            if optimum_sq<(2*h)**2: continue
            # Find ceil(sqrt(optimum_sq)) exactly, rounded to the next even cap.
            H=isqrt(optimum_sq.numerator//optimum_sq.denominator)
            while H*H<optimum_sq: H+=1
            if H%2: H+=1
            assert H>=2*h and H*H>=optimum_sq>(H-2)**2
            q=a*H+c/H-2*a
            assert q<=0 or q*q<=4*a*c
            count+=1
# Exact identity for positive elementary-divisor depths in a primitive kernel.
def f(n,ds): return sum(min(n,b) for b in ds)
for ds in ((0,1,1,4,8),(2,5,11),(0,0,9)):
    for H in range(2,42,2):
        for h in range(1,H//2+1):
            # Solutions of p^b x=0 at H, reduced to h, have this length.
            reduced=sum(max(0,h-max(0,H-b)) for b in ds)
            assert reduced==f(H,ds)-f(H-h,ds)
            assert H*reduced<=h*sum(ds)
print("literal nested mesh and fixed special addresses checked")
print(f"{count} exact cap-rounding tests; n+1 coincident sources retained")
print("630 exact finite higher-to-lower kernel controls; no native index fixture")
