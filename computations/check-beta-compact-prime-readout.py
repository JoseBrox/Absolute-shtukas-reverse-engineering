#!/usr/bin/env python3
"""Directed-integer compact chi4 prime-power readout, using the radius-12 guard."""
from bisect import bisect_right
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from pathlib import Path
from runpy import run_path

# Reuse the exact arithmetic, not the zero count, from the independently run guard.
_guard = run_path(str(Path(__file__).with_name("check-beta-radius12-guard.py")))
S, PI, IZ, CZ, IO = (_guard[k] for k in ("S","PI","IZ","CZ","IO"))
rat, add, neg, mul, scale, center, rad, abs_bound, cadd, cmul = (
    _guard[k] for k in ("rat","add","neg","mul","scale","center","rad","abs_bound","cadd","cmul"))

TUNE = Q(6021,1000)
R1,R2 = Q(81,64),Q(289,256)


def sq(a):
    n = abs_bound(a)
    m = 0 if a[0]<=0<=a[1] else min(abs(a[0]),abs(a[1]))
    return m*m//S, -((-n*n)//S)


def sqrt(a):
    assert a[0]>=0
    r = isqrt(a[1]*S)
    return isqrt(a[0]*S), r + (r*r<a[1]*S)


def recip(a):
    return _guard["recip_pos"](a)


def cscale(a,b):
    return mul(a[0],b),mul(a[1],b)


def crat(a,k):
    return scale(a[0],k),scale(a[1],k)


def negc(a):
    return neg(a[0]),neg(a[1])


def norm(a):
    return sqrt(add(sq(a[0]),sq(a[1])))


LOG_TAIL = rat(Q(3,3**57*57))[1]
TRIG_TAIL = rat(Q(4**50,factorial(50)))[1]


def log_unit(u):
    assert 1 <= u <= 2
    z = rat((u-1)/(u+1))
    z2 = sq(z)
    step = z
    out = IZ
    for k in range(28):
        out = add(out,scale(step,Q(2,2*k+1)))
        step = mul(step,z2)
    return add(out,(0,LOG_TAIL))


LOG2 = log_unit(Q(2))
LOG3 = add(LOG2,log_unit(Q(3,2)))
H1,H2 = log_unit(R1),log_unit(R2)
MASS = scale(add(LOG2,LOG3),21)


def log_integer(p):
    k = p.bit_length()-1
    return add(scale(LOG2,k),log_unit(Q(p,2**k)))


def cis(a):
    # Subtract an exact integer multiple of 2 pi before evaluating the midpoint.
    k = (center(a)+center(PI))//(2*center(PI))
    b = add(a,scale(PI,-2*k))
    mid = center(b)
    assert abs(mid) <= 4*S
    radius = rad(b)+TRIG_TAIL
    x = (mid,mid)
    x2 = sq(x)
    t = c = si = IO
    for j in range(1,25):
        t = scale(mul(t,x2),-Q(1,(2*j-1)*(2*j)))
        c = add(c,t)
        si = add(si,scale(t,Q(1,2*j+1)))
    return add(c,(-radius,radius)),add(mul(x,si),(-radius,radius))


def scale_inv(z,n):
    return scale(z,Q(1,n))


def band_modulus(y_range,b=Q(-1,2)):
    """Rigorous |J(-1/2+i y)| with arithmetic R=96."""
    y = (rat(y_range[0])[0],rat(y_range[1])[1])
    if b == Q(-1,2):
        x2,x3 = recip(sqrt(rat(2))),recip(sqrt(rat(3)))
    else:
        x2,x3 = (_guard["exp"](scale(l,b)) for l in (LOG2,LOG3))
    e2 = cscale(cis(mul(y,LOG2)),x2)
    e3 = cscale(cis(mul(y,LOG3)),x3)
    whole = mul(rat(24),recip(MASS))
    num = norm(cadd(cadd(e2,e3),(rat(-2),IZ)))
    whole = mul(whole,mul(num,recip(sqrt(add(rat(b*b),sq(y))))))
    for a in (1,2,3,-1,-1):
        num = norm(cadd(e2,(rat(-Q(2)**a),IZ)))
        whole = mul(whole,mul(num,recip(sqrt(add(rat((b-a)**2),sq(y))))))
    return whole


