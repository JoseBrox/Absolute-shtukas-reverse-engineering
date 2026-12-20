// AP006.5: exact finite Hadamard graph identities; dependency-free Node script.
const assert=(x,s)=>{if(!x)throw Error(s)};
const Id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?1n:0n));
const tr=A=>A[0].map((_,j)=>A.map(a=>a[j]));
const mul=(A,B)=>A.map(a=>B[0].map((_,j)=>a.reduce((s,x,i)=>s+x*B[i][j],0n)));
const add=(A,B)=>A.map((a,i)=>a.map((x,j)=>x+B[i][j]));
const scale=(A,k)=>A.map(a=>a.map(x=>k*x));
const tensor=(A,B)=>A.flatMap(a=>B.map(b=>a.flatMap(x=>b.map(y=>x*y))));
const equal=(A,B)=>A.every((a,i)=>a.every((x,j)=>x===B[i][j]));
function det(M){
 M=M.map(a=>a.slice()); let q=M.length,s=1n,d=1n;
 for(let j=0;j<q-1;j++){
  const k=M.findIndex((a,i)=>i>=j&&a[j]!==0n);if(k<0)return 0n;
  if(k!==j){[M[k],M[j]]=[M[j],M[k]];s=-s}
  const a=M[j][j];
  for(let i=j+1;i<q;i++)for(let l=j+1;l<q;l++){
   const x=M[i][l]*a-M[i][j]*M[j][l];assert(x%d===0n,"Bareiss exact division");M[i][l]=x/d;
  }
  for(let i=j+1;i<q;i++)M[i][j]=0n;
  d=a;
 }
 return s*M[q-1][q-1];
}
const H=[[1n,1n],[1n,-1n]],Left=[[1n,0n],[1n,-1n]],Right=[[1n,-1n],[0n,1n]];
const abs=x=>x<0n?-x:x;
let A=[[1n]], L=[[1n]], R=[[1n]], out=[];
for(let k=0;k<=5;k++){
 const r=2**k, I=Id(r), D=mul(mul(L,A),R);
 assert(equal(mul(tr(A),A),scale(I,BigInt(r))),"literal Hadamard Gram");
 let counts=Array(k+1).fill(0);
 for(let i=0;i<r;i++){
  const j=i.toString(2).split("1").length-1;
  assert(D[i][i]===2n**BigInt(j),"tensor Smith exponent");
  for(let w=0;w<r;w++)if(w!==i)assert(D[i][w]===0n,"tensor Smith diagonal");
  counts[j]++;
 }
 if(k<=4){
  const C=I.map(a=>a.concat(a)).concat(A.map(a=>a.concat(a.map(x=>-x))));
  const q=abs(det(C));
  assert(q===2n**BigInt(r+k*r/2),"exact two-graph covolume/index");
  const T=Array.from({length:2*r},(_,i)=>Array.from({length:2*r},(_,j)=>BigInt(((i*19+j*31+i*j)%7)-3)));
  for(const P of [Id(2*r),add(Id(2*r),mul(tr(T),T))]){
   const Q=mul(mul(tr(C),P),C);
   const lhs=det(Q.slice(0,r).map(a=>a.slice(0,r)))*det(Q.slice(r).map(a=>a.slice(r)));
   assert(lhs>=q*q*det(P),"arbitrary exact non-diagonal scalar covariance Schur bound");

  }
 }
 out.push({k,r,counts,totalExponents:counts.reduce((s,c,j)=>s+c*(j+1),0)});
 A=tensor(A,H);L=tensor(L,Left);R=tensor(R,Right);
}
console.log(out);