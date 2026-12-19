"""Exact controls for local Schanuel contact jets; standard library only."""
from fractions import Fraction as Q
from math import comb, factorial, gcd
from itertools import product

def exp_comp(f, g, n):   # ordinary power-series composition, zero constant term in g
    q=[Q(1)]+[Q(0)]*n
    out=[Q(0)]*(n+1)
    for t in f:
        out=[x+t*y for x,y in zip(out,q)]
        q=[sum(q[j]*g[k-j] for j in range(k+1)) for k in range(n+1)]
    return out

def inverse(f,n):        # over Q, ordinary coefficients; not the integral recursion in proof
    g=[Q(0)]*(n+1)
    for i in range(1,n+1):
        g[i]=((i==1)-exp_comp(f,g,i)[i])/f[1]
    return g

def val(i,p):
    k=0
    while i and i%p==0:
        k+=1;i//=p
    return k

def main():
    # Normalized source using y0=-1 (invert 2 if y0-1 is required for this control).
    # w=1-y/y0; b1 = -log(1-w). Inverse w=1-exp(-b1).
    n=14; f=[Q(0)]+[Q(1,i) for i in range(1,n+1)]
    g=inverse(f,n)
    assert g==[Q(0)]+[Q((-1)**(i-1),factorial(i)) for i in range(1,n+1)]
    # Nonlinear log pivot with integral unit linear term: 2w+log(1-w).
    f=[-a for a in f]; f[1]+=2
    g=inverse(f,n)
    assert all((a*factorial(i)).denominator==1 for i,a in enumerate(g))
    # Independent differentiated equation: (1-2w) dw/db = 1-w.
    for i in range(n):
        lhs=(i+1)*g[i+1]-2*sum(g[j]*(i-j+1)*g[i-j+1] for j in range(1,i+1))
        assert lhs==(i==0)-g[i]
    # Sharp multi-index denominators (pivot graph, all multiindices with 1<=|alpha|<=12).
    cases=0
    for a,b,c in product(range(13),repeat=3):
        m=a+b+c
        if not (1<=m<=12):continue
        co=Q((-1)**m*comb(m,a)*comb(m-a,b),factorial(m))
        assert co.denominator==factorial(a)*factorial(b)*factorial(c)
        d=gcd(gcd(a,b),c)
        raw=Q((-1)**d,d)           # -log(1+u^(alpha/d))
        assert raw.denominator==d and all((v*raw).denominator==1 for v in (a,b,c))
        cases+=1
    # Mixed log/ordinary charts. Take q=e^(-u), which has integral divided u-jets,
    # and a nonpivot -log(1+(2+q)*v) around a fixed source unit.  For [v^b] this
    # is (-1)^b(2+q)^b/b; differentiate in u to remove the possible extra b.
    mixed=0
    for a,b in product(range(1,13),range(1,13)):
        # EGF in u for (2+e^(-u))^b, independent binomial expansion.
        bivariate=Q(sum(comb(b,j)*2**(b-j)*(-j)**a for j in range(b+1)),b)
        shifted=sum(comb(b-1,j)*2**(b-1-j)*(-j-1)**(a-1) for j in range(b))
        assert bivariate == -shifted and bivariate.denominator==1
        mixed+=1
    # Finite precision sharpness for single given jet on the log-pivotal example.
    bounds=0
    for i,p,k in product(range(1,23),(2,3,5,7,11),(1,2,3,4)):
        s=val(factorial(i),p); t=s+k-1
        raw=Q(p**t,factorial(i)); assert val(raw.numerator,p)-val(raw.denominator,p)==k-1
        assert val((raw*factorial(i)).numerator,p)==t
        bounds+=1
    print(f"PASS: inverse jets through {n} in two charts, {cases} multidegrees, {mixed} mixed logarithmic coefficients, {bounds} sharp precision cases.")
if __name__=='__main__':main()