def analytic_budgets():
    # Remote tail: weighted spectral amplitude bound, before the Hecke mass
    # and prefilter growth 8*(9/8)^4*(17/16)^4.
    assert Q(3000)*(4+45**2)/45**6*(1+Q(1,250))**4*(1+Q(1,1000))**4 < Q(1,1250)
    assert H1[1]<rat(Q(6,25))[0] and H2[1]<rat(Q(31,250))[0]
    # sinh(H_i/4)^2 is bounded by these constants (using e^x Taylor arithmetic).
    exp = _guard["exp"]
    s1 = scale(add(exp(scale(H1,Q(1,4))),neg(exp(scale(H1,-Q(1,4))))),Q(1,2))
    s2 = scale(add(exp(scale(H2,Q(1,4))),neg(exp(scale(H2,-Q(1,4))))),Q(1,2))
    assert sq(s1)[1]<rat(Q(1,250))[0] and sq(s2)[1]<rat(Q(1,1000))[0]
    for k in range(1200,4500):
        a,b = Q(k,100),Q(k+1,100)
        y = (rat(a)[0],rat(b)[1])
        c1,s = cis(scale(mul(y,H1),Q(1,2)))
        c2,s = cis(scale(mul(y,H2),Q(1,2)))
        f1 = Q(sq(c1)[1],S)+Q(1,250)
        f2 = Q(sq(c2)[1],S)+Q(1,1000)
        assert Q(3000)*(4+a*a)/a**6*(f1*f2)**4 < Q(1,1250)
    assert 8*Q(9,8)**4*Q(17,16)**4 < 17
    # Seven lines in the guard, excluding the target; bound each across the
    # full independently certified bracket; average multiplier is at most 1.
    positive = [(Q(6020,1000),Q(6022,1000)),(Q(102,10),Q(103,10)),
                (Q(129,10),Q(130,10)),(Q(163,10),Q(164,10))]
    locations = positive[1:]+[(-b,-a) for a,b in positive]
    near = Q(0)
    for a,b in locations:
        width = (b-a)/40
        hi = max(band_modulus((a+j*width-TUNE,a+(j+1)*width-TUNE))[1] for j in range(40))
        near += Q(hi,S)
    assert near < Q(1,25)
    j0=band_modulus((Q(0),Q(0)))
    assert rat(Q(37,100))[1]<j0[0] and j0[1]<rat(Q(19,50))[0]
    assert add(LOG2,LOG3)[0]>rat(Q(7,4))[1]
    assert Q(4)*(3)*Q(10,3)*Q(27,7)*3*3/Q(7,4)<800
    jleft=band_modulus((Q(0),Q(0)),Q(-7,4))
    assert jleft[1]<rat(Q(1,20))[0]
    # Full phase is at most .013 radians on the support. Real target multiplier:
    assert Q(37,100)*(1-Q(13,1000)**2/2) > Q(9,25)
    # Bound known line leakage + unsuppressed remote zero budget + contour.
    # u0=log 64, so exp(-5*u0/4)<1/180, division by pi costs <1/3.
    assert 64**5>180**4  # 64^(5/4)>180
    contour = (Q(25,2)+Q(800)*Q(252,5)/(5*5**5))/(3*180)
    remote = 17*4*Q(1,1250)*Q(800,3000)
    total = Q(1,25)+remote+contour
    assert total < Q(9,100)
    return total


def prime_sieve(n):
    good = bytearray(b"\1")*(n+1)
    good[:2]=b"\0\0"
    for k in range(2,isqrt(n)+1):
        if good[k]:
            good[k*k::k]=b"\0"*((n-k*k)//k+1)
    return [k for k in range(3,n+1) if good[k]]


def prefix_powers(N):
    entries = []
    for p in prime_sieve(N):
        a = 1 if p%4==1 else -1
        lp = log_integer(p)
        n = p
        j = 1
        while n<=N:
            ln = scale(lp,j)
            c = cscale(cis(scale(ln,-TUNE)),scale(lp,a**j))
            entries.append((n,ln,c))
            j+=1
            n*=p
    entries.sort()
    keys, pref = [], [[CZ] for k in range(6)]
    for n,ln,c in entries:
        keys.append(n)
        items = [c,cscale(c,ln)]+[crat(c,Q(1,n**k)) for k in range(1,5)]
        for i,v in enumerate(items):
            pref[i].append(cadd(pref[i][-1],v))
    return keys,pref


def interval_values(prefix,start,stop):
    return [cadd(p[stop],negc(p[start])) for p in prefix]


def moment(t,lt,keys,pref,start,stop):
    mid = max(start,min(stop,bisect_right(keys,t)))
    P = interval_values(pref,start,mid)
    Qs = interval_values(pref,mid,stop)
    left = crat(cadd(cscale(P[0],add(rat(Q(25,12)),lt)),negc(P[1])),1/t)
    for i,k in enumerate((4,-3*t,Q(4,3)*t*t,-Q(1,4)*t**3),2):
        left = cadd(left,crat(Qs[i],k))
    return left


def arithmetic_output():
    N = int(96*64*R1**8*R2**8)
    keys,pref = prefix_powers(N)
    output = CZ
    b = [-16,78,-Q(247,2),Q(281,4),-15,1]
    for a in range(9):
        for c in range(9):
            T = 64*R1**a*R2**c
            logT = add(scale(LOG2,6), add(scale(H1,a),scale(H2,c)))
            start,stop = bisect_right(keys,T),bisect_right(keys,96*T)
            value = CZ
            for i,bi in enumerate(b):
                s = 2**i*T
                ls = add(logT,scale(LOG2,i))
                part = cadd(moment(2*s,add(ls,LOG2),keys,pref,start,stop),
                            moment(3*s,add(ls,LOG3),keys,pref,start,stop))
                part = cadd(part,crat(moment(s,ls,keys,pref,start,stop),-2))
                value = cadd(value,crat(part,bi))
            rootT = 8*Q(9,8)**a*Q(17,16)**c
            scale_factor = rootT*Q(comb(8,a)*comb(8,c),2**16)
            output = cadd(output,crat(value,scale_factor))
    return cscale(output,recip(MASS)),N,len(keys)


if __name__=="__main__":
    total_err = analytic_budgets()
    out,N,npowers = arithmetic_output()
    lo,hi = out[0]
    assert rat(-Q(77,200))[1]<lo<=hi<rat(-Q(9,25))[0], out
    # Can neither be order 0 nor order >=2 under the analytic certificate.
    assert Q(9,25)>total_err and Q(77,200)<2*Q(9,25)-total_err
    print(f"PASS: {npowers} prime powers through {N}; "
          f"Re compact readout in ({Q(lo,S)}, {Q(hi,S)}); "
          f"analytic error < {total_err}; unique order 1.")
