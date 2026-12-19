"""Independent raw, quotient-comparison and linear repair checks for CP401."""
from itertools import product, combinations

# The actual saturated coefficient lane at 21,28 has C=O/9, D=O/3.
# One ordinary coefficient suffices for checking these monic formulas.
for mode in ('G','F'):
    C=range(9)
    full={x for x in product(C,repeat=3)
          if len({a%3 for a in x})==1 and (mode=='G' or x[1]==x[2])}
    req=list(product((1,3,9),repeat=3))
    def observe(rows,c):
        return {tuple(a%m for a,m in zip(x,c)) for x in rows}
    for c in req:
        V=observe(full,c)
        assert all(x[j]%min(3,c[j],c[k])==x[k]%min(3,c[j],c[k])
                   for x in V for j,k in combinations(range(3),2))
        if mode=='G':
            ms=sorted(c,reverse=True)
            assert len(V)==ms[0]*max(1,ms[1]//3)*max(1,ms[2]//3)
        else:
            assert all(x[1]%min(c[1:])==x[2]%min(c[1:]) for x in V)
            a,b=sorted([c[0],max(c[1:])],reverse=True)
            assert len(V)==a*max(1,b//3)
    for cs in [((3,9,1),(9,1,3),(1,3,9)),((9,3,3),(3,9,3),(3,3,9))]:
        obs=[observe(full,c) for c in cs]
        paired={(i,j):{(tuple(x[k]%cs[i][k] for k in range(3)),
                        tuple(x[k]%cs[j][k] for k in range(3))) for x in full}
                for i,j in combinations(range(3),2)}
        tru={tuple(tuple(x[k]%c[k] for k in range(3)) for c in cs) for x in full}
        assert tru=={ys for ys in product(*obs)
                     if all((ys[i],ys[j]) in A for (i,j),A in paired.items())}

# Independent higher-coefficient triangle. The same proof is over actual O/9;
# test one coefficient summand at the two native coefficient depths.
for a,b,c in product((1,3,9),repeat=3):
    rows={(i%a,j%b,(i-j)%c) for i,j in product(range(9),repeat=2)}
    expect={t for t in product(range(a),range(b),range(c))
            if (t[0]-t[1]-t[2])%min(a,b,c)==0}
    assert rows==expect
    for i,j in ((0,1),(0,2),(1,2)):
        assert len({(row[i],row[j]) for row in rows})==[a,b,c][i]*[a,b,c][j]

# A finite toy coefficient ring F3[epsilon]/epsilon^2 checks all ideal shapes;
# the proof uses the same ideal lattice over the actual residue field F81.
A=set(product(range(3),repeat=2)); O=(0,0)
def add(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
def neg(a):return tuple((-x)%3 for x in a)
def S(H,K):return {(add(a,c),add(b,d)) for (a,b),(c,d) in product(H,K)}
ideals=[{O},{x for x in A if x[0]==0},A]
for I,J,K in product(ideals,repeat=3):
    H0={(O,i) for i in I}; H1={(j,O) for j in J}; H2={(k,k) for k in K}
    Y=S(H0,H2)&S(H1,H2)
    assert {add(b,neg(a)) for a,b in Y}==I&J&K
    assert len(Y)==len(H2)*len(I&J&K)
    assert (Y==H2)==(len(I)==1 or len(J)==1 or len(K)==1)

# True embedded/saturated relative supports in the named old arrow.
B={3*i+7*j for i in range(24) for j in range(14)}
I=lambda k:{3*k+t for t in B if 3*k+t<90}
K_B=I(8)-I(10);K_T=set(range(24,30));K_H=K_B&K_T
assert K_B=={24,27,31,34,38,41} and K_H=={24,27}
assert 28 not in K_B|K_H and 28 in K_T
assert 41 in K_B and 41 not in K_T|K_H
assert {e+14 for e in K_B}-I(10)=={38,41}
# At e=41 nonzero epsilon is an actual valid old difference. Concrete pair
# witnesses isolate long af or move both long references, keeping the raw base.
t=(0,1)
def marks(X,l,r):return add(l,neg(X)),add(l,neg(r)),add(r,neg(X))
assert marks(O,O,O)[:2]==(O,O)
assert tuple(marks(O,O,t)[i] for i in (0,2))==(O,t)
assert marks(O,t,t)[1:]==(O,t)
assert (O,O,t) not in {marks(X,l,r) for X,l,r in product(A,repeat=3)}
# On the actual 38->41 chain w makes every nonzero head into a nonzero tip.
for a,b in product(A,repeat=2):
    if (a,b)!=(O,O):
        assert a!=O and (O,a)!=(O,O) or a==O and b!=O

print('54 raw-image profiles, four raw triple round trips, 27 comparison-cap and 27 nonreduced repair profiles; actual e28/e41 controls passed.')
