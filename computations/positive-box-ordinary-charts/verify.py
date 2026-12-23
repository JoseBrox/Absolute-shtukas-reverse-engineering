#!/usr/bin/env python3
"""Exact residue and ordinary-lattice checks on a compensated two-parameter box."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
from sympy import Matrix, eye, diag
from sympy.matrices.normalforms import hermite_normal_form as hnf

Q={'1+':2,'1-':7,'2+':7,'2-':2,'3+':2,'3-':7}
R={'1+':(1,2,0),'1-':(1,0,0),'2+':(1,1,1),'2-':(0,1,0),'3+':(1,0,3),'3-':(0,0,1)}
d=F(1,4800); ell=4*d; v=F(2,3); g=F(1,120)
tt=('1+','2+','3+'),('1-','2+','3+'),('1-','2-','3+'),('1-','2-','3-')
atoms=[(v,tt[0],tt[0]),(F(1,12),tt[1],tt[1]),(d,tt[2],tt[1]),
       (F(1,12)-d,tt[2],tt[2]),(F(1,6),tt[3],tt[3])]
A={'1','2','3'}
left=[(v-ell-2*g,A,A),(ell,A,{'2','3'}),(ell,set(),{'3'}),
      (g,{'1','2'},{'1','2'}),(g,{'3'},{'3'}),(g,{'1'},{'1'}),(g,{'2','3'},{'2','3'}),
      (2-(v+ell+2*g),set(),set())]
assert sum(w for w,*_ in atoms)==1 and sum(w for w,*_ in left)==2

def mat(ns, paid):
    return Matrix.hstack(*(Matrix(R[r])*(Q[r] if r[0] in paid else 1) for r in ns))

def rankp(A,p):
    a=[[int(x)%p for x in A.row(i)] for i in range(A.rows)];h=0
    for j in range(A.cols):
        i=next((k for k in range(h,A.rows) if a[k][j]),None)
        if i is None:
            continue
        a[i],a[h]=a[h],a[i]
        inv=pow(a[h][j],-1,p)
        a[h]=[x*inv%p for x in a[h]]
        for i in range(h+1,A.rows):
            t=a[i][j];a[i]=[(x-t*y)%p for x,y in zip(a[i],a[h])]
        h+=1
    return h

def as_int(A):
    assert all(x.q==1 for x in A)
    return A.applyfunc(int)

PRIMES = (2, 3, 7)
ZERO = (0, 0, 0)


def enlarge(space, vector, p):
    return {tuple((x + a*y) % p for x, y in zip(v, vector))
            for v in space for a in range(p)}


def column_space(A, p):
    result = {ZERO}
    for j in range(A.cols):
        result = enlarge(result, tuple(int(x)%p for x in A[:,j]), p)
    return result


def joint_frame(B, C, p):
    U, V = column_space(B,p), column_space(C,p)
    whole = ((1,0,0),(0,1,0),(0,0,1))
    frame, span = [], {ZERO}
    for vectors in (sorted(U & V), sorted(U), sorted(V), whole):
        for x in vectors:
            if x not in span:
                frame.append(x)
                span = enlarge(span,x,p)
    assert len(frame)==3
    Fp = Matrix.hstack(*(Matrix(x) for x in frame))
    factor = pow(int(Fp.det())%p, -1, p)
    frame[0] = tuple(x*factor%p for x in frame[0])
    Fp = Matrix.hstack(*(Matrix(x) for x in frame))
    assert Fp.det()%p==1
    return Fp, [[x in W for x in frame] for W in (U,V)]


def elementary_factors(Fp,p):
    A = [[int(x)%p for x in Fp.row(i)] for i in range(3)]
    logged = []
    def add(i,j,x):
        if x%p:
            A[i] = [(a+x*b)%p for a,b in zip(A[i],A[j])]
            logged.append((i,j,x%p))
    for j in range(3):
        if A[j][j]==0:
            k=next(k for k in range(j+1,3) if A[k][j])
            add(j,k,1)
        for i in range(3):
            if i!=j and A[i][j]:
                add(i,j,-A[i][j]*pow(A[j][j],-1,p))
    assert all(A[i][j]==0 for i in range(3) for j in range(3) if i!=j)
    factors = [(i,j,-x) for i,j,x in logged]
    for i in (0,1):
        a=A[i][i]
        # diag(a,a^(-1)) on the (i,2) plane, each factor determinant +1.
        factors.extend([(i,2,a-1),(2,i,1),(i,2,pow(a,-1,p)-1),(2,i,-a)])
    return factors


def simultaneous_hnfs(B,C):
    basis = eye(3)
    d = [[1]*3 for _ in range(2)]
    local_frames = []
    for p in PRIMES:
        Fp, retained = joint_frame(B,C,p)
        local_frames.append(Fp)
        for s in range(2):
            for j in range(3):
                if not retained[s][j]:
                    d[s][j] *= p
        rest=prod(q for q in PRIMES if q!=p)
        for i,j,x in elementary_factors(Fp,p):
            basis[:,j] += (x*rest*pow(rest,-1,p)%42)*basis[:,i]
    assert basis.det()==1
    for p,Fp in zip(PRIMES,local_frames):
        assert all((u-v)%p==0 for u,v in zip(basis,Fp))
    assert [hnf(basis*diag(*row)) for row in d]==[hnf(B),hnf(C)]
    return hnf(basis*diag(*(lcm(d[0][j],d[1][j]) for j in range(3))))




def central(u,y):
    return {'1':v-4*u-(F(7,2)+6*u)*y,'2':v+y,'3':v+4*u+(F(5,2)+6*u)*y}

def from_names(ns):
    return Matrix.hstack(*(Matrix(R[j]) for j in ns))

def box(points):
    values=[central(u,y) for u,y in points]
    t2=[F(3,4)+u for u,y in points]
    rr=sorted({v,F(5,6),*t2})
    right=[(v,[tt[0]]*len(points)),(F(1,6),[tt[3]]*len(points))]
    for a0,a1 in zip(rr,rr[1:]):
        z=(a0+a1)/2
        right.append((a1-a0,[tt[1] if z<T else tt[2] for T in t2]))
    vv=sorted({x for line in values for x in line.values()} | {v})
    def static(s): return [s]*len(points)
    left=[(vv[0]-2*g,static(A),'fixed'),
          (g,static({'1','2'}),'fixed'),(g,static({'3'}),'fixed'),
          (g,static({'1'}),'fixed'),(g,static({'2','3'}),'fixed'),
          (2-(vv[-1]+2*g),static(set()),'fixed')]
    for x0,x1 in zip(vv,vv[1:]):
        t=(x0+x1)/2
        left.append((x1-x0,[{r for r,z in line.items() if z>=t} for line in values], 'low' if t<v else 'high'))
    assert sum(w for w,_ in right)==1 and sum(w for w,_,_ in left)==2
    means={p:[F(0)]*len(points) for p in PRIMES}
    n=0
    for (rw,Ns),(lw,masks,typ) in product(right,left):
        B=[mat(ns,ps) for ns,ps in zip(Ns,masks)]
        right_moves=any(ns!=Ns[0] for ns in Ns)
        diaglist=[[1]*3 for A0 in B]
        Ctotal=eye(3)
        for p in PRIMES:
            spaces=[column_space(A0,p) for A0 in B]
            if not right_moves and p in (2,7):
                C=from_names(Ns[0])
            elif right_moves and typ!='fixed' and p==2:
                C=from_names(('1-','2-','2+'))
            elif right_moves and typ=='low' and p==7:
                C=from_names(('3+','2-','1-'))
            elif right_moves and typ=='high' and p==7:
                C=from_names(('1-','3+','2-'))
            else:
                k=next((k for k in range(len(B)) if spaces[k]!=spaces[0]),0)
                assert all(W in (spaces[0],spaces[k]) for W in spaces)
                C,_=joint_frame(B[0],B[k],p)
            C[:,0] *= pow(int(C.det())%p,-1,p)
            C=C.applyfunc(lambda z:int(z)%p)
            rest=42//p
            for i,j,z in elementary_factors(C,p):
                Ctotal[:,j] += (z*rest*pow(rest,-1,p)%42)*Ctotal[:,i]
            cols=[tuple(int(x) for x in C[:,i]) for i in range(3)]
            for k,W in enumerate(spaces):
                trial={ZERO}
                for i,z in enumerate(cols):
                    if z in W:
                        trial=enlarge(trial,z,p)
                    else:
                        diaglist[k][i]*=p
                        means[p][k]+=rw*lw/6
                assert trial==W
        assert Ctotal.det()==1
        for A0,dg in zip(B,diaglist):
            assert hnf(A0)==hnf(Ctotal*diag(*dg))
        meet=as_int(42*hnf(Matrix.hstack(*(as_int(42*A0.inv().T) for A0 in B))).inv().T)
        expected=hnf(Ctotal*diag(*(lcm(*(ds[j] for ds in diaglist)) for j in range(3))))
        assert hnf(meet)==expected
        n+=1
    assert all(vs==[mu]*len(points) for vs,mu in zip(means.values(),[F(7,36),F(1,18),F(5,36)]))
    print(len(points), "positive readings;",n,"original block CRT/HNF and ordinary meets; all marginal means equal")

b=F(1,4800)
corners=tuple(product((0,b),(0,b/4)))
box(corners+((b/4,7*b/32),))
box(corners+((b/3,b/10),(b/6,b/9),(5*b/6,b/7),(2*b/3,b/5)))
def atom(u,y,r,t):
    V=central(u,y)
    return mat(tt[1] if u>=r else tt[2],{j for j,z in V.items() if z>=v+t})
for p, r, points in ((2,b/2,((b/4,0),(-b/2,b/2),(3*b/4,0))),
                      (7,b/4,((b/8,-b/2),(b/2,b/2),(b/2,-b)))):
    A0=[atom(u,y,r,b/4) for u,y in points]
    W=[column_space(A,p) for A in A0]
    assert len(set(map(frozenset,W)))==3 and all(len(U)==p*p for U in W)
    assert len(W[0]&W[1]&W[2])==p
    K=as_int(42*hnf(Matrix.hstack(*(as_int(42*A.inv().T) for A in A0))).inv().T)
    assert abs(K.det())%p**2==0 and abs(K.det())%p**3!=0
    print(p,"signed physical configuration: incompatible common-line planes; ordinary meet capped loss 2")

r,t=b/2,F(13,16)*b
A0=[atom(u,y,r,t) for u,y in corners]
A1=atom(b/4,7*b/32,r,t)
b2=R['2+']
assert all(b2 in column_space(A,2) for A in A0) and b2 not in column_space(A1,2)
print("positive one-slot four-corner interior obstruction: rank b²/192")
