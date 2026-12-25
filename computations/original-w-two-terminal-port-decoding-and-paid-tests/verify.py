from fractions import Fraction as Q
from itertools import product
from random import Random
r=Random(270413)

right=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
assert tuple(v[0] for v in right)==(1,1,1,0,1,0)
assert tuple(v[2] for v in right)==(0,0,1,0,3,1)
assert Q(".035")+Q(".086")-2*Q(".064")<0
assert Q(".035")+Q(".086")-Q(".064")<Q(".25")
assert Q(1)/(60*Q(".195"))<Q(".086")
assert 1+Q(3,5)+Q(9,50)/(1-Q(1,5))<2
s=Q(1,10**18); beta=eta=Q(".01")
assert Q(2)*s+Q(7,16)*s<4*s
assert 2*(beta-s/16)>Q(".019")
assert Q(".56")+2*Q(".32")+Q(".011")<Q("1.35")
rank_corner=0
for N in (20,21,30,50,100):
    for _ in range(120):
        th=[(Q(r.randrange(42001,44000),100000),
             Q(r.randrange(66001,70000),100000),
             Q(r.randrange(95001,98000),100000)) for i in range(4)]
        star=max(th,key=lambda z:z[0]+2*z[1]+2*z[2])
        a,u,t=star; c=a+2*u+2*t
        X=Q(r.randrange(7901,41300),100000)
        ell0=a+beta;b0=t+u+X-beta/2+3*s/2
        fmax=X+s/(4*(N-1));K=(N-1)*X+s
        bmin,bmax=b0-eta,b0+eta
        assert Q("1.67")<bmin<bmax<Q("2.2")
        assert bmin+fmax-(t-u)>Q("1.35")
        assert bmax-t-fmax-u<Q(".011")
        for sl,ss,sf in product((-1,1),repeat=3):
            ell=ell0+sl*s/16
            joint=2*b0+ss*s/8
            sumf=(N-3)*(X+sf*s/(4*(N-1)))
            for ai,ui,ti in th:
                full_minus=ell-ai+joint-2*ti+sumf+(N-3)*ui
                residual=full_minus-K-(N-1)*ui
                assert residual==2*s+c-(ai+2*ui+2*ti)+sl*s/16+ss*s/8+sf*(N-3)*s/(4*(N-1))
                assert residual>0
                rank_corner+=1
            base=ell-a+joint-2*t+sumf+(N-3)*u-K-(N-1)*u
            assert Q(25,16)*s<base<Q(39,16)*s<4*s
            assert base-2*(ell-a)<0
            assert base-fmax<0
            assert max(a-ell,ell-a,u-ell,t-ell)<Q(".56")
cases=0
for col,j,k,o in product((0,1,2,4),(2,4,5),(2,4,5),range(3)):
    cap={0:2,1:2,2:1,4:0}[col]
    total=(j in (4,5))+(k in (4,5))+o
    if total>cap:continue
    if j!=5 or k!=5:
        upper=Q(".56")+o*Q(".32")+sum(Q(".011") if p==5 else -Q("1.35") for p in (j,k))
        assert upper<0
    else:
        assert col in (0,1) and o==0
    cases+=1
assert (eta*s/4)/(s*s/64)==16*eta/s
print(f"Literal row and passive coefficients; {rank_corner} exact joint old/strict score corners.")
print(f"{cases} surviving left-budget two-port patterns: only double terminal ports can reach the old decoder.")
print("Native joint-strip ranks and inherited finite forms were not simulated.")
