"use strict";
// Native 4[O] pole-graded triple on y²=x³−x, p=5; no imported evaluations or counts.
const assert=require("node:assert/strict"), P=5;
const mod=x=>((x%P)+P)%P;
const inv=x=>{for(let y=1;y<P;y++)if(mod(x*y)===1)return y;throw new Error("zero denominator");};
const key=(a,b,c,d)=>[a,b,c,d].join(",");
const cache=new Map();
function normal(a,b,c,d) {
  const k=key(a,b,c,d);if(cache.has(k))return cache.get(k);
  let out;
  if(b>=2){
    out=new Map(normal(a+1,b-2,c+1,d));
    for(const [j,z] of normal(a+1,b-2,c,d+1))out.set(j,mod((out.get(j)||0)-z));
  } else if(a>=2)out=normal(a-2,b,c+1,d+1);
  else return new Map([[k,1]]);
  cache.set(k,out);return out;
}
function basis(n){let out=[];for(let a=0;a<=1;a++)for(let b=0;b<=1;b++)for(let c=0;c<=n-a-b;c++)out.push([a,b,c,n-a-b-c]);return out;}
const gens=[[0,0,0,1],[1,0,0,0],[0,1,0,0],[0,0,1,0]];
function matrix(qs,n){
 const input=basis(n), m=4*input.length, ix=[];let N=0;
 for(const q of qs){const rows=basis(n+q);ix.push(new Map(rows.map((v,i)=>[key(...v),N+i])));N+=rows.length;}
 const M=Array.from({length:N},()=>new Uint8Array(m));
 for(let i=0;i<input.length;i++)for(let j=0;j<4;j++)for(let k=0;k<qs.length;k++){
  for(const [row,z] of normal(...input[i].map((x,l)=>x+qs[k]*gens[j][l])))M[ix[k].get(row)][4*i+j]=z;
 }
 return M;
}
function rank(M){
 let r=0;for(let j=0;j<M[0].length&&r<M.length;j++){
  let i=r;while(i<M.length&&!M[i][j])i++;if(i===M.length)continue;
  [M[i],M[r]]=[M[r],M[i]];const z=inv(M[r][j]);
  for(let k=j;k<M[r].length;k++)M[r][k]=mod(M[r][k]*z);
  for(let i=r+1;i<M.length;i++){const u=M[i][j];if(u)for(let k=j;k<M[r].length;k++)M[i][k]=mod(M[i][k]-u*M[r][k]);}
  r++;
 }return r;
}
function trim(a){while(a.length&&a.at(-1)===0)a.pop();return a;}
function mul(A,B){if(!A.length||!B.length)return [];const v=Array(A.length+B.length-1).fill(0);for(let i=0;i<A.length;i++)for(let j=0;j<B.length;j++)v[i+j]=mod(v[i+j]+A[i]*B[j]);return trim(v);}
function pow(A,e){let out=[1];while(e){if(e&1)out=mul(out,A);A=mul(A,A);e>>=1;}return out;}
function rem(A,B){A=A.slice();while(A.length>=B.length){const j=A.length-B.length,t=mod(A.at(-1)*inv(B.at(-1)));for(let i=0;i<B.length;i++)A[j+i]=mod(A[j+i]-t*B[i]);trim(A);}return A;}
function gcd(A,B){while(B.length)[A,B]=[B,rem(A,B)];return A.map(x=>mod(x*inv(A.at(-1))));}
const degFixed={};
for(const q of [5,25]){
 const Q=Array(q+1).fill(0);Q[q]=1;Q[1]=4;
 const f=[0,4,0,1],g=pow(f,(q-1)/2);g[0]=mod(g[0]-1);
 const D=gcd(Q,g),E=gcd(Q,mul(f,g));
 degFixed[q]=D.length+E.length-1;
}
const rational=degFixed[5],quadraticWeight=degFixed[25]-rational;
const inputs=[[[1,5,25],12,7*rational+quadraticWeight],[[5,25,125],56,5*(7*rational+quadraticWeight)],[[1,5],12,rational],[[1,25],12,degFixed[25]],[[5,25],12,5*rational]];
const out=inputs.map(([qs,n,length])=>{
 const M=matrix(qs,n),r=rank(M);
 assert.equal(M.length-r,length);
 return {qs,n,rows:M.length,columns:M[0].length,rank:r,cokernel:M.length-r,kernel:M[0].length-r};
});
console.log({degFixed,out});
