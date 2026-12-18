#!/usr/bin/env python3
"""Exact finite grade/table check for the shared two-edge rank triads.

No floating entropy evaluations: p,h,b are symbolic; the ordering inequalities
are proved from rational entropy bounds. Composite comparison bases are
checked via all possible minors of the 3-dimensional elementary cut blocks.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from collections import Counter
import sympy as S

p,h,b=S.symbols("p h b", positive=True)
t=Q(1,40)
F=lambda x:S.Rational(x.numerator,x.denominator) if isinstance(x,Q) else S.Integer(x)
e2=F(t*(6-32*t))*h*h
g=F(3-16*t)*h
h2=p*(5*p-2)/F(t*(3-64*t+256*t*t))
b2=2*p-3*p**2-e2
reduce=lambda v:S.cancel(S.expand(v).subs(b**2,b2).subs(h**2,h2))
def equal(a,b_=0):
    assert reduce(a-b_)==0,(a,b_,reduce(a-b_))
assert 3**5<2**8 and 3**12>2**19
p_lo=Q(2,5);p_hi=Q(13,32)
assert p_lo>0 and 5*p_lo==2 and p_hi<Q(130,319)
assert 26-59*p_hi>0
assert 13*(5*p_hi-2)<Q(1,5)*(26-59*p_hi) or 13*(5*p_hi-2)==Q(1,5)*(26-59*p_hi)
equal(16*p*p-g*g,(F(16)*p-F(Q(520,3))*(5*p-2))*p)
equal(t*g*g-e2,p*(5*p-2))

# Conditional integer slot instructions, with a distinct index k for each triad.
ledger={
 (1,1,1):(12,0,0), (1,1,-1):(20,0,0),
 (1,-1,1):(16,4,0), (1,-1,-1):(0,16,0),
 (-1,1,1):(0,20,0), (-1,1,-1):(0,20,0),
 (-1,-1,1):(0,20,0), (-1,-1,-1):(0,0,20),
}
records=[]; triads=[{} for _ in range(4)]
def record(xyz,d1,d2,tag=None):
    if tag is not None:
        k,name=tag
        triads[k][name]=len(records)
    records.append((xyz,Q(d1),Q(d2),tag))
for xyz,(same,opp,zero) in ledger.items():
    start=len(records)
    if xyz==(1,1,1):
        for k in range(4):
            record(xyz,-1,-1,(k,"-"))
            record(xyz,1,1,(k,"+"))
    if xyz==(1,-1,-1):
        for k in range(4):
            record(xyz,0,0,(k,"s"))
    for sign in (-1,1):
        for _ in range(same//2):
            record(xyz,Q(sign,2),Q(sign,2))
        for _ in range(opp//2):
            record(xyz,Q(sign,2),-Q(sign,2))
    for _ in range(zero):
        record(xyz,0,0)
    assert len(records)-start==20
n=len(records)
assert n==160
assert all(set(q)=={"-","+","s"} for q in triads)
for xyz in ledger:
    for i in (1,2):
        assert sum(r[i] for r in records if r[0]==xyz)==0
assert [sum(r[i]**2 for r in records)/n for i in (1,2)]==[Q(1,4)]*2
assert sum(r[1]*r[2] for r in records)/n==0

scores={}; fill={}
for name,i in (("x",0),("y",1),("z",2)):
    scores[name]=[S.Integer(xyz[i]) for xyz,*_ in records]
for i,side in (("f","y"),("g","z")):
    cd=1 if i=="f" else 2
    scores["D"+i]=[F(r[cd]) for r in records]
    scores["J"+i]=[x+y for x,y in zip(scores["x"],scores[side])]
    scores["N"+i]=[x+y/2 for x,y in zip(scores["x"],scores[side])]
E=[]
for xyz,_,_,tag in records:
    coeff=2 if tag and tag[1]=="s" else -1 if tag else 0
    E.append((coeff+F(4*t)*(xyz[1]+xyz[2]))*h)
scores["E"]=E
for name in scores:
    equal(sum(scores[name]))
for j in ("x","y","z","Df","Dg"):
    equal(sum(a*z for a,z in zip(E,scores[j])))
equal(sum(a*a for a in E)/n,e2)
fill.update({label:(None,0) for label in scores})
for i,unused in (("f","z"),("g","y")):
    for sig in (-1,1):
        c=f"C{i}{sig}"; l=f"L{i}{sig}"
        scores[c]=[a+sig*d for a,d in zip(scores["N"+i],scores["D"+i])]
        scores[l]=[a+y for a,y in zip(scores[c],scores[unused])]
        fill[c]=fill[l]=(None,0)
    for j in range(1,5):
        group=1 if j<=2 else -1
        u=f"U{i}{j}"
        scores[u]=[p*x+group*2*p*d+y for x,d,y in zip(scores["J"+i],scores["D"+i],E)]
        fill[u]=(i,group), (1 if j%2 else -1)

# Actual rank matching in the triad, in physical coordinate order (-,+,s).
basis0=((1,0,0),(0,1,0),(0,0,1))
def det(A):
    if len(A)==1:
        return A[0][0]
    return sum((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]])
               for j in range(len(A)))
def minors(cols):
    return [det([[cols[j][i] for j in C] for i in R]) for k in (1,2,3)
            for R in combinations(range(3),k) for C in combinations(range(len(cols)),k)]
def rank(cols):
    for k in reversed((1,2,3)):
        if any(det([[cols[j][i] for j in C] for i in R]) for R in combinations(range(3),k)
               for C in combinations(range(len(cols)),k)):
            return k
    return 0
def ubasis(u):
    group=int(u[-1])<=2
    modified=int(u[-1]) in (1,3)
    v=list(basis0)
    if modified:
        v[2]=(1,0,1) if group else (0,1,1)
    order=(1,2,0) if group else (0,2,1)
    return tuple(v[i] for i in order),order
pair_table={}
for j,k in product(range(1,5),repeat=2):
    u,v=f"Uf{j}",f"Ug{k}"
    A,idx=ubasis(u);B,jdx=ubasis(v)
    # Vital: every rank minor in any cut test is 0 or a unit.
    assert all(abs(a)<=1 for a in minors(A+B))
    I=[[i+l-rank(A[:i]+B[:l]) for l in range(4)] for i in range(4)]
    matching=[(idx[i],jdx[l]) for i in range(3) for l in range(3)
              if I[i+1][l+1]-I[i][l+1]-I[i+1][l]+I[i][l]]
    assert len(matching)==3
    if (j<=2)!=(k<=2):
        assert set(matching)=={(0,0),(1,1),(2,2)}
    pair_table[(j,k)]=matching

# A single shear is compatible with each of these diagonal flags; Df,Dg
# themselves are intentionally excluded from this list.
plain=[j for j in scores if not j.startswith("U") and j not in ("Df","Dg","E")]
for q in triads:
    for name in plain:
        for i in ("-","+"):
            w=S.expand(scores[name][q[i]]-scores[name][q["s"]])
            assert w.is_rational and w>=0,(name,i,w)
    for i in ("f","g"):
        for j in range(1,5):
            u=scores[f"U{i}{j}"]
            actual=(q["+"],q["s"],q["-"]) if j<=2 else (q["-"],q["s"],q["+"])
            equal(u[actual[0]]-u[actual[1]],4*p-g)
            equal(u[actual[1]]-u[actual[2]],g)

# Cache diagonal product terms before applying actual common pair permutations.
from functools import lru_cache
@lru_cache(None)
def cov(a,z):
    assert a not in ("Df","Dg","E") or not z.startswith("U")
    assert z not in ("Df","Dg","E") or not a.startswith("U")
    x,y=scores[a],scores[z]
    out=sum(aa*bb for aa,bb in zip(x,y))/n
    fa,ca=fill[a];fz,cz=fill[z]
    if fa is not None and fz is not None:
        if fa==fz:
            out+=ca*cz*b*b
        elif fa[1]==fz[1]:
            out-=ca*cz*F(t)*g*g/2
    if a.startswith("U") and z.startswith("U"):
        m=pair_table[(int(a[-1]),int(z[-1]))]
        for q in triads:
            ids=[q["-"],q["+"],q["s"]]
            out+=sum(x[ids[i]]*(y[ids[j]]-y[ids[i]]) for i,j in m)/n
    return out

tested=0
def chk(a,z,v):
    global tested
    equal(cov(a,z),v)
    tested+=1
for a,z in product("xyz",repeat=2):
    chk(a,z,int(a==z))
for i,o,side,unused in (("f","g","y","z"),("g","f","z","y")):
    chk("J"+i,"J"+i,2)
    for sig in (-1,1):
        ci,li=f"C{i}{sig}",f"L{i}{sig}"
        chk(ci,ci,F(Q(3,2)))
        for plane,q0 in (("x",1),(side,F(Q(1,2))),(unused,0),("J"+i,F(Q(3,2)))):
            chk(ci,plane,q0)
        chk(li,li,F(Q(5,2))); chk(li,ci,F(Q(3,2))); chk(li,unused,1)
        chk(ci,f"C{i}{-sig}",1)
        for other in (-1,1):
            chk(ci,f"C{o}{other}",1)
            chk(ci,f"L{o}{other}",F(Q(3,2)))
    for j in range(1,5):
        a=f"U{i}{j}"; plus=j<=2
        for mark,z in ((a,2*p),("x",p),(side,p),(unused,0),("J"+i,2*p)):
            chk(a,mark,z)
        for sig in (-1,1):
            fine=(sig==1)==plus
            chk(a,f"C{i}{sig}",2*p if fine else p)
            chk(a,f"L{i}{sig}",2*p if fine else p)
            chk(a,f"C{o}{sig}",p);chk(a,f"L{o}{sig}",2*p)
        for k in range(j+1,5):
            chk(a,f"U{i}{k}",p**2+e2)
        for k in range(1,5):
            chk(a,f"U{o}{k}",p**2+e2 if plus!=(k<=2) else p**2+e2-F(t)*g*g/2)

# Physical contingency tables on 16 independent-bit letters.
letters=list(product((1,-1),repeat=4))
def splitter(edge,sign):
    return [(a[0],a[edge] if a[0]==sign else 0) for a in letters]
def single(edge,x,y):
    return [int(a[0]==x and a[edge]==y) for a in letters]
def table(A,B):
    return tuple(tuple(sum(a==x and b==y for a,b in zip(A,B))
                       for y in sorted(set(B))) for x in sorted(set(A)))
def canon(T):
    from itertools import permutations
    return min(tuple(tuple(T[i][j] for j in cc) for i in rr)
               for rr in permutations(range(len(T))) for cc in permutations(range(len(T[0]))))
tar3=canon(((0,0,4),(0,0,4),(4,4,0)))
tar2=canon(((0,4),(4,8)))
for i,o in ((1,2),(2,1)):
    for x in (-1,1):
        assert canon(table(splitter(i,x),splitter(i,-x)))==tar3
        assert canon(table(splitter(i,x),splitter(o,-x)))==tar3
        for y,z in product((-1,1),repeat=2):
            assert canon(table(single(i,x,y),single(o,-x,z)))==tar2
    for a,b0 in combinations(product((-1,1),repeat=2),2):
        assert canon(table(single(i,*a),single(i,*b0)))==tar2
print(f"{tested} exact total covariance comparisons; 16 primitive triad pair types; named physical contingency tables")


from itertools import permutations
def canon_fast(T):
    vals=lambda X:min(tuple(sorted(tuple(r[j] for j in per) for r in X))
                      for per in permutations(range(len(X[0]))))
    tr=tuple(zip(*T))
    return min((len(T),len(T[0]),vals(T)),(len(tr),len(tr[0]),vals(tr)))
phys={"x":[v[0] for v in letters],"y":[v[1] for v in letters],"z":[v[2] for v in letters],
      "w":[v[3] for v in letters]}
scores["w"]=[S.Integer(0)]*160
fill["w"]=(None,0)
def wc(a,b):
    return S.Integer(int(a==b)) if "w" in (a,b) else cov(a,b)
for name,axis,unused in (("f",1,2),("g",2,1)):
    phys["J"+name]=[(v[0],v[axis]) for v in letters]
    for sig in (-1,1):
        phys[f"C{name}{sig}"]=splitter(axis,sig)
        phys[f"L{name}{sig}"]=[(v[unused],x) for v,x in zip(letters,splitter(axis,sig))]
    for q0,(x,y) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1)),1):
        phys[f"U{name}{q0}"]=single(axis,x,y)
Qclass={}
comparables=independents=0
norms={name: (2*p if name.startswith('U') else F(Q(5,2)) if name.startswith('L') else F(Q(3,2)) if name.startswith('C') else 2 if name.startswith('J') else 1) for name in phys}
for i,a in enumerate(phys):
    for b0 in list(phys)[i:]:
        key=canon_fast(table(phys[a],phys[b0]))
        val=reduce(wc(a,b0))
        T=table(phys[a],phys[b0])
        if all(sum(v0!=0 for v0 in col)==1 for col in zip(*T)):
            equal(val,norms[a]); comparables+=1
        if a!=b0 and all(sum(v0!=0 for v0 in row)==1 for row in T):
            equal(val,norms[b0]); comparables+=1
        if all(T[r][s]*16==sum(T[r])*sum(row[s] for row in T) for r in range(len(T)) for s in range(len(T[0]))):
            equal(val,0); independents+=1
        Qclass.setdefault(key,{}).setdefault(str(val),[]).append((a,b0))
bad=[(key,groups) for key,groups in Qclass.items() if len(groups)>1]
assert not bad
print(len(phys),"marks",sum(len(v) for z in Qclass.values() for v in z.values()),"pairs",len(Qclass),"tables",len(bad),"conflicts;",comparables,"comparable and",independents,"independent checks")
for key,groups in bad:
    print('table',key)
    for value,pairs in groups.items():
        print("value",value,"count",len(pairs),"ex",pairs[:8])
