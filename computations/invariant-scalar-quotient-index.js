// AP006.4b finite cyclic arithmetic control; dependency-free Node script.
const assert=(x,s)=>{if(!x)throw Error(s)};
function cycle(q){
 return Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>(i===j?2n:0n)-(j===(i+1)%q?1n:0n)));
}
function determinant(M){
 M=M.map(r=>r.slice());let det=1n,d=1n,q=M.length;
 for(let j=0;j<q-1;j++){
  const k=M.findIndex((r,i)=>i>=j&&r[j]!==0n);if(k<0)return 0n;
  if(k!==j){[M[k],M[j]]=[M[j],M[k]];det=-det}
  const a=M[j][j];
  for(let i=j+1;i<q;i++)for(let l=j+1;l<q;l++){
   let x=M[i][l]*a-M[i][j]*M[j][l];assert(x%d===0n,"Bareiss exact division");M[i][l]=x/d;
  }
  for(let i=j+1;i<q;i++)M[i][j]=0n;
  d=a;
 }
 return det*M[q-1][q-1];
}
const orders=[2,3,5,7,11,13,17,19,23,29,31];
const cycles=orders.map(q=>{
 const M=cycle(q),d=determinant(M),minor=determinant(M.slice(0,-1).map(r=>r.slice(1)));
 assert(d===2n**BigInt(q)-1n,"cyclic full determinant");
 assert(minor===1n||minor===-1n,"primitive high minor");
 return [q,d.toString(),minor.toString()];
});
function mod(a,n){return (a%n+n)%n}
let tests=0;
for(const p of [2,3,5])for(let n=1;n<=3;n++){
 const N=p**n, image=new Set(), kernel=[];
 for(let x=0;x<N;x++)for(let y=0;y<N;y++){
  const a=mod(2*x-y,N),b=mod(2*y-x,N);image.add(a*N+b);
  if(a===0&&b===0)kernel.push([x,y]);
 }
 const d=p===3?3:1;
 assert(image.size===N*N/d&&kernel.length===d,"actual mod p^n length");
 if(n>=2)assert(kernel.every(([x,y])=>x%p**(n-1)===0&&y%p**(n-1)===0),"stable kernel transition");
 tests++;
}
console.log({cycles,modularCases:tests,scope:"finite regular blocks only; trace limit and arithmetic stability proved separately"});