"""Cross-check every irregular case in the specified first tame period."""
from sympy import primerange
from finite_large_prime import irregular,large2
from test_stencil import stencil
import sys
top=int(sys.argv[1])
tests=0
raw=0
for p in primerange(5,top+1):
    for k in range(2,p-4,2) if p<70 else (p-1-m for m in irregular(p)):
        M=p**3
        H=sum(pow(x,-k,M) for x in range(1,p))%M
        assert H%p==0
        if p<70:
            assert H//p==(-k*stencil(p,k,2))%(p*p)
            raw+=1
        else:
            assert H%p**2==0 and (H==0)==large2(p,k)
            tests+=1
print(top,tests,raw)
