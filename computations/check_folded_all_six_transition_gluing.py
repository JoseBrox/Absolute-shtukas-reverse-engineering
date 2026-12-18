#!/usr/bin/env python3
"""Physical partition aliases, signed integral cocycle, and shared-flag criteria."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import sympy as S

V=list(product((-1,1),repeat=4)); ix={w:j for j,w in enumerate(V)}
sites=tuple(range(4)); A=(0,1);B=(2,3); AB={A,B}
def subsets(T):return [r for k in range(len(T)+1) for r in combinations(T,k)]
M={}
for I in subsets(sites)[1:]:M["B",I]=[tuple(w[j] for j in I) for w in V]
for i,j in combinations(sites,2):
    carry=subsets(tuple(k for k in sites if k not in (i,j)))
    for a,b in product((-1,1),repeat=2):
        for C in carry:M["U",i,j,a,b,C]=[(int(w[i]==a and w[j]==b),*(w[k] for k in C)) for w in V]
    for (u,v),a in product(((i,j),(j,i)),(-1,1)):
        for C in carry:M["C",u,v,a,C]=[(w[u],w[v] if w[u]==a else 0,*(w[k] for k in C)) for w in V]
for (i,j),(k,l) in ((A,B),(B,A)):
    for a,b in product((-1,1),repeat=2):
        M["UP",i,j,a,b]=[(int(w[i]==a and w[j]==b),w[k]*w[l]) for w in V]
    M["P",i,j]=[w[i]*w[j] for w in V]
    for C in subsets((k,l))[1:]:
        M["PB",i,j,C]=[(w[i]*w[j],*(w[k] for k in C)) for w in V]
M["PP",]=[(w[0]*w[1],w[2]*w[3]) for w in V]
def part(X):
    seen={};return tuple(seen.setdefault(x,len(seen)) for x in X)
old={part(X):z for z,X in M.items()}
assert len(old)==len(M)==224
def fold(w,S0):
    u=list(w)
    for i,j in S0:u[j]*=u[i]
    return tuple(u)
def alias(S0,z):
    return old.get(part([M[z][ix[fold(w,S0)]] for w in V]))
def coefficients(z):
    _,i,j,a,C=z
    return tuple(Q(1) if k==i or k in C else Q(1,2) if k==j else 0 for k in sites)

def group(S0,z):
    z1=alias(S0,z)
    if z1 is None:return None
    if z[0] in ("B","PB","P","PP"):return "pure"
    if z[0]=="C":
        assert z1==z and all(coefficients(z)[i]>=coefficients(z)[j] for i,j in S0)
        return "same split"
    if z[1:3] in S0:return "different folded-own"
    if z[1:3] in AB:return "same other quartet"
    assert z1==z and z[0]=="U"
    assert all(j not in z[1:3] and j not in z[5] for i,j in S0)
    return "same cross quartet"

expect={1:{"pure":24,"same split":52,"same other quartet":20,"same cross quartet":16,"different folded-own":20},
        2:{"pure":24,"same split":28,"same cross quartet":4,"different folded-own":40}}
four=((),(A,),(B,),(A,B))
res={}
for F in four[1:]:
    c=Counter(group(F,z) for z in M if group(F,z) is not None)
    assert c==expect[len(F)]
    Q0={z for z in M if group(F,z) not in (None,"different folded-own")}
    res[F]=Q0
    print(F,"physical aliases",sum(c.values()),"actual common",len(Q0),dict(c))
assert res[A,B]==res[A,]&res[B,]
assert len(res[A,B])==56

# Exact integral signed fold, pure coordinate and graph status.
T=S.Matrix([[1,0,0,0],[0,-1,1,0],[0,0,1,0],[0,0,0,1]])
I4=S.eye(4)
e=[I4[:,i] for i in range(4)]
assert T*T==I4 and abs(T.det())==1
assert T*e[0]==e[0] and T*e[3]==e[3]
assert T*e[1]==-e[1] and T*e[2]==e[1]+e[2] and T*(e[1]+e[2])==e[2]
naive=T.copy();naive[1,1]=1
assert naive**2-I4==2*S.Matrix(4,4,lambda i,j: int((i,j)==(1,2)))
ops={F:S.kronecker_product(T if A in F else I4,T if B in F else I4) for F in four}
def xor(F0,F1):return tuple(z for z in (A,B) if (z in F0)!=(z in F1))
for F0,F1,F2 in product(four,repeat=3):
    assert ops[xor(F1,F2)]*ops[xor(F0,F1)]==ops[xor(F0,F2)]
    for w in V:assert fold(fold(w,xor(F0,F1)),xor(F1,F2))==fold(w,xor(F0,F2))

# Unit witness against equality of folded own cut, including characteristic two.
# First two coordinates high targets, next two sources, last two low targets.
h1,h2,j1,j2,l1,l2=[S.eye(6)[:,i] for i in range(6)]
for c in (0,1):
    g1=j1+l1;g2=j2+c*l2
    Tg2=j1+j2+c*l2
    assert Tg2==g1+g2-l1
    R=S.Matrix.hstack(h1,h2,g1,g2,Tg2)
    assert abs(R.extract((0,1,2,3,4),range(5)).det())==1
# Cross quarter shear changes j2 only; T adds j1 and fixes every target.
u=S.Symbol("u")
Ts=S.eye(6); Ts[2,2]=-1;Ts[2,3]=1
U=S.eye(6);U[5,3]=u
assert Ts*U==U*Ts
print("strict signed fold cocycle and unit active-source incompatibility checked")


# Gauging the fold can retain exactly the two anchor-plus raw/actual
# own quartet names and their spectator copies.
gauge={}
for K in four[1:]:
    overlaps={}
    for name in M:
        typ=group(K,name)
        if typ is None:continue
        if typ=="different folded-own":
            assert name[0] in ("U","UP")
            typ="fixed anchor-plus own" if name[3]==1 else "different anchor-minus own"
        overlaps[name]=typ
    c=Counter(overlaps.values())
    c0=expect[len(K)].copy(); q=c0.pop("different folded-own")
    c0.update({"fixed anchor-plus own":q//2,"different anchor-minus own":q//2})
    assert c==c0
    gauge[K]={z for z,typ in overlaps.items() if typ!="different anchor-minus own"}
    assert len(gauge[K])=={1:122,2:76}[len(K)]
    print(K,"gauged genuine common",len(gauge[K]),dict(c))
assert gauge[(A,B)]==gauge[(A,)]&gauge[(B,)]

# Two old anchor-plus cuts simultaneously invariant under the gauge. All
# formulas are polynomial identities, hence no coefficient characteristic.
hi,li,lp,lm,j1,j2=[S.eye(6)[:,i] for i in range(6)]
ap,am,bp,bm=S.symbols("a_plus a_minus b_plus b_minus")
L=bp*lp+bm*lm
P=S.eye(6);P[:,4]=j1+L
T0=S.eye(6);T0[:,4]=-j1;T0[:,5]=j1+j2
Phi=P*T0*P.inv()
assert Phi*Phi==S.eye(6)
for a,b,c,lthis,lalt in ((ap,bp,bm,lp,lm),(am,bm,bp,lm,lp)):
    g1=j1+b*lthis;g2=j2+a*li
    assert Phi*g1== -g1-2*c*lalt
    assert Phi*g2==g1+g2+c*lalt
    assert Phi*hi==hi and Phi*lalt==lalt
# Sharp two old own labels: among any three, physical CNOT changes a
# raw-defect relation. Nonzero difference detection is exact over pairs.
signs=tuple(product((-1,1),repeat=2))
def fbit(u):return u[0],u[0]*u[1]
def rawdef(u,v):return int(sum(x!=y for x,y in zip(u,v))==1)
for R in combinations(signs,3):
    assert any(rawdef(u,v)!=rawdef(fbit(u),fbit(v)) for u,v in combinations(R,2))
print("gauge keeps two old own phases in each block; any three violate actual joint defect")

# Distinguish the original and sign-twisted pure oriented lifts.
L=(S.Matrix([1,0]),S.Matrix([0,1]),S.Matrix([-1,-1]))
oldlift={pi:S.Matrix.hstack(L[pi[0]],L[pi[1]]) for pi in permutations(range(3))}
t0=T.extract((1,2),(1,2))
assert t0==-oldlift[(0,2,1)] and t0 not in tuple(oldlift.values())
local={tuple(C) for M0 in oldlift.values() for C in (M0,-M0)}
assert len(local)==12 and 2*len(local)**2==288
print("signed matrix lift distinct from CP283 oriented lift, both induce same line permutations")


# Intrinsic bound: retaining two SAME parity raws is incompatible with new D.
def logbox(k,N=36):
    x=Q(k-1,k+1);v=2*sum(x**(2*r+1)/Q(2*r+1) for r in range(N))
    return v,v+2*x**(2*N+1)/((2*N+1)*(1-x*x))
L2,H2=logbox(2);L3,H3=logbox(3)
pL,pH=1-Q(3,8)*H3/L2,1-Q(3,8)*L3/H2
z=Q("0.3914")
assert 2*pH-4*pL**2<z**2
assert (pL-z)/2>Q(".0071")
print("two retained old same-parity phases violate native midpoint Cauchy, gap > .0071")


# Pure port obstruction: the invariant complementary slope is 1/2.
from sympy.matrices.normalforms import smith_normal_form, ZZ
Q0=S.diag(1,0)
Q1=t0*Q0*t0
assert Q1==S.Matrix([[1,-1],[0,0]]) and Q0*Q1==Q1 and Q1*Q0==Q0
Qe=(S.eye(2)-t0)/2
assert Qe**2==Qe and Qe*t0==t0*Qe
A0=S.Matrix([[1,1],[0,2]])
assert smith_normal_form(A0,domain=ZZ)==S.diag(1,2)
assert t0*S.Matrix([1,2])==S.Matrix([1,2])
assert (Q1-Q0).applyfunc(lambda v: v%2)!=S.zeros(2)
print("common pure fold-invariant port requires one Smith 2 per register row")


# A single target gauge realizes both individual sharp-retention folds,
# and transports the S3 relation literally rather than only on pure flags.
Tleft=T0.copy();Tright=S.eye(6);Tright[5,5]=-1;Tright[5,4]=1
xi,eta=S.symbols("xi eta")
Lother=xi*hi+eta*li
Pboth=P.copy();Pboth[:,5]=j2+Lother
Pother=S.eye(6);Pother[:,5]=j2+Lother
Fleft=Pboth*Tleft*Pboth.inv();Fright=Pboth*Tright*Pboth.inv()
assert Fleft==Phi and Fright==Pother*Tright*Pother.inv()
assert Fleft**2==Fright**2==(Fleft*Fright)**3==S.eye(6)
print("common gauge makes both sharp anchor folds satisfy actual S3 relation")
