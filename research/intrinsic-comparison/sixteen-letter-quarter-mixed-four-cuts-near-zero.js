// Standalone Node verifier: node verified.js native-quarter-certificate/ratio-data.md
function verify(markdown) {
const S=10n**28n, zero=[0n,0n], one=[S,S];
function ff(a,b){if(b<=0n)throw Error("denom");return a>=0n?a/b:-((-a+b-1n)/b)}
function cc(a,b){return -ff(-a,b)}
function Q(a,b=1){a=BigInt(a);b=BigInt(b);return[ff(a*S,b),cc(a*S,b)]}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[1],-a[0]], sub=(a,b)=>add(a,neg(b));
const low=a=>[a[0],a[0]], mn=(a,b)=>a<b?a:b, mx=(a,b)=>a>b?a:b;
function mul(a,b){let w=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
return [ff(w.reduce(mn),S),cc(w.reduce(mx),S)]}
function div(a,b){if(b[0]<=0n)throw Error("divide");let p=[],q=[];for(let x of a)for(let y of b){p.push(ff(x*S,y));q.push(cc(x*S,y))}
return[p.reduce(mn),q.reduce(mx)]}
let nd=0;
function gt(a,b,label){if(a[0]<=b[1])throw Error(label+" "+[a[0],b[1]]);nd++}
function atant(x,k){let u=zero;for(let j=0;j<=k;j++)u=add(u,Q((-1n)**BigInt(j),BigInt(2*j+1)*BigInt(x)**BigInt(2*j+1)));return u}
const piL=sub(mul(Q(16),atant(5,3)),mul(Q(4),atant(239,2)));
const piH=sub(mul(Q(16),atant(5,2)),mul(Q(4),atant(239,3)));
const Clo=Q(199,500), Chi=Q(2,5), C=[Clo[0],Chi[1]], sq=a=>mul(a,a);
gt(mul(mul(Q(2),piL),sq(Chi)),one,"phi(0) upper");
gt(one,mul(mul(Q(2),piH),sq(Clo)),"phi(0) lower");
function expminus(x){
 if(x[0]<0n||x[1]>2n*S)throw Error("exp argument");
 const y=div(x,Q(4));let term=one,u=one;
 for(let j=1;j<=20;j++){term=div(mul(term,y),Q(j));u=j%2?sub(u,term):add(u,term)}
 const rem=div(mul(term,y),Q(21));return sq(sq([u[0]-rem[1],u[1]]));
}
function int0(x){
 if(x[0]<0n||x[1]>Q(6,5)[1])throw Error("integral argument");
 let t=x,u=x,w=sq(x);
 for(let j=1;j<=20;j++){
  t=div(mul(mul(t,w),Q(2*j-1)),Q((2*j)*(2*j+1)));u=j%2?sub(u,t):add(u,t);
 }
 const rem=div(mul(mul(t,w),Q(41)),Q(42*43));return[u[0]-rem[1],u[1]];
}
const fq0=x=>mul(mul(Q(2),C),int0(x)), fa0=x=>sq(fq0(x));
const qM=x=>sub(one,fq0(x));
const phL=x=>mul(Clo,expminus(div(sq(x),Q(2))));
const taulo=Q(77,100),tauhi=Q(193,250),rhohi=Q(319,500),rhoLo=Q(159,250);
const hcap=Q(7,20), sigma0=Q(39,100), Acap=Q(14,25);
const tmax=Q(1,20), amin=Q(61,200), mmax=Q(7,10);
gt(div(sub(rhoLo,tmax),tauhi),Q(3,4),"z argument");
gt(hcap,div(div(qM(Q(3,4)),Q(2)),fq0(one)),"native h for x>=1");
gt(sub(one,fa0(Q(6,5))),sigma0,"sigma(d) for d<=1.2");
gt(sigma0,hcap,"pointwise h offending term vanishes");
gt(Acap,sub(one,fa0(one)),"A base mass ceiling");
gt(Q(1,2),fa0(one),"left strip mass <1/2, so h> .026 on positive mass");
gt(sq(Q(10,7)),Q(2),"sqrt2 upper");
gt(mul(Clo,int0(Q(14,25))),Q(21,100),"conditional T pass floor");
const firstLow=div(sub(sub(Q(1,2),mul(Chi,tmax)),Q(1,4)),Q(3,4));
const residualLow=sub(firstLow,Q(1,2000));
const lam=Q(1,500);
gt(mul(sub(one,lam),residualLow),amin,"constant portion of residual upper q");
gt(mmax,add(mul(sub(one,lam),sub(one,residualLow)),lam),"largest residual upper q");
gt(mmax,mul(sub(one,amin),Acap),"worst R correction on pi(R)");
const tick=String.fromCharCode(96).repeat(3);
const raw=JSON.parse(markdown.split(tick+"json")[1].split(tick)[0]);
if(raw.length!==2580)throw Error("ratio row count");
let K=0n, cap=0n, used=0;
for(let i=0;i<raw.length;i++){
 const [inc,width]=raw[i].map(BigInt);K+=inc;
 // first two blocks have 180 rows, then [.1,1] width .001. The 600
 // closed rows from .4 to 1 have zero-based indices 480 through 1079.
 if(i>=480&&i<=1079){cap=mx(cap,K+width);used++}
}
if(used!==600)throw Error("not all closed rows");
const rcap=Q(137,125), atemplate=Q(557,500);
gt(rcap,Q(cap,10n**8n),"directed native r/q_M from all 600 bins");
const Bcap=mul(rcap,atemplate);
const uPhi=[];
for(let j=5;j<85;j++){
 const u=Q(j+1,100);uPhi.push(div(mul(Clo,expminus(div(sq(u),mul(Q(2),sq(taulo))))),tauhi));
}
let total=zero;
for(let i=40;i<100;i++){
 const y=Q(i,100),Y=Q(i+1,100), r=mul(Bcap,qM(y));let B=zero;
 const RY=mul(rhohi,Y);
 for(let j=5;j<85;j++){
  const u=Q(j+1,100);
  const x=div(add(mul(RY,u),div(sq(RY),Q(2))),sq(taulo));
  const A=sub(expminus(x),r);
  const piece=mul(uPhi[j-5],div([mx(0n,A[0]),mx(0n,A[1])],Q(100)));
  B=add(B,low(piece));
 }
 gt(mul(sigma0,fq0(y)),B,"min(h,sigma) retains the certified lower mass in bin "+i);
 total=add(total,low(mul(mul(Q(4,100),phL(Y)),B)));
}
const reserve=Q(13,1000), floor=Q(21,100);
gt(total,reserve,"first-only Q strict comparator integral");
const gap=sub(sub(mul(mul(amin,floor),reserve),mul(mul(lam,hcap),Acap)),mul(mmax,Q(1,2000)));
gt(gap,Q(9,100000),"central both-second gap");
return {checks:nd, usedRatioRows:used, lowerIntegralScaled:total[0].toString(), scale:S.toString(), lowerGapScaled:gap[0].toString(),
  lowerIntegral:Number(total[0])/Number(S), lowerGap:Number(gap[0])/Number(S)};
}
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module) console.log(verify(require("fs").readFileSync(process.argv[2],"utf8")));
