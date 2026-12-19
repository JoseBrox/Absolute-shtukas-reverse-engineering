const a=Array.from({length:15},(_,j)=>j+1);
const span=f=>f.reduce((s,x)=>s.concat(s.map(y=>y^x)),[0]);
const frames=a.flatMap(a=>Array.from({length:15},(_,j)=>j+1).filter(b=>b!==a).flatMap(b=>Array.from({length:15},(_,j)=>j+1).filter(c=>!span([a,b]).includes(c)).flatMap(c=>Array.from({length:15},(_,j)=>j+1).filter(d=>!span([a,b,c]).includes(d)).map(d=>[a,b,c,d]))));
if(frames.length!==20160)throw Error("wrong GL4 count");
const key=f=>f.join(","), index=new Map(frames.map((f,i)=>[key(f),i]));
const label=(f,l)=>f.reduce((v,x,i)=>v^((l>>i&1)?x:0),0);
const checks=[];
for(const mask of [32760,0,32764])for(const dual of [0,1]){
 const marked=(g,l)=>((mask>>(label(frames[g],l)-1))&1)^dual;
 const data=[1,2].map((h,i)=>{
  const P=3, map=new Map(), rank=frames.reduce((s,_,g)=>s+marked(g,h),0);
  let fixed=0,tested=0;
  for(let g=0;g<frames.length;g++){
   if(!marked(g,P))continue;
   if(marked(g,h)){map.set(g,g);fixed++;continue;}
   const f=frames[g].slice();f[i]^=f[1-i];
   const k=index.get(key(f));
   if(k===undefined||!marked(k,h)||marked(k,P))throw Error("bad shear source or target");
   for(const l of a)if(!(l&h)){if(marked(g,l)!==marked(k,l))throw Error("changed actual carried label");tested++;}
   map.set(g,k);
  }
  if(map.size!==rank||new Set(map.values()).size!==rank||[...map.values()].some(k=>!marked(k,h)))throw Error("failed integral unit restriction");
  return {h,rank,literal:fixed,moved:rank-fixed,tested,map};
 });
 for(const x of data)for(const y of data)for(const [g,k] of x.map)if(g!==k&&y.map.has(k))throw Error("nonzero crossed composition");
 checks.push({mask,dual,heads:data.map(({map,...r})=>r)});
}
console.log(JSON.stringify(checks,null,2));
