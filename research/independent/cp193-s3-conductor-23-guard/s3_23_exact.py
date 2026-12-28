#!/usr/bin/env python3
"""Exact data for the S3 channel of conductor 23 (integers only, standard library). Written with AI assistance.
a(n) : coefficients of q * prod (1 - q^n)(1 - q^(23 n)) = eta(z) eta(23 z).
Checks, for 1 <= n < N: (1) tau(n) = a(n) mod 23; (2) for primes p != 23, a(p) = (number of roots of x^3 - x - 1
mod p) - 1; (3) a(p) = 0, 2, -1 according to: p non-residue mod 23 / p = x^2 + xy + 6y^2 / p = 2x^2 + xy + 3y^2;
(4) multiplicativity and the Hecke relations of a degree-2 Euler factor 1 - a(p) T + chi(p) T^2, chi = (./23) as (-23/.).
Controls: three planted errors must be detected. Usage: s3_23_exact.py N  (exit code 0 only if all hold)."""
import sys, json, math
N = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
if not 101 <= N <= 20000:
    sys.exit('N must be in [101, 20000]: fixed mutation controls and cubic root counts are required')
def mul(a, b):
    r = [0]*N
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j >= N: break
                if y: r[i+j] += x*y
    return r
pent = [0]*N; k = 0
while True:
    hit = False
    for e in (k*(3*k-1)//2, k*(3*k+1)//2):
        if e < N: pent[e] = (-1)**k; hit = True
    if not hit: break
    k += 1
e3 = [0]*N; k = 0                       # prod (1-q^n)^3 = sum (-1)^k (2k+1) q^(k(k+1)/2)  (Jacobi)
while k*(k+1)//2 < N: e3[k*(k+1)//2] = (-1)**k*(2*k+1); k += 1
d = e3
for _ in range(3): d = mul(d, d)        # prod (1-q^n)^24
tau = [0] + d[:N-1]
p23 = [0]*N
for i, x in enumerate(pent):
    if x and 23*i < N: p23[23*i] = x
a = [0] + mul(pent, p23)[:N-1]
assert tau[1:8] == [1, -24, 252, -1472, 4830, -6048, -16744] and a[1:9] == [1, -1, -1, 0, 0, 1, 0, 1]
primes = [p for p in range(2, N) if all(p % q for q in range(2, math.isqrt(p)+1))]
QR = {x*x % 23 for x in range(1, 23)}
def chi(n): return 0 if n % 23 == 0 else (1 if n % 23 in QR else -1)
ymax = math.isqrt(8*N//23) + 2; xmax = math.isqrt(N) + ymax + 2   # 2x^2+xy+3y^2 = 2(x+y/4)^2 + 23y^2/8 (a first run used 4N/23: range error, kept in the log)
F1 = set(); F2 = set()
for y in range(-ymax, ymax+1):
    for x in range(-xmax, xmax+1):
        v = x*x + x*y + 6*y*y; w = 2*x*x + x*y + 3*y*y
        if 0 < v < N: F1.add(v)
        if 0 < w < N: F2.add(w)
def roots(p): return sum(1 for x in range(p) if (x*x*x - x - 1) % p == 0)
def run(a, tau, label):
    c1 = [n for n in range(1, N) if (tau[n] - a[n]) % 23]
    c2 = [p for p in primes if p != 23 and a[p] != roots(p) - 1]
    c3 = []
    for p in primes:
        if p == 23: continue
        exp = 0 if chi(p) == -1 else (2 if p in F1 else -1)
        if a[p] != exp or (exp == 2) != (p in F1) or (exp == -1) != (p in F2 and p not in F1): c3.append(p)
    c4 = []
    for p in primes:
        pk = p; prev2 = 1; prev1 = a[p]
        while pk*p < N:
            pk *= p; cur = a[p]*prev1 - chi(p)*prev2
            if a[pk] != cur: c4.append(pk)
            prev2, prev1 = prev1, cur
    for m in range(2, 200):
        for n in range(2, 200):
            if m*n < N and math.gcd(m, n) == 1 and a[m*n] != a[m]*a[n]: c4.append((m, n))
    return {"label": label, "tau_congruence_failures": len(c1), "cubic_root_count_failures": len(c2),
            "splitting_law_failures": len(c3), "hecke_failures": len(c4), "first": [c1[:3], c2[:3], c3[:3], c4[:3]]}
main = run(a, tau, "main")
counts = {v: sum(1 for p in primes if p != 23 and a[p] == v) for v in (2, 0, -1)}
m1 = list(a); m1[59] += 23; m2 = list(tau); m2[100] += 1; m3 = list(a); m3[2], m3[3] = 0, -1
ctl = [run(m1, tau, "mutant: a(59) + 23 (congruence blind, exact checks must see it)"),
       run(a, m2, "mutant: tau(100) + 1"), run(m3, tau, "mutant: a(2) = 0")]
ok_main = all(main[k] == 0 for k in ("tau_congruence_failures", "cubic_root_count_failures", "splitting_law_failures", "hecke_failures"))
ok_ctl = all(any(c[k] > 0 for k in ("tau_congruence_failures", "cubic_root_count_failures", "splitting_law_failures", "hecke_failures")) for c in ctl)
print(json.dumps({"N": N, "primes": len(primes), "a(23)": a[23], "counts_a(p)": counts, "a_1_to_30": a[1:31], "main": main, "controls": ctl,
                  "ok": ok_main and ok_ctl}, indent=1))
sys.exit(0 if ok_main and ok_ctl else 1)
