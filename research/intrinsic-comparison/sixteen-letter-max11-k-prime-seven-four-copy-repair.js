"use strict";
const fs=require("node:fs"), path=require("node:path"), {createHash}=require("node:crypto");
const dir=process.argv[2]||".";
const pins={
 "adjoint-compatible-incoming-and-outgoing.js":"602c0238065c1cd5e7b4c4ba733b8b33533b4353",
 "exceptional-graph-coordinate-fourth-head-unit.js":"5bfdcda3130ace3ce3671444882e0fb5add23fe7",
 "degree-one-clean-orbit-fourth-head-unit.js":"4f8479776deb26dcb086e4b751b2b1c1ad38b71a",
 "eight-donor-complementary-transpose.json":"e25c02053d367d50ae02205775ebdf8050a992aa",
 "adjoint-compatible-W-incoming-extension.js":"a1d3e2fd903900e747899e2a2607750f5d7c286e",
 "integral-incoming-U-and-W.json":"5022436fd73ff13e757d9444be7af8877f1e451c",
 "primitive-outgoing-on-the-blind-lattice.js":"af5e6c2b598a4a7d24d49c040c17cf75f837bd7c"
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
const c=read("adjoint-compatible-W-incoming-extension.js");
const low=c.indexOf("const ck="), high=c.indexOf("const {T,G,M,order,mate}=R");
if(low<0||high<=low)throw Error("wrong OR projector source");
code+="\nconst Alt=(function(){"+c.slice(low,high)+"\nreturn {orbase,basis,nullspace};})();\n";
const srcK=read("primitive-outgoing-on-the-blind-lattice.js");
for(const [a,b] of [["function chooseCoeffs(","function matMod("],["function fromSeed(","function chooseExact("]]){const i=srcK.indexOf(a),j=srcK.indexOf(b);if(i<0||j<=i)throw Error("wrong K source");code+="\n"+srcK.slice(i,j)+"\n";}
const startAllocation=srcK.indexOf("function chooseKCosets("), endAllocation=srcK.indexOf("\nconst fs=require",startAllocation);
if(startAllocation<0||endAllocation<=startAllocation)throw Error("wrong K allocation source");
code+="\n"+srcK.slice(startAllocation,endAllocation)+"\n";
const OW=JSON.parse(read("integral-incoming-U-and-W.json"));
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
const S=Alt.orbase([8,9,2,4],0), Sd=Alt.orbase([8,9,2,4],1);
const N=Alt.orbase([8,1,2,4],0), Nd=Alt.orbase([8,1,2,4],1);
const x=vec(64,[19],[]), w=vec(64,[3,11,18,35],[1,2,9,26,33,34]);
const phi=vec(64,[11,19,25,26],[9,10,17,18,27]), v=vec(64,[11,25,27],[]);
const B=phi.map(t=>v.map(z=>z*t)), Dm=tr(B).map(r=>r.map(z=>-z));
const vp=(u,B)=>bmm([u],B)[0];
const Bx=vp(x,B), Dw=vp(w,Dm);
assert0(dot0(Bx,w)===1n&&dot0(Dw,x)===-1n,"direct signs");
const strict=(X,Y,A)=>no0(bmm(X.Q[1],A))&&eq0(bmm(A,Y.Q[1]),A)&&[0,2].every(j=>eq0(bmm(X.Q[j],A),bmm(A,Y.Q[j])));
assert0(strict(S,N,B)&&strict(Nd,Sd,Dm),"strict/frozen heads");
let newCarries=0;
for(const [X,Y,A]of [[S,N,B],[Nd,Sd,Dm]])for(const l of carried)
 for(const u of bmm(X.marks[l],A))for(const f of Y.ann[l]){assert0(!dot0(u,f),"direct carry");newCarries++;}
for(const [Y,u]of [[S,x],[Nd,w]])assert0(Y.ann[3].every(f=>!dot0(f,u))&&!vp(u,Y.Q[1]).some(Boolean),"natural kernel");
const negNat=bmm(Sd.marks[3],Sd.Q[1]),posNat=bmm(N.marks[3],N.Q[1]);
assert0(negNat.every(z=>!dot0(z,x))&&posNat.every(z=>!dot0(z,w)),"not literal quotient reads");
const K3=ker0(W.flatMap(l=>Sd.ann[l]).map(z=>Sd.marks[2].map(w=>dot0(w,z))),Sd.marks[2].length);
assert0(bmm(K3,Sd.marks[2]).every(z=>!dot0(z,x))&&WT.every(z=>!dot0(z,w))&&[[S,x],[Nd,w]].every(([Y,z])=>W.some(l=>Y.ann[l].some(f=>dot0(f,z)!==0n))),"W separation");
assert0(Q.nodes[4].a===1&&OW.allSixPerQuarter[0].join()==="4,3","OR3 slot");
const Cm=Array.from({length:64},()=>Array(type[4].n).fill(0n));
for(const [i,row]of OW.infos[0].rows)for(const [j,z]of row)Cm[i][j]=BigInt(z);
assert0(no0([vp(x,Cm)])&&no0([in8([[0,w]])]),"old mediated input not zero");
const Y8=first8.map(in8), sol=Y8.map(v=>Z.pre(v));
assert0(sol.every((v,i)=>eq0(bmm([v],Q.Z),[Y8[i]])),"old exact solve");
const raw=(v,s)=>Q.nodes.map(I=>bmm([v.slice(I[s],I[s]+(s==="p"?I.r:I.h))],s==="p"?Z.P[I.a]:Z.X[I.a])[0]);
const pl=sol.map(v=>raw(v,"p")), yl=Y8.map(v=>raw(v,"x"));
const F8=pl.map(p=>yl.map(y=>p.reduce((r,z,i)=>z.length&&y[R.mate(i)].length?r+dot0(z,y[R.mate(i)]):r,0n)));
const ex=["0,1,0,0,0,395,0,103","-1,0,5,0,-4,-10799,34,-4305","0,-5,0,1,0,-160,0,-708","0,0,-1,0,-1,10231,10,-2030","0,4,0,1,0,3396,0,219","-395,10799,160,-10231,-3396,0,9517,1474737","0,-34,0,-10,0,-9517,0,-1571","-103,4305,708,2030,-219,-1474737,1571,0"];
assert0(F8.every((r,i)=>r.join()===ex[i]),"old F8 changed");
const border10=first8.map(t=>[-t.reduce((s,[k,z])=>s+(k===0?dot0(z,Bx):0n),0n),0n]);
const F10=F8.map((r,i)=>r.concat(border10[i])).concat([border10.map(r=>-r[0]).concat([0n,1n]),border10.map(r=>-r[1]).concat([-1n,0n])]);
const inv10=signedDetAdj(F8), clear10=bId(10), Q0=bmm(inv10.adj,border10);
for(let i=0;i<8;i++)for(let j=0;j<2;j++)clear10[i][8+j]=-Q0[i][j];
const tidy=bmm(bmm(tr(clear10),F10),clear10), want=F8.map(r=>r.concat(0n,0n)).concat([Array(8).fill(0n).concat(0n,1n),Array(8).fill(0n).concat(-1n,0n)]);
const det10=signedDetAdj(F10).det;
assert0(inv10.det===1n&&det10===1n&&eq0(tidy,want)&&newCarries===12416,"direct 10-axis pivot");
const L1=ker0(tr(M.Q[1]).concat(M.C[3]),64), L3=ker0(tr(S.Q[1]).concat(S.ann[3]),64);
assert0(L1.length===33&&L3.length===33,"literal natural defects");
const n3=[smith0(bmm(S.marks[3],S.Q[1])),smith0(bmm(Sd.marks[3],Sd.Q[1]))];
assert0(n3[0].length===15&&n3[1].length===16&&n3.flat().every(x=>x==="1"),"natural OR3 images not split");
const u3=vec(64,[28,29,30,31],[24]), f3=vec(64,[28],[12,20]), t3=vec(44,[1,5,9,13],[]);
const donors=OW.allSixPerQuarter.map(z=>z[0]);
assert0(donors.join()==="4,5,6,7,10,11","wrong charged donor slots");
const Y3=donors.map(i=>{
 const rule=OW.infos[Q.nodes[i].a===1?0:1], C=Array.from({length:64},()=>Array(type[i].n).fill(0n));
 for(const [j,z]of rule.rows)for(const [k,a]of z)C[j][k]=BigInt(a);
 assert0(eq0(C,f3.map(a=>t3.map(b=>a*b))),"old OR3 input does not factor");
 const I=Q.nodes[i]; return pad0(I.x,icoords(big(type[i].M[2]),type[i].n)(vp(u3,C)),456);
});
assert0(!vp(u3,S.Q[1]).some(Boolean)&&S.ann[3].every(z=>!dot0(z,u3))&&dot0(u3,f3)===1n&&dot0(u3,phi)===0n&&dot0(x,f3)===0n&&dot0(x,phi)===1n&&dot0(w,v)===1n,"nonprimitive compressed defect/plane");
const Yfull=physical.flatMap((_,i)=>L1.map(v=>in8([[i,v]]))).concat(Y3);
const pFull=Yfull.map(v=>Z.pre(v));
assert0(pFull.every((p,i)=>eq0(bmm([p],Q.Z),[Yfull[i]])),"full basis solve not exact");
const pr=pFull.map(p=>raw(p,"p")), yr=Yfull.map(y=>raw(y,"x"));
const readPair=(p,y)=>p.reduce((r,z,i)=>z.length&&y[R.mate(i)].length?r+dot0(z,y[R.mate(i)]):r,0n);
const Gfull=pr.map(p=>yr.map(y=>readPair(p,y))), Efull=pl.map(p=>yr.map(y=>readPair(p,y)));
const corr=bmm(bmm(tr(Efull),inv10.adj),Efull);
assert0(Gfull.every((r,i)=>r.every((x,j)=>x+corr[i][j]===0n)),"residual on full reduced generators");

const [KR]=readAdditionalClean(D,[[1,7,8,2]]);
const kg=[0,1].map(s=>{const t=getRaw(KR,s);return {Q:t.Q.map(big),marks:t.M,ann:t.A};});
const pK=vec(96,[67],[75]), xK=vec(96,[67],[]), w3=vec(64,[19],[]);
const HB=pK.map(a=>phi.map(b=>a*b)), HM=tr(HB).map(r=>r.map(a=>-a));
let kCarry=0;
for(const [X,Y,B]of [[kg[0],Sd,HB],[S,kg[1],HM]]){
 assert0(strict(X,Y,B),'strict K/OR3 companions');
 for(const l of carried)for(const z of bmm(big(X.marks[l]),B))for(const f of big(Y.ann[l])){assert0(!dot0(z,f),'K/OR3 carry');kCarry++;}
}
assert0(kCarry===12288&&dot0(vp(xK,HB),w3)===1n&&dot0(vp(w3,HM),xK)===-1n,'direct signs');
for(const [X,Y,z] of [[kg[0],kg[1],xK],[S,Sd,w3]]){
 assert0(no0([vp(z,X.Q[1])])&&big(X.ann[3]).every(v=>!dot0(v,z)),'natural source kernel');
 const YN=bmm(big(Y.marks[3]),Y.Q[1]);
 assert0(smith0(YN).every(a=>a==='1')&&YN.every(v=>!dot0(v,z)),'opposite natural cokernel');
 const h=hermiteRows(big(Y.marks[2]),Y.Q[1].length,false), y2=h.R.slice(0,h.d);
 const d=W.flatMap(l=>Y.ann[l]).map(v=>y2.map(r=>dot0(r,v.map(BigInt))));
 assert0(smith0(d).every(a=>a==='1')&&bmm(ker0(d,y2.length),y2).every(v=>!dot0(v,z)),'opposite literal W quotient');
}
assert0(donors[1]===5&&donors[0]===4&&Q.nodes[donors[1]].a===1&&dot0(w3,f3)===0n,'wrong live OR3 donor or old input');
const F10i=signedDetAdj(F10);
assert0(F10i.det===1n&&eq0(F10i.adj,tr(F10i.adj).map(r=>r.map(a=>-a))),'old inverse not integral alternating');


const stock5=chooseKCosets(E,D,5);
assert0(stock5.solved===288&&stock5.complement===480&&stock5.available===24&&stock5.quarters.every(q=>q.length===5),'wrong charged K allocation');
const rawK=getRaw(KR,1), ks=integerRaw(Q.T.concat(rawK));
const hom=Q.T.map((T,i)=>{const s=ks.system(i,8);return {bar:s.J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>({f,v,quot:[]})))),ms:components(s).flatMap(c=>exactKernelPart(c).B)};});
assert0(hom.map(r=>r.ms.length).join()==='233,51,233,51,558,0,112,288','K modes');
const gm={LA:Q.nodes.map(()=>[]),hom,Y:{drop:[]},donor:rawK,T:Q.T,nodes:Q.nodes};
const all=[1040770205,634154587,4223375785,3080044039,3260963085].map(s=>fromSeed(gm,s));
const kk=Alt.basis(big(kg[0].marks[3]),96), aa=Alt.nullspace(tr(M.Q[1]).concat(M.C[3]),64);
assert0(kk.length===32&&aa.length===33&&no0(kg[0].Q[1]),'whole K defect');
const kl=type.map(t=>icoords(big(t.M[2]),t.n));
const tup=(y,F=0n,G=0n,P=0n,H=0n)=>y.concat(F,G,P,H);
const z=Array(456).fill(0n);
const D0=physical.flatMap((_,i)=>aa.map(u=>tup(in8([[i,u]]),0n,i===0?dot0(u,v):0n))).concat(Y3.map(y=>tup(y)),[tup(z,1n),tup(z,0n,0n,0n,1n)]);
const DK=all.map((r,j)=>kk.map(u=>{const y=z.slice();for(const {slot,A} of r.blocks){const i=R.mate(slot), I=Q.nodes[i], v=kl[i](A.map(r=>-dot0(u,r)));v.forEach((v,k)=>y[I.x+k]+=v);}return tup(y,0n,0n,j===0?dot0(u,pK):0n,0n);}));
const allRows=D0.concat(...DK), yin=allRows.map(r=>r.slice(0,456)), pKout=yin.map(z=>Z.pre(z));
assert0(pKout.every((r,i)=>eq0(bmm([r],Q.Z),[yin[i]])),'exact inverse');
const rr=pKout.map(z=>raw(z,'p')), tt=yin.map(z=>raw(z,'x'));
const GG=rr.map((r,i)=>tt.map((s,j)=>readPair(r,s)+allRows[i][456]*allRows[j][457]-allRows[i][457]*allRows[j][456]+allRows[i][458]*allRows[j][459]-allRows[i][459]*allRows[j][458]));
assert0(GG.every((row,i)=>row.every((v,j)=>v===-GG[j][i])),'K full form not alternating');
function altSM(A){
 const n=A.length,M=A.map(r=>r.slice()), out=[], absK=x=>x<0n?-x:x;
 const sw=(i,j)=>{if(i===j)return;[M[i],M[j]]=[M[j],M[i]];for(const r of M)[r[i],r[j]]=[r[j],r[i]];};
 const ad=(i,j,a)=>{if(!a)return;for(let t=0;t<n;t++)M[i][t]+=a*M[j][t];for(let t=0;t<n;t++)M[t][i]+=a*M[t][j];};
 for(let k=0;k+1<n;k+=2){
  let x=-1,y=-1,b=0n; search:for(let i=k;i<n;i++)for(let j=i+1;j<n;j++)if(M[i][j]){const z=absK(M[i][j]);if(!b||z<b){b=z;x=i;y=j;}if(b===1n)break search;}
  if(x<0)break;sw(k,x);sw(k+1,y);
  again:for(;;){const d=M[k][k+1];
   for(let j=k+2;j<n;j++){
    if(M[k][j]){ad(j,k+1,-M[k][j]/d);if(M[k][j]){sw(k+1,j);continue again;}}
    if(M[k+1][j]){ad(j,k,M[k+1][j]/d);if(M[k+1][j]){sw(k,j);continue again;}}
   }
   for(let i=k+2;i<n;i++)for(let j=i+1;j<n;j++)if(M[i][j]%d){ad(k,i,1n);continue again;}
   out.push(absK(d));break;
  }
 }
 assert0(out.every((x,j)=>j===0||!(x%out[j-1]))&&M.every((r,i)=>r.every((x,j)=>!x||(i^1)===j)),'alternating diagonal residue');return out;
}
const profiles=[[0],[1],[0,1],[0,1,2],[0,1,2,3],[0,1,2,3,4]].map((J,j)=>{
 const indices=Array.from({length:107},(_,i)=>i).concat(J.flatMap(k=>Array.from({length:32},(_,i)=>107+32*k+i)));
 const A=indices.map(i=>indices.map(l=>GG[i][l]));
 if(j===1){const h=indices.indexOf(106);assert0(A[h].every(x=>!x),'second-alone direct line retained');}
 const factors=altSM(A), units=2*factors.length;
 assert0(factors.every(x=>x===1n)&&units===[44,42,56,68,80,92][j],'wrong K full Smith profile');
 return {copies:J,units,zeros:297+32*J.length-units};
});


