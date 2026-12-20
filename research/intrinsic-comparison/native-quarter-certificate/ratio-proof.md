# Tighter native r(Y)/q(Y) intervals from the exact prefix derivative

The actual positive capped Gaussian template g is unchanged. For Y>0 use the normalized native column A_Y(u)=φ_τ(u−ρY)/q(Y), with q(Y)=2Φbar(Y). The actual c(Y)=r(Y)/q(Y) solves I_Y(c)=d(Y)/q(Y), where I_Y(c)=∫ min(A_Y,cg), and the previous exact tail receipt gives .999996≤d/q≤1. This is a true positive-row profile input, not a proof of canonical color feasibility.

For fixed c, A_Y/g is strictly increasing in u, so its unique crossing (clipped at ±5 when needed) parametrizes one native prefix and one template suffix. The exact g suffix primitive uses the tight a and switch from the standalone earlier normalization proof, enclosing both branches and their one uncertain crossing window. Compute an exact crossing enclosure at the Y midpoint to bound I from both sides. A separate crossing enclosure over the entire Y cell follows by comparing the native/template ratios at each proposed u bound with Y allowed anywhere in the cell. Floating roots and c proposals are used solely to select interval tests; their correctness is never assumed.

The key cancellation for the whole-cell transfer: with z the possibly moving clipped switch and P=Pr(−5≤X≤z|Y),
  ∂_Y I_Y(c) = (P/q) h(Y) − (κ/q)[φ((z−ρY)/τ)−φ((−5−ρY)/τ)].
This is differentiating the native normalized prefix at fixed z; the boundary terms cancel with the product suffix at an interior switch, and are zero at fixed endpoints. Since the densities agree on at most one u, differentiation under the min also proves this directly. All terms are evaluated as an interval over the entire allowed Y,z box. Thus midpoint occupancy plus/minus the resulting absolute derivative upper bound times the interval halfwidth encloses all exact occupancies. In contrast with a uniform |log slope| bound, the displayed cancellation materially tightens the row bracket. Accept a lower scalar only if the upper occupancy is below .999996, and an upper scalar only if the lower occupancy exceeds 1; otherwise use prior valid unconditional cutoff .999996 or 4.51 as needed.

Exact output: 2,580 directed consecutive cells spanning [.001,4]; integrated width against q(Y)φ(Y) below .000315733639 (using exact differences of squared Gaussian survivals). The first 1,080 through Y=1 contribute width less than .000308088510. The companion integer data pin [ratio envelopes](ratio-data.md) exports outward rounded bounds. A few high-Y cells use deliberately broad prior fallbacks; their exact small weighting is included. This exact run does not cover Y beyond 4, for which the older bands and plateau remain separate.

