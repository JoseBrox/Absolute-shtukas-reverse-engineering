"""CP-105 finite checks. Run with Python 3.10+ and no third-party packages."""
import json
from itertools import permutations, product
from math import comb, factorial, prod, isqrt
from fractions import Fraction


def partitions_up_to(bound):
    # Euler's pentagonal recurrence, both signs of the index paired.
    pairs = [(j * (3*j - 1)//2, j * (3*j + 1)//2, (-1)**(j - 1))
             for j in range(1, isqrt(bound)+2)]
    p = [1]
    for i in range(1, bound + 1):
        a = 0
        for k, l, sign in pairs:
            if k > i:
                break
            a += sign * (p[i-k] + (p[i-l] if l <= i else 0))
        p.append(a)
    return p


def check_crossing(n=10000):
    p = partitions_up_to(4*n)
    dp = [1] + [0]*200
    for j in range(1, len(dp)):
        for t in range(j, len(dp)):
            dp[t] += dp[t-j]
    assert p[:len(dp)] == dp
    power = p[n].bit_length() - 1
    N = 1 << power
    assert N <= p[n] < 2*N
    polynomial = (n+1)**2 * (2*n+1)
    peak, where = max((p[2*n-j]*p[2*n+j], j) for j in range(2*n+1))
    # Since b=sqrt(2)-1>2/5, this proves (4n+1)^2*(M_n^2*peak/N^4)^b < 1.
    lhs = (4*n+1)**5 * polynomial**2 * peak
    rhs = N**4
    assert lhs < rhs
    return dict(n=n, binary_power=power, max_at_abs_s=where,
                floor_ratio=rhs//lhs, terms=4*n+1, p_n=p[n])


def check_rank():
    # Order the four iid draws (U1,U2,-V1,-V2). Positions in a tensor
    # product are high when U > -V. At one high position the three
    # tensor squares have integral 3-minor 1, also valid mod 2.
    histogram = [0]*5
    for a,b,c,d in permutations(range(4)):
        histogram[sum(x > y for x in (a,b) for y in (c,d))] += 1
    two = [0,2,4,4,4]
    three = [0,3,4,4,4]
    means = [sum(Fraction(x*y, 4*24) for x,y in zip(histogram,ranks))
             for ranks in (two,three)]
    assert means == [Fraction(3,4),Fraction(19,24)]
    return dict(histogram=histogram, means=list(map(str,means)))


def jet_index(p,L,e,j,m):
    """Exhaust (Z/p^L)[u]/u^m. Compare the image of X^j with ker Y_j."""
    mod = p**L
    def times(poly,vector):
        return tuple(sum(a * vector[b-e*i] for i,a in enumerate(poly)
                         if e*i <= b) % mod for b in range(m))
    Xj = [(-1)**i * comb(j,i)*p**(j-i) for i in range(j+1)]
    Yj = [comb(j+i-1,i)*p**(L-j-i) for i in range(L-j+1)]
    image, kernel = set(), set()
    for v in product(range(mod),repeat=m):
        image.add(times(Xj,v))
        if not any(times(Yj,v)):
            kernel.add(v)
    assert image == kernel and len(image)*p**(j*m) == mod**m
    return mod**m


def determinant(table):
    a = [list(map(Fraction,row)) for row in table]
    det = Fraction(1)
    for k in range(len(a)):
        i = next(i for i in range(k,len(a)) if a[i][k])
        if i != k:
            a[i],a[k] = a[k],a[i]
            det *= -1
        det *= a[k][k]
        for j in range(k+1,len(a)):
            q = a[j][k]/a[k][k]
            a[j] = [v-q*w for v,w in zip(a[j],a[k])]
    assert det.denominator == 1
    return int(det)


def order(n):
    assert n
    return (abs(n) & -abs(n)).bit_length()-1


def check_sheets():
    # u, affine center, side exponents, shear.
    sheets = [(0,(1,0),(0,1),2),(4,(-3,1),(3,2),1),(10,(2,4),(2,0),-1)]
    results = {}
    for d in range(4):
        labels = [(a,b) for a,b in product(range(d+1),repeat=2) if a+b<=d]
        rows = []
        for u,(x,y),(i,j),k in sheets:
            for a,b in labels:
                X,Y = x+(a<<i)+k*(b<<j), y+(b<<j)
                rows.append([u**h*X**m*Y**n for h in range(len(sheets))
                             for m,n in labels])
        pair = sum(order(u-v) for l,(u,*_) in enumerate(sheets)
                   for v,*_ in sheets[:l])
        expected = (len(labels)*pair + len(sheets)*sum(
            order(factorial(i)*factorial(j)) for i,j in labels)
            + comb(d+2,3)*sum(i+j for _,_,(i,j),_ in sheets))
        results[d] = order(determinant(rows))
        assert results[d] == expected
    return results



def check_hall(n):
    from functools import cache
    from collections import defaultdict

    @cache
    def shapes(k, bound):
        if not k:
            return ((),)
        return tuple((i,)+b for i in range(1,min(k,bound)+1)
                     for b in shapes(k-i,i))

    # Integer series with keys (partition in h, tuple of auxiliary powers).
    def multiply(A,B,limits,weight):
        C = defaultdict(int)
        for (u,s),a in A.items():
            for (v,t),b in B.items():
                if sum(u)+sum(v) > weight:
                    continue
                q = tuple(i+j for i,j in zip(s,t))
                if all(i<=j for i,j in zip(q,limits)):
                    C[tuple(sorted(u+v,reverse=True)),q] += a*b
        return {k:v for k,v in C.items() if v}

    def unit(limits):
        return {((),(0,)*len(limits)):1}

    @cache
    def creation(sign,limits,cap):
        ans = unit(limits)
        for i,k in enumerate(limits):
            for shifted,power in [(True,sign),(False,-sign)]:
                # H(1+z_i) or H(1), invert by the finite geometric series.
                h = {}
                for d in range(1,cap+1):
                    for j in range(min(d,k if shifted else 0)+1):
                        z = [0]*len(limits)
                        z[i] = j
                        h[(d,),tuple(z)] = comb(d,j)
                part = unit(limits)
                power_series = part.copy()
                for l in range(1,cap+1 if power == -1 else 2):
                    power_series = multiply(power_series,h,limits,cap)
                    part.update({key:v*power**l for key,v in power_series.items()})
                ans = multiply(ans,part,limits,cap)
        return ans

    @cache
    def substitute(sign,shape,limits):
        current = {shape:1}
        for i,k in enumerate(limits):
            out = defaultdict(int)
            for (parts,aux),a in current.items():
                temp = {((),aux):a}
                for d in parts:
                    # [u^d] Psi H(u) for one variable at z=1.
                    B = {((d,),(0,)*len(limits)):1}
                    for v in range(1,d+1):
                        for l in range(1,k+1):
                            z = [0]*len(limits)
                            z[i] = l
                            value = (-1)**(l-1) if sign==1 else (-1)**l*comb(v+l-2,l-1)
                            B[((d-v,) if v<d else ()),tuple(z)] = value
                    temp = multiply(temp,B,limits,sum(parts))
                for key,val in temp.items():
                    out[key] += val
            current = {key:v for key,v in out.items() if v}
        return current

    @cache
    def insertion(sign,limits,alpha,cap):
        a = substitute(sign,(alpha,(0,)*len(limits)),limits)
        d = multiply(a,creation(sign,limits,cap),limits,cap)
        out = defaultdict(int)
        for (shape,z),c in d.items():
            if not all(z):
                continue
            l = sum(z)
            out[shape,l] += c*sign**l*(-1)**(n-l)*prod(
                comb(j-1,k-1) for j,k in zip(limits,z))
        return {k:v for k,v in out.items() if v}

    def coefficients(first):
        out = defaultdict(int)
        for left,right,alpha in product(parts, repeat=3):
            hit1,hit2 = (left,right) if first==-1 else (right,left)
            for (mid,r),a in insertion(first,hit1,alpha,4*n).items():
                for (beta,t),b in insertion(-first,hit2,mid,n).items():
                    if sum(beta)!=n:
                        continue
                    s = sum(mid)-n-r if first==-1 else n-sum(mid)-t
                    for h in range(r+t+1):
                        if -2*n<=s+h<=2*n:
                            out[left,right,alpha,beta,s+h] += (
                                a*b*comb(r+t,h)*(-1)**(r+t-h))
        return {k:v for k,v in out.items() if v}

    def cauchy(lam,mu):
        # Contingency tables with prescribed row/column sums.
        if not lam:
            return int(not any(mu))
        return sum(cauchy(lam[1:],tuple(x-y for x,y in zip(mu,v)))
                   for v in product(*(range(x+1) for x in mu)) if sum(v)==lam[0])

    parts = shapes(n,n)
    P = coefficients(-1)
    assert P == coefficients(1)
    for l,r,a,b in product(parts,repeat=4):
        assert sum(P.get((l,r,a,b,s),0) for s in range(-2*n,2*n+1)) == (
            cauchy(l,r) if a==b else 0)
    assert abs(determinant([[cauchy(l,r) for l in parts] for r in parts]))==1
    return len(P)


if __name__ == "__main__":
    cases = [(2,4,2,2,3),(2,5,1,2,3),(3,4,1,2,2),(2,4,3,3,2),
             (3,3,2,1,3),(2,4,2,2,0)]
    print(json.dumps(dict(crossing=check_crossing(),rank=check_rank(),
                          hall=[check_hall(n) for n in (1,2,3)],
                          jet_vectors=[jet_index(*a) for a in cases],
                          sheets=check_sheets()),sort_keys=True,indent=2))
