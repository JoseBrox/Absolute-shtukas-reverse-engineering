from fractions import Fraction as Q
from itertools import product

s=Q(1,48000*100000*100)
assert s/8<2*Q('.66')
assert (2-Q(4,19))*Q(3,4)+Q(47,8)>0
a,u,t=map(Q,('.4309','.6743','.9677'))
def g(v):
    return 2*Q('.39894')*(1+v**2/2-v**4/24+v**6/240-v**8/2688)
lower=Q(4,3)*(g(a)+g(u)+g(t))+3*u-4*t-a-Q('.261')
assert lower==Q(809004478777210821387895567363416823751,
                560000000000000000000000000000000000000)
assert lower>Q('1.44465')
for n in (20,33,99,601):
    # Right baseline counting: N-3 original F instances, one is helper.
    assert n-3-(n-1)==-2 and n-4-(n-1)==-3
    d=2+2+2*(n-3)+2*n+1
    assert d==4*n-1
    assert d+2==4*n+1
print("literal minus gate, true third-complement cutoff, and exact 1.44465 bound")

def fixture_matrix(d):
    m=[[1,-1,0,0]+[0]*d,[1,0,-1,-1]+[0]*d]
    for i in range(d):
        m.append([0,0,1,0]+[-int(i==j) for j in range(d)])
    return m

def det_bareiss(a):
    a=[row[:] for row in a]
    n=len(a)
    up=1
    for i in range(n-1):
        p=a[i][i]
        assert p!=0
        for j in range(i+1,n):
            for k in range(i+1,n):
                num=a[j][k]*p-a[j][i]*a[i][k]
                assert num%up==0
                a[j][k]=num//up
        for j in range(i+1,n): a[j][i]=0
        up=p
    return a[-1][-1]
for d in range(16):
    M=fixture_matrix(d)
    R=[[int(i==j)+sum(a*b for a,b in zip(u,v)) for j,v in enumerate(M)]
                                               for i,u in enumerate(M)]
    D=det_bareiss(R)
    assert D==2**d*(4*d+11)
    assert D*2**(len(M)+len(M[0]))==2**(3*d+6)*(4*d+11)
assert 2**6*11==704
print("actual witness-row integer determinant and normalized-depth cost constants")

checks=0
for p,h in product((2,3,5,7),(1,2,3)):
    n=p**h
    rows=fixture_matrix(6)
    for x3 in range(n):
        x1=(2*x3+1)%n
        x4=(x1-x3)%n
        t=(x1,x1,x3,x4)+6*(x3,)
        assert all(sum(a*b for a,b in zip(row,t))%n==0 for row in rows)
        u=list(t)
        u[4]+=1
        assert sum(a*b for a,b in zip(rows[2],u))%n!=0
        checks+=1
print(f"original named cylinder equation controls: {checks} exact residue cases")
