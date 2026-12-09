"""Successive strict 2-Selmer kernels for Sym^4(T_2 E)(1), lambda=96/215."""
from functools import reduce
from itertools import product
from math import prod
from operator import xor

PLACES = (2, 3, 5, 7, 17, 43, 'real')
UNITS = (-1, *PLACES[:-1])
LAMBDA = 2*3*5*43
COMPLEMENT = 7*17*5*43


def local_class(a, p):
    if p == 'real':
        return int(a < 0)
    exponent = 0
    while a % p == 0:
        a //= p
        exponent += 1
    if p == 2:
        return int(a % 8 in (3, 7)) | ((exponent & 1) << 1) | (int(a % 8 in (3, 5)) << 2)
    return (exponent & 1) | (int(pow(a % p, (p-1)//2, p) != 1) << 1)


def pack(vector, width):
    return sum(value << (i*width) for i, value in enumerate(vector))


def columns_degree_zero(sign, x, y, width):
    return [pack(vector, width) for vector in (
        (sign,0,0,0,0), (y,0,x,0,0), (0,0,sign,0,0),
        (0,0,y,0,x), (0,0,0,0,sign))]


def reduce_by(x, span):
    for b in sorted(span, reverse=True):
        if (x >> b) & 1:
            x ^= span[b]
    return x


def basis(columns):
    span = {}
    for value in columns:
        value = reduce_by(value, span)
        if value:
            span[value.bit_length()-1] = value
    return span


def relations(columns):
    n = len(columns)
    pivots = dict()
    kernel = []
    for j,value in enumerate(columns):
        value = (value << n) | (1 << j)
        while value.bit_length()-1 in pivots:
            value ^= pivots[value.bit_length()-1]
        if value.bit_length() <= n:
            kernel.append(value)
        else:
            pivots[value.bit_length()-1] = value
    return kernel


def arithmetic_kernels(exponent):
    columns = [0]*35
    for v,p in enumerate(PLACES):
        s,x,y = (local_class(t,p) for t in (-1,LAMBDA,COMPLEMENT))
        allowed = columns_degree_zero(s,x,y,3)
        if exponent == 3 and p in (5,17):
            t = 2*int(p == 5)  # unramified value of (cyclotomic - 1)/4
            allowed += [pack(z,3) for z in ((t,0,0,0,0),(y,y,t,x,x),(0,0,0,0,t))]
        span = basis(allowed)
        for j,i in product(range(5), range(7)):
            columns[7*j+i] |= reduce_by(local_class(UNITS[i],p) << (3*j),span) << (15*v)
    def global_class(a):
        return sum(1 << i for i,d in enumerate(UNITS)
                   if (d == -1 and a < 0) or (d != -1 and a % d == 0))
    boundaries = basis(columns_degree_zero(1, global_class(LAMBDA), global_class(COMPLEMENT),7))
    kernel = relations(columns)
    quotient = basis(reduce_by(z,boundaries) for z in kernel)
    reps = [tuple(prod(u for i,u in enumerate(UNITS) if (z >> (7*j+i)) & 1)
                  for j in range(5)) for z in quotient.values()]
    return len(kernel), len(boundaries), reps


def hilbert_bit(a, b, p):
    if p == 'real':
        return int(a < 0 and b < 0)
    def unit(n):
        exponent = 0
        while n % p == 0:
            exponent += 1
            n //= p
        return exponent, n
    v, u = unit(a)
    w, t = unit(b)
    if p == 2:
        return (((u-1)//2)*((t-1)//2)+v*((t*t-1)//8)+w*((u*u-1)//8)) % 2
    return (v*w*((p-1)//2) + v*(pow(t%p,(p-1)//2,p)!=1)
            + w*(pow(u%p,(p-1)//2,p)!=1)) % 2


def fine_pairing(rep):
    values = []
    for p in PLACES:
        s,x,y = (local_class(t,p) for t in (-1,LAMBDA,COMPLEMENT))
        columns = columns_degree_zero(s,x,y,3)
        w = pack([local_class(t,p) for t in rep], 3)
        choices = [z for z in range(32)
                   if reduce(xor,(columns[j] for j in range(5) if z>>j & 1),0) == w]
        local_hilbert = hilbert_bit(LAMBDA,34,p)
        values_here = {local_hilbert * (((z >> 1) ^ (z >> 2)) & 1) for z in choices}
        assert len(values_here) == 1
        values.append(values_here.pop())
    return values, sum(values) % 2


if __name__ == '__main__':
    old = [(1,1,714,1,1),(1,1,15,1,15)]
    new = (17,1,1,1,1)
    assert arithmetic_kernels(2) == (7,5,old)
    assert arithmetic_kernels(3) == (8,5,[new,*old])
    assert fine_pairing(old[0]) == ([1,0,0,0,0,1,0],0)
    assert fine_pairing(old[1]) == ([1,0,0,0,0,0,0],1)
    for p in PLACES:
        s,x,y = (local_class(t,p) for t in (-1,LAMBDA,COMPLEMENT))
        previous = basis(columns_degree_zero(s,x,y,3))
        assert (reduce_by(local_class(17,p), previous) != 0) == (p == 5)
    print("Strict kernel dimensions 2 and 3. Pairing bits for 714 and 15 are 0 and 1.")
    print("The 17e0 class needs an odd trivializer only at 5.")
