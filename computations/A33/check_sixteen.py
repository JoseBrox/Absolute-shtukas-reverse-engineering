"""The fixed endpoint of a global mod-eight lift at five, on the full CB74 space."""
from itertools import product
from math import prod
from check_strict_selmer import PLACES, UNITS, LAMBDA, ONE_MINUS, character, hilbert


def symbols(a, b):
    bits = [hilbert(p,a,b) for p in PLACES]
    assert sum(bits)%2==0
    return sum(bit << i for i,bit in enumerate(bits))


def primary(j, s):
    out = [0]*5
    if j%2==0:
        out[j] = symbols(-1,s)
        if j>0:
            out[j-1] = symbols(LAMBDA,s)
        if j<4:
            out[j+1] = symbols(ONE_MINUS,s)
    return sum(bits << (7*i) for i,bits in enumerate(out))


def solve_setup():
    pivots = {}
    kernel = []
    for j in range(5):
        for i,s in enumerate(UNITS):
            column=primary(j,s)
            witness=1 << (7*j+i)
            while column:
                key=column.bit_length()
                if key not in pivots:
                    pivots[key]=(column,witness)
                    break
                x,y=pivots[key]
                column ^= x
                witness ^= y
            if column==0:
                kernel.append(witness)
    assert len(pivots)==20
    assert all(w%128==0 for w in kernel)  # z0 is unique
    return pivots


def correction(a,b,pivots):
    x,y = symbols(ONE_MINUS,a),symbols(LAMBDA,b)
    obstruction = (y<<7) | ((x^y)<<14) | (x<<21)
    z = 0
    while obstruction:
        pivot=pivots.get(obstruction.bit_length())
        if pivot is None:
            return None
        col,witness=pivot
        obstruction ^= col
        z ^= witness
    return z


def power_row_test():
    for alpha in range(1,16,2):
        for gamma in range(0,16,2):
            row=[alpha**4,4*alpha**3*gamma,6*alpha**2*gamma**2,4*alpha*gamma**3,gamma**4]
            assert [v%16 for v in row]==[1,8*((gamma//2)%2),8*((gamma//2)%2),0,0]


def compute():
    power_row_test()
    pivots=solve_setup()
    squares=[prod(u for j,u in enumerate(UNITS) if (mask>>j)&1) for mask in range(128)]
    counts=[0,0,0]
    examples={}
    images=set()
    for a,b in product(squares,repeat=2):
        z=correction(a,b,pivots)
        if z is None:
            continue
        counts[0]+=1
        # CB73: l17(b) = exponent of 3, 5 and 7 added mod 2.
        if sum(int(b%p==0) for p in (3,5,7))%2:
            continue
        counts[1]+=1
        bit=((z>>3)&1)^hilbert(5,LAMBDA,a)
        v,minus,five=character(2,b)
        assert bit==v^five
        if not bit:
            counts[2]+=1
            va,_,fa=character(2,a)
            images.add((va^fa,v^five))
        if (a,b) in ((34,1),(17,2),(2,2)):
            examples[a,b]=((z>>3)&1,hilbert(5,LAMBDA,a),bit)
    assert counts==[2048,1024,512]
    assert images=={(0,0),(1,0)}
    assert examples[17,2][-1]==examples[2,2][-1]==1 and examples[34,1][-1]==0
    print("Global mod-eight / all integral local / new necessary condition:",counts)
    print("At five (ramification of z0, Hilbert bit, sum):",examples)
    print("Remaining local quotient at two:",sorted(images))


if __name__=="__main__":
    compute()
