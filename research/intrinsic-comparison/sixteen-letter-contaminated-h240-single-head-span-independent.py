"""Independent exact H240 single-head strict carried parameter/invariant audit.

Usage: python this_file.py locked_rank104_raw_baseline.js
Uses the accepted rank104 baseline's raw constructor and exact previous companion
operators, inserts the 41-entry F00 by true integral conjugation, then rebuilds
all admissibility/projection equations and invariant closures separately.
Requires Node, NumPy and SymPy. All linear coefficient elimination is exact with
Python integers or rational numbers. Checked integer bounds protect NumPy products.
"""
import json,sys,subprocess
from pathlib import Path
src=Path(sys.argv[1]).read_text()
ix=src.index("function det(A){",src.index("const finalModes="))
F=[[7,85,1],[6,85,1],[5,85,1],[4,85,1],[6,86,-1],[6,84,1],[5,87,-1],[5,84,1],[73,118,1],[69,118,1],[65,118,1],[61,118,1],[233,125,1],[232,124,1],[110,168,1],[110,77,-1],[235,87,1],[235,84,-1],[234,87,1],[234,86,-1],[134,88,1],[167,78,1],[167,77,-1],[166,77,-1],[166,76,1],[165,79,-1],[164,168,-1],[99,83,1],[98,83,1],[97,83,1],[96,83,1],[99,81,-1],[99,80,1],[98,82,-1],[98,80,1],[163,91,1],[163,90,-1],[162,91,1],[162,88,-1],[161,89,1],[160,172,1]]

suffix="""
const sparse=A=>A.map(u=>u.flatMap((x,j)=>{if(x>16n||x< -16n)throw Error('raw integer too large');return x?[[j,Number(x)]]:[];}));
console.log(JSON.stringify({n,W:D.W.map(({d,P,Q})=>({d,P,Q})),baseline:Q.map(sparse),natural:D.Q.map(sparse),slots:D.W.map(v=>v.A??null),rowAssignments:D.rows,masks:D.masks,blockDimensions:D.blocks.map(x=>x.Q[0].length),F:"""+json.dumps(F)+"""}));
"""
D=json.loads(subprocess.run(["node","-"],input=src[:ix]+suffix,text=True,check=True,capture_output=True).stdout)

from collections import defaultdict, Counter
from itertools import combinations
from functools import lru_cache
from math import gcd, lcm
from fractions import Fraction
import numpy as np
from sympy import Matrix

n=D['n']; assert n==240
W=D['W']; L=range(1,16); h4=4
dims=[w['d'] for w in W]
offsets=np.cumsum([0]+dims)
def sp(v):return [(i,int(a)) for i,a in enumerate(v) if a]
def arr(A,nrow,ncol):return np.array(A,dtype='int64').reshape((nrow,ncol))
def mm(A,B):
    a=max((abs(int(x)) for x in A.ravel()),default=0)
    b=max((abs(int(x)) for x in B.ravel()),default=0)
    assert a*b*A.shape[-1]<2**62
    return A@B
def get(b,name,l):return arr(W[b][name][str(l)],len(W[b][name][str(l)]),dims[b])
def clean(d,k,a):
    a=d.get(k,0)+a
    if a:d[k]=a
    elif k in d:del d[k]
