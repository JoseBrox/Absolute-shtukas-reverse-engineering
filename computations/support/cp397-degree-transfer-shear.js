"use strict";
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function rank(A){
 A=A.map(v=>v.slice());let n=0;
 for(let j=0;j<A[0].length&&n<A.length;j++){
  const i=A.findIndex((v,i)=>i>=n&&v[j]!==0n);
  if(i<0)continue;[A[n],A[i]]=[A[i],A[n]];
  for(let k=n+1;k<A.length;k++)if(A[k][j]){
   const g=gcd(A[n][j],A[k][j]);
   A[k]=A[k].map((v,a)=>(A[n][j]*v-A[k][j]*A[n][a])/g);
  } n++;
 } return n;
}
const C=(n,k)=>{let b=1n;for(let i=1;i<=k;i++)b=b*BigInt(n-i+1)/BigInt(i);return b;};
let cases=0;
for(let d=1;d<=9;d++)for(let k=1;k<=12;k++)for(let m=1;m<=3;m++){
 const T=Array.from({length:d+1},(_,j)=>Array.from({length:m},(_,i)=>Array.from({length:m},(_,u)=>BigInt((17*j+11*i+5*u+i*u+j*u)%9-4))));
 const total=T.reduce((z,B)=>z+rank(B),0);
 const A=Array.from({length:k*m},(_,i)=>Array.from({length:(d+1)*m},(_,j)=>C(Math.floor(j/m)+k,Math.floor(i/m))*T[Math.floor(j/m)][i%m][j%m]));
 const actual=rank(A);
 if(actual*(d+1)<Math.min(k,d+1)*total)throw Error("projected multiplicity rank bound");
 if(k>=d+1)eq(actual,total);
 cases++;
}
for(let d=1;d<=12;d++){
 const A=Array.from({length:7*d+1},(_,l)=>Array.from({length:d+1},(_,j)=>l%7===0||l>7*j?0n:C(7*j,l)));
 eq(rank(A),d);eq(A.every(v=>v.every(y=>y%7n===0n)),true);
}
eq(3n**14n-9n,4782960n);
console.log(JSON.stringify({multiplicityRankChecks:cases,veroneseChecks:12,twistedGeneratorDifference:String(3n**14n-9n)}));
