"use strict";
// G-006. Literal CP391 incidences; direct finite images; no split formula in oracle.
const ok=(b,m)=>{if(!b)throw Error(m);};
const perms=x=>x.length?x.flatMap((v,i)=>perms(x.filter((_,j)=>i!==j)).map(t=>[v,...t])):[[]];
const D=perms([0,1,2,3]), mates=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
const R=D.flatMap(d=>[{d,w:1<<d[0],side:"x"},...mates.flatMap(m=>["l","h"].map(side=>({d,w:(1<<d[0])|(1<<m[d[0]]),side,tag:side==="l"&&d[1]===m[d[0]]})))]);
const ids=D.filter(d=>d[0]===0).map(d=>d.join(""));
const key=r=>r.d.join("")+":"+r.w+":"+r.side, seen=new Map(R.map(r=>[key(r),r]));
const keep=(r,s,i)=>!!(r.w&(1<<s))&&!(r.w&(1<<i));
const g=[2,3,0,1], wg=w=>g.reduce((z,j,i)=>z+(((w>>i)&1)<<j),0);
const names=(s,i,sector)=>{
 const agg=new Map(), tags=new Map(),high=[];
 for(const r of R)if(keep(r,s,i)&&r.d[0]===sector){
  const u=r.d.join("");
  if(r.side==="h"){high.push(key(r));continue;}
  if(!agg.has(r.w))agg.set(r.w,[]);agg.get(r.w).push(u);
  if(r.tag)tags.set(u,r.w);
 }
 return {agg,tags,high};
};
ok(seen.size===168,"native row identities");
let incidence=0,permuted=0;
for(const r of R){
 const t=seen.get(key({d:r.d.map(i=>g[i]),w:wg(r.w),side:r.side}));
 ok(t&&t.tag===r.tag,"same native rows and tags");
 for(const i of [1,2,3]){ok(keep(r,0,i)===keep(t,g[0],g[i]),"carried mask");++permuted;}
}
for(const i of [1,2,3])for(let s=0;s<4;s++){
 const o=names(0,i,s);
 ok(o.agg.size===(s===0?3:s===i?0:1),"aggregate incidence");
 ok(o.tags.size===(s===0?4:s===i?0:2),"tag incidence");
 ok(o.high.length===(s===0?12:s===i?0:6),"high incidence");
 for(const row of o.agg.values())ok(row.length===6&&new Set(row).size===6,"full six terms per source endpoint");
 for(const [t,w] of o.tags)ok(w===((1<<s)|(1<<+t[1])),"actual copy-zero arm");
 ++incidence;
}
const V=[1,2,3].map(i=>names(0,i,0)), Vp=[1,2,3].map(i=>names(g[0],g[i],g[0]));
const name0=(s,i)=>[...V[i].agg.keys()].sort((a,b)=>a-b);
const tname=id=>id.split("").map(x=>g[+x]).join("");
let transportedMarks=0;
for(let i=0;i<3;i++)for(let ss=0;ss<4;ss++){
 const x=names(0,i+1,ss),y=names(g[0],g[i+1],g[ss]);
 for(const [w,row] of x.agg){ok(row.map(tname).sort().join()===y.agg.get(wg(w)).slice().sort().join(),"actual carried endpoint summands");++transportedMarks;}
 for(const [id,w] of x.tags){ok(y.tags.get(tname(id))===wg(w),"actual carried tag");++transportedMarks;}
 for(const h of x.high){const r=seen.get(h);ok(y.high.includes(key({d:r.d.map(j=>g[j]),w:wg(r.w),side:r.side})),"actual carried named high");++transportedMarks;}
}
const readA=(A,u,p,P,i,carried=false)=>{
 const v=carried?Vp[i]:V[i], out=[[],[]], tr=id=>carried?id.split("").map(x=>g[+x]).join(""):id;
 // Preserve physical label order from the original profile when comparing.
 for(const w of name0(0,i)){
  const w2=carried?wg(w):w;ok(v.agg.has(w2),"aggregate owner");
  const aa=A%(p**P[i].a[w]);out[0].push(aa);
 }
 for(let j=0;j<6;j++)if(v.tags.has(tr(ids[j])))out[1].push(u[j]%(p**P[i].t[j]));
 return out.flat().join(",");
};
const realA=(u,M)=>{
 const row=[...M.agg.values()][0];
 return row.reduce((z,id)=>z+u[ids.indexOf(id)],0);
};
const random=(i,j,n)=>{let x=(i*1009+j*12889+19477)>>>0;x ^= x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)%n;};
function profile(h,L,same=false){
 return V.map((v,i)=>({a:Object.fromEntries([...v.agg.keys()].map(w=>[w,random(h,(same?0:i*50)+w,L+1)])),t:ids.map((x,j)=>v.tags.has(x)?random(h,(same?0:i*50)+j+300,L+1):0)}));
}
function smallest(low){
 const P=V.map((v,i)=>({a:Object.fromEntries([...v.agg.keys()].map(w=>[w,low+(i===0&&w===1?1:0)])),t:ids.map((x,j)=>v.tags.has(x)?low+((i===1&&j===0)||(i===2&&j===1)||j>=2?1:0):0)}));
 return P;
}
const vec=(i,N,n)=>{const a=[];for(let j=0;j<n;j++){a.push(i%N);i=Math.floor(i/N);}return a;};
const subsets=[[0,1],[0,2],[1,2],[0,1,2]];
const sKey=(v,s)=>s.map(i=>v[i]).join("|");
function compare(p,L,P){
 const N=p**L, actual=subsets.map(()=>new Set());
 for(let i=0;i<N**6;i++){
  const u=vec(i,N,6),A=realA(u,V[0]),v=V.map((_,j)=>readA(A,u,p,P,j));
  for(let j=0;j<4;j++)actual[j].add(sKey(v,subsets[j]));
 }
 const a=s=>Math.max(...s.flatMap(i=>Object.values(P[i].a)));
 const ts=s=>ids.map((_,j)=>Math.max(...s.map(i=>P[i].t[j])));
 const dep=s=>Math.min(a(s),...ts(s));
 const d=dep(subsets[3]), e=Math.max(...subsets.slice(0,3).map(dep));
 const cut=ts(subsets[3]).map(x=>p**x);let misses=0,n=0,pairs=0,joint=0,recharts=0;
 for(let h=0;h<cut.reduce((a,b)=>a*b,1);h++){
  let h0=h;const u=cut.map(l=>{const x=h0%l;h0=Math.floor(h0/l);return x;});
  let S=u.reduce((a,b)=>a+b,0);
  for(let A=0;A<p**a(subsets[3]);A++){
   const v=V.map((_,j)=>readA(A,u,p,P,j)), carried=Vp.map((_,j)=>readA(A,u,p,P,j,true));
   ok(v.join("|")===carried.join("|"),"correct mark-carry on actual permuted incidence");++recharts;
   let all=true;
   for(let j=0;j<4;j++){
    const expected=(A-S)%(p**dep(subsets[j]))===0;
    const got=actual[j].has(sKey(v,subsets[j]));
    ok(expected===got,"direct image versus complete finite congruence");
    if(j<3){all&&=got;++pairs;}else{++joint;if(all&&!got)++misses;}
   }
   ++n;
  }
 }
 if(e<d)ok(misses>0,"strict reprofiling lower");
 else ok(misses===0,"pairwise suffices exactly");
 return {n,pairs,joint,recharts,misses,d,e};
}
let profiles=0,cases=0,pairChecks=0,jointChecks=0,rechartChecks=0,nonlift=0;
function add(x){++profiles;cases+=x.n;pairChecks+=x.pairs;jointChecks+=x.joint;rechartChecks+=x.recharts;nonlift+=x.misses;}
for(const [p,L,num] of [[2,1,256],[3,1,64],[2,2,40]]){
 for(let h=1;h<=num;h++)add(compare(p,L,profile(h,L,h%2===0)));
 const k=compare(p,L,smallest(L-1));
 ok(k.d===L&&k.e===L-1,"sharp two-tag one-aggregate witness");
 add(k);
}
// Check all genuinely retained raw labels on one signed triple witness:
// pair lifts from the proof; witnesses are integer, hence lift at p=2,3,5.
let signed=0;
for(const p of [2,3,5])for(const lo of [0,1])for(const sign of [-1,1]){
 const P=smallest(lo),x=sign*(p**lo),u=[x,0,0,0,0,0];
 const wanted=V.map((_,j)=>readA(0,u.map(y=>(y+p**(lo+1))%(p**(lo+1))),p,P,j));
 const lifts=[[x,-x,0,0,0,0],[0,0,0,0,0,0],u];
 for(let k=0;k<3;k++){
  const z=lifts[k],N=p**(lo+1),red=y=>(y%N+N)%N;
  for(const j of subsets[k]){
   // All highs are zero in inputs and reported; strict support would kill all lows.
   ok(readA(red(realA(z,V[j])),z.map(red),p,P,j)===wanted[j],"same physical signed pair lift");
   ++signed;
  }
 }
}
console.log(JSON.stringify({physicalRows:R.length,sectorIncidences:incidence,carriedMaskRows:permuted,transportedMarks,profiles,cases,pairChecks,jointChecks,rechartChecks,nonlift,signedPairViewChecks:signed}));
