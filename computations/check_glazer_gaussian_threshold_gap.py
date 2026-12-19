"""Exact collision, Hermite congruence, and rational stage fixtures."""
from fractions import Fraction as Fr
from math import factorial, lcm

ONE, ZERO = (1, 0), (0, 0)


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def scale(n, a):
    return (n*a[0], n*a[1])


def conj(a):
    return (a[0], -a[1])


def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def norm(a):
    return a[0]**2+a[1]**2


def l1(a):
    return abs(a[0])+abs(a[1])


def power(a, n):
    z = ONE
    for _ in range(n):
        z = mul(z, a)
    return z


def acc(out, a, c):
    out[a] = add(out.get(a, ZERO), c)


def clean(out):
    return {a:c for a,c in out.items() if c != ZERO}


def group(A, Q, C, terms):
    d = max((sum(mu) for c,mu,nu in terms), default=0)
    out = {}
    for c, mu, nu in terms:
        f = ZERO
        for a,k,j in zip(A,mu,nu):
            c, f = mul(c,power(a,k)), add(f,scale(j,a))
        acc(out, f, scale(Q**(d-sum(mu)),c))
    return Q, C*Q**d, clean(out)


def compare(q, d, h, t, exponential):
    if exponential:
        Q = lcm(q,(2*t).denominator)
        a, b, k = (int(2*t*Q),0), 1, 1
    else:
        Q, a, b, k = q, ZERO, t.numerator**2, t.denominator**2
    out = {}
    for z,c in h.items():
        for w,e in h.items():
            acc(out, scale(Q//q,add(z,conj(w))), scale(k,mul(c,conj(e))))
    acc(out,a,(-d*d*b,0))
    return Q, d*d*k, clean(out)


def approx(a,q,m):
    r,w = ONE,ONE
    for j in range(1,m):
        w = mul(w,a)
        r = add(scale(q*j,r),w)
    den = q**(m-1)*factorial(m-1)
    return tuple(Fr(x,den) for x in r)


def tail(a,q,m):
    b = Fr(l1(a),q)
    assert b < m+1
    return b**m/factorial(m)/(1-b/(m+1))


def sign(Q,H,m=48):
    if not H:
        return 0
    z,e = ZERO,Fr(0)
    for a,c in H.items():
        z = add(z,mul(c,approx(a,Q,m)))
        e += l1(c)*tail(a,Q,m)
    assert z[1]==0 and abs(z[0])>e
    return (z[0]>0)-(z[0]<0)


def hermite_at(q, ell, nodes, j):
    center = nodes[j]
    poly = [ONE]
    for k,node in enumerate(nodes):
        for _ in range(ell-(k==0)):
            new = [ZERO]*(len(poly)+1)
            for i,c in enumerate(poly):
                new[i] = add(new[i],mul(c,add(center,scale(-1,node))))
                new[i+1] = add(new[i+1],scale(q,c))
            poly = new
    s,f = ZERO,factorial(ell-1)
    for k,c in enumerate(poly):
        a,b = (factorial(k)*x for x in c)
        assert a%f==b%f==0
        s = add(s,(a//f,b//f))
    return s


def hermite(q,ell,nodes,cs):
    S = ZERO
    for j,c in enumerate(cs):
        S = add(S,mul(c,hermite_at(q,ell,nodes,j)))
    R = scale(q**(ell-1),cs[0])
    for d in nodes[1:]:
        R = mul(R,power(scale(-1,d),ell))
    assert tuple(x%ell for x in S)==tuple(x%ell for x in R)
    return S


def stage(a,Q,r,j):
    # Independently certified Taylor values, not the manuscript's larger cutoff.
    e, m = Fr(1,2**j), 20+j
    x,b = approx(a,Q,m), (r.numerator,0)
    t,y = approx(b,r.denominator,m)
    assert y==0 and tail(a,Q,m)+tail(b,r.denominator,m)<e/2
    return t>e and norm(x)<(t-e)**2


if __name__ == "__main__":
    assert not group([(1,0),(0,1),(1,1)],1,1,[(ONE,(0,0,0),(0,0,1)),((-1,0),(0,0,0),(1,1,0))])[2]
    z = group([(0,1)],1,1,[(ONE,(0,),(1,))])
    assert z[2] and not compare(*z,Fr(1),False)[2]
    assert not compare(*group([(1,1)],1,1,[(ONE,(0,),(1,))]),Fr(1),True)[2]
    z = group([(1,0)],1,25,[((9,12),(0,),(0,))])
    assert compare(*z,Fr(3,5),False)==(1,15625,{})
    z = group([(1,2)],3,2,[(ONE,(1,),(-1,))])
    assert z==(3,6,{(-1,-2):(1,2)})
    Q,d,H = compare(*z,Fr(1,2),False)
    assert (Q,d,H)==(3,144,{(-2,0):(20,0),(0,0):(-36,0)}) and sign(Q,H)==-1
    z = group([(1,1)],2,1,[((1,1),(0,),(2,))])
    Q,d,H = compare(*z,Fr(1,3),True)
    assert (Q,d,H)==(6,1,{(12,0):(2,0),(4,0):(-1,0)}) and sign(Q,H)==1
    z = group([(0,1)],1,1,[(ONE,(0,),(0,)),((0,1),(0,),(1,))])
    Q,d,H = compare(*z,Fr(2),False)
    assert H=={(0,0):(-2,0),(0,1):(0,1),(0,-1):(0,-1)} and sign(Q,H)==-1
    assert norm(hermite(1,5,[ZERO,(0,1)],[(1,1),ONE]))%5
    assert norm(hermite(2,7,[ZERO,(-1,3),(-2,1)],[ONE,(1,-1),(2,1)]))%7
    S = hermite(1,5,[ZERO,(0,1)],[(1,2),ONE])
    assert tuple(x%5 for x in S)==(2,4) and norm(S)%5==0
    assert norm(hermite(2,9,[ZERO,(0,1),(1,0)],[ONE,(1,-1),(2,1)]))%3
    assert not any([stage((0,1),1,Fr(0),j) for j in range(13)])
    assert not any([stage((-1,0),2,Fr(-3,4),j) for j in range(13)])
    assert any([stage((-1,0),2,Fr(-1,4),j) for j in range(13)])
    print("Seven Gaussian group fixtures, four Hermite congruences, 39 certified stage comparisons")
