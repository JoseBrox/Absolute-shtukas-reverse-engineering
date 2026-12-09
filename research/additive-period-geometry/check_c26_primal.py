"""Global Hilbert/Bockstein and integral local fine-group computations for E_96/215."""
from functools import lru_cache
from itertools import product
from math import comb

PLACES = (2, 3, 5, 7, 17, 43, "real")
ODD = (3, 5, 7, 17, 43)
UNITS = (-1, 2, 3, 5, 7, 17, 43)
LAMBDA = 2 * 3 * 5 * 43
ONE_MINUS = 7 * 17 * 5 * 43


def v2(n):
    assert n != 0
    return (abs(n) & -abs(n)).bit_length() - 1


def bits(coefficients):
    return sum((c % 2) << j for j, c in enumerate(coefficients))


def dot(a, b):
    return (a & b).bit_count() % 2


def local_two(a):
    s = v2(a)
    u = a // 2**s
    return bits([u % 8 in (3, 7), s, u % 8 in (3, 5)])


def loc_odd(a, p):
    s = 0
    while a % p == 0:
        s += 1
        a //= p
    f = int(pow(a % p, (p - 1) // 2, p) != 1)
    return s % 2, f


def symbol(a, b, p):
    if p == "real":
        return int(a < 0 and b < 0)
    if p == 2:
        s, t = v2(a), v2(b)
        u, v = a // 2**s, b // 2**t
        return (((u-1)//2)*((v-1)//2) + s*((v*v-1)//8) + t*((u*u-1)//8)) % 2
    s, f = loc_odd(a, p)
    t, g = loc_odd(b, p)
    return (s * t * ((p-1)//2) + s * g + t * f) % 2


def symbols(a, b):
    values = [symbol(a, b, p) for p in PLACES]
    assert sum(values) % 2 == 0
    return bits(values)


def block(values):
    return sum(x << (7*j) for j, x in enumerate(values))


def rref(rows):
    pivots = {}
    for value in rows:
        for pivot in sorted(pivots):
            if (value >> pivot) & 1:
                value ^= pivots[pivot]
        if value:
            pivot = (value & -value).bit_length() - 1
            for j in pivots:
                if (pivots[j] >> pivot) & 1:
                    pivots[j] ^= value
            pivots[pivot] = value
    return [pivots[i] for i in sorted(pivots)]


def quotient(value, basis):
    for row in basis:
        if value & (row & -row):
            value ^= row
    return value


def equations(cols):
    return rref(bits(c >> j for c in cols) for j in range(max(cols, default=0).bit_length()))


def primary(j, d):
    out = [0]*5
    if j % 2:
        out[j] = symbols(-1, d)
        out[j-1] = symbols(ONE_MINUS, d)
        out[j+1] = symbols(LAMBDA, d)
    return block(out)


def secondary(j, d):
    if j != 2:
        return 0
    left, right = symbols(ONE_MINUS, d), symbols(LAMBDA, d)
    return block([left, left, 0, right, right])


def tertiary(j, d):
    if j == 0:
        val = symbols(LAMBDA, d)
        return block([0, val, val, 0, 0])
    assert j == 4
    val = symbols(ONE_MINUS, d)
    return block([0, 0, val, val, 0])


def symmetric_column(a, b, c, d, j):
    out = [0]*5
    for s in range(5-j):
        for t in range(j+1):
            out[s+t] += (comb(4-j,s)*a**(4-j-s)*c**s
                         * comb(j,t)*b**(j-t)*d**t)
    return out


def check_coefficients():
    count = 0
    for a,b,c,d in product(range(1,16,2), range(0,16,2), range(0,16,2), range(1,16,2)):
        beta, gamma = b//2 % 2, c//2 % 2
        for j in (0,2,4):
            col = symmetric_column(a,b,c,d,j)
            col[j] -= 1
            assert all(x % 4 == 0 for x in col)
            b4 = [x//4 % 2 for x in col]
            if j == 2:
                assert b4 == [beta,beta,0,gamma,gamma]
            else:
                assert b4 == [0]*5
                b8 = [x//8 % 2 for x in col]
                assert b8 == ([0,gamma,gamma,0,0] if j == 0 else [0,0,beta,beta,0])
        count += 1
    return count


def dual_integral_parities(p):
    def allowed(x, y):
        if p in (3,7,43):
            return x[0] == x[2] == x[4] == y[0] == y[2] == 0
        if p == 5:
            return x[0] == x[4] == y[0] == y[2] == 0 and y[1] == x[2]
        return x[0] == y[0] == y[1] == y[2] == y[3] == 0
    vectors=[]
    for z in range(1024):
        x=[(z >> i) & 1 for i in range(5)]
        y=[(z >> (5+i)) & 1 for i in range(5)]
        if allowed(x,y):
            vectors.append(z)
    basis = rref(vectors)
    assert len(basis) == 5
    return basis


@lru_cache(None)
def odd_conditions(p, dual):
    if not dual:
        return dual_integral_parities(p)
    out=[]
    for j in range(4):
        s=min(1+v2(j+1),v2(p**(4-j)-1))
        x=[(comb(i,j)*(-2)**(i-j)//2**s) % 2 if i>j else 0 for i in range(5)]
        y=[0]*5
        y[j]=((p**(4-j)-1)//2**s) % 2
        out.append(bits(x+y))
    basis=rref(out)
    assert len(basis)==4
    if p in (3,7,43):
        assert all(not quotient(v ^ ((v&31)<<5),basis) for v in basis)
    return basis


def primal_basis(j,p):
    # local b^(4-i)*t^i; at 3 (A,B)=(t,b), at 7,17 (b,t), at 5,43 (t,b+t)
    if p == 3:
        return 1 << (4-j)
    if p in (7,17):
        return 1 << j
    return bits(comb(j,i-4+j) if 4-j<=i<=4 else 0 for i in range(5))


def local_basis(j,p,dual):
    if not dual:
        return primal_basis(j,p)
    # inverse transpose, using the five exact evaluation equalities
    return next(v for v in range(32)
                if all(dot(v,primal_basis(i,p))==int(i==j) for i in range(5)))


def fine_col(j,d,dual):
    out=0
    for p in ODD:
        x,y=loc_odd(d,p)
        if p==5: y ^= x
        local=local_basis(j,p,dual)
        v=(x*local) | ((y*local)<<5)
        bases=odd_conditions(p,dual)
        if dual:
            test=quotient(v,bases)
        else:
            ram,fr=v & 31,v >> 5
            test=bits(dot(ram,b >> 5)^dot(fr,b & 31)^
                      (((p-1)//2 % 2)*dot(ram,b & 31)) for b in bases)
        out=(out << 10) | test
    c=local_two(d)
    if dual:
        forbidden = quotient(c, rref([local_two(-1),local_two(10)])) if j%2 else c
    elif j%2:
        forbidden=c
    else:
        span=[local_two(-1)] if j==0 else [local_two(-1),local_two(10)]
        forbidden=quotient(c,rref(span))
    out=(out << 15) | (forbidden << (3*j))
    real_forbidden = (j%2 == 0) if dual else (j%2 == 1)
    return (out << 5) | (int(d<0 and real_forbidden) << j)


if __name__=="__main__":
    tests=check_coefficients()
    indices=[(j,d) for j in range(5) for d in UNITS]
    primary_basis=rref(primary(j,d) for j,d in indices)
    secondary_cols=[quotient(secondary(2,d),primary_basis) for d in UNITS]
    combined=rref(primary_basis+[secondary(2,d) for d in UNITS])
    extreme_cols=[quotient(tertiary(j,d),combined) for j in (0,4) for d in UNITS]
    assert len(primary_basis)==14 and len(combined)==17
    assert equations(secondary_cols)==[0x62,0x2c,0x30]
    assert equations(extreme_cols)==[0x314e,0x30,0xe00]
    assert len(rref(combined+extreme_cols))==20
    middles = (-1, 15, 714, 86)
    for d in middles:
        assert not quotient(secondary(2,d),primary_basis)
    def square_bits(d):
        return bits(int(d < 0) if u == -1 else int(d % u == 0) for u in UNITS)
    assert len(rref(square_bits(d) for d in middles)) == 4
    assert len(rref(square_bits(d) for d in (-1,LAMBDA,ONE_MINUS,15))) == 4
    assert 45**2 - 15*7**2 == LAMBDA and 160**2 - 15 == ONE_MINUS
    assert symbols(LAMBDA,15) == symbols(ONE_MINUS,15) == 0
    # Formal monomials sign * sqrt(u)^i * sqrt(a)^j under both automorphisms.
    def act(g, monomial):
        e, ca, h = g
        sign, i, j = monomial
        return (sign ^ (h*i % 2) ^ (ca*j % 2), (-1)**e*i, j + e*i)
    automorphisms = list(product((0,1), repeat=3))
    for g,h in product(automorphisms, repeat=2):
        combined_action = (g[0]^h[0],g[1]^h[1],g[2]^h[2]^(g[1]*h[0]))
        assert act(g,act(h,(0,1,0))) == act(combined_action,(0,1,0))
        assert act(g,act(h,(0,0,1))) == act(combined_action,(0,0,1))
    print(f"{tests} integral elliptic matrices mod 16 checked; global ranks 14,17,20")
    for dual in (False,True):
        cols=[fine_col(j,d,dual) for j,d in indices]
        assert len(rref(cols))==26
        print(("dual" if dual else "primal"),"fine residual preimage has dimension 9")
    for d in (7,17):
        assert fine_col(0,d,False)==0 and quotient(tertiary(0,d),combined)
    local=[]
    for p in ODD:
        local.extend([v2(p-1)] + [min(1+v2(j), v2(p**(5-j)-1)) for j in range(1,5)])
    local += [1]*3
    assert sorted(local)==[1]*22+[2]*4+[3,4]
    print("Both explicit fine boundary witnesses verified; local quotient has length 37")
