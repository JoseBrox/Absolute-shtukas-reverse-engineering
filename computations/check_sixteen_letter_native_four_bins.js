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

const q=i(f(6744,10000)[0],f(6746,10000)[1]);
if(!(F(lo(q))[1]<f(3,4)[0]&&F(hi(q))[0]>f(3,4)[1]))throw Error('quartile bracket');
const P0=[[22423,10983,5179,1415],[10983,13194,10644,5179],[5179,10644,13194,10983],[1415,5179,10983,22423]];
const M0=[["28324159","32390386","14605977","3686388"],["558614","32344795","31373385","14978388"],["558614","17965545","31569939","7795584"],["558613","7299274","12450699","3539640"]];
const D=480000000n;
const P=P0.map(a=>a.map(x=>3000n*BigInt(x))), M=M0.map(a=>a.map(BigInt));
const sum=a=>a.reduce((r,x)=>r+x,0n);
for(let I=0;I<4;I++) {
 if(sum(P[I])!==D/4n||sum(P.map(z=>z[I]))!==D/4n)throw Error('uniform marg');
 if(sum(M.map(z=>z[I]))!==BigInt(I===0||I===3?1:3)*D/16n)throw Error('mixed column');
 if(3n*(M[I][0]+M[I][1])+M[I][2]+M[I][3]!==2n*(P[I][0]+P[I][1]))throw Error('shared row');
}
for(let I=0;I<4;I++)for(let J=0;J<4;J++)if(M[I][J]*1000n<=D||(P[I][J]-M[I][J])*1000n<=D)throw Error('strict cap');
const H=P.map((a,I)=>a.map((x,J)=>J<2?x-M[I][J]:0n)),Q=P.map((a,I)=>a.map((x,J)=>J>=2?x-M[I][J]:0n));
let min=null,checks=0,strict=0;
for(const A of [H,M,Q]){
 const d=sum(A.flat()),expected=D/(A===M?2n:4n);
 if(d!==expected)throw Error('group mass');
 for(let I=1;I<4;I++)for(let J=1;J<4;J++){
  const rw=sum(A.slice(I).flat()), co=sum(A.map(z=>sum(z.slice(J)))), joint=sum(A.slice(I).map(z=>sum(z.slice(J))));
  const gap=d*joint-rw*co;checks++;
  if(gap<0n)throw Error('PQD');
  if(co>0n&&co<d){strict+=(gap>0n);if(min===null||gap*min[1]<min[0]*d)min=[gap,d];}
 }
}
if(min[0]*1000n<=min[1]*D)throw Error('strict PQD margin');
if(3n*(M[2][2]+M[3][2])<=9n*(M[2][3]+M[3][3]))throw Error('expected nonmonotonic mixed positive-Y row');
const rho=sqrt(p),tau=sqrt(mn(O,p)),std=[null,ng(q),Z,q,null], step=1000;
const CDF=(j,y)=>j===0?Z:j===4?O:F(dv(mn(std[j],ml(rho,y)),tau));
const all=Array.from({length:4},()=>Array.from({length:4},()=>Z));
let left=Array.from({length:5},(_,j)=>CDF(j,f(-6)));
for(let n=-6*step;n<6*step;n++){
 const a=f(n,step),b=f(n+1,step), y=i(a[0],b[1]);
 const right=Array.from({length:5},(_,j)=>CDF(j,b));
 const fy=ml(f(1,step),phiPt(ab(y)[0],ab(y)[1]));
 const L=left.map((v,j)=>i(right[j][0],v[1]));
 for(let i=0;i<4;i++){
   const pr=ml(clip(mn(L[i+1],L[i])),fy);
   for(let j=0;j<4;j++){
    const l=std[j],r=std[j+1];
    if(l&&b[1]<=l[0]||r&&a[0]>=r[1])continue;
    const inside=(!l||a[0]>=l[1])&&(!r||b[1]<=r[0]);
    all[i][j]=pl(all[i][j],inside?pr:[0n,pr[1]]);
   }
 }
 left=right;
}
const tail=dv(pp(f(6)[0]),f(6));let maxGap=0n;
for(let i=0;i<4;i++)for(let j of [0,3])all[i][j]=pl(all[i][j],[0n,tail[1]]);
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 const p0=f(P0[i][j],160000), dif=ab(mn(all[i][j],p0));
 if(dif[1]>=f(1,4000)[0])throw Error('native rectangle gap '+[i,j,print(all[i][j]),print(p0),print(dif)]);
 if(dif[1]>maxGap)maxGap=dif[1];
}
return {checks,strict,minPQD:Number(min[0])/Number(min[1])/Number(D),maxTargetGap:Number(maxGap)/Number(S),enclosures:all.map(r=>r.map(print))};
