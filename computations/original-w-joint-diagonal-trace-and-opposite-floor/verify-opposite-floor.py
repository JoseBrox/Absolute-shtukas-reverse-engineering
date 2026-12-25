from itertools import product
from random import Random
from fractions import Fraction as F

def add(a,b,q):return tuple((x+y)%q for x,y in zip(a,b))
def sub(a,b,q):return tuple((x-y)%q for x,y in zip(a,b))
def mul(s,a,q):return tuple(s*x%q for x in a)
def span(cols,q,d):
    S={(0,)*d}
    for v in cols:S={add(x,mul(k,v,q),q) for x in S for k in range(q)}
    return S
def project(v,C,j,q,upper=True):
    # v = lower prefix + a vector in the genuine selected complement.
    x=list(v); m=len(v)
    for k in range(m-1,j-1,-1):
        for i in range(k):
            x[i]=(x[i]-x[k]*C[k][i])%q
        x[k]=0
    return tuple(x) if upper else sub(v,x,q)
def gen_C(m,seed):
    rr=Random(seed)
    return [tuple(1 if i==j else rr.randint(-3,3) if i<j else 0
                 for i in range(m)) for j in range(m)]
def arms(C,arm):
    m=len(C[0]) if C else 0
    return [(v if arm!=2 else (0,)*m)+(v if arm!=1 else (0,)*m)
            for v in C]
def basis(m):
    return [tuple(int(i==j) for i in range(m))for j in range(m)]
def linrank(cols):
    B=[]
    for col in cols:
        v=list(map(F,col))
        for i,w in B:
            x=v[i];v=[a-x*b for a,b in zip(v,w)]
        i=next((k for k,x in enumerate(v) if x),None)
        if i is not None:B.append((i,[x/v[i] for x in v]))
    return len(B)

splits=zero_arm=target=0
for q,fixtures in [(2,8),(3,7),(4,6),(9,4)]:
  for s in range(fixtures):
    m=3 if q<=3 else 2
    a,b,f,e=(0,1,1+s%2,m-s%2)
    if f>e:f=e
    C2,C3=gen_C(m,91+s),gen_C(m,127+s)
    z0=(0,)*(2*m)
    def pi(v,j):
        rr=project(v[m:],C3,j,q,False)
        return sub(v,rr+rr,q)
    def clip(v):return sub(v,pi(v,a),q)
    Ec=arms(C3[a:e],3); Jc=arms(C3[b:e],3)
    Tc=arms(C2[f:e],2); Qfc=arms(C2[f:],2); Qec=arms(C2[e:],2)
    Rbc=arms(C3[b:],3); Rac=arms(C3[a:],3)
    E,Qf,Rb=span(Ec,q,2*m),span(Qfc,q,2*m),span(Rbc,q,2*m)
    R=span(Rac,q,2*m); L=span([clip(x)for x in Qec],q,2*m)
    Js=span(Jc,q,2*m)
    Cs=[sub(pi(x,b),pi(x,a),q)for x in Tc]
    C=span(Cs,q,2*m)
    assert len({add(x,y,q)for x in Qf for y in Rb})==len(Qf)*len(Rb);zero_arm+=1
    assert {add(x,y,q)for x in L for y in E}==R and len(L)*len(E)==len(R)
    V={(sub(z,zp,q),add(z,r,q))for z in E for zp in Qf for r in Rb}
    assert len(V)==len(E)*len(Qf)*len(Rb)
    LJC={add(l,add(j,c,q),q)for l in L for j in Js for c in C}
    assert len(LJC)==len(L)*len(Js)*len(C)
    assert {(sub(clip(u),pi(v,e),q),v)for u,v in V}==set(product(LJC,R));splits+=1
    formed=2*(m+a)+(m-a)+(m-e)+(e-b)
    # Exact rational rank by same integral operators, without modular reduction.
    def pi_Z(v,j):
        x=list(v[m:]);tail=[0]*m
        for k in range(m-1,j-1,-1):
            t=x[k]
            for i in range(k+1):
                y=t*C3[k][i];x[i]-=y;tail[i]+=y
        return tuple(v[i]-tail[i%m] for i in range(2*m))
    rC=linrank([tuple(x-y for x,y in zip(pi_Z(v,b),pi_Z(v,a)))for v in Tc])
    Dc=arms(basis(m),1)+arms(C3[:a],3)
    Ac=[(x,x)for x in Dc+Ec]+[(tuple(-u for u in x),z0)for x in Qfc]+[(z0,x)for x in Rbc+Dc]
    assert linrank([u+v for u,v in Ac])==formed+rC
    assert (q**(formed+rC))//(q**(2*(m+a))*len(LJC)*len(R))==q**rC//len(C)
    target+=1

def polar(S,q):
    return {v for v in product(range(q),repeat=2)
            if all(sum(x*y for x,y in zip(v,w))%q==0 for w in S)}
floor=0
for p in [2,3,5]:
  for j,k in [(1,0),(1,1),(2,0)]:
    q=p**(j+k); qlow=p**j; fac=p**k
    for s in range(8):
        rng=Random(469*s+71*j)
        U=span([tuple(rng.randrange(q)for _ in range(2))for _ in range(s%3)],q,2)
        W=span([tuple(rng.randrange(q)for _ in range(2))for _ in range((s+1)%3)],q,2)
        H=U&W; lo={tuple(x%qlow for x in v)for v in H}
        A=polar(H,q)
        L=polar(lo,qlow)
        assert A=={add(x,y,q)for x in polar(U,q)for y in polar(W,q)}
        assert len(H)*len(A)==q*q
        assert {mul(fac,x,q)for x in L}=={v for v in A if all(x%fac==0 for x in v)}
        floor+=1
print(f"FE: {zero_arm} primitive zero-arm controls; {splits} exact two-row shears, {target} matched box deficits.")
print(f"{floor} finite polarity/ambient-injection controls.")
print("Native weighted summed recovery and finite-word pairing are not inferred.")
