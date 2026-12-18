"""Exact richer-grid and arbitrary-local-phase obstruction certificates."""
from itertools import product
from fractions import Fraction as F
from check_crossed_two_thresholds import H,p_lo,p_hi,unnormalized_mass

X0=(F(-2915,1000),F(-2619,1000),F(-2431,1000),F(-2322,1000),F(-93,200),
    F(-67,250),F(243,200),F(51,40))
Y0=(F(-3),F(-1,4),F(3,4),F(3))
EXPECTED=(
   (1,8,8,8),(2,16,16,16),(3,24,24,24),(4,32,32,32),
   (16,272,344,392),(16,306,397,456),(16,468,653,813),(16,468,654,820))
for i,x in enumerate(X0):
    for j,y in enumerate(Y0):
        for orientation in (False,True):
            assert sum(unnormalized_mass(k,x,y,orientation) for k in (2,4))==EXPECTED[i][j]

atoms=sorted(set((a,b+h) for a,b,h in product((-2,0,2),(-1,1),H)),
             key=lambda v:v[0]*p_lo+v[1])
def bounds(v):
    a,b=v
    return min(a*p_lo+b,a*p_hi+b),max(a*p_lo+b,a*p_hi+b)
assert all(bounds(v)[1]<bounds(w)[0] for v,w in zip(atoms,atoms[1:]))
XALL=[(bounds(v)[1]+bounds(w)[0])/2 for v,w in zip(atoms,atoms[1:])]
def diff(x,y):
    return sum(unnormalized_mass(k,x,y,True)-unnormalized_mass(k,x,y,False) for k in (2,4))
eligible=tuple(i for i,x in enumerate(XALL) if diff(x,F(-1,4))==diff(x,F(3,4))==0)
assert eligible==(0,1,2,3,36,41,75,76)
assert (F(51,40)>bounds(atoms[76])[1]>F(243,200)
        and atoms[76]==(2,F(461,1000)))

def frechet_bounds(x,y,lo_orientation):
    """Doubled old counts. Independent optimizations in every exterior block."""
    bot=top=0
    for s in (-2,0,2):
        active=[(a,b) for a,b in product((-1,1),repeat=2) if a+b==s]
        for a0,b0,z in product((-1,1),(-1,1),(-F(1,2),F(1,2))):
            y0=a0+F(b0,2)+z+F(s,2)
            bcount=sum(y0+t<=y for t in (-F(1,2),F(1,2)))
            dims=[]
            for a,b in active:
                vis=b if lo_orientation else b0
                N=0
                for h in H:
                    w=tuple(p*(a+a0)+vis+h for p in (p_lo,p_hi))
                    assert max(w)<x or min(w)>x
                    N+=max(w)<x
                dims.append(N)
            if s==0 and bcount==1:
                bot+=2*max(0,sum(dims)-len(H))
                top+=2*min(dims)
            else:
                bot+=bcount*sum(dims)
                top+=bcount*sum(dims)
    return bot,top

assert [(frechet_bounds(F(-93,200),F(y),True)[1],
         frechet_bounds(F(-93,200),F(y),False)[0]) for y in (-2,-1,2)]==[(70,75),(166,177),(380,386)]
assert frechet_bounds(F(-3),F(-2),True)==(4,4)
assert frechet_bounds(F(-3),F(-2),False)==(3,3)
print("8-by-4 common table, denominator 1024:",EXPECTED)
print("all compatible interior X classes at fixed legacy mix:",eligible)
print("arbitrary localized GL upper gaps in doubled old counts:",(-5,-11,-6))
print("extreme witness fixed gap in doubled old counts:",1)
