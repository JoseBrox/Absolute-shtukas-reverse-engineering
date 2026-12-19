"""Actual upper-clock three-word odd obstructions and exact mark counts."""
from functools import cache
from itertools import combinations, permutations, product
from math import gcd, prod
from pathlib import Path
from runpy import run_path
D=run_path(str(Path(__file__).with_name('check_multi_grade_selective_window.py')))
ids,tags,reps,probe,absolute,read,top,right=(D[k] for k in (
    'ids','tags','reps','probe','absolute','read','top','right'))
tri=((0,1),(1,2),(2,0))

def mark(s,i,side,crossed):
    c=next(j for j in (0,1,2) if j not in (s,i))
    if crossed:
        return probe(s,i,side,1,c)
    M=next(M for M in reps if frozenset((s,i)) in M)
    E=tuple(sorted((s,i)))
    e={s:1,i:-1}
    return M,E,c,tuple(e[j] for j in E)

@cache
def grade(d,flags):
    g,l=absolute(d,*flags)
    F=read(g,l,right,False)
    assert F==read(g,l,top,True)
    return F

def named(weights):
    fs=[]
    for (s,i),(a,b) in zip(tri,weights):
        fs.extend((mark(s,i,0,b==2),mark(i,s,0,a==2)))
        if a==2: fs.append(mark(s,i,1,True))
        if b==2: fs.append(mark(i,s,1,True))
    assert len(set(fs))==sum(a+b for a,b in weights)
    return tuple(fs)

def capture(fs,words):
    by={}
    for s in ids:
        profiles=[]
        for d in (d for d in tags if d[0]==s):
            forms=[grade(d,flags) for flags in fs]
            Z=set().union(*(z for _,z,_ in forms))
            L={v for _,_,v in forms if v is not None}
            x=all(x for x,_,_ in forms) and not (Z&L)
            profiles.append((x,Z,L))
        assert all(profile==profiles[0] for profile in profiles)
        by[s]=profiles[0]
    free=[]; B=[]
    for j,(s,i) in enumerate(words):
        b=[0]*4
        for u,v in ((s,i),(i,s)):
            x,Z,L=by[u]
            for k in (0,1):
                t=(v,k)
                if t not in Z|L:
                    free.append(tuple(int(j==h) for h in range(len(words))))
                if x and t in L:
                    b[u]+=1
        B.append(tuple(b))
    return tuple(B),tuple(free)

def det(B):
    r=len(B)
    return sum((-1)**sum(pi[i]>pi[j] for i,j in combinations(range(r),2))*
               prod(B[i][pi[i]] for i in range(r)) for pi in permutations(range(r)))

def two_gcd(B):
    return gcd(*(B[i][k]*B[j][l]-B[i][l]*B[j][k]
                 for i,j in combinations(range(len(B)),2)
                 for k,l in combinations(range(len(B[0])),2)))

first={}
for w in product(product((1,2),repeat=2),repeat=3):
    F=named(w); B,free=capture(F,tri)
    assert not free
    assert all(B[j][s]==a and B[j][i]==b and sum(B[j])==a+b
               for j,((s,i),(a,b)) in enumerate(zip(tri,w)))
    absolute_det=abs(det([b[:3] for b in B]))
    assert absolute_det==prod(a for a,b in w)+prod(b for a,b in w)
    odd=absolute_det//(absolute_det&-absolute_det)
    assert odd in (1,3,5,9)
    for x in (3,5,9):
        if absolute_det%x==0:
            first[x]=min(first.get(x,len(F)),len(F))
assert first=={3:7,5:8,9:9}

for d in [(2,1,1),(2,2,1),(2,2,2)]:
    F=named(tuple((x,1) for x in d))
    assert all(capture(F[:i]+F[i+1:],tri)[1] for i in range(len(F)))
    B,_=capture(F,tri); B=[b[:3] for b in B]
    md=1+prod(d)
    assert abs(det(B))==md
    assert all(two_gcd([B[i],B[j]])==1 for i,j in combinations(range(3),2))
    for q in (2,3,4,5,7,9,10,27):
        reached={tuple(sum(a*b for a,b in zip(row,x))%q for row in B)
                 for x in product(range(q),repeat=3)}
        target={(u,v,w) for u,v,w in product(range(q),repeat=3)
                if (w-d[2]*v+d[2]*d[1]*u)%gcd(md,q)==0}
        assert reached==target

pi=(0,1,3,2)
def carry(F):
    M,E,k,eps=F
    P=frozenset(frozenset(pi[i] for i in w) for w in M)
    A=tuple(sorted(pi[i] for i in E))
    Q={pi[i]:b for i,b in zip(E,eps)}
    return P,A,pi[k],tuple(Q[i] for i in A)
F=named(((2,1),(1,1),(1,1)))
Ft=tuple(carry(f) for f in F)
Wt=[tuple(pi[i] for i in w) for w in tri]
B,T=capture(F,tri); Bt,Tt=capture(Ft,Wt)
assert not T and not Tt
assert Bt==tuple(tuple(b[pi[i]] for i in ids) for b in B)
Bf,Tf=capture(Ft,tri)
assert all(row[2]==0 for row in zip(*Bf)) and all(g[2]==0 for g in Tf)
assert gcd(*Bf[0])==1 and (0,1,0) in Tf

for forest in [[(0,1),(1,2),(2,3)],[(0,1),(0,2),(0,3)]]:
    for w in product(product(range(3),repeat=2),repeat=3):
        B=[tuple(a if j==s else b if j==i else 0 for j in ids)
           for (s,i),(a,b) in zip(forest,w)]
        for r in range(1,4):
            for Q in combinations(range(3),r):
                for C in combinations(ids,r):
                    v=abs(det([[B[i][j] for j in C] for i in Q]))
                    assert not v or v&(v-1)==0
print('64 actual upper triangles; first arities 7/8/9, proper sublists, depths, and carried/frozen controls verified.')
