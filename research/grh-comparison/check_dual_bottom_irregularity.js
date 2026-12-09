"use strict";
// CP-058 finite Kummer tests and exact order/count models. No global Selmer or comparison-functor computations.
function run(){
 const assert=(x,s)=>{if(!x)throw Error(s||"assertion failed")};
 const C=(n,j)=>{let a=1n;for(let i=1;i<=j;i++)a=a*BigInt(n+1-i)/BigInt(i);return a};
 const mod=(a,m)=>((a%m)+m)%m;
 function power(a,n,p){let x=1n;for(;n>0;n=Math.floor(n/2)){if(n%2)x=mod(x*a,p);a=mod(a*a,p)}return x}
 function vp(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 const counts={uniformizerKummer:0,smoothedKummer:0,irregularBranch:0,truncatedWedge:0,mixedModel:0,branchCount:0,truncation:0};
 const irregular=[];
 for(const p of [3,5,7,11,13,17,19,23,29,31,37,41,43]){
  const P=BigInt(p),Q=P*P,d=p-1;
  const rel=Array.from({length:d},(_,j)=>C(p,j+1));
  const one=Array(d).fill(0n);one[0]=1n;
  const z=one.slice();z[1]=1n;
  function mul(a,b){const x=Array(2*d-1).fill(0n);for(let i=0;i<d;i++)for(let j=0;j<d;j++)x[i+j]+=a[i]*b[j];for(let i=x.length-1;i>=d;i--){let c=mod(x[i],Q);for(let j=0;j<d;j++)x[i-d+j]-=c*rel[j]}return x.slice(0,d).map(v=>mod(v,Q))}
  function pow(a,n){let x=one;for(;n>0;n=Math.floor(n/2)){if(n%2)x=mul(x,a);a=mul(a,a)}return x}
  let roots=[one],sums=[Array(d).fill(0n)];
  for(let a=1;a<p;a++){roots.push(mul(roots[a-1],z));sums.push(sums[a-1].map((x,i)=>mod(x+roots[a-1][i],Q)))}
  const plus=roots.map(a=>a.map((x,j)=>mod(x+(j===0?1n:0n),Q)));
  function unitNonPower(x){const y=pow(x,p-1).map((v,j)=>mod(v-(j===0?1n:0n),Q));let val=Infinity;for(let j=0;j<d;j++)val=Math.min(val,d*vp(y[j],P)+j);return val<p+1}
  const B=[1n];for(let m=1;m<=p-3;m++){let s=0n;for(let i=0;i<m;i++)s+=C(m+1,i)*B[i];B.push(mod(-s*power(BigInt(m+1),p-2,P),P))}
  const I=[];for(let m=2;m<=p-3;m+=2)if(B[m]===0n)I.push(m);
  if(I.length)irregular.push([p,I]);
  for(let k=2;k<=4*(p-1);k+=2){
    let u=one,v=one,valuation=0;
    for(let a=1;a<p;a++){const e=Number(power(BigInt(a),k,P));valuation+=e;u=mul(u,pow(sums[a],e));v=mul(v,pow(plus[a],e))}
    const m=(p-1-k%(p-1))%(p-1);
    const expected=m===0||B[m]!==0n;
    const actual=valuation%p!==0||unitNonPower(u);
    assert(actual===expected,`uniformizer p=${p} k=${k}`);counts.uniformizerKummer++;
    assert(unitNonPower(v)===(expected&&power(2n,k,P)!==1n),`smoothed p=${p} k=${k}`);counts.smoothedKummer++;
    assert((m===0||!I.includes(m))===expected);counts.irregularBranch++;
  }
  for(const L of [4,10,19,32,63,100,211]){
    const W=Array.from({length:L+1},(_,i)=>L+i).filter(k=>k>=4&&k%2===0);
    const count=W.filter(k=>I.includes((p-1-k%(p-1))%(p-1))).length;
    assert(count<=Math.min(W.length,I.length*(Math.floor(L/(p-1))+1)));counts.branchCount++;
  }
 }
 for(let k=4;k<=20;k+=2)for(let r=1;r<k;r++)for(let d of [k+2,2*k+3,100]){
   const vals=Array.from({length:r+1},(_,j)=>d-j-1);
   const vZ=Array.from({length:r+1},(_,j)=>2*d-j-1);
   let wedge=Infinity;for(let i=0;i<=r;i++)for(let j=i+1;j<=r;j++)wedge=Math.min(wedge,vals[i]+vZ[j]);
   assert(wedge===3*d-(2*r+1)&&wedge-Math.min(...vals)===2*d-r);counts.truncatedWedge++;
 }
 // Quotient by a rational line, followed by a cyclic valuation enlargement.
 for(const p of [2n,3n,5n,7n])for(let a=0;a<5;a++)for(let s=0;s<5;s++)for(let b=0;b<8;b++){
   const h=p**BigInt(s),z=p**BigInt(b),e=Math.max(0,a-b);
   const plane=h*p**BigInt(Math.min(a,b));const triple=h*p**BigInt(a)*z;
   assert(vp(triple,p)-vp(plane,p)===Math.max(a,b)&&b+e===Math.max(a,b));counts.mixedModel++;
 }
 for(let d=0;d<=20;d++)for(let e=0;e<=12;e++)for(let j of [...Array.from({length:18},(_,i)=>i),Infinity]){
   assert(Math.min(d,j)===Math.min(d+e,j+e)-e);counts.truncation++;
 }
 return {counts,irregular};
}
const result=run();console.log(JSON.stringify(result));console.log("total",Object.values(result.counts).reduce((a,b)=>a+b,0));
