#!/usr/bin/env python3
"""Replay two exact raw lifts on the fixed four-bit stock, with unchanged marks."""
from fractions import Fraction
from itertools import product

def words(n):
    return tuple(tuple((r >> j) & 1 for j in range(n)) for r in range(1 << n))

def mat(m,n,f):
    return tuple(tuple(f(i,j) for j in range(n)) for i in range(m))

def mul(a,b):
    return mat(len(a),len(b[0]),lambda i,j: sum(a[i][v]*b[v][j] for v in range(len(b))))

def add(*a):
    return mat(len(a[0]),len(a[0][0]),lambda i,j:sum(x[i][j] for x in a))

def scale(a,c):
    return tuple(tuple(c*x for x in row) for row in a)

def reduce(a,q):
    return tuple(tuple(x%q for x in row) for row in a)

def trans(a):
    return tuple(zip(*a))

def delta(n,k):
    return mat(1<<n,1,lambda i,j:int(i==k))

def eye(n):
    return mat(n,n,lambda i,j:int(i==j))

def unit(n):
    return tuple((1,) for _ in words(n))


def powers(A,v,degree):
    out=[v]
    for _ in range(degree):
        out.append(mul(A,out[-1]))
    return out

def restrict(n,k,s):
    a,b=words(n-1),words(n)
    return mat(len(a),len(b),lambda i,j:int(b[j][k]==s and a[i]==b[j][:k]+b[j][k+1:]))

def move(n,change):
    w=words(n)
    return mat(len(w),len(w),lambda i,j:int(w[i]==change(w[j])))

def raise_bit(n,k):
    return move(n,lambda w:None if w[k] else w[:k]+(1,)+w[k+1:])

def lower_bit(n,k):
    return trans(raise_bit(n,k))

def eval_rows(a,rows):
    return tuple(a[i] for i in rows)

def det(a):
    # Fraction elimination is independent of the unit-triangular theoretical proof.
    q=[list(map(Fraction,row)) for row in a]
    d=Fraction(1)
    for n in range(len(q)):
        j=next((k for k in range(n,len(q)) if q[k][n]),None)
        if j is None: return 0
        if n!=j:
            q[n],q[j]=q[j],q[n]
            d=-d
        s=q[n][n]
        d*=s
        for k in range(n+1,len(q)):
            t=q[k][n]/s
            for i in range(n,len(q)):
                q[k][i]-=t*q[n][i]
    assert d.denominator==1
    return d.numerator

def dot(a,b):
    return Fraction(sum(x[0]*y[0] for x,y in zip(a,b)),len(a))

def model(L,U,n):
    R0,R1=restrict(n+1,n,0),restrict(n+1,n,1)
    J0,J1=trans(R0),trans(R1)
    Q=add(R0,R1)
    S=add(mul(J0,mul(L,R0)),mul(J1,mul(add(U,scale(L,-1)),R0)),mul(J1,mul(U,R1)))
    assert mul(R0,S)==mul(L,R0)
    assert mul(Q,S)==mul(U,Q)
    return S,R0,Q

def poly_prod(P,Q,caps):
    out={}
    for i,a in P.items():
        for j,b in Q.items():
            k=tuple(x+y for x,y in zip(i,j))
            if all(x<c for x,c in zip(k,caps)):
                out[k]=out.get(k,0)+a*b
    return out

def poly_powers(T,caps,max_power):
    out=[{(0,)*len(caps):1}]
    for _ in range(max_power):
        out.append(poly_prod(out[-1],T,caps))
    return out

def lin_comb(cols,coeff,length):
    return add(tuple((0,) for _ in range(length)),*(scale(cols[j],c) for j,c in coeff.items()))

def moebius(f):
    m=[]
    for mask in range(8):
        m.append(sum((-1)**((mask^n).bit_count())*f[n][0] for n in range(8) if mask&n==n))
    return m

def ell(f):
    c=moebius(f)
    return c[2]-c[3]-c[6]+Fraction(c[5]+c[7],2)

