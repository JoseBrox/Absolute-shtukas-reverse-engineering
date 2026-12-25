from fractions import Fraction as Q
from itertools import product

def mm(m,n):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*n)) for row in m)
def mv(m,v):
    return tuple(sum(x*y for x,y in zip(row,v)) for row in m)
def minus(m,n):
    return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(m,n))
def det(m):
    return m[0][0]*m[1][1]-m[0][1]*m[1][0]

one=((1,0),(0,1))
e=((1,1),(0,0))
f=((1,0),(0,0))
n=minus(e,f)
assert mm(f,e)==e and mm(e,f)==f and mm(n,n)==((0,0),(0,0))
assert mm(e,minus(one,f))==n and mv(n,(0,1))==(1,0)
assert mm(e,e)==e and mm(f,f)==f

raw=0
for h in range(1,9):
    m=3**h
    assert len({mv(n,(0,j))[0] % m for j in range(m)})==m
    assert 3*(m//3) % m==0 and (m//3) % m!=0
    raw+=1

rows=((1,1,1,0,1,0),(2,0,1,1,0,0),(0,0,1,0,3,1))
main=0
for p,r,w in product(range(-4,5),repeat=3):
    z=p+r
    assert mv(rows,(0,2*r,3*p,3*r,-p,w))==(2*z,3*z,w)
    main+=1
multi=0
for x,y,t in product(range(-3,4),repeat=3):
    for pi_a,pi_u in ((0,0),(0,1),(1,1)):
        y1,y2,y3=3*x,3*y,3*t
        A=pi_a*(-3*y1+2*y2)
        C=pi_u*y2-2*A
        D=(1-pi_u)*y2
        assert C%3==0
        E=-C//3
        B=y1-A-C-E
        assert pi_a*B==0 and mv(rows,(A,B,C,D,E,y3))==(y1,y2,y3)
        multi+=1

b=Q(1,48000)
mu=Q(9,10**13)*Q(1,256000)*(b/500)**2
s=mu/100
eps=s/100
assert eps<b/100 and b/12-b/50>Q(5,4)*s
assert eps+Q(5,4)*s<2*s
assert Q(1,6)+Q(1,3)<1
assert mu-Q(44,5)*s == (1-Q(44,500))*mu > 0

forms=0
for a,b,c in product(range(1,8),range(1,8),range(-7,8)):
    gamma=a*b-c*c
    d=a+b+2*c
    assert 4*a*b>(d-a-b)**2 if gamma>0 else 4*a*b<=(d-a-b)**2
    if gamma<=0: continue
    e2=Q(a*b,gamma)
    f2=Q(a*d,gamma)
    diff2=Q(a*a,gamma)
    assert e2==1+Q(c*c,gamma) and f2==1+Q((a+c)**2,gamma)
    assert max(e2-1,f2-1)>=diff2/4
    h_e=d-a-b
    h_f=b-a-d
    assert h_e+h_f==-2*a and max(abs(h_e),abs(h_f))>=a
    forms+=1
for a in range(1,8):
    b=a
    c=-Q(a,2)
    d=a+b+2*c
    assert d-a-b==b-a-d==-a and a*b-c*c>0
for ae,be,af,df in product(range(1,7),repeat=4):
    de=ae+be; bf=af+df
    assert (de-df)-(be-bf)==ae+af

blocks=0
for j in range(-18,19):
    sh=((1,-j),(0,1))
    shT=tuple(zip(*sh))
    gram=mm(shT,sh)
    assert det(sh)==det(gram)==1
    assert gram[0][0]+gram[1][1]==2+j*j
    blocks+=1
# At unit j, characteristic x²-3x+1 has root (3+sqrt(5))/2=phi².
# Evaluate at x=(3,1)/2 in Q(sqrt(5)) exactly.
x=(Q(3,2),Q(1,2))
square=(x[0]**2+5*x[1]**2,2*x[0]*x[1])
assert (square[0]-3*x[0]+1,square[1]-3*x[1])==(0,0)

print(f"actual restricted arrows, unit clock at 3: {raw} depths")
print(f"literal three-row synthesis: {main} controls; fully independent triple: {multi}")
print(f"fixed margins/extra neck; exact positive gram: {forms} controls")
print(f"separate orthogonal norm residual: 1296 controls; shear blocks: {blocks}")
print("signed normalized/native existence and supplied word metric intentionally not simulated")
