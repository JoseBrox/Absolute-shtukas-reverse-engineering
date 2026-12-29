"use strict";
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
function det(A){
 const n=A.length;if(!n)return 1n;const M=A.map(r=>r.map(BigInt));
 let sg=1n,old=1n;
 for(let j=0;j<n-1;j++){
  const p=M.findIndex((r,i)=>i>=j&&r[j]!==0n);if(p<0)return 0n;
  if(p!==j){[M[p],M[j]]=[M[j],M[p]];sg=-sg;}
  const a=M[j][j];
  for(let i=j+1;i<n;i++)for(let k=j+1;k<n;k++){
   const u=a*M[i][k]-M[i][j]*M[j][k];if(u%old)throw Error("nonexact elimination");
   M[i][k]=u/old;
  }
  for(let i=j+1;i<n;i++)M[i][j]=0n;
  old=a;
 }
 return sg*M[n-1][n-1];
}
function rank(A){
 const M=A.map(r=>r.map(BigInt));
 let k=0;
 for(let j=0;M.length&&j<M[0].length&&k<M.length;j++){
  const p=M.findIndex((r,i)=>i>=k&&r[j]!==0n);if(p<0)continue;
  [M[p],M[k]]=[M[k],M[p]];
  for(let i=k+1;i<M.length;i++)if(M[i][j]){
   const u=M[i][j],a=M[k][j];
   for(let z=j;z<M[0].length;z++)M[i][z]=a*M[i][z]-u*M[k][z];
  }
  k++;
 }
 return k;
}
const E=[[3,1,0],[1,3,0],[0,0,4]], d=13, arr=Array.from({length:d},(_,i)=>i);
const G=arr.map(i=>arr.map(j=>{
 if(i<3&&j<3)return 4*E[i][j];
 if(i>=3&&i<12&&j>=3&&j<12)
  return E[Math.floor((i-3)/3)][Math.floor((j-3)/3)]*E[(i-3)%3][(j-3)%3];
 if(i===12&&j===12)return 16;
 return 0;
})); // 16 times the original block covariance.
const active=(r,s)=>r>=s, cells=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++){
 const I=arr.filter(i=>i<3?active(i,a):i<12&&active(Math.floor((i-3)/3),a)&&active((i-3)%3,b));
 const C=arr.filter(i=>!I.includes(i)), cols=[];
 const P=(j,cs)=>C.map(i=>cs.map(k=>1+2*Number(i===k)));
 for(const j of arr)if(rank(P(j,cols.concat(j)))>cols.length)cols.push(j);
 eq(cols.length,C.length);
 let exp2=0;
 const gcd=(x,y)=>y===0n?(x<0n?-x:x):gcd(y,x%y);
 const comb=(n,k,from=0)=>k===0?[[]]:Array.from({length:Math.max(0,n-from-k+1)},(_,i)=>from+i).flatMap(i=>comb(n,k-1,i+1).map(z=>[i,...z]));
 for(let k=1;k<=cols.length;k++){
  const S=P(0,cols.slice(0,k));
  const idx=comb(C.length,k).reduce((a,r)=>a===1n?a:gcd(a,det(r.map(i=>S[i]))),0n);
  eq(String(idx),String(2n**BigInt(k-1)));
  exp2=k-1;
 }
 const v=det(P(0,cols)),g=det(C.map(i=>C.map(j=>G[i][j]))),n=BigInt(C.length);
 if(g<=0n||v===0n||v*v*16n**n>g*30n**(2n*n))throw Error("determinant bound");
 cells.push({active:I.length,kept:C.length,det:String(v),exp2});
}
eq(cells.length,9);eq(Math.max(...cells.map(x=>x.active)),12);eq(Math.min(...cells.map(x=>x.active)),2);
const w=[1,2,1], wt=i=>w[Math.floor(i/3)]*w[i%3];
eq(cells.reduce((s,x,i)=>s+x.kept*wt(i),0),112);
eq(cells.reduce((s,x,i)=>s+x.exp2*wt(i),0),96);
console.log(JSON.stringify({cells,rankMean:7,logIndexMean:"6 ln 2",allThirteenColumns:true}));