class ER:
    def __init__(self):self.R={}
    def add(self,r):
        while r:
            k=min(r)
            c=r[k]
            if k not in self.R:
                g=abs(c)
                if g>1:
                    for b in r.values():g=gcd(g,b)
                g=g if c>0 else -g
                if g!=1:r={j:a//g for j,a in r.items()}
                self.R[k]=r
                return True
            u=self.R[k]; d=u[k]
            g=gcd(c,d)
            q=d//g
            if q!=1:r={j:q*a for j,a in r.items()}
            for j,a in u.items():clean(r,j,-(c//g)*a)
        return False
    def ns(self,n):
        # Solve exactly by back-substitution on pivot variables.
        piv=sorted(self.R,reverse=True)
        for i in range(n):
            if i in self.R:continue
            u={i:1}
            for p in piv:
                r=self.R[p]
                val=-sum(v*u.get(j,0) for j,v in r.items() if j!=p)
                if val:
                    u[p]=val//r[p] if isinstance(val,int) and val%r[p]==0 else Fraction(val,r[p])
            if any(isinstance(v,Fraction) and v.denominator!=1 for v in u.values()):
                m=1
                for v in u.values():
                    if isinstance(v,Fraction):m=lcm(m,v.denominator)
                u={j:int(v*m) for j,v in u.items()}
            yield {j:int(v) for j,v in u.items()}
    
def full(er,dim):
    return [np.array([r.get(j,0) for j in range(dim)],dtype='int64') for r in er.R.values()]


def build_projected(head):
    # Unit local change of basis, without using the producer's equations for raw X4 annihilation.
    X=[]; NC=[]; XC=[]
    for b,d in enumerate(dims):
        B=get(b,'P',head); k=len(B)
        for J in combinations(range(d),k):
            M=np.vstack((B,np.eye(d,dtype='int64')[[j for j in range(d) if j not in J]].reshape((d-k,d))))
            S=Matrix(M.tolist())
            if abs(S.det())==1:
                inv=arr(S.inv().tolist(),d,d)
                break
        else:raise AssertionError(b)
        assert np.array_equal(mm(M,inv),np.eye(d,dtype='int64'))
        assert np.array_equal(mm(B,inv[:,:k]),np.eye(k,dtype='int64'))
        assert not np.any(mm(B,inv[:,k:]))
        X.append(B); NC.append(inv[:,k:]); XC.append(inv[:,:k])
    
    K4=[l for l in L if not(l&head)]
    left=[{l:mm(get(b,'P',l),N) for l in K4} for b,N in enumerate(NC)]
    right=[{l:mm(B,get(b,'Q',l).T) for l in K4} for b,B in enumerate(X)]
    
    @lru_cache(None)
    def nul_local(rows,nv):
        E=ER()
        for r in rows:E.add(dict(r))
        return list(E.ns(nv)), all(v[k]==1 for k,v in E.R.items())
    
    B=[]; strict_products=0; stage1_unit=True
    for i,N in enumerate(NC):
        ni=N.shape[1]; d=dims[i]; oi=offsets[i]
        if ni==0:continue
        for j,C in enumerate(X):
            kj=len(C); e=dims[j]; oj=offsets[j]
            if kj==0:continue
            rel=set()
            for l in K4:
                for a in left[i][l]:
                    for b in right[j][l].T:
                        z=tuple(sp(np.outer(a,b).ravel()))
                        if z:rel.add(z)
            loc,unit=nul_local(tuple(sorted(rel)),ni*kj)
            stage1_unit &= unit
            strict_products+=ni*kj
            for u in loc:
                H=mm(mm(N,arr([u.get(k,0) for k in range(ni*kj)],ni,kj)),C)
                B.append({(int(oi+x),int(oj+y)):int(H[x,y]) for x,y in zip(*H.nonzero())})
    print("stage1 chosen-head quotient×target width, strict carry modes, unit pivots:",strict_products,len(B),stage1_unit,flush=True)
    assert (strict_products,len(B))==((12096,6096) if head==2 else (14336,6816))
    
    I=np.eye(n,dtype='int64')
    def raw(s):
        m=np.zeros((n,n),dtype='int64')
        for i,rs in enumerate(s):
            for j,c in rs:m[i,j]=c
        return m
    F=np.zeros((n,n),dtype='int64')
    for i,j,b in D['F']:F[i,j]=b
    assert not np.any(mm(F,F))
    qs=[mm(mm(I+F,raw(s)),I-F) for s in D['baseline']]
    def embed(name,l):
        ls=[]
        for b,d in enumerate(dims):
            o=offsets[b]
            for x in get(b,name,l):
                w=np.zeros(n,dtype='int64');w[o:o+d]=x;ls.append(w)
        return arr(ls,len(ls),n)
    Ps={l:embed('P',l) for l in L}; As={l:embed('Q',l) for l in L}
    
    # Assemble raw carry equations by P_l F q_i A_l^t − P_l q_i F A_l^t.
    # This uses independent factoring before expansion, rather than a raw [F,q] sparse product.
    eq=defaultdict(dict)
    for ic,ls in {4:((0,[6,12,14]),(1,[5,12,13])), 1:((1,[5,9,13]),(2,[3,9,11])), 2:((0,[6,10,14]),(2,[3,10,11]))}[head]:
        q=qs[ic]
        for l in ls:
            M,U=Ps[l],As[l].T
            LO=[sp(u) for u in M.T]; LI=[sp(u) for u in mm(M,q).T]
            RO=[sp(u) for u in mm(q,U)]; RI=[sp(u) for u in U]
            for g,b in enumerate(B):
                for (i,j),z in b.items():
                    for x,a in LO[i]:
                        for y,c in RO[j]:clean(eq[(ic,l,x,y)],g,z*a*c)
                    for x,a in LI[i]:
                        for y,c in RI[j]:clean(eq[(ic,l,x,y)],g,-z*a*c)
    E=ER()
    for k in sorted(eq):
        if eq[k]:E.add(eq[k].copy())
    sol=list(E.ns(len(B)))
    print("stage2 exact row rank/kernel: ",len(E.R),len(sol),"all unit pivots",all(v[k]==1 for k,v in E.R.items()),flush=True)
    assert (len(E.R),len(sol))=={4:(1376,5440),1:(1318,5498),2:(1046,5050)}[head]
    
    # Project every solved mode into the actual P5 basis and literal X4 marked coordinates.
    C4=np.zeros((n,112),dtype='int64'); x0=0
    for b,d in enumerate(dims):
        o=offsets[b];H=get(b,'P',4);k=len(H)
        for J in combinations(range(d),k):
            M=np.vstack((H,np.eye(d,dtype='int64')[[j for j in range(d) if j not in J]].reshape((d-k,d))))
            S=Matrix(M.tolist())
            if abs(S.det())==1:
                C=arr(S.inv().tolist(),d,d)[:,:k]
                break
        else: raise AssertionError(('physical X4',b))
        C4[o:o+d,x0:x0+C.shape[1]]=C;x0+=C.shape[1]
    assert x0==112 and len(Ps[5])==112
    assert np.array_equal(mm(Ps[4],C4),np.eye(112,dtype='int64'))
    LL=[sp(u) for u in Ps[5].T]; RR=[sp(u) for u in C4]
    if head!=4:
        LR=[sp(u) for u in mm(Ps[5],qs[2]).T]
        RL=[sp(u) for u in mm(qs[2],C4)]
    VB=[]
    for b in B:
        c={}
        for (i,j),v in b.items():
            for k,r in LL[i]:
                for l,s in (RR[j] if head==4 else RL[j]):clean(c,k*112+l,r*s*v)
            if head!=4:
                for k,r in LR[i]:
                    for l,s in RR[j]:clean(c,k*112+l,-r*s*v)
        VB.append(c)
    modes=[]
    for coeff in sol:
        a={}
        for i,v in coeff.items():
            for k,w in VB[i].items():clean(a,k,v*w)
        if a:modes.append([(k//112,k%112,v) for k,v in a.items()])
    Zvis=ER()
    for mode in modes:Zvis.add({i*112+j:v for i,j,v in mode})
    print("independent visible basis count / actual projected dimension",len(modes),len(Zvis.R),flush=True)
    
    assert len(modes)=={4:2540,1:1871,2:2397}[head]
    return modes,mm(mm(Ps[5],qs[2]),C4)
    

def close(modes,A,label):
    # Exact fixed-subspace certificate: exact rational row algebra, no finite-field rank inference.
    
    M=Matrix(A.tolist())
    oc=M.rref()[1]; ir=M[:,list(oc)].T.rref()[1]
    assert len(ir)==len(oc)==106
    Mi=M[list(ir),list(oc)]; inv0=Mi.inv()
    if any(x.q!=1 for x in inv0): print("nonunit chosen minor, exact rational fallback",flush=True)
    U=arr(inv0.tolist(),106,106) if all(x.q==1 for x in inv0) else None
    assert U is not None, 'selected independent minor was expected unit'
    def lift(v):
        u=np.zeros(112,dtype='int64')
        assert 106*max(abs(int(z)) for z in v)*max(abs(int(z)) for z in U.ravel())<2**62
        u[list(ir)]=mm(v[list(oc)],U)
        assert 112*max(abs(int(z)) for z in u)*max(abs(int(z)) for z in A.ravel())<2**62
        return u
    K=[]
    for i in range(112):
        if i in ir:continue
        u=np.eye(112,dtype='int64')[i]-lift(A[i])
        assert not np.any(mm(u,A))
        K.append(u)
    def arc(w,mode):
        d={}
        for i,j,c in mode:
            if w[i]!=0:clean(d,j,int(w[i])*c)
        return d
    WE=ER()
    for k in K:WE.add(dict(sp(k)))
    trace=[]
    for _ in range(3):
        R=ER()
        for w in full(WE,112):
            for mode in modes:
                r=arc(w,mode)
                if r:R.add(r)
        bot=full(R,112)
        exc=sum(not np.array_equal(mm(lift(y),A),y) for y in bot)
        trace.append((len(WE.R),len(bot),exc))
        assert exc==0
        before=len(WE.R)
        for y in bot:WE.add(dict(sp(lift(y))))
        if len(WE.R)==before:break
    print("independent exact closure",label,trace,flush=True)
    return trace
    
m4,A4=build_projected(4)
m1,A1=build_projected(1)
assert np.array_equal(A4,A1)
assert close(m4,A4,4)==[(6,60,0),(66,60,0)]
assert close(m1,A4,1)==[(6,48,0),(54,48,0)]
sts=close(m4+m1,A4,(4,1))
assert sts==[(6,62,0),(68,62,0)]
m2,A2=build_projected(2)
assert np.array_equal(A4,A2)
assert close(m4+m1+m2,A4,(4,1,2))==[(6,62,0),(68,62,0)]
ALL=ER()
for mode in m4+m1:ALL.add({i*112+j:v for i,j,v in mode})
print('first+fourth actual projected dimension',len(ALL.R),flush=True)
for mode in m2:ALL.add({i*112+j:v for i,j,v in mode})
print("all-three visible modes / actual union projected dimension",len(m4+m1+m2),len(ALL.R),flush=True)
