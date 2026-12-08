"""Exact modular-rank test of the mixed first-layer lattice.
Python standard library only.
"""
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod


def factors(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def mod_rank(rows, p):
    a = [[x % p for x in row] for row in rows]
    nr, nc = len(a), len(a[0])
    r = 0
    for j in range(nc):
        pivot = next((i for i in range(r, nr) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][j], -1, p)
        a[r] = [x*inv % p for x in a[r]]
        for i in range(r+1,nr):
            v = a[i][j]
            if v:
                a[i] = [(x-v*y)%p for x,y in zip(a[i],a[r])]
        r += 1
        if r==nr:
            break
    return r


def check(a, b, primes):
    c = a+b
    R = prod(primes)
    indices = list(product(*(range(p) for p in primes)))
    pos = {alpha: i for i, alpha in enumerate(indices)}
    zero = indices[0]

    def series(n):
        fs = factors(n)
        out = {}
        for alpha in indices:
            val = Fraction(1)
            for p,k in zip(primes,alpha):
                m = p**fs.get(p,0)
                val *= Fraction(comb(m,k+1),m) if k+1<=m else 0
            if val:
                out[alpha] = val
        return out

    def multiply(x,y):
        out = {}
        for alpha,v in x.items():
            for beta,w in y.items():
                g = tuple(i+j for i,j in zip(alpha,beta))
                if g in pos:
                    out[g] = out.get(g,0)+v*w
        return {k:v for k,v in out.items() if v}

    def add(x,y,u=1,v=1):
        return {alpha:u*x.get(alpha,0)+v*y.get(alpha,0)
                for alpha in indices}

    A,B,C = (series(n) for n in (a,b,c))
    cols=[]
    for X,Y in ((A,B),(A,C),(B,C)):
        XY=multiply(X,Y)
        for beta in indices[1:]:
            col=[0]*(R-1)
            for alpha,v in XY.items():
                g=tuple(i+j for i,j in zip(alpha,beta))
                if g in pos and g!=zero:
                    w=v*R
                    assert w.denominator==1
                    col[pos[g]-1]=w.numerator
            cols.append(col)
    denom=[]
    for alpha in indices[1:]:
        mixed=sum(k!=0 for k in alpha)>=2
        denom.append(prod(p for p,k in zip(primes,alpha) if mixed and k==p-1))
    # Every generator is in the predicted lattice. A single square block
    # (multiplication by AB) is triangular with diagonal D_alpha,
    # so the index can only have prime divisors in S. Full modular row
    # rank at each such prime certifies equality of the integer lattices.
    diag = [R//d for d in denom]
    assert all(v % diag[i] == 0 for col in cols for i,v in enumerate(col))
    rows = [[col[i]//diag[i] for col in cols] for i in range(R-1)]
    assert all(rows[i][i]==denom[i] for i in range(R-1))
    assert all(rows[i][j]==0 for i in range(R-1) for j in range(i+1,R-1))
    assert all(mod_rank(rows,p)==R-1 for p in primes)
    # Base additive lift: normalized a,b series; transverse coefficient.
    U=pow(b,-1,c)
    V=(1-b*U)//c
    W=(1+a*U)//c
    xa=multiply(A,add(B,C,b*U,c*V))
    xb=multiply(B,add(A,C,-a*U,c*W))
    ell=add(xb,xa,Fraction(1,c),Fraction(-1,c))
    assert ell[zero]==0
    for alpha,D in zip(indices[1:],denom):
        active=[(p,k) for p,k in zip(primes,alpha) if k]
        v=ell[alpha]
        if len(active)==1 and active[0][1]==active[0][0]-1:
            p=active[0][0]
            expect=(-pow(c,-1,p) if a%p==0 else pow(c,-1,p) if b%p==0 else -pow(a,-1,p))%p
            x=p*v
            assert x.denominator==1 and x.numerator%p==expect
        else:
            assert (D*v).denominator==1
    return R-1


def main():
    cases=dimensions=0
    for c in range(2,41):
        for a in range(1,c//2+1):
            b=c-a
            if gcd(a,b)!=1:
                continue
            ps=sorted(set(factors(a))|set(factors(b))|set(factors(c)))
            if prod(ps)>70:
                continue
            dimensions+=check(a,b,ps)
            cases+=1
    print(f'{cases} triples; {dimensions} nonconstant monomials; exact modular lattice and base-coset checks passed.')


if __name__=='__main__':
    main()
