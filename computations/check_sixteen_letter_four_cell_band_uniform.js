const S=10n**33n;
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
const C=dv(O,sqrt(ml(f(2),pi)));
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
const step=1000, N=6*step,h=1/step;
const zz=Array.from({length:N+1},(_,j)=>f(j,step));
const hv=i(0n,f(1,1000)[1]), gamma=mn(O,F(hv)), gh=phiPt(hv[0],hv[1]);
const fw=zz.map(z=>F(pl(ml(k,z),hv))), fq=zz.map(z=>clip(mn(ml(f(2),F(z)),O))), phi=zz.map(z=>pp(z[0]));
const box=(Q,j)=>i(Q[j][0],Q[j+1][1]);
const mass=Array.from({length:N},(_,j)=>ml(f(1,step),i(phi[j+1][0],phi[j][1])));
const tail=i(0n,dv(phi[N],f(6))[1]);
let T=tail,H0=tail,H1=tail, Td=tail,H0d=tail,H1d=tail;
const phik=zz.map(z=>{const a=pl(ml(k,z),hv);return phiPt(a[0],a[1]);});
for(let j=0;j<N;j++){
 const w=mn(O,box(fw,j)), q=box(fq,j), m=mass[j];
 T=pl(T,ml(w,m));H0=pl(H0,ml(ml(w,q),m));H1=pl(H1,ml(minI(w,q),m));
 const d=ml(i(phik[j+1][0],phik[j][1]),m);
 Td=pl(Td,d);H0d=pl(H0d,ml(d,q));
 if(w[1]<q[0])H1d=pl(H1d,d);else if(!(w[0]>q[1]))H1d=pl(H1d,i(0n,d[1]));
}
const lambda=dv(mn(dv(pl(T,dv(gamma,f(4))),f(3)),H0),mn(H1,H0));
const lambdad=dv(pl(ng(dv(pl(Td,dv(gh,f(4))),f(3))),pl(H0d,ml(lambda,mn(H1d,H0d)))),mn(H1,H0));
const hazardRatio=dv(ng(lambdad),mn(O,lambda));
if(!(lambda[0]>0n&&lambda[1]<S&&lambdad[1]<0n&&hazardRatio[1]<f(7,10)[0]))throw Error('derivative test failed');
return {lambda:print(lambda),lambdaPrime:print(lambdad),ratio:print(hazardRatio)};
