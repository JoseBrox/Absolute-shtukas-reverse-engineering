#!/usr/bin/env python3
"""CP-H10 exact tests of the conductor-pair deformation and output-specific maps.
No computation of a higher supported complex or general period bound.
Python standard library; all checks integer or rational.
"""
from fractions import Fraction as F
from math import gcd, prod, comb
from itertools import combinations


def ceil_div(a,b):
    return -((-a)//b)


def check_deformation():
    cases=relations=transitions=0
    for m in range(2,31):
        for j in range(m+1):
            theta=F(j,m)
            for i in range(1,13):
                # E_l has root grade l*j; u_l=E_l-z^(m-j)E_(l+1).
                # Each old relation is z^j*u_l; its free image is zero.
                lengths=[]
                for l in range(i):
                    assert (l*j-(m-j)-(l+1)*j)%m==0
                    # Graded change: z^(m-j)*E_(l+1) has grade l*j.
                    assert ((m-j)+(l+1)*j-l*j)%m==0
                    # Exponents in the ambient map are m(i-l)+j*l.
                    assert m*(i-l)+j*l==(m-j)+m*(i-l-1)+j*(l+1)
                    lengths.append(sum((a+l*j)%m==0 for a in range(j)))
                    relations+=1
                c=ceil_div(i*j,m)
                assert sum(lengths)==c
                assert i*theta==F(i*j,m)
                # Coarse and normalized root torsion cancel the free index.
                assert -c+sum(lengths)==0
                assert -i*theta+F(i*j,m)==0
                cases+=1
            for J in range(j+1,m+1):
                # From specialization J to j: E_l -> z^(l*(J-j)) E_l.
                # Relation and torsion maps commute with the presentation.
                for l in range(8):
                    assert J+l*(J-j)==j+(l+1)*(J-j)
                    assert m-J+(l+1)*(J-j)==m-j+l*(J-j)
                    assert (l*j+l*(J-j)-l*J)%m==0
                    assert J+l*(J-j)>=j
                    transitions+=1
    print('deformation blocks',cases,'graded relation checks',relations,'transition checks',transitions)


def check_rows():
    count=0
    for p in (2,3,5,7):
        for m in range(2,13):
            for j in range(1,m):
                for k in range(1,9):
                    g=[ceil_div(i*j,m) for i in range(k+1)]
                    for d in (1,2,3):
                        t=p**d*13
                        delta=g[k]-g[k-1]
                        assert delta in (0,1)
                        # Column i, polynomial in the actual section difference t.
                        even=[];odd=[];minus=[];plus=[]
                        for i in range(k+1):
                            r=k-i
                            num=p**g[i]*t**r
                            den=p**g[k]
                            assert num%den==0
                            plus.append((-1)**r*(num//den));minus.append(num//den)
                            if r%2==0:
                                even.append(num//den);odd.append(0)
                            else:
                                num2=p**g[i]*t**(r-1)
                                den2=p**g[k-1]
                                assert num2%den2==0
                                even.append(0);odd.append(num2//den2)
                        assert (even[k],odd[k],even[k-1],odd[k-1])==(1,0,0,1)
                        scale=t//p**delta
                        assert scale*p**delta==t
                        assert all(plus[i]==even[i]-scale*odd[i] and minus[i]==even[i]+scale*odd[i] for i in range(k+1))
                        minors=[abs(plus[i]*minus[l]-plus[l]*minus[i]) for i,l in combinations(range(k+1),2)]
                        assert gcd(*minors)==2*scale
                        # Native relative map a has z-exponent m*d-j.
                        assert m*d-j>=0 and ceil_div(m*d-j,m)==d
                        count+=1
    print('actual monomial row / divided-output / Smith checks',count)


def check_root_valuation():
    cases=0
    for k in range(1,17):
        for m in range(2,41):
            for j in range(1,m):
                t=F(j,m)
                for D in range(1,k+1):
                    rho=min(F(ceil_div(e*j,m),e) for e in range(1,D+1))
                    assert rho>=t and rho>=F(1,D)
                    if t>1-F(1,k):assert rho==1
                    # Each possible lower valuation v(r)<theta makes
                    # r^k uniquely lowest in the monic polynomial.
                    for e in range(1,D+1):
                        v=F(ceil_div(e*j,m)-1,e)
                        assert v<t
                        assert all(ceil_div(i*j,m)+(k-i)*v>k*v for i in range(1,k+1))
                    cases+=1
    print('root-valuation/discrete-threshold checks',cases)


def actual_sample():
    # CP-H09 actual certified rational semistable curve and minimal splitting.
    L,R,H=121,48234375,48234496
    N=2*3*5*7*11*23
    assert L+R==H and gcd(L,R)==1
    # Verify the exact minimal equation and node congruences, independently of
    # the archived numerical Hodge certificate. Its minimizing defect and
    # height enclosures are used as pinned CP-H09 inputs, not recalculated here.
    a,b=-L,H;c=a+b
    a2=(b-a-1)//4;a4=-a*b//16
    assert (1,a2,0,a4,0)==(1,12058654,0,364773376,0)
    Delta=(a*b*c)**2//256;c4=(1+4*a2)**2-48*a4
    assert c4==a*a+a*b+b*b and gcd(c4,Delta)==1
    t=N;lift=766084
    for p in (2,3,5,7,11,23):
        X=0 if p==2 or a*b%p==0 else a*pow(4,-1,p)%p
        Y=0 if p==2 else -X*pow(2,-1,p)%p
        assert (Y*Y+X*Y-X**3-a2*X**2-a4*X)%p==0
        assert (Y-3*X**2-2*a2*X-a4)%p==0 and (2*Y+X)%p==0
        assert (lift+X)%p==0
    # From CP-H09/output.txt exact e^(2h), inverse norm enclosures.
    E2h=(F('244975.801309'),F('244975.801310'))
    inv=(F('5.121236941446'),F('5.121236941447'))
    assert E2h[0]>N
    print('actual strict-deficit model', (1,a2,0,a4,0), 'N',N,'lift',lift)
    for theta in (F(1,5),F(1,2),F(4,5)):
        m,j=theta.denominator,theta.numerator
        g=[ceil_div(i*j,m) for i in range(5)]
        d=g[-1]-g[-2];index=2*N//N**d
        # Cost product from separately optimal finite coarse and real norms.
        lo,hi=index*inv[0],index*inv[1]
        print('theta',theta,'coarse exponents',g,'torsion length',sum(g),
              'coarse index',index,'root index factor 2*N^',1-theta,
              'base clearing',2*N,'coarse-local cost interval',str(lo),str(hi))


if __name__=='__main__':
    check_deformation();check_rows();check_root_valuation();actual_sample()
