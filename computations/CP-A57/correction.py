from common import *
from phase import phases
from collections import Counter
links={5:[(7,1,2,1),(5,0,0,3)],7:[(1,0,3,1),(3,1,3,3)],17:[(1,0,3,3),(3,1,3,1)],43:[(7,1,0,3),(5,0,2,1)]}
allp={}
for p in S:
 B0,gs0,base=data(p);base=base*np.array([1,-1,1,1,1,1]);seen=set(); counts=Counter(); rowset=None
 for sw in ((1,3) if p else (1,)):
  B=matmul(B0,(1,0,0,sw),64);gs=[matmul(matmul(matinv(B,64),g,64),B,64) for g in gs0];gs=[tuple((-a if g[3]%4==3 else a)%64 for a in g) for g in gs]
  gs16=[tuple(x%16 for x in g) for g in gs];Q=local_cob(p,gs16);n=len(gs)
  rows=sorted({linearrow(p,x,n) for x in Q});
  if rowset is None: rowset=rows
  assert rowset==rows
  # basis of local patterns via greedy row independence: eval all q readings for all nonzero patterns
  pats=sorted(Q); assert len(pats)==len(rows)
  Es=np.array([eps6(g) for g in gs]);chi=np.array([(g[0]*g[3]-g[1]*g[2])%32 for g in gs]);D=np.vstack([rho(g,64)-np.eye(5,dtype=np.int64) for g in gs]);
  for ori in range(1,32,2):
   link=links.get(p)
   if link and ori%8!=link[(sw-1)//2][0]:continue
   K=ori*base; opts=[[o for o in range(STEP[i]) if np.all((K[:,i]+(chi-1)*o-Es[:,i])%STEP[i]==0)] for i in range(6)]
   for off in it.product(*opts):
    if link and tuple(off[:3])!=link[(sw-1)//2][1:]:continue
    if p==5 and (off[1]%2 or off[2]%2!=1):continue
    kk=(K+(chi-1)[:,None]*np.array(off)[None,:])%32;key=tuple(gs)+tuple(map(tuple,kk))
    if key in seen:continue
    if any(tuple(int(x)%8 for x in k[1:3])!=phases[tuple(x%16 for x in g)] for g,k in zip(gs,kk)):continue
    seen.add(key);x=2*np.stack([beta(g,k) for g,k in zip(gs,kk)]).ravel();v=solve(D,x,32);assert v is not None and np.all((D@v-x)%32==0)
    u=(x-D@v)%64;assert np.all(u%32==0);q=(u//32).reshape(n,5)[:,1:]
    if p==2:assert not np.any(q[2,:])
    # evaluate each constraint; sort by row to align
    dd={}
    for pat in pats:
     H=np.array(bits(pat,n*4)).reshape(n,4);r=linearrow(p,pat,n);vbit=sum(hilbits(p,q[:,j],H[:,j]) for j in range(4))%2
     assert r not in dd or dd[r]==vbit;dd[r]=vbit
    val=pack([dd[r] for r in rows]);counts[val]+=1
 allp[p]=(rowset,counts)
 print('p',p,'cases',len(seen),'rows',list(map(hex,rowset)),'rhs',dict(counts),flush=True)

# Combine affine RHS alternatives and identify rank and universal or common corrections.
def affine(rows,rhs,n):
 piv={}
 for x,b in zip(rows,rhs):
  while x:
   i=x.bit_length()-1
   if i in piv:y,a=piv[i];x^=y;b^=a
   else:piv[i]=(x,b);break
  if not x and b:return None
 sol=0
 for i,(r,b) in sorted(piv.items()):
  if ((r&sol).bit_count()%2)^b:sol|=1<<i
 return sol,len(piv)
R=[r for p in S for r in allp[p][0]];sols=[]
for val in it.product(*(allp[p][1] for p in S)):
 rhs=[b for p,x in zip(S,val) for b in bits(x,len(allp[p][0]))];sol=affine(R,rhs,28)
 if sol:sols.append((val,sol))
print('all consistent',len(sols),'of',np.prod([len(allp[p][1]) for p in S]));print('solutions',[(v,[hex((s[0]>>(7*i))&127) for i in range(4)],s[1]) for v,s in sols])

assert len(sols)==1 and sols[0][1][1]==12
assert [hex((sols[0][1][0]>>(7*i))&127) for i in range(4)]==["0x0","0x40","0x2","0x10"]
