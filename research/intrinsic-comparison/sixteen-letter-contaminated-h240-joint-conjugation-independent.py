"""Independent exact raw-check of the H240 joint q2/q4 witness.

Usage: python this_file.py locked_rank104_raw_baseline.js
The input is the source builder and unchanged accepted rank104 operators; exact
target coordinates, conjugation, raw carry elimination and Smith are rebuilt below.
Requires Node, NumPy and SymPy. The largest absolute matrix entries are <16; all
NumPy integer dot products and carry products have safe signed-64-bit bounds.
SymPy independently computes integer Smith and Bareiss-type square determinant.
"""
import json,sys,subprocess
from pathlib import Path
src=Path(sys.argv[1]).read_text()
ix=src.index("function det(A){",src.index("const finalModes="))
F=[[7,85,1],[6,85,1],[5,85,1],[4,85,1],[6,86,-1],[6,84,1],[5,87,-1],[5,84,1],[73,118,1],[69,118,1],[65,118,1],[61,118,1],[233,125,1],[232,124,1],[110,168,1],[110,77,-1],[235,87,1],[235,84,-1],[234,87,1],[234,86,-1],[134,88,1],[167,78,1],[167,77,-1],[166,77,-1],[166,76,1],[165,79,-1],[164,168,-1],[99,83,1],[98,83,1],[97,83,1],[96,83,1],[99,81,-1],[99,80,1],[98,82,-1],[98,80,1],[163,91,1],[163,90,-1],[162,91,1],[162,88,-1],[161,89,1],[160,172,1]]

suffix="""
const sparse=A=>A.map(u=>u.flatMap((x,j)=>x?[[j,Number(x)]]:[]));
console.log(JSON.stringify({n,W:D.W.map(({d,P,Q})=>({d,P,Q})),baseline:Q.map(sparse),natural:D.Q.map(sparse),slots:D.W.map(v=>v.A??null),rowAssignments:D.rows,masks:D.masks,blockDimensions:D.blocks.map(x=>x.Q[0].length),F:"""+json.dumps(F)+"""}));
"""
D=json.loads(subprocess.run(["node","-"],input=src[:ix]+suffix,text=True,check=True,capture_output=True).stdout)

import json,sys,itertools
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

n=D["n"]; L=range(1,16); hds=[1,2,4]
W=D["W"]; assert n==240 and sum(w["d"] for w in W)==n
rows=D["rowAssignments"]; assert len(rows)==6 and sum(bool(bad) for _,bad in rows)==2
dims=D["blockDimensions"]; assert sum(dims[:6])==152 and sum(dims[6:])==88
sc=dict(D["masks"]); assert len(sc)==66 and sum(sc.values())==72
assert all((v+sc.get(k^32767,0))*28541<=58200 for k,v in sc.items())
I=np.eye(n,dtype='int64')
def raw(s):
    m=np.zeros((n,n),dtype='int64')
    for i,rs in enumerate(s):
        for j,c in rs:m[i,j]=c
    return m
original=list(map(raw,D["natural"])); base=list(map(raw,D["baseline"]))
F=np.zeros((n,n),dtype='int64')
assert len(D["F"])==41
for i,j,b in D["F"]:
    assert F[i,j]==0
    F[i,j]=b
assert np.max(np.abs(F))==1 and max(np.max(np.abs(q)) for q in original+base)<16
assert not np.any(F@F)
assert np.array_equal((I+F)@(I-F),I)
Q=[(I+F)@a@(I-F) for a in base]
assert np.array_equal(Q[0],base[0])
assert np.array_equal(Q[2],base[2]+F)
assert not np.any(F@base[1]@F)
assert np.array_equal(Q[1]-base[1],F@base[1]-base[1]@F)
assert np.count_nonzero(Q[1]-base[1])==18 and np.count_nonzero(Q[2]-base[2])==41
assert all(np.max(np.abs(q))<16 for q in Q)

