"use strict";
// CP070 exact finite checks: not a prismatic stack or global cohomology calculation.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m||"failed")};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const vp=(x,p)=>{x=x<0n?-x:x;if(!x)return Infinity;let n=0;while(x%p===0n){x/=p;n++}return n};
 const det=A=>{A=A.map(r=>r.slice());let sign=1n,prev=1n;for(let i=0;i<A.length-1;i++){let p=i;while(p<A.length&&A[p][i]===0n)p++;if(p===A.length)return 0n;if(p!==i){[A[p],A[i]]=[A[i],A[p]];sign=-sign}let pivot=A[i][i];for(let j=i+1;j<A.length;j++){for(let k=i+1;k<A.length;k++){let x=A[j][k]*pivot-A[j][i]*A[i][k];assert(x%prev===0n);A[j][k]=x/prev}A[j][i]=0n}prev=pivot}return sign*A[A.length-1][A.length-1]};
 const disc=f=>{let n=f.length-1,g=f.slice(1).map((a,i)=>a*BigInt(i+1)),N=2*n-1;
 let A=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>{let a=i<n-1?f.slice().reverse():g.slice().reverse(),k=j-(i<n-1?i:i-(n-1));return a[k]??0n}));
 let r=det(A);assert(r%f[n]===0n);return ((n*(n-1)/2)%2?-1n:1n)*r/f[n]};
 const add=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n));
 const sc=(a,c)=>a.map(v=>v*c);
 const mul=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};
 const pow=(a,n)=>{let out=[1n];while(n-- >0)out=mul(out,a);return out};
 const sub=(f,x)=>f.reduce((out,a,i)=>add(out,sc(pow(x,i),a)),[0n]);
 let differentCases=0;
 for(let d=1;d<=3;d++)for(let u=1n;u<50n;u+=2n)for(const c of [1n,3n,11n]){
  const a=2n**BigInt(d)*u;
  if(gcd(a,c)!==1n)continue;
  const f=[-a*a,0n,6n*a*c,-4n*c*(a+c),3n*c*c];
  assert(vp(disc(f),2n)-6*vp(f[4],2n)===8+4*d,"original discriminant");
  // Y=X^2/2^d-1: eliminate X by equating the squares of the even and odd parts.
  const s=[2n**BigInt(d),2n**BigInt(d)];
  const ev=add(add(sc(pow(s,2),3n*c*c),sc(s,6n*a*c)),[-a*a]);
  const Q=add(pow(ev,2),sc(pow(s,3),-16n*c*c*(a+c)**2n));
  assert(vp(disc(Q),2n)-6*vp(Q[4],2n)===16-4*d,"squared-root discriminant");
  const P=d===1?Q.map((x,j)=>x*2n**BigInt(j)).reverse():d===2?sub(f,[2n,2n]):Q;
  const l=vp(P[4],2n);
  assert(P.slice(0,4).every(x=>vp(x,2n)>l)&&vp(P[0],2n)===l+1,"uniformizer polynomial");
  assert(vp(disc(P),2n)-6*l===(d===1?6:4),"root-field different");
  differentCases++;
 }
 let logCases=0;
 for(const p of [2n,3n,5n,7n])for(let e=1;e<=10;e++)for(let n=1;n<=64;n++){
  let a=p**BigInt(e),b=BigInt(n),g=gcd(a,b),s=vp(g,p);
  let u=-b/g,v=a/g;
  assert(a*u+b*v===0n&&gcd(u,v)===1n);
  assert(vp(v,p)+s===e,"kernel projection plus torsion");logCases++;
 }
 const choose=(n,k)=>{if(k<0||k>n)return 0;let x=1;for(let i=1;i<=k;i++)x=x*(n+1-i)/i;return Math.round(x)};
 const mod=(a,m)=>(a%m+m)%m;
 const mm=(g,m)=>Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>{const [a,b,c,d]=g;let x=0;for(let s=0;s<=4-j;s++){let t=i-s;if(t<0||t>j)continue;x+=choose(4-j,s)*choose(j,t)*a**(4-j-s)*c**s*b**(j-t)*d**t}return mod(x,m)}));
 let invariants=[];
 for(let m of [2,4,8]){
  // Equations S(g)^T v=det(g)^(-1) v for twisted-dual invariance.
  let mats=[[-1,0,0,1],[1,2,0,1],[1,0,2,1],[5,0,0,1]].map(g=>({S:mm(g,m),d:mod(g[0]*g[3]-g[1]*g[2],m)}));
  let total=0,primitive=0;
  for(let n=0;n<m**5;n++){let v=Array.from({length:5},(_,i)=>Math.floor(n/m**i)%m);if(mats.every(({S,d})=>v.every((x,j)=>mod(d*S.reduce((a,row,i)=>a+row[j]*v[i],0)-x,m)===0))){total++;if(v.some(x=>x%2))primitive++}}
  assert(total===(m===2?32:128)&&primitive===(m===2?31:m===4?96:0));invariants.push([m,total,primitive]);
 }
 let points=[];
 for(let p of [11,13,23,31]){let inv=Array.from({length:p-1},(_,i)=>i+1).find(x=>215*x%p===1),l=96*inv%p;let sum=0;
  for(let x=0;x<p;x++)for(let y=0;y<p;y++)if(mod(y*y-x*(x-1)*(x-l),p)===0)sum++;
  let N=sum+1;points.push([p,l,p+1-N,N])
 }
 assert(JSON.stringify(points)===JSON.stringify([[11,5,4,8],[13,10,-2,16],[23,12,0,24],[31,14,0,32]]));
 let layers=0;for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let n=1;n<=5;n++)for(const p of [2n,3n,5n]){
  let A=p**BigInt(a),C=p**BigInt(b),q=p**BigInt(n);
  let D=C/gcd(C,q);
  let imageOrder=gcd(A,q)/gcd(gcd(A,q),q*D/C);
  assert(vp(imageOrder,p)===Math.min(a,n)+Math.min(b,n)-Math.min(a+b,n));layers++;
 }
 let allocations=0;
 for(let B of [1,9,50,1000])for(let s of [0,1,7,30,100])for(let r of [2,3,4,5]){
  let total=0;for(let i=0;i<=s;i++){let T=Math.floor(B/(i+1)**2);total+=T;
   let C=BigInt(T)**BigInt(r);assert((BigInt(T)+1n)**BigInt(r)>C);
  }assert(total<=2*B);allocations++;
 }
 return {differentCases,logCases,invariants,points,layers,allocations};
}
console.log(JSON.stringify(run(),null,2));
