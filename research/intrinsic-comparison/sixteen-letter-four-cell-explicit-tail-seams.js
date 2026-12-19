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


const r=f, v=r(5), lowrho=r(636,1000), hirho=r(638,1000), lowtau=r(770,1000), hitau=r(772,1000), 
  lowk=r(823,1000), hik=r(829,1000), zerowin=r(4,100), one=O, two=r(2);
const rho=sqrt(p),tau=sqrt(mn(O,p)),k0=dv(rho,tau);
const T=a=>mn(O,F(a));
const den=a=>{const b=ab(a);return phiPt(b[0],b[1]);};
const expNeg=a=>dv(den(sqrt(ml(two,a))),C);
const expPos=a=>dv(O,expNeg(a));
const checks=[];
function lt(label,a,b){if(a[1]>=b[0])throw Error(label+': '+JSON.stringify([print(a),print(b)]));checks.push([label,Number(a[1])/Number(S),Number(b[0])/Number(S)]);}
lt('rho-lower',lowrho,rho);lt('rho-upper',rho,hirho);
lt('tau-lower',lowtau,tau);lt('tau-upper',tau,hitau);
lt('k-lower',lowk,k0);lt('k-upper',k0,hik);
let a0=dv(mn(ml(mn(dv(O,r(141,100)),hirho),v),r(6,1000)),hitau);
lt('a(5) lower',r(45,100),a0);
lt('a/v upper',dv(mn(dv(O,r(1406,1000)),lowrho),lowtau),r(98,1000));
lt('a-prime lower',r(9,100),dv(mn(dv(O,r(141,100)),hirho),hitau));
lt('invert b margin',dv(ml(hitau,r(21,1000)),r(35,10)),ml(r(141,100),r(6,1000)));
const zA=dv(mn(ml(lowrho,v),zerowin),hitau);
lt('A> .672',r(672,1000),mn(F(r(45,100)),T(zA)));
const forcedN=ml(dv(zerowin,lowtau),den(ml(r(81,100),v)));
const infN=mn(ml(r(2,3),F(ml(lowk,v))),ml(r(4,3),forcedN));
lt('N>.66',r(66,100),infN);
lt('c<.993',dv(r(2,3),r(672,1000)),r(993,1000));
lt('forced log derivative /v',dv(pl(dv(two,v),ml(dv(hirho,ml(lowtau,lowtau)),pl(ml(hirho,v),zerowin))),v),r(78,100));
lt('forced window argument /v',r(81,100),dv(zA,v));
lt('c derivative comparison',ml(dv(r(84,100),r(66,100)),den(ml(r(81,100),v))),ml(r(9,100),den(ml(r(98,1000),v))));
lt('qH derivative before b',ml(r(6,5),expNeg(r(1,2))),r(74,100));
lt('qH derivative after b z>=0',ml(r(6,5),expNeg(r(49,8))),r(65,100));
lt('Gaussian hazard factor',r(65,100),ml(lowk,ml(two,C)));
lt('H comparison after b z<0',O,ml(ml(r(3,10),lowk),expPos(ml(mn(O,ml(hik,hik)),r(49,8)))));
lt('small H denominator',r(75,100),ml(two,den(r(3,10))));
lt('mid H denominator',r(14,100),ml(r(3,5),den(O)));
lt('small H shift/v',r(1245,1000),dv(dv(mn(v,r(192,1000)),hitau),v));
lt('mid H shift/v',r(113,100),dv(dv(mn(v,hirho),hitau),v));
lt('small H tail ratio',ml(r(9,10),ml(r(25),expNeg(r(6875,1000)))),r(4,100));
lt('mid H tail ratio',ml(dv(r(104,100),r(113,100)),expNeg(r(346125,100000))),r(3,100));
lt('H lower mean',r(99,100),F(ml(lowk,v)));
lt('M at y=1 lower',r(3,10),ml(two,T(O)));
lt('M at y=1 upper',ml(two,T(O)),r(34,100));
lt('M edge full tail mean',ml(two,T(v)),r(32,100));
const am=dv(pl(ml(hik,v),dv(O,ml(lowk,v))),ml(two,ml(lowtau,r(25))));
lt('positive patch A-/B',am,r(114,1000));
lt('positive patch A+0/B',ml(r(114,1000),expPos(dv(hik,ml(lowtau,v)))),r(142,1000));
lt('g+ envelope',ml(r(4),C),r(16,10));
lt('positive extra coefficient',dv(ml(r(8),ml(hitau,C)),ml(ml(lowk,v),r(936,1000))),r(65,100));
lt('M positive-row negative fraction',dv(r(114,1000),r(1772,1000)),r(65,1000));
const x1=dv(mn(v,ml(r(6),hirho)),hitau), x2=dv(v,hitau);
lt('middle Y outside central',pl(dv(den(x1),x1),dv(den(x2),x2)),r(1,10));
const zM=dv(mn(v,ml(hirho,zerowin)),hitau);
lt('forced mixed tail',dv(ml(two,T(zM)),r(9,10)),r(1,1000));
lt('positive extra column',dv(ml(r(8),T(v)),r(936,1000)),r(1,1000));
lt('both native outer tails',dv(ml(two,den(v)),v),r(6,10**7));

const zAll=dv(mn(v,hirho),hitau);
const bothMoment=ml(two,ml(pl(dv(pl(ml(hirho,hirho),ml(hitau,hitau)),zAll),ml(hitau,pl(v,hirho))),den(zAll)));
lt('same-sign near-zero absolute second moment',bothMoment,r(1,100));
lt('same-sign near-zero capacity coefficient',r(1,100),ml(two,den(O)));
lt('large-Y exponent gap',r(156,1000),dv(mn(O,ml(hik,hik)),two));
lt('large-Y capacity ratio lower at six',O,ml(dv(C,hitau),expPos(ml(r(156,1000),r(36)))));
lt('combined mixed capacity',pl(r(49,100),r(2,1000)),O);
return {count:checks.length,checks};

})();
console.log(JSON.stringify(result,null,2));
