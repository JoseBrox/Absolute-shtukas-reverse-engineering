"use strict";
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const mod=(a,p)=>(a%p+p)%p;
const det=([a,b,c,d])=>a*d-b*c;
for(const a of [[2n,1n,-1n,-4n],[-4n,1n,1n,-2n]]){
 eq(gcd(det(a),0n),7n);eq(a.reduce(gcd,0n),1n);
}
if(!(7n*35n**70n<36n**70n&&7n>4n&&7n*10n**4n>4n*11n**4n))throw Error("exact budgets");
const M=([k,l,m,n])=>[2*k+l,2*l+m,2*m+n,n+k];
const A=y=>[y[0],y[2]],B=y=>[y[1],y[3]];
const cases=[];
for(const [p,h] of [[2,1],[2,2],[2,3],[7,1],[7,2]]){
 const q=p**h,syma=new Set(),symb=new Set();
 for(let k=0;k<q;k++)for(let l=0;l<q;l++){
  const av=A(M([k,l,-2*l,-k])).map(v=>mod(v,q));
  const bu=B(M([k,-2*k,l,-2*l])).map(v=>mod(v,q));
  syma.add(av.join(","));symb.add(bu.join(","));
 }
 const defect=p===7?1:0;
 eq(syma.size,q*q/p**defect);eq(symb.size,q*q/p**defect);
 const u=Array.from({length:4},(_,j)=>[1,-2,4,-8][j]*p**(h-1));
 if(p===7){eq(A(M(u)).map(v=>mod(v,q)),[0,0]);eq(B(M(u)).map(v=>mod(v,q)),[0,0]);eq(mod(u[0],q),p**(h-1));}
 cases.push({p,h,projectedMarginal:syma.size,capMeetExponent:68*h+defect});
}
eq(24+48,72);eq(20+48,68);
for(let k=1;k<=5;k++){
 const n=1<<k, dot=(i,j)=>{let a=i&j,s=0;for(;a;a&=a-1)s++;return s%2;};
 const W=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>dot(i,j)?-1:1));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)
  eq(W[i].reduce((z,x,t)=>z+x*W[j][t],0),i===j?n:0);
}
const dyadic=[];
for(let h=1;h<=5;h++){
 const q=2**h,truth=new Set(),naive=new Set();
 for(let k=0;k<q;k++){
  truth.add(mod(4*k,q));
  for(let l=0;l<q;l++)if(mod(4*l,q)===0)naive.add(mod(4*k+l,q));
 }
 eq(q/truth.size,2**Math.min(h,2));eq(q/naive.size,2**Math.min(2,Math.max(h-2,0)));
 dyadic.push([h,q/truth.size,q/naive.size]);
}
console.log(JSON.stringify({dyadic,cases,rawMixedPrimeExponents:[70,70],rankFourLinearExcessPositive:true}));
