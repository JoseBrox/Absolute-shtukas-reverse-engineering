"use strict";
const q=8,n=2,D=q**n;
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const word=x=>[Math.floor(x/q),x%q], idx=w=>q*w[0]+w[1];
const swap=x=>idx(word(x).reverse());
const fibres=new Map();
for(let x=0;x<D;x++)for(let z=0;z<D;z++){
 const y=z%2?swap(x):x, k=[x,y].join(",");
 if(!fibres.has(k))fibres.set(k,[]);
 fibres.get(k).push(z);
}
eq([...fibres.values()].reduce((s,z)=>s+z.length,0),D*D);
eq(fibres.size,2*D-q);eq(Math.max(...[...fibres.values()].map(l=>l.length)),D);
function encode(xs,rad){
 let p=1,v=0;
 for(let i=0;i<rad.length;i++){if(xs[i]<0||xs[i]>=rad[i])throw Error("bad digit");v+=p*xs[i];p*=rad[i];}
 return [v,p];
}
function decode(x,rad){
 const o=[];
 for(const a of rad){o.push(x%a);x=Math.floor(x/a);}
 if(x!==0)throw Error("outside");
 return o;
}
const entries=[...fibres].map(([k,z])=>{
 const [x,y]=k.split(",").map(Number),[a,b]=word(x),B=a===b?1:2;
 return {x,y,z,rad:Math.ceil(2*D/B+10)};
});
for(const f of entries)for(const [r,z] of f.z.entries()){
 const [code,p]=encode([r],[f.rad]);
 if(code>=p)throw Error("bad rank");
 eq(f.z[decode(code,[f.rad])[0]],z);
}
let divisions=0;
for(const a of entries)for(const b of entries){
 const all=[a,b], r=[a.rad,b.rad], budget=14000;
 if(r[0]*r[1]>budget)continue;
 for(let mask=0;mask<4;mask++){
  const Q=[0,1].filter(j=>(mask>>j)&1), R=Q.map(j=>r[j]);
  const digits=Q.map(j=>all[j].z.length-1);
  const [code,cap]=encode(digits,R);
  if(cap>budget||code>=cap)throw Error("held division lost");
  eq(decode(code,R),digits);
  divisions++;
 }
}
if(!divisions)throw Error("no surviving test");
console.log(JSON.stringify({pairNames:D*D,hubPairs:fibres.size,largestFibre:D,retainedDivisionChecks:divisions}));

const choices=[{name:"heavy D output row",radix:138},{name:"light J middle row",radix:74}];
const Dset=[0],Jset=[1],badBudget=100;
const test=I=>I.reduce((x,i)=>x*choices[i].radix,1)<=badBudget;
eq(test(Jset),true);eq(test(Dset),false);