const markedProfiles=(()=>{
const O=[{Q:P.A,marks:P.M,ann:P.C},Sd,kg[1]], T=[aa,Alt.nullspace(tr(S.Q[1]).concat(S.ann[3]),64),kk];
const lists={W:[[4,9,12]],U:[[1,5,13]],M:[[1,4,5,9,12,13]],UW:[[4,9,12],[1,5,13]]};
function markSpan(A,n){const h=hermiteRows(A,n,false);return h.R.slice(0,h.d);}
function readBasis(j,key){
 const X=O[j],n=X.Q[1].length,B=markSpan(big(X.marks[2]),n),c=icoords(B,n);
 const C=lists[key].flatMap(L=>{
  const E=L.flatMap(l=>X.ann[l]).map(v=>B.map(r=>dot0(r,v.map(BigInt))));
  assert0(smith0(E).every(v=>v==='1'),'literal cut does not split');
  return ker0(E,B.length);
 });
 const Nmark=bmm(big(X.marks[3]),X.Q[1]).map(c), D=markSpan(Nmark.concat(C),B.length);
 assert0(smith0(D).every(v=>v==='1'),'true opposite marked cokernel not split');
 const Cdim=markSpan(C,B.length).length, K=ker0(bmm(C,B).map(r=>T[j].map(z=>dot0(z,r))),T[j].length), Kraw=bmm(K,T[j]);
 assert0(K.length===B.length-D.length,'not full reader dual');
 return {Cdim,K,Kraw};
}
const rrMarks=Object.fromEntries(Object.keys(lists).map(key=>[key,O.map((_,j)=>readBasis(j,key))]));
const expectReader={W:[31,33,13],U:[33,18,17],M:[33,33,22],UW:[31,18,8]};
const expectCut={W:[2,0,35],U:[0,16,25],M:[0,0,12],UW:[2,16,48]};
for(const k of Object.keys(lists)){
 assert0(rrMarks[k].map(a=>a.K.length).join()===expectReader[k].join()&&rrMarks[k].map(a=>a.Cdim).join()===expectCut[k].join(),'wrong reader/cut dimensions');
}
const layouts=Object.keys(lists).map(k=>[k,Array(3).fill(k),Array(6).fill(k),Array(5).fill(k)]);
layouts.push(['mixed',['W','UW','U'],['U','W','UW','M','W','U'],['UW','W','U','M','W']]);
const receipts=layouts.map(([label, ...byType],j)=>{
 const H=byType.flatMap((perType,t)=>perType.flatMap((key,i)=>{
  const {K,Kraw}=rrMarks[key][t];
  return K.map((row,k)=>{
   const w=Array(GG.length).fill(0n);
   if(t===0)row.forEach((v,z)=>w[33*i+z]=v);
   if(t===1){w[99+i]=dot0(Kraw[k],f3);if(i<2)w[105+i]=dot0(Kraw[k],phi);}
   if(t===2)row.forEach((v,z)=>w[107+32*i+z]=v);
   return w;
  });
 }));
 const form=bmm(bmm(H,GG),tr(H)), S=altSM(form), units=2*S.length;
 const witness=[[28,328],[70,222],[88,319],[24,217],[50,271]][j];
 assert0(S.every(x=>x===1n)&&units===witness[0]&&H.length-units===witness[1],'wrong marked profile');
 return {label,units,zeros:H.length-units};
});
const caught=vec(64,[7,31],[1,6,25,30]), projected=vec(64,[31],[25,30]), killer=vec(64,[1],[9,25,41,57]);
assert0(big(M.C[3]).every(r=>!dot0(r,caught))&&no0([vp(caught,M.Q[1])])&&eq0([vp(caught,M.Q[0])],[projected])&&dot0(projected,killer)===1n,'hostile physical sector witness');


const stable = O.map((X,j)=>{
 const n=X.Q[1].length,I=bId(n),B=markSpan(big(X.marks[2]),n),xc=icoords(B,n);
 const cutRows=lists.UW.flatMap(L=>{
  const E=L.flatMap(l=>X.ann[l]).map(v=>B.map(r=>dot0(r,v.map(BigInt))));
  assert0(smith0(E).every(v=>v==='1'),'literal opposite cut not split');
  return bmm(ker0(E,B.length),B);
 });
 const seeds=bmm(big(X.marks[3]),X.Q[1]).concat(cutRows),a=X.Q[0],d=X.Q[2];
 assert0(eq0(bmm(a,d),bmm(d,a))&&eq0(bmm(a,a),a)&&eq0(bmm(d,d),d),'opposite heads not commuting idempotents');
 const C=markSpan([I,a,d,bmm(a,d)].flatMap(e=>bmm(seeds,e)),n);
 const sf=smith0(C.map(xc)).filter(x=>x!=='1');
 assert0(sf.join()===(j===1?'2,2':''),'closure torsion');
 const A=rrMarks.UW[j].Kraw,E=C.map(c=>A.map(u=>dot0(c,u))),D=bmm(ker0(E,A.length),A);
 assert0(D.length===[25,16,2][j]&&smith0(D).every(x=>x==='1'),'maximal integral domain');
 if(j===1){
  const testers=[vec(64,[23,31,39,44,45,46],[]),vec(64,[21,29,37,45],[])];
  assert0(testers.every(r=>no0([vp(r,S.Q[1]).map(z=>z%2n)])&&S.ann[3].concat(C).every(c=>dot0(r,c)%2n===0n)&&dot0(r,f3)===0n&&dot0(r,phi)===0n),'extra readers not radical');
  assert0(smith0(D.concat(testers)).filter(x=>BigInt(x)%2n===1n).length===18,'extra readers dependent');
 }
 return {D,K:D.map(icoords(T[j],n)),sf,C};
});
const QH=[3,6,5].flatMap((num,t)=>Array.from({length:num},(_,i)=>stable[t].K.map((row,k)=>{
 const w=Array(GG.length).fill(0n);
 if(t===0)row.forEach((v,z)=>w[33*i+z]=v);
 if(t===1){const raw=stable[t].D[k];w[99+i]=dot0(raw,f3);if(i<2)w[105+i]=dot0(raw,phi);}
 if(t===2)row.forEach((v,z)=>w[107+32*i+z]=v);
 return w;
})).flat());
const stableForm=bmm(bmm(QH,GG),tr(QH)), stableFactors=altSM(stableForm).map(String);
assert0(QH.length===181&&stableFactors.join()==='1,1,1,1,1,1,1,7','wrong stable form');
receipts.push({label:'UW-head-stable',rank:181,congruenceFactors:stableFactors,zero:165,
 oppositeNonunits:stable.map(x=>x.sf),dyadicExtraRadical:12});


const oldNoOR3=[...Array.from({length:75},(_,i)=>i),...Array.from({length:10},(_,i)=>171+i)];
const restriction=idx=>idx.map(i=>idx.map(j=>stableForm[i][j]));
const lFactor=altSM(restriction(oldNoOR3)).map(String);
assert0(lFactor.join()==='1,7','wrong fixed OR1/ K restriction');
const oldReads=stable[1].D.map(r=>dot0(r,f3));
assert0(oldReads.some(x=>x===1n||x===-1n)&&stable[1].D.every(r=>dot0(r,phi)===0n),'old OR3 stable read is not split or has surviving phi');

const js=[8,28,34,59,79,95,111,127,143,159];
const LF=oldNoOR3.map(i=>js.map(j=>stableForm[i][j]));
assert0(signedDetAdj([8,28,34,53,58,59,75,76].map(i=>LF[i].slice(0,8))).det===-65256345840n,'frozen minor');
for(const [h,m,t] of [
 [[-428098,415455,-93474,2094510,-48468,-218106,896658,-411978,169638,-2011422],24234,[172,32,-97,-20,214,26,295,-56]],
 [[-636840,458208,20772,3115800,-3727997,1478274,1260168,-294847,1252090,-3748192],4039,[-932,-395,1046,-292,-1174,-625,1864,-146]]]){
 const w=LF.map(r=>dot0(r,h.map(BigInt)));
 assert0(w.slice(0,77).every(x=>!x)&&w.slice(77).join()===t.map(x=>m*x).join(),'frozen kernel');
}
const DL=stable[1].D, fL=DL.map(r=>dot0(r,f3));
assert0(fL[4]===1n&&fL[0]===0n&&stableForm.every(r=>Array.from({length:6},(_,j)=>DL.every((_,i)=>r[75+16*j+i]===r[79+16*j]*fL[i])).every(Boolean)),'old six reads');
assert0(stableForm.slice(75,171).every(r=>r.slice(75,171).every(x=>!x)),'old R-R');
const e82=vec(96,[82],[]), e83=vec(96,[83],[]);
assert0(stable[2].D[0].join()===e83.join()&&stable[2].D[1].join()===vec(96,[67],[]).join(),'literal K axes');
assert0(DL.every(r=>r.reduce((n,x)=>n+(x<0n?-x:x),0n)<=12n),'raw reader l1');
const cL=[[3,-1],[8,-2],[10,2],[11,1],[12,2],[13,2],[19,-1],[27,-1],[33,1]];
const tL=Sd.ann[13][3].map((x,i)=>BigInt(x)-2n*BigInt(Sd.ann[13][11][i]));
assert0(tL.every((x,i)=>x===cL.reduce((z,[j,m])=>z+BigInt(m)*BigInt(Sd.ann[12][j][i]),0n)),'common carry');
const vL=DL[0].map((x,i)=>x+2n*DL[4][i]), qL=vec(64,[3],[]);qL[24]=-2n;
assert0(vL.every((x,i)=>x===tL[i]-qL[i])&&no0(bmm(Sd.Q[0],tr([qL])))&&vp(e83,kg[0].Q[0]).join()===e83.join()&&big(kg[0].marks[12])[12].join()===e82.join()&&big(kg[0].marks[13])[14].join()===e83.map((x,i)=>x-e82[i]).join(),'literal witness');
const uL=[172n,-97n,214n,295n],wL=[-466n,523n,-587n,932n],minorsL=uL.flatMap((u,i)=>wL.slice(i+1).map((w,j)=>u*w-uL[i+1+j]*wL[i]));
const gL=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
assert0(minorsL.reduce(gL,0n)===1n&&minorsL.at(-1)===372613n&&509n*294n<372613n,'lattice saturation and shortest lower bound');
assert0(12*24<295&&295<=12*25,'raw integer peak lower bound');
receipts.push({label:'raw-height-obstruction',frozenRank:8,shortest:295,arbitraryFourKCorrectionPeakLower:25,ABShapesPeakSharp:590});

const deletion=[];
for(let mask=0;mask<32;mask++){
 const ix=Array.from({length:181},(_,i)=>i).filter(i=>i<171||!(mask&(1<<Math.floor((i-171)/2))));
 const s=altSM(restriction(ix)).map(String), k=Array.from({length:5},(_,i)=>i).filter(i=>mask&(1<<i));
 const mod7=s.filter(x=>BigInt(x)%7n!==0n).length;
 const expected=[[8,7],[8,7],[8,7],[8,7],[6,6],[4,4]][k.length];
 assert0(s.length===expected[0]&&mod7===expected[1],'wrong exact subset deletion');
 deletion.push({drop:k,rank:2*s.length,factors:s});
}
receipts.push({label:'prime-seven-K-deletions',OR1andKFactors:lFactor,primitiveOR3:oldReads.map(String),deletion});


const hf=vec(96,[67,79],[]), hv=vec(64,[25,26,43,51],[27,41,42,49,50]);
hv[33]=2n;hv[34]=2n;hv[35]=-2n;
const hB=hf.map(v=>hv.map(w=>v*w)), hM=tr(hB).map(r=>r.map(z=>-z));
let hC=0;
for(const [X,Y,B]of [[kg[0],Sd,hB],[S,kg[1],hM]]){
 assert0(strict(X,Y,B),'hostile raw strict/heads');
 for(const l of carried)for(const z of bmm(big(X.marks[l]),B))for(const f of big(Y.ann[l])){assert0(!dot0(z,f),'hostile actual carry');hC++;}
}
assert0(hC===12288,'hostile carries');
const b2=[vec(64,[23,31,39,44,45,46],[]),vec(64,[21,29,37,45],[])];
assert0(b2.every(z=>dot0(z,hv)===0n),'dyadic tester touched');
const hform=stableForm.map(r=>r.slice());
for(let i=0;i<2;i++)for(let j=0;j<16;j++){
 const z=dot0(stable[2].D[i],hf)*dot0(stable[1].D[j],hv);
 hform[171+i][75+j]+=z;hform[75+j][171+i]-=z;
}
const hfactors=altSM(hform).map(String);
assert0(hfactors.join()===Array(8).fill('1').concat('14').join(),'wrong hostile Smith');
receipts.push({label:'prime-seven-hostile-K1-OR3',carry:hC,factors:hfactors,dyadicTesterRead:'0'});


const A83=vec(64,[10,14,18,22,28],[12,20,26,30]);
const A91=vec(64,[10,12,14,18,20,22],[26,28,30]);
for(const i of [8,9,16,17])A91[i]=2n; for(const i of [24,25])A91[i]=-2n;
const A95=vec(64,[],[]);A95[12]=A95[20]=2n;A95[28]=-2n;
const b=vec(64,[14,22,26,28],[10,12,18,20,30]);
const BA=Array.from({length:96},(_,i)=>i===83?A83:i===91?A91:i===95?A95:vec(64,[],[]));
const BB=Array.from({length:96},(_,i)=>i===67||i===79?b:vec(64,[],[]));
const a=[0,172,-97,214,295], c0=[0,-48,30,-39,84], c4=[0,-16,10,-13,28];
const z2=[vec(64,[23,31,39,44,45,46],[]),vec(64,[21,29,37,45],[])];
const Hfix=stableForm.map(r=>r.slice()); let checks=0, peak=0n;
for(let i=1;i<5;i++)for(const j of [0,4]){
 const N=BA.map((r,k)=>r.map((v,l)=>BigInt(j===0?a[i]:0)*v+BigInt((j===0?c0:c4)[i])*BB[k][l]));
 for(const v of N.flat())if((v<0n?-v:v)>peak)peak=v<0n?-v:v;
 const Nm=tr(N).map(r=>r.map(z=>-z));
 assert0(z2.every(z=>no0([vp(z,Nm)])),'dyadic inputs no longer radical');
 for(const [X,Y,Br]of [[kg[0],Sd,N],[S,kg[1],Nm]]){
  assert0(strict(X,Y,Br),'actual heads not retained');
  for(const l of carried)for(const u of bmm(big(X.marks[l]),Br))for(const f of big(Y.ann[l])){assert0(!dot0(u,f),'four-copy carry');checks++;}
 }
 for(let k=0;k<2;k++)for(let l=0;l<16;l++){
  const s=171+2*i+k, t=75+16*j+l;
  const v=dot0(vp(stable[2].D[k],N),stable[1].D[l]); Hfix[s][t]+=v;Hfix[t][s]-=v;
 }
}
const fixFactors=altSM(Hfix).map(String);
assert0(checks===98304&&peak===590n&&fixFactors.join()===Array(8).fill('1').join(),'wrong four-copy repair');
receipts.push({label:'prime-seven-four-copy-repair',checks,peak:String(peak),factors:fixFactors,zero:165,dyadicExtraRadical:12});
const ps22=v=>v.length?v.flatMap((x,j)=>ps22(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
const go22=(p,l)=>p.reduce((s,x,j)=>s^(l&(1<<j)?x:0),0), F22=[8,9,2,4];
const ex22=['0,0','2,194','6,-344','8,-428','12,194','14,-590'];
const st22=stock5.quarters.flat(), cf22=stable[1].D.map(r=>dot0(r,f3));
assert0(cf22[4]===1n&&cf22[6]===0n&&stable[2].D[0].join()===vec(96,[83],[]).join(),'literal witness');
for(let r=171;r<173;r++)for(let j=0;j<6;j++)for(let t=0;t<16;t++)assert0(Hfix[r][75+16*j+t]===cf22[t]*Hfix[r][79+16*j],'first K new cross');
const ord22=M=>M.map(r=>r.join()).sort().join(';'), ran22=(X,l)=>markSpan(big(X.marks[l]),64).length;
assert0(ran22(S,1)===15&&ran22(Sd,1)===49,'source OR3 A1');
const got22=[], count22=[0];
for(const p of ps22([1,2,4,8])){
 const F=F22.map(x=>go22(p,x)), X=Alt.orbase(F,0), Y=Alt.orbase(F,1);
 if(p[3]!==8){
  const n=F.reduce((s,v,j)=>s+((v&8)?1<<j:0),0);
  assert0([2,4,8].includes(n)&&ran22(X,1)===48&&ran22(Y,1)===16,'wrong native pole test');count22[0]++;continue;
 }
 const j22=i=>8*go22(p,i>>3)+go22(p,i&7);
 const push22=r=>{const t=Array(64).fill(0n);r.forEach((v,i)=>t[j22(i)]=v);return t;};
 for(const [O,T] of [[S,X],[Sd,Y]]){
  for(let l=1;l<16;l++)assert0(ord22(big(O.marks[l]).map(push22))===ord22(big(T.marks[l])),'literal signed marks');
  for(let h=0;h<3;h++)for(let i=0;i<64;i++)assert0(push22(O.Q[h][i]).join()===T.Q[h][j22(i)].join(),'literal heads');
 }
 const k=st22.findIndex(z=>z.p.join()===p.join()), i=k%5;
 assert0(k>=0&&ord22(KR.frames.map(f=>f.map(l=>go22(p,l))))===ord22(KR.frames.map(f=>f.map(l=>go22(st22[k].p,l)))),'native K packet');
 const w=Hfix[171+2*i][81];assert0(w===-2n*BigInt(a[i])&&(k===0||w%7n!==0n),'exact cross witness');got22.push([k,w].join());
 if(k===2){
  const pp=stable[1].D.map(push22), z=z2.map(push22), pv=[vec(64,[12,36],[44]),vec(64,[33,36],[37])].map(push22);
  const rk=M=>smith0(M).filter(x=>BigInt(x)%2n===1n).length;
  assert0(rk(pp)===16&&rk(pp.concat(z))===18&&rk(pp.concat(z2))===16,'dyadic reset erases quotient flags');
  assert0(z.every((r,i)=>pv.every((v,j)=>dot0(r,v)===-BigInt(i===j)))&&z2.every(r=>pv.every(v=>dot0(r,v)===0n)),'dyadic literal flags');
  const d=push22(stable[1].D[6]);assert0(dot0(d,push22(f3))===0n&&dot0(d,f3)===1n,'hostile old f3 reset');
 }
}
assert0(got22.join(';')===ex22.join(';')&&count22[0]===18,'complete site census');
receipts.push({label:'raw-typed-alphabet-test',poleFixing:got22,poleMoving:count22[0]});

const obs=[vec(64,[12,36],[44]),vec(64,[33,36],[37])];
const src=[vec(64,[12,14,36,38,42],[10,34,44,46]),
 vec(64,[11,12,26,29,35,36,51,52],[10,13,27,28,34,37,50,53])];
const cb=icoords(markSpan(big(Sd.marks[2]),64),64);
for(let i=0;i<2;i++){
 cb(src[i]);cb(obs[i]);
 assert0([1,5,13].every(l=>Sd.ann[l].every(w=>!dot0(src[i],w))), 'actual U');
 assert0(eq0([vp(src[i],Sd.Q[2])],[obs[i].map(x=>2n*x)]),'actual fourth head certificate');
 assert0(z2.every((w,j)=>dot0(w,obs[i])===-(BigInt(i===j))),'literal tester read');
 assert0(!dot0(z2[i],f3)&&!dot0(z2[i],phi)&&[A83,A91,A95,b].every(v=>!dot0(z2[i],v)),'probe tester is not radical for the actual return');
}
const rawA=tr(S.Q[1]).concat(S.ann[3],stable[1].C);
function obsLogImage(A,h){
 const q=1n<<BigInt(h), rem=x=>(x%q+q)%q, B=A.map(r=>r.map(rem));
 const m=B.length,n=B[0].length;
 const val=x=>{if(!x)return h;let j=0;while(!(x&1n)){j++;x>>=1n;}return j;};
 const inv=x=>{let a=q,b=x,c=0n,d=1n;while(b){let u=a/b;[a,b]=[b,a-u*b];[c,d]=[d,c-u*d];}assert0(a===1n,'unit');return rem(c);};
 let out=0;
 for(let k=0;k<Math.min(m,n);k++){
  let b=h,i0=-1,j0=-1;
  scan:for(let i=k;i<m;i++)for(let j=k;j<n;j++){let v=val(B[i][j]);if(v<b){b=v;i0=i;j0=j;if(!b)break scan;}}
  if(i0<0)break;
  [B[i0],B[k]]=[B[k],B[i0]];
  for(let i=k;i<m;i++)[B[i][j0],B[i][k]]=[B[i][k],B[i][j0]];
  const d=1n<<BigInt(b), unit=inv(B[k][k]/d);
  for(let j=k;j<n;j++)B[k][j]=rem(B[k][j]*unit);
  for(let i=k+1;i<m;i++){assert0(B[i][k]%d===0n,'minimum pivot');let u=B[i][k]/d;if(u)for(let j=k+1;j<n;j++)B[i][j]=rem(B[i][j]-u*B[k][j]);}
  out+=h-b; // implicit right-column clearing does not change trailing block
 }
 return out;
}
const ppChecks=[];let depthPairs=0;
for(let h=1;h<=7;h++){
 const rank=obsLogImage(rawA,h),floor=1n<<BigInt(h-1),q=2n*floor;
 assert0(64*h-rank===16*h+2&&obsLogImage(rawA.concat(obs),h)-rank===2,'actual native observed image');
 const vals=new Set;
 for(let t=0;t<4;t++){
  const r=z2[0].map((x,i)=>floor*(BigInt(t&1)*x+BigInt(t>>1)*z2[1][i]));
  assert0(rawA.every(v=>dot0(v,r)%q===0n),'actual finite witness');
  vals.add(obs.map(v=>String((dot0(v,r)%q+q)%q)).join());
 }
 assert0(vals.size===4,'all values attained');
 for(let k=1;k<h;k++){
  const sc=1n<<BigInt(h-k), step=1n<<BigInt(k);
  assert0(obsLogImage(rawA.concat(obs.map(r=>r.map(x=>sc*x))),h)===rank,'no direct reduced observations');
  const inputs=rawA.map(r=>r.map(x=>sc*x).concat([0n,0n]));
  const out=obs.map((r,j)=>r.concat(j?[0n,step]:[step,0n]));
  assert0(obsLogImage(inputs.concat(out),h)-obsLogImage(inputs,h)===2*(h-k+1),'whole pp pullback');
  depthPairs++;
 }
 ppChecks.push({h, kernel:64*h-rank, observation:2, separateCopies:vals.size**2, identicalReceiver:vals.size});
}
receipts.push({label:'dyadic-pp-observation',depthPairs,ppChecks});


return receipts;
})();
return {oldCarries:carries,newCarries,kCarry,stock5,profiles,markedProfiles,selected12:{units:12,zeros:286},groups:donors,reducedGenerators:Yfull.length,frozenOldResidual:0,selected:{units:10,zeros:122},allOR1andOR3:{units:10,zeros:287}};
`;
const got=new Function("E","D","data","OW",code+work)(
 read("exceptional-graph-coordinate-fourth-head-unit.js"),
 read("degree-one-clean-orbit-fourth-head-unit.js"),
 JSON.parse(read("eight-donor-complementary-transpose.json")),OW
);
console.log(JSON.stringify(got,null,2));
