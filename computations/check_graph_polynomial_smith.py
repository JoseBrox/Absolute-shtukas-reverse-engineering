"""Independent exact check for graph polynomial ranks and integral cycles."""
from itertools import product
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def cm(f): # f below monic leading coefficient, low-degree first
    n=len(f)
    X=np.zeros((n,n),dtype=np.int64)
    for i in range(n-1):X[i+1,i]=1
    X[:,-1]=-np.array(f)
    return X

def on_site(X,k,i):
    n=X.shape[0]
    return np.kron(np.kron(np.eye(n**i,dtype=np.int64),X),np.eye(n**(k-1-i),dtype=np.int64))

def operator(X,k,E):
    y=np.eye(X.shape[0]**k,dtype=np.int64)
    n=X.shape[0]
    for i,j in E:
        blocks=y.reshape((n,)*k+(-1,))
        def times(v):
            left=np.moveaxis(blocks,v,0)
            return np.moveaxis(np.tensordot(X,left,axes=([1],[0])),0,v)
        y=(times(j)-times(i)).reshape(y.shape)
    return y

def actual_smith(X,k,E):
    S=smith_normal_form(Matrix(operator(X,k,E).tolist()),domain=ZZ)
    return [abs(S[i,i]) for i in range(S.rows) if S[i,i]]

def product_field(X,k,E,p):
    A=operator(X,k,E)%p
    r=0
    for j in range(A.shape[1]):
        I=np.flatnonzero(A[r:,j])
        if not len(I):continue
        i=I[0]+r
        if i!=r:A[[r,i],j:]=A[[i,r],j:]
        row=A[r,j:]*pow(int(A[r,j]),-1,p)
        active=r+1+np.flatnonzero(A[r+1:,j])
        A[active,j:]=(A[active,j:]-A[active,j,None]*row[None,:])%p
        r+=1
    return r

def deriv(f,X):
    n=len(f)
    out=np.zeros_like(X)
    power=np.eye(n,dtype=np.int64)
    for i,a in enumerate(f[1:]+[1],start=1):
        out+=i*a*power
        power=power@X
    return out

def cycle(k):return [(i,(i+1)%k) for i in range(k)]
def chi(k,n):return (n-1)**k+(-1)**k*(n-1)

if __name__=='__main__':
    integral=0
    for f,k in [(f,k) for f in [[1,-1],[-1,1],[1,-3],[-1,-1],[0,0],[1,-1,0],[0,0,0],[-1,3,-3]] for k in [3,4]]:
        X=cm(f); n=len(f); D=deriv(f,X); N=Matrix(D.tolist());S=smith_normal_form(N,domain=ZZ)
        ref=[1]*(chi(k,n)-(0 if k%2 else n))
        if k%2==0:ref.extend(abs(S[i,i]) for i in range(n) if S[i,i])
        assert actual_smith(X,k,cycle(k))==ref,(f,k)
        integral+=1
    print(f'{integral} exact integral cycle Smith controls, including repeated/constant eigenvalues.')
    modular=0
    for f in [[1,-1,0],[0,0,0],[-1,3,-3],[1,1,1]]:
        X=cm(f);n=len(f);D=deriv(f,X)
        for k,p in product([3,4,5,6],[2,3,5,7]):
            Dp=D%p; I=np.eye(n,dtype=np.int64)
            # Number in the kernel of the derivative by complete vector enumeration.
            null=sum(not np.any(Dp@np.array(v,dtype=np.int64)%p) for v in product(range(p),repeat=n))
            ex=0
            while null>1:null//=p;ex+=1
            ref=chi(k,n)-(ex if k%2==0 else 0)
            assert product_field(X,k,cycle(k),p)==ref,(f,k,p,ref)
            modular+=1
    print(f'{modular} exact residue-field rank controls for odd/even cycles at primes 2,3,5,7.')
    # Chordal diamond with its diagonal two-subdivided: the base C4 is exceptional.
    H=cycle(4);ab=[(0,2)]
    for p in [2,3,5,7]:
        X=cm([1,-1,0]); n=X.shape[0]
        L=H+[(0,4),(4,5),(5,2)]
        assert product_field(X,6,L,p)==(n-1)*(n-2)*product_field(X,4,H,p)+product_field(X,4,H+ab,p)
    print('Four exact local path-subdivision controls on the subdivided diamond.')
