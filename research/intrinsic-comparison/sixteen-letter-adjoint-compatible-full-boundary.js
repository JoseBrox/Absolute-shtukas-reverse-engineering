#!/usr/bin/env node
"use strict";
// args: original OR3-extension-check.js, original max9 five-K checker,
// fresh-K-max11-probe-core.js, raw-E.js, raw-clean.js, max11-data.json,
// retuned-scalar-panel.json, original-OR12.json, original-OR3.json, new-panel.json
// optional: exact raw index and raw cache chunks 0,1,2.
const fs=require("node:fs");
const [c,k5,work,E,G,A,p,o,w,addS,idx,...chunks]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
let s;new Function("Function",c.split("\n").find(x=>x.startsWith("const f=")))(function(...r){s=r.at(-1)});
const a=s.indexOf(' snap("pre");const n0=counts();orBlock'), b=s.indexOf(' const show=a=>',a);
if(a<0||b<0)throw Error("wrong corrected original OR3 extension source");
const logic=' orBlock("Or3",OR3(),OW,receivers);\n for(const z of additions)for(const [k,L]of Ls.entries())if(L.some(l=>z.m.includes(l)))output(k,z.i,sparse(Q.T[Q.nodes[z.i].a].n,z.v));\n return {Q,B,pre:cutPre,oldO:out,P};\n';
s=(s.slice(0,a)+logic+s.slice(b))
 .replace("const cutPre=cuts.slice(0,2).map(c=>c.target.map(c.pre));","const cutPre=cuts.map((c,k)=>k===1?[]:c.target.map(c.pre));")
 .replace("out=Ls.slice(0,2).map","out=Ls.map")
 .replace("Ls.slice(0,2).map(l=>hermiteRows","Ls.map(l=>hermiteRows")
 .replace("Ls.slice(0,2).entries()","Ls.entries()")
 .replace("if(k<2&&L.some","if(L.some")
 .replace("if(v.every(z=>!z))return;","if(k===1||v.every(z=>!z))return;")
 .replace("function input(k,i,v){","function input(k,i,v){return;");
if(idx&&chunks.length!==3)throw Error("expected three exact raw chunks");
const v=new Function("E","D","data","idx","encoded","panel","O","OW","additions",s)(E,G,JSON.parse(A),idx?JSON.parse(idx):null,chunks.join(""),JSON.parse(p),JSON.parse(o),JSON.parse(w),JSON.parse(addS));
const lib=k5.slice(0,k5.lastIndexOf('const fs=require("node:fs")'));
const r=new Function("D","v","emit",lib+"\n"+work)(G,v,()=>{});
const allocation=new Function("E","D",lib+"\nreturn chooseKCosets(E,D,5);")(E,G);
if(r.targetWidth!==71||r.rawReceipt.length!==5||r.rawReceipt.some(o=>o.checks!==63936)||r.ans[3].U.at(-1)!=="102335"||r.ans[3].M.at(-1)!=="102335"||r.ans[4].U.length!==38||r.ans[4].M.length!==26||!r.ans[4].U.concat(r.ans[4].M).every(x=>x==="1")||allocation.available!==24||allocation.complement!==480)throw Error("wrong max11 primitive K-extension receipt");
console.log(JSON.stringify({...r,allocation},null,2));
