"""Finite strict cohomology on the CB72 Legendre fiber, using integral Tate matrices."""
from itertools import product
from math import comb

PLACES = (2, 3, 5, 7, 17, 43, "real")
UNITS = (-1, 2, 3, 5, 7, 17, 43)
LAMBDA = 2 * 3 * 5 * 43
ONE_MINUS = 7 * 17 * 5 * 43


def row_basis(rows):
    pivots = {}
    for value in rows:
        while value:
            bit = value.bit_length() - 1
            if bit in pivots:
                value ^= pivots[bit]
            else:
                pivots[bit] = value
                break
    return list(pivots.values())


def valuation_unit(a, p):
    exponent = 0
    while a % p == 0:
        a //= p
        exponent += 1
    return exponent, a


def character(p, a):
    """Odd places use F fixing sqrt(p), then tame inertia, in that order."""
    if p == "real":
        return (int(a < 0),)
    v, u = valuation_unit(a, p)
    if p == 2:
        return (v % 2, int(u % 8 in (3, 7)), int(u % 8 in (3, 5)))
    return (int(pow(u % p, (p - 1) // 2, p) != 1), v % 2)


def coordinates(chars, p):
    entries = [character(p, c) for c in chars]
    return sum(bit << (5 * k + i) for i, bits in enumerate(entries)
               for k, bit in enumerate(bits))


def monomial(q, b, j):
    result = [0] * 5
    for a in range(5-j):
        for h in range(j+1):
            result[a+h] ^= (comb(4-j,a) * q[0]**(4-j-a) * q[1]**a
                            * comb(j,h) * b[0]**(j-h) * b[1]**h) % 2
    return result


def first_boundary(p):
    """Column j of the primal integral degree-zero Bockstein, in the marked basis."""
    triples = zip(*(character(p, a) for a in (-1, LAMBDA, ONE_MINUS)))
    columns = [0] * 5
    for k, (sign, lam, other) in enumerate(triples):
        for j in range(5):
            out = [0] * 5
            out[j] = (5-j) * sign
            if j < 4:
                out[j+1] = (4-j) * lam
            if j:
                out[j-1] = j * other
            columns[j] |= sum((v%2) << (5*k+i) for i,v in enumerate(out))
    return columns


def combinations_of(columns):
    span = {0}
    for c in columns:
        span |= {a ^ c for a in span}
    return span


def tame_boundaries(p, limit):
    """Enumerate invariant vectors and their divided principal coboundaries."""
    bottom = (0, 1) if p == 3 else (1, 0) if p in (7, 17) else (1, 1)
    top = (0, 1) if bottom == (1, 0) else (1, 0)
    top_image = ((character(p,-1)[0]*top[0] + character(p,ONE_MINUS)[0]*top[1])%2,
                 character(p,LAMBDA)[0]*top[0]%2)
    shear = next(b for a,b in product(range(2),repeat=2)
                 if tuple((a*x+b*y)%2 for x,y in zip(top,bottom)) == top_image)
    polys = [monomial(top,bottom,j) for j in range(5)]
    def back(bits):
        z = sum((sum(polys[j][i]*bits[5*k+j] for j in range(5))%2) << (5*k+i)
                for k in (0,1) for i in range(5))
        return z ^ (z >> 5) if shear else z
    matrix = [[int(i==j)*(p**(i+1)-1) for j in range(5)] for i in range(5)]
    matrix += [[comb(4-j,i-j)*2**(i-j) if i>j else 0 for j in range(5)]
               for i in range(5)]
    queue = [tuple([0]*10)]
    shifts = [tuple(sum(a*b for a,b in zip(row,t)) for row in matrix)
              for t in product(range(2), repeat=5)]
    answer=[]
    # queue consists of the Mx/2^(level-1) for all invariant representatives x.
    for level in range(1,limit+1):
        queue = [tuple(v//2 + s//2 for v,s in zip(y,shift))
                 for y in queue if all(v%2==0 for v in y) for shift in shifts]
        span = row_basis(back([v%2 for v in y]) for y in queue)
        answer.append(span)
    assert combinations_of(answer[0]) == combinations_of(first_boundary(p))
    assert len(answer[-1]) == 5
    return answer


def hilbert(p, a, b):
    if p == "real":
        return int(a < 0 and b < 0)
    s,u = valuation_unit(a,p)
    t,v = valuation_unit(b,p)
    if p == 2:
        return (((u-1)//2)*((v-1)//2)+s*((v*v-1)//8)+t*((u*u-1)//8))%2
    return (s*t*((p-1)//2) + s*character(p,b)[0] + t*character(p,a)[0])%2


def compute():
    boundaries = {}
    for p in PLACES:
        if p in (2,"real"):
            boundaries[p] = [row_basis(first_boundary(p))]*4
        else:
            boundaries[p] = tame_boundaries(p,4)

    residuals = [tuple(u if i==j else 1 for i in range(5))
                 for j in range(5) for u in UNITS]
    ranks = []
    for m in range(4):
        rows, auxiliary = [], []
        for h,p in enumerate(PLACES):
            values = [coordinates(x,p) for x in residuals]
            local_basis = boundaries[p][m]
            for i in range(5*len(character(p,1))):
                x = sum(((v>>i)&1)<<j for j,v in enumerate(values))
                y = sum(((v>>i)&1)<<(35+5*h+j) for j,v in enumerate(local_basis))
                rows.append(x|y)
                auxiliary.append(y)
        ranks.append((len(row_basis(auxiliary)),len(row_basis(rows))))
    assert ranks == [(27,55),(31,58),(32,59),(33,59)]
    print("Local auxiliary / joint ranks:", ranks)
    print("Strict kernels:", [35+a-b-5 for a,b in ranks])

    representatives = [(1,1,714,1,1),(1,1,15,1,15)]
    # Nonzero independent classes modulo the global degree-zero Bockstein.
    def mark_global(v,j):
        mask = sum((valuation_unit(abs(v),p)[0]%2)<<i
                   for i,p in enumerate(UNITS) if i)
        return (mask | int(v<0)) << (7*j)
    rep_vectors = [sum(mark_global(v,j) for j,v in enumerate(w)) for w in representatives]
    global_first = []
    for j in range(5):
        row = mark_global(-1,j) if j%2==0 else 0
        if j%2:
            row ^= mark_global(LAMBDA,j+1)^mark_global(ONE_MINUS,j-1)
        global_first.append(row)
    assert len(row_basis(global_first))==5 and len(row_basis(global_first+rep_vectors))==7
    bits=[]
    for w in representatives:
        total=0
        for p in PLACES:
            cols=first_boundary(p)
            wanted=coordinates(w,p)
            solutions=[t for t in product(range(2),repeat=5)
                       if sum_xor(c for bit,c in zip(t,cols) if bit)==wanted]
            assert solutions
            pairings={(t[1]^t[2])*hilbert(p,LAMBDA,34) for t in solutions}
            assert len(pairings)==1
            total ^= pairings.pop()
        bits.append(total)
    assert bits==[0,1]
    print("Strict obstruction pairings:",bits)


def sum_xor(values):
    result=0
    for v in values:
        result ^= v
    return result


if __name__ == "__main__":
    compute()
