"""Independent reductions by columns modulo small prime powers. Python 3.12.16."""
from ast import literal_eval
from pathlib import Path


def layers(n, p, h):
    # Rebuild the transpose directly from the signed score, testing supersets.
    from math import sqrt, fsum
    H = fsum(1/j for j in range(1, n+1))
    w = [1/sqrt(j*H) for j in range(1,n+1)]
    S = [fsum(v if not i>>j & 1 else -v for j, v in enumerate(w))
         for i in range(1<<n)]
    # Only for a cross-check. The primary program certifies all comparisons.
    a = 0.43072729929546
    assert min(abs(abs(x)-a) for x in S) > 1e-12
    R = {i for i, x in enumerate(S) if abs(x) < a}
    D = [j for j, x in enumerate(S) if x > a]
    A = [{i: 1 for i in R if i & j == j} for j in D]
    out, d = [], len(D)
    for k in range(h, 0, -1):
        m, B, piv, order = p**k, [], {}, {}
        for u in sorted(A, key=len):
            while u:
                v = min(((order[i], i) for i in u if i in piv), default=None)
                if v is None:
                    j = min((i for i, x in u.items() if x % p), default=None)
                    if j is None:
                        B.append(u)
                    else:
                        t = pow(u[j], -1, m)
                        order[j] = len(piv)
                        piv[j] = {i:x*t % m for i,x in u.items()}
                    break
                j = v[1]
                t = u[j]
                for i, y in piv[j].items():
                    r = (u.get(i,0)-t*y) % m
                    if r:
                        u[i] = r
                    else:
                        u.pop(i, None)
        d -= len(piv)
        out.append(d)
        A = []
        for u in B:
            for j, row in piv.items():
                if j in u:
                    t = u[j]
                    for i, y in row.items():
                        u[i] = (u.get(i,0)-t*y) % m
            assert not any(x%p for x in u.values())
            A.append({i:x//p for i,x in u.items() if x})
    return out


if __name__ == "__main__":
    assert __debug__
    for line in Path(__file__).with_name("harmonic.txt").read_text().splitlines()[1:]:
        n, _, _, rational, _, values = line.split(maxsplit=5)
        for p,h in [(2,4), (3,3), (5,1)]:
            answer = layers(int(n),p,h)
            expected = [int(rational)+sum(m for a,m in literal_eval(values) if not a%p**i)
                        for i in range(1, h+1)]
            assert answer == expected, (p,n,answer,expected)
        print("Replayed", n, flush=True)
