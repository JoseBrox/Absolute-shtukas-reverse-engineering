"use strict";
// Bounded exact controls for the arithmetic of the marked root order.
// No supported syntomic comparison, solver or Lean replay.
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return Math.abs(a);};
let orders=0, lengths=0, parityStates=0, rawMembershipStates=0, conductorParityStates=0;
for(let M=1;M<=24;M++)for(let q1=-2*M;q1<=2*M;q1++)for(let q2=-M;q2<=M;q2++){
  const ix=i=>(i%M+M)%M;
  let c=Array.from({length:M},(_,j)=>3*j);
  while(true){
    const d=c.map((v,j)=>Math.min(v,c[ix(j-q1)],c[ix(j-q2)],c[ix(j-1)]+3));
    if(d.every((x,j)=>x===c[j]))break;
    c=d;
  }
  const g=gcd(M,gcd(q1,q2));
  if(c.some((r,j)=>r!==3*(j%g)))throw Error("order");
  orders++;
}
for(let M=1;M<=60;M++)for(let v=1;v<=20;v++)for(let N=1;N<=12;N++){
  const s=Math.min(M-1,Math.floor((N*M-1)/v));
  const e=Array.from({length:M-1},(_,j)=>Math.min(N*M,v*(j+1))).reduce((a,b)=>a+b,0);
  if(2*e!==2*N*M*(M-1-s)+v*s*(s+1))throw Error("truncated length");
  lengths++;
}
// Reduction modulo 2 of M=h=4, v=1, g=2, with V^4=1, W^4=1-2V.
// On this reduction both V and W simply shift their indices cyclically.
const inC=bits=>bits.every((v,i)=>!v||i%2===0);
for(let n=0;n<2**16;n++){
  const x=Array.from({length:16},(_,i)=>(n>>i)&1);parityStates++;
  if(inC(x))rawMembershipStates++;
  let ok=true;for(let j=0;j<4&&ok;j++)for(let k=0;k<4&&ok;k++){
    const y=Array(16).fill(0);
    for(let i=0;i<16;i++)y[4*((Math.floor(i/4)+k)%4)+(i%4+j)%4]=x[i];
    ok=inC(y);
  }
  if(ok)conductorParityStates++;
}
if(orders!==41024||lengths!==14400||parityStates!==65536||rawMembershipStates!==256||conductorParityStates!==1)throw Error("unexpected receipt");
console.log(JSON.stringify({orders,lengths,parityStates,rawMembershipStates,conductorParityStates}));
