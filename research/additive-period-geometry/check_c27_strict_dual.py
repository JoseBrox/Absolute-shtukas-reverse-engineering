"""AP135. Strict selection on one actual dual octic cocycle and the primal local space."""
from itertools import product
from math import comb

from check_c26_primal import (
    ODD, UNITS, bits, dot, equations, local_basis, local_two, loc_odd,
    odd_conditions, rref, symbol,
)
from check_c26_fine_filtration import kernel, intersection_dimension, squareclass
from check_c27_fine_eight import dual_base, scalar_pair, root_mod
from check_c27_fine_pairing import allowed


RADICANDS=(1,14,76755,6,25585)
PRIMITIVES={
    3: (4,6,12,4,0), 5: (3,1,14,2,0), 7: (0,4,13,6,0),
    17: (4,0,5,0,0), 43: (7,5,6,0,0),
}


def strict_octic():
    for p in ODD:
        start=dual_base(p,False)
        middle=scalar_pair(p,3,-119,2,True)
        binary=[scalar_pair(p,j,d,1,True) for j,d in enumerate(RADICANDS)]
        target=[2*(x+2*y+4*sum(z))%16 for x,y,z in zip(start,middle,zip(*binary))]
        v=PRIMITIVES[p]
        inertia=[sum(comb(i,j)*(-2)**(i-j)*v[j] for j in range(i))%16 for i in range(5)]
        frobenius=[((pow(p**(4-j),-1,16)-1)*v[j])%16 for j in range(5)]
        assert target==inertia+frobenius,(p,target,inertia,frobenius)
    sd=1753
    assert (sd*sd-25585)%8192==0
    norm_sign=local_two(215+sd)
    root=root_mod(-119*sd,32)
    dyadic=[local_two(d) ^ (norm_sign if j in (1,2) else 0)
            ^ (local_two(root) if j==3 else 0) for j,d in enumerate(RADICANDS)]
    assert dyadic==[0,local_two(10),0,local_two(-10),0]
    assert all(RADICANDS[j]>0 for j in (0,2,4))
    assert [rref(k for k in range(16) if allowed(k,l,3-l)) for l in (1,2)]==[
        rref([1,2,4,8]),rref([1,14]),
    ]


def local_lift_column(j,d):
    checks=[]
    for p in ODD:
        n,f=loc_odd(d,p)
        if p==5:
            f^=n
        coeff=local_basis(j,p,False)
        for t in odd_conditions(p,True):
            x,y=t&31,t>>5
            checks.append(n*dot(coeff,y)+f*dot(coeff,x)+n*((p-1)//2)*dot(coeff,x))
    for k in (1,3):
        checks.extend(int(j==k)*symbol(d,a,2) for a in (-1,10))
    checks.extend(int(j==k and d<0) for k in (1,3))
    return bits(checks)


def primal_local():
    pairs=list(product(range(5),UNITS))
    cols=[local_lift_column(j,d) for j,d in pairs]
    rows=equations(cols)
    basis=kernel(rows,35)
    even=[1<<i for i,(j,_) in enumerate(pairs) if j%2==0]
    assert len(rows)==17 and len(basis)==18
    assert intersection_dimension(basis,even)==18
    assert equations([c for (j,_),c in zip(pairs,cols) if j%2==0])==[0x3100,0x0e00,0x70000]
    j3=[1<<(j*7+k) for j in (0,4) for k in range(7)]
    j3.extend(squareclass(d)<<14 for d in (-1,15,714,86))
    assert intersection_dimension(basis,j3)==17
    local_only=squareclass(21)<<14
    assert len(rref(basis+[local_only]))==18
    assert len(rref(j3+[local_only]))==19


if __name__=='__main__':
    strict_octic()
    primal_local()
    print('The dual positive octic class is strict at modulus 16; S4(L)=K(L)[8].')
    print('The everywhere locally integral primal residual subspace has dimension 18.')
