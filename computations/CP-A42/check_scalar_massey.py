"""CP-A42: scalar binary reduction, explicit norm orbit and actual-character constraints.
Requires NumPy and the pinned CP-A41 local_scalar and small routines.
Only the finite algebra and the necessary local-frame constraints are tested.
No ray class group or Artin parity is computed here.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'CP-A41'))
from local_scalar import *
from small import proj
from scalar import p as good, i4, r as rg, s as sg, f0,f1,pt
p=good
s2=next(a for a in range(p) if a*a%p==2)
rowroots=[s2*f0(pt(2*j,1))*f1(pt(2*j,1))%p for j in (0,1)]
colroots=[s2*f0(pt(1,2*j))*i4*f1(pt(1,2*(1-j)))%p for j in (0,1)]
vs=[1,1]
if rowroots[0]*rowroots[1]%p!=colroots[0]*colroots[1]%p:
 colroots[1]=-colroots[1]%p;vs[1]=-1
assert rowroots[0]*rowroots[1]%p==colroots[0]*colroots[1]%p
for j in range(2):
 sr=(-1)**j*sg;rr=(-1)**j*rg
 assert rowroots[j]**2%p==2*sr*(1+sr)%p and colroots[j]**2%p==2*rr*(1+rr)%p
print('row roots',rowroots,'col roots',colroots,'product',rowroots[0]*rowroots[1]%p)
def chiA(g):return g[2]//2%2
def chiB(g):return g[1]//2%2
def chiS(g):return (g[0]-1)//2%2
def chi2(g):return int(det(g,8) in (3,5))
def chiC(g):return chiA(g)^chiB(g)^chiS(g)
@lru_cache(None)
def rowcol8(g):
 a,b,c,d=g;A=chiA(g);B=chiB(g)
 q=pt(b+2*B*a,d+2*B*c)
 gu=(-1)**chi2(g)*s2*f0(q)*f1(q)%p
 q0=pt(a+2*A*b,c+2*A*d);q1=pt(a+2*(1-A)*b,c+2*(1-A)*d)
 gv=vs[A]*(-1)**(chi2(g)+chiS(g))*s2*f0(q0)*i4*f1(q1)%p
 rr=gu*pow(rowroots[0],-1,p)%p;ss=gv*pow(colroots[0],-1,p)%p
 assert rr in (1,p-1) and ss in (1,p-1)
 return int(rr==p-1),int(ss==p-1)
def rowcol(g):return rowcol8(tuple(x%8 for x in g))
def gauss(g):
 a,b,c,d=g;return b//2*pow(a,-1,8)%8,c//2*pow(a,-1,8)%8
def F0(g):
 a=g[0]%32
 if a%4==3:a=-a%32
 return [pow(5,i,32) for i in range(8)].index(a)
G8=[g for g in product(range(8),repeat=4) if g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1]
for g in G8:
 for h in G8:
  R,S=rowcol(g);r,s=rowcol(h);q,t=rowcol(mm(g,h,8));assert q==R^r^(chiB(g)*chiC(h));assert t==S^s^(chiA(g)*chiC(h))
print('row/col phase identities',len(G8)**2)
# Check the exact Gauss formulas modulo8 using all 2048 mod16 representatives.
G=[g for g in product(range(16),repeat=4) if g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1]
H=np.array(G,dtype=np.int64);ra,sa=np.array([gauss(g) for g in G]).T;ch=np.array([det(g,8) for g in G]);logs={pow(5,i,32):i for i in range(8)};lg=np.zeros(32,dtype=np.int64)
for i in range(1,32,2):lg[i]=F0((i,0,0,1))
inv8=np.array([pow(i,-1,8) if i%2 else 0 for i in range(8)])
for j,g in enumerate(G):
 a,b,c,d=g;u,v,w,t=H.T
 aa=a*u+b*w;bb=a*v+b*t;cc=c*u+d*w
 rgh=bb//2*inv8[aa%8]%8;sgh=cc//2*inv8[aa%8]%8
 assert np.all((sgh-sa[j]-ch[j]*sa-4*(ra[j]%2)*(sa%2))%8==0)
 assert np.all((rgh-ra-ch*ra[j]-4*(ra[j]%2)*(sa%2))%8==0) # right twisted: r_h+chi_h r_g
 diff=(lg[aa%32]-lg[a]-lg[u])%8;prod0=ra[j]*sa
 assert np.all((diff-prod0+4*(prod0*(prod0-1)//2%2))%8==0)
 assert (det(g,8)*(b//2)*d**3-ra[j]-4*chiA(g)*chiB(g))%8==0
 # Verify the exact residual two-cocycle decomposition with arbitrary compatible Y_h,Z_h,Z_g.
 A,B=chiA(g),chiB(g);a0,b0=sa%2,ra%2
 for K,Zg,Zh in product(range(2),repeat=3):
  Y=(sa+4*K)%8;zgh=(Zg+Zh+B*a0)%2
  c8=(det(g,8)*(b//2)*d**3*Y+4*A*Zh)%8
  assert np.all((c8-diff)%4==0)
  lhs=(c8-diff)//4%2
  rhs=(B*(K+sa//2)+(ra[j]//2+Zg)*a0+((A+1)*Zg+(a0+1)*Zh+((A+a0)%2+1)*zgh))%2
  assert np.all(lhs==rhs)
print('Gauss pairs',len(G)**2,'binary cochain checks',8*len(G)**2)

def alphabeta(g,X):
 A,B,C=chiA(g),chiB(g),chiC(g);Y,Z=proj(X);R,S=gauss(g);assert (Y-S)%4==0
 K=(Y-S)//4%2;U=K^(S//2%2);V=R//2%2^Z
 RR,SS=rowcol(g);Ud=SS^(A*C);Vd=RR
 return U^Ud,V^Vd
units=[-1,2,3,5,7,17,43];vals=[]
for mask in range(128):
 rad=1
 for i,p0 in enumerate(units):
  if mask>>i&1:rad*=p0
 vals.append(rad)
def local_bits(q,p):
 if p==0:return (int(q<0),)
 if p==2:
  v,u=vp(q,2);a=modfrac(u,8)
  return (int(a%4==3),v%2,0,int(a in (3,5)))
 f,i=kodd(Q(q),p,PLACES[p][0]);return (f%2,i%2)
def hil(a,b,p):
 if not p:return int(a<0 and b<0)
 v,x=vp(a,p);w,y=vp(b,p)
 if p==2:
  x,y=modfrac(x,8),modfrac(y,8);return ((x-1)//2*((y-1)//2)+v*(y*y-1)//8+w*(x*x-1)//8)%2
 x,y=modfrac(x,p),modfrac(y,p);return (v*w*((p-1)//2)+w*int(pow(x,(p-1)//2,p)==p-1)+v*int(pow(y,(p-1)//2,p)==p-1))%2
Gs=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]
for case in (2,3):
 coc=make_coc(case);sgns=(-1,1)
 # Both Y mod4 and the Gauss lower coordinate are twisted cocycles mod4.
 for i in range(6):
  k=np.zeros(6,dtype=np.int64);k[i]=STEP[i];g=(1,0,0,1);assert proj(coc(g,k))[0]%4==0
 for g in Gs:assert (proj(coc(g,np.array(eps6(g))))[0]-gauss(g)[1])%4==0
 pairs=set(product(vals,repeat=2))
 for p0 in P:
  patterns=set();thetas=set()
  for G0,K0 in variants(p0,sgns,case%2):
   x=tuple(alphabeta(g,coc(g,k)) for g,k in zip(G0,K0));patterns.add(x)
   if p0==5:
    X=np.stack([coc(g,k) for g,k in zip(G0,K0)]);D=np.vstack([rho(g,32)-np.eye(5,dtype=np.int64) for g in G0]);v,e=solve(D,X.ravel(),32);assert v is not None
    t=int(trow(G0[1])@v%32);assert t%4==0
    thetas.add((t//4-F0(G0[1]))%2)
  if p0==5:assert thetas=={0}
  pairs={q for q in pairs if tuple(zip(local_bits(q[0],p0),local_bits(q[1],p0))) in patterns}
  print('case',case,'place',p0,'patterns',len(patterns),'survivors',len(pairs))
 expected={(a*e,b*f) for a,b in ([(51170,17),(357,42)] if case==2 else [(51170,42),(357,17)]) for e,f in product((-1,1),repeat=2)}
 assert pairs==expected
 for a,b in sorted(pairs):
  bits=[hil(25585,a,p0)^hil(b,1290,p0) for p0 in P];gamma=1
  for p0,t in zip(P,bits):
   if p0 in (3,7,43) and t:gamma*=p0
  assert bits==[hil(-1,gamma,p0) for p0 in P]
  print('ordinary cup correction',case,a,b,gamma,bits)
