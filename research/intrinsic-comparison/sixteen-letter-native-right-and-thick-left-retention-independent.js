const result = // Independent directed replay. No floating-point number is used in assertions.
(() => {
const S=10n**220n; // fixed scale chosen to control rounding in Horner at x^2<=25
const F=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b), C=(a,b)=>-F(-a,b);
const q=(a,b=1n)=>[F(BigInt(a)*S,BigInt(b)),C(BigInt(a)*S,BigInt(b))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[1],-a[0]], sub=(a,b)=>add(a,neg(b));
const min=xs=>xs.reduce((a,b)=>a<b?a:b), max=xs=>xs.reduce((a,b)=>a>b?a:b);
const mul=(a,b)=>{const t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[F(min(t),S),C(max(t),S)];};
const div=(a,b)=>{if(b[0]<=0n)throw Error('nonpositive divisor');const lows=[],highs=[];for(const x of a)for(const y of b){lows.push(F(x*S,y));highs.push(C(x*S,y));}return[min(lows),max(highs)];};
const power=(a,n)=>{let r=q(1);for(;n;n>>=1,a=mul(a,a))if(n&1)r=mul(r,a);return r;};
const fact=n=>{let r=1n;for(let i=2n;i<=BigInt(n);i++)r*=i;return r;};
let checks=0;
const lt=(a,b,label)=>{checks++;if(a[1]>=b[0])throw Error(label);};
const out=a=>a.map(x=>Number(x)/Number(S));
function atanInv(d) {
  d=BigInt(d);let z=q(0);
  for(let k=0;k<40;k++) z=add(z,q(k%2?-1:1,BigInt(2*k+1)*d**BigInt(2*k+1)));
  const next=q(1,81n*d**81n);return [z[0],add(z,next)[1]];
}
const pi=sub(mul(q(16),atanInv(5)),mul(q(4),atanInv(239)));
const phiLo=q(39894228040n,10n**11n), phiHi=q(39894228041n,10n**11n);
lt(mul(mul(q(2),pi),power(phiLo,2)),q(1),'phi0 lower');
lt(q(1),mul(mul(q(2),pi),power(phiHi,2)),'phi0 upper');
const phi0=[phiLo[0],phiHi[1]];
function logFromInv(d) {
 d=BigInt(d);let z=q(0);
 for(let i=0;i<48;i++)z=add(z,q(2,BigInt(2*i+1)*d**BigInt(2*i+1)));
 const tail=q(2n*d*d,97n*d**97n*(d*d-1n));return[z[0],add(z,tail)[1]];
}
const rho2=sub(q(1),mul(q(3,8),div(logFromInv(2),logFromInv(3)))), tau2=sub(q(1),rho2);
const rl=q(6368,10000),rh=q(637,1000),tl=q(7708,10000),th=q(7711,10000);
lt(power(rl,2),rho2,'rho lower');lt(rho2,power(rh,2),'rho upper');
lt(power(tl,2),tau2,'tau lower');lt(tau2,power(th,2),'tau upper');
function Tpoint(n) {
  if(n<0n||n>5n*S)throw Error('normal range');
  const x=[n,n],x2=mul(x,x);let z=q(0);
  for(let i=90;i>=0;i--) z=add(q(i%2?-1:1,2n**BigInt(i)*fact(i)*BigInt(2*i+1)),mul(x2,z));
  z=mul(x,z);const next=div(power(x,183),q(2n**91n*fact(91)*183n));
  return sub(q(1,2),mul(phi0,[z[0]-next[1],z[1]]));
}
const T=x=>[Tpoint(x[1])[0],Tpoint(x[0])[1]];
function expLower(x,N) {let u=q(1),a=u;for(let k=1;k<=N;k++){u=div(mul(u,x),q(k));a=add(a,u);}return[a[0],a[0]];}
const phi5upper=div(phi0,expLower(q(25,2),65));lt(phi5upper,q(1487,10n**9n),'phi 5 upper');
const leftPi=mul(q(4,3),div(phi0,mul(q(6),expLower(q(18),72))));lt(leftPi,q(1,10n**8n),'left pi');
const v0=q(41,1000), x0=q(81,50), right=q(93,25);
const colLower=sub(q(1),add(T(div(add(x0,mul(rl,v0)),th)),T(q(5))));
const s=div(mul(q(2),T(v0)),colLower);
const z=div(mul(q(5),rh),tl);
const vsmall=sub(q(1),div(T(add(z,div(v0,tl))),T(z)));
const minTilt=mul(sub(q(22,75),vsmall),div(sub(q(1),s),s));
const den=sub(T(div(x0,tl)),T(div(q(3),th)));
const centerH=div(T(div(right,th)),mul(minTilt,den));
const rightH=add(centerH,mul(q(3),add(mul(q(5),phi5upper),T(q(5)))));
lt(s,q(983414894,10n**9n),'s0 bound');lt(vsmall,q(207707562,10n**9n),'small v bound');
lt(q(14440624n,10n**10n),minTilt,'tilt lower');
lt(rightH,q(27449262,10n**9n),'right H');
lt(add(rightH,q(15444,100000)),q(182,1000),'combined H cap');
const rightMp=mul(q(451,100),mul(q(16,5),mul(T(mul(q(823,1000),right)),T(right))));
const rightMn=div(T(div(right,th)),q(99,100));
lt(rightMp,q(1583,10n**9n),'M positive core');lt(rightMn,q(710,10n**9n),'M negative core');
lt(add(q(125,1000),add(q(1,100),rightMp)),q(182,1000),'combined M cap');
const Bmass=add(mul(q(4,3),T(right)),leftPi);
lt(Bmass,q(1,5000),'retained marginal mass');
const a=q(182,1000),lambda=q(3,2000),neutral=sub(q(1),a);
const active=add(a,mul(lambda,neutral)),hit=mul(q(3),sub(q(1),power(sub(q(1),active),2)));
lt(hit,q(1),'matching capacity');lt(Bmass,mul(lambda,neutral),'residual B budget');
const pmax=div(leftPi,sub(q(1),Bmass));
lt(div(mul(a,pmax),sub(q(1),pmax)),mul(lambda,neutral),'residual small left prefix');
// Stronger 3.42 / delta=.16 annex, maximization split by the actual H y-row.
const R2=q(171,50), hCore2=div(T(div(R2,th)),mul(minTilt,den));
const hR2=add(hCore2,mul(q(3),add(mul(q(5),phi5upper),T(q(5)))));
lt(hR2,q(179550320,10n**9n),'annex uniform right H');
const HleftSmall=mul(q(3),T(div(sub(q(6),mul(q(5),rh)),th)));
lt(HleftSmall,q(42,100000),'annex v<=5 left H');
const zLargeH=div(add(R2,mul(q(5),rl)),th);
lt(q(85,10),zLargeH,'annex H right late standardized bound');
const lateHRight=div(phi0,mul(mul(q(999,1000),q(85,10)),expLower(q(7225,200),120)));
lt(lateHRight,q(1,10n**14n),'annex late H right');
const E_H=div(mul(q(16,100),add(q(1),q(102,1000))),q(999,1000));
lt(E_H,q(17650,100000),'annex late H left');
lt(add(hR2,HleftSmall),q(181,1000),'annex early H union');
lt(add(E_H,lateHRight),q(181,1000),'annex late H union');
const mPos2=mul(q(451,100),mul(q(16,5),mul(T(mul(q(823,1000),R2)),T(R2))));
const mNeg2=div(T(div(R2,th)),q(99,100));
lt(mPos2,q(12,10n**6n),'annex positive M center');
lt(mNeg2,q(12,10n**6n),'annex negative M center');
const E_M=add(mul(mul(q(49,100),q(16,100)),add(q(1),mul(q(84,100),q(94,100)))),q(1,10n**6n));
lt(add(E_M,add(q(1,100),q(12,10n**6n))),q(181,1000),'annex M union');
const B2=add(mul(q(4,3),T(R2)),leftPi), a2=q(181,1000), l2=q(2,1000);
const w2=mul(l2,sub(q(1),a2)), active2=add(a2,w2);
const hit2=mul(q(3),sub(q(1),power(sub(q(1),active2),2)));
lt(B2,q(1,2000),'annex B marginal');
lt(B2,w2,'annex residual B budget');
const p2=div(leftPi,sub(q(1),B2));
lt(div(mul(a2,p2),sub(q(1),p2)),w2,'annex residual small prefix');
lt(hit2,q(1),'annex matching cap');
return {checks,annex:{Hright:out(hR2),HleftSmall:out(HleftSmall),HrightLate:out(lateHRight),Mpos:out(mPos2),Mneg:out(mNeg2),Bmass:out(B2),active:out(active2),hit:out(hit2)},rho2:out(rho2),phi0:out(phi0),s:out(s),vsmall:out(vsmall),minTilt:out(minTilt),H:out(rightH),Mp:out(rightMp),Mn:out(rightMn),Bmass:out(Bmass),active:out(active),hit:out(hit)};
})()
console.log(JSON.stringify(result,null,2));
