"""Closed formula and genuine norm-corestriction decomposition of A244 R8."""
from mixed import *
def D(g,m):
 h=inv(g,m);return pow(det(h,m),-1,m)*rho(h,m).T%m

def R8(g):
 a,b,c,d=g;C=eps6(g)[0]
 return np.array([0,d-1,d-1+4*C,(b//2)*d+d-1,2*b],dtype=np.int64)%8
# Direct generator check (all mod16 representatives); R8 depends mod16.
gens=[(1,0,2,1),(15,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]
assert [R8(g).tolist() for g in gens]==[[0,0,0,0,0],[0,0,0,0,0],[0,0,4,0,0],[0,4,0,4,0],[0,0,0,1,4]]
for g in G16:
 for h in gens:assert np.array_equal(R8(mm(g,h,16)),(R8(g)+D(g,8)@R8(h))%8)
# A218 actual norm roots alpha0=1-r, alpha1=1+r, product mu.
r=ec(A8,A8)[0];s=ec(B8,B8)[0]-1
u0=I*f1(A8);u1=I*f1(ec(A8,ec(B8,B8)));assert u0*u1==s
assert u0*u0==1-r and u1*u1==1+r

def chi(g):return np.array([(g[0]-1)//2%2,g[2]//2%2,g[1]//2%2,eps6(g)[0]],dtype=np.int64)
def k0(g):
 a,b,c,d=g;ig=I**det(g,8);sg=c//2%2
 # target-zero: action on source index sg.
 P8=pts[(2*(a+2*sg*b))%16,(2*(c+2*sg*d))%16]
 u=ig*f1(P8);assert u/u0 in (F(1),F(-1));return int(u/u0==F(-1))
def fit(vals):
 cand=[x for x in product(range(2),repeat=4) if all(int(np.dot(x,chi(g))%2)==v for g,v in vals)]
 assert len(cand)==1;return cand[0]
U=[];W=[]
for g in G16:
 k1=k0(g)^int(chi(g)[2]);u=(g[3]-1)//4%2
 w=int((R8(g)[3]-phases[g][1])%8);assert w%4==0
 U.append((g,u^k1));W.append((g,w//4))
# The octic pair is linked by k0+k1=kappa8(mu), with known
# square-root signs. Test the reference decomposition for every permitted
# octic residue k0, using the same actual MR as in mixed.py.
V0=np.array([0,0,0,1,0],dtype=np.int64);V1=np.array([0,4,4,1,0],dtype=np.int64)
for g in G16:
 C=g[2]//2%2;B=g[1]//2%2;A=eps6(g)[0];k=phases[g][1]
 for j,V in enumerate((V0,V1)):
  assert np.array_equal((D(g,8)@V)%8,(det(g,8)*(V0,V1)[j^C])%8)
 for z in range(k0(g),8,2):
  zz=(k-z)%8;u=(z*V0+zz*V1)%8
  correction=4*np.array([0,B^A,B,A,B])
  assert np.array_equal((u+correction)%8,R8(g))
print('all linked octic residues and coefficient transport verified')
print('u-k1 character (-1,lambda,mu,2)',fit(U),'w character',fit(W))
