"""One physical pair at the actual CP399 upper grade: exact ring-independent test."""
from collections import Counter
from itertools import combinations_with_replacement, combinations, product
from math import gcd
from pathlib import Path
from runpy import run_path

A=run_path(str(Path(__file__).with_name('check_multi_grade_selective_window.py')))
ids,tags,reps,probe,expected,S=(A[k] for k in ('ids','tags','reps','probe','expected','S'))
d0={s:next(d for d in tags if d[0]==s) for s in ids}
s,r=0,1
cols=[(u,t) for u in (s,r) for t in (S,*[(i,b) for i in ids if i!=u for b in (0,1)])]
X={cols.index((u,S)) for u in (s,r)}
port={u:{cols.index((u,(i,b))) for b in (0,1)} for u,i in ((s,r),(r,s))}
visible=port[s]|port[r]
shared=visible|X|{cols.index((u,(j,0))) for u in (s,r) for j in (2,3)}
assert len(shared)==10
ALL=set(range(len(cols)))

def stage(fl):
    eq=[]
    for u in (s,r):
        x,Z,L=expected(d0[u],*fl,'upper')
        a=cols.index((u,S))
        if not x:
            eq.append((a,-1))
        eq += [(cols.index((u,t)),-1) for t in Z]
        if L is not None:
            eq.append((cols.index((u,L)),a))
    return tuple(sorted(eq))

def merge(fs,rec):
    n=len(cols)
    zero=n*len(fs)
    parent=list(range(zero+1))
    def root(x):
        while parent[x]!=x:
            x=parent[x]
        return x
    def add(x,y):
        parent[root(x)]=root(y)
    for j,F in enumerate(fs):
        for x,y in F:
            add(n*j+x,zero if y<0 else n*j+y)
        for t in rec:
            add(t,n*j+t)
    comps=Counter(root(i) for i in visible if root(i)!=root(zero))
    return gcd(*comps.values())

stages=sorted({stage((M,E,k,eps)) for M in reps for E in combinations(ids,2)
               for k in set(ids)-set(E) for eps in product((-1,1),repeat=2)})
assert len(stages)==45
pcount=tcount=0
for F,G in combinations_with_replacement(stages,2):
    forced=merge([F,G],ALL)
    suppress=lambda T,u: all((p,-1) in T for p in port[u])
    assert forced in (0,1)
    assert (forced==0)==((suppress(F,s) and suppress(G,r)) or
                         (suppress(G,s) and suppress(F,r)))
    pcount+=1
for forms in combinations_with_replacement(stages,3):
    assert merge(forms,shared)==merge(forms,ALL)
    tcount+=1

Z=stage((frozenset((frozenset((0,2)),frozenset((1,3)))),(0,2),3,(1,-1)))
B=stage(probe(0,1,1,1,3))
G=stage(probe(0,1,0,-1,3))
F=stage(probe(0,1,0,1,3))
assert merge([Z,B,G],ALL)==0
assert merge([Z,B,G],ALL-{cols.index((0,(2,0)))})==1
assert merge([Z,B,F],ALL)==0
assert merge([Z,B,F],ALL-{cols.index((0,S))})==1
print(f'{len(stages)} upper endpoint signatures; {pcount} pair and {tcount} triple exact image controls.')
