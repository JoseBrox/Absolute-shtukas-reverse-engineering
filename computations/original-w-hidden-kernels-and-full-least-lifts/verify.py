from fractions import Fraction as Q
from itertools import product, combinations

b1,e1,b2,e2,b3,e3=(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)
basis=(b2,b1,e2)
duals=lambda v:(v[2],v[0]-v[2],v[1]-2*v[0]+v[2])
assert tuple(duals(v) for v in basis)==((1,0,0),(0,1,0),(0,0,1))
rhs=tuple(6*a-3*b-2*c for a,b,c in zip(b2,b1,b3))
assert rhs==e1
assert tuple(6*a-3*b for a,b in zip(b2,b1))==(3,0,6)
assert tuple(3*a-2*b+c for a,b,c in zip(b2,b1,e2))==b3
alt=(b2,b1,b3)
co=(6,-3,-2)
for i,j in product(range(3),repeat=2):
    assert e1[i]*e1[j]==sum(co[k]*co[l]*alt[k][i]*alt[l][j]
                             for k,l in product(range(3),repeat=2))

score_count=0
for n in (20,21,30,50,100,1000,10**18):
    for sites in (1,2):
        fluct=Q(sites,2*(n-1))
        lo=3-Q(1,4)-Q(5,4)-fluct
        hi=3+Q(1,4)-Q(3,4)+fluct
        assert Q(144,100)<lo<=hi<Q(256,100)<4
        if sites==1: assert Q(147,100)<lo<=hi<Q(253,100)
        score_count+=1
a_lo,a_hi,u_lo,u_hi,t_lo,t_hi=map(Q,(".42",".44",".66",".70",".95",".98"))
assert u_lo-a_hi==Q(".22")
assert 2*u_lo>Q("1.3")
assert t_lo-u_hi>0
assert Q(20,19)*(Q(".8")+t_hi)-u_lo<Q("1.22")
s=Q(1,48000*100000*100)
delta=100*s
assert s/2+delta<Q(".01")
assert Q(".09")<Q(".1")-s/2-delta and Q(".1")+s/2+delta<Q(".11")<u_lo-a_hi
assert Q("2.53")*s+2*delta<u_lo-a_hi
assert 4*Q("1.22")+2*u_hi+a_hi+Q("3.25")*s<8
assert 2*(u_hi-a_lo)==Q(".56") and 2*u_lo+2*a_lo>Q("2.15")
assert (Q(".95")+Q(".79"))/2==Q(".87")
assert Q(".87")-Q(".01")-(2*Q("1.04")-Q(".95"))==Q("-.27")
assert 2*Q("-.27")+Q(".95")==Q(".41")
assert Q(".035")+Q(".18")+Q(".10")==Q(".315")<Q(".41")<Q(".45")

norm_count=0
for key3,key1 in product(map(Q,("1/19","2/3","1","3/2","53")),repeat=2):
    m=45+4*key3+key1
    t=6/m
    value=(1-6*t)**2+9*t*t+4*key3*t*t+key1*t*t
    assert value==1-36/m and 0<value<1
    if key3==key1==1: assert value==Q(7,25)
    norm_count+=1
index_count=0
for n in (20,21,50):
    singles={tuple(1 if i==j else 0 for i in range(n-1)) for j in range(n-1)}
    pairs={tuple(1 if i in js else 0 for i in range(n-1))
           for js in combinations(range(n-1),2)}
    assert len(singles)==n-1 and len(pairs)==(n-1)*(n-2)//2 and not singles&pairs
    index_count+=len(singles)+len(pairs)
print(f"Exact original coefficient, right-basis and tensor null identities; {score_count} margin boxes.")
print(f"{norm_count} exact fixed-form strict-gap controls; {index_count} distinct hidden lost-word indices.")
print("Native score supports, one supplied norm and full realization were not simulated.")
