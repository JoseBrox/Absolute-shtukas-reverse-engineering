
import itertools, math
from random import Random
from sympy import Matrix, ZZ, zeros
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

def smith(A):
    D,S,T=smith_normal_decomp(DomainMatrix.from_Matrix(A).convert_to(ZZ))
    return D.to_Matrix(),S.to_Matrix(),T.to_Matrix()

def kernel(A):
    D,S,T=smith(A)
    return T[:,sum(bool(D[i,i])for i in range(min(D.shape))):]

def mod(x,q):
    return tuple(int(t)%q for t in x)

def representatives(A,q):
    ans={}
    for cs in itertools.product(range(q),repeat=A.cols):
        z=A*Matrix(A.cols,1,cs)
        ans.setdefault(mod(z,q),z)
    return ans

def p_len(n,p):
    k=0
    while n%p==0:
        k+=1
        n//=p
    assert n==1
    return k

def target_torsion(D,q):
    dd=[abs(int(D[i,i]))for i in range(min(D.shape))if D[i,i]]
    return set(itertools.product(*[
        range(0,d,d//math.gcd(q,d)) for d in dd],*[range(1)for _ in range(D.rows-len(dd))]))

def quotient_coord(D,S,z):
    a=S*z
    return tuple(int(a[i])%abs(int(D[i,i]))if i<min(D.shape) and D[i,i] else int(a[i])for i in range(D.rows))

def member(A,y):
    if not A.cols:return not any(y)
    D,S,T=smith(A)
    return all(not z%abs(int(D[i,i])) if i<min(D.shape) and D[i,i] else not z
               for i,z in enumerate(S*y))

def root_matrix(A,q):
    D,S,T=smith(A)
    div=[abs(int(D[i,i]))for i in range(min(D.shape))if D[i,i]]
    Q=zeros(D.rows,len(div))
    for k,d in enumerate(div):Q[k,k]=d//math.gcd(d,q)
    return S.inv()*Q

def corridor(C,q):
    # Literal ordering of abstract supports: L_0,L_1,L_2,V_0,V_1,V_2.
    # Matrix fixtures test algebra, not native W morphisms.
    dim=C.cols
    forb=[set(range(i+1,3))|set(range(3,i+3))for i in range(3)]
    def test(I):
        return C[sorted(I),:]
    Ks=[kernel(test(x))for x in forb]
    edges=[forb[i]|forb[i+1]for i in range(2)]
    J=[kernel(test(x))for x in edges]
    JJ=[representatives(x,q)for x in J]
    KK=[representatives(x,q)for x in Ks]
    # Check integral kernel of the sum via ordinary partial sums and
    # compare its image dimension to the canonical adjacent parametrization.
    U=Matrix.hstack(*Ks); X=kernel(U)
    assert X.cols==sum(z.cols for z in J)
    for z in X.columnspace():
        v0=(Ks[0]*z[:Ks[0].cols,0])
        v1=(Ks[1]*z[Ks[0].cols:Ks[0].cols+Ks[1].cols,0])
        assert member(J[0],v0) and member(J[1],v0+v1)
    choices=[]
    for i,rs in enumerate(JJ):
        fi=test(edges[i]); vv={}
        for t in itertools.product(range(q),repeat=dim):
            if any(mod(fi*Matrix(t),q)):continue
            a=min(tuple((u+v)%q for u,v in zip(t,h))for h in rs)
            vv[a]=1
        choices.append(sorted(vv))
    DA,SA,TA=smith(U)
    exact=target_torsion(DA,q)
    output=set(); n0=0
    for tup in itertools.product(*choices):
        a,b=tup
        diff=[a,tuple((y-x)%q for x,y in zip(a,b)),tuple(-x%q for x in b)]
        if any(t not in r for t,r in zip(diff,KK)):continue
        y=zeros(dim,1)
        for t,r in zip(diff,KK):
            y+=r[t]
        assert not any(mod(y,q))
        v=y.applyfunc(lambda n:n//q)
        output.add(quotient_coord(DA,SA,v))
        n0+=1
    assert output==exact and len(output)==n0
    return n0,math.prod(map(len,choices))

def lift(A, y):
    D,S,T=smith(A)
    b=S*y
    cs=zeros(A.cols,1)
    for i,v in enumerate(b):
        if i<min(D.shape) and D[i,i]:
            div=int(D[i,i]);assert not v%div
            cs[i]=v//div
        else:assert not v
    x=T*cs
    assert A*x==y
    return x

def depth(A,sel,p,j,k):
    n=A.rows;B=A[sel:,:];U=kernel(B); top=A[:sel,:]*U
    D,S,T=smith(B)
    H=p**(j+k);q=p**j
    targets=target_torsion(D,q)
    root=root_matrix(A,H)[sel:,:]
    passed=set()
    for t in targets:
        y=S.inv()*Matrix(t)
        coeff=lift(B,H*y)
        u=-A[:sel,:]*coeff
        cond=member(Matrix.hstack(top,H*Matrix.eye(sel)),u)
        assert member(root,y)==cond
        c0=-A[:sel,:]*lift(B,q*y)
        assert member(top,u-p**k*c0)
        if cond:passed.add(t)
    miss=p_len(len(targets)//len(passed),p)
    Udiag=smith(Matrix.hstack(top,H*Matrix.eye(sel)))[0]
    Usize=p_len(math.prod(abs(int(Udiag[i,i]))for i in range(sel)),p)
    assert (j+k)*miss<=j*Usize
    return miss,Usize

def checks():
    rng=Random(882072)
    cases=nontrivial=strict=0
    for _ in range(48):
        C=Matrix(6,4,[rng.randrange(-2,3)for _ in range(24)])
        for q in (2,3):
            a,b=corridor(C,q)
            cases+=1;nontrivial+=a>1;strict+=a<b
    assert nontrivial and strict
    print("Source corridor: %d exact kernels, %d nontrivial and %d stricter than independent edges."%(cases,nontrivial,strict))
    cases=missed=0
    for _ in range(32):
        A=Matrix(4,4,[rng.randrange(-4,5)for _ in range(16)])
        P=A
        # The selected primitive plane is generated rationally by the first
        # two columns below, with the original last two ambient reads retained.
        P[2,0]=P[3,0]=P[2,1]=P[3,1]=0
        if not P[:2,:2].det():continue
        for p,(j,k) in itertools.product((2,3,5),((1,0),(1,1),(2,1),(1,3))):
            a,b=depth(P,2,p,j,k)
            cases+=1;missed+=a>0
    assert missed
    print("Depth lag: %d exact connecting maps, %d strict carried-at-depth gaps."%(cases,missed))
    for p,c in itertools.product((2,3,5),range(1,7)):
        A=Matrix([[p**c,1],[0,p]])
        assert depth(A,1,p,1,c-1)==(1,c)
        assert depth(A,1,p,1,c)==(0,c)
    print("Eighteen sharp delayed carries; the next depth clears each exact obstruction.")
    whole=Matrix([[2**4,1],[0,2],[0,1]])
    assert depth(whole,1,2,1,0)[0]==0
    assert depth(whole[:2,:],1,2,1,0)[0]==1
    print("A full outer read removes a false apparent root after clipping (abstract control).")

if __name__=="__main__":
    checks()
