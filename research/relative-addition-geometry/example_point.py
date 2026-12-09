"""Exact specialization on 96+119=215, including rational division-polynomial valuations."""
from fractions import Fraction as F
from math import gcd, isqrt, prod


A_NUM, B_NUM, C_NUM = 96, 119, 215
LAMBDA = F(A_NUM, C_NUM)
ROOTS = (F(0), F(1), LAMBDA)
POLY_A = -(1 + LAMBDA)


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def val(f, p):
    f = F(f)
    if f == 0:
        raise ValueError('zero does not have finite valuation')
    ans = 0
    for n, sg in ((abs(f.numerator), 1), (f.denominator, -1)):
        while n % p == 0:
            n //= p
            ans += sg
    return ans


def mod(f, n):
    f = F(f)
    return f.numerator * pow(f.denominator, -1, n) % n


def curve_y2(x):
    return x * (x-1) * (x-LAMBDA)


def psi3(x):
    return 3*x**4 + 4*POLY_A*x**3 + 6*LAMBDA*x**2 - LAMBDA**2


def factor4(x):
    a, b = POLY_A, LAMBDA
    return 2*x**6 + 4*a*x**5 + 10*b*x**4 - 10*b**2*x**2 - 4*a*b**2*x - 2*b**3


def psi5(x):
    return 16*curve_y2(x)**2*factor4(x) - psi3(x)**3


def mul_x(x, m):
    if m == 1:
        return x
    if m == 2:
        return (3*x*x+2*POLY_A*x+LAMBDA)**2/(4*curve_y2(x))-POLY_A-2*x
    if m == 3:
        return x - 4*curve_y2(x)*factor4(x)/psi3(x)**2
    raise ValueError(m)


def add_torsion_x(x, e):
    return e + prod(e-r for r in ROOTS if r!=e)/(x-e)


def fp_add(P, Q, p):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    z, w = Q
    if x == z and (y+w)%p == 0:
        return None
    if P == Q:
        slope = (3*x*x+2*mod(POLY_A,p)*x+mod(LAMBDA,p))*pow(2*y,-1,p)%p
    else:
        slope = (w-y)*pow(z-x,-1,p)%p
    xx = (slope*slope-mod(POLY_A,p)-x-z)%p
    return xx, (slope*(x-xx)-y)%p


def find_witnesses():
    chosen = {}
    used = set()
    for p in range(7, 300):
        if not prime(p) or gcd(p, 30*A_NUM*B_NUM*C_NUM)>1 or p in used:
            continue
        for b in range(1, p):
            x = b*b%p
            ordinates = [y for y in range(1, p) if (y*y-mod(curve_y2(x),p))%p == 0]
            if not ordinates:
                continue
            P = (x, ordinates[0]); double = fp_add(P, P, p); triple = fp_add(double,P,p)
            if double is None or triple is None or triple[1] != 0:
                continue
            e = next(e for e in ROOTS if mod(e,p) == triple[0])
            if e in chosen:
                continue
            for u in range(p):
                b2 = b + p*u
                if psi3(F(b2*b2)) == 0:
                    continue
                diff = mul_x(F(b2*b2),3) - e
                if diff and val(diff,p)==2:
                    break
            else:
                raise ArithmeticError('no simple transverse lift')
            chosen[e] = p,b,P[0],P[1],b2
            used.add(p)
            break
        if len(chosen) == 3:
            break
    return chosen


def run():
    witnesses = find_witnesses()
    M = 8*A_NUM*B_NUM*C_NUM**2
    base = 1 + F(1,M)
    R = prod(witnesses[e][0]**2 for e in ROOTS)
    Q = 1 + 100*M*R
    j = 0
    for e in ROOTS:
        r,b,x,y,b2 = witnesses[e]; n = r*r; cof = R//n
        j += ((b2-mod(base,n))*Q % n)*cof*pow(cof,-1,n)
    j %= R
    B = base+F(j,Q)
    assert base<=B<base+F(1,100*M)
    print('M,R,Q,j', M,R,Q,j)
    print('B',B)
    print('label, prime, sqrt_x, x, y, sqrt_x_lift, valuations for roots 0,1,lambda')
    total = []
    for i,e in enumerate(ROOTS):
        r,b,x,y,b2 = witnesses[e]; assert mod(B,r*r)==b2
        assert fp_add(fp_add((x,y),(x,y),r),(x,y),r)==(mod(e,r),0)
        assert val(mul_x(B**2,3)-e,r)==2
        row=[]
        for f in ROOTS:
            theta_orders=[]
            for m in (1,2,3):
                xi=add_torsion_x(mul_x(B**2,m),f)
                theta_orders.append(-val(psi5(xi),r))
            # After using theta(-P)=theta(P), combine both signs of m.
            weights=(15*4**4,-6*8**4,12**4)
            row.append(sum(q*r0 for q,r0 in zip(weights,theta_orders)))
        assert row == [497664*int(i==j) for j in range(3)]
        total.append(row)
        print(e,r,b,x,y,b2,row)
    return total


if __name__ == '__main__':
    run()
