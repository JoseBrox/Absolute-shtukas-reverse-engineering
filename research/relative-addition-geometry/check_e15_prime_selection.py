"""Finite exact audits of the prime-level selection rule, independent of cohomology."""
from math import prod
from sympy import primerange, sqrt_mod, integer_nthroot


def check_selection(depths):
    # Integer test height budget: logarithms only order the integer products.
    height = sum(d*p.bit_length() for p,d in depths.items())
    X = integer_nthroot(height**2,3)[0]+1
    levels = list(primerange(X+1, 2*X+1))
    residues = {}
    for p,d in depths.items():
        if d%p or d%(p*p) == 0:
            continue
        residues[p] = set().union(*(set(sqrt_mod(-k*(d//p),p,all_roots=True))
                                    for k in (1,2,4)))
        assert 0 not in residues[p] and len(residues[p]) <= 6
        assert residues[p] == {t for t in range(1,p)
                               if any((t*t+k*(d//p))%p==0 for k in (1,2,4))}
    score = {P:prod(p for p,r in residues.items() if P%p in r) for P in levels}
    # Independent order-of-summation identity for every prime's contribution.
    for p,r in residues.items():
        by_scores = sum(value%p==0 for value in score.values())
        by_progressions = sum(sum(P%p==a for P in levels) for a in r)
        assert by_scores == by_progressions <= len(r)*(X//p+1)
    best = min(levels,key=lambda P:(score[P],P))
    assert score[best]**len(levels) <= prod(score.values())
    print(f"{len(depths)} source places, {len(levels)} prime levels in ({X},{2*X}], "
          f"least score={score[best]} at P={best}")


if __name__ == "__main__":
    # Artificial supports check the combinatorial averaging, not geometric hypotheses.
    check_selection({p:p*(1+p%13) for p in primerange(307,540)})
    check_selection({p:(p*p if p%5==1 else p*(1+p%19)) for p in primerange(307,810)})
