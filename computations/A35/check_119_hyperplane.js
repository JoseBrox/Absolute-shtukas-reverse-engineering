"use strict";
// A35: compact-support connecting pairing with the strict order-eight 119 class.
// Inputs: A146 radical image, A185/A189/A197 norm and marked local frame formulas.
const {solveMod,verify}=require("../check_joint_finite_cohomology.js");
const mod=(a,m)=>(a%m+m)%m;
function inv(a,m){let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}if(a!==1n)throw Error("nonunit");return mod(x,m)}
function pow(a,n,m){if(n<0n)return pow(inv(a,m),-n,m);let b=1n;a=mod(a,m);for(;n;n>>=1n,a=a*a%m)if(n&1n)b=b*a%m;return b}
function bin(n,j){if(j<0||j>n)return 0n;let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n+1-i)/BigInt(i);return v}
function sym(g,m){let [a,b,c,d]=g.map(BigInt);return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>{let x=0n;for(let s=0;s<=4-j;s++){let t=i-s;if(t<0||t>j)continue;x+=bin(4-j,s)*bin(j,t)*a**BigInt(4-j-s)*c**BigInt(s)*b**BigInt(j-t)*d**BigInt(t)}return mod(x,m)}))}
function mv(A,x,m){return A.map(row=>mod(row.reduce((s,v,j)=>s+v*x[j],0n),m))}
function split(n,p){let v=0n;if(!n)throw Error("zero");while(n%p===0n){n/=p;v++}return [v,n]}
function residue(n,d,p){let [a,x]=split(n,p),[b,y]=split(d,p);return [a-b,mod(x*inv(y,p),p)]}
function primitive(p){for(let g=2n;g<p;g++){let s=new Set();for(let i=0n;i<p-1n;i++)s.add(pow(g,i,p));if(BigInt(s.size)===p-1n)return g}throw Error("primitive")}
function dlog(x,g,p){for(let i=0n,y=1n;i<p-1n;i++,y=y*g%p)if(y===x)return i;throw Error("log")}
function root(p,d,r,N){let m=p;r=mod(r,m);if((r*r-d)%m)throw Error("bad root");for(let j=1;j<N;j++){let v=null;for(let u=0n;u<p;u++){let z=r+u*m;if((z*z-d)%(m*p)===0n){v=z;break}}if(v===null)throw Error("hensel");r=v;m*=p}return r}
function root2(d,N){let roots=[1n],m=2n;for(let j=1;j<N;j++){m*=2n;roots=roots.flatMap(x=>[x,x+m/2n]).filter(x=>(x*x-d)%m===0n)}let z=roots.find(x=>x%4n===1n);if(z===undefined)throw Error("root2");return z}
function log5(x,N){let m=2n**BigInt(N+2);x=mod(x,m);for(let i=0n,y=1n;i<2n**BigInt(N);i++,y=y*5n%m)if(y===x)return i;throw Error("log5")}
function dyad(x,N){let [v,u]=split(x,2n),s=mod(u,4n)===1n?0n:1n;return [s,v,log5(s?-u:u,N)]}
function t2(N){const m=2n**BigInt(N);let hit=[];for(let t=2n;t<m;t+=4n){let a=1n,b=1n;for(let j=1;j*j<N+2;j++){a=mod(a+pow(t,BigInt(j*(j+1)),m),m);b=mod(b+2n*pow(t,BigInt(j*j),m),m)}if(mod(t*pow(a,4n,m)*inv(pow(b,4n,m),m)-6n*inv(215n,m),m)===0n)hit.push(t)}if(hit.length!==1)throw Error("nome");return hit[0]}
const places={3:[96n,3440n,[0,1,1,0]],5:[215n,1536n,[0,1,1,-1]],7:[119n,3440n,[1,0,0,1]],17:[119n,3440n,[1,0,0,1]],43:[215n,1536n,[0,1,1,-1]]};
const d=-119n;
function beta(k,rad){let c=k(rad)&1n;return [k(d)+2n*k(64715n),8n*c,8n*c+4n*k(1290n),0n,2n*k(540n)]}
function data(p){
 if(p===2){let t=t2(10),h=log5(t/2n,7),r=root2(d,20),rad=2n*(71n+r);
  if(split(rad,2n)[0]+6n>=20n)throw Error("dyadic root precision");
  let gens=[[-1n,0n,0n],[5n,1n,0n],[1n,2n,0n],[1n,0n,1n]],B=[0,1,1,0],S=sym(B,16n),A=[],z=[];
  const act=([g,a,b],M)=>sym([g,2n*(a+h*b),0n,1n],M).map(row=>row.map(x=>mod(g*x,M)));
  const coc=([g,a,b])=>{let k=x=>{let [s,v,j]=dyad(x,4);return mod(s*(g-1n)/2n+v*a+j*b,16n)};return mv(S,beta(k,rad),16n)};
  for(const g of gens){A.push(act(g,256n));z.push(coc(g))}
  return {B,A,z,gens,act,coc,tag:{t:String(t),h:String(h),rad:dyad(rad,1).map(String)}}
 }
 let P=BigInt(p),[tn,td,B]=places[p],g=primitive(P),[vt,ut]=residue(tn,td,P);if(vt!==1n)throw Error("cusp");
 function k(x,j){let [v,u]=residue(x,1n,P);return j?v:dlog(mod(u*pow(ut,-v,P),P),g,P)}
 let rad;
 if(p===7||p===17){let r=root(P,1290n,mod(-24n,P),9);rad=71n-2n*r}
 else{let k0=k(d,0);if(k0%2n||k(d,1)!==0n)throw Error("square norm");let r=root(P,d,pow(g,k0/2n,P),9);rad=2n*(71n+r)}
 if(split(rad,P)[0]>=8n)throw Error("Hensel precision");
 let A=[sym([P,0n,0n,1n],256n).map(row=>row.map(x=>mod(P*x,256n))),sym([1n,2n,0n,1n],256n)], S=sym(B,16n);
 return {B,A,z:[0,1].map(j=>mv(S,beta(x=>mod(k(x,j),16n),rad),16n)),k,tag:{g:String(g),rad: [k(rad,0).toString(),k(rad,1).toString()]}}
}
function bits(v){return v.map(Number).join("")}
function back(B,v){let [a,b,c,d]=B;return mv(sym([d,-b,-c,a],2n),v,2n)}
function local(p){
 const x=data(p),A=x.A.flatMap(M=>M.map((row,i)=>row.map((v,j)=>v-BigInt(i===j)))),b=x.z.flat().map(v=>16n*v);
 const s=solveMod(A,b,2n,7);if(!s.ok||!verify(A,b,2n,7,s))throw Error("strict at "+p);
 let q=[];for(let i=0;i<x.A.length;i++){let v=mv(A.slice(5*i,5*i+5),s.solution,256n),a=v.map((w,j)=>{let d=mod(b[5*i+j]-w,256n);if(d%128n)throw Error("defect");return d/128n});q.push(back(x.B,a))}
 if(p===2&&q[2].some(v=>v))throw Error("not quadratic");
 let tests=0;
 if(p===2){
  // Independent cocycle check on the whole indicated mod-32 affine group,
  // using its four generating elements. This tests the cochain modulo 16.
  for(let g=1n;g<32n;g+=2n)for(let a=0n;a<16n;a++)for(let b=0n;b<16n;b++){
   if(mod(a,2n)!==mod((g*g-1n)/8n,2n))continue;
   const v=[g,a,b],cv=x.coc(v);
   for(const u of x.gens){const w=[mod(g*u[0],32n),mod(a+g*u[1],16n),mod(b+g*u[2],16n)];
    const zz=mv(x.act(v,16n),x.coc(u),16n),actual=x.coc(w);
    if(actual.some((a,i)=>a!==mod(cv[i]+zz[i],16n)))throw Error("dyadic cocycle");tests++}
  }
 }else{
  let F=x.A[0],I=x.A[1],v=x.z[0],w=x.z[1],wP=Array(5).fill(0n);
  for(let k=0;k<p;k++){wP=wP.map((a,i)=>mod(a+w[i],16n));w=mv(I,w,16n);v=mv(I,v,16n)}
  const y=mv(F,x.z[1],16n);
  if(y.some((a,i)=>mod(x.z[0][i]+a-wP[i]-v[i],16n)!==0n))throw Error("tame relator");
  tests++;
 }
 return {...x,q,w:s.solution.map(Number),tests}
}
function hilbert2(a,b){let [A,x]=split(a,2n),[B,y]=split(b,2n);return Number(mod(((x-1n)/2n)*((y-1n)/2n)+A*((y*y-1n)/8n)+B*((x*x-1n)/8n),2n))}
const tors=[[25585n,1n],[-1n,1n],[1290n,25585n],[1n,-1n],[1n,1290n]], norms=[[1n,-1190n],[-34n,1n],[1n,-714n],[-510n,1n]];
function finitePair(loc,c){let p=loc.p,q=loc.q;if(p===2){let a=0;for(let j=0;j<2;j++){let i=1+2*j,rad=(-1n)**q[0][i]*2n**q[1][i]*5n**q[3][i];a^=hilbert2(c[j],rad)}return a}
 let s=0n;for(let j=0;j<2;j++){let i=1+2*j,F=loc.k(c[j],0),I=loc.k(c[j],1);s+=F*q[1][i]+I*q[0][i]+BigInt(p%4===3)*I*q[1][i]}return Number(mod(s,2n))}
function run(){
 let loc=[2,3,5,7,17,43].map(p=>({...local(p),p}));let sum=c=>loc.reduce((s,x)=>s^finitePair(x,c),0);
 // Integral torsion rows annihilate the compact-support connecting pairing.
 // The two real signs are determined by these two exact zero evaluations.
 let real=[sum(tors[1]),sum(tors[3])],pair=c=>sum(c)^(c[0]<0n?real[0]:0)^(c[1]<0n?real[1]:0);
 if(tors.some(c=>pair(c)))throw Error("torsion calibration fails");
 let N=norms.map(pair);if(N.join("")!=="0100")throw Error("hyperplane");
 return {locals:loc.map(x=>({p:x.p,tag:x.tag,w:x.w,q:x.q.map(bits),normPair:norms.map(c=>finitePair(x,c)),tests:x.tests})),real,norm:N,torsion:tors.map(pair)};
}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run,data,local,finitePair};
