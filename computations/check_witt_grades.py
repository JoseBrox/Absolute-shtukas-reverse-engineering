"""Finite dimension / fixed-depth control for the normalized Witt-sector note.
Python 3 standard library. Tests the associated-graded combinatorics only:
this finite check does not imply the categorical isomorphism or Frobenius law.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial

def multisets(weight, length, rank, first=0):
    """Enumerate monomials of total weight and exact length on rank labels."""
    if not length:
        if not weight:
            yield ()
        return
    for generator in range(first, rank * (weight - length + 1)):
        j, i = divmod(generator, rank)
        for tail in multisets(weight-j-1, length-1, rank, generator):
            yield ((j+1, i),) + tail

def law(d,s,vals,h):
    return Counter(min(h,sum(vals[i] for j,i in term))
                   for term in multisets(d,s,len(vals)))

def injective_law(d,s,vals,h):
    return Counter(min(h,sum(vals[i] for j,i in term))
                   for term in multisets(d,s,len(vals))
                   if len(set(i for j,i in term))==s)

def ordered_law(s,vals,h,distinct):
    return Counter(min(h,sum(vals[i] for i in tup))
                   for tup in product(range(len(vals)),repeat=s)
                   if not distinct or len(set(tup))==s)

def main():
    checks = 0
    for b in range(1,6):
        vals=tuple((i**3+2*i)%7 for i in range(b))
        for d in range(1,7):
            for s in range(1,d+1):
                c=Fraction(comb(d-1,s-1),factorial(s))
                for h in (1,2,4,8):
                    full=law(d,s,vals,h)
                    inj=injective_law(d,s,vals,h)
                    model=ordered_law(s,vals,h,True)
                    assert all(inj[v]==c*model[v] for v in set(model)|set(inj))
                    assert all(inj[v]<=full[v] for v in inj)
                    # Verify every relabeled monomial in weight 2d distinct,
                    # and the inverse division on part indices.
                    for term in multisets(d,s,b):
                        twice=tuple((2*j,i) for j,i in term)
                        assert sum(j for j,i in twice)==2*d and len(twice)==s
                        assert tuple((j//2,i) for j,i in twice)==term
                    checks+=1
    print(f"{checks} fixed-depth cases; all exact checks passed")

if __name__=="__main__":
    main()