# A cyclic pair minor, checking the side assumptions in the smallest genuine restriction.
Nx,Ny=(raise_bit(2,k) for k in range(2))
L=add(Nx,mul(lower_bit(2,0),Ny))
U=add(Nx,Ny,mul(Nx,Ny))
S,R,Q=model(L,U,2)
assert det(trans(tuple(tuple(v[i][0] for i in range(4)) for v in powers(S,unit(3),3))))==1
M=mul(mat(4,4,lambda i,j:int(i==j==3)),add(scale(eye(4),2),scale(Nx,-3),scale(Ny,-3),scale(mul(Nx,Ny),4)))
assert M[3]==(4,-3,-3,2) and all(not any(r) for r in M[:3])
R0,R1=restrict(3,2,0),restrict(3,2,1)
T=add(mul(trans(R0),mul(U,R0)),mul(trans(R1),mul(U,R1)),mul(add(trans(R0),scale(trans(R1),-1)),mul(M,add(R0,R1))))
minor=trans(tuple(tuple(v[i][0] for i in (0,1,3,7)) for v in powers(T,unit(3),3)))
assert det(minor)==-32
print("pair cyclic minors: anchored +1, both-pair-faces −32")

mid_poly=poly_powers({(1,0):1,(0,1):1,(1,1):1},(4,2),7)
end_poly=poly_powers({w:1 for w in words(3) if any(w)},(2,2,2),7)
end_cols={w:tuple((int(all(i>=j for i,j in zip(x,w))),) for x in words(3)) for w in words(3)}
Fend=[lin_comb(end_cols,c,8) for c in end_poly]
assert Fend[3]==scale(delta(3,7),6)
assert [ell(v) for v in Fend]==[0,0,0,3,0,0,0,0]
stage={}
operators={}
for variant,(p,q,b) in product(('anchored','both-pair-faces'),((0,1,2),(1,2,0))):
    Np,Nq=(raise_bit(3,i) for i in (p,q))
    U=add(Np,Nq,mul(Np,Nq))
    L=add(Np,mul(lower_bit(3,p),Nq))
    A,R0,Q=model(L,U,3)
    J0,J1=trans(R0),trans(restrict(4,3,1))
    if variant=='both-pair-faces':
        P=mat(8,8,lambda i,j:int(i==j and words(3)[i][p] and words(3)[i][q]))
        M=mul(P,add(scale(eye(8),2),scale(Np,-3),scale(Nq,-3),scale(mul(Np,Nq),4)))
        A=add(mul(J0,mul(U,R0)),mul(J1,mul(U,restrict(4,3,1))),mul(add(J0,scale(J1,-1)),mul(M,Q)))
        assert mul(U,M)==scale(U,0)
        assert mul(M,unit(3))==mul(M,mul(U,unit(3)))==scale(unit(3),0)
        assert mul(Q,A)==mul(U,Q)
        # A nonzero ignored r=1 input reaches r=0, forbidding that face quotient.
        assert mul(R0,mul(A,J1))!=scale(U,0)
    B=raise_bit(4,b)
    assert mul(A,B)==mul(B,A)
    A2=mul(A,A)
    assert mul(A2,A2)==scale(A,0)
    for side in (p,q):
        r=restrict(4,side,0)
        other=q if side==p else p
        w=raise_bit(3,other-int(other>side))
        if variant=='anchored' and side==p:
            assert mul(r,A)!=mul(w,r)
        else:
            assert mul(r,A)==mul(w,r)
    r=restrict(4,b,0)
    p0,q0=p-int(p>b),q-int(q>b)
    U_b=add(raise_bit(2,p0),raise_bit(2,q0),mul(raise_bit(2,p0),raise_bit(2,q0)))
    L_b=add(raise_bit(2,p0),mul(lower_bit(2,p0),raise_bit(2,q0)))
    A_b,R0_b,Q_b=model(L_b,U_b,2)
    if variant=='both-pair-faces':
        Np,Nq=(raise_bit(2,i) for i in (p0,q0))
        M_b=mul(mat(4,4,lambda i,j:int(i==j==3)),add(scale(eye(4),2),scale(Np,-3),scale(Nq,-3),scale(mul(Np,Nq),4)))
        J0_b,J1_b=trans(R0_b),trans(restrict(3,2,1))
        A_b=add(mul(J0_b,mul(U_b,R0_b)),mul(J1_b,mul(U_b,restrict(3,2,1))),mul(add(J0_b,scale(J1_b,-1)),mul(M_b,Q_b)))
    assert mul(r,A)==mul(A_b,r) and mul(r,B)==scale(r,0)
    v=unit(4)
    Tfull=add(A,B,mul(A,B))
    all_mids={(j,k):mul(B if k else eye(16),s) for j,s in enumerate(powers(A,v,3)) for k in (0,1)}
    assert all(v[0][0]==int(i==(0,0)) and v[8][0]==int(i==(0,0)) for i,v in all_mids.items())
    terminal={(j,k):mul(raise_bit(3,b) if k else eye(8),s) for j,s in enumerate(powers(U,unit(3),3)) for k in (0,1)}
    assert all(mul(Q,col)==scale(terminal[m],2) for m,col in all_mids.items())
    actual=powers(Tfull,v,7)
    assert actual==[lin_comb(all_mids,c,16) for c in mid_poly]
    assert [mul(Q,v) for v in actual]==[scale(v,2) for v in Fend]
    a3,a3b=all_mids[3,0],all_mids[3,1]
    normal=1 if variant=='anchored' else 8
    for i,w in enumerate(words(4)):
        assert a3[i][0]==normal*w[p]*w[q]*(1-2*w[3])
        assert a3b[i][0]==w[b]*a3[i][0]
    assert (dot(a3,a3),dot(a3,scale(a3b,4)),dot(scale(a3b,4),scale(a3b,4)))==tuple(normal**2*x for x in (Fraction(1,4),Fraction(1,2),2))
    for h in range(1,19):
        qh=3**h
        fresh=reduce(scale(actual[3],3**(h-1)),qh)
        assert fresh==reduce(scale(a3,3**(h-1)),qh)!=scale(a3,0)
        assert reduce(scale(actual[3],3**h),qh)==scale(a3,0)
        assert reduce(actual[4],3)!=scale(a3,0) and actual[4]==scale(a3b,4)
        assert reduce(mul(Q,fresh),qh)==scale(Fend[3],0)
        divided=tuple((x[0]*3**(h-1)//qh,) for x in Fend[3])
        assert scale(divided,qh)==scale(Fend[3],3**(h-1)) and ell(divided)==1
    stage[variant,p,q,b]=actual
    operators[variant,p,q,b]=A
    print(f"{variant} pair {p}{q}: complete first/second legs, true depth 1–18 classes")
V=stage['both-pair-faces',0,1,2]
W=stage['both-pair-faces',1,2,0]
assert [V[k] for k in (0,1,2,4)]==[W[k] for k in (0,1,2,4)]
assert add(V[3],scale(W[3],-1))==tuple((8*w[1]*(w[0]-w[2])*(1-2*w[3]),) for w in words(4))
# Show both pair-symmetric realisations have distinct fresh columns at every depth.
for h in range(1,19):
    assert reduce(scale(V[3],3**(h-1)),3**h)!=reduce(scale(W[3],3**(h-1)),3**h)
print("both bracketings: shared ordinary four columns, distinct marked fresh columns")

# The genuine letter permutation (1 3) on the star-bit frame swaps x and z.
P3=move(3,lambda w:(w[2],w[1],w[0]))
P4=move(4,lambda w:(w[2],w[1],w[0],w[3]))
left=operators['both-pair-faces',0,1,2]
right=operators['both-pair-faces',1,2,0]
assert mul(P4,left)==mul(right,P4)
assert mul(P4,raise_bit(4,2))==mul(raise_bit(4,0),P4)
assert mul(Q,P4)==mul(P3,Q)
assert [mul(P4,v) for v in V]==W
assert all(ell(mul(P3,delta(3,i)))==ell(delta(3,i)) for i in range(8))
# No common residue on the fixed literal axes can have a primitive mixed mark.
def supported_mean_zero(pair):
    axes=[i for i,w in enumerate(words(4)) if not w[3] and w[pair[0]] and w[pair[1]]]
    S=set()
    for c in product(range(3),repeat=len(axes)):
        rows=[0]*16
        for i,z in zip(axes,c):
            rows[i]=z
            rows[i+8]=-z%3
        S.add(tuple((v,) for v in rows))
    return S
X=supported_mean_zero((0,1)); Y=supported_mean_zero((1,2))
assert (len(X),len(Y),len(X&Y))==(9,9,3)
for c in X&Y:
    assert reduce(mul(raise_bit(4,0),c),3)==scale(c,0)
    assert reduce(mul(raise_bit(4,2),c),3)==scale(c,0)
print("literal x/z relabeling commutes; all three common supported mod-3 residues lose both mixed marks")
