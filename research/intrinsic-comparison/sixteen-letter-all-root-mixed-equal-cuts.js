// Directed Gaussian CDF enclosures and exact odd-binomial controls. Run with Node.js.
const continuum=(()=>{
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

const h=1000, xmax=5*h, last=29, stride=h/20;
const hf=(x)=>clip(mn(ml(r(2),F(f(x,h))),O));
const vals=Array.from({length:xmax+last*stride+1},(_,x)=>hf(x));
const mass=vals.slice(1).map((v,j)=>clip(mn(v,vals[j])));
function bound(d){
 const offset=d*stride;
 let pv=Z, rv=Z;
 for(let j=0;j<xmax;j++){
  const m=mass[offset+j];
  const a=i(vals[j][0],vals[j+1][1]);
  pv=pl(pv,ml(a,m));rv=pl(rv,ml(ml(a,a),m));
 }
 const tail=mn(O,vals[xmax+offset]);
 return [pl(pv,i(0n,tail[1])),pl(rv,i(0n,tail[1]))];
}
const all=Array.from({length:last+1},(_,d)=>bound(d));
let min=null,out=[];
for(let d=0;d<last;d++){
 const k=dv(all[d][1],all[d][0]), goal=times(half,plus(O,all[d+1][0]));
 const gap=mn(goal,k);
 lt('mixed diagonal cell '+d,k,goal);
 if(min===null||gap[0]<min[0])min=gap;
 out.push([d,print(k),print(goal),print(gap)]);
}
const lastK=dv(all[last][1],all[last][0]);
lt('all d>=29/20 by monotone conditional ratio',lastK,half);
lt('compact reserve',r(66,10000),min);
lt('end conditional ratio',lastK,r(4974,10000));
lt('end marginal lower bound',r(46,1000),all[last][0]);
return {minimum:print(min),last:print(lastK),endMarginal:print(all[last][0]),out};


})();
const finite=(()=>{

const checked=[],bad=[];
for(let N=1;N<=251;N+=2){
 const S=1n<<BigInt(N-1), arr=[], F=[];let c=1n, C=0n;
 for(let j=0;j<=N;j++){
  if(j>N/2){arr.push(c);C+=c;F.push(C);}
  if(j<N)c=c*BigInt(N-j)/BigInt(j+1);
 }
 if(C!==S)throw Error('wrong count');
 let countbad=0, first=0;
 for(let m=1;m<arr.length;m++){
  let P=0n,R=0n;
  for(let j=0;j+m<arr.length;j++){let w=arr[j+m]*F[j];P+=w;R+=w*F[j];}
  if(2n*R*S>P*S*S+P*P){countbad++;if(!first)first=m;}
 }
 const zeroTieSmall=24n*arr.reduce((z,x)=>z+x*x,0n)<=2n*S*S;
 (countbad?bad:checked).push([N,countbad,first,zeroTieSmall]);
}
return {failed:bad, earliestPassing:checked.slice(0,8),last:checked.at(-1),firstTieSufficient:checked.find(r=>r[3])};


})();
console.log(JSON.stringify({continuum,finite},null,2));
