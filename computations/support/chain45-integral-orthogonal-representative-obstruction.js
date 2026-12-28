"use strict";
const together=[[5,-2,1,2,0],[-2,4,-2,4,0],[1,-2,5,2,0],[2,4,2,20,0],[0,0,0,0,8]];
const split=together.map((r,i)=>r.map((v,j)=>i<4&&j<4&&((i<2)!=(j<2))?0:v));
const n8=(G,x)=>G.flatMap((r,i)=>r.map((g,j)=>g*x[i]*x[j])).reduce((a,b)=>a+b,0);
const dotNum=([u,v])=>[3*u-v,-u+3*v];
const shifts=x=>{const [a,c,b,z]=x;return {t:dotNum([a+c-z,b+c-z]),s:[...dotNum([a+c,c]),...dotNum([-z,b-z])]};};
const q=[2,-1,0,2,0], q2=q.map(x=>2*x), one=shifts(q), two=shifts(q2);
if(n8(together,q)!==112||n8(split,q)!==112||String(one.t)!=="0,-8"||
   String(one.s)!=="4,-4,-4,-4"||!two.t.every(x=>x%16===0)||
   !two.s.every(x=>x%8===0&&x%16!==0))throw Error("named actual orthogonal correction");
let equalIntegral=0;
for(let a=-12;a<=12;a++)for(let c=-12;c<=12;c++)for(let b=-12;b<=12;b++)for(let z=-12;z<=12;z++){
 const x=[a,c,b,z,0], y=shifts(x);if(n8(together,x)!==n8(split,x)||y.t.some(v=>v%8!==0))continue;
 equalIntegral++;if(y.s.some(v=>v%4!==0))throw Error("pole bound replay");
}
const u=[2,0,-2,1,0],v=[0,1,-2,-1,0], plus=u.map((x,j)=>x+v[j]);
for(const G of [together,split])if(n8(G,u)!==52||n8(G,v)!==52||n8(G,plus)!==96)throw Error("graph Gram");
for(let p=0;p<16;p++)for(let r=0;r<16;r++){const sh=shifts(u.map((x,j)=>p*x+r*v[j]));if(sh.s.every(x=>x%16===0)!==(p%4===0&&(r-p)%8===0))throw Error("true prefix graph class");}
console.log(JSON.stringify({squaredNorm:14,correctionNumeratorsAtDenominator8:one,doubledNumeratorsAtDenominator8:two,equalIntegralCases:equalIntegral}));
