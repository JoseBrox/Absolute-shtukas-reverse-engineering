# Execute with the exact author certificate Markdown and tight ratio data Markdown:
# python weighted-D-compact-suffix-replay.py compact.md ratio-data.md
import sys
from pathlib import Path
src=Path(sys.argv[1]).read_text().split('```python',1)[1].split('\n```\n',1)[0]
sys.argv=[sys.argv[1],sys.argv[2]]
exec(compile(src,sys.argv[0],'exec'),globals())
assert len(ts)==111 and len(CE)==260 and len(YY)==2801
def newdiag(Y, us, hh, CE, ts):
 n=len(Y)-1
 px=weight(Y[:-1],Y[1:])
 hiY=FQ(ar([Y[-1]])); sTlo=np.maximum(0.,D(1-hiY[1][0]))
 stiny=FQ(ar([Y[0]]))[1][0];tinyS=U(np.sqrt(stiny))
 ls,ds,b0,s1,li,hi=dsetup(CE,Y)
 need=np.arange(n)[None,:]
 lev={u:i for i,u in enumerate(us)}
 gl=need<hi[:,None];hl=need<li[:,None]
 wlow=px[0][None,:];whi=px[1][None,:]
 hbL,hbH,gbL,gbH=hh
 out=[]; full=0; struct=0; extra=0;fail=[]
 for a,b in zip(ts[:-1],ts[1:]):
  u0,u1=lev[a],lev[b]
  hh1=hbH[:,u1][None,:]; gg0=gbL[:,u1][None,:]; gg1=gbH[:,u0][None,:]
  vTail=tI(pdiv(sub(mul(rho,z64(np.array([6.]))),ar([b])),tau))[1][0]
  vTail=U(vTail/qY(z64(np.array([6.])))[0][0])
  th=pml((2.,2.),tI(pdiv(sub(ar([a]),mul(rho,ar([Y[0]]))),tau)))[1][0]
  ptiny=min(stiny,U(th*tinyS))
  tail_lower=np.minimum(b0,max(D(.019),D(1-vTail)))
  flop=np.where(gl,np.minimum(0.,D(b0[:,None]-gg1)),np.minimum(gg0,b0[:,None]))
  suff=np.minimum(np.minimum.accumulate(flop[:,::-1],axis=1)[:,::-1],tail_lower[:,None])
  pos=sumL(np.maximum(0.,suff)*wlow)
  neg=sumH(np.maximum(0.,-suff)*whi)
  tiny=np.minimum(U(stiny*U(1-b0)),U(ptiny+U(stiny*np.maximum(0.,-suff[:,0]))))
  dz=D(D(D(pos-neg)-tiny)+D(sTlo*tail_lower))
  sta=np.all(np.where(~hl,hh1<=s1[:,None],True),axis=1)&(vTail<=s1)
  ok=(dz>=0)|sta
  full+=np.sum(ok);struct+=np.sum(sta);extra+=np.sum((dz>=0)&~sta)
  if not np.all(ok):
   dsbad=[float(ls[j]) for j in np.where(~ok)[0]]
   fail.append([float(a),float(b),len(dsbad),min(dsbad),max(dsbad)])
  out.append([float(a),float(b),np.sum(ok),np.min(dz)])
 print('upward-law full',full,'struct',struct,'extra',extra,'fails',sum(x[2] for x in fail),flush=True)
 print('fail head/end',fail[:10],fail[-10:],flush=True)
 print('range weights',min(x[3] for x in out),max(x[3] for x in out),flush=True)
 return out,fail

wout,wfail=newdiag(YY,us,hh,CE,ts)
from fractions import Fraction as QQ
assert len(wfail)==3 and sum(row[2] for row in wfail)==19
assert all(QQ(str(a))>=-QQ(1,2) and QQ(str(b))<=0 and QQ(str(dl))>=4 and QQ(str(dr))<5
           for a,b,n,dl,dr in wfail)
print('All 19 conservative fallbacks lie in the analytic [−.5,0] × [4,∞) bridge',flush=True)
