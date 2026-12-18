#!/usr/bin/env python3
"""Exact Q(i) first-zero radius-12 guard: no imported zeros or numerical libraries."""
from fractions import Fraction as Q
from math import factorial

S = 10**56
IZ = (0, 0)
IO = (S, S)
CZ = (IZ, IZ)
EPS = Q(1, 10**11)
T = Q(145, 8)
PANELS = 128
POINTS = 16
DEG_HALF = 95
JETS = 11
ZSCALE = 25


def iv(lo, hi, d=1):
    return lo//d, -((-hi)//d)


def rat(x):
    x = Q(x)
    return iv(x.numerator*S, x.numerator*S, x.denominator)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def neg(a):
    return -a[1], -a[0]


def mul(a, b):
    if b[0] == b[1]:
        r = (a[0]*b[0], a[1]*b[0])
    else:
        r = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return iv(min(r), max(r), S)


def scale(a, k):
    k = Q(k)
    if k < 0:
        return scale(neg(a), -k)
    return iv(k.numerator*a[0], k.numerator*a[1], k.denominator)


def sq_pos(a):
    assert a[0] >= 0
    return iv(a[0]**2, a[1]**2, S)


def recip_pos(a):
    assert a[0] > 0
    return S*S//a[1], -((-S*S)//a[0])


def center(a):
    return (a[0]+a[1])//2


def rad(a):
    return max(a[1]-center(a), center(a)-a[0])


def abs_bound(a):
    return max(abs(a[0]),abs(a[1]))


def atan(k):
    n = 48
    low = sum((Q((-1)**j, (2*j+1)*k**(2*j+1)) for j in range(n)), Q())
    return rat(low)[0], rat(low+Q(1, (2*n+1)*k**(2*n+1)))[1]


PI = add(scale(atan(5), 16), scale(atan(239), -4))
QP = scale(PI, Q(1,4))
EXP_TAIL = rat(Q(2, 8**23*factorial(23)))[1]


def exp_pos(a):
    assert 0 <= a <= 128*S
    a = iv(a,a,1024)
    t = p = IO
    for k in range(1, 23):
        t = iv(*mul(t,a),k)
        p = add(p,t)
    p = add(p, (0,EXP_TAIL))
    for _ in range(10):
        p = sq_pos(p)
    return p


def exp_point(a):
    if a >= 0:
        return exp_pos(a)
    if a <= -80*S:
        return 0, rat(Q(1,10**33))[1]
    return recip_pos(exp_pos(-a))


def exp(a):
    return exp_point(a[0])[0], exp_point(a[1])[1]


def theta_W(x):
    y = mul(QP,exp(rat(2*x)))
    base = IZ
    for n in (1,3,5,7):
        base = add(base, scale(exp(scale(y,-n*n)), n if n % 4 == 1 else -n))
    err = scale(exp(scale(y,-81)),9)[1]
    return mul(exp(rat(3*x/2)), add(base,(0,err)))


def nc_weights():
    """Lagrange basis quadrature on [0,1], exact over Q."""
    xs = [Q(j,POINTS-1) for j in range(POINTS)]
    ws = []
    for i,x in enumerate(xs):
        coeff = [Q(1)]
        for j,y in enumerate(xs):
            if j == i:
                continue
            denom = x-y
            out = [Q(0)]*(len(coeff)+1)
            for k,c in enumerate(coeff):
                out[k] -= y*c/denom
                out[k+1] += c/denom
            coeff = out
        ws.append(sum((c/(k+1) for k,c in enumerate(coeff)),Q(0)))
    for k in range(POINTS):
        assert sum((w*x**k for w,x in zip(ws,xs)),Q(0)) == Q(1,k+1)
    return xs,ws


def make_polynomial():
    """P(z)=sum c_j (z/25)^(2j), exact stored c_j/S."""
    xs,ws = nc_weights()
    h = Q(2,PANELS)
    cap = sum(map(abs,ws))
    r = 2*h
    B = 4*3**13
    quad_err = 2*(1+cap)*B*r**POINTS/(1-r)
    tail_err = Q(3**6,72)*Q(3,8)**37
    cosh_err = 2*cap*108*Q(2*42**192,factorial(192))
    assert Q(8,3) < sum(Q(1,factorial(j)) for j in range(5))
    assert Q(3,8)**80 < Q(1,10**33)
    assert rat(3)[1] < PI[0] and exp_pos(S)[1] < 3*S
    series = [IZ]*(DEG_HALF+1)
    W_err = Q(0)
    for panel in range(PANELS):
        for v,w in zip(xs,ws):
            x = h*(panel+v)
            W = theta_W(x)
            mid = center(W)
            W_err += h*abs(w)*27*Q(rad(W),S)
            summand = scale((mid,mid),h*w)
            x_squared = rat((ZSCALE*x)**2)
            for j in range(DEG_HALF+1):
                series[j] = add(series[j], summand)
                summand = iv(*mul(summand,x_squared),(2*j+1)*(2*j+2))
    coeff_err = Q(sum(map(rad,series)),S)
    total = quad_err + tail_err + cosh_err + W_err + coeff_err
    assert total < EPS, (quad_err,tail_err,cosh_err,W_err,coeff_err)
    print(f"uniform approximation bound < {EPS}; quadrature weight l1 < {int(cap)+1}", flush=True)
    return [center(c) for c in series]


