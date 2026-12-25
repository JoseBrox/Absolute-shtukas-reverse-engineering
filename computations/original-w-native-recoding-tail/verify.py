#!/usr/bin/env python3
"""AP28M exact finite algebra controls in the original pinned context (SymPy)."""
import hashlib,itertools,json,random,sys
from fractions import Fraction as Q
from sympy import Matrix, Rational as R, eye, zeros, diag

src=json.load(sys.stdin)
assert set(src)==set('wgrbhix')
for k,h in [('b','616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49'),('h','2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92'),('i','eef0f19635f4aee4301f5a12b52364acbdde651c68cab7ce8358c091ed600e3e')]:
    assert hashlib.sha256(src[k].encode()).hexdigest()==h
for k,h in [('w','4ec4ba21b29038f0eb9bf2f54962922378587d44'),('g','8bfba0a55128c5005aa668121edff18e87274af9'),('r','25923205a278c5986edac3827ad7a55a7655f6f2'),('x','4f78b9b697587add1dd64d147ed4f3983f0226dd')]:
    x=src[k].encode()
    assert hashlib.sha1(f'blob {len(x)}'.encode()+b'\0'+x).hexdigest()==h
assert 'same all-ones paths' in src['r'] and 'gR(v)=Q(v)' in src['r']
for x,y in itertools.product(range(2),repeat=2):
    a,b=x,x^y
    assert a==x and (a^b)==y and (a,a^b)==(x,y)

# Exact Phi endpoints: truncated alternating Gaussian integrals, and
# independently justified rational (2*pi)^(-1/2) bracket.
def atan_bounds(x):
    low=sum(((-1)**j*x**(2*j+1)/(2*j+1) for j in range(10)),Q(0))
    return low,low+x**21/21
al,au=atan_bounds(Q(1,5)); bl,bu=atan_bounds(Q(1,239))
pi_l,pi_u=16*al-4*bu,16*au-4*bl
c_l,c_u=Q(3989,10000),Q(399,1000)
assert 2*pi_u*c_l*c_l<1<2*pi_l*c_u*c_u
def cdf_bounds(x):
    v=Q(0); p=Q(1)
    for j in range(12):
        v+=p*x/(2*j+1)
        p*=-x*x/(2*(j+1))
    return Q(1,2)+c_l*v,Q(1,2)+c_u*(v+p*x/25)
assert cdf_bounds(Q(9,20))[0]>Q(2,3)
assert cdf_bounds(Q(19,20))[1]<Q(5,6)
r=Q(1,192000000)
assert Q(9,20)+3*r/2 < Q(19,20)-Q(1,96000)-13*r/16

def rank3(a):
    rows=[[int(a[i,j])%3 for j in range(a.cols)] for i in range(a.rows)]
    q=0
    for j in range(a.cols):
        k=next((k for k in range(q,a.rows) if rows[k][j]),None)
        if k is None: continue
        rows[k],rows[q]=rows[q],rows[k]
        inv=pow(rows[q][j],-1,3)
        rows[q]=[(x*inv)%3 for x in rows[q]]
        for k in range(q+1,a.rows):
            c=rows[k][j]
            rows[k]=[(a-c*b)%3 for a,b in zip(rows[k],rows[q])]
        q+=1
    return q

def npos(x):
    x=Matrix(x); q=0
    while x.rows:
        n=x.rows
        i=next((j for j in range(n) if x[j,j]),None)
        if i is not None:
            v=x[i,i]; t=[j for j in range(n) if i!=j]
            u=x.extract(t,[i]);x=x.extract(t,t)-u*u.T/v
            q+=1 if v>0 else 0;continue
        ij=next(((i,j) for i in range(n) for j in range(i) if x[i,j]),None)
        if ij is None: break
        t=[k for k in range(n) if k not in ij]
        u=x.extract(t,ij);x=x.extract(t,t)-u*x.extract(ij,ij).inv()*u.T
        q+=1
    return q

rng=random.Random(28)
for trial in range(24):
    a=1+trial%3; p0=1+trial%2; r0=1+(trial//2)%2
    p=p0+2*a; r=r0+a
    B=Matrix(p,r,lambda i,j:rng.randrange(-4,5))
    for i in range(p0,p):
        for j in range(r0):B[i,j]=0
    # General rational estimate for a chosen nonzero mod-3 minor.
    ids=list(range(p0,p0+a)); sp=list(range(p0+a,p))
    cols=list(range(r0,r))
    for i in range(a):
        for j in range(a):
            if i>=j:B[p0+i,r0+j]=rng.choice((1,2,4,5)) if i==j else 0
    assert rank3(B[p0:,r0:])>=rank3(B)-p0
    F=B.extract(ids,cols);G=B.extract(sp,cols)
    assert int(F.det())%3!=0
    K=3+trial
    c=max(1,sum(abs(x) for x in F.inv()))
    d=sum(abs(x) for x in G)
    M=126*(1+int(c*(K+d)/126))
    assert M/c-d>K
    # old grade coordinates and test arrows already exist. Only the new
    # physical count uses the indicated unimodular frame change.
    S=eye(p+r)
    for i,j in zip(sp,ids):S[i,j]=M
    H=S.T*S
    oi=list(range(p0))+list(range(p,p+r0))
    assert S.det()==H.det()==1 and H.extract(oi,oi)==eye(len(oi))
    g=Matrix.vstack(Matrix.hstack(eye(p),B),Matrix.hstack(zeros(r,p),-eye(r)))
    u=S*g*S.inv()
    assert g*g==u*u==eye(p+r)
    assert all(int(x)%126==0 for x in (u-g))
    assert u.extract(oi,oi)==g.extract(oi,oi)
    assert u[:p,p:].extract(sp,cols)==G+M*F
    assert npos(u.T*u-K*K*eye(p+r))>=a
    A=u.T-u;X=u.T*u
    assert A.T*A==X+X.inv()-2*eye(p+r)
    assert (-A[:p,p:])==u[:p,p:]
    # Exact exterior identity on all indicated receiving columns.
    minor=A.extract(ids,[p+j for j in cols]).det()
    assert abs(minor)>=1 and int(minor)%3!=0

phi=(1+__import__('sympy').sqrt(5))/2
assert __import__('sympy').simplify(phi-1/phi)==1
for d in range(1,9):
    u=Matrix([[1,d],[0,-1]])
    x=u.T*u
    # Eigenvalues of x are reciprocal roots, and since s-1/s=d the
    # largest singular is at least phi. d=1 certifies exact threshold.
    assert x.det()==1 and x.trace()==2+d*d
    assert (u.T-u).T*(u.T-u)==d*d*eye(2)

print('W, GC, EX, literal recoding and AP28B/H/I: exact pins')
print('4 original bit actions and directed original cutoff separation')
print('24 native-chart algebra controls: rank, unit frames, congruence, inertia')
print('24 involutive skew identities and 8 exact reciprocal threshold controls')
