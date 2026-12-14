// CP094 finite arithmetic controls, no syntomic or equivariant-derived computation.
"use strict";
const assert=require("node:assert/strict"); const counts={expansion:0,diagonal:0,orbit:0,sector:0,returnBound:0,artin:0};
const pow=(p,e)=>BigInt(p)**BigInt(e);
function tensor(a,b,M){return a.flatMap(x=>b.map(y=>x*y%M))}
function tp(a,n,M){let out=[1n];while(n--)out=tensor(out,a,M);return out}
for(const p of [2,3,5])for(let L=1;L<=5;L++)for(let b=1;b<=L;b++)for(let n=1;n<=5;n++){
 const M=pow(p,L),P=[1n,3n,2n,7n],E=[2n,1n,4n,3n].map(x=>x*pow(p,b)%M);
 const direct=tp(P.map((x,i)=>(x+E[i])%M),n,M),sum=direct.map(()=>0n);
 for(let mask=0;mask<2**n;mask++){let j=0;for(let i=0;i<n;i++)j+=(mask>>i)&1;if(b*j>=L)continue;
 let t=[1n];for(let i=0;i<n;i++)t=tensor(t,((mask>>i)&1)?E:P,M);
 t.forEach((v,i)=>sum[i]=(sum[i]+v)%M);}
 assert.deepEqual(sum,direct);counts.expansion++;
}
const weights=[[0],[0,1],[0,0,2],[0,1,3],[0,2,2,4],[1,2],[2,3,4]];
function wp(a,n){let out=[0];while(n--)out=out.flatMap(x=>a.map(y=>x+y));return out.sort((x,y)=>x-y)}
for(const a of weights)for(const b of weights)for(let n=1;n<=3;n++)for(let L=1;L<=9;L++)for(let c=0;c<L;c++){
 const A=wp(a,n),B=wp(b,n).map(x=>x+c).filter(x=>x<L);
 if(!B.length)continue;
 let h=1;
 for(let t=1;t<=L;t++){const u=A.filter(x=>x<t).length,v=B.filter(x=>x<t).length;if(v)h=Math.max(h,u?Math.ceil(v/u):Infinity);}
 const match=k=>{const s=A.flatMap(x=>Array(k).fill(x)).sort((x,y)=>x-y);return B.every((v,i)=>i<s.length&&s[i]<=v)};
 if(Number.isFinite(h)){assert(match(h));if(h>1)assert(!match(h-1));}else assert(A[0]>B[0]);
 counts.diagonal++;
}
for(const p of [2,3,5])for(let a=1;a<=2;a++)for(let q=1;q<=2;q++){
 const N=p**a,shift=N/p,sites=q*N;
 function rec(start,S){if(S.length){const moved=S.map(x=>Math.floor(x/N)*N+(x%N+shift)%N);assert(moved.some(x=>!S.includes(x)));counts.orbit++;}
 if(S.length<p-1)for(let j=start;j<sites;j++)rec(j+1,[...S,j]);}
 rec(0,[]);
}
for(let n=2;n<=6;n++)for(let N2=1;N2<n;N2++){const c=5n**BigInt(n),L2=5n**BigInt(N2);
 for(let a=0n;a<11n;a++)for(let d=0n;d<9n;d++)for(let j=1;j<=4;j++){
 const b=(a+d*L2)%c, q=Array.from({length:j},(_,i)=>b**BigInt(i)*a**BigInt(j-1-i)).reduce((x,y)=>x+y,0n);
 assert.equal((b**BigInt(j)-a**BigInt(j)-(b-a)*q)%c,0n);counts.sector++;
 }}
for(let n=3;n<=12;n++){const M=pow(5,n);for(const v of [1n,2n,5n])for(let i=1;i<=n;i++){const g=pow(5,i); if(g*v>M)continue;const D=v*(2n*M-1n),q0=D+(BigInt(n)-2n*v<0n?BigInt(n)-2n*v:0n);
 const root=M*D+(M*(BigInt(n)-2n*v)+v*g<0n?M*(BigInt(n)-2n*v)+v*g:0n);
 const expected=D+(BigInt(n)-2n*v+1n<0n?BigInt(n)-2n*v+1n:0n);
 assert.equal((root+M-1n)/M,expected); assert(q0>=2n*BigInt(n)+1n);counts.returnBound++;
}}
for(const row of [[4,8,3,0,0,1,0],[12,8,3,0,2,3,0]]){assert.equal(row.reduce((x,y)=>x+y,0)%16, row[0]===4?0:12);counts.artin++;}
for(let S=0;S<4;S++){assert.equal((32-8*S)%32%16,S%2?8:0);assert.equal(((32-8*(S+3))%32+32)%32%16,S%2?0:8);counts.artin++;}
console.log(JSON.stringify(counts,null,2));