"use strict";
let groups=0,powers=0;
for(const p of [2,3,5,7,11,13,17,19]){
 const D=10, zero=()=>Array(D).fill(0), c=v=>[v%p,...zero().slice(1)];
 function add(x,y){return x.map((a,i)=>(a+y[i]+p)%p);}
 function neg(x){return x.map(a=>(p-a)%p);}
 function mul(x,y){const z=zero();for(let i=0;i<D;i++)for(let j=0;j<D-i;j++)z[i+j]=(z[i+j]+x[i]*y[j])%p;return z;}
 function pow(x,n){let y=c(1);while(n){if(n%2)y=mul(y,x);n>>=1;x=mul(x,x);}return y;}
 function pMul(a,b){const z=Array.from({length:a.length+b.length-1},zero);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=add(z[i+j],mul(a[i],b[j]));return z;}
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 for(let z=1;z<p;z++){
  let d=1,t=z;while(t!==1){t=t*z%p;d++;}
  const q=c(z);q[1]=z;
  const Q=pow(q,d);
  for(let n=1;n<=13;n++){
   let all=[c(1)],grouped=[c(1)];
   for(let i=0;i<n;i++)all=pMul(all,[neg(pow(q,i)),c(1)]);
   for(let r=0;r<Math.min(n,d);r++){
    let g=[c(1)],N=0;for(let i=r;i<n;i+=d){g=pMul(g,[neg(pow(Q,N)),c(1)]);N++;}
    g=g.map((a,i)=>mul(a,pow(q,r*(N-i))));
    grouped=pMul(grouped,g);
   }
   if(all.flat().join()!==grouped.flat().join())throw Error("grouped polynomial");groups++;
  }
  for(let m=1;m<=31;m++){
   const a=pow(pow(q,m),d/gcd(d,m)),b=pow(Q,m/gcd(d,m));
   if(a.join()!==b.join())throw Error("power pullback");
   let k=m,e=1;while(k%p===0){k/=p;e*=p;}
   const order=a.findIndex((v,i)=>i>0&&v);
   if(order!==(e<D?e:-1))throw Error("pullback depth");powers++;
  }
 }
}
console.log(groups+" grouped polynomial checks and "+powers+" normalized power pullbacks");
