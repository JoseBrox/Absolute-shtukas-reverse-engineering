// Check the copied one-bit parity formulas of the AP34n swapped-reading fixture.
// Run this file with Node. The proof uses n independent bit coordinates.
"use strict";
const bit = (v, i) => (v >>> i) & 1;
const parity = (v, start, count) => {
  let s=0; for(let j=0;j<count;j++)s^=bit(v,start+j); return s;
};
const ok=(b,msg)=>{if(!b)throw Error(msg);};
const out=[];
for(const k of [1,2,3]){
  let unpaired=0,paired=0;
  for(let dual=0;dual<2**(5*k);dual++){
    const aU=parity(dual,0,k),aO=parity(dual,k,k),pX=parity(dual,2*k,k);
    const alpha=parity(dual,3*k,k),beta=parity(dual,4*k,k);
    for(let row=0;row<2;row++)for(let z=0;z<2;z++){
      let weight=0;
      for(let w=0;w<2;w++)for(let i=0;i<2;i++){
        const exponent=(aU*w)^(aO*w)^(pX*(w^(i*z)))^(alpha*i)^(beta*i)^(i*row);
        weight += exponent ? -1 : 1;
      }
      const expected=(aU^aO^pX)===0&&(row^alpha^beta^(pX*z))===0?4:0;
      ok(weight===expected,"unmatched Walsh envelope");if(weight)unpaired++;
    }
  }
  for(let dual=0;dual<2**(4*k);dual++){
    const hi=parity(dual,0,k),lo=parity(dual,k,k),name=parity(dual,2*k,2*k);
    let weight=0;
    for(let x=0;x<2;x++)for(let y=0;y<2;y++){
      const exponent=(hi*x)^(lo*y)^(name*(x^y));
      weight += exponent ? -1 : 1;
    }
    const expected=(hi^name)===0&&(lo^name)===0?4:0;
    ok(weight===expected,"paired XOR Walsh envelope");if(weight)paired++;
  }
  ok(unpaired===2**(5*k),"unmatched support");
  ok(paired===2**(4*k-2),"paired w support");
  out.push({copies:k,unpairedSupport:unpaired,pairedWsupport:paired});
}
console.log(JSON.stringify(out));