```javascript
const S=10n**39n;
const i=(a,b=a)=>[a,b], Z=i(0n), O=i(S), half=i(S/2n);
function fd(a,b){if(b<0n)return fd(-a,-b);return a>=0n?a/b:-((-a+b-1n)/b);}
const cd=(a,b)=>-fd(-a,b);
const f=(a,b=1)=>i(fd(BigInt(a)*S,BigInt(b)),cd(BigInt(a)*S,BigInt(b)));
const pl=(a,b)=>i(a[0]+b[0],a[1]+b[1]);
const ng=a=>i(-a[1],-a[0]);
const mn=(a,b)=>pl(a,ng(b));
const min2=(a,b)=>a<b?a:b,max2=(a,b)=>a>b?a:b;
function ml(a,b){const p=a.flatMap(x=>b.map(y=>x*y));return i(fd(p.reduce(min2),S),cd(p.reduce(max2),S));}
function dv(a,b){if(b[0]<=0n)throw Error('nonpositive denominator');const p=a.flatMap(x=>b.map(y=>[fd(x*S,y),cd(x*S,y)]));return i(p.map(x=>x[0]).reduce(min2),p.map(x=>x[1]).reduce(max2));}
const lo=a=>i(a[0]),hi=a=>i(a[1]), ab=a=>a[0]>=0n?a:a[1]<=0n?ng(a):i(0n,max2(-a[0],a[1]));
const minI=(a,b)=>i(min2(a[0],b[0]),min2(a[1],b[1]));
const clip=a=>i(max2(a[0],0n),min2(a[1],S));
function isq(a){if(a<=1n)return a;let s=1n<<BigInt(1+Math.ceil(a.toString(2).length/2));while(true){let k=(s+a/s)/2n;if(k>=s)return s;s=k;}}
function sqrt(a){let l=isq(a[0]*S),u=isq(a[1]*S);return i(l,u*u===a[1]*S?u:u+1n);}
function lograt(num,den){let t=f(num,den), t2=ml(t,t), term=t, ans=Z;for(let n=0;n<75;n++){ans=pl(ans,dv(term,f(2*n+1)));term=ml(term,t2);}let tail=dv(term,mn(O,t2));return ml(f(2),pl(ans,i(0n,tail[1])));}
const p=mn(O,ml(f(3,8),dv(lograt(1,2),lograt(1,3)))), k=sqrt(dv(p,mn(O,p))), sn=sqrt(ml(f(2),p));
function atanq(d){const x=f(1,d),x2=ml(x,x);let term=x,r=Z;for(let n=0;n<31;n++){const q=dv(term,f(2*n+1));r=n%2?mn(r,q):pl(r,q);term=ml(term,x2);}return pl(r,i(-dv(term,f(63))[1],0n));}
const mach=ml(f(4),mn(ml(f(4),atanq(5)),atanq(239)));
const pi=i(fd(314159n*S,100000n),cd(314160n*S,100000n));
if(!(pi[0]<mach[0]&&mach[1]<pi[1]))throw Error('Machin pi enclosure failed');
const C=dv(O,sqrt(ml(f(2),mach)));
function approx(x,which){
 let X=i(x), X2=ml(X,X), t=which?X:O, a=Z;
 for(let n=0;n<105;n++){
  a=n%2?mn(a,t):pl(a,t);
  t=which?ml(t,ml(X2,f(2*n+1,(2*n+2)*(2*n+3)))):ml(t,ml(X2,f(1,2*n+2)));
 }
 a=pl(a,i(-t[1],0n));
 return which?pl(half,ml(C,a)):ml(C,a);
}
const pCache=new Map(), FCache=new Map();
function pp(x){x=x<0n?-x:x; if(!pCache.has(x))pCache.set(x,approx(x,false));return pCache.get(x);}
function ff(x){if(x===0n)return half;if(x<0n)return mn(O,ff(-x));if(!FCache.has(x))FCache.set(x,approx(x,true));return FCache.get(x);}
function F(a){return i(ff(a[0])[0],ff(a[1])[1]);}
const phiPt=(a,b=a)=>i(pp(b)[0],pp(a)[1]);
const print=a=>a.map(x=>Number(x)/Number(S));



const r=f, u=r(772,1000), l=r(770,1000), rhoHi=r(638,1000), kHi=r(829,1000);
const T=a=>mn(O,F(a)), den=a=>{const b=ab(a);return phiPt(b[0],b[1]);};
const plus=(...L)=>L.reduce(pl,Z), times=(...L)=>L.reduce(ml,O);
const expMinus=a=>dv(den(sqrt(ml(r(2),a))),C);
const cert=[];function lt(name,A,B){if(A[1]>=B[0])throw Error(name+JSON.stringify([print(A),print(B)]));cert.push([name,Number(A[1])/Number(S),Number(B[0])/Number(S)]);}

const rho=sqrt(p),tau=sqrt(mn(O,p)),SZ=S;
function densityAt(x) {
 const z=i(fd(x*x,256n*S),cd(x*x,256n*S));
 if(z[1]>S)throw Error('reduced exp range');
 let l=S,h=S,L=S,H=S;
 for(let j=1;j<=16;j++){l=fd(l*z[0],S*BigInt(j));h=cd(h*z[1],S*BigInt(j));
   if(j%2){L-=h;H-=l}else{L+=l;H+=h}}
 L-=cd(h*z[1],17n*S);
 for(let j=0;j<7;j++){L=fd(L*L,S);H=cd(H*H,S);}
 return i(fd(L*C[0],S),cd(H*C[1],S));
}
const fast=a=>{const b=ab(a);return i(densityAt(b[1])[0],densityAt(b[0])[1]);};

const CELLS=256, lo5=f(-5),hi5=f(5);
const FP=u=>ml(T(ml(k,u)),fast(u));
function simpson(a,b,fa=FP(a),fb=FP(b)){
 const h=mn(b,a), m=ml(half,pl(a,b)), val=ml(dv(h,f(6)),pl(pl(fa,fb),ml(f(4),FP(m))));
 let hp=O;for(let j=0;j<5;j++)hp=ml(hp,h);
 const err=ml(f(1,288),hp);
 return pl(val,i(-err[1],err[1]));
}
const CP=[Z], FU=[FP(lo5)];
for(let j=0;j<10*CELLS;j++){
 const u=f(j-5*CELLS,CELLS),v=f(j+1-5*CELLS,CELLS);FU.push(FP(v));
 CP.push(pl(CP[j],simpson(u,v,FU[j],FU[j+1])));
}
const cpPoint=x=>{
 const j=Number(fd((x+5n*S)*BigInt(CELLS),S));
 if(j===10*CELLS)return CP[j];
 if(j<0||j>10*CELLS)throw Error('primitive range');
 const left=f(j-5*CELLS,CELLS);
 return pl(CP[j],simpson(left,i(x),FU[j],FP(i(x))));
};
const cp=u=>i(cpPoint(u[0])[0],cpPoint(u[1])[1]);
const cap=f(16,5);
const bg=(a,u)=>mn(dv(ml(a,fast(dv(u,tau))),tau),ml(cap,FP(u)));
const qg=a=>{
 let L=-S,H=S;
 if(bg(a,i(L))[1]>=0n||bg(a,i(H))[0]<=0n)throw Error('g switch bracket');
 for(let j=0;j<45;j++){const m=(L+H)/2n,g=bg(a,i(m));if(g[0]>0n)H=m;else if(g[1]<0n)L=m;else break;}
 return i(L,H);
};
function norm(a){
 const z=qg(a), low=lo(z), high=hi(z);
 const P=u=>mn(F(dv(u,tau)),F(dv(lo5,tau)));
 const gL=pl(ml(a,P(low)),ml(cap,mn(CP.at(-1),cp(high))));
 const gH=pl(ml(a,P(high)),ml(cap,mn(CP.at(-1),cp(low))));
 return i(gL[0],gH[1]);
}
let AL=f(1112,1000),AH=f(1114,1000);
for(let j=0;j<26;j++){
 const A=i((AL[0]+AH[1])/2n),q=norm(A);
 if(q[0]>S)AH=A;else if(q[1]<S)AL=A;else break;
}
const aExact=i(AL[0],AH[1]), zExact=i(qg(hi(aExact))[0],qg(lo(aExact))[1]);
if(aExact[1]-aExact[0]>f(1,1000000000)[1]||norm(AL)[1]>=S||norm(AH)[0]<=S)throw Error('a normalization bracket');
text({a:print(aExact),switch:print(zExact),totLo:print(norm(AL)),totHi:print(norm(AH)),aIntegers:aExact.map(String),switchIntegers:zExact.map(String)});

const Qsign=f(999996,1000000), upperC=f(451,100);
const rpP=x=>mn(F(dv(x,tau)),F(dv(lo5,tau)));
const mxI=(A,B)=>i(max2(A[0],B[0]),max2(A[1],B[1]));
const gfun=x=>minI(ml(aExact,dv(fast(dv(x,tau)),tau)),ml(cap,FP(x)));
const Gcache=new Map();
function tailG(x){
 const key=x[0];if(x[0]!==x[1])throw Error('G point');
 if(Gcache.has(key))return Gcache.get(key);
 const zL=i(min2(key,zExact[0])),zH=i(min2(key,zExact[1]));
 const px=cp(x), pZ=cp(zExact);
 const A=pl(ml(aExact,rpP(zL)),ml(cap,mxI(Z,mn(px,hi(pZ)))));
 const B=pl(ml(aExact,rpP(zH)),ml(cap,mxI(Z,mn(px,lo(pZ)))));
 const z=i(max2(0n,S-B[1]),min2(S,S-A[0])); Gcache.set(key,z);return z;
}
function tailDouble(x){
 const z=Math.abs(x)/Math.SQRT2,r=1/(1+.5*z);
 const z0=.5*r*Math.exp(-z*z-1.26551223+r*(1.00002368+r*(.37409196+r*(.09678418+r*(-.18628806+r*(.27886807+r*(-1.13520398+r*(1.48851587+r*(-.82215223+r*.17087277)))))))));
 return x>=0?z0:1-z0;
}
const num=x=>Number(x)/Number(S),sig=Math.sqrt(1-num(p[0])),rhoN=Math.sqrt(num(p[0])),kN=rhoN/sig,p0N=1/Math.sqrt(2*Math.PI),aN=1.11301803553;
const gaN=(x,sd=1)=>p0N/sd*Math.exp(-.5*(x/sd)**2);
const gN=x=>Math.min(aN*gaN(x,sig),3.2*tailDouble(kN*x)*gaN(x));
const Gnf=Array.from({length:10*CELLS+1},(_,j)=>num(tailG(f(j-5*CELLS,CELLS))[0]));
function GN(x){
 const k=Math.max(0,Math.min(10*CELLS-1,Math.floor((x+5)*CELLS))),u=-5+k/CELLS,z=x-u;
 return Gnf[k]-z*(gN(u)+4*gN(u+z/2)+gN(x))/6;
}
function approxRoot(y,c,q){
 let l=-5,h=5;
 for(let j=0;j<28;j++){const u=(l+h)/2;if(gaN(u-rhoN*y,sig)<c*q*gN(u))l=u;else h=u;}
 return (l+h)/2;
}
function approxC(y){
 const q=2*tailDouble(y),mu=rhoN*y,aa=tailDouble((-5-mu)/sig);
 let l=.999996,h=4.51;
 for(let j=0;j<22;j++){
  const c=(l+h)/2,z=approxRoot(y,c,q);
  const F=(aa-tailDouble((z-mu)/sig))/q+c*GN(z);
  if(F<.999998)l=c; else h=c;
 }
 return [(l+h)/2,q];
}
function fromNum(x){
// Proposals are exact decimal grid rationals (scaling performed solely for proposal).
 return f(Math.round(x*1e8),1e8);
}
function rowY(loy,hiy){
 const yy=i(loy[0],hiy[1]), ymid=ml(half,pl(loy,hiy)),y0=i(ymid[0]),dy=hi(mn(hi(yy),y0));
 const q0=ml(f(2),T(y0)), qI=ml(f(2),T(yy)), mu0=ml(rho,y0),muI=ml(rho,yy), st0=dv(mn(lo5,mu0),tau),stI=dv(mn(lo5,muI),tau);
 const F0=F(st0),FI=F(stI),di=fast(stI), hI=dv(fast(yy),T(yy));
 const ynum=num(y0[0]), [guess,qnum]=approxC(ynum);
 function cert(c){
  const z=approxRoot(ynum,num(c[0]),qnum);
  const ca=(mu,q,step)=>{
   let d0=step,L=lo5,H=hi5;
   const ratio=x=>dv(dv(fast(dv(mn(x,mu),tau)),tau),ml(q,gfun(x)));
   for(let j=0;j<32;j++){L=fromNum(Math.max(-5,z-d0));if(L[0]===lo5[0]||ratio(L)[1]<=c[0])break;d0*=2;}
   if(L[0]>lo5[0]&&ratio(L)[1]>c[0])throw Error('cross left');
   d0=step;
   for(let j=0;j<32;j++){H=fromNum(Math.min(5,z+d0));if(H[1]===hi5[1]||ratio(H)[0]>=c[1])break;d0*=2;}
   if(H[1]<hi5[1]&&ratio(H)[0]<c[1])throw Error('cross right');
   // choose exact outward representatives of proposed non-binary fixed-point brackets
   return [lo(L),hi(H)];
  };
  const [L,H]=ca(mu0,q0,0.000002),[Li,Hi]=ca(muI,qI,0.00010);
  const cdf=x=>dv(mxI(Z,mn(F(dv(mn(x,mu0),tau)),F0)),q0);
  const oL=pl(cdf(L),ml(c,tailG(H))),oH=pl(cdf(H),ml(c,tailG(L)));
  const zz=dv(mn(i(Li[0],Hi[1]),muI),tau);
  const prefix=dv(mxI(Z,mn(F(zz),FI)),qI);
  const slope=mn(ml(prefix,hI),dv(ml(k,mn(fast(zz),di)),qI));
  const err=ml(hi(ab(slope)),dy);
  return i(oL[0]-err[1],oH[1]+err[1]);
 }
 let rad=.00005,l=Qsign,r=upperC;
 for(let j=0;j<20;j++){
  const c=fromNum(guess-rad);
  if(c[0]<=Qsign[0])break;
  if(cert(c)[1]<Qsign[0]){l=lo(c);break;}
  rad*=2;
 }
 rad=.00005;
 for(let j=0;j<20;j++){
   const c=fromNum(guess+rad);
   if(c[1]>=upperC[1])break;
   if(cert(c)[0]>S){r=hi(c);break;}
   rad*=2;
 }
 return [l,r,loy,hiy];
}
const blocks=[[1,10,10000],[10,100,1000],[100,1000,1000],[1000,4000,500]]; // endpoints in /1000, mesh reciprocal
let weighted=Z,maxWidth=Z, count=0; const result=[];
for(const [al,ar,q] of blocks){
 let jj0=al*q/1000,jj1=ar*q/1000;
 if(!Number.isInteger(jj0)||!Number.isInteger(jj1))throw Error('mesh divisibility');
 for(let j=jj0;j<jj1;j++){
  const yl=f(j,q),yr=f(j+1,q),[l,r]=rowY(yl,yr);
  maxWidth=mxI(maxWidth,mn(r,l));
  const M=mn(ml(T(yl),T(yl)),ml(T(yr),T(yr)));weighted=pl(weighted,ml(M,mn(r,l)));
  result.push([yl.map(String),yr.map(String),l.map(String),r.map(String)]);
  count++;
 }
 text({through:ar/1000,count,weighted:print(weighted),maxWidth:print(maxWidth)});
}
store('scalarTight',result);
```
