"""An independent integer certificate for the adjacent quarter/mixed comparison.

Proposed by @artuskg (AI-assisted research)
CPython 3.12, standard library only. Run with assertions enabled.
No input files, network calls, floating point, or randomness.
"""
from fractions import Fraction as Fr
from math import isqrt

if not __debug__:
    raise RuntimeError("Run without -O")

# Interval endpoints for densities and probabilities are multiples of 1/S.
S = 10**27
H = 10_000                      # normal grid and x grid denominator
D = 1_000                       # u grid denominator
step = H // D
assert step * D == H and H % 10000 == 0 and D % 2 == 0


def up(n, d):
    assert d > 0
    return -((-n) // d)


def down_fraction(x, scale):
    return (x.numerator * scale) // x.denominator


def logs(b):
    # log((b+1)/(b-1)) by the atanh series, with geometric tail
    n = 100
    low = sum(Fr(2, (2*j+1)*b**(2*j+1)) for j in range(n))
    return low, low + Fr(2, (2*n+1)*b**(2*n+1)) / (1-Fr(1, b*b))


def atan(b):
    n = 56
    low = sum(Fr((-1)**j, (2*j+1)*b**(2*j+1)) for j in range(n))
    return low, low + Fr(1, (2*n+1)*b**(2*n+1))


l3, h3 = logs(2)
l2, h2 = logs(3)
rl = isqrt(down_fraction(1-3*h3/(8*l2), S*S))
rh = rl+1
tl = isqrt(down_fraction(3*l3/(8*h2), S*S))
th = tl+1
assert Fr(rh*rh, S*S) > 1-3*l3/(8*h2)
assert Fr(th*th, S*S) > 3*h3/(8*l2)
assert 636*S < 1000*rl < 1000*rh < 638*S
assert 770*S < 1000*tl < 1000*th < 772*S
assert 823*th < 1000*rl and 1000*rh < 829*tl
assert 106*th*th < 100*rl*S and 100*rh*S < 108*tl*tl


def normal_grid():
    # Machin's formula, then a two-term recurrence for the density.
    A = 10**58
    al, ah = atan(5)
    bl, bh = atan(239)
    pl, ph = 16*al-4*bh, 16*ah-4*bl
    assert Fr(314159, 100000) < pl < ph < Fr(314160, 100000)
    dl = isqrt(down_fraction(1/(2*ph), A*A))
    dh = dl+1
    assert Fr(dh*dh, A*A) > 1/(2*pl)
    # exp(-1/(2 H^2)) and exp(-1/H^2) by alternating Taylor.
    def ratio(b):
        f = Fr(1)
        p = f
        for j in range(1, 10):
            p = -p/(j*b)
            f += p
        return down_fraction(f, A), -down_fraction(-(f-p/(10*b)), A)

    il, ih = ratio(2*H*H)
    sl, sh = ratio(H*H)
    n = 20*H
    left, right = [dl], [dh]
    for _ in range(n):
        dl, dh = dl*il//A, up(dh*ih, A)
        il, ih = il*sl//A, up(ih*sh, A)
        left.append(dl)
        right.append(dh)

    # Inside each cell, use 1-r <= exp(-r) <= 1-r+r^2/2
    # with r=(j/H)u+u^2/2 and 0<=u<=1/H. Integrate the
    # linear term exactly and use r <= (j+1)u/H.
    lt, ht = 0, up(right[-1], 20)
    a, b = [0]*(n+1), [0]*(n+1)
    b[-1] = up(ht*S, A)
    for j in reversed(range(n)):
        p = 6*H**2-3*j-1
        lt += left[j]*p//(6*H**3)
        ht += up(right[j]*(p*H**2+(j+1)**2), 6*H**5)
        a[j], b[j] = lt*S//A, up(ht*S, A)
    assert a[0] <= S//2 <= b[0]
    a[0] = b[0] = S//2
    return [z*S//A for z in left], [up(z*S, A) for z in right], a, b


pl, ph, tail_lo, tail_hi = normal_grid()


def tails(j):
    if j >= 0:
        return tail_lo[j], tail_hi[j]
    return S-tail_hi[-j], S-tail_lo[-j]


def shifted_tails(j):
    # Tail(j / (H tau)), j may be signed.
    if j < 0:
        a, b = shifted_tails(-j)
        return S-b, S-a
    return tail_lo[up(j*S, tl)], tail_hi[j*S//th]


# Values of phi_tau(j/H), rounded out. The largest shift is <13.
nl = [pl[up(j*S, tl)]*S//th for j in range(13*H+1)]
nh = [up(ph[j*S//th]*S, tl) for j in range(13*H+1)]


def beta(z):
    # Bounds on the Gaussian survival function at (rho/tau)*(z/H).
    if z >= 0:
        return tails(up(z*rh, tl))[0], tails(z*rl//th)[1]
    return tails(up(z*rl, th))[0], tails(z*rh//tl)[1]


def template(j):
    a, b = step*j, step*(j+1)
    z, y = max(abs(a), abs(b)), min(abs(a), abs(b))
    low = min(1112*nl[z]//1000, 16*beta(b)[0]*pl[z]//(5*S))
    high = min(up(1114*nh[y], 1000), up(16*beta(a)[1]*ph[y], 5*S))
    return low, high


# At a nonintegral switch use the separate bounds on both branches.
Glo, Ghi = map(list, zip(*(template(j) for j in range(-5*D, 5*D))))


def sums(v):
    out = [0]*(len(v)+1)
    for j in reversed(range(len(v))):
        out[j] = out[j+1]+v[j]
    return out


Klo, Khi = sums(Glo), sums(Ghi)
assert Klo[0] <= S*D <= Khi[0]
X = (list(range(10, 100)) + list(range(100, 1000, 5))
     + list(range(1000, 10_000, 10)) + list(range(10_000, 60_000, 20))
     + list(range(60_000, 110_001, 50)))
X = [j*(H//10_000) for j in X]
assert (X[0], X[-1]) == (H//1000, 11*H)

# Lower and upper G sums are in S*D units. The clipping point of the
# actual mixed column need not be on this grid. For any real z,
# d <= N(-5,z)+r K(z,5), with equality at the clipping point.
def column(a, b):
    qa, qb = 2*tail_hi[a], 2*tail_lo[b]
    A, B = a*rl//S, up(b*rh, S)
    low, high = [], []
    for j in range(-5*H, 5*H, step):
        left, right = j-B, j+step-A
        low.append(nl[max(abs(left), abs(right))])
        high.append(nh[max(0, left, -right)])
    mass = 999996*qb//10**6
    r0, r1 = mass, 0
    cap = up(451*qa, 100)
    p, q = 0, 0
    for i in range(10*D):
        if qa*D <= p:
            break
        if mass*D > q:
            r0 = max(r0, (mass*D-q)*S//Khi[i])
        if Klo[i+1] == 0:
            r1 = cap
        else:
            r1 = max(r1, up((qa*D-p)*S, Klo[i+1]))
        p += low[i]
        q += high[i]
    r1 = min(r1, cap)
    assert 0 <= r0 <= r1 <= cap
    # On x>=.04 the whole high Gaussian term is available before
    # subtracting the mixed allocation. Else use only nonnegativity.
    cost = up(856*qa*tails(5*H*rl//th)[1]*tail_hi[5*H], 100*S*S)
    stop = shifted_tails(5*H-B)[1]
    # For a LOWER bound take the smaller translation at a.
    start = max(0, shifted_tails(5*H-A)[0]-cost) if a >= H//25 else 0
    return low, high, r0, r1, start, stop


def check():
    # Suffix minima in the x direction. One extra entry treats t<=-1/2.
    first = -D//2
    size = 5*D-first
    f = [99*S//100]*(size+1)
    h = [2*S]*(size+1)              # in units of 100*S
    acc = [0]*(size+1)              # in units of 100*S^3
    assert shifted_tails(5*H-11*rl*H//S)[0]-2*tail_hi[11*H] > 99*S//100
    for b, a in zip(reversed(X[1:]), reversed(X[:-1])):
        lo, hi, r0, r1, L, U = column(a, b)
        qa0, qa1 = S-2*tail_hi[a], S-2*tail_lo[a]
        qb0, qb1 = S-2*tail_hi[b], S-2*tail_lo[b]
        ml, mh = max(0, qb0**2-qa1**2), qb1**2-qa0**2
        assert 0 < qa0 <= qb1 and 0 < mh
        L *= D
        U *= D
        for i in range(size-1, -2, -1):
            j = i+5*D+first
            if i >= 0:
                U += max(0, hi[j] - (r0*Glo[j])//S)
                g1 = min(S, up(U*S, D*qa0))
            else:
                g1 = S
            g0 = L*S//(D*qb1)
            assert 0 <= g0 <= g1
            f[i] = min(f[i], g0)
            h[i] = min(h[i], 100*f[i]-97*g1)
            acc[i] += h[i]*(ml if h[i] >= 0 else mh)
            if i >= 0:
                L += max(0, lo[j]-up(r1*Ghi[j], S))

    for i in range(-1, size):
        j = (first+i)*step-up(X[0]*rh, S)
        p = shifted_tails(j)[1] if i >= 0 else S
        q0 = S-2*tail_lo[X[0]]
        acc[i] += min(0, h[i])*q0*q0 - 97*S*min(q0*q0, 2*p*q0)
        assert acc[i] > 0, (first+i, acc[i])

    unit = 100*S**3
    print("x intervals", len(X)-1, "t intervals", size, "plus the low half-line")
    print("low margin in 1e-12 units, rounded down", acc[-1]*10**12//unit)
    for a, b in [(first, 0), (0, D), (D, 2*D), (2*D, 3*D),
                 (3*D, 4*D), (4*D, 5*D)]:
        i = min(range(a-first, b-first), key=acc.__getitem__)
        print("t indices", a, b, "minimum at", first+i,
              "margin in 1e-12 units, rounded down", acc[i]*10**12//unit)



def scalar_checks():
    # Directed cross-checks for the constants used outside the profile grid.
    def T(x):
        return Fr(tail_lo[up(x.numerator*H, x.denominator)], S)

    def U(x):
        return Fr(tail_hi[int(x*H)], S)

    def density(x):
        return Fr(pl[up(x.numerator*H, x.denominator)], S)

    def exp_bound(x):
        # 0 <= x <= 50. Enclose exp(x) by positive terms and a
        # geometric majorant for the rest.
        assert 0 <= x <= 50
        y = p = Fr(1)
        for n in range(1, 160):
            p = p*x/n
            y += p
        assert x < 160
        return y, y + p*x/(160-x)

    def el(s):
        return exp_bound(Fr(s))[0]

    def eu(s):
        return exp_bound(Fr(s))[1]

    # Every symbol below is an exact fraction or integer.
    a, R = Fr('.4'), Fr('3.42')
    assert 2*T(a)**2 > Fr('.237')
    assert Fr('1.195')*Fr('.8365') < 1
    assert Fr('.195')*Fr('.237') > Fr('.06')*Fr('.763')
    assert Fr('1.018')*(Fr('.829')*R+Fr('.356')) < Fr('.8')*el('1.45008')
    assert 1/(Fr('.823')*R) < Fr('.356')
    total = sum(T(Fr('.829')*(R+Fr(i, 10)))*density(R+Fr(i, 10))
                for i in range(1, 16))/10
    assert Fr(4, 3)*total > Fr('4e-7')
    assert Fr('.32')*U(6) < Fr('4e-10')
    assert Fr('1.06')*Fr('.97')-1 == Fr('.0282')
    assert Fr('.0282')*Fr('.97')*Fr('4e-7') > 20*Fr('4e-10')

    # The left band and the half-normal endpoint.
    assert Fr('.03')*el('7.875') > 24
    assert eu('.94') < 3 and Fr('1.08')*2/6 <= Fr('.36')
    assert 1/(2*Fr('.770')**2)+Fr('.8')/(2*6*Fr('.770'))+1/(8*36*Fr('.770')**2) < Fr('.94')
    assert el('40') > 10**16
    assert (1-2*Fr('.636')/3)/Fr('.770') < Fr('.75')
    assert Fr('1.13')*Fr('3.142') < Fr('3.6')
    assert 1+Fr('3.6')*(2+Fr('.64')*6) < 24
    assert 24*U(6) < Fr('2.4e-8')
    assert Fr('1.12')**2 * Fr('3.142') < 4 < Fr('1.13')**2 * Fr('3.141')
    assert Fr('1.06')*Fr('3.42') > 3
    assert Fr('1.06')*Fr('.5')*(6-Fr('.638')/4) > Fr('3.09')
    assert Fr(2, 3)*el('3.09') > 14
    assert 2*T(Fr('1.556')) > Fr('.119')
    assert (1-2*U(Fr('.384')))/2 > Fr('.14')
    assert 2*U(1) < Fr('.318') and 2*U(Fr('1.4142')) < Fr('.158')
    assert 1-2*U(Fr('.5656')) > Fr('.42')
    assert eu('.36') < Fr('1.44')
    assert Fr('1.441')/(1-Fr('.8')/36) < Fr('1.5')
    assert Fr('1.13')*2/36 < Fr('.14')*Fr(2, 3)
    assert 14*Fr('.119') > Fr('1.5')

    # Bounds for S conditional on T and its very small-x contribution.
    assert 1-2*U(Fr('.1')) > Fr('.079') and density(1) > Fr('.24')
    assert Fr('1.13')/(4*Fr('.079')*Fr('.24')) < 15
    assert U(Fr('.823')) < Fr('.207')
    assert U(Fr('1.646')) < Fr('.051')
    assert T(Fr('2.6')) > Fr('.004') and T(Fr('6.5')) > Fr('1e-11')
    assert Fr('.079')/Fr('.004') < el('3')
    assert Fr('.079')/Fr('1e-11') < el('23')
    assert el('1.125')*Fr('.325') > 1
    assert Fr('1.13')/Fr('.79') < Fr('1.44')
    assert Fr('1.44')*4 < 5*Fr('1.5')
    assert Fr('1.44')*24*Fr('.325') < 5*Fr('3.3')
    assert 4*(1-3*Fr('.207')) > Fr('1.5')
    assert 4*(1-3*Fr('.051')) > Fr('3.3')

    # Quantile correction in the deep lower tail.
    assert 1-2*U(2) > Fr('.95')
    assert Fr('2.11')*eu('12.228') < 450000
    assert Fr('.002')*Fr('.42')*Fr('.848')*Fr('.9995') > Fr('.0007')
    assert Fr('.0007')-450000*Fr('4e-10') > Fr('.0005')
    assert Fr('.0007')*Fr('.4')-Fr('2.4e-8') > Fr('.0005')*Fr('.4')
    assert 4/el('23.77') < Fr('2e-10')
    assert Fr('1.12')*Fr('.95')/eu('26.01') > Fr('5e-12')
    assert Fr('.35')*T(Fr('2.364')) > Fr('.003')
    assert Fr('.0005')*Fr('.003')*Fr('.1')*Fr('5e-12') > Fr('4e-10')*Fr('2e-10')
    assert 1-2*Fr('2.4e-8')-Fr('.002')*Fr('.158') > Fr('.9996')
    assert 2*T(1)**2 > Fr('2e-8')/Fr('.848')
    assert Fr('1.06')*Fr('.4')*R == Fr('1.45008')
    assert Fr('1.018')**2 * (Fr('3.2')*Fr('.77'))**2 > 2*Fr('3.142')
    assert 1-2*U(6) > Fr('.99')
    assert Fr('.9996')*Fr('.994') > Fr('.993')
    assert Fr('.9996')*Fr('.45') > Fr('.42')
    assert Fr('.9996')*Fr('.045') > Fr('.000021')
    assert Fr('.9996')*Fr('.00000125') > Fr('.00000102')
    assert Fr('.99')*Fr('.999996') > Fr('.8')
    assert Fr('.35')*Fr('1.06') > Fr('.30')
    assert Fr('.002')*(Fr('.848')-Fr('.158')) > Fr('2e-8')
    assert 2*U(Fr('6.4')) < Fr('4e-10')
    print("scalar checks passed")

def counterexample():
    # Four equal score intervals. Rows of P are conditional T laws given S.
    P = [[99, 1, 0, 0], [1, 98, 1, 0], [0, 1, 98, 1], [0, 0, 1, 99]]
    g = [0, 1, 0, 1]
    m = [0, 90, 55, 55]
    for r in P:
        assert sum(r) == 100
    assert list(map(sum, zip(*P))) == [100]*4
    for i in range(4):
        for j in range(i+1, 4):
            for k in range(4):
                for l in range(k+1, 4):
                    assert P[i][k]*P[j][l] >= P[i][l]*P[j][k]
    for v in (g, m):
        assert all(4*sum(v[i:]) >= (4-i)*sum(v) for i in range(5))

    def mean(fun):
        return sum(Fr(P[i][j], 400)*fun(i, j) for i in range(4) for j in range(4))

    def event(i, j):
        return int(i >= 2 and j >= 2)

    a = mean(event)
    selected = mean(lambda i, j: event(i, j)*Fr(m[j], 100))
    aux = mean(lambda i, j: event(i, j)*g[i]*Fr(m[j], 100))
    lit = a*mean(lambda i, j: g[i]*Fr(m[j], 100))
    assert a == Fr(199, 400) and 2*selected == Fr('1.1')*a
    assert aux-lit == -Fr(1057, 25600)
    print("control gap", aux-lit)


if __name__ == "__main__":
    scalar_checks()
    counterexample()
    check()
