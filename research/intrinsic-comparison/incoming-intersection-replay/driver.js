// Usage: node driver.js probe.js CP408-old-engine.js E.js clean.js max9.json old-pencils.json annotated-scalar-panel.json public-U-OR.json public-W-OR.json
"use strict";
const fs=require("node:fs"),a=process.argv.slice(2);
if(a.length!==9)throw Error("pass nine files in the documented order");
const [body,S,E,D,smallText,oldText,sel,U,W]=a.map(p=>fs.readFileSync(p,"utf8"));
let core=S.slice(0,S.lastIndexOf("const fs=require('fs');"));
core=core.replace("const Y=intTypes(E,D),A=directUnit(E,D,Pencils,true);","const Y=typesCache,A=matCache;");
const small=JSON.parse(smallText), old=JSON.parse(oldText);
small.allMultiplicities=old.allMultiplicities;
const check=String.raw`
function bothORzero(F){
 const n=64,A=[3,1,4,5,9,12,13].flatMap(l=>F.A[l].map(a=>a.map(BigInt)));
 for(let k=0;k<n;k++){
   let x=-1,y=-1;
   for(let j=k;j<n&&y<0;j++)for(let i=k;i<A.length;i++)if(A[i][j]===1n||A[i][j]===-1n){x=i;y=j;break;}
   if(y<0)throw Error("missing unit pivot in actual OR intersection source");
   [A[k],A[x]]=[A[x],A[k]];
   for(const a of A)[a[k],a[y]]=[a[y],a[k]];
   for(let i=k+1;i<A.length;i++)if(A[i][k]){const v=A[i][k]*A[k][k];for(let j=k;j<n;j++)A[i][j]-=v*A[k][j];}
 }
 return n;
}
const orZero=[[1,2,8,12],[8,9,2,4]].map(F=>bothORzero(naturalORIndependent(F)));
const typesCache=intTypes(E,D),matCache=directUnit(E,D,C,true),rest=[];
for(const role of ["I","U","W"])rest.push(probeRetuned(E,D,C,Panel,UA,WA,role));
return {orZero,rest};
`;
const out=new Function("E","D","C","Panel","UA","WA",core+body+check)(E,D,small,JSON.parse(sel),JSON.parse(U),JSON.parse(W));
console.log(JSON.stringify(out,null,2));
