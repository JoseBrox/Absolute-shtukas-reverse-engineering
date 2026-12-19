from itertools import product,combinations
import numpy as np
from collections import Counter
L=range(1,16); E=np.eye(8,dtype=np.int64); I4=np.eye(4,dtype=np.int64)
V=(0,1,2,4,8); VEC=dict(zip(V,np.vstack((np.zeros((1,4),dtype=np.int64),I4))))
ROOT={a^b:(a,b,VEC[b]-VEC[a]) for a,b in combinations(V,2)}
def bt(l,y):return (l&y).bit_count()%2
def q(l):return np.array([1]+[-bt(l&7,y) for y in range(1,8)],dtype=np.int64)
def exact_inverse(A):
 # Candidate integer inverse is independently certified by both exact products.
 B=np.rint(np.linalg.inv(A)).astype(np.int64);I=np.eye(len(A),dtype=np.int64)
 assert np.array_equal(A@B,I) and np.array_equal(B@A,I)
 return B
def base(l):
 B=E.copy()
 if l<8:return B,[y for y in range(8) if bt(l,y)]
 B[0]=q(l);return B,[0]
def compound(M,k):
 W=np.array(list(combinations(range(len(M)),k)))
 X=M[W[:,None,:,None],W[None,:,None,:]]
 if k==2:return X[:,:,0,0]*X[:,:,1,1]-X[:,:,0,1]*X[:,:,1,0]
 return (X[:,:,0,0]*(X[:,:,1,1]*X[:,:,2,2]-X[:,:,1,2]*X[:,:,2,1])
         -X[:,:,0,1]*(X[:,:,1,0]*X[:,:,2,2]-X[:,:,1,2]*X[:,:,2,0])
         +X[:,:,0,2]*(X[:,:,1,0]*X[:,:,2,1]-X[:,:,1,1]*X[:,:,2,0]))
def actual(l,kind):
 if kind=='G2':
  if l not in ROOT:
   T=np.eye(6,dtype=np.int64)
   return (T,T[:0]) if l in (13,14,15) else (T[:0],T)
  r=ROOT[l][2];j=np.flatnonzero(r)[0]
  B=np.vstack([r,I4[[x for x in range(4) if x!=j]]])
  P=compound(B,2);N=compound(exact_inverse(B).T,2);yes=[0,1,2]
 else:
  B,O=base(l);A=exact_inverse(B).T
  if kind=='P':P=B;N=A;yes=O
  if kind=='OR':
   P=np.kron(B,B);N=np.kron(A,A);yes=[8*i+j for i,j in product(range(8),repeat=2) if i in O or j in O]
  if kind=='Q3':
   P=compound(B,3);N=compound(A,3);threshold=2 if l<8 else 1
   yes=[i for i,J in enumerate(combinations(range(8),3)) if sum(x in O for x in J)>=threshold]
 assert np.array_equal(P@N.T,np.eye(len(P),dtype=np.int64))
 return P[yes],N[sorted(set(range(len(P)))-set(yes))]
def eval_unit(h,l):
 r=ROOT[h][2]
 if l==15:return False
 if l not in ROOT:return any(abs(v@r)==1 for v in I4)
 a=ROOT[l][2];j=np.flatnonzero(a)[0]
 R=[I4[i]-a[i]*a[j]*I4[j] for i in range(4) if i!=j]
 return any(abs(v@r)==1 for v in R)
src=Counter()
for h in ROOT:
 for k in L:
  if not bt(k,h):continue
  for l in L:
   if not bt(k,l):
    assert eval_unit(h,l)==(l!=15)
    src['present' if eval_unit(h,l) else 'omitted']+=1
# Exact Euclidean row elimination, changing the row lattice only by
# swapping rows or subtracting integer multiples. A unit pivot in every
# column certifies full integral row span, hence full span after any field base change.
def unitspan(R,d):
 R=np.concatenate(R,axis=0)
 R=np.unique(R,axis=0)
 for j in range(d):
  u=np.flatnonzero(R[j:,j])
  if not len(u):return False
  v=u[np.argmin(np.abs(R[j+u,j]))]+j
  R[[j,v]]=R[[v,j]]
  while (a:=int(R[j,j])) not in (-1,1):
   s=R[j+1:,j]//a
   R[j+1:,j:]-=s[:,None]*R[j:j+1,j:]
   assert np.max(np.abs(R),initial=0)<2**25
   u=np.flatnonzero(R[j+1:,j])
   if not len(u):return False
   v=u[np.argmin(np.abs(R[j+1+u,j]))]+j+1
   R[[j,v]]=R[[v,j]]
  R[j+1:,j:]-=(R[j+1:,j]*a)[:,None]*R[j:j+1,j:]
  assert np.max(np.abs(R),initial=0)<2**25
 return True
results=Counter()
for kind in ('P','OR','Q3','G2'):
 A={l:actual(l,kind) for l in L};d=A[1][0].shape[1]
 # "primal target": sum of annihilators. "dual target": sum of primal cuts.
 for k in L:
  K=[l for l in L if not bt(k,l)]
  for o in [None]+K:
   carry=[l for l in K if l!=o]
   for h in L:
    if h in K:continue
    for target,sign in (('primal',1),('dual',0)):
     family=[A[l][sign] for l in carry+[h]]
     assert unitspan(family,d),(kind,target,k,o,h)
     results[kind,target]+=1
print('Literal dual graph source evaluation checks:',dict(src))
print('Full integer spans covering every field:',dict(results))
assert set(results.values())=={960} and len(results)==8
