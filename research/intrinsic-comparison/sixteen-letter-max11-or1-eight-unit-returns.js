"use strict";
const fs=require("node:fs"), path=require("node:path"), {createHash}=require("node:crypto");
const dir=process.argv[2]||".";
const pins={
 "adjoint-compatible-incoming-and-outgoing.js":"602c0238065c1cd5e7b4c4ba733b8b33533b4353",
 "exceptional-graph-coordinate-fourth-head-unit.js":"5bfdcda3130ace3ce3671444882e0fb5add23fe7",
 "degree-one-clean-orbit-fourth-head-unit.js":"4f8479776deb26dcb086e4b751b2b1c1ad38b71a",
 "eight-donor-complementary-transpose.json":"e25c02053d367d50ae02205775ebdf8050a992aa"
};
const read=name=>{
 const f=fs.readFileSync(path.join(dir,"sixteen-letter-"+name));
 if(createHash("sha1").update("blob "+f.length+"\0").update(f).digest("hex")!==pins[name])
   throw Error("wrong pinned blob "+name);
 return f.toString("utf8");
};
const host=read("adjoint-compatible-incoming-and-outgoing.js");
const marker='const fn=new Function("E","D","data","panel","O",';
const start=host.indexOf(marker), end=host.lastIndexOf('");\nconst r=fn');
if(start<0||end<=start)throw Error("wrong pinned adjoint replay");
let code=JSON.parse(host.slice(start+marker.length,end+1));
const finish=code.indexOf("function combined(");
if(finish<0||!code.includes("const F0=[1,2,8,12];"))throw Error("wrong pinned OR source");
code=code.slice(0,finish).replace("const F0=[1,2,8,12];","const F0=[8,1,2,4];");
const work=String.raw`
const R=recover(E,D,data), Q=coordinatesQ(R), Z=relative0(Q,[]);
const P=orSource();
const M={Q:P.A.map(B=>sub(bId(64),tr(B))), M:P.C, C:P.M};
const carried=[1,4,5,8,9,12,13], W=[4,9,12];
const vec=(n,plus,minus)=>Array.from({length:n},(_,i)=>
 BigInt(+plus.includes(i)-+minus.includes(i)));
const a=[
 [8,[33,35,41,43,49,51,57,59],[1,3]],
 [9,[33,35,41,43],[17,19,25,27]],
 [10,[33,35,41,43,49,51,57,59],[1,3]],
 [11,[33,35,41,43],[1,3,17,19,25,27]],
 [17,[17,19,25,27,49,51,57,59],[]]
];
const b=[
 [8,[12,13,14,15,28,29,30,31],[8,24]],
 [9,[12,13,28,29],[10,11,26,27]],
 [10,[12,13,14,15,28,29,30,31],[8,24]],
 [11,[12,13,28,29],[8,10,11,24,26,27]],
 [17,[10,11,14,15,26,27,30,31],[]]
];
const u0=[vec(64,[17,22],[23]),vec(64,[38,40,41],[8,9,32,39])];
const v1=vec(64,[21,30,39,44],[23,28,37,46]);
const v2a=vec(64,[13,37,43],[11,35,45]), v2b=vec(64,[5,29],[1,4,25,28]);
const v2=v2a.map((x,i)=>4484n*x+5747n*v2b[i]);
const u=u0.concat(u0,[v1,v2]);
const type=Q.nodes.map(n=>Q.T[n.a]);
function block(i,rows,c){
 return {i,B:Array.from({length:type[i].n},(_,j)=>{
   const h=rows.find(x=>x[0]===j);
   return h?vec(64,h[1],h[2]).map(x=>x*c):Array(64).fill(0n);
 })};
}
const physical=[[block(2,a,1n)],[block(8,b,-7n),block(9,b,-3n)],[block(1,a,1n),block(0,b,1n),block(2,b,2n),block(9,b,1n)]];
const blocks=physical.concat([physical[2],physical[2],physical[2]]); // four tests on the same third pair
assert0([2,8,9].map(j=>Q.nodes[j].a).join()==="0,2,2","slot orientation");
let carries=0;
function carry(rows,B,ann){
 for(const x of bmm(big(rows),B))for(const y of big(ann)){
  assert0(dot0(x,y)===0n,"raw literal carry"); carries++;
 }
}
for(const L of physical)for(const {i,B}of L){
 const j=R.mate(i),g=R.Gr[Q.nodes[i].a],h=R.Gr[Q.nodes[j].a];
 const V=tr(B).map(r=>r.map(x=>-x)); // strict signed opposite arrow
 assert0(no0(bmm(g[1],B))&&eq0(bmm(B,P.A[1]),B),"raw strict B");
 assert0(no0(bmm(M.Q[1],V))&&eq0(bmm(V,h[1]),V),"raw strict -B*");
 for(const k of [0,2]){
  assert0(eq0(bmm(g[k],B),bmm(B,P.A[k])),"raw companion B");
  assert0(eq0(bmm(M.Q[k],V),bmm(V,h[k])),"raw companion -B*");
 }
 for(const l of carried){
  carry(type[i].M[l],B,P.C[l]);
  carry(M.M[l],V,type[j].A[l]);
 }
}
const y=blocks.map((L,i)=>L.reduce((acc,{i:j,B})=>{
 const t=R.mate(j),J=Q.nodes[t];
 const raw=B.map(r=>-dot0(r,u[i]));
 const z=icoords(big(type[t].M[2]),type[t].n)(raw);
 z.forEach((v,k)=>acc[J.x+k]+=v);
 return acc;
},Array(456).fill(0n)));
const p=y.map(v=>Z.pre(v)); // actual row solutions p_i A = y_i
assert0(p.every((v,i)=>eq0(bmm([v],Q.Z),[y[i]])),"max11 inverse check");
function outgoing(i,j){
 return blocks[j].reduce((r,{i:k,B})=>{
  const n=Q.nodes[k], raw=bmm([p[i].slice(n.p,n.p+n.r)],Z.P[n.a])[0];
  const v=bmm([raw],B)[0];
  return r.map((x,t)=>x-v[t]); // Schur term -C A^{-1} B in row action
 },Array(64).fill(0n));
}
const nat=bmm(P.M[3],P.A[1]), s=[smith0(nat),smith0(bmm(M.M[3],M.Q[1]))];
assert0(s[0].length===15&&s[1].length===16&&s.flat().every(x=>x==="1"),"natural image not primitive");
const XH=hermiteRows(P.M[2],64,false),XB=XH.R.slice(0,XH.d);
const equations=W.flatMap(l=>P.C[l]).map(v=>XB.map(x=>dot0(x,v)));
const WT=bmm(ker0(equations,XB.length),XB);
assert0(WT.length===2&&u.every(v=>
 M.C[3].every(f=>!dot0(v,f))&&no0(bmm([v],M.Q[1]))&&
 nat.every(w=>!dot0(v,w))&&WT.every(w=>!dot0(v,w))&&
 W.some(l=>M.C[l].some(f=>dot0(v,f)!==0n))
),"defect lines/reads or W separation");
const pivot=u.map((_,i)=>u.map((v,j)=>String(dot0(outgoing(i,j),v))));
const f=pivot.map(r=>r.map(BigInt));
const A0=f.slice(0,4).map(r=>r.slice(0,4)), E0=f.slice(0,4).map(r=>r.slice(4));
assert0(f.every((r,i)=>r.every((x,j)=>x===-f[j][i]))&&A0.map(r=>r.map(String)).flat().join()==="0,1,0,0,-1,0,5,0,0,-5,0,1,0,0,-1,0","frozen rank-four block changed");
const inv=signedDetAdj(A0);
assert0(inv.det===1n,"old block not a unit");
const T=bId(6), top=bmm(inv.adj,E0);
for(let i=0;i<4;i++)for(let j=0;j<2;j++)T[i][4+j]=-top[i][j];
const G=bmm(bmm(tr(T),f),T), expected=A0.map(r=>r.concat(0n,0n)).concat([[0n,0n,0n,0n,0n,1n],[0n,0n,0n,0n,-1n,0n]]);
const det=signedDetAdj(f).det;
assert0(carries===58772&&eq0(G,expected)&&det===1n,"wrong fixed-arrow six-unit return");
for(const [i,t] of [17,8].entries()){
 const w=vec(64,[t],[]).map(x=>i?-x:x);
 assert0(P.C[2].every(f=>!dot0(w,f))&&u0.every((z,j)=>dot0(z,w)===BigInt(i===j)),"reads do not split on X2");
}
const g8=vec(64,[21,30,39,44],[23,28,37,46]);
const r8=vec(64,[13,37,43],[11,35,45]), s8=vec(64,[5,29],[1,4,25,28]);
const scale8=(x,t)=>x.map(v=>v*t);
const sum8=(x,y)=>x.map((v,i)=>v+y[i]);
for(const v of [g8,r8,s8])
 assert0(M.C[3].every(z=>!dot0(v,z))&&no0(bmm([v],M.Q[1]))&&
  nat.every(w=>!dot0(v,w))&&WT.every(w=>!dot0(v,w)),
  "six-to-eight reading left the actual natural defect or reads W");
const extra8=[[[1,g8]],[[0,scale8(s8,-172n)],[1,scale8(r8,171n)],
 [2,sum8(scale8(r8,9n),scale8(s8,-329n))]]];
const first8=[...u.map((v,i)=>[[Math.min(i,2),v]]),...extra8];
function in8(terms){
 const y=Array(456).fill(0n);
 for(const [k,v]of terms)for(const {i,B}of physical[k]){
  const j=R.mate(i),J=Q.nodes[j];
  const d=icoords(big(type[j].M[2]),type[j].n)(B.map(w=>-dot0(w,v)));
  d.forEach((v,k)=>y[J.x+k]+=v);
 }
 return y;
}
const K8=ker0(tr(M.Q[1]).concat(M.C[3]),64);
assert0(K8.length===33,"wrong full normal1 defect basis");
const all8=first8.concat(physical.flatMap((_,i)=>K8.map(v=>[[i,v]])));
const Y8=all8.map(in8), sol8=Y8.map(v=>Z.pre(v));
assert0(sol8.every((p,i)=>eq0(bmm([p],Q.Z),[Y8[i]])),"full basis old solves are not exact");
const raw8=(v,s)=>Q.nodes.map((I,j)=>bmm([v.slice(I[s],I[s]+(s==="p"?I.r:I.h))],s==="p"?Z.P[I.a]:Z.X[I.a])[0]);
const P8=sol8.map(v=>raw8(v,"p")), X8=Y8.map(v=>raw8(v,"x"));
const H8=P8.map(p=>X8.map(y=>p.reduce((r,v,j)=>v.length&&y[R.mate(j)].length?r+dot0(v,y[R.mate(j)]):r,0n)));
assert0(H8.every((r,i)=>r.every((v,j)=>v===-H8[j][i])),"full defect form is not alternating");
const F8=H8.slice(0,8).map(r=>r.slice(0,8)), E8=H8.slice(0,8).map(r=>r.slice(8));
const G8=H8.slice(8).map(r=>r.slice(8)), I8=signedDetAdj(F8);
assert0(eq0(F8.slice(0,6).map(r=>r.slice(0,6)),f)&&I8.det===1n,"not a unit extending the fixed six");
const C8=F8.slice(0,6).map(r=>r.slice(6)), L8=bmm(signedDetAdj(f).adj,C8);
const T8=bId(8);
for(let i=0;i<6;i++)for(let j=0;j<2;j++)T8[i][6+j]=-L8[i][j];
const tidy8=bmm(bmm(tr(T8),F8),T8);
assert0(tidy8.map(r=>r.slice(6).map(String)).flat().join()==="0,0,0,0,0,0,0,0,0,0,0,0,0,1,-1,0","last two do not split against the six");
const corr8=bmm(bmm(tr(E8),I8.adj),E8);
assert0(G8.every((r,i)=>r.every((x,j)=>x+corr8[i][j]===0n)),"unaccounted full defect return");
return {carries,naturalRanks:s.map(x=>x.length),fullDefect:99,raw:F8.map(v=>v.map(String)),top:L8.map(v=>v.map(String)),det:String(I8.det),exactRank:8,residualAfterEight:0};
`;
const got=new Function("E","D","data",code+work)(
 read("exceptional-graph-coordinate-fourth-head-unit.js"),
 read("degree-one-clean-orbit-fourth-head-unit.js"),
 JSON.parse(read("eight-donor-complementary-transpose.json"))
);
console.log(JSON.stringify(got,null,2));
