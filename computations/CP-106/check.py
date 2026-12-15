"""Independent finite checks for CP-106. Plain Python 3, no imports beyond stdlib."""
from pathlib import Path
from math import comb
from fractions import Fraction
import json


def determinant(A):
    B = [list(map(Fraction,row)) for row in A]
    result = Fraction(1)
    for i in range(len(B)):
        j = next((j for j in range(i,len(B)) if B[j][i]),None)
        if j is None:
            return 0
        if j != i:
            B[j],B[i] = B[i],B[j]
            result = -result
        result *= B[i][i]
        for j in range(i+1,len(B)):
            q = B[j][i]/B[i][i]
            B[j] = [x-q*y for x,y in zip(B[j],B[i])]
    assert result.denominator == 1
    return int(result)


def five():
    w = (1,1,2,2,3)
    weights = [sum(x for i,x in enumerate(w) if mask>>i & 1)
               for mask in range(32)]
    cols = [j for j,x in enumerate(weights) if x<=3]
    rows = [j for j,x in enumerate(weights) if 4<=x<=5]
    M = [[int(i&j==j) for j in cols] for i in rows]
    values = [abs(determinant([row[:j]+row[j+1:] for row in M]))
              for j in range(len(cols))]
    assert values == [0,0,0,0,0,2,2,0,2,2,0]
    return values


def max_v3(n):
    def v(x):
        if not x:
            return 10**9
        if x.denominator != 1:
            return v(x.numerator)-v(x.denominator)
        a = int(x)
        l = 0
        while a%3 == 0:
            a //= 3
            l += 1
        return l
    A = [[Fraction(comb(k,l)) for k in range(2*n,3*n)] for l in range(n,2*n)]
    last = -1
    while A:
        _,i,j = min((v(x),i,j) for i,row in enumerate(A)
                    for j,x in enumerate(row) if x)
        p = A[i][j]
        assert v(p)>=last
        last = v(p)
        R = A.pop(i)
        A = [[x-row[j]*R[k]/p for k,x in enumerate(row) if k!=j] for row in A]
    return last


def product(A,B):
    cols = tuple(zip(*B))
    return [[sum(x*y for x,y in zip(a,b)) for b in cols] for a in A]


def solve_upper(U,V):
    # Diagonal entries are one. Solve U G = V, without forming the inverse.
    G = [None]*len(V)
    for i in range(len(V)-1,-1,-1):
        assert U[i][i]==1
        G[i]=[x-sum(U[i][a]*G[a][j] for a in range(i+1,len(G)))
              for j,x in enumerate(V[i])]
    return G


def cyclic(U,V,n):
    G = solve_upper(U,V)
    K = product(G,product(G,G))
    return [[int(i==j) + (2 if n%2==0 else -2)*x
             for j,x in enumerate(row)] for i,row in enumerate(K)]


def block(n,a,j):
    t = a-j+1
    V = [[comb(i,k) for k in range(t)] for i in range(t)]
    U = [[comb(n-2*j-i,k-i) if k>=i else 0 for k in range(t)] for i in range(t)]
    return cyclic(U,V,n)


def small_cycles():
    # Build the maps directly on the low subsets, with the original two signs.
    out=[]
    for n,a in ((2,0),(4,1),(5,2),(6,2),(7,2)):
        S=[i for i in range(1<<n) if i.bit_count()<=a]
        U=[[(-1)**j.bit_count() * int(i&j==i) for j in S] for i in S]
        V=[[(-1)**(n-j.bit_count()) * int(i&j==j) for j in S] for i in S]
        Z=[[0]*len(S) for _ in S]
        twice=[[2*x for x in row] for row in V]
        # Instead of the reduced formula, use the actual three-by-three block map.
        def h(A,B,C):
            return [x+y+z for x,y,z in zip(A,B,C)]
        full = h(Z,U,twice)+h(V,Z,U)+h(U,V,Z)
        actual = abs(determinant(full))
        factored = 1
        for j in range(a+1):
            mult = comb(n,j)-(comb(n,j-1) if j else 0)
            factored *= abs(determinant(block(n,a,j)))**mult
        assert actual == factored
        out.append(actual)
    return out


def centered_determinant_bound(A,b):
    # Gaussian elimination modulo 2^b. All pivots are odd as A = I mod 2.
    modulus = 1<<b
    mask = modulus-1
    det = 1
    for i in range(len(A)):
        a = A[i][i] & mask
        assert a&1
        det = (det*a)&mask
        inv = pow(a,-1,modulus)
        # Keep the pivot row small as long as possible.
        for j in range(i+1,len(A)):
            c = (A[j][i]*inv)&mask
            for k in range(i+1,len(A)):
                A[j][k] = (A[j][k] - c*A[i][k])&mask
    return min(det,modulus-det)


def verify_cycle():
    n,a=4096,2016
    d=1<<n
    k=sum(comb(n,l) for l in range(a+1))
    assert 6*k<=d
    data=Path(__file__).with_name('cycle.txt').read_text().splitlines()[1:]
    assert len(data)==65
    score=0
    for i,line in enumerate(data):
        t,l,_,partial = map(int,line.split())
        assert i==t and 0<=l<=6000
        j = a-t
        A = block(n,a,j)
        # Only the claimed number of bits is read. An odd determinant can be
        # much larger than its centered residue, which only helps this bound.
        bound = centered_determinant_bound(A,l+3)
        assert bound>=1<<l
        score += l*(comb(n,j)-comb(n,j-1))
        assert partial == 10**6*score//d
    assert score>8*d
    return {'dimension_exponent':n,'multiplicity_terms':len(data),
            'floor_millionth_bits':10**6*score//d,
            'floor_millionth_rank':10**6*k//d}


if __name__=="__main__":
    vals = [max_v3((3**h+1)//2) for h in range(2,5)]
    assert vals==[1,2,3]
    print(json.dumps({'depths':vals,'maximal_minors':five(),
                      'small_cycles':small_cycles(),'certificate':verify_cycle()},
                     sort_keys=True,indent=2))
