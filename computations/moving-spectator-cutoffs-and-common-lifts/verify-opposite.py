from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random

# Exact normalized constants and the analytical W mean-bracket controls.
b=F(1,48000)
mu=F(9,10**13)/256000*(b/500)**2
s=mu/100
lam=s/100
assert 0<6*lam < b
assert (F(12,5)-F(7,6)-4*b)/(F(1,3)+2*b)>F(18,5)
assert (3-F(7,6)+4*b)/(F(1,3)-2*b)<6
assert (F(3,80))/(F(1,3)-2*b)<F(3,25)
assert F(3,25)+F(1,4)<F(3,5)
assert s-6*lam-lam/32>0 and s-lam-lam/32>0

# True reading changes relative to each physical baseline, in units lambda.
# a signed shifts use the separate certified derivative spacings above.
u_t_c=((-1,-1,3),(1,1,-3),(0,0,F(1,4)))
active_lo,active_hi=F(1,8)-F(1,64),F(1,8)+F(1,64)
spectator_margin=F(1,32)
for j,(u,t,c) in enumerate(u_t_c):
    signed_plus_terminal_minus=t+c-3
    assert signed_plus_terminal_minus+spectator_margin<active_lo
    signed_minus_terminal_minus=c+u+2*t
    if j<2:
        assert signed_minus_terminal_minus==0
        assert signed_minus_terminal_minus+spectator_margin<active_lo
    else:
        assert signed_minus_terminal_minus==F(1,4)
        assert signed_minus_terminal_minus-spectator_margin>active_hi

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
assert tuple(c[1] for c in R)==(2,0,1,1,0,0)
assert tuple(c[2] for c in R)==(0,0,1,0,3,1)
assert {i for i,c in enumerate(R) if c[1]}=={0,2,3}
assert {i for i,c in enumerate(R) if c[2]}=={2,4,5}

# Independent finite labelled slot fixture: readout algebra only, not a
# purported common scalar realization of the W frames.
# A reading is (a,u,t,tau), with genuinely varying strictly positive tau.
base=((7,16,25,1),(8,18,26,3),(9,17,28,2),(8,18,29,1),
      (7,17,27,3),(9,16,29,1),(8,16,27,2))
rng=Random(58)
families=[base]
families += [tuple(rng.sample(base,k)) for k in (3,4,5,6) for _ in range(3)]
def pairs(rs,signed):
    if signed:
        return [(min(rs,key=lambda r:r[j]-r[3]),max(rs,key=lambda r:r[j]+r[3]))
                for j in range(3)]
    return [(min(rs,key=lambda r:r[j]),max(rs,key=lambda r:r[j]))
            for j in range(3)]
def ids(j,rs):
    return tuple(i for i in range(6)
                 if all((j<=r[i//2]-r[3]) if i%2==0 else (j>=r[i//2]+r[3])
                        for r in rs))
@lru_cache(maxsize=None)
def output_for_slots(ii,m):
    return {tuple(sum(R[k][i]*x for k,x in zip(ii,vals))%m for i in range(3))
            for vals in product(range(m), repeat=len(ii))}
def outputs(j,rs,m):
    return output_for_slots(ids(j,rs),m)
checks=0
for rs in families:
    si=pairs(rs,True)
    ra=pairs(rs,False)
    for m in (2,3,4,7,9):
        for j in range(3,34):
            full=outputs(j,rs,m)
            assert full==set.intersection(*(outputs(j,p,m) for p in si))
            # Stronger-premise guard: raw pairs AND all individual images.
            augmented=[outputs(j,p,m) for p in ra]+[outputs(j,(r,),m) for r in rs]
            assert full==set.intersection(*augmented)
            checks+=1
print("exact W derivative, opposite-marker rosters, and moving rail thresholds passed")
print(f"{checks} signed-pair and raw-pair-plus-individual finite output controls passed")
