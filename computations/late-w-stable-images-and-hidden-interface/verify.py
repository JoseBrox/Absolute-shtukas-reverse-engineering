from itertools import product
from random import Random
from fractions import Fraction as Q
r=Random(270407)
n=8
z=(0,)*n
def comb(mod,*terms):
    out=tuple(sum(k*v[j] for k,v in terms) for j in range(n))
    return out if mod is None else tuple(x%mod for x in out)
p=lambda x,k:x[:k]+(0,)*(n-k)
t=lambda x,k:(0,)*k+x[k:]
# Numerical arithmetic fixture only: three distinct paired splits of one carrier.
q0=(1,0,0,1,0,0,1,0)
q1=(0,1,-1,1,0,0,0,1)
def rngz(m):
    return comb(m,(r.randrange(m),q0),(r.randrange(m),q1))
def omega(m,v):
    return comb(m,(v[0],q0),(v[1],q1))
def forced(m,y):
    y1,y2,y3=y
    A=p(comb(m,(-3,y1),(2,y2)),3)
    C=comb(m,(1,p(y2,4)),(-2,A))
    D=t(y2,4)
    x=comb(m,(1,y1),(-1,A),(-1,C))
    assert comb(m,(3,p(x,3)),(1,p(C,3)))==z
    return A,C,D,x
def controls(m,y,E,A,C,D,x):
    y1,y2,y3=y
    B=comb(m,(1,x),(-1,E))
    assert p(B,3)==z
    assert comb(m,(3,E), (1,C))==z
    assert (comb(m,(1,A),(1,B),(1,C),(1,E)),
            comb(m,(2,A),(1,C),(1,D)),
            comb(m,(1,C),(3,E),(1,y3)))==y
    # Literal high split: A at first two grades, C first three; E fully high.
    Ah=p(A,2); Ch=p(C,3)
    qA,qE=omega(m,Ah),omega(m,E)
    assert qA==comb(m,(-3,y1),(2,y2))
    assert qE==comb(m,(-2,y1),(1,y2))
    assert comb(m,(1,qA),(-2,qE))==y1 and comb(m,(2,qA),(-3,qE))==y2
    hi=(comb(m,(1,Ah),(1,B),(1,Ch),(1,E)),
        comb(m,(2,Ah),(1,Ch),(1,D)),
        comb(m,(1,Ch),(3,E)))
    assert tuple(omega(m,v) for v in hi)==(y1,y2,z)
    return B
count=fail=nonunique=0
for mod in (2,3,4,5,7,9,25,27,81):
    for case in range(160):
        y=tuple(rngz(mod) for _ in range(3))
        A,C,D,x=forced(mod,y)
        d=comb(mod,(1,p(y[1],4)),(-1,p(y[1],3)))
        allowed=(mod%3!=0 or all(a%3==0 for a in d))
        each=[[e for e in range(mod) if (3*e+C[j])%mod==0] for j in range(4)]
        assert allowed==all(each)
        if allowed:
            E0=tuple(r.choice(col) for col in each)+(0,)*4
            E=comb(mod,(1,E0),(1,p(x,3)),(-1,p(E0,3)))
            B=controls(mod,y,E,A,C,D,x)
            if mod%3==0:
                step=tuple(mod//3 if j==3 else 0 for j in range(n))
                assert controls(mod,y,comb(mod,(1,E),(1,step)),A,C,D,x)!=B
                nonunique+=1
        else:fail+=1
        count+=1
for j in range(100):
    y=tuple(comb(None,(3*r.randrange(-200,201),q0),
                   (3*r.randrange(-200,201),q1)) for _ in range(3))
    A,C,D,x=forced(None,y)
    assert all(c%3==0 for c in C)
    controls(None,y,tuple(-c//3 for c in C),A,C,D,x)
# Literal right scores and two opposite-pair threshold inequalities.
assert Q(".95")-Q(".70")>Q("1/5")
assert Q(".42")-Q("1/5")>-Q(".95")
assert Q(".66")-Q("1/5")>-Q(".95")
assert Q(1,80)+Q(1,2)<1
assert (-3)*1-2*(-2)==1
print(f"Exact three-frame arithmetic controls: {count} fresh, {fail} rejected, {nonunique} alternate kept witnesses.")
print("100 ordinary 3Z³ controls; original two-channel recovery determinant 1.")
print("No original word model, leakage positivity, or real Gram simulated.")
