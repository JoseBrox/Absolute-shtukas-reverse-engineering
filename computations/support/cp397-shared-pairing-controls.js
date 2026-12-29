"use strict";
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({a,b}));};
const t=(A,B)=>A.flatMap(a=>B.map(b=>a.flatMap(x=>b.map(y=>x*y))));
const tr=A=>A[0].map((_,j)=>A.map(a=>a[j]));
const mm=(A,B)=>A.map(a=>tr(B).map(b=>a.reduce((z,x,j)=>z+x*b[j],0)));
const fn=A=>A.flat().reduce((s,x)=>s+x*x,0);
const b1=[[1,0,1,0],[2,1,2,1]],b2=[[1,1]];
const q1=[[1,0,-1,0],[0,1,0,-1],[1,-2,0,0],[0,1,0,0]],q2=[[1,-1],[1,0]];
const B=t(b1,b2), Q=t(q1,q2);
const P=[0,1,2,3,4,6,5,7].map(i=>Q[i]),R=P.slice(0,6),J=P.slice(6),C=[[1,1]];
eq(mm(R,tr(B)),Array.from({length:6},()=>[0,0]));
eq(mm(J,tr(B)),[[1,0],[0,1]]);
eq(mm(C,J),[[1,0,-1,0,0,0,0,0]]);
eq([fn(P),fn(B),fn(C),fn(mm(C,J)),(fn(P)+fn(C)+1)*fn(B)],[30,24,2,2,792]);
let joined=0,held=0;
for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++)for(let d=0;d<2;d++){
 const e=c^(a*b);joined+=+(d&&(a||e));held+=+(d&&a);
}
eq([joined,held],[6,4]);
for(let pos=0;pos<=12;pos++)for(let neg=0;neg+pos<=12;neg++){
 const atom=12-pos-neg;
 eq((pos+atom)*(neg+atom)-12*atom,pos*neg);
}
console.log(JSON.stringify({joinedAndHeldAtomNumerators:[joined,held],denominator:16,compiledFrobenius:"D²(792+2γ)"}));
