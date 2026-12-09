"""Standard-library Hilbert symbols for the transfer lift in Q(sqrt(25585))."""

D = 25585
S = (2, 3, 5, 7, 17, 43)
PLACES = S + (0,)
LAM = 96*215  # lambda times the rational square 215^2
NS = -D       # N(s) times 215^2


def unit_valuation(x, p):
    assert x != 0
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n, x


def hilbert(a, b, p):
    assert a and b
    if not p:
        return int(a < 0 and b < 0)
    m, u = unit_valuation(a, p)
    n, v = unit_valuation(b, p)
    if p == 2:
        return (((u-1)//2)*((v-1)//2) + m*((v*v-1)//8) + n*((u*u-1)//8)) & 1
    return ((m*n*((p-1)//2)) + m*(pow(v % p, (p-1)//2, p) != 1)
            + n*(pow(u % p, (p-1)//2, p) != 1)) & 1


def transfer(x, y, p):
    t = x*x-D*y*y
    def symbol(A, B, norm_a):
        if not B:
            return hilbert(norm_a, A, p)
        if not A:
            return hilbert(norm_a, -B, p)  # (a,Ba)=(a,-B)
        return hilbert(norm_a, A, p) ^ hilbert(-A*B, t, p)
    return (hilbert(LAM, t, p), symbol(x-215*y, 215*y, LAM),
            symbol(x, 215*y, NS))


def split_symbols(x, y, p):
    bits = 18
    order = 4 if p == 2 else p
    modulus = p**bits
    roots = [r for r in range(p) if (r*r-D) % p == 0]
    power = p
    while power < modulus:
        roots = [r+j*power for r in roots for j in range(p)
                 if ((r+j*power)**2-D) % (p*power) == 0]
        power *= p
    out = []
    for sign in (1, -1):
        lifts = [r for r in roots if r % order == sign % order]
        values = set()
        for r in lifts:
            t = x+y*r
            aa = (LAM, 215*(215+r), 215*r)
            assert all(unit_valuation(z, p)[0] < bits-4 for z in (*aa,t) if z)
            values.add(tuple(hilbert(z, t, p) for z in aa))
        assert len(values)==1
        out.append(values.pop())
    return out


def real_symbols(x, y):
    def negative(u, v):
        if not v or (u<0)==(v<0):
            return u<0 or (u==0 and v<0)
        return (u<0) if u*u>D*v*v else (v<0)
    return [(0, 0, int(sign < 0 and negative(x, sign*y))) for sign in (1, -1)]


def ramified_symbols(x, y, p):
    def leading(z, w):
        candidates = []
        for coef, parity in ((z, 0), (w, 1)):
            if coef:
                m,u = unit_valuation(coef,p)
                candidates.append((2*m+parity, u*pow(D//p,-m,p)%p))
        return min(candidates)
    n,v = leading(x,y)
    answer=[]
    for a,b in ((LAM,0),(215*215,215),(0,215)):
        m,u = leading(a,b)
        answer.append((m*n*((p-1)//2)+m*(pow(v,(p-1)//2,p)!=1)
                       +n*(pow(u,(p-1)//2,p)!=1))%2)
    return tuple(answer)


def verified_local(x, y, p):
    total = transfer(x,y,p)
    if p in (2,3,0):
        split = split_symbols(x,y,p) if p else real_symbols(x,y)
        assert tuple(a^b for a,b in zip(*split)) == total
        return total, split
    assert ramified_symbols(x,y,p) == total
    return total, [total]


def smooth_class(t):
    if not t:
        return None
    squarefree = -1 if t < 0 else 1
    for p in S:
        e, t = unit_valuation(t, p)
        if e % 2:
            squarefree *= p
    return squarefree if abs(t)==1 else None


def main():
    for x,y,expected in ((160,1,15),(1600,10,15),(-714,-6,-714)):
        norm=x*x-D*y*y
        assert smooth_class(norm)==expected
        print("t =",x,"+",y,"sqrt(D); norm =",norm)
        for p in PLACES:
            total,local=verified_local(x,y,p)
            assert total == ((0,0,1) if (x==160 and p in (7,17)) else (0,0,0))
            print(p, *local, "->", total)


if __name__=="__main__":
    main()
