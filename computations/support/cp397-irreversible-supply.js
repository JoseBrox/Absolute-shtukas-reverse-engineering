"use strict";
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const mass=[0,0,0,0];
for(let a=0;a<2;a++)for(let e=0;e<2;e++)for(let d=0;d<2;d++)mass[(d&&a)+2*(d&&e)]++;
eq(mass,[5,1,1,1]);
let controls=0;
for(let R=0;R<=40;R++){ // rho=R/20, x_i/z denominators=20
 let best=Infinity;
 for(let a=0;a<=20;a++)for(let e=0;e<=20;e++){
  const num=3*400+(R-20)*(a+e)-20*Math.min(a,e);
  best=Math.min(best,num);controls++;
 }
 eq(best,Math.min(3*400,R*40));
}
const upper=["00","11"],lower=["01","10"];
eq(upper.map(w=>w[0]).sort(),lower.map(w=>w[0]).sort());
eq(upper.map(w=>w[1]).sort(),lower.map(w=>w[1]).sort());
eq([lower,lower.slice().reverse()].some(w=>JSON.stringify(w)===JSON.stringify(upper)),false);
console.log(JSON.stringify({massOver8:mass,tiltGridChecks:controls,sharedSlope:"3/8",necessarySupply:"3/2",knownSufficientSupply:2}));
