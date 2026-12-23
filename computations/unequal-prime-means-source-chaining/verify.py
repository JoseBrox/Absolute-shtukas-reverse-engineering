#!/usr/bin/env python3
"""AP27AC exact uncompensated-cube and unequal native graph controls.

Rational sector incidences and determinant prices are checked on all 64
corners. The non-left-factored coefficient atlas is a finite arithmetic
control, not a Gaussian sampling or a proof of the conditional law.
"""
from fractions import Fraction as Q
from itertools import product, permutations

b=Q(1,48000)
A=tuple(Q(i,480) for i in (408,404,400))
base=(Q(2,3),Q(3,4),Q(5,6))
rate0=(Q(11,108),Q(5,27),Q(11,108))
primes=(2,3,7)
q=(2,3,7,2,3,7)
right=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
triples=((0,2,4),(1,2,4),(1,3,4),(1,3,5))

def det(cols):
    n=len(cols)
    total=0
    for p in permutations(range(n)):
        v=1
        for i,j in enumerate(p):
            v*=cols[i][j]
        total+=v*(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
    return total

def vp(n,p):
    n=abs(int(n)); assert n
    k=0
    while n%p==0:
        k+=1
        n//=p
    return k

def gram(cols,weights):
    m=len(cols[0])
    return tuple(tuple(sum(w*c[i]*c[j] for c,w in zip(cols,weights))
                       for j in range(m)) for i in range(m))

def reading(pos,delta):
    x,u,z=pos
    a1,a2,a3=a=tuple(s+t for s,t in zip(base,pos))
    W=((a1,1-a2,0),(1-a1,0,a3),(0,a2,1-a3))
    assert max(map(sum,W))<Q(6,5)
    rhs=(-Q(2,3)*(x-u),Q(8,3)*(x-z),-Q(2,3)*(u-z))
    cols=tuple(zip(*W)); d=det(cols)
    assert d==-(a1*a2*a3+(1-a1)*(1-a2)*(1-a3))<-Q(1,8)
    offs=tuple(det(cols[:j]+(rhs,)+cols[j+1:])/d for j in range(3))
    assert all(sum(w*t for w,t in zip(wr,offs))==r for wr,r in zip(W,rhs))
    v=tuple(Q(2,3)+h+d for h,d in zip(offs,delta))
    assert max(abs(vi-Q(2,3)) for vi in v)<=129*b and max(v)<min(A)
    rates=tuple((sum(w*t for w,t in zip(row,v))+(2*(a3-a1) if p==3 else 0))/6
                for p,row in zip(primes,W))
    assert rates==tuple(v0+sum(w*d for w,d in zip(row,delta))/6 for v0,row in zip(rate0,W))
    assert all(abs(m-v0)<b/5 for m,v0 in zip(rates,rate0))
    return a,v,rates

def sector_audit(a,v,mu):
    C=tuple(tuple(s*t for s in r for t in l) for r,h in zip(right,q)
                  for l in ((1,0),(0,1),(1,1),(1,h)))
    price=tuple(Q(1+((k+4)*(k+13))%29,k+2) for k in range(24))
    widths=(a[0],a[1]-a[0],a[2]-a[1],1-a[2])
    cuts=sorted(set((Q(0),*v,*A,Q(1))))
    marginal=[Q(0)]*24
    index=[Q(0)]*3
    gc=[[Q(0) for _ in range(6)] for _ in range(6)]
    count=0
    for D,rw in zip(triples,widths):
        for lo,hi in zip(cuts,cuts[1:]):
            t=(lo+hi)/2
            active=tuple(4*r+i for r in D for i in
                         ((0,3) if t<v[r//2] else (0,2) if t<A[r//2] else (1,2)))
            theta=rw*(hi-lo)
            cs=tuple(C[k] for k in active)
            sg=det(cs)
            assert sg!=0
            for k in active:
                marginal[k]+=theta
            for j,p in enumerate(primes):
                index[j]+=vp(sg,p)*theta
            g=gram(cs,tuple(price[k] for k in active))
            for i,j in product(range(6),repeat=2):
                gc[i][j]+=Q(7,5)*theta*g[i][j]
            count+=1
    right_mass=tuple(z for t in a for z in (t,1-t))
    assert tuple(marginal)==tuple(rr*t for j,rr in enumerate(right_mass)
                       for t in (A[j//2],1-A[j//2],1-v[j//2],v[j//2]))
    assert sum(marginal)==6 and tuple(index)==tuple(6*k for k in mu)
    spend=tuple(Q(7,5)*x for x in marginal)
    assert all(0<=x<=1 for x in spend)
    G=gram(C,price)
    R=gram(C,tuple(z*(1-x) for x,z in zip(spend,price)))
    assert all(G[i][j]-gc[i][j]==R[i][j] for i,j in product(range(6),repeat=2))
    return count

def finite_graph():
    from sympy import Matrix, ZZ, diag, eye
    from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form
    n=18; I=eye(n); e=[I[:,j] for j in range(n)]
    r={j:e[j]+e[n-1-j] for j in range(10,n)}
    r[15]+=e[12]; r[16]+=e[10]
    pmask={1,3}
    t=((10,13,16),(11,14,15))
    def src(a):
        x,y,z=a
        data=(('e',0,x),('r',x,n),('e',0,y),('r',y,n),('e',0,z),('e',z,n))
        return [(j,c,i) for j,(c,b,f) in enumerate(data) for i in range(b,f)]
    def col(j,frame,i):
        v=e[i] if frame=='e' else r[i]
        h=q[j] if 1+j//2 in pmask else 1
        return Matrix.vstack(*(h*c*v for c in right[j]))
    def local(M,p,h):
        return hnf(Matrix.hstack(M,p**h*eye(M.rows)))
    def integer(M):
        assert all(w.q==1 for w in M)
        return M.applyfunc(int)
    def ve(M,p):
        return vp(M.det(),p)
    def tail(P,C,k,p):
        return ve(C,p)-ve(hnf(Matrix.hstack(C,p**k*P)),p)
    D=tuple(map(src,t))
    M=tuple(Matrix.hstack(*(col(*s) for s in d)) for d in D)
    good=set.intersection(*map(set,D))
    E=M[0]*diag(*(1 if s in good else 126 for s in D[0]))
    bad=[len(set(d)-good) for d in D]
    worst=[]
    cases=0
    for p,a in zip(primes,(1,2,1)):
        assert all(w.q%p for B in M for w in p**a*B.inv())
        assert all(w.q%p for w in p**(2*a)*E.inv())
        L=tuple(local(B,p,a) for B in M)
        F=local(E,p,2*a)
        assert all(integer(P.inv()*F).rows==3*n for P in L)
        j=0 if ve(L[0],p)>ve(L[1],p) else 1
        worst.append(j)
        P,C=L[j],L[1-j]
        H=integer(p**a*P.inv()*C)
        assert P*H==p**a*C
        SNF=smith_normal_form(H,domain=ZZ)
        xi=tuple(vp(SNF[k,k],p)-a for k in range(3*n))
        assert -a*bad[1-j] <= sum(xi)==ve(C,p)-ve(P,p)<0
        assert sum(max(0,x) for x in xi)<=a*bad[j]
        assert sum(x*x for x in xi)<=a*a*(2*bad[j]+bad[1-j])
        for k in range(5):
            assert tail(P,C,k,p)==sum(max(0,x-k) for x in xi)
            cases+=1
    assert worst==[1,0,1]
    return cases,worst

def broad_price_guard():
    e=Q(1,10**6)
    upper,v=1-e,1-2*e
    a=(1-3*e,1-2*e,1-e)
    a2=(Q(1,2)+e,Q(1,2)+2*e,1-e)
    def rates(t):
        x,y,z=t
        return (v*(x+1-y),v*(1-x+z)+2*(z-x),v*(y+1-z))
    da,db=rates(a),rates(a2)
    assert da[0]==db[0]==da[2]==(1-e)*(1-2*e) and db[2]<da[2]
    assert db[1]==Q(5,2)-9*e+4*e*e>da[1]
    C=tuple(tuple(s*t for s in r for t in l) for r,h in zip(right,q)
                  for l in ((1,0),(0,1),(1,1),(1,h)))
    high={4*r+i for r in (0,2,4) for i in (0,3)}
    assert abs(det(tuple(C[i] for i in sorted(high))))==42
    G=gram(C,tuple(Q(1) if i in high else e for i in range(24)))
    g=det(G)
    assert g==Q(1764377007083688519295358468483446047983,10**36)<2000
    assert 6-sum(a)*(upper+v)==21*e-18*e*e
    assert 54*e+378*e<Q(1,1000)
    # Omitted unit log bounds: log 2<1, log 7<2, log 3<2, log 10<3.
    # Limit leading term exceeds log2000 by at least log2 ≥ 1/2.
    assert 42**2*27>2*2000
    return g

def main():
    assert Q(8,7)*258*b<Q(1,120)
    assert Q(17,240)<Q(9,10)*(Q(1,12)-2*b)
    # A true lower bound for Phi(1/2), using exp(-s²/2) ≥ 1-s²/2.
    assert Q(1,2)+Q(5,13)*(Q(1,2)-Q(1,48))>Q(2,3)+129*b
    assert Q(8,7)*Q(13,5)*130<387
    assert (Q(5,6)+b)*Q(17,20)<Q(5,7)
    assert Q(4,5)*b*4<Q(2,7)  # log(42)<4 and log(7/5)>2/7
    values=[]; sectors=0
    for zs in product((-b,b),repeat=6):
        a,v,mu=reading(zs[:3],zs[3:])
        values.append(mu)
        sectors+=sector_audit(a,v,mu)
    maxes=tuple(map(max,zip(*values)))
    assert maxes==tuple(c+b*(d+2*b)/6 for c,d in zip(rate0,(Q(11,12),Q(7,6),Q(11,12))))
    assert maxes not in values
    muA=reading((0,0,0),(b,0,-b))[2]
    muB=reading((0,0,0),(-b,0,b))[2]
    assert tuple(a-z for a,z in zip(muA,rate0))==(b/9,-b/12,-b/36)
    assert tuple(z-a for a,z in zip(muB,rate0))==(b/9,-b/12,-b/36)
    cases,worst=finite_graph()
    print(len(values),"rational cube corners,",sectors,"original six-column determinant sectors")
    print("64 inherited Gram residual and 1536 original capacity entries")
    print("Exact independent prime maxima:",maxes,"and no common corner maximizer.")
    print(cases,"ordinary graph-tail checks, prime-specific worst original finite readings",worst)
    print("Outside-box original Gram failure cert: det G =",broad_price_guard())

if __name__=="__main__":
    main()
