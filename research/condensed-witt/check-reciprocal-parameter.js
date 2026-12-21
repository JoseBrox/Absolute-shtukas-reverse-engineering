"use strict";
let rows=0;
for(const M of [4,7,8,9,11,15,25,32]){
 const r=x=>(x%M+M)%M;
 const pow=(q,n)=>Array.from({length:n}).reduce(x=>r(x*q),1);
 for(let q=1;q<M;q++){
  const iq=Array.from({length:M},(_,x)=>x).find(x=>r(q*x)===1);
  if(iq===undefined)continue;
  for(let n=1;n<=10;n++){
   const k=pow(iq,n-1),a=Array.from({length:n},(_,i)=>pow(iq,i)),b=Array.from({length:n},(_,i)=>r(k*pow(q,n-1-i)));
   if(a.join()!==b.join())throw Error("root reversal");
   const A=r(a.reduce((x,y)=>x+y,0)),B=r(Array.from({length:n},(_,i)=>pow(q,i)).reduce((x,y)=>x+y,0));
   for(let w=0;w<=6;w++)if(pow(A,w)!==r(pow(k,w)*pow(B,w)))throw Error("dilation");
   for(let m=1;m<=8;m++)if(pow(iq,m*n-1)!==r(pow(iq,m-1)*pow(pow(iq,m),n-1)))throw Error("composition");
   rows++;
  }
 }
}
console.log(rows+" reciprocal root and endpoint comparisons");
