#!/usr/bin/env python3
"""EJ: exact reduced projection and signed 64-row witness checks."""
from collections import defaultdict
from math import gcd

Q1, Q4 = 126, -98
D4 = tuple({19:-1, 26:1, 28:1, 29:1, 35:-1, 42:1, 46:1, 47:1}.get(i,0)
           for i in range(64))
O = (0,0)

def literal_switch(G,H,K,L,p,r):
    def raw(g,q): return tuple(tuple(q*t*d for d in D4) for t in g)
    def alpha(u): return u[0]
    def beta(u): return tuple(a+p**r*b for a,b in zip(*u))
    def diff(U,V,l=1,m=1): return tuple(l*a-m*b for a,b in zip(U,V))
    u,v,w,z = raw(G,Q1),raw(H,Q4),raw(K,Q1),raw(L,Q4)
    return (diff(alpha(u),alpha(w)), diff(alpha(v),alpha(z)),
            diff(beta(u),beta(z),Q4,Q1), diff(beta(v),beta(w),Q1,Q4))

def projection_rows(p,r,n):
    rows = []
    def add(*terms):
        z=defaultdict(int)
        for u,c in terms:
            if u is not None: z[u]+=c
        rows.append(dict(z))
    def amp(k): return ('A',k) if k<n else None
    for k in range(n):
        S=[None,amp(k)]+[('middle',k,j) for j in range(2,p)]+[amp(k+1)]
        for j in range(p):
            x,u,y,v,s,t=((c,k,j) for c in ('u0','u1','v0','v1','s0','s1'))
            for q in (Q1,Q4):
                add((x,q),(S[j],-q)); add((y,q),(S[j+1],-q))
            w=Q1*Q4
            add((x,w),(u,w*p**r))
            add((y,w),(v,w*p**r),(('D',k),-w))
            add((y,Q1),(x,-Q1),(s,-p**(k+r)))
            add((v,Q1),(u,-Q1),(t,-p**(k+r)))
    add(('x',p**r),(amp(0),-Q1),('t',-p**(r+1)))
    return rows

def project(rows,p,H):
    """Eliminate one scalar congruence using each pivot's full annihilator."""
    m=p**H
    C=set().union(*(row.keys() for row in rows))
    R=[{k:v%m for k,v in row.items() if v%m} for row in rows]
    for c in sorted(C-{'x'}, key=repr):
        idx=[i for i,row in enumerate(R) if c in row]
        if not idx: continue
        i=min(idx,key=lambda j:gcd(R[j][c],m))
        A=R.pop(i)
        d=gcd(A[c],m)
        k=pow(A.pop(c)//d,-1,m//d)
        A={j:(a*k)%m for j,a in A.items()}
        for z in R:
            if c not in z: continue
            v=z.pop(c)
            assert v%d==0
            for j,a in A.items():
                t=(z.get(j,0)-(v//d)*a)%m
                if t: z[j]=t
                elif j in z: del z[j]
        R.append({j:x for j,a in A.items() if (x:=((m//d)*a)%m)})
    d=m
    for z in R:
        assert set(z)<={'x'}
        d=gcd(d,z.get('x',0))
    return m//d

def full_lift(p,r,n,H,x,early):
    m=p**H if H else 0
    accepts=lambda a:(a%m==0 if m else a==0)
    if early:
        coeff=Q1//p                        # fixed integer unit, not q1 modulo p^H
        z=(x*pow(coeff,-1,m))%m
        A0=p**(r-1)*z
        T=0
    else:
        assert x%p==0
        A0=0; T=x//p                       # integer representative, not ring division
    assert accepts(p**r*x-Q1*A0-p**(r+1)*T)
    slots=0
    for k in range(n):
        signals=[0,A0 if k==0 else 0]+[0]*(p-1)
        assert len(signals)==p+1 and signals[0]==signals[-1]==0
        for j in range(p):
            U,V=(signals[j],0),(signals[j+1],0)
            for G,K in ((U,(signals[j],0)),(V,(signals[j+1],0))):
                assert all(accepts(v) for row in literal_switch(G,K,K,G,p,r) for v in row)
                assert all(accepts(v) for row in literal_switch(G,O,G,O,p,r) for v in row)
                slots+=2
            # The physical first read is f=e28−e12−e20 dotted into the
            # supported 64-vector, and a=7g on the actual common 0-reader.
            q=Q1
            f=lambda u:q*u*(D4[28]-D4[12]-D4[20])
            for i in (0,1):
                measured=f(V[i])-18*(7*U[i])
                assert measured==Q1*(V[i]-U[i])
                assert measured%(p**(k+r))==0
                paid_slack=measured//p**(k+r)
                assert accepts(measured-p**(k+r)*paid_slack)
    return slots

def main():
    Hchecks=ordinary=other=literal=0
    for p,b in ((2,2),(7,3)):
        assert Q1%p==0 and (Q1//p)%p and (Q1*Q4)%p**b==0 and (Q1*Q4)%p**(b+1)
        for r in range(1,4):
            for n in range(1,4):
                R=projection_rows(p,r,n)
                literal+=full_lift(p,r,n,0,p,False); ordinary+=1
                for H in range(1,r+b+3):
                    good=H<=r+b-1
                    assert project(R,p,H)==(1 if good else p),(p,r,n,H)
                    x=1 if good else p
                    literal+=full_lift(p,r,n,H,x,good)
                    Hchecks+=1
                for ell,h in ((5,3),(11,2)):
                    assert project(R,ell,h)==1
                    # Other-prime inverse works with zero internal signals.
                    assert (p**r-p**(r+1)*pow(p,-1,ell**h))%(ell**h)==0
                    other+=1
    print(f'EJ switched primes 2 and 7: {ordinary} integer witnesses; {Hchecks} finite projections; {other} other-prime projections')
    print(f'EJ original signed 64-coordinate switch occurrences evaluated on carried witnesses: {literal}')
    print('EJ first fresh failure: 2 at r+2, 7 at r+3; raw index p at every positive p-depth')
    print('Controls start with the actual signed gauge generator and do not infer general recovery.')

if __name__=='__main__': main()
