"use strict";
// Native pole-graded multiplication and paired section evaluators for y²=x³−x, p=5.
// No point lists, known Frobenius evaluations, field extensions, or expected traces are inputs.
const P=5;
const mod=x=>((x%P)+P)%P;
const inv=x=>{for(let y=1;y<P;y++)if(mod(x*y)===1)return y;throw new Error("zero denominator");};
const assert=require("node:assert/strict");
const key=(a,b,c)=>[a,b,c].join(",");
const cache=new Map();
function normal(a,b,c){
  const k=key(a,b,c);if(cache.has(k))return cache.get(k);
  if(a<3)return new Map([[k,1]]);
  const out=new Map(normal(a-3,b+2,c+1));
  for(const [j,z] of normal(a-2,b,c+2))out.set(j,(out.get(j)||0)+z);
  cache.set(k,out);return out;
}
function basis(n){let out=[];for(let a=0;a<=Math.min(2,n);a++)for(let b=0;b<=n-a;b++)out.push([a,b,n-a-b]);return out;}
const gens=[[0,0,1],[1,0,0],[0,1,0]];
function matrix(q,n){
  const input=basis(n), top=basis(n+q), bottom=basis(n+1);
  const it=new Map(top.map((v,i)=>[key(...v),i])),ib=new Map(bottom.map((v,i)=>[key(...v),i+top.length]));
  const M=Array.from({length:top.length+bottom.length},()=>Array(3*input.length).fill(0));
  for(let i=0;i<input.length;i++)for(let j=0;j<3;j++){
    const u=input[i],v=gens[j],c=3*i+j;
    for(const [k,d] of normal(...u.map((a,l)=>a+q*v[l])))M[it.get(k)][c]=mod(d);
    for(const [k,d] of normal(...u.map((a,l)=>a+v[l])))M[ib.get(k)][c]=mod(d);
  }
  return M;
}
function rank(M){
  let r=0;for(let j=0;j<M[0].length&&r<M.length;j++){
    let i=r;while(i<M.length&&!M[i][j])i++;if(i===M.length)continue;
    [M[i],M[r]]=[M[r],M[i]];const s=inv(M[r][j]);
    for(let k=j;k<M[r].length;k++)M[r][k]=mod(M[r][k]*s);
    for(let i=r+1;i<M.length;i++)if(M[i][j]){const u=M[i][j];for(let k=j;k<M[r].length;k++)M[i][k]=mod(M[i][k]-u*M[r][k]);}
    r++;
  }return r;
}
function trim(a){while(a.length&&a.at(-1)===0)a.pop();return a;}
function mul(A,B){if(!A.length||!B.length)return [];const v=Array(A.length+B.length-1).fill(0);for(let i=0;i<A.length;i++)for(let j=0;j<B.length;j++)v[i+j]=mod(v[i+j]+A[i]*B[j]);return trim(v);}
function pow(A,e){let out=[1];while(e){if(e&1)out=mul(out,A);A=mul(A,A);e>>=1;}return out;}
function rem(A,B){A=A.slice();while(A.length>=B.length){const j=A.length-B.length,t=mod(A.at(-1)*inv(B.at(-1)));for(let i=0;i<B.length;i++)A[j+i]=mod(A[j+i]-t*B[i]);trim(A);}return A;}
function gcd(A,B){while(B.length)[A,B]=[B,rem(A,B)];return A.map(x=>mod(x*inv(A.at(-1))));}
const ans={};
for(const q of [5,25]){
 const M=matrix(q,16),r=rank(M),n=M.length;
 const Q=Array(q+1).fill(0);Q[q]=1;Q[1]=4;
 const f=[0,4,0,1],g=pow(f,(q-1)/2);g[0]=mod(g[0]-1);
 const D=gcd(Q,g),E=gcd(Q,mul(f,g)),fromIdeals=D.length+E.length-1;
 assert.equal(n-r,fromIdeals);
 ans[q]={rows:n,cols:M[0].length,rank:r,cokernel:n-r,gcdWithG:D,gcdWithFG:E};
}
console.log(ans);
