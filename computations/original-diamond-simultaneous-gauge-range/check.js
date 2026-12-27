"use strict";
// Input: five unmodified UTF-8 repository files in frozen dependency order,
// either as separate arguments, or as a JSON array of strings on standard input.
const fs=require("node:fs"), sha=require("node:crypto");
const pins=[["CYCLE","1ef45d2bd90def6142dd174dc1e9191a8501db21"],["CYCLE_CHECK","6430cb5f8c33f04bf0647e1766d9021c9b6a0655"],["OVERLAP","44492ef842b47e5fdaaaeabf69c32f60d2f75934"],["OVERLAP_CHECK","8a70a78c405e20d1acbcd6fee478368af557fefc"],["NATIVE_CHECK","984bad3db25c0fa9158bcd861f72a9f73ff74a09"]];
const args=process.argv.slice(2);
const bytes=args.length ? args.map(f=>fs.readFileSync(f)) :
  JSON.parse(fs.readFileSync(0,"utf8")).map(x=>Buffer.from(x,"utf8"));
function test(b,msg){if(!b)throw Error(msg);}
function same(a,b){return JSON.stringify(a)===JSON.stringify(b);}
function sha1(x){return sha.createHash("sha1").update("blob "+x.length+"\0").update(x).digest("hex");}
test(bytes.length===pins.length,"wrong dependency count");
bytes.forEach((v,i)=>test(sha1(v)===pins[i][1],"wrong Git blob: "+pins[i][0]));
const [cycle,cycleCheck,overlap,overlapCheck,native]=bytes.map(v=>v.toString("utf8"));
function word(s,n){
  const v=Array(n).fill(0);
  for(const a of s.matchAll(/([+-]?\d*)e_\{(\d+)\}/g)){
    const c=a[1],j=+a[2];
    test(j>=0&&j<n&&v[j]===0,"word index");
    v[j]=c==="-"?-1:c==="+"||c===""?1:+c;
  }
  return v;
}
const raw=cycle.match(/-e_\{19\}\+e_\{26\}[\s\S]*?\+e_\{47\}/);
const gauge=cycle.match(/^ k_g=([\s\S]*?)\\\]/m);
test(raw&&gauge,"native word anchors");
const D4=word(raw[0],64), kg=word(gauge[1],181);
const fromChecker=Array(181).fill(0);
const sparse=cycleCheck.match(/const Q=zero\(n\), v=(\[\[28,-54\][\s\S]*?\]\]);/);
test(sparse!==null,"companion sparse lift anchor");
for(const [j,g] of JSON.parse(sparse[1]))fromChecker[j]=g;
test(same(fromChecker,kg),"prose and companion lift differ");
test(cycleCheck.includes("H.every(r=>dot(r,Q)===0n)")&&
     cycleCheck.includes("dot(D4,d.ports[0])===1n&&d.obs.every(t=>dot(D4,t)===0n)")&&
     overlapCheck.includes("sixteen unit returns")&&
     overlapCheck.includes("both projected generators are exact")&&
     overlap.includes("y=(2,9,-37,17,-7,83)"),"upstream verification anchors");
const nonzeroD4=D4.flatMap((x,i)=>x?[[i,x]]:[]);
const f=x=>x[28]-x[12]-x[20];
const probes=x=>[x[12]+x[36]-x[44],x[33]+x[36]-x[37]];
test(native.includes("f3=vec(64,[28],[12,20])")&&native.includes("const obs=[vec(64,[12,36],[44]),vec(64,[33,36],[37])];"),"original physical reads");
test(nonzeroD4.length===8 && f(D4)===1 && same(probes(D4),[0,0]),"D4 certificate");
const coeff=[28,126,-518,238,-98,1162];
for(let j of [1,2,3,4,5]){
  test(kg.slice(75+16*j,91+16*j).every((x,i)=>x===(i===4?coeff[j]:0)),"original stable-to-raw slot");
}
const edges=[[0,1,1],[1,2,2],[3,0,2],[2,0,4],[1,3,4]];
const reference=[0,1,2,3].map(i=>[0,1,1,i,1,0]);
test(reference.every(r=>r[0]===0&&r[1]===1)&&new Set(reference.map(r=>r[3])).size===4,"reference labels");
test(edges.every(([a,b,j])=>reference[a][j]===reference[b][j]),"reference edge equalities");
const mod=(a,q)=>(a%q+q)%q;
const wordDiff=(t,[a,b,j])=>D4.map(x=>(coeff[j]*(t[b]-t[a])+reference[b][j]-reference[a][j])*x);
const witness=[0,44,37,7], shiftA=[0,37,37,0], shiftB=[0,7,0,7];
test(same(witness,shiftA.map((v,i)=>v+shiftB[i])),"two-block decomposition");
const rows=edges.map(e=>wordDiff(witness,e));
const edgeRead=rows.map(f);
test(same(edgeRead,[5544,3626,3626,3626,3626]),"five raw rows");
test(rows.slice(1).every(row=>row.every(x=>mod(x,49*37)===0)),"retained whole rows");
test(same([49,37,49*37].map(q=>mod(edgeRead[0],q)),[7,31,105]),"fresh marked residues");
test(same([shiftA,shiftB].map(t=>[49,37].map(q=>mod(f(wordDiff(t,edges[0])),q))),[[7,0],[0,31]]),"one-prime summands");
for(const t of [shiftA,shiftB]) {
  test(edges.slice(1).every(e=>wordDiff(t,e).every(x=>mod(x,49*37)===0)),"both summands preserve the four held rows");
}
function admissible(a,b,c,d){
  return mod(c-b,7)===0 && mod(d-a,7)===0 &&
         mod(c-a,37)===0 && mod(d-b,37)===0 &&
         mod(b-a,7)!==0 && mod(b-a,37)!==0;
}
function scan(t){
  const tuples=[];
  for(let a=0;a<=t;a++)for(let b=0;b<=t;b++){
    if(mod(b-a,7)===0||mod(b-a,37)===0)continue;
    for(let c=0;c<=t;c++){
      if(mod(c-b,7)!==0||mod(c-a,37)!==0)continue;
      for(let d=0;d<=t;d++)if(admissible(a,b,c,d))tuples.push([a,b,c,d]);
    }
  }
  return tuples;
}
const W43=scan(43),W44=scan(44);
test(W43.length===0&&same(W44,[[0,44,37,7],[7,37,44,0],[37,7,0,44],[44,0,7,37]]),"minimum range search");
test(W44.every(t=>new Set(t.map(v=>mod(v,259))).size===4),"four gauge classes");
for(let j=0;j<4;j++)test(mod(coeff[edges[j+1][2]],49)===mod(j<2?21:0,49),"7-depth actual coefficient");
test(mod(-518,37)===0&&mod(-98,37)!==0&&mod(126,37)!==0,"37-depth actual coefficient");
console.log(JSON.stringify({frozen_inputs:bytes.length,native_D4_nonzero_coordinates:nonzeroD4,old_probe_values_on_D4:probes(D4),
  gauge_coefficients:coeff,witness,edge_order:["AB#1","BC#2","DA#2","CA#4","BD#4"],
  exact_edge_f:edgeRead,retained_rows_zero_modulus:1813,AB_residues:[7,31,105],
  width43_solutions:W43.length,width44_solutions:W44,
  centered_minimum_max_abs:22,upstream_native_matrix_rebuild_run:false},null,2));