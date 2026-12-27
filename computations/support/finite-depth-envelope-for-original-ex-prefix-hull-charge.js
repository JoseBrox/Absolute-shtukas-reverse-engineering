#!/usr/bin/env node
// Exact original EX coarse signed-flag matrix and address controls.
const result = (() => {
"use strict";
const A=(ok,msg="assert")=>{if(!ok)throw Error(msg)};
function det(input){
 const a=input.map(r=>r.slice()),n=a.length;
 if(n===0)return 1n;
 let prior=1n,sgn=1n;
 for(let k=0;k<n-1;k++){
  if(a[k][k]===0n){
   const b=a.findIndex((r,i)=>i>k&&r[k]!==0n);
   if(b<0)return 0n;[a[k],a[b]]=[a[b],a[k]];sgn=-sgn;
  }
  const pivot=a[k][k];
  for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const x=a[i][j]*pivot-a[i][k]*a[k][j];A(x%prior===0n,"Bareiss exact");a[i][j]=x/prior;
  }
  for(let i=k+1;i<n;i++)a[i][k]=0n;
  prior=pivot;
 }
 return sgn*a[n-1][n-1];
}
function raw(q){
 const M=Array.from({length:2*q+1},()=>Array(4*q+2).fill(0n));
 for(let d=0;d<q;d++){
  M[2*d][4*d]=1n;M[2*d][4*d+1]=-1n;
  M[2*d+1][4*d]=1n;M[2*d+1][4*d+2]=-1n;M[2*d+1][4*d+3]=-1n;
  M[2*q][4*d]=1n;
 }
 M[2*q][4*q]=1n;M[2*q][4*q+1]=1n;
 return M;
}
const coarse=[];
for(const m of [9,27,81]){
 const q=m+1,M=raw(q),J=Array.from({length:q},(_,j)=>[4*j+1,4*j+2]).flat().concat(4*q+1);
 const unit=det(M.map(r=>J.map(i=>r[i])));
 const G=M.map(x=>M.map(y=>x.reduce((s,t,i)=>s+t*y[i],0n)));
 const GD=det(G);
 A(unit===1n);A(GD===5n**BigInt(q-1)*BigInt(10+2*q),"fixed signed Gram");
 for(let j=0;j<q;j++){
  A(G[2*j][2*j]===2n&&G[2*j][2*j+1]===1n&&G[2*j+1][2*j+1]===3n);
  A(G[2*j][2*q]===1n&&G[2*j+1][2*q]===1n);
  A(G[2*j].every((v,k)=>k===2*j||k===2*j+1||k===2*q||v===0n));
 }
 A(G[2*q][2*q]===BigInt(q+2));
 coarse.push({m,q,rows:M.length,columns:M[0].length,unit_minor:Number(unit),det_gram:String(GD)});
}
const mesh=[9,27,81,243,729,2187,6561,19683,59049].map(BigInt);
let placements=0,constantCases=0,beyondCoarse=0;
for(const n of mesh)for(const m of mesh.filter(x=>x<=n)){
 A(n%m===0n,"literal cofinal subdivision");
 const U= (1n<<18n)*27n*n, D=U/(16n*n), omega=n*D, a0=-3n*U/2n,b0=3n*U/2n;
 for(const theta of [-U/(1n<<16n),0n,U/(1n<<16n)]){
  const u0=a0-theta,aOmega=a0+omega-theta;
  const rightInner=b0+5n*omega/9n+theta,rightOmega=b0+omega+theta;
  for(let j=0n;j<=m;j++){
   const s=j*omega/m,i=j*(n/m),a=a0+s-theta,b=b0+s+theta;
   A(a===u0+i*D&&u0<=a&&a<=aOmega);A(aOmega<b,"whole earlier zero admissible");
   constantCases++;
  }
  for(const i of [0n,1n,n/3n,4n*n/9n,5n*n/9n,2n*n/3n,n-1n]){
   const v=a0+(i+1n)*D-theta;
   A(u0<=v&&v<=aOmega&&aOmega<rightInner&&rightInner<rightOmega,"same B_R inside true anchor");
   placements++;if(m<n)beyondCoarse++;
  }
 }
}
return {coarse_compilers:coarse,actual_right_anchor_address_checks:placements,actual_constant_coarse_addresses:constantCases,strict_early_coarse_cases:beyondCoarse,scope:"Exact original scalar matrix, cofinal address, and normalization control only; no native valuation evaluated."};
})();
console.log(JSON.stringify(result, null, 2));
