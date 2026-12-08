"""Exact formal series, residue and tube checks for the correlated extension."""
from fractions import Fraction as Q
from math import gcd,isqrt

def mul(A,B,N):
    z=[0]*N
    for i,x in enumerate(A[:N]):
        if x:
            for j,y in enumerate(B[:N-i]):
                if y:z[i+j]+=x*y
    return z

def inv(A,N):
    assert A[0]==1
    z=[1]+[0]*(N-1)
    for i in range(1,N):z[i]=-sum(A[j]*z[i-j] for j in range(1,min(i+1,len(A))))
    return z

def vp(x,p):
    if not x:return float('inf')
    x=Q(x)
    def v(n):
        n=abs(n);k=0
        while n%p==0:n//=p;k+=1
        return k
    return v(x.numerator)-v(x.denominator)

def check_polylogs():
    count=0
    for weight in (2,3,4):
        for coeffs in ({1:1,2:-2},{2:2,3:1,5:-3},{1:1,2:-1,4:2},{3:1,6:-1}):
            j=min(coeffs)
            for p in (7,11,13,17,19,23):
                if p<=max(coeffs):continue
                N=p*j+1
                H=[Q(0)]+[sum((Q(c,(n//d)**weight) for d,c in coeffs.items() if n%d==0),Q(0)) for n in range(1,N)]
                assert H[j] and all(not x for x in H[:j])
                assert H[p*j]==H[j]/p**weight and vp(H[p*j],p)==-weight
                assert all(vp(x,p)>=0 for x in H[:p*j])
                E=[Q(1)]
                for n in range(1,N):E.append(sum((i*H[i]*E[n-i] for i in range(1,n+1)),Q(0))/n)
                assert vp(E[p*j],p)==-weight
                count+=1
    print('polylog primitive and exponential denominator tests:',count)

def P_series(qcoef,X,N):
    P=[1]+[0]*(N-1);Xi=inv(X,N)
    for n in range(1,(N-1)//3+1):
        for A in (X,Xi):
            factor=[1]+[0]*(N-1)
            for j,x in enumerate(A[:N-3*n]):factor[j+3*n]-=qcoef**n*x
            P=mul(P,factor,N)
    return P

def check_products():
    count=0
    for a,b in ((1,1),(1,2),(2,3),(3,4),(1,8),(5,7),(8,9),(31,32)):
        c=a+b;gamma=a*b*c;N=40
        X=[1,-c];Y=[1,-a];XY=mul(X,Y,N)
        K=mul(mul(P_series(gamma,X,N),P_series(gamma,Y,N),N),inv(P_series(gamma,XY,N),N),N)
        assert K[0]==1 and all(isinstance(x,int) for x in K)
        # Independent logarithmic identity, coefficientwise: log K is a sum
        # over r,n of -(X^r+X^-r+Y^r+Y^-r-(XY)^r-(XY)^-r)q^(nr)/r.
        L=[Q(0)]*N
        powers=[[1]+[0]*(N-1) for _ in range(6)]
        bases=(X,inv(X,N),Y,inv(Y,N),XY,inv(XY,N))
        for r in range(1,(N-1)//3+1):
            powers=[mul(A,B,N) for A,B in zip(powers,bases)]
            row=[sum(A[j] for A in powers[:4])-sum(A[j] for A in powers[4:]) for j in range(N)]
            for n in range(1,(N-1)//(3*r)+1):
                for j in range(N-3*r*n):L[j+3*r*n]-=Q(gamma**(r*n)*row[j],r)
        # K'=K L' checks all coefficients of its formal log.
        assert [(i+1)*K[i+1] for i in range(N-1)]==mul(K,[(i+1)*L[i+1] for i in range(N-1)],N-1)
        count+=N
    print('integral product and independent log derivative coefficients:',count)

def check_tubes():
    count=naive=0
    for p in (2,3,5,7,11):
        for k in range(1,9):
            for a,b in ((p**k,1),(1,p**k),(1,p**k-1)):
                c=a+b;gamma=a*b*c;assert vp(gamma,p)==k
                # gamma t^3 small; zeros of X=1-ct,Y=1-at at 1/c,1/a.
                roots=[Q(1,n) for n in (c,a) if n%p]
                assert len(roots)==(2 if b%p==0 else 1)
                L=2*k
                if len(roots)==1:m0,m1,C=6,1,2*k # common C=m0*k/3=m1*L
                else:m0,m1,C=9,1,3*k # C=m0*k/3=m1*(L+k)
                m=m0+len(roots)*m1
                assert Q(C,m)==(Q(2*k,7) if len(roots)==1 else Q(3*k,11))
                ts={Q(0),Q(1),Q(-1)}
                for i in range(-k-2,k+3):ts.add(Q(p)**i);ts.add(-Q(p)**i)
                for r in roots:
                    ts.add(r)
                    for i in range(1,2*k+3):ts.add(r+Q(p)**i);ts.add(r-Q(p)**i)
                for t in ts:
                    direct=3*vp(t,p)>-k and all(vp(t-r,p)<L for r in roots)
                    if not t:lem=True
                    else:lem=(sum(m1*vp(t-r,p) for r in roots)-m*vp(t,p)<C)
                    assert lem==direct,(p,k,a,b,t)
                    if direct:assert vp(gamma*t**3,p)>0 and (1-c*t)*(1-a*t)!=0
                    count+=1
                    # naive product bounds on qX, q/X, qY, q/Y, qXY, q/(XY).
                    X=1-c*t;Y=1-a*t;q=gamma*t**3
                    small=bool(X*Y) and vp(q,p)>max(0,abs(vp(X,p)),abs(vp(Y,p)),abs(vp(X*Y,p)))
                    if len(roots)==1:
                        model=4*vp(t,p)>-k and vp(t-roots[0],p)<k
                    else:
                        model=5*vp(t,p)>-k and 2*vp(t-roots[0],p)<k
                    assert small==model,(p,k,a,b,t,small,model)
                    naive+=1
    print('Tate open-tube lemniscate checks:',count,'naive-domain checks:',naive)

if __name__=='__main__':check_polylogs();check_products();check_tubes()
