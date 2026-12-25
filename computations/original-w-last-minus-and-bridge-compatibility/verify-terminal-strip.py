#!/usr/bin/env python3
"""Exact AP27FX companion controls; finite groups are algebra checks only."""
from fractions import Fraction as Q
from itertools import product

r=Q(1,192000000)
kap=Q(1,16)
theta_max=r/16384
assert Q(9,100)*(5*r-r/8) > Q(23,60)*2*kap*r/8
assert 2*r-2*theta_max-kap*r/Q(8*9)>0
geometry=0
# Check the actual EX affine endpoint order and which collar changes, at
# rational controls strictly inside the admissible drift. The proof uses
# the whole interval inequalities above, not sampled compensation.
for n in range(9,41):
    for omega in (r/32,r/16,3*r/32):
        for i in range(n//2-1):
            s=i*omega/n
            s_next=(i+1)*omega/n
            for theta in (-theta_max,Q(0),theta_max):
                tau=-r+theta
                li=(-5*r/2+s,kap*s)
                ri=(5*r/2+s,-kap*s)
                ln=(-5*r/2+s_next,kap*s_next)
                rn=(5*r/2+s_next,-kap*s_next)
                def ends(vertices):
                    return (min(x[0] for x in vertices)-tau,
                        max(x[0] for x in vertices)+tau,
                        min(x[1] for x in vertices)-tau,
                        max(x[1] for x in vertices)+tau)
                a,b,e,f=ends((li,ri))
                aa,bb,ee,ff=ends((li,ri,ln))
                assert (a,b,e)==(aa,bb,ee) and a<b and f<ff<e
                assert ff-f==kap*omega/n
                aba=ends((ri,ln))
                assert aba[0]-a==omega/n and aba[1:]==(b,e,ff)
                assert ends((ri,ln,rn))==ends((ln,rn))
                geometry+=1
print(f"{geometry} exact controls of the genuine EX adjacent outer endpoint/strip geometry.")

columns=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
hom=0
for mod in (2,3,4,7,9,27):
    for u,k in product(range(mod),repeat=2):
        x=(3*u,u-k,-6*u,0,k+2*u,-3*k)
        assert tuple(sum(c[j]*v for c,v in zip(columns,x))%mod for j in range(3))==(0,0,0)
        hom+=1
print(f"{hom} exact homogeneous correction row controls with the literal six W columns.")

checks=0
hrows=((0,0),(1,0),(0,1),(1,1),(1,2),(2,0),(0,2))
for mod in (2,3,4,7,9,27):
    S={3*x%mod for x in range(mod)}
    paid=set(product(S,repeat=2))
    DT={(x,0) for x in S}; BT={(0,y) for y in S}
    for hb,ho in product(hrows,repeat=2):
        def row(r,z): return (r[0]*z[0]+r[1]*z[1])%mod
        def H(z): return row(hb,z),row(ho,z)
        N={z for z in paid if row(ho,z)==0}
        K={z for z in paid if H(z)==(0,0)}
        Kp=N&BT
        assert {z for z in N if not z[0]}==Kp
        JN={z[0] for z in N}; JK={z[0] for z in K}
        HBT={H(z) for z in BT}; OBT={row(ho,z) for z in BT}
        neutral={( (x+a)%mod,(y+b)%mod ) for (x,y) in K for (a,b) in Kp}
        assert len(N)*len(JK)==len(JN)*len(neutral)
        HN={H(z) for z in N}; HKp={H(z) for z in Kp}
        assert len(JN)*len(HKp)==len(HN)*len(JK)
        assert {d for d,_ in DT if H((d,0)) in HBT}==JK
        assert {d for d,_ in DT if row(ho,(d,0)) in OBT}==JN
        if mod==3:
            assert N==K==Kp=={(0,0)} and JN==JK=={0}
        checks+=1
print(f"{checks} exact split-module paid neutral and projected quotient controls; no native nonzero class simulated.")
