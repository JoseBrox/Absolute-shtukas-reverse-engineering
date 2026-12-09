"use strict";
// A207: exact saturation of the two channels in a common rank-three Kummer
// coefficient. The finite arithmetic checks support, rather than replace,
// the binomial proof in CP-A35.
const mod=(a,m)=>(a%m+m)%m;
function inv(a,m){let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}if(a!==1n)throw Error("nonunit");return mod(x,m)}
function power(a,n,m){let x=1n;a=mod(a,m);for(;n;n>>=1n,a=a*a%m)if(n&1n)x=x*a%m;return x}
function vp(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
function bin(n,j){let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n+1-i)/BigInt(i);return v}
function row(v,j){return Array.from({length:j+1},(_,i)=>bin(j,i)*v[0]**BigInt(j-i)*v[1]**BigInt(i))}
function wedge(a,b,p){let m=Infinity;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)m=Math.min(m,vp(a[i]*b[j]-a[j]*b[i],p));return m}
function formula(a,b,p,j){let a0=Math.min(...a.map(v=>vp(v,p))),a1=Math.min(...b.map(v=>vp(v,p))),e=vp(a[0]*b[1]-a[1]*b[0],p);if(e===Infinity)throw Error("dependent");
 let delta=e-a0-a1;return j*(a0+a1)+(delta?delta+vp(BigInt(j),p):0)}
function thetaUnit(t,p,N){
 const m=p**BigInt(N);let a=1n,b=1n;
 for(let j=1;j*j<N+2;j++){a=mod(a+power(t,BigInt(j*(j+1)),m),m);b=mod(b+2n*power(t,BigInt(j*j),m),m)}
 return mod(power(a,4n,m)*inv(power(b,4n,m),m),m)
}
function nome(y,p,N){
 let m=p**BigInt(N),t=mod(y,m);for(let n=0;n<N+2;n++)t=mod(y*inv(thetaUnit(t,p,N),m),m);
 if(mod(t*thetaUnit(t,p,N)-y,m))throw Error("nome");return t
}
function qcoords(t,p,N){
 let d=vp(t,p);if(!Number.isFinite(d)||N-d<2)throw Error("insufficient nome precision");let u=t/p**BigInt(d);
 if(p===2n){let l=0n,q=2n**BigInt(Math.min(N-d,5));u=mod(u,q);if(u%4n===3n)u=mod(-u,q);
  for(;power(5n,l,q)!==u;l++)if(l>q)throw Error("log5");
  return {d,l,precision:Math.min(N-d,5)-2};
 }
 let q=p*p,lp=(power(u,p-1n,q)-1n)/p;return {d,l:mod(lp*inv(p-1n,p),p),precision:1}
}
function anchors(){
 let out=[];
 for(const p of [2n,3n,5n,7n,17n,43n]){
  let xnum=p===2n||p===3n?96n:p===5n||p===43n?215n:119n;
  let xden=p===5n||p===43n?96n:215n;
  let N=p===2n?14:Number(p)+4,M=p**BigInt(N+(p===2n?4:0)),x=mod(xnum*inv(xden,M),M);
  let x0=power(x,p,M),x1=mod(1n-power(1n-x,p,M),M);
  let y0=p===2n?x0/16n:mod(x0*inv(16n,M),M),y1=p===2n?x1/16n:mod(x1*inv(16n,M),M);
  if(p===2n&&(x0%16n||x1%16n))throw Error("nome division");
  let t0=nome(y0,p,N),t1=nome(y1,p,N),r0=qcoords(t0,p,N),r1=qcoords(t1,p,N);
  let v0=[2n*BigInt(r0.d),2n*r0.l],v1=[2n*BigInt(r1.d),2n*r1.l];
  let e=vp(v0[0]*v1[1]-v0[1]*v1[0],p),a0=Math.min(...v0.map(v=>vp(v,p))),a1=Math.min(...v1.map(v=>vp(v,p)));
  if(p===2n?(e!==3||a0!==2||a1!==1):(e!==0||a0||a1))throw Error("anchor "+p+" "+[e,a0,a1]);
  out.push({p:String(p),d:[r0.d,r1.d],logCoordinates:[String(r0.l),String(r1.l)],logPrecision:[r0.precision,r1.precision],e,a0,a1,k4:[1,2,3,4].reduce((s,j)=>s+formula(v0,v1,p,j),0)})
 }
 return out
}
function run(){
 let count=0;
 for(const p of [2n,3n,5n,7n,11n])for(let a0=0;a0<=3;a0++)for(let a1=0;a1<=3;a1++)for(let d=0;d<=4;d++)for(let u=0n;u<4n;u++){
  if(d>0&&u%p===0n)continue;
  const a=[p**BigInt(a0),0n],b=[u*p**BigInt(a1),p**BigInt(a1+d)];
  for(let j=1;j<=16;j++){if(wedge(row(a,j),row(b,j),p)!==formula(a,b,p,j))throw Error("minor");count++}
 }
 let seed=5n;function draw(){seed=(48271n*seed)%2147483647n;return seed%151n-75n}
 let general=0;
 for(let i=0;i<1200;i++){
  const p=[2n,3n,5n,7n,11n][i%5],a=[draw(),draw()],b=[draw(),draw()];if(a[0]*b[1]===a[1]*b[0])continue;
  let j=1+i%18;if(wedge(row(a,j),row(b,j),p)!==formula(a,b,p,j))throw Error("general minor");general++
 }
 return {normalizedChecks:count,generalChecks:general,anchors:anchors()}
}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run,formula,anchors};
