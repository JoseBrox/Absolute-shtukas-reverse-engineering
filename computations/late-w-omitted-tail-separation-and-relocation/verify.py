from fractions import Fraction as Q
from itertools import product
from random import Random
r=Random(270410)
right=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
left=((1,0),(0,1),(1,1),(1,2))
assert tuple(v[2] for v in right)==(0,0,1,0,3,1)
assert tuple(v[0] for v in left)==(1,0,1,1)
D23=Q(".0641")
assert Q(".035")<D23 and Q(".035")+D23<2*D23
assert Q(".79")-Q(".01")-Q(".70")>Q(".079")
s=Q(1,10**18);guard=4*s;beta=Q(".01")
assert Q("2.5")*s<guard and Q("2.5")*s<beta and Q("2.5")*s<Q(".079")
assert Q(".02")-Q("1.90")<0 and -Q("1.90")+Q(".32")<0
right_cases=0
for N in (20,21,30,50,100):
    for _ in range(120):
        t=Q(r.randrange(95001,98000),100000); u=Q(r.randrange(66001,70000),100000)
        t_delta=Q(r.randrange(100),100)*s
        X0=Q(r.randrange(7901,41300),100000)
        e0=-t-beta;b0=t+X0+3*s-e0
        T=t+2*beta
        flo=X0-s/(4*(N-1)); fhi=X0+s/(4*(N-1))
        elo=e0-s/8; ehi=e0+s/8; blo=b0-s/8; bhi=b0+s/8
        K=(N-1)*X0+s
        assert elo> -T and flo>0 and blo>Q("1.90")
        for a,b,rhs in product((elo,ehi),(blo,bhi),((N-2)*flo,(N-2)*fhi)):
            old=a+b-t+rhs-K
            assert Q("1.5")*s < old < Q("2.5")*s
            assert old+t_delta>0 and old-guard<0
            right_cases+=1
        g2=ehi+u;g3=ehi+t;g3m=T-t;dt=t-u
        assert g2<0 and g3<0 and g3m==Q(".02") and 0<dt<Q(".32")
        assert max(g3,g3m)-blo-fhi<0
        assert g2-blo-fhi+dt<0
        assert -T+bhi-t+(N-2)*fhi-K<0
        assert ehi+bhi-t+(N-3)*fhi-K<0

# Algebra check of the actual order, not a model of the original physical carriers.
# Earlier box span e1; common upper span e0,e1; terminal kernel spans
# e1+e2, e0+e3. Terminal projector fixes the upper span and kills its graph.
def rho(x): return (x[0]-x[3],x[1]-x[2],0,0)
def early_box(x):return (0,x[1],0,0)
def ordered(x):return early_box(rho(x))
assert ordered((0,1,0,0))==(0,1,0,0)
assert ordered((1,0,0,0))==(0,0,0,0)
for k in range(-19,20):
    assert ordered((k,0,0,k))==(0,0,0,0)
    assert ordered((0,k,k,0))==(0,0,0,0)
    assert early_box((0,k,k,0))==(0,k,0,0)
print(f"Exact original row weights and {right_cases} old/strict score corner checks.")
print("Ordered oblique reader control: terminal tail killed first, retained box fixed.")
print("No native score ranks, full word realization, or physical norm simulated.")
