"use strict";
const ok=(b,m)=>{if(!b)throw Error(m);};
const S=[0,1,2,4,8,15];
ok(S.length===6,"six-point difference set");
const edge=new Map();
for(let j=0;j<S.length;j++)for(let i=0;i<j;i++){
 const a=S[i]^S[j];ok(a&&!edge.has(a),"distinct labels");edge.set(a,[i,j]);
}
ok(edge.size===15,"all binary forms");
const labels=[...edge.keys()].sort((a,b)=>a-b),triangles=[];
for(const a of labels)for(const b of labels)if(a<b&&b<(a^b))triangles.push([a,b,a^b]);
const rank2=xs=>{
 const piv=Array(4).fill(0);let r=0;
 for(let x of xs)for(let i=3;i>=0;i--)if(x&(1<<i)){
  if(piv[i])x^=piv[i];else{piv[i]=x;r++;break;}
 }
 return r;
};
const addEdge=(forest,[i,j])=>{
 const root=i=>forest[i]===i?i:root(forest[i]);
 const a=root(i),b=root(j);if(a===b)return false;forest[a]=b;return true;
};
function forestBasis(forms){
 const f=[0,1,2,3,4,5], t=[];
 for(const a of forms)if(addEdge(f,edge.get(a)))t.push(a);
 const inRank=t.length;
 for(const a of labels)if(addEdge(f,edge.get(a)))t.push(a);
 ok(t.length===5,"spanning tree extension");
 return {inRank,t};
}
function determinant(M){
 if(!M.length)return 1;
 return M[0].reduce((z,x,j)=>z+(-1)**j*x*determinant(M.slice(1).map(row=>row.filter((_,k)=>k!==j))),0);
}
function unitTree(t){
 const cols=t.map(a=>{const [i,j]=edge.get(a);return [1,2,3,4,5].map(k=>+(j===k)-(i===k));});
 return Math.abs(determinant(cols))===1;
}
let graphic=0,matching=0,spectatorChecks=0,treeChecks=0;
for(const t of triangles){
 const r=forestBasis(t).inRank;
 if(r===2)graphic++;
 else{ok(r===3&&new Set(t.flatMap(a=>edge.get(a))).size===6,"nongraphic binary triangle is a matching");matching++;}
 for(const s of labels)for(const u of labels)if(s<u&&rank2([t[0],t[1],s,u])===4){
  const O=forestBasis([...t,s,u]);
  ok(O.inRank===r+2&&unitTree(O.t),"both actual spectators extend integrally");spectatorChecks++;
 }
}
for(const a of labels)for(const b of labels)for(const c of labels)for(const d of labels)
if(a<b&&b<c&&c<d&&rank2([a,b,c,d])===4){
 const O=forestBasis([a,b,c,d]);ok(O.inRank===4&&unitTree(O.t),"any literal binary basis splits");treeChecks++;
}
ok(graphic===20&&matching===15,"20 of 35 triangles graphic");
// Fixed six-bin refined comparison, rank units 144. All other columns are coordinate.
let E=0,F=0,S1=0,S2=0,P=0;
for(let j=0;j<6;j++){
 const v=2*j+1; // v/12
 const e=Math.max(0,12-3*v), f=Math.max(0,3*v-24);
 const s=v<=4?v:v<=6?12-2*v:0;
 const d=v>=8?12-v:v>=6?2*v-12:0;
 const t=v<=4||v>=8?0:v<=6?3*v-12:24-3*v;
 ok(e+3*s+3*d+f+2*t===12,"conditional table");
 E+=2*e;F+=2*f;S1+=2*s;S2+=2*d;P+=4*t;
}
ok(E===24&&F===24&&S1===12&&S2===12&&P===24,"global type masses");
ok(7*20===4*35,"graphic incidence and total exterior weight");
let complementary=0,bothGraphic=0,bothMatching=0,oneGraphic=0;
for(let i=0;i<triangles.length;i++)for(let j=i+1;j<triangles.length;j++){
 const a=triangles[i],b=triangles[j];
 if(rank2([a[0],a[1],b[0],b[1]])!==4)continue;
 complementary++;
 const u=forestBasis(a).inRank,v=forestBasis(b).inRank,w=forestBasis([...a,...b]).inRank;
 if(u===2&&v===2){bothGraphic++;ok(w===4,"two graphic planes");}
 else{ok(w===5,"full rank edge union");if(u===3&&v===3)bothMatching++;else oneGraphic++;}
}
ok(complementary===280&&bothGraphic===100&&bothMatching===60&&oneGraphic===120,"complementary triangle kinds");
console.log(JSON.stringify({S,complementary,bothGraphic,bothMatching,oneGraphic,graphic,matching,spectatorChecks,treeChecks,Dmasses:[E,F,S1,S2,P]}));
