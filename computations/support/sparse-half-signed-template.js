"use strict";
const assert=(x,s)=>{if(!x)throw Error(s);};
function choose(n,k){let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n+1-i)/BigInt(i);return r;}
let leaves=0,conflicts=0,signCases=0;
for(let c=1;c<=4;c++){
 const list=[];
 for(let mask=0;mask<2**(2*c-1);mask++){
  const bits=Array.from({length:2*c},(_,j)=>(mask>>j)&1), S=[[],[]], queries=[];
  let previous=0;
  for(let l=0;l<c;l++){
   const tri=[3*l,3*l+1,3*l+2],s0=tri[previous],s1=tri.filter(t=>t!==s0)[bits[2*l]];
   S[0].push(s0);S[1].push(s1);queries.push([0,s0,2*c+l],[1,s1,2*c+l]);previous=bits[2*l+1];
  }
  assert(bits[2*c-1]===0&&new Set(S.flat()).size===2*c,"distinct selected physical vertices");
  list.push({S,bits,queries});
 }
 assert(new Set(list.map(x=>JSON.stringify(x.S))).size===list.length,"distinct profiles");
 for(let j=0;j<list.length;j++)for(let k=0;k<j;k++){
  const a=list[j],b=list[k],i=a.bits.findIndex((x,l)=>x!==b.bits[l]);
  assert(i>=0&&JSON.stringify(a.queries[i])===JSON.stringify(b.queries[i]),"first conflicting physical query");
  conflicts++;
 }
 leaves+=list.length;
}
for(let c=2;c<=40;c++){
 const A=choose(4*c,c),L=choose(2*c,c)**2n,R=choose(3*c,c)*choose(2*c,c),C=choose(4*c,2*c),
  paths=2n**BigInt(2*c-1),B=C/(4n*paths);
 assert(A*R===L*C&&B>=1n&&8n*B*paths>=C&&4n*B*paths<=C,"exact rate and activation range");
}
for(const p of [0,1])for(const u of [0,1])for(const v of [0,1]){
 let s=0;
 for(const a of [0,1])s+=(-1)**(a*u+(a^p)*v+p*v);
 assert(s===2*(+(u===v)),"actual phase and J normalization");signCases++;
}
console.log(JSON.stringify({leaves,conflicts,signCases,exactRateChecks:39}));