# Independently verify raw block primitivity and paired annihilators; build integral coordinates.
# Convention: each mark generator is a row, target right inverse is on the physical column basis.
offset=0
P={k:[] for k in L}; A={k:[] for k in L}; pcoord={k:[] for k in L}; acoord={k:[] for k in L}
def append(M,C,key,B,d,offset):
    k=len(B)
    if not k:return
    b=Matrix(B)
    cols=None
    for J in itertools.combinations(range(d),k):
        de=b[:,J].det()
        if abs(de)==1:
            cols=J
            ri=b[:,J].inv()
            break
    assert cols is not None, (offset,key,B)
    for u in B:
        x=np.zeros(n,dtype='int64')
        x[offset:offset+d]=u
        M[key].append(x)
    for i in range(k):
        x=np.zeros(n,dtype='int64')
        for c,j in enumerate(cols):x[offset+j]=int(ri[c,i])
        C[key].append(x)
for w in W:
    d=w["d"]
    assert d in (1,4)
    for l in L:
        u,v=w["P"][str(l)],w["Q"][str(l)]
        assert len(u)+len(v)==d
        assert all(sum(a*b for a,b in zip(x,y))==0 for x in u for y in v)
        append(P,pcoord,l,u,d,offset)
        append(A,acoord,l,v,d,offset)
    offset+=d
def coerce(M):return {l:np.asarray(u,dtype='int64').reshape((len(u),n)) for l,u in M.items()}
P,A,pcoord,acoord=map(coerce,(P,A,pcoord,acoord))
for D0,C0 in ((P,pcoord),(A,acoord)):
    for l in L:
        r=len(D0[l])
        assert np.array_equal(D0[l]@C0[l].T,np.eye(r,dtype='int64'))

# F itself is not a P5 automorphism; carries actual K4 and both required comparison directions.
assert all(not np.any(P[l]@F@A[l].T) for l in L if not (l&4))
assert all(not np.any(P[l]@F@A[l].T) for l in (2,3,4))
assert np.any(P[5]@F@A[5].T)
assert all(not np.any(A[l]@F.T@P[l].T) for l in L if not(l&4))

def smith(X):
    z=smith_normal_form(Matrix(X.tolist()),domain=ZZ)
    out=[abs(int(z[i,i])) for i in range(min(z.shape)) if z[i,i]]
    return (len(out),all(x==1 for x in out), tuple(sorted(set(out))))
for dual in (False,True):
    M,N,C=(P,A,pcoord) if not dual else (A,P,acoord)
    ops=[I-q.T for q in Q] if dual else Q
    prev=[I-q.T for q in base] if dual else base
    tally=0
    for ix,(h,q) in enumerate(zip(hds,ops)):
        assert np.array_equal(q@q,q)
        assert not np.any(q@N[h].T)
        assert np.array_equal(M[h]@q,M[h])
        assert all(np.array_equal(q@b,b@q) for b in ops[:ix])
        for l in L:
            if l&h:continue
            u=M[l]@q@N[l].T
            assert not np.any(u),(dual,h,l)
            tally+=u.size
        for g in {1:[3,5,7],2:[3],4:[5]}[h]:
            X=M[g]@q@C[h].T
            assert np.array_equal(X@M[h],M[g]@q)
            prevX=M[g]@prev[ix]@C[h].T
            if h==1:
                a=int(Matrix(X.tolist()).det())
                assert a==1 and np.array_equal(X,prevX)
                print("dual =",dual,"literal head/partner",h,g,"dim",X.shape,"det",a)
            else:
                z=smith(X); old=smith(prevX)
                expected=(122 if dual else 106) if h==4 else (128 if dual else 72)
                assert z==(expected,True,(1,)),(dual,h,z)
                assert old==(expected-(2 if h==4 else 0),True,(1,))
                if h==2:assert X.shape==((128,168) if dual else (112,72))
                if h==4:assert X.shape==((128,128) if dual else (112,112))
                print("dual =",dual,"literal head/partner",h,g,"dim",X.shape,"old",old,"new Smith",z)
    assert tally==278656
    print("dual =",dual,"strict raw carried dot products",tally)
print("F is exact unimodular shared conjugation; q1 unchanged, q2 changed 18, q4 changed 41; original slots unchanged.")
