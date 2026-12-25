from fractions import Fraction as Q
from itertools import product
from random import Random

sigma=Q(1)
eps=sigma/48000000
r=eps/4
Delta=eps*1000
assert 5*r/3 < Q(17,30)*3*r
assert Q(2,5)*max(5*r,3*r,Delta/2)/sigma < Q(1,48000)
assert Q(7,44)>Q(398,1000)**2
assert Q(398,1000)*(1-Q(45,100)**2/2)>Q(35,100)
q=Q(95,100)**2/2
assert Q(2,5)*(1-q+q*q/2)<Q(27,100)

def endpoints(ids,a,u,t,theta):
    tau=-r+theta
    return (min(a[i] for i in ids)-tau,max(a[i] for i in ids)+tau,
            min(u[i] for i in ids)-tau,max(u[i] for i in ids)+tau,
            min(t[i] for i in ids)-tau,max(t[i] for i in ids)+tau)
def contains(outer,inner,strict=False):
    a,b=outer
    s,t=inner
    return a<s<t<b if strict else a<=s<t<=b

guards=motion=0
for a0,u0,tm in product((Q(43,100),Q(44,100)),(Q(66,100),Q(68,100)),(Q(96,100),Q(98,100))):
    t0=tm-Delta/2
    T0=(t0-r/8,t0+r/8)
    JL=(a0-2*r-r/128,a0-2*r+r/128)
    JZ=(a0+2*r-r/128,a0+2*r+r/128)
    for ds in (r/256,r/1024,r/8192):
        N=(a0-3*ds,a0+ds)
        assert Q(2,5)*(N[1]-N[0])<5*ds
        for th,uls in product((-ds/128,0,ds/128),product((u0-3*r,u0+3*r),repeat=4)):
            first=None
            for dl in (ds,2*ds):
                a=(a0-5*r,a0+r,a0-r-dl,a0+5*r)
                t=(t0,)*4
                es=[endpoints(ids,a,uls,t,th) for ids in ((0,1),(1,2),(2,3),range(4))]
                (ap,bp),(ao,bo),(aa,ba),(af,bf)=(p[:2] for p in es)
                assert af==ap<aa==ao<bp==bo<ba==bf
                assert (ap,bp)==(a0-4*r-th,a0+th)
                assert (aa,ba)==(a0-dl-th,a0+4*r+th)
                O=(ao,bo)
                assert contains(N,O,True)
                assert contains(O,(a0-3*dl/4,a0-dl/4),True)
                assert contains((ap,aa),JL,True) and contains((bp,ba),JZ,True)
                assert Q(42,100)<af<bf<Q(45,100)
                T=(es[0][5],es[0][4])
                assert all((p[5],p[4])==T for p in es)
                assert T[0]>Q(95,100) and contains(T,T0,True)
                assert Q(35,100)*min(aa-ap,ba-bp)>2*Q(27,100)*(T[1]-T[0])
                for a1,b1,c,d,e,f in es:
                    assert max(a1,b1)<min(c,d) and max(c,d)<min(e,f)
                if first is None: first=(aa,ba,af,bf,T)
                else:
                    l0,l1,h0,h1,told=first
                    assert aa<l0<ba==l1 and (h0,h1,told)==(af,bf,T)
                    assert l0-aa==ds
                    motion+=1
                guards+=1

# Pure finite algebra, not a physical W matrix: two nested actual-form masks.
def pick(q,I): return tuple(q[i] for i in I)
rng=Random(270408)
motions=layers=0
A1,A2,Ap,Sp=(2,3),(1,2,3),(0,1,2),(1,)
for p,h in ((2,1),(2,2),(3,1),(3,2),(3,3),(5,1),(7,1)):
    m=p**h
    j=h-(p==3)
    small=p**j
    paid=sorted({3*z%m for z in range(m)})
    for _ in range(10):
        M=[[rng.randrange(-5,6),rng.randrange(-5,6)] for i in range(4)]
        def out(z,mod,scalar):
            return tuple(scalar*sum(a*b for a,b in zip(row,z))%mod for row in M)
        T=[out(z,m,3) for z in product(range(m),repeat=2)]
        SA1={pick(u,A1) for u in T}; SA2={pick(u,A2) for u in T}
        SAp={pick(u,Ap) for u in T}
        N={u[1] for u in T if pick(u,A1)==(0,0)}
        all_paid=set(T)
        low={out(z,small,1) for z in product(range(small),repeat=2)}
        assert all_paid=={tuple(3*z%m for z in u) for u in low}
        for D in (A1,A2,Ap,(2,)):
            highk={tuple(z%small for z in x) for x in product(range(m),repeat=2)
                                                  if not any(pick(out(x,m,3),D))}
            lowk={x for x in product(range(small),repeat=2) if not any(pick(out(x,small,1),D))}
            assert highk==lowk
            layers+=1
        old=new=0
        effect=set()
        neutral0=frozenset(N)
        for q0 in product(paid,repeat=4):
            au=pick(q0,A1)
            if au not in SA1 or pick(q0,Ap) not in SAp: continue
            old+=1
            rclass={frozenset((q0[1]-z[1]+u)%m for u in N)
                         for z in T if pick(z,A1)==au}
            assert len(rclass)==1
            zclass=next(iter(rclass))
            passes=pick(q0,A2) in SA2
            assert passes==(zclass==neutral0)
            new+=passes
            effect.add(zclass)
        assert old==new*len(effect)
        assert len(effect)*len(N)<=len(paid)
        motions+=1
print(f"{guards} genuine same-T/strict budget/cube guards; {motion} paid-head motion margins")
print(f"{motions} exact finite old/new neutral-strip quotients; {layers} paid kernel layer checks")
print("No finite control estimates the actual W kernel-sum obstruction or replaces the held AV/DQ read.")
