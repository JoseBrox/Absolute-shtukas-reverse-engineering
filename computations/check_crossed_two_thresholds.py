"""Exact 2-by-2 threshold calibration on the literal coarse bit scaffold."""
from fractions import Fraction as F
from itertools import product

def ln_interval(x,n=32):
    z=F(x-1,x+1)
    s=2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
    return s,s+2*z**(2*n+1)/(F(2*n+1)*(1-z*z))

a,b=ln_interval(2); c,d=ln_interval(3)
p_lo=F(405639,10**6); p_hi=F(405640,10**6)
assert p_lo < 1-F(3,8)*d/a <= 1-F(3,8)*c/b < p_hi

H=tuple(F(j,1000) for j in (-1293,-915,-701,-539,-402,-279,-165,-54,
                             54,165,279,402,539,701,915,1293))
X=(F(-93,200),F(243,200))
Y=(F(-1,4),F(3,4))
S=(-2,0,2)
N=16

def unnormalized_mass(k,x,y,selected_on_active):
    total=F()
    for s in S:
        active=tuple((a,b) for a,b in product((-1,1),repeat=2) if a+b==s)
        m=len(active)
        for a0,b0,z in product((-1,1),(-1,1),(-F(1,2),F(1,2))):
            y0=a0+F(b0,2)+z+F(s,2)
            b=F(sum(y0+t<=y for t in (-F(1,2),F(1,2))),2)
            for ell in range(N):
                n=0
                for a,b1 in active:
                    hs=H[(ell+(k if a>b1 else 0))%N]
                    bstar=b1 if selected_on_active else b0
                    lo=p_lo*(a+a0)+bstar+hs
                    hi=p_hi*(a+a0)+bstar+hs
                    assert max(lo,hi)<x or min(lo,hi)>x
                    n+=lo<x
                total+=m*max(F(0),F(n,m)+b-1)
    return total

expected={(False,2):(137,173,234,327), (False,4):(135,171,234,326),
          (True,2):(136,172,234,F(653,2)), (True,4):(136,172,234,F(653,2))}
tables={(sel,k):tuple(unnormalized_mass(k,x,y,sel) for x,y in product(X,Y))
        for sel,k in expected}
assert tables==expected,(tables,expected)
bound=4*4*2*N  # total active cells × other edge bit cells × C residual × U private
average={sel:tuple((a+b)/(2*bound) for a,b in zip(tables[sel,2],tables[sel,4]))
         for sel in (False,True)}
assert average[False]==average[True]==tuple(map(F,("17/64","43/128","117/256","653/1024")))
print("finite exact tables / 512:",tables)
print("matching normalized 2-by-2 table:",average[True])
