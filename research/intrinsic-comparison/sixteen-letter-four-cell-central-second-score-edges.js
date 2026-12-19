const result=(()=>{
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



const r=f, T=x=>mn(O,F(x)), den=x=>{const z=ab(x);return phiPt(z[0],z[1]);};
const a=r(4999,1000),v=r(5),v05=r(505,100),v1=r(51,10),
  klo=r(823,1000),khi=r(829,1000),rlo=r(636,1000),rhi=r(638,1000),
  tlo=r(770,1000),thi=r(772,1000),delta=r(1,10n**14n);
const plus=(...L)=>L.reduce(pl,Z), times=(...L)=>L.reduce(ml,O);
let cert=[];function lt(name,A,B){if(A[1]>=B[0])throw Error(name+JSON.stringify([print(A),print(B)]));cert.push([name,Number(A[1])/Number(S),Number(B[0])/Number(S)]);}
const J=times(r(1,1000),T(ml(klo,a)),den(a)), Ilo=times(r(5,100),T(ml(khi,v05)),den(v05));
lt('extra B integral below high seam ratio',dv(J,Ilo),r(1,10));
lt('mixed lower at minus one',ml(r(4,3),T(O)),r(22,100));
lt('negative extreme mixed quota',r(32,100),r(98,300));
const b=ml(r(5),rhi), t=r(50), tt=ml(tlo,tlo);
lt('large Y worst exponent including log prefactor',plus(r(43,2),ng(ml(t,t)),dv(ml(pl(t,b),pl(t,b)),ml(r(2),tt))),r(-90));
lt('large Y decreasing derivative',pl(ng(ml(r(2),t)),dv(pl(t,b),tt)),Z);
lt('large Y derivative decreasing',dv(O,tt),r(2));
lt('H far-negative normal cutoff',r(34),dv(mn(ml(rlo,t),v),thi));
const Hupper5=times(r(8,1000),den(v1),dv(den(dv(pl(r(6,100),ml(rhi,v1)),tlo)),thi));
lt('H global upper at seam from positive rectangle',r(1,10n**14n),Hupper5);
const Hphi =dv(den(dv(pl(delta,b),tlo)),thi);
const joint=ml(den(v),Hphi);
lt('native capacity of near-zero minority uniform stripe',ml(r(320),delta),joint);
const Hnear=dv(times(r(5,2),den(dv(pl(v1,delta),tlo))),times(r(2),C,thi));
const HupperA=times(r(4),T(ml(klo,a)),T(a));
lt('near-zero H high-patch fraction versus all rows above a',HupperA,Hnear);
lt('central positive row quota before Y edges',r(4,10n**11n),times(r(2),den(v),T(ml(khi,v))));
lt('edge Y normal tail cutoff uniform in central X',r(60),dv(mn(t,b),thi));
lt('central weighted native near zero strip',times(r(3),C,r(2),delta,dv(C,tlo)),r(2,10n**14n));

const yp=r(6), yn=r(18), bp=times(rlo,a), bn=rlo;
const logCap=(t,b,lp)=>plus(lp,r(25,2),ng(ml(t,t)),dv(ml(mn(t,b),mn(t,b)),ml(r(2),tt)));
const deriv=(t,b)=>pl(ng(ml(r(2),t)),dv(mn(t,b),tt));
lt('y+6 capacity exponent',logCap(yp,bp,r(9)),r(-7));
lt('y+6 capacity derivative',deriv(yp,bp),Z);
lt('y-18 capacity exponent',logCap(yn,bn,Z),r(-50));
lt('y-18 capacity derivative',deriv(yn,bn),Z);
lt('H far negative cutoff at 18',r(8),dv(mn(ml(rlo,yn),v),thi));
if(!(8n**32n>10n**13n*3n**32n))throw Error('e^-32');
const tr=dv(den(yp),yp);
lt('positive mixed prescribed row quota above 6',times(r(1000),tr,tr),r(2,10n**15n));
lt('negative extreme row quota conditional cutoff',r(19),dv(mn(yn,b),thi));
lt('positive extreme removes little full native row capacity',T(dv(mn(yp,b),thi)),r(1,1000));
lt('H global upper at seam sharpened',r(3,10n**13n),Hupper5);

const mixedLowPositive=times(dv(r(4,100),tlo),den(ml(klo,v)));
lt('low X negative mixed fraction at least .99',mixedLowPositive,times(r(1,100),r(66,100)));
const upperSeamGap=times(r(258,1000),r(1772,1000),Ilo);
const stripY=ml(r(4,10),delta), stripXUpper=times(r(1,1000),r(2),T(ml(klo,a)),den(a));
lt('mixed near-zero high X seam despite both variations',pl(stripY,stripXUpper),upperSeamGap);
const lowerSeamGap=times(r(49,100),r(66,100),den(v),r(5,26));
const stripXLower=times(r(1,1000),r(2,3),den(a));
lt('mixed near-zero low X seam despite both variations',pl(stripY,stripXLower),lowerSeamGap);
return {cert};

})();
console.log(JSON.stringify(result,null,2));
