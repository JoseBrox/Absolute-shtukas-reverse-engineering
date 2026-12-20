
from itertools import permutations, combinations
from fractions import Fraction as F
from math import comb
from functools import reduce
from math import lcm
V=range(5)
E=list(combinations(V,2))
def key(i,j):return tuple(sorted([i,j]))
P=[list(map(lambda e:E.index(key(p[e[0]],p[e[1]])),E)) for p in permutations(V)]
def orbit(x):
    s={sum(((x>>i)&1)<<pi for i,pi in enumerate(p)) for p in P}
    return s|{1023-x for x in s}
seen=set(); O=[]
for m in range(1024):
    if m not in seen:
        s=orbit(m);seen|=s;O.append(sorted(s))
T=[(0,1),(0,2),(1,2)];S0=[(0,3),(0,4)];S1=[(0,3),(3,4)]
A=[(0,j) for j in range(1,5)]
def category(mask,edges):
    return sum(mask.get(e,0)<<i for i,e in enumerate(edges))
rows=[(n,x,t) for n in ('T0','T1') for x in range(4) for t in range(9)]+[('S',x) for x in range(16)]
B=[(F(1,24) if r[2] in (0,7,8) else F(1,48)) if r[0]!='S' else F(1,16) for r in rows]
def co(col):
    z=dict.fromkeys(rows,F(0))
    for bm in col:
        m={e:(bm>>i)&1 for i,e in enumerate(E)}
        for mt,S in [('T0',S0),('T1',S1)]:z[(mt,category(m,S),category(m,T))]+=F(1,len(col))
        z[('S',category(m,A))]+=F(1,len(col))
    return z

def prototype(m):
    inactive=[e for e in E if e[1]>=m]
    group=[tuple(p)+tuple(q) for p in permutations(range(m)) for q in permutations(range(m,5))]
    seen=set(); patterns=[]
    for b in range(1<<len(inactive)):
        if b in seen: continue
        orb={sum(((b>>i)&1)<<inactive.index(key(p[e[0]],p[e[1]])) for i,e in enumerate(inactive)) for p in group}
        seen|=orb
        patterns.append((b,sorted(orb),inactive))
    return patterns
def ac(m,orb,inactive):
    z=dict.fromkeys(rows,F(0))
    for active in combinations(V,m):
      f=dict(enumerate(list(active)+[i for i in V if i not in active]))
      for b in orb:
       bb={key(f[e[0]],f[e[1]]):((b>>i)&1) for i,e in enumerate(inactive)}
       for dual in (False,True):
        b={e:(1-x if dual else x) for e,x in bb.items()}
        w=F(1,comb(5,m)*len(orb)*2*(m-1))
        for mode,tes,S in [('T0',T+S0,S0),('T1',T+S1,S1),('S',A,None)]:
          a=[e for e in tes if all(i in active for i in e)]
          def emit(mat,n=1,tri=False):
            if mode!='S':
                z[(mode,category(mat,S),8 if tri else category(mat,T))]+=n*w
            else:
                z[('S',category(mat,A))]+=n*w
          if mode!='S' and all(i in active for i in (0,1,2)):
              sp=[e for e in S if e in a]
              emit({**b,**{e:int(dual) for e in sp}},2,True)
              for e in sp:
                  emit({**b,**{e:int(dual) for e in T},**{f:int((f==e)^dual) for f in sp}})
              emit({**b,**{e:int(dual) for e in T},**{e:int(dual) for e in sp}},m-3-len(sp))
          else:
              for e in a:
                  emit({**b,**{f:int((f==e)^dual) for f in a}})
              emit({**b,**{f:int(dual) for f in a}},m-1-len(a))
    return z
inds=[(0,o[0]) for o in O]+[(m,b) for m in (3,4,5) for b,orb,ina in prototype(m)]
cols=[co(o) for o in O]+[ac(m,orb,ina) for m in (3,4,5) for b,orb,ina in prototype(m)]
X=[[z[r] for z in cols] for r in rows]

seed={(0,3):F(41,896),(0,7):F(43,896),(0,15):F(83,2688),(0,54):F(5,224),(3,0):F(83,384),(3,15):F(5,56),(3,27):F(1,14),(4,1):F(57,896),(4,3):F(87,896),(4,7):F(275,896),(5,0):F(23,2688)}
Y=[seed.get(z,F(0)) for z in inds]
assert sum(Y)==1 and len(cols)==50
assert all(sum(a*b for a,b in zip(row,Y))==d for row,d in zip(X,B))
base=[]
for (m,b),w in seed.items():
    if m==0:
        n=len(next(o for o in O if o[0]==b))
    else:
        n=comb(5,m)*len(next(o for k,o,_ in prototype(m) if k==b))*2*(m-1)
    base.append((w/n).denominator)
