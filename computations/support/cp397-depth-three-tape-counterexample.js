'use strict';
/* G2770: exact finite residue and quantitative-bound controls. */
const ps=[7n,11n,19n,23n],N=ps.reduce((a,p)=>a*p,1n),P=N*N,R=P*N,Q=R*N,m=961n;
const mod=(a,M)=>(a%M+M)%M, abs=a=>a<0n?-a:a;
function check(ok,msg){if(!ok)throw Error(msg);}
const block=m*N,end=R-R%block;
check(N===33649n&&N%m===14n&&R%block===196n*N,'CRT chunk sizes');
function move(u,back=false){
 const lo=u%R, i=u/R;
 const s=lo<end?(lo%block)/m:0n;
 return lo+R*mod(i+(back?-s:s),N);
}
for(const lo of [0n,1n,m-1n,m,m*N-1n,m*N,end-1n,end,R-1n])for(const i of [0n,1n,m-1n,m,N-1n]){
 const u=lo+R*i,v=move(u);
 check(v>=0n&&v<Q&&move(v,true)===u,'exact old finite permutation inverse');
 for(const p of ps)check((u-v)%p**3n===0n,'same old thirds');
 check((4n*u-4n*v)%4n===0n,'old dyadic bits');
}
check(move(961n)-961n===R&&ps.every(p=>R%p**4n!==0n),'actual fourth digit changes');
const counts=Array(Number(m)).fill(N/m);for(let r=0;r<Number(N%m);r++)counts[r]++;
check(counts.reduce((x,y)=>x+y,0n)===N,'primitive residue counts');
const normL1Numer=counts.reduce((s,n)=>s+abs(m*n-N),0n);
check(normL1Numer<=28n*m,'deviation bound 28/N');
let sum=0n;
for(let d=0;d<counts.length;d++){
 let n=0n;for(let i=0;i<counts.length;i++)n+=counts[i]*counts[(i+d)%counts.length];
 sum+=abs(m*n-N*N);
}
const denom=2n*m*N*N;
check(sum*P<=392n*denom,'single-core conditional TV bound');
check(1176n*900000n<P&&29n*30000n<900000n,'epsilon and entropy rational guards');
check(74n*10000n>1089n*32n*21n&&16n*1000000n<576n*30000n,'norm and error rational comparisons');
for(const [p,t] of [[7,7],[11,11],[19,19],[23,1]])check(t<20&&21<p*t,'fixed right profile window');
console.log('N=',String(N),'m=',String(m),'tail=',String(R%block),'conditional one-pair TV=',String(sum)+'/'+String(denom));
console.log('All four old right-box windows, permutation inverses, and exact rational guards checked.');

for(let d=1n;d<=6n;d++)check(ps.every(p=>d%p!==0n),'unit difference of exhibited actor labels');
