#!/usr/bin/env python3
"""Exact controls for the fixed-count original row union.

Python 3 standard library only. The finite coefficient controls do not
simulate Gaussian admission or certify the rank of the full actual union.
"""
from itertools import product
from math import comb

U2 = ((1, 1), (0, 2))
U7 = ((1, 1), (0, 7))
H = ((1, 1), (0, 1))
L = ((1, 0), (1, 1))
TYPES = (U2, U7, H, L)


def determinant(a):
    a = [list(row) for row in a]
    n = len(a)
    if n == 0:
        return 1
    old, sign = 1, 1
    for i in range(n-1):
        p = next((p for p in range(i,n) if a[p][i]), None)
        if p is None:
            return 0
        if p != i:
            a[p], a[i] = a[i], a[p]
            sign = -sign
        pivot = a[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                num = a[j][k]*pivot - a[j][i]*a[i][k]
                assert num % old == 0
                a[j][k] = num//old
            a[j][i] = 0
        old = pivot
    return sign*a[-1][-1]


def prod(xs):
    ans = 1
    for x in xs:
        ans *= x
    return ans


def local_order(C, b):
    return tuple(1-j if mat == L else j for mat,j in zip(C,b))


def W(n,k):
    return [b for b in product(range(2),repeat=n) if b.count(0)==k]


def count_matrix(C,k):
    words = W(len(C),k)
    return [[prod(mat[b][a] for mat,b,a in zip(C,row,col))
             for col in words] for row in words]


def basic_control():
    count = 0
    offdiag = 0
    for n in range(1,5):
        for C in product(TYPES,repeat=n):
            for k in range(n+1):
                words = sorted(W(n,k),key=lambda b:local_order(C,b))
                assert len(words)==comb(n,k)
                D = [[prod(mat[b][a] for mat,b,a in zip(C,row,col))
                      for col in words] for row in words]
                assert all(D[i][j]==0 for i in range(len(words)) for j in range(i))
                factors = [prod(mat[b][b] for mat,b in zip(C,row)) for row in words]
                for i,row in enumerate(D):
                    assert row[i]==factors[i] and all(x%factors[i]==0 for x in row)
                assert determinant(D)==prod(factors)
                offdiag += any(D[i][j] for i in range(len(words)) for j in range(i+1,len(words)))
                count += 1
    assert count==1592 and offdiag==600
    assert count_matrix((U7,L),1)==[[1,1],[0,7]]
    print(f"{count} count-principal tensor matrices; {offdiag} have nonzero within-count spill")


RIGHT = ((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
Q = (2,7,7,2,2,7)
LEFT = {r:((1,0),(0,1),(1,1),(1,Q[r])) for r in range(6)}
WORDS = list(product(range(24),repeat=2))
ROWS = [(u,v,b) for u,v in product(range(3),repeat=2) for b in W(2,1)]


def full_column(word):
    (r,j),(s,k) = [divmod(a,4) for a in word]
    return tuple(RIGHT[r][u]*RIGHT[s][v]*LEFT[r][j][b[0]]*LEFT[s][k][b[1]]
                 for u,v,b in ROWS)


def native_control():
    rnames = ((1,2,4),(1,3,4))  # original H12,H23
    chosen = []
    factors = []
    # Slot 1: genuine P_Vmin top, original 1/4. Slot 2: Q_Amax bottom, original 3/2.
    for r,s in product(*rnames):
        for a,b in W(2,1):
            chosen.append((4*r+(0,3)[a], 4*s+(2,1)[b]))
        factors.append(count_matrix((((1,1),(0,Q[r])),L),1))
    D = [list(row) for row in zip(*(full_column(w) for w in chosen))]
    assert len(D)==len(D[0])==18 and len(set(chosen))==18
    Dfact=[]
    words=list(W(2,1))
    for u,v,row in ROWS:
        Dfact.append([RIGHT[r][u]*RIGHT[s][v]*factors[i][words.index(row)][words.index(col)]
                      for i,(r,s) in enumerate(product(*rnames)) for col in words])
    assert D==Dfact
    R1=[[RIGHT[r][u] for r in rnames[0]] for u in range(3)]
    R2=[[RIGHT[r][u] for r in rnames[1]] for u in range(3)]
    assert determinant(D)==(determinant(R1)**3*determinant(R2)**3)**2*prod(determinant(a) for a in factors)

    # Exact fixed original nonfactorized integer prices; compare the genuine
    # union-row Gram to the chosen signed sub-Gram by original labelled outers.
    price={w:7+(w[0]+1)*(w[1]+1)**2+(w[0]+1)**2*(w[1]+1) for w in WORDS}
    V={w:full_column(w) for w in WORDS}
    def gram(words,u,v):
        return sum(price[w]*V[w][u]*V[w][v] for w in words)
    unused=[w for w in WORDS if w not in set(chosen)]
    for u,v in product(range(18),repeat=2):
        assert gram(WORDS,u,v)-gram(chosen,u,v)==gram(unused,u,v)
    # Naive two independent pattern sources on a literal R_A × R_A:
    # both pattern lifts choose original 3/3, hence the identical column.
    assert LEFT[4][2]==(1,1)
    assert determinant([[1,1],[1,1]])==0
    print("Native H12×H23/P_Vmin×Q_Amax union: 18 original rows, "
          "signed determinant and unchanged priced Gram residual checked.")



def hostile_bases():
    # Selected-list bounds, not bounds on the full actual union.
    from fractions import Fraction as F
    assert F(5, 2) * (F(1, 9) - F(807, 4800)**2) > F(1, 5)
    assert (F(1, 2) - F(2, 5)) * F(1, 5) == F(1, 50)
    assert F(1, 2) - F(2, 5) * F(17, 20) == F(4, 25)
    assert 2 - F(4, 25) == F(46, 25)
    assert F(5**5, 2**2 * 3**3) > F(19, 10)**5
    assert F(46, 25) < F(19, 10)
    print("Selected-list controls at 2/5: score gap > sigma/50; "
          "rank base 46/25 is below 19/10, less than exp(H(2/5)).")


if __name__=="__main__":
    basic_control()
    native_control()
    hostile_bases()
