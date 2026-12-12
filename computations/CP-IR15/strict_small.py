"""Independent strict 119 binary Artin correction at 2 and 3. Run from repository root."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()/'computations'/'CP-IR03'))
from check_artin import ell, diagonalize, difference_rows, dyadic_kummer, marked_generators, hilbert_two, tame_log, tame_word, DYADIC_GENERATORS

MOD = 128

@cache
def smith(matrix):
    return diagonalize([list(row) for row in matrix], MOD)


def solve(matrix, target):
    L, divisors, R = smith(matrix)
    rhs = [ell.dot(row, target) % MOD for row in L]
    assert all(v % d == 0 for v,d in zip(rhs, divisors))
    x = [0]*len(R)
    for i in range(min(len(R),len(rhs))):
        x[i] = rhs[i]//divisors[i]
    witness = tuple(ell.dot(row,x) % MOD for row in R)
    assert all((ell.dot(row,witness)-val)%MOD == 0 for row,val in zip(matrix,target))
    return witness


def dyadic_precision():
    m=1024
    hits=[]
    for t in range(2,m,4):
        a=1+sum(pow(t,j*(j+1),m) for j in range(1,4))
        b=1+2*sum(pow(t,j*j,m) for j in range(1,4))
        if (215*t*a**4-6*b**4)%m==0:
            hits.append(t)
    assert hits==[1002]
    assert [j for j in range(128) if pow(5,j,512)==501]==[85]


def frame_lifts():
    # Sym^4(h) fixes the possible X values mod 128, and their third row mod 256 for h=I mod 2.
    for a,b,c,d in product(range(1,16,2),range(0,16,2),range(0,16,2),range(1,16,2)):
        h=(a,b,c,d)
        cols=tuple(ell.symmetric_columns(h))
        for i,mult in ((0,16),(2,64),(4,32)):
            assert all((mult*(x-int(i==j)))%(256 if j==3 else 128)==0 for j,x in enumerate(cols[i]))


def table(p):
    values=(-119,64715,540,1290)
    if p==2:
        raw=tuple(tuple(dyadic_kummer(d,g) for d in values) for g in DYADIC_GENERATORS)
        word=(hilbert_two(-2,-1),hilbert_two(-2,2),0,hilbert_two(-2,5))
        assert word==(1,0,0,1)
    else:
        raw=tuple(zip(*(tame_log(d,p) for d in values)))
        word=tame_word(30,p)
        assert word==(1,1)
    counts=Counter()
    for scale in (1,3):
        gs=marked_generators(p,scale)
        matrix=tuple(tuple(x%MOD for x in row) for g in gs for row in difference_rows(g))
        rows=tuple(tuple((x%256)//2 for x in difference_rows(g)[3]) for g in gs)
        for g,row in zip(gs,rows):
            assert all((2*t-x)%256==0 for t,x in zip(row,difference_rows(g)[3]))
            assert (16*row[0])%MOD == (32*row[4])%MOD == 0
        weight=tuple(ell.dot(word,column)%MOD for column in zip(*rows))
        solve(tuple(zip(*matrix)),weight)
        for row in rows:
            solve(tuple(zip(*matrix)),row)
        for ori in range(1,8,2):
            rhs=[]
            for g,(a,b,c,d) in zip(gs,raw):
                rhs.extend((16*ori*(a+2*b)%MOD,0,64*d%MOD,0,32*ori*c%MOD))
            v=solve(matrix,tuple(rhs))
            bits=tuple((-ell.dot(row,v))%MOD for row in rows)
            assert all(bit%64==0 for bit in bits)
            assert ell.dot(word,bits)%MOD == 64
            counts[bits]+=1
    return counts

if __name__=='__main__':
    dyadic_precision()
    frame_lifts()
    for p in (2,3):
        print(p, table(p))
