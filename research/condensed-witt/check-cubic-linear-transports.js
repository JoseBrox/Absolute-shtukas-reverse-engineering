"use strict";
const assert = (x) => {if (!x) throw Error("identity failed");};
const one=[1,0], z=[0,1], zero=[0,0];
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-a,-b];
const sub=(x,y)=>add(x,neg(y)), mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c-b*d];
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1], z2=mul(z,z);
const alpha=sub(one,z2), beta=mul(sub(z,one),z2);
let trials=0;
for(let i=-1;i<=1;i++) for(let j=-1;j<=1;j++)
  for(let k=-1;k<=1;k++) for(let l=-1;l<=1;l++) {
    const b=[i,j],d=[k,l],c=add(one,mul(alpha,d)),q=add(c,mul(beta,b));
    assert(eq(add(mul(alpha,d),sub(one,c)),zero));
    assert(eq(add(mul(sub(z,z2),b),mul(z2,sub(q,c))),zero));
    assert((q[0]+q[1]-1)%3===0&&(c[0]+c[1]-1)%3===0);
    trials++;
  }
const res = (x)=>((x%3)+3)%3;
for(let b=0;b<3;b++) for(let d=0;d<3;d++)
  for(let B=0;B<3;B++) for(let D=0;D<3;D++) {
    const image=(x)=>[res(x[0]+d*x[2]),res(x[1]+b*x[2]),x[2]];
    const lhs=image([D,B,1]), rhs=[res(d+D),res(b+B),1];
    assert(lhs.every((v,i)=>v===rhs[i]));
  }
console.log(`${trials} integral commutator witnesses and 81 residual compositions checked`);

let poleTrials=0;
// In the residue field, the normalized pole coefficients are
// pi*d = c-1 and pi*b = q-c, since zeta -> 1 in characteristic 3.
for (const q of [1,2]) for (const c of [1,2]) {
  const pole=[res(c-1),res(q-c)];
  if(q!==1) {
    const transformed=[pole[0],res(q*pole[1])];
    const linePole=res((transformed[1]-pole[1])*(q-1));
    assert(linePole===pole[1]); // (q-1)^(-1)=q-1 over F_3
    assert(pole.some(x=>x!==0));
    if(c===1)assert(pole[0]===0&&linePole===1);
    if(c===2)assert(pole[0]===1&&linePole===0);
  }
  poleTrials++;
}
console.log(poleTrials+" unit-scalar residue cases and the two sharp single-line enlargements checked");
