'use strict';
function check(ok,msg){if(!ok)throw new Error(msg);}
const ps=[7n,11n,19n,23n],Q=ps.reduce((a,p)=>a*p**4n,1n),M=4n*Q;
const mod=(a,m)=>(a%m+m)%m, i4=(3n*Q+1n)/4n;
check(mod(4n*i4,Q)===1n,'4 unit');
function fibre(L,a,y){
 const out=[];
 for(let h=0n;h<2n;h++)for(let k=0n;k<2n;k++)for(let l=0n;l<2n;l++)for(const s of [-1n,1n]){
  const b=h^L,u=mod((a-2n*h-k)*i4,Q),w=mod((s*y-2n*l-2n+b)*i4,Q);
  const K=4n*u+2n*h+k,C=s*(4n*w+2n*l+2n-b);
  check(K>=0n&&K<M&&C!==0n&&C>=-M&&C<=M,'actual whole representatives');
  check(mod(K,Q)===a&&mod(C,Q)===y,'actual CRT lifts');
  out.push({h,k,l,s,K,C});
 }
 check(new Set(out.map(({K,C})=>K+','+C)).size===16,'distinct points per fibre');
 return out;
}
const stats=[];
for(const L of [0n,1n]){
 for(const a of [0n,1n,Q/2n,Q-1n])for(const y of [0n,1n,Q-1n]){
  const pts=fibre(L,a,y),neg=fibre(L,a,mod(-y,Q));
  check(pts.every(({K,C,h,k,l,s})=>neg.some(z=>z.K===K&&z.C===-C&&z.h===h&&z.k===k&&z.l===l&&z.s===-s)),'sign law');
  if(y!==0n)continue;
  const labels=new Map(),dy=new Map();
  for(const z of pts){
   const key=[z.h,z.k,z.l].join(',');
   labels.set(key,(labels.get(key)||0)+1);
   const v=mod(z.C,4n),w=mod(-z.C,4n);
   const cap=[mod(z.K,4n),v<w?v:w].join(',');
   dy.set(cap,(dy.get(cap)||0)+1);
  }
  check(labels.size===8&&[...labels.values()].every(n=>n===2),'full signed cap fibre capacity');
  const bins=[...dy.values()].sort((a,b)=>a-b);
  check(bins.join(',')==='2,2,2,2,4,4','dyadic-only sign fibres');
  stats.push({L:String(L),a:String(a),wholePhases:labels.size,dyadicBins:bins});
 }
}
function bits(v){return v.toString(2).split('').filter(a=>a==='1').length;}
for(let n=1;n<=6;n++){
 const N=1<<n;
 for(const G of [Array.from({length:N},(_,x)=>x),[0,N-1]]){
  const rank=Math.log2(G.length);
  for(const odd of [0,N-1,Math.floor(N/3)]){
   const projected=new Set(G.map(g=>g&odd));const classes=new Set();
   for(let j=0;j<N;j++)classes.add(Math.min(...[...projected].map(g=>g^j)));
   check(classes.size===N/projected.size,'dyadic half orbit count');
   check(2**(3*n-rank)<=2**(3*n)/projected.size,'universal cap-only capacity');
  }
  for(const H of [3,7,10,31]){
   const B=2**(4*n-rank);
   if(B<H)continue;
   const cnt=Array.from({length:H},(_,j)=>Math.floor(B/H)+(j<B%H?1:0));
   const num=cnt.reduce((s,n)=>s+Math.abs(n*H-B),0);
   check(cnt.reduce((s,n)=>s+n,0)===B&&num===2*(B%H)*(H-B%H),'exact balanced phase weights');
  }
 }
}
console.log(JSON.stringify({Q:String(Q),stats,checkedWordLengths:[1,6]}));
