from fractions import Fraction as Q
from itertools import product

# Literal source (1) through the three actual DJ rows.
cols=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
for z,p,q in product(range(-4,5),repeat=3):
    s=(-3*p,z-q,6*p,0,-z-2*p,3*z)
    y=tuple(sum(a*c[i] for a,c in zip(s,cols)) for i in range(3))
    assert y==(p-q,0,0)

# One neutral and one orthogonal output direction, pure symbolic block test.
# The symbols q0,D,S_N,C in the proof stand for actual supplied Gram data.
# These exercises do not realize them as original W matrices.
vals=map(Q,[-2,-1,0,1,2])
for s,c in product(tuple(vals),repeat=2):
    target00=1+s*s+c*c
    assert target00-s*s==1+c*c
    for A,D,x,r in product((Q(1,2),Q(1),Q(3)),repeat=4):
        # least difference in conditional strip is r = v-Su
        v=s*x+r
        normal=A*x*x+(v-s*x)**2/D
        assert normal==A*x*x+r*r/D
        det_least=A/D
        assert (1+c*c)/det_least==D*(1+c*c)/A

# Cross multiplication of fully normalized coarea along three same-residue probes.
for depth,n0 in product(range(1,8),(-3,0,2)):
    d=3**depth
    xs=[n0+d*i for i in range(3)]
    assert len({n%d for n in xs})==1
    assert (xs[1]-xs[0])*(xs[2]-xs[0])*(xs[2]-xs[1])==2*d**3
    for g0,g1,g2,q0,q1,q2 in product((0,1,2,3),repeat=6):
        if not (g2 and q2 and g0*g2>g1*g1 and q0*q2>q1*q1):
            continue
        r=[Q(g0+2*g1*n+g2*n*n,q0+2*q1*n+q2*n*n) for n in xs]
        assert (r[0]==r[1]==r[2])==(q0*g2==q2*g0 and q1*g2==q2*g1)
for h,u in product(range(1,7),(1,2,4,5,7,8)):
    mod=3**h
    assert len({3*u*n%mod for n in range(mod)})==3**(h-1)
print("literal DJ full-output face and paid coefficient-three identities pass")
print("same-form normal and target tilt arithmetic passes; no supplied Gram evaluated")
print("three same-residue probes detect exactly the scalar proportionality condition")
