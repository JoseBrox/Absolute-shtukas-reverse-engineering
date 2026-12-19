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



const r=f, u=r(772,1000), l=r(770,1000), rhoHi=r(638,1000), kHi=r(829,1000);
const T=a=>mn(O,F(a)), den=a=>{const b=ab(a);return phiPt(b[0],b[1]);};
const plus=(...L)=>L.reduce(pl,Z), times=(...L)=>L.reduce(ml,O);
const expMinus=a=>dv(den(sqrt(ml(r(2),a))),C);
const cert=[];function lt(name,A,B){if(A[1]>=B[0])throw Error(name+JSON.stringify([print(A),print(B)]));cert.push([name,Number(A[1])/Number(S),Number(B[0])/Number(S)]);}
const x=r(5,2),five=r(5), k15=r(3);
lt('Y>=3 center-cell lower ratio',O,times(dv(C,u),dv(O,expMinus(r(1404,1000)))));
const t1=dv(mn(x,ml(rhoHi,k15)),u),t2=dv(mn(five,ml(rhoHi,k15)),u);
lt('central mass on intermediate Y',r(77,100),mn(O,pl(T(t1),T(t2))));
lt('q_M(y) for abs(y)>=1',ml(r(2),T(O)),r(34,100));
lt('central mass loss on .03<=abs(y)<=1',pl(T(dv(mn(x,rhoHi),u)),T(dv(mn(five,rhoHi),u))),r(9,1000));
lt('H or Q near-zero slope',r(48,100),ml(r(2),den(O)));
const A=dv(mn(x,r(2,100)),u), Cc=pl(x,r(1,4)), B=ml(kHi,Cc);
const Es=mn(ml(A,A),dv(pl(ml(Cc,Cc),ml(B,B)),r(2)));
const pref=dv(ml(r(40),pl(B,dv(O,B))),ml(A,A));
lt('Mills loss/suffix bound at 2.5',ml(pref,expMinus(Es)),r(21,100));
lt('exponent derivative slope',pl(O,ml(kHi,kHi)),dv(r(2),ml(u,u)));
lt('exponent derivative at 2.5',times(pl(O,ml(kHi,kHi)),Cc),dv(ml(r(2),mn(x,r(2,100))),ml(u,u)));
const dt=dv(den(dv(mn(r(19,4),r(2,100)),u)),l);
lt('rightmost quadratic loss / linear suffix',times(r(5,4),dt,dt),times(r(2),den(five),T(ml(kHi,five))));
const phi1=den(O), tail1=T(O);
const d=plus(mn(C,phi1),tail1);
const ratio=dv(C,d);
const a=mn(half,times(ratio,mn(F(O),half)));
lt('test Lipschitz bound: c in [1,2]',O,ratio);lt('c below 2',ratio,r(2));
lt('absolute native covariance test factor',r(68,1000),a);
const b=times(sqrt(p),a);
lt('L2 displacement D′ from literal D',r(43,1000),b);
lt('overlap covariance deficit against unchanged edge reading',r(46,100000),dv(ml(b,b),r(4)));
const E7 = times(r(2),plus(times(r(7),den(r(7))),dv(den(r(7)),r(7))));
lt('normal 7-clip L2 cost',sqrt(E7),r(12,10**6));
lt('integrated worst tail clip cost',times(r(4),sqrt(E7)),r(6,10**5));
lt('number of ambient overlap discrepancy units after clipping',r(4*7*7*2,10**6),mn(r(46,100000),r(6,100000)));
return {cert,ratio:print(ratio),a:print(a),b:print(b)};

})();
console.log(JSON.stringify(result,null,2));
