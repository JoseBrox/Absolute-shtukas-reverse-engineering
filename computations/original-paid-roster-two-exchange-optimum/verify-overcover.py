#!/usr/bin/env python3
"""Verify the exact same-roster lower 178 extension, solver-free.

Standard input JSON keys: lower_check, lower_data, closure_check, closures.
lower_data contains the exact five inputs of the preserved lower-177 replay.
The closure module requires no network; NumPy performs only modular integer
row operations, with products bounded by max(2221,11)^2 below int64.
"""
import contextlib,hashlib,io,itertools,json,sys
from collections import Counter
from functools import lru_cache
import numpy as np
data=json.load(sys.stdin)
def sha(x):return hashlib.sha256(x.encode()).hexdigest()
assert set(data)=={"lower_check","lower_data","closure_check","closures"}
assert sha(data["lower_check"])=="0c3a6ca0644659ddfc640a1c538433eac37c9aab59f8f3f5f6ca26768ccb71e1"
assert sha(data["closure_check"])=="5f397b0813c1ef965a5cb5300c440019a8f384d940e985fae9d99ed02c343f44"
assert sha(data["closures"])=="0a85a79ca3874653e2f5db75885763df0b17a88e7eab8781834f7d99eb77c124"
S=sys.stdin,sys.argv
E={}
try:
    sys.stdin=io.StringIO(json.dumps(data["lower_data"]))
    sys.argv=["unchanged-AP28F-177","--stdin"]
    with contextlib.redirect_stdout(io.StringIO()) as out:
        exec(compile(data["lower_check"],"unchanged-AP28F-177","exec"),E)
finally:
    sys.stdin,sys.argv=S
z=out.getvalue()
assert len(z.encode())==902 and sha(z)=="f34240a3c975dafc6e73ecca92e4d6c928d88922f0a05e344c1fafbb86b77895"
N,F,V,old,B,base,ref=(E[k] for k in ("N","F","V","old","B","base","choice"))
assert B==(0,1) and len(N)==128 and len(F)==33 and len(base)==50
assert all(sum(s in old[i] for s in B)<=1 for i in N)
spec=json.loads(data["lower_data"]["certificate"])["pair"]
P={};exec(compile(data["closure_check"],"original-pair-closures","exec"),P)
address={i:1<<k for k,i in enumerate(N)}
cost=lambda i,s:int(i in F or s not in old[i])
def label(i,s):
    return address[i] if i not in F|base and s not in old[i] else 0
J={s:[i for i in N if ref[i]==s]for s in B}
Inv={s:P["inverse"]([V[i,s]for i in J[s]],2221)for s in B}
zer={i:[]for i in N}; positive=set()
for (i,s),v in V.items():
    c=[sum(a*b for a,b in zip(v,u))%2221 for u in Inv[s]]
    for j,x in zip(J[s],c,strict=True):
        if not x:continue
        d=cost(i,s)-cost(j,s)
        assert d in (0,1)
        if d:positive.add((i,s,j))
        else:zer[i].append((s,j))
reach={}
for i in N:
    seen={i}; todo=[i]
    while todo:
        for s,j in zer[todo.pop()]:
            if j not in seen:seen.add(j);todo.append(j)
    reach[i]=seen
def same(i,j):return j in reach[i] and i in reach[j]
assert {i for i in N if i not in F and any(s not in old[i] and same(i,j) for s,j in zer[i])}==base
component={i:min(j for j in reach[i] if same(i,j))for i in N}
G={a:{}for a in set(component.values())}
for i in N:
    for s,j in zer[i]:
        a,b=component[i],component[j]
        if a!=b:G[a].setdefault(b,set()).add(label(i,s))
@lru_cache(None)
def path(a,b):
    if a==b:return {0}
    if b not in reach[a]:return set()
    return {u|l for j,L in G[a].items() for u in path(j,b) for l in L}
