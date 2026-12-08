"""Exact CRT-index and Frobenius checks for the real cubic x^3=2."""
from functools import lru_cache


def mul(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): z[i+j]+=x*y
    return z


def monic_div(a,b):
    a=a[:]; n=len(b)-1; q=[0]*(len(a)-n)
    for k in range(len(q)-1,-1,-1):
        q[k]=a[n+k]
        for j,x in enumerate(b): a[j+k]-=q[k]*x
    assert not any(a)
    return q


def divisors(m): return [d for d in range(1,m+1) if m%d==0]


@lru_cache(None)
def phi(m):
    a=[-1]+[0]*(m-1)+[1]
    for d in divisors(m)[:-1]: a=monic_div(a,list(phi(d)))
    return tuple(a)


def next_remainder(v,f):
    return [x-v[-1]*y for x,y in zip([0]+v[:-1],f[:-1])]


def residue_matrix(m):
    polys=[phi(d) for d in divisors(m)]
    vs=[[1]+[0]*(len(f)-2) for f in polys]; cols=[]
    for _ in range(m):
        cols.append([x for v in vs for x in v])
        vs=[next_remainder(v,f) for v,f in zip(vs,polys)]
    return list(map(list,zip(*cols)))


def det(a):
    a=[r[:] for r in a]; s=1; last=1
    for k in range(len(a)-1):
        p=next((i for i in range(k,len(a)) if a[i][k]),None)
        if p is None: return 0
        if p!=k: a[k],a[p]=a[p],a[k]; s=-s
        u=a[k][k]
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                x=u*a[i][j]-a[i][k]*a[k][j]; assert x%last==0
                a[i][j]=x//last
            a[i][k]=0
        last=u
    return s*a[-1][-1]


def cmul(a,b,M):
    z=mul(a,b)+[0]*max(0,5-(len(a)+len(b)-1))
    for i in range(len(z)-1,2,-1): z[i-3]+=2*z[i]
    return tuple(x%M for x in z[:3])


def cpow(x,n,M):
    y=(1,0,0)
    while n:
        if n&1: y=cmul(x,y,M)
        x=cmul(x,x,M); n//=2
    return y


def apply_frob(x,b,M):
    b2=cmul(b,b,M)
    return tuple((x[0]*(i==0)+x[1]*b[i]+x[2]*b2[i])%M for i in range(3))


def frob(p,k):
    """Hensel lift the Frobenius image of alpha in the etale cubic."""
    M=p; b=cpow((0,1,0),p,p)
    for _ in range(1,k):
        M*=p
        residual=list(cpow(b,3,M)); residual[0]-=2
        inv=tuple(x*pow(6,-1,M)%M for x in b)
        corr=cmul(residual,inv,M)
        b=tuple((x-y)%M for x,y in zip(b,corr))
        assert cpow(b,3,M)==(2%M,0,0)
    return b


def val(n,p):
    k=0
    while n%p==0: k+=1; n//=p
    return k


def image_length(A,p,k):
    """Compute image length of a matrix modulo p^k by DVR elimination."""
    M=p**k; A=[[x%M for x in row] for row in A]; n=len(A); r=0
    for i in range(n):
        best=min((val(A[j][l],p) if A[j][l] else k,j,l) for j in range(i,n) for l in range(i,n))
        s,j,l=best
        if s==k: break
        A[i],A[j]=A[j],A[i]
        for row in A: row[i],row[l]=row[l],row[i]
        a=p**s; inv=pow(A[i][i]//a,-1,M)
        A[i]=[x*inv%M for x in A[i]]
        for j in range(i+1,n):
            assert A[j][i]%a==0
            q=A[j][i]//a
            for l in range(i,n): A[j][l]=(A[j][l]-q*A[i][l])%M
        r+=k-s
    return r


def check(m,p):
    r=val(m,p); index=m//(p**r)*(p**r-1)//(p-1)
    mat=residue_matrix(m); assert val(abs(det(mat)),p)==index
    k=index; M=p**k; b=frob(p,k)
    for j in range(3):
        v=tuple(int(i==j) for i in range(3)); w=v
        for _ in range(6): w=apply_frob(w,b,M)
        assert v==w
    rows=[]; row=0
    for d in divisors(m):
        v=val(d,p)
        # Apply inverse Frobenius^v to each ordinary CRT generator.
        cs=[]
        for j in range(3):
            x=tuple(int(i==j) for i in range(3))
            for _ in range((-v)%6): x=apply_frob(x,b,M)
            cs.append(x)
        for _ in range(len(phi(d))-1):
            for i in range(3): rows.append([mat[row][l]*cs[j][i] for l in range(m) for j in range(3)])
            row+=1
    assert row==m
    assert 3*m*k-image_length(rows,p,k)==3*index
    return (m,p,index,3*index)


def main():
    cases=[(5,5),(7,7),(25,5),(35,5),(35,7)]
    for m,p in cases: print('m,p,base index exponent,twisted cubic exponent:',*check(m,p))
    a=(0,1,0); b=frob(5,1)
    assert b==(0,0,2) and b!=a
    assert apply_frob(a,b,5)==b and apply_frob(b,b,5)==a
    print('Nonconstant overlap verified: alpha -> 2*alpha^2 modulo 5.')


if __name__=='__main__': main()
