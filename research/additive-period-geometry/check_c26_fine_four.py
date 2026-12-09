"""Simultaneous local triviality of global mod-four lifts in both fine groups."""
from functools import cache, reduce
from itertools import product
from math import comb, prod
from operator import xor

from check_c26_primal import ODD, UNITS, bits, loc_odd, local_two, quotient, rref, symmetric_column, v2
from check_c26_fine_filtration import kernel, squareclass
from check_c26_primal import equations

# U, F on genuine global E[8], S giving local (bottom,top), shift h in tau^h F.
TABLE = {
    3:  ((1,0,2,1), (7,0,4,5), (0,1,1,0), 2),
    5:  ((5,2,6,1), (5,6,6,5), (1,1,1,0), 3),
    7:  ((5,6,0,5), (7,0,4,1), (1,0,2,3), 0),
    17: ((5,6,0,5), (1,0,0,1), (1,0,2,3), 0),
    43: ((5,2,6,1), (3,0,2,1), (1,1,1,0), 3),
}


def multiply(a, b):
    return tuple(sum(a[2*i+k] * b[2*k+j] for k in range(2)) % 8 for i in range(2) for j in range(2))


def inverse(a):
    x, y, z, t = a
    d = pow(x*t-y*z, -1, 8)
    return tuple(c*d % 8 for c in (t,-y,-z,x))


@cache
def coordinate_columns(p, dual):
    u, f, frame, h = TABLE[p]
    uf = multiply(multiply(inverse(frame), u), frame)
    ff = multiply(multiply(inverse(frame), f), frame)
    assert any(all((sg*x-y) % 8 == 0 for x,y in zip(uf, (1,2,0,1))) for sg in (-1,1))
    sf = multiply((1,2*h,0,1),ff)
    assert any(all((sg*x-y) % 8 == 0 for x,y in zip(sf, (p,0,0,1))) for sg in (-1,1))
    t = frame if dual else inverse(frame)
    columns = [symmetric_column(*t,j) for j in range(5)]
    return list(zip(*columns)) if dual else columns


def quartic(p, d):
    n = 0
    while d % p == 0:
        n += 1
        d //= p
    if p % 4 == 3:
        # Either fourth-root choice of the same parity differs by a coboundary.
        return n, int(pow(d % p, (p-1)//2, p) != 1)
    i = {5: 3, 17: 13}[p]  # reduction of zeta_8^2 in the division calculation
    target = pow(d % p, (p-1)//4, p)
    return n, next(a for a in range(4) if pow(i,a,p)==target)


@cache
def local_boundaries(p, dual):
    """The mod-four invariant boundaries, together with all coefficient coboundaries."""
    finite = []
    cob = []
    for j in range(5):
        row = [0]*10
        if dual:
            for i in range(j+1, 5):
                row[i] = comb(i,j)*(-2)**(i-j)
            row[5+j] = pow(p**(4-j), -1, 128)-1
            s = min(1+v2(j+1),v2(p**(4-j)-1)) if j < 4 else None
        else:
            for i in range(j):
                row[i] = comb(j,i)*2**(j-i)
            row[5+j] = p**(5-j)-1
            s = min(1+v2(j), v2(row[5+j])) if j else v2(row[5])
        cob.append(bits((a//2) % 2 for a in row))
        if s is not None:
            assert 4*2**s <= 128 and all(x % (2**s) == 0 for x in row)
            finite.append([a//2**s % 4 for a in row])
    reductions = [bits(a%2 for a in row) for row in finite]
    assert len(rref(reductions)) == len(finite)
    representatives = {}
    for coeff in product(range(2),repeat=len(finite)):
        v = tuple(sum(c*t for c,t in zip(coeff,col)) % 4 for col in zip(*finite))
        representatives[bits(a%2 for a in v)] = v
    return representatives, rref(reductions+cob)


def dyadic(j, arg, dual):
    if dual:
        span = [-1,10] if j%2 else []
    else:
        span = [] if j%2 else ([-1] if j==0 else [-1,10])
    return quotient(arg,rref(local_two(x) for x in span)) << (3*j)


def residual_column(j, d, dual, normalize):
    out = 0
    for p in ODD:
        ram, fr = loc_odd(d,p)
        fr = (fr + TABLE[p][3]*ram) % 2
        a = coordinate_columns(p,dual)[j]
        value = bits((ram*v)%2 for v in a) | (bits((fr*v)%2 for v in a)<<5)
        out = (out<<10) | quotient(value,local_boundaries(p,dual)[1])
    v = local_two(d)
    out = (out<<15) | ((v<<(3*j)) if normalize else dyadic(j,v,dual))
    forbidden = j%2 != int(dual)
    return (out<<5) | (int(d<0 and forbidden)<<j)


def squareclasses(k):
    return [prod(d for h,d in enumerate(UNITS) if k & (1<<(7*j+h))) for j in range(5)]


def quartic_discrepancy(k, dual):
    d = squareclasses(k)
    out = 0
    for p in ODD:
        w, y = [0]*5, [0]*5
        for j, a in enumerate(d):
            assert (j%2 == int(dual)) or a==1
            n, f = quartic(p,a)
            for i, t in enumerate(coordinate_columns(p,dual)[j]):
                w[i] += n*t
                y[i] += (f + TABLE[p][3]*n)*t
        v = w+y
        representatives, lower = local_boundaries(p,dual)
        base = representatives[bits(vv%2 for vv in v)]
        diff = bits((vv-bb)//2 % 2 for vv,bb in zip(v,base))
        out = (out<<10) | quotient(diff,lower)
    dyad = 0
    for j,a in enumerate(d):
        assert a%8 == 1
        root = next(r for r in range(1,32,2) if (r*r-a)%32==0)
        dyad |= dyadic(j,local_two(root),dual)
    return ((out<<15) | dyad)<<5  # quartic lifts on these rows are locally fine at infinity


def verify(dual):
    indices = list(product(range(5),UNITS))
    corrected = rref(residual_column(j,d,dual,False) for j,d in indices)
    normalized = kernel(equations([residual_column(j,d,dual,True) for j,d in indices]),35)
    assert len(corrected)==26 and len(normalized)==4+int(dual)
    passed = []
    for flags in product(range(2),repeat=len(normalized)):
        x = reduce(xor,(v for v,b in zip(normalized,flags) if b),0)
        if quotient(quartic_discrepancy(x,dual),corrected)==0:
            passed.append(x)
    examples = ([(1,-15,1,1,1),(1,-15351,1,1,1),(1,1,1,25585,1)] if dual
                else [(-119,1,1,1,1),(-215,1,25585,1,1)])
    expected = [sum(squareclass(d)<<(7*j) for j,d in enumerate(row)) for row in examples]
    assert len(passed)==2**len(examples) and rref(passed)==rref(expected)
    print(('dual' if dual else 'primal'), 'normalized dimensions',len(normalized),len(rref(passed)),
          'fine two-torsion dimensions: 4 total, 2 divisible inside fine[4]')


if __name__ == '__main__':
    verify(False)
    verify(True)