def cadd(a,b):
    return add(a[0],b[0]), add(a[1],b[1])


def cmul(a,b):
    return add(mul(a[0],b[0]), neg(mul(a[1],b[1]))), add(mul(a[0],b[1]),mul(a[1],b[0]))


def eval_jet(p,x,y,jets):
    """Taylor coefficients in z/25 (jth derivative divided by j!)."""
    xy = rat(x/ZSCALE),rat(y/ZSCALE)
    js = [CZ]*(jets+1)
    for k in range(2*DEG_HALF,-1,-1):
        for j in range(min(2*DEG_HALF-k,jets),0,-1):
            js[j] = cadd(cmul(js[j],xy),js[j-1])
        a = p[k//2] if k % 2 == 0 else 0
        js[0] = cadd(cmul(js[0],xy), ((a,a),IZ))
    return js


def winding(vertices):
    """Exact crossings of a rational rotated positive ray."""
    for twist in range(1,len(vertices)+2):
        vs = [(twist*a+b, twist*b-a) for a,b in vertices]
        if all(y != 0 for x,y in vs):
            break
    else:
        raise AssertionError("no transverse rational ray")
    answer = 0
    for (a,b),(c,d) in zip(vs,vs[1:]+vs[:1]):
        if (b>0)==(d>0):
            continue
        k = a*d-c*b
        assert k
        if (k>0)==(d>b):
            answer += 1 if d>b else -1
    return answer


def certify_contour(p):
    points = [(-Q(1,2),-T),(Q(1,2),-T),(Q(1,2),T),(-Q(1,2),T)]
    vertices = []
    minimum = None
    for (x,y),(xx,yy) in zip(points,points[1:]+points[:1]):
        length = abs(xx-x)+abs(yy-y)
        ux,uy = (xx-x)/length,(yy-y)/length
        u = Q(0)
        while u < length:
            js = eval_jet(p,x+ux*u,y+uy*u,JETS)
            q = tuple(map(center,js[0]))
            center_rad = Q(sum(map(rad,js[0])),S)
            lower = Q(max(map(abs,q)),S)
            coeffs = [Q(sum(map(abs_bound,j)),S) for j in js[1:]]
            h = min(Q(1,8),length-u)
            while True:
                jet_bound = sum((c*(h/ZSCALE)**j for j,c in enumerate(coeffs,1)),Q(0))
                cauchy_tail = 3*h**(JETS+1)/(1-h)
                # F and the exact chosen endpoint approximations are enclosed.
                budget = 2*EPS+2*center_rad+jet_bound+cauchy_tail
                if budget < lower/2:
                    break
                h /= 2
                assert h > Q(1,2**20), (x,y,u,budget,lower)
            vertices.append(q)
            gap = lower-budget
            minimum = gap if minimum is None else min(minimum,gap)
            u += h
    # Verify the next chosen vertex belongs to the same disk even if an interval
    # evaluation at that vertex used a different midpoint.
    for q,r in zip(vertices,vertices[1:]+vertices[:1]):
        assert sum(abs(a-b) for a,b in zip(q,r)) < max(map(abs,q))
    assert minimum > Q(1,10**9)
    count = winding(vertices)
    assert count == 8
    return count,len(vertices)


def bracket_sign(p,x):
    J = eval_jet(p,Q(0),x,0)[0]
    assert J[1][0] <= 0 <= J[1][1]
    lower,upper = J[0]
    if lower > rat(EPS)[1]:
        return 1
    assert upper < -rat(EPS)[1]
    return -1


if __name__ == "__main__":
    p = make_polynomial()
    brackets = [(Q(6020,1000),Q(6022,1000)),
                (Q(102,10),Q(103,10)),
                (Q(129,10),Q(130,10)),
                (Q(163,10),Q(164,10))]
    assert all(bracket_sign(p,a)*bracket_sign(p,b) == -1 for a,b in brackets)
    assert all(b<c for (_,b),(c,_) in zip(brackets,brackets[1:]))
    count,steps = certify_contour(p)
    tune = Q(6021,1000)
    assert abs(tune)+12 < T and (brackets[1][0]-tune) > 1
    print(f"PASS: {count} zeros by {steps} exact winding segments; "
          f"{len(brackets)} positive simple line brackets; radius-12 guard at {tune}")