N=reduce(lcm,base)
Z={r:sum(a*b for a,b in zip(row,Y)) for row,r in zip(X,rows)}
TYPES=range(9)
masses={t:F(1,6) if t in (0,7,8) else F(1,12) for t in TYPES}
def den(v,t):
    if t==8:return 2*max(0,min(3*v-1,2-3*v))
    if t==0:return max(0,1-3*v)
    if t==7:return max(0,3*v-2)
    if t in (1,2,4):return v if v<=F(1,3) else max(0,1-2*v)
    return den(1-v,1)
grid_profiles=0
for q in (6,12,24):
    grid=[F(i,q) for i in range(q+1)]
    U={F(0),F(1)}
    for t in TYPES:
        cum=F(0)
        for i in range(q):
            a,c=grid[i:i+2]
            s=(c-a)*(den(a,t)+den(c,t))/2
            cum+=s/masses[t]
            U.add(cum)
            for M in ('T0','T1'):
              for x in range(4):
                assert Z[M,x,t]*s/masses[t]==s/4
                grid_profiles+=1
        assert cum==1
    D=reduce(lcm,[x.denominator for x in U])
    assert (D*(max(U)-min(U))).denominator==1
    print('grid',q,'common-chronological-u-denominator',D)
def edgeval(x,i,j):return (0 if i==0 else (x>>(i-1))&1)^(0 if j==0 else (x>>(j-1))&1)
physical=0
for p in permutations(V):
    f=[sum(edgeval(x,p[0],p[i])<<(i-1) for i in range(1,5)) for x in range(16)]
    assert len(set(f))==16
    for x in range(16):
      for i,j in E:
        assert edgeval(f[x],i,j)==edgeval(x,p[i],p[j]);physical+=1
for x in range(16):
    alt=sum(edgeval(x,1,j)<<(i-1) for i,j in [(1,2),(2,3),(3,0),(4,4)])
    fixed=alt^((alt&4)<<1)
    wanted=sum(b<<(i-1) for i,b in [(1,edgeval(x,1,2)),(2,edgeval(x,1,3)),(3,edgeval(x,0,1)),(4,edgeval(x,0,4))])
    assert fixed==wanted
w={m:sum(y for (n,_),y in zip(inds,Y) if m==n) for m in [0,3,4,5]}
defect=sum(w[m]*F(comb(2,m-3),comb(5,m)*(m-1)) for m in (3,4,5))
assert defect==F(1,12)
for field in (2,3,101):
    for m in (3,4,5):
        d=m-1; s=[1]+[0]*(d-1); a=[-1,1]+[0]*(d-2)
        assert any(z%field for z in a) and a[1]%field and a[0]%field
        assert sum(x*y for x,y in zip(s,a))%field
print('columns',len(cols),'rows',len(rows),'base-rank',N,'grid-profile-checks',grid_profiles,'word-checks',physical,'signed-deficit',defect, 'weights',w)

def rr(M,p,d):
    A=[[x%p for x in h] for h in M]; r=0
    for j in range(d):
        s=next((i for i in range(r,len(A)) if A[i][j]),None)
        if s is None: continue
        A[s],A[r]=A[r],A[s]
        for i in range(r+1,len(A)):
            a,b=A[r][j],A[i][j]
            A[i]=[(a*x-b*y)%p for x,y in zip(A[i],A[r])]
        r+=1
    return r
def ir(a,b,p,d):
    return rr(a,p,d)+rr(b,p,d)-rr(a+b,p,d)
for p in (2,3,7,101):
    checked=F(0); tests=0
    for m in (3,4,5):
        d=m-1
        for I in combinations(V,m):
            if not {0,1,3} <= set(I): continue
            basis=[tuple(int(i==j) for j in range(d)) for i in range(d)]
            oth=sorted(set(I)-{3}); i,j=oth.index(0),oth.index(1)
            h=[basis[i]]; hm=[v for k,v in enumerate(basis) if k!=i]
            a=[tuple(y-x for x,y in zip(basis[i],basis[j]))]
            ah=[tuple(x+y for x,y in zip(basis[i],basis[j]))]+[v for k,v in enumerate(basis) if k not in (i,j)]
            for T,X,Y in ((a,h,hm),(ah,hm,h)):
                z=rr(T,p,d)-ir(T,X,p,d)-ir(T,Y,p,d)
                assert z==1
                checked+=w[m]*z/(2*comb(5,m)*d); tests+=1
    assert checked==F(1,12) and tests==8
print('raw carried signed checks',32,'weighted signed deficit',checked)