A={(component[i],component[j],label(i,s))for i,s,j in positive}
one={u|v for i,j,u in A for v in path(j,i)}
h={0}|{address[i]for i in N if i not in F|base}
types=(
    {u|v for u in h for v in h},                            # zero positive arrows
    {u|v for u in one for v in h},                          # one positive arrow
    {u|v for u in one for v in one},                        # two cycles
    {a|b|u|v for i,j,a in A for k,l,b in A                  # one cycle, two positive arrows
       for u in path(j,k) for v in path(l,i)},
)
assert tuple(map(len,types))==(1036,1358,1164,1133)
menus={tuple(i for i in N if code&address[i])for code in set.union(*types)}
assert Counter(map(len,menus))=={0:1,1:45,2:990,3:328,4:6}

def rref(rows,p):
    A=np.array([[v%p for v in x]for x in rows],dtype=np.int64).reshape(-1,64)
    t=0
    for j in range(63,-1,-1):
        vv=np.flatnonzero(A[t:,j])
        if not len(vv):continue
        i=t+int(vv[0])
        if i!=t:A[[t,i]]=A[[i,t]]
        A[t]=(pow(int(A[t,j]),-1,p)*A[t])%p
        A[t+1:]=(A[t+1:]-np.outer(A[t+1:,j],A[t]))%p
        t+=1
    return A[:t]

closures=json.loads(data["closures"])
Z=spec["simultaneousHall"]["hall"]; Z11=spec["onePositive"]["hall11"][0]
Hs=[(3,Z,None),(11,Z11,None),*((p,X,i)for i,p,X,r in spec["onePositive"]["required"])]
for L,k,*a in P["decode"](closures,N):
    if k=="FORCE":
        p,d,X,prev,i=a
        Hs.append((p,X,i))
Hs=sorted(set((p,tuple(X),i)for p,X,i in Hs),
          key=lambda t:(t[2] is not None,t[0],t[1],t[2] or 0))
assert len(Hs)==26
def credits(p,X,ban):
    prior=(F|base)-{ban}; result=[]
    for s in B:
        S=rref((V[i,s]for i in X if (i,s) in V and (i in prior or s in old[i])),p)
        outside=[i for i in X if i!=ban and i not in F|base and (i,s) in V and s not in old[i]]
        O={i:np.array([v%p for v in V[i,s]],dtype=np.int64)for i in outside}
        for row in S:
            j=int(np.flatnonzero(row)[-1])
            O={i:(a-a[j]*row)%p for i,a in O.items()}
        result.append((len(S),O))
    return result
A=[(p,X,i,credits(p,X,i))for p,X,i in Hs]
def fails(L,p,X,gr):
    return sum(t+len(rref((a for i,a in O.items()if i in L),p))for t,O in gr)<len(X)
cnt=Counter(); survivors=[]
for L in sorted(menus):
    need=set(L)
    for p,X,i,gr in A:
        if i not in need and fails(L,p,X,gr):
            if i is None:
                cnt["hall"]+=1
                break
            need.add(i)
    else:
        cap=sum(len(rref((V[i,s]for i in N if i not in F|need and (i,s) in V and s in old[i]),2221))
                for s in B)
        if cap<84:cnt["safe"]+=1
        else:survivors.append(L)
assert cnt=={"hall":1301,"safe":61}
assert len(survivors)==8
W=[144,146,147,148,149,150,161,167,171,175,208,214,279,297,303,
   336,338,339,340,341,344,350,361,362,363,364,365,367]
D=[L for L in survivors if sum(P["capacities"](V,old,F|base|set(L),W,11))<len(W)]
assert D==[(107,339),(122,305,339),(122,339)]
remain=sorted(set(survivors)-set(D))
assert remain==[(107,171),(122,171),(122,171,305),(122,297,335),(122,297,339)]
results=P["verify"](closures,remain,N,F,base,V,old)
print("AP28F exact lower extension: 1,370 relaxed profiles from original 2221 exchange arrows.")
print("Same native marks: 1,301 Hall, 61 compelled-name capacity, 3 further Hall; five profiles remain.")
print("Five private computational closure certificates:",results)
print("Pair lower 45; fixed original arithmetic lower 178 = 45 + 76 + 57.")
