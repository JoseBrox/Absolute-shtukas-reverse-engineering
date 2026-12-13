"use strict";
// AP194: exact binomial minima and overshoot; not a computation of syntomic spectra.
function checkMixed(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const vp=(x,p)=>{let a=0;while(x%BigInt(p)===0n){x/=BigInt(p);a++}return a};
 const rows=[];let tests=0;
 for(const p of [3,5,7])for(let n=1;n<=3;n++){
  let M=p**n;
  for(let v=1;v<=20;v++){
   let c=M*v,F=x=>Math.min(p*x,M+x),s=0,y=v;
   while(y<c){y=F(y);s++}
   const h=s-n,nu=y-c;
   ok(s>=n&&nu>=0&&nu<M,"overshoot");
   if(s<=5){
    let N=p**s,bin=1n,best=Infinity,winner=0,count=0;
    for(let i=1;i<=N;i++){bin=bin*BigInt(N-i+1)/BigInt(i);let w=M*vp(bin,p)+v*i;if(w<best){best=w;winner=i;count=1}else if(w===best)count++;}
    ok(best===y&&count===1,"binomial minimum");tests++;
    if(p===5&&n<=2&&[1,5,2].includes(v))rows.push({p,n,M,v,s,h,nu,winner,order:p**Math.min(n,v)});
   }
  }
 }
 let wide=0;for(let p of [3,5,7,11,13,17,19])for(let n=1;n<=6;n++)for(let v=1;v<=500;v++){
  let M=p**n,y=v,s=0;while(y<M*v){y=Math.min(p*y,M+y);s++}
  ok(s>=n&&0<=y-M*v&&y-M*v<M,"general overshoot");wide++;
 }
 return{tests,wide,rows};
}
console.log(JSON.stringify(checkMixed(),null,2));
