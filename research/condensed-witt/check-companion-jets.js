"use strict";
function add(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));}
function mul(a,b){const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;}
function det(M){if(!M.length)return [1n];return M[0].reduce((s,a,j)=>add(s,mul(a,det(M.slice(1).map(r=>r.filter((_,k)=>k!==j)))).map(x=>j%2?-x:x)),[0n]);}
let count=0;
for(const M of [2n,3n,4n,8n,9n,12n,25n])for(let D=1;D<=5;D++)for(let k=-15n;k<=15n;k++){
 const norm=x=>(x%M+M)%M,H=[1n,...Array.from({length:D},(_,i)=>norm(k**2n+BigInt(i+1)*k+BigInt(i*i)))],Q=[1n],n=D+1;
 for(let i=1;i<=D;i++)Q.push(norm(-H.slice(1,i+1).reduce((s,b,j)=>s+b*Q[i-j-1],0n)));
 const P=[n%2?-1n:1n,...Q.slice().reverse()];
 const T=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j===n-1?-P[i]:BigInt(i===j+1)));
 const C=det(T.map((row,i)=>row.map((a,j)=>[BigInt(i===j),-a]))).map(norm);
 if(C[n]!==norm(n%2?-1n:1n)||mul(C,H).slice(0,D+1).map(norm).join()!==[1n,...Array(D).fill(0n)].join())throw Error("companion jet");
 count++;
}
for(let x=0;x<3;x++)if((x*x+1)%3===0)throw Error("unexpected split");
console.log(count+" actual companion determinant and jet checks");
