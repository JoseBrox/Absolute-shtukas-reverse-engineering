"use strict";
function mul(a,b){let out=0;while(b){if(b&1)out^=a;b>>=1;a<<=1;if(a&4)a^=7;}return out;}
const abc=x=>[x&3,(x>>2)&3,(x>>4)&3];
// B/2B = F_4[a]/(a^3). Split target coordinates use q=1,zeta,zeta^2.
function times(a,b){const r=[0,0,0];for(let i=0;i<3;i++)for(let j=0;i+j<3;j++)r[i+j]^=mul(a[i],b[j]);return r;}
const scale=(v,q)=>v.map(x=>mul(x,q)),plus=(a,b)=>a.map((x,i)=>x^b[i]);
const image=new Set();
for(let x=0;x<64;x++)for(let y=0;y<64;y++)for(let z=0;z<64;z++){
 const u=times(abc(y),[0,1,0]),v=times(abc(z),[0,0,1]);
 const tuple=[1,2,3].flatMap(q=>plus(abc(x),plus(scale(u,q),scale(v,mul(q,q)))));
 image.add(tuple.join(""));
}
if(image.size!==4096||[1,2,3].some((q,i,a)=>a.indexOf(q)!==i)||((1^2)!==3)||((1^3)!==2))throw Error("cubic boundary");
for(let i=0;i<3;i++){
 const e2=Array(9).fill(0),e1=e2.slice();e2[3*i+2]=1;e1[3*i+1]=1;
 if(!image.has(e2.join(""))||image.has(e1.join("")))throw Error("conductor witness");
}
console.log("262144 exact residue inputs; 4096 image vectors and all three conductor controls");
