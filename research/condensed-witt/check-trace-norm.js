"use strict";
function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;}
function det(a){if(!a.length)return 1n;return a[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(a.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);}
function subsets(n,k,lo=0){if(!k)return [[]];const out=[];for(let j=lo;j<=n-k;j++)for(const tail of subsets(n,k-1,j+1))out.push([j,...tail]);return out;}
function val(p,x){if(!x)return Infinity;let j=0;while(x%p===0n){j++;x/=p;}return j;}
let norms=0,smith=0;
for(const q of [-7n,-3n,-1n,1n,3n,5n,9n,17n])for(let n=1;n<=5;n++){
 const roots=Array.from({length:n},(_,j)=>q**BigInt(j));
 let f=[1n];for(const x of roots)f=mul(f,[-x,1n]);
 function coeff(k){const a=Array(Math.max(n,k+1)).fill(0n);a[k]=1n;for(let j=a.length-1;j>=n;j--)for(let i=0;i<n;i++)a[j-n+i]-=a[j]*f[i];return a.slice(0,n);}
 const x=Array.from({length:n},(_,j)=>coeff(j+1));
 const tr=x.reduce((s,col,j)=>s+col[j],0n),sum=roots.reduce((a,b)=>a+b,0n);
 if(tr!==sum)throw Error("trace");
 const xp=Array.from({length:n},(_,j)=>coeff(j+2));
 for(let t=0n;t<=BigInt(2*n);t++){
  const H=y=>1n+2n*y-3n*y*y;
  const A=x.map((col,j)=>col.map((a,i)=>BigInt(i===j)+2n*t*a-3n*t*t*xp[j][i]));
  if(det(A)!==roots.reduce((a,b)=>a*H(b*t),1n)||H(tr*t)!==H(sum*t))throw Error("norm or dilation");
  norms++;
 }
 const E=roots.map(z=>Array.from({length:n},(_,j)=>z**BigInt(j)));
 for(const p of [2n,3n,5n]){
  if(q%p===0n)continue;
  const D=[0];for(let j=1;j<n;j++)D.push(D.at(-1)+val(p,q**BigInt(j)-1n));
  for(let k=1;k<=n;k++){
   let min=Infinity;const inds=subsets(n,k);
   for(const I of inds)for(const J of inds)min=Math.min(min,val(p,det(I.map(i=>J.map(j=>E[i][j])))));
   if(min!==D.slice(0,k).reduce((a,b)=>a+b,0))throw Error("evaluation minors");
   smith++;
  }
 }
}
console.log(norms+" exact norm/trace samples and "+smith+" evaluation determinantal divisors");
