from fractions import Fraction as Q
from itertools import product

s=Q(1,48000*100000*100)
zeta=Q(49,8)*s
w=Q('.2')
tau_max=Q(5,4)*s
g=lambda v:Q('.796')+Q('.398')*v*v-Q('.796')*v**4/24
assert Q(7,44)>Q('.398')**2
def mean(a,u,t):
    return sum(map(g,(Q(a),Q(u),Q(t))))/3
assert mean('.42','.70','.95') == Q(1785847428121,1800000000000)
help_gap=mean('.42','.70','.95')+Q('.42')-2*Q('.70')-Q('.01')
assert help_gap==Q(3847428121,1800000000000)
assert help_gap-tau_max/19>Q('.002')
assert mean('.42','.66','.98')==Q(111596174603,112500000000)
assert mean('.42','.66','.98')-Q('.98')-Q('.01')-tau_max/19>Q('.0019')
assert Q('.79')+Q('.08')*(Q('.42')**2+Q('.66')**2+Q('.95')**2) == Q('.91116')
assert Q('.91116')-Q('.01')-Q('.70')-Q(7,4)*s/19 > Q('.20')
assert Q('.98')-Q('.2')-Q('.42')==Q('.36')
assert 2*Q('.20')+Q('.42')+Q('.66')==Q('1.48')
assert Q('.32')-w+zeta<Q('.121')
assert w+2*Q('.20')-Q('.32')-zeta>Q('.279')
assert Q('.279')+2*Q('1.48')-Q('.36')==Q('2.879')
assert 2*Q('-.35')+Q('.95')==Q('.25')
assert Q('.95')-Q('.5')==Q('.45')
assert Q('.035')+Q('.076')-2*Q('.064')==Q('-.017')
assert Q('.035')+2*Q('.076')-3*Q('.064')==Q('-.005')
for N in (20,33,99,601):
    # m,u from one helper and N-4 literal variable baselines,
    # after subtraction of N-1 literal reference baselines.
    assert 1+N-4-(N-1)==-2 and N-4-(N-1)==-3
print("exact compensated helper no-bonus and true disjoint earlier k strips")

B,A,C,D,E,G=(1,2,0),(1,1,1),(1,0,3),(1,0,0),(0,1,0),(0,0,1)
cols=(B,A,C,D,E,G)
dot=lambda u,v:sum(x*y for x,y in zip(u,v))
def mixed(c,p,prho):
    return dot(c,p),dot(c,prho)
helper=tuple(mixed(c,(-3,2,0),(0,0,1)) for c in cols)
assert helper==((1,0),(-1,1),(-3,3),(-3,0),(2,0),(0,1))
high=tuple(mixed(c,(6,-3,0),(0,0,-2)) for c in cols)
assert high==((0,0),(3,-2),(6,-6),(6,0),(-3,0),(0,-2))
low=tuple(mixed(c,(0,0,0),(0,0,1)) for c in cols)
assert low==((0,0),(0,1),(0,3),(0,0),(0,0),(0,1))
assert tuple(dot((-2,1,1),c) for c in cols)==(0,0,1,-2,1,1)
assert sum(helper[0])==sum(high[1])==sum(low[1])==1
assert all(-3*b+6*a-e==2*c for b,a,e,c in zip(B,A,D,C))
assert tuple(b-e for b,e in zip(B,D))==tuple(2*x for x in E)

pair=(1,2,3,1,2,3)
gated=0
for roster,mode in [((1,2,5),'low'),((1,2,3,4,5),'high')]:
    for n in range(1,6):
        for v in product(roster,repeat=n):
            for l,k in product(range(6),(2,3,4,5)):
                n1=(pair[l]==1)+(pair[k]==1)+sum(pair[z]==1 for z in v)
                n3=1+(pair[l]==3)+(pair[k]==3)+sum(pair[z]==3 for z in v)
                upper=Q('.035')+n1*Q('.076')-n3*Q('.064')
                if upper<0: continue
                if mode=='low':
                    assert pair[l]!=3 and k in (3,4)
                    assert sum(pair[z]==3 for z in v) <= (k==3)
                    gated+=1
                elif l==2:  # exceptional helper 3+
                    count=v.count(3)  # all variable pair1 = literal 1-
                    if k==2: assert count>=3
                    else:
                        assert count>=1 and Q('.36')-count*Q('1.48')<-1
                    gated+=1
                elif k==2:
                    assert v.count(3)>=1
                    gated+=1
print(f"all six original ordered helper rows; double- and triple-pair3 ledgers: {gated} finite checks")

residues=0
for p,h in product((2,3,5,7),(1,2,3)):
    mod=p**h
    for v in range(mod):
        criterion=2*v%mod==0
        assert criterion == (v==0 if p!=2 else v%(mod//2)==0)
        assert all((-3*b+6*a-e)*v%mod==0 for b,a,e in zip(B,A,D))==criterion
        assert all((b-e)*v%mod==0 for b,e in zip(B,D))==criterion
        residues+=1
print(f"literal full-output signed repair and exact native dyadic criterion: {residues} residue controls")
