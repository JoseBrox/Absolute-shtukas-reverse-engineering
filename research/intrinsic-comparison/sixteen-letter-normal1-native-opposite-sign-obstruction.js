"use strict";
const fs=require("node:fs"),path=require("node:path"),{createHash}=require("node:crypto");
const dir=process.argv[2]||".";
const raw=fs.readFileSync(path.join(dir,"sixteen-letter-adjoint-compatible-W-incoming-extension.js"));
if(createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex")!=="a1d3e2fd903900e747899e2a2607750f5d7c286e")throw Error("wrong pinned comb source");
const source=raw.toString("utf8"),lo=source.indexOf("const ck="),hi=source.indexOf("const {T,G,M,order,mate}=R");
if(lo<0||hi<=lo)throw Error("missing pinned OR definitions");
const work=String.raw`
const F0=[8,1,2,4], S=orbase(F0,1), T=orbase(F0,0);
const dotSupports=v=>v.flatMap((x,i)=>x?[[i,x]]:[]);
const I64=one(64), sectors=[];
let n=0;
for(const a of [0,1])for(const b of [0,1]){
 const sel=(X,k,e)=>e?X.Q[k]:minus(I64,X.Q[k]);
 const dom=mm(minus(I64,S.Q[1]),mm(sel(S,0,a),sel(S,2,b)));
 const cod=mm(T.Q[1],mm(sel(T,0,a),sel(T,2,b)));
 const F=basis(tr(dom),64), V=basis(cod,64);
 ck(F.length===Number(dom.reduce((s,r,i)=>s+r[i],0n))&&V.length===Number(cod.reduce((s,r,i)=>s+r[i],0n)),"wrong projector basis rank");
 sectors.push({F,V,offset:n});n+=F.length*V.length;
}
const lhs=S.marks[13].map(u=>sectors.map(({F})=>dotSupports(F.map(v=>dot(u,v)))));
const rhs=T.ann[13].map(w=>sectors.map(({V})=>dotSupports(V.map(v=>dot(v,w)))));
const seen=new Set(), equations=[];
for(const u of lhs)for(const w of rhs){
 const row=[];
 for(const [k,{V,offset}]of sectors.entries())
  for(const [i,x]of u[k])for(const [j,y]of w[k])row.push([offset+i*V.length+j,x*y]);
 if(!row.length)continue;
 const z=row[0][1]>0n?row:row.map(([i,x])=>[i,-x]), key=z.flat().join();
 if(seen.has(key))continue;
 seen.add(key);const eq=Array(n).fill(0n);
 for(const [i,x]of z)eq[i]=x;
 equations.push(eq);
}
const src=sectors.map(t=>t.F.length), dst=sectors.map(t=>t.V.length), unitPivots=units(equations,n).k;
ck(src.join()==="4,4,32,8"&&dst.join()==="8,32,4,4"&&n===320&&lhs.length*rhs.length===2401&&equations.length===985&&unitPivots===n,"wrong A13 certificate");
return {testedLabel:13,src,dst,parameters:n,rawPairings:lhs.length*rhs.length,uniqueEquations:equations.length,unitPivots};
`;
console.log(JSON.stringify(new Function(source.slice(lo,hi)+work)()));
