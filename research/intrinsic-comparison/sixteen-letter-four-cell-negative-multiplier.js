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



const r=f, tlo=r(770,1000),thi=r(772,1000),rlo=r(636,1000),rhi=r(638,1000), 
  klo=r(823,1000),khi=r(829,1000),dY=r(4,100),five=r(5);
const T=a=>mn(O,F(a));
const den=a=>{const b=ab(a);return phiPt(b[0],b[1]);};
const plus=(...L)=>L.reduce(pl,Z),times=(...L)=>L.reduce(ml,O);
let cert=[];function lt(name,A,B){if(A[1]>=B[0])throw Error(name+JSON.stringify([print(A),print(B)]));cert.push([name,Number(A[1])/Number(S),Number(B[0])/Number(S)]);}
lt('b(.04)<5 using z_eta(.04)<1',T(O),ml(r(98,100),T(dY)));
lt('b(.04) upper',pl(ml(rhi,dY),thi),five);
const Hsmall=ml(r(1,100),pl(O,ml(dv(rhi,ml(tlo,tlo)),pl(r(1,5),r(26,25000)))));
lt('H tail derivative vs literal near zero',Hsmall,ml(r(2),den(dY)));
lt('far z_eta derivative lower',r(998,1000),dv(O,pl(O,dv(r(21,1000),r(49,4)))));
const aprime=dv(mn(dv(O,pl(rlo,ml(tlo,r(998,1000)))),rlo),tlo);
lt('a-prime upper',aprime,r(11,100));
const Aprime=plus(ml(r(11,100),C),times(khi,den(ml(klo,five))),times(r(21,100),den(r(405,100))));
lt('A-prime upper',Aprime,r(45,1000));
lt('c-prime absolute bound',dv(times(r(2,3),r(45,1000)),ml(r(672,1000),r(672,1000))),r(7,100));
const rel=dv(times(r(49,100),r(7,100),r(141,100)),mn(O,ml(r(993,1000),r(49,100))));
lt('relative residual multiplier derivative',rel,r(1,10));
lt('native tail log margin',r(1,10),times(mn(O,ml(khi,khi)),r(35,10)));
const omitted=t=>ml(r(6),T(dv(mn(t,ml(rhi,five)),thi)));
const small=dv(times(r(6),r(1,10n**6n),C),tlo);
lt('uniform bin row relative outside E',pl(omitted(r(9)),small),r(4,10n**6n));
const mB=T(ml(khi,five));
lt('minimum weighted mixed row sigmoid average',r(3,10n**5n),dv(ml(r(2),mB),pl(O,ml(r(2),mB))));
return {cert};

})();
console.log(JSON.stringify(result,null,2));
