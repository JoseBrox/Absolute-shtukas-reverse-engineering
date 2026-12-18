#!/usr/bin/env python3
"""Exact necessary wordwise-score tests on invariant partitions."""
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from collections import Counter
import sympy as S

W=list(product((1,-1),repeat=4))
def canon(X):
    n={};return tuple(n.setdefault(x,len(n)) for x in X)
def dims(I):
    return [int(i in I) for i in range(4)]
def counts(v):
    return (v[0]+v[1],v[2]+v[3])
def sumv(*xs):
    return tuple(map(sum,zip(*xs)))
def scale(c,v):
    return tuple(c*x for x in v)
def add(name,part,v):
    old.append((name,canon(part),tuple(v)))

old=[]
for n in range(1,5):
    for I in combinations(range(4),n):
        add(('J',I),[tuple(w[i] for i in I) for w in W],(*counts(dims(I)),0,0))
for i,j in combinations(range(4),2):
    K=[k for k in range(4) if k not in (i,j)]
    for n in range(3):
        for I in combinations(K,n):
            v=(*counts(dims(I)),0,0)
            r=(0,0,*counts(dims((i,j))))
            for a,b in product((1,-1),repeat=2):
                U=[(int(w[i]==a and w[j]==b),*(w[k] for k in I)) for w in W]
                add(('U',i,j,a,b,I),U,sumv(r,v))
            for (p,q),a in product(((i,j),(j,i)),(1,-1)):
                rr=[Q(0)]*4;rr[p]=1;rr[q]=Q(1,2)
                F=[(w[p],w[q] if w[p]==a else 0,*(w[k] for k in I)) for w in W]
                add(('C',p,q,a,I),F,sumv((*counts(rr),0,0),v))
for i,j,k,l in ((0,1,2,3),(2,3,0,1)):
    for n in range(3):
        for I in combinations((k,l),n):
            add(('P',i,j,I),[(w[i]*w[j],*(w[x] for x in I)) for w in W],
                (*counts(dims((i,)+I)),0,0))
    for a,b in product((1,-1),repeat=2):
        add(('UP',i,j,a,b),[(int(w[i]==a and w[j]==b),w[k]*w[l]) for w in W],
            (*counts(dims((k,))),*counts(dims((i,j)))))
add(('PP',),[(w[0]*w[1],w[2]*w[3]) for w in W],(1,1,0,0))
for a,b,c,d in product((1,-1),repeat=4):
    add(('Q',a,b,c,d),[(int(w[0]==a and w[1]==b),int(w[2]==c and w[3]==d)) for w in W],(0,0,2,2))
assert len(old)==240 and len({p for _,p,v in old})==240

P=list(permutations((1,2,3)))
grp=[tuple(4*([0,*p][i//4])+[0,*q][i%4] for i in range(16)) for p,q in product(P,repeat=2)]
pairs=set(combinations(range(16),2)); orbs=[]
while pairs:
 x,y=min(pairs); o={tuple(sorted((g[x],g[y]))) for g in grp}; pairs-=o;orbs.append(o)
def join(P,O):
 m=list(range(16))
 def f(i):
  while m[i]!=i: i=m[i]
  return i
 reps={}
 for i,j in enumerate(P):m[f(i)]=f(reps.setdefault(j,i))
 for i,j in O:m[f(i)]=f(j)
 return canon([f(i) for i in range(16)])
seen={tuple(range(16))}; todo=list(seen)
for P in todo:
 for O in orbs:
  X=join(P,O)
  if X not in seen:seen.add(X);todo.append(X)
assert len(todo)==63
assert all(canon([P[g[i]] for i in range(16)])==P for P in todo for g in grp)
prime=(2,3,5,7,11,13)
def entropy(P):
    h=[Q(4)]+[Q(0)]*5
    for m in Counter(P).values():
        t=m
        for i,p in enumerate(prime):
            while t%p==0:h[i]-=Q(m,16);t//=p
        assert t==1
    return tuple(h)
def tab(x,y):
    T=[[0]*(max(y)+1) for i in range(max(x)+1)]
    for a,b in zip(x,y):T[a][b]+=1
    return list(zip(*T))
def eq(P,old):
    H=entropy(P);eqs=[((2,2,0,0),H,('fullJ',))]
    groups={}
    for name,p,v in old:
        C=tab(P,p)
        key=tuple(sorted(C)) # keeps R-label order, may miss equal tables but never invents them
        if key in groups:
            ov, on=groups[key]
            if ov!=v:eqs.append((sumv(v,scale(-1,ov)),(0,)*6,(name,on)))
        else:groups[key]=(v,name)
        if all(sum(x>0 for x in col)==1 for col in C):
            eqs.append((v,H,(name,'is finer')))
        if all(sum(x>0 for x in row)==1 for row in zip(*C)):
            eqs.append((v,entropy(p),(name,'is coarser')))
        if all(16*x==Counter(P)[i]*sum(col) for col in C for i,x in enumerate(col)):
            eqs.append((v,(0,)*6,(name,'is independent')))
    return eqs
def reduce(eqs):
    # Maintain a short exact row-span certificate.
    basis={}; cert=[]
    for a,b,nm in eqs:
        row=tuple(map(Q,a+b)); reduction=row
        for i,br in sorted(basis.items()):
            val=reduction[i]
            if val:reduction=sumv(reduction,scale(-val,br))
        t=next((i for i,x in enumerate(reduction) if x),None)
        if t is None:continue
        if t>=4:return None,cert+[(a,b,nm)]
        basis[t]=scale(1/reduction[t],reduction)
        cert.append((a,b,nm))
    return basis,cert
if __name__=='__main__':
    records=[]
    lookup={p:name for name,p,v in old}
    for R in todo:
        b,cert=reduce(eq(R,old))
        info='old' if R in lookup or len(set(R))==1 else 'new'
        records.append((info,'pass'+str(len(b)) if b is not None else 'fail'))
        if info=='new' and b is not None:
            e=''.join('0123456789abcdef'[a] for a in R)
            print(e, len(b), tuple(sorted(Counter(R).values())),cert)
    print(Counter(records))
