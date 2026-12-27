"""Integer controls for the semistable near-CM family; no analytic estimates."""
from math import gcd

def factor(x):
    out = []
    p = 2
    while p*p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            out.append((p, e))
        p += 1 if p == 2 else 2
    if x > 1:
        out.append((x, 1))
    return out

cases = local = squarefree_cases = 0
for n in range(1, 257):
    if n % 3 == 0:
        continue
    D = 64*n**3 - 27
    assert D == (4*n-3)*(16*n*n+12*n+9) and gcd(48*n,D)==1
    m, N = 0, 1
    for p, _ in factor(D):
        # Singular equations F=F_x=F_y=0: F_y determines y, and
        # reducing F with 3*x*x=n leaves 8*x**3=1.
        # n is a unit, so x=(3/8)/n is the only possible coordinate.
        x = 3*pow(8*n,-1,p) % p
        y = -pow(2,-1,p) % p
        assert (y*y + y - x**3 + n*x) % p == 0
        assert (3*x*x-n) % p == (2*y+1) % p == (8*x**3-1) % p == 0
        m += N*((-x-m)*pow(N,-1,p)%p)
        N *= p
        local += 1
    assert 0 < m < N and (3*m*m-n)%N==(8*m**3+1)%N==0
    q=4*n-3
    if all(e == 1 for _, e in factor(q)):
        assert (2*m+1)%q == 0
        assert min(m,N-m) >= (q-1)//2
        squarefree_cases += 1
    cases += 1
print(f"semistable models={cases}; bad-node controls={local}; squarefree-factor cases={squarefree_cases}")
