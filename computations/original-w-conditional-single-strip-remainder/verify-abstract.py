import math
from itertools import product
from fractions import Fraction
def grid(m):
 t=m+2;n=2*t+1;l=t-1;k=n-t+1
 r=1024*n;a=100*r;t0=300*r
 aa=[a-3*r//2+64*i for i in range(n+1)]
 bb=[a+3*r//2+64*i for i in range(n+1)]
 ff=[t0-r+4*i for i in range(n+1)]
 ee=[t0+r-4*i for i in range(n+1)]
 H=(aa[0],bb[n]);T=(t0-1,t0+1)
 C=(aa[t],bb[n-t],*T)
 A=lambda i:(aa[i],bb[i],ff[i],ee[i])
 V=[A(i) for i in range(l+1)]+[C]+[A(i) for i in range(k,n+1)]
 W=[C,(aa[0],bb[l],ff[0],ee[l]),(aa[k],bb[n],ff[k],ee[n]),A(n)]
 return n,t,l,H,T,V,W,aa,bb,ff,ee
def projection(a,b,coord,v):
 return tuple(x if a<c<=b else 0 for x,c in zip(v,coord))
def got(E,coord,F):
 a,b,f,e=E
 return [projection(a,b,coord,F[j]) for j in range(len(F)) if f<coord[j]<=e]
pools=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89]
checks=cases=ordinary=fresh=0
for m in range(2,25):
 n,t,l,H,T,V,W,aa,bb,ff,ee=grid(m)
 d=3*m+2
 coord=[]
 for i in range(1,l):
  coord.extend([aa[i]+32,ff[i]-1,ff[i]+1])
 coord.extend([bb[n-1]+32,sum(T)//2])
 original=[tuple(int(i==j) for i in range(d)) for j in range(d)]
 F=original[:]
 for i,p in enumerate(pools[:m]):
  r,a,b=original[3*i:3*i+3]
  F[3*i+1]=tuple(u+v for u,v in zip(a,r))
  F[3*i+2]=tuple(u+p*v for u,v in zip(b,r))
 F[-1]=tuple(a+b for a,b in zip(original[-1],original[-2]))
 assert all(coord[i]<coord[j] for j,v in enumerate(F) for i,x in enumerate(v) if x and i!=j)
 for comp,ed in [('V',V),('W',W)]:
  for i in range(m):
   dd=[]
   for E in ed:
    if E[0]<coord[3*i]<=E[1]:
      rows=got(E,coord,F)
      assert all(sum(x!=0 for x in z)<=1 for z in rows)
      d0=math.gcd(*(z[3*i] for z in rows))
      assert d0>0
      dd.append(d0)
    checks+=1
   assert math.lcm(*dd)==(pools[i] if comp=='V' else 1);ordinary+=1
   for p in (2,3,5,7,11,13,17,19):
    for h in range(1,5):
     q=p**h
     # Admissible full-output paid multiples after the exact integral section.
     eff=q//math.gcd(q,3)
     red=math.gcd(math.lcm(*dd),eff)
     assert red==(p if comp=='V' and eff%p==0 and p==pools[i] else 1);fresh+=1
  assert any(E[0]<coord[-2]<=E[1] for E in ed)
  assert all(math.gcd(*(v[-2] for v in got(E,coord,F)))==1 for E in ed if E[0]<coord[-2]<=E[1])
 # C0 function: T and T_n have precisely the final actual source and
 # T_l has no supported left donor. Thus projections are span(e_{right}).
 for se in [T,(ff[l],ee[l]),(ff[n],ee[n])]:
  assert [j for j in range(d) if se[0]<coord[j]<=se[1]]==[d-1]
 # Interlaced donor pairs: at most one pair meets a single half-cut.
 assert all(coord[3*i+2]<coord[3*(i+1)+1] for i in range(m-1))
 for c in sorted(coord):
  bad=[i for i in range(m) if coord[3*i+1]<=c<coord[3*i+2]]
  assert len(bad)<=1;cases+=1
print('Abstract EX/FG relative prototype; ordinary edge membership controls:',checks)
print('Combined scalar ordinary controls:',ordinary,'effective reduced controls:',fresh,'half-cut interlacing controls:',cases)
print('No native W transition or native FS all-prime loss asserted.')
