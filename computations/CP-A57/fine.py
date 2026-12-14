from common import *
W=[set(V)]
while len(W[-1])>1: W.append(comm(W[-1]))
qs=[lambda v:(v[0]%2,),lambda v:(v[0]//2%2,v[1]%2,v[3]),lambda v:(v[0]//4%2,v[1]//2%2,v[2]),lambda v:(v[0]//8%2,)]
assert list(map(len,W))==[256,128,16,2,1]
# direct basis checks on all 2048 marked matrices
count=0
for g in it.product(range(1,16,2),range(0,16,2),range(0,16,2),range(1,16,4)):
 A=act(g);count+=1
 for X,Y in zip(W,W[1:]):
  for v in X:assert tuple(((A-np.eye(4,dtype=int))@v)%mods) in Y
assert count==2048
for j,q in enumerate(qs):
 d=len(q(zero)); locrows=[]
 for p in S:
  patterns=set(); n=len(local_bits(1,p)); localscale=[]
  for s in [1,3] if p else [1]:
   AA=[act(g)-np.eye(4,dtype=np.int64) for g in frame(p,s)]
   Q=set()
   for vv in V:
    ds=[tuple((A@vv)%mods) for A in AA]
    if all(v in W[j] for v in ds):Q.add(pack([x for v in ds for x in q(v)]))
   localscale.append(Q);patterns |= Q
  assert len(localscale)<2 or localscale[0]==localscale[1]
  print('stage',j,'p',p,'local size',[len(Q) for Q in localscale],'same',len(localscale)<2 or localscale[0]==localscale[1], 'patterns',sorted(patterns))
  # local orth complement to impose global necessary constraints
  orth=[x for x in range(1<<(n*d)) if all((x&y).bit_count()%2==0 for y in patterns)]
  for x in orth:
   r=0
   for i in range(d):
    for k,u in enumerate(units):
     if sum(((x>>(t*d+i))&1)*v for t,v in enumerate(local_bits(u,p)))%2:r|=1<<(7*i+k)
   locrows.append(r)
 B=kernel(locrows,7*d)
 # global coboundaries with values in W[j] on all group gens
 globalpat=set();As0=[A-np.eye(4,dtype=np.int64) for A in As]
 # map group gens to chars: (-1,lambda,mu,2) from matrices; 5 diag and 5 second chi2=1; need exact evaluation to identify quadratic classes; can directly find masks from local equalities of global coboundary on all places.
 for vv in V:
  if not all(tuple((A@vv)%mods) in W[j] for A in As0):continue
  rr=[]
  # map coboundary bits on local frame s=1 to global character by injectivity
  for p in S:
   AA=[act(g)-np.eye(4,dtype=np.int64) for g in frame(p,1)]
   rr.extend(q(tuple((A@vv)%mods)) for A in AA)
  globalpat.add(pack([x for v in rr for x in v]))
 # actual global candidates expressed as masks
 assert len(B)==[0,1,2,1][j] and len(globalpat)==2**len(B)
 print('STAGE',j,'global dim',len(B),'global coboundary image',len(globalpat),'basis',[[hex((x>>(7*i))&127) for i in range(d)] for x in B])
# quotient by V[2]: possible classes represented by (a mod8,c mod2)
qmods=np.array([8,2]);Qv=list(it.product(range(8),range(2)));zq=(0,0)
def qact(g):return act(g)[:2,:2]
Aqs=[qact(g) for g in gens];Iq=np.eye(2,dtype=int)
for g,A in zip(gens,Aqs):print('qact',g,A%qmods[:,None])
QW=[set(Qv),{(a,c) for a,c in Qv if a%2==0},{(a,c) for a,c in Qv if a%4==0 and c==0},{zq}]
Qqs=[lambda v:(v[0]%2,),lambda v:(v[0]//2%2,v[1]),lambda v:(v[0]//4%2,)]
for j,q in enumerate(Qqs):
 d=len(q(zq)); locrows=[]
 for p in S:
  patterns=set(); n=len(local_bits(1,p)); localscale=[]
  for s in [1,3] if p else [1]:
   AA=[qact(g)-Iq for g in frame(p,s)]
   Q=set()
   for vv in Qv:
    ds=[tuple((A@vv)%qmods) for A in AA]
    if all(v in QW[j] for v in ds):Q.add(pack([x for v in ds for x in q(v)]))
   localscale.append(Q);patterns |= Q
  assert len(localscale)<2 or localscale[0]==localscale[1]
  print('Q stage',j,'p',p,'local size',[len(Q) for Q in localscale],'same',len(localscale)<2 or localscale[0]==localscale[1], 'patterns',sorted(patterns))
  orth=[x for x in range(1<<(n*d)) if all((x&y).bit_count()%2==0 for y in patterns)]
  for x in orth:
   r=0
   for i in range(d):
    for k,u in enumerate(units):
     if sum(((x>>(t*d+i))&1)*v for t,v in enumerate(local_bits(u,p)))%2:r|=1<<(7*i+k)
   locrows.append(r)
 B=kernel(locrows,7*d)
 globalpat=set();As0=[A-Iq for A in Aqs]
 for vv in Qv:
  if not all(tuple((A@vv)%qmods) in QW[j] for A in As0):continue
  rr=[]
  for p in S:
   AA=[qact(g)-Iq for g in frame(p,1)]
   rr.extend(q(tuple((A@vv)%qmods)) for A in AA)
  globalpat.add(pack([x for v in rr for x in v]))
 assert len(B)==[0,1,1][j] and len(globalpat)==2**len(B)
 print('Q STAGE',j,'global dim',len(B),'global coboundary image',len(globalpat),'basis',[[hex((x>>(7*i))&127) for i in range(d)] for x in B])
