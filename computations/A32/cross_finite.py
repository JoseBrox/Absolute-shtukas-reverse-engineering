from functools import cache
from sympy import primerange,bernoulli
from finite_large_prime import irregular,large2
from test_stencil import stencil
import sys
top=int(sys.argv[1])
@cache
def numerator(m): return int(bernoulli(m).p)
checks=0
for p in primerange(3,top+1):
    ids=irregular(p)
    assert ids==[i for i in range(2,p-1,2) if numerator(i)%p==0]
    for m in ids:
        k=p-1-m
        assert large2(p,k)==(stencil(p,k,2)==0)
        checks+=1
print(top,checks)
