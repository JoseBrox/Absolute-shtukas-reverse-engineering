"""Conductor of the integral fourth-symmetric-power matrix order. Uses SymPy."""
from collections import Counter
from math import comb, prod
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

ELLIPTIC_GENERATORS = ((-1,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1),(1,0,2,1))


def fourth(g):
    a,b,c,d = g
    return Matrix(5,5,lambda i,j: sum(
        comb(4-j,s)*comb(j,t)*a**(4-j-s)*c**s*b**(j-t)*d**t
        for s in range(5-j) for t in range(j+1) if s+t==i))


def power_of_two(x):
    x=abs(int(x))
    assert x>0 and x&(x-1)==0
    return x.bit_length()-1


def order(precision):
    m=1<<precision
    generators=[fourth(g) for g in ELLIPTIC_GENERATORS]
    # The columns generate the current lattice; the row-major flattening is fixed.
    flat=lambda A:A.reshape(25,1)
    A=hermite_normal_form((m*Matrix.eye(25)).row_join(flat(Matrix.eye(5))),D=m**25)
    while True:
        index=prod(A[i,i] for i in range(25))
        basis=[A[:,k].reshape(5,5) for k in range(25)]
        new=hermite_normal_form(Matrix.hstack(A,*[flat(b*g)%m for b in basis
                                                    for g in generators]),D=index)
        if new==A:
            break
        assert prod(new[i,i] for i in range(25))<index
        A=new
    diag=smith_normal_form(A,domain=ZZ)
    smith=tuple(power_of_two(diag[i,i]) for i in range(25))
    assert Counter(smith)=={0:1,1:3,3:6,4:6,6:3,7:6}
    # For L dual, transpose converts a requested map e_t * q^t into q * e_t^t.
    inv=A.inv()
    exponents=[]
    for t in range(5):
        exponents.append(max(power_of_two(x.q) for j in range(5)
            for x in inv*flat(Matrix.eye(5)[:,j]*Matrix.eye(5)[t,:])))
    assert exponents==[7,5,6,5,7]
    return smith,exponents


def residual_check():
    units=(-1,2,3,5,7,17,43)
    def mask(n):
        return int(n<0)+sum((n%p==0)<<i for i,p in enumerate(units[1:],1))
    def span(generators):
        out={0}
        for g in generators:
            out|={x^g for x in out}
        return out
    inside=span(map(mask,(-1,2,1290,25585)))
    assert len(inside)==16
    pairs=((1,-1190),(-34,1),(1,-714),(-510,1))
    killed=[]
    for coefficients in range(16):
        a,b=0,0
        for i,(l,r) in enumerate(pairs):
            if coefficients>>i&1:
                a ^= mask(l); b ^= mask(r)
        if a in inside and b in inside:killed.append(coefficients)
    assert killed==[0,4]


if __name__=='__main__':
    residual_check()
    assert order(10) == order(14)
    print("Both exact HNF/Smith calculations give index 2^105, conductor 2^7, "
          "and matrix-unit exponents (7,5,6,5,7); division-kernel residual rank is three.")
