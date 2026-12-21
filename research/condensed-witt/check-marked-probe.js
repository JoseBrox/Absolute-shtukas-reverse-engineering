"use strict";
function add(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));}
function mul(a,b){const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;}
function det(M){if(!M.length)return [1n];return M[0].reduce((s,a,j)=>add(s,mul(a,det(M.slice(1).map(r=>r.filter((_,k)=>k!==j)))).map(x=>j%2?-x:x)),[0n]);}
let count=0;
for(const mod of [0n,2n,4n,8n,9n,25n])for(const q of [-7n,-1n,1n,3n,5n,7n])if(!mod||(()=>{let a=q,b=mod;while(b)[a,b]=[b,a%b];return a===1n||a===-1n;})())
 for(let n=1;n<=5;n++){
  const norm=x=>mod?(x%mod+mod)%mod:x;const L=2*n;
  let F=[1n];
  for(let j=0;j<n;j++){let x=q**BigInt(j);F=mul(F,Array.from({length:L+1},(_,i)=>norm(x**BigInt(i)))).slice(0,L+1).map(norm);}
  let Q=[1n];
  for(let i=1;i<=L;i++){let c=0n;for(let j=1;j<=i;j++)c-=F[j]*Q[i-j];Q.push(norm(c));}
  if(Q.slice(n+1).some(x=>x))throw Error("reciprocal tail");
  const P=Q.slice(0,n+1).reverse(),x=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j===n-1?-P[i]:BigInt(i===j+1)));
  const got=det(x.map((row,i)=>row.map((c,j)=>[-c,BigInt(i===j)]))).map(norm);
  let target=[1n];for(let i=0;i<n;i++)target=mul(target,[-(q**BigInt(i)),1n]).map(norm);
  if(got.join()!==target.join())throw Error("characteristic polynomial");
  count++;
 }
console.log(count+" truncated probe and companion polynomial checks");
