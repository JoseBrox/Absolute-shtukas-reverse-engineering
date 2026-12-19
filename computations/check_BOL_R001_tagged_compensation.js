// Independent BOL-R001 fixture replay; run with Node.js, no dependencies.
// Keys are CP391 labels within each word fibre, not offsets in the old full ledger.
const assert=(x,msg="assertion")=>{if(!x)throw new Error(msg);};
const S=[0,1,2,3], M=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
const perm=a=>a.length===0?[[]]:a.flatMap(x=>perm(a.filter(y=>y!==x)).map(t=>[x,...t]));
const D=perm(S), own=d=>M.findIndex(m=>m[d[0]]===d[1]);
const arm=(s,i)=>(1<<s)|(1<<M[i][s]);
const rows=D.flatMap((d,t)=>[{d,t,w:1<<d[0],g:-1,k:"S"},...M.flatMap((_,g)=>["H","L"].map(k=>({d,t,w:arm(d[0],g),g,k})))] );
const key=(r,i)=>{
 const [s,m,j,k]=r.d,n=M[i][s];
 const native=m===n?[j,k,0]:[m,M[i][m],j===n?1:2];
 if (r.g===i || r.k==="S") return [r.k,r.w,s,n,...native].join(":");
 // Here candidate mate is M[r.g][s]; rank by the order induced
 // by [s, candidate mate, chart mate, candidate mate's chart mate].
 const h=M[r.g][s], order=[h,n,M[i][h]];
 const f=perm(order).findIndex(a=>a.every((e,k)=>e===r.d[k+1]));
 assert(f>=0);
 return ["foreign",r.w,h,2*f+Number(r.k==="L")].join(":");
};
for(const i of [0,1,2]){
 assert(new Set(rows.map(r=>key(r,i))).size===168);
 for(const s of S){
  const copy0=rows.filter(r=>r.k==="L"&&r.g===i&&r.d[0]===s&&key(r,i).endsWith(":0"));
  assert(copy0.length===2&&copy0.every(r=>own(r.d)===i));
  assert(rows.filter(r=>r.k==="L"&&r.g===i&&r.d[0]===s&&r.w===arm(s,i)).length===6);
 }
}
const mod=(x,q)=>q?(x%q+q)%q:x;
let cases=0,pairs=0,bad=0,sbad=0,wrong=0;
for(const s of S){
 const ds=D.filter(d=>d[0]===s), local=rows.filter(r=>r.d[0]===s);
 const star=[1<<s,...M.map((_,i)=>arm(s,i))], bit=w=>1<<star.indexOf(w);
 const literal=new Set();
 const walk=(j,yes,no)=>{
  if(j===4){literal.add(star.reduce((mask,w,k)=>mask|((((w&yes)===yes)&&!(w&no))?(1<<k):0),0));return;}
  walk(j+1,yes,no);walk(j+1,yes|(1<<j),no);walk(j+1,yes,no|(1<<j));
 };
 walk(0,0,0);
 assert(literal.has(15) && [...literal].every(mask=>(mask&1)||!(mask&(mask-1))));
 const tagRows=ds.map(d=>local.find(r=>r.d===d&&r.g===own(d)&&r.k==="L"));
 for(const q of [0,2,3,4,8,9,25])for(const sign of [-1,1])for(let hot=0;hot<6;hot++)
 for(let charts=1;charts<8;charts++)for(let mask=0;mask<16;mask++){
  cases++;
  const active=tagRows.map(r=>Boolean((charts&(1<<r.g))&&(mask&bit(r.w))));
  const candidate=active.map((a,j)=>a&&j===hot?mod(sign,q):0);
  const pivot=active.indexOf(false);
  const ok=!mask||pivot>=0||!active[hot];
  if(mask===15 && (charts===3||charts===5||charts===6)){assert(ok);pairs++;}
  if(mask!==15 ? active[hot] : !ok)sbad++;
  if(!ok){assert(pivot===-1&&active[hot]);bad++;continue;}
  if(pivot>=0)candidate[pivot]=mod(-candidate.reduce((x,y)=>x+y,0),q);
  const value=r=>r.k==="H"||r.d[0]!==s?0:candidate[ds.indexOf(r.d)];
  const kept=rows.filter(r=>(r.w&(1<<s))&&(r.d[0]!==s|| (mask&bit(r.w))));
  const bucket=new Map;
  for(const r of kept)if(r.k!=="H"){
    const label=[r.w,r.d[0]].join(":");
    bucket.set(label,mod((bucket.get(label)||0)+value(r),q));
  }
  assert([...bucket.values()].every(x=>x===0));
  for(let j=0;j<6;j++)if(active[j])assert(value(tagRows[j])===mod(j===hot?sign:0,q));
  if(mask===15&&(charts===3||charts===5||charts===6)&&active[hot]){
    let mover=ds[hot][1];
    let wrongTotal=mod(local.filter(r=>r.k==="L"&&r.g===own(ds[hot])&&r.d[1]===mover)
       .reduce((x,r)=>x+value(r),0),q);
    assert(wrongTotal===mod(sign,q));wrong++;
  }
 }
}
assert([cases,pairs,bad,sbad,wrong].join() === "37632,1008,672,9744,672");
console.log(JSON.stringify({physicalRows:rows.length,cases,pairs,bad,sbad,wrong}));
