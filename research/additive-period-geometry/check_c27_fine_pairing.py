"""Finite strict dual groups needed for the primitive fine-boundary calculation."""
from check_c27_fine_eight import (
    ODD, bits, corrections, dyadic, local_remainder, local_two, null_test, prod,
    quotient, root_mod, rref, scalar_pair, squarefree,
)
from check_c26_fine_filtration import squareclass


DUAL_FINE = [
    (1,-15,1,1,1), (1,1,1,-15,1),
    (1,17,1,17,1), (1,17,1,-903,1),
]


def allowed(mask, level, padding):
    d=[squarefree(prod(row[j] for i,row in enumerate(DUAL_FINE) if mask&(1<<i))) for j in range(5)]
    out=0
    for p in ODD:
        pairs=[scalar_pair(p,j,a,2,True) for j,a in enumerate(d)]
        values=[sum(col) for col in zip(*pairs)]
        if level==1:
            diff=quotient(bits(x%2 for x in values),null_test(p,True,padding,1)[1])
        else:
            diff=local_remainder(p,values,True,padding,2)
        if diff is None:
            return False
        out=(out<<10)|diff
    if level==1:
        return out==0
    dyad=sum(dyadic(j,local_two(root_mod(a,32)),True) for j,a in enumerate(d))
    return quotient(((out<<15)|dyad)<<5,corrections(True,padding,2))==0


def main():
    for level,padding,want in [(1,1,[1,2,12]),(1,2,[1,2,4,8]),(2,1,[1,14])]:
        assert rref(k for k in range(16) if allowed(k,level,padding))==rref(want)
    assert (squareclass(17)&48).bit_count()%2==1  # nonzero CB73 nonlocal row
    print('Dual strict S2 has order 2^3, and S3=K(L)[4] has order 2^6.')
    print('Residual pairing with K(L)[2] and with K(L)[4] has ranks 1 and 2.')


if __name__=='__main__':
    main()
