"use strict";

const I=[0,1,5],mod=j=>(j+6)%6,fr=j=>I.includes(j)?j:j-3;
const goodroot=j=>j===0?2:[1,5].includes(j)?1:j===3?3:0;
const cols=phases=>phases.flatMap(l=>{const j=mod(l+2);
 return [[[l,goodroot(l),1],[6+l,0,-1]],
 [[j,goodroot(j),1],[6+l,0,1],[6+fr(j),0,-1]]];
});
const rows=[cols([0]),cols(I),cols([0])];
const good=[0,1,2,3,4,5,6,7,9,11],m=good.length;
const sub=(off,legs)=>{
 const J=[0,1,2].filter(j=>!off.includes(j));const N=m**J.length, col=[];
 for(let j of legs.filter(j=>!off.includes(j))){
  const k=J.indexOf(j),p=m**(J.length-1-k);
  for(let M=0;M<N/m;M++){
   const kcoord=Math.floor(M/p)*m*p+M%p;
   for(let v of rows[j]){
    const a=Array(4*N).fill(0);
    for(let [x,r,c] of v){const i=good.indexOf(x);if(i<0)throw Error(x);a[r*N+kcoord+i*p]+=c;}
    col.push(a);
   }
  }
 }
 return col;
};
const ed=cols=>{
 let k=0;
 for(let j=0;j<(cols[0]?.length??0);j++){
  const c=cols.findIndex((x,l)=>l>=k&&Math.abs(x[j])===1);
  if(c<0)continue;
  [cols[k],cols[c]]=[cols[c],cols[k]];
  for(let i=k+1;i<cols.length;i++){
    const t=cols[i][j]*cols[k][j];for(let z=0;z<cols[i].length;z++){const c=cols[i][z]-t*cols[k][z];if(!Number.isSafeInteger(c))throw Error("integer overflow"); cols[i][z]=c;}
  }
  k++;
 }
 if(!cols.slice(k).every(x=>x.every(c=>c===0)))throw Error("Nonunit residual");
 return k;
};
const sets=[[0],[1],[2],[0,1],[0,2],[1,2]];
const out=sets.map(S=>{const u=ed(sub(S,[0,1])),v=ed(sub(S,[0,1,2]));return {S:S.map(j=>j+1),u,v,twos:v-u};});
if(typeof console!=="undefined")console.log(out);
const U=out.reduce((t,o)=>t+o.u,0),D=out.reduce((t,o)=>t+o.twos,0);
if(U!==166||D!==39)throw Error("wrong exact defect profile");
console.log({U,D});
