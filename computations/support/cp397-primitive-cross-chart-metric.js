"use strict";
const report = (() => {
const check=(x,s)=>{if(!x)throw Error(s);},V=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(t=>[x,...t])):[[]];
const tags=perm(V), mask=(i,j=-1)=>(1<<i)|(j===-1?0:1<<j), sig=[0,1,3,2], shm=w=>V.reduce((z,i)=>z|(w&(1<<i)?1<<sig[i]:0),0);
const J=mask(1), W=mask(0,1), H=mask(2,3), id=(i,j,k)=>[i,j,k].join(",");
const wts=[[2,1],[2,1],[2,1],[1,1]];
const stages=[V,sig].map(sigma=>{
 const out=new Map();
 V.forEach((s,i)=>{const a=sigma[s],b=sigma[(s+1)%4];
  for(let k=0;k<2;k++){out.set(id(a,b,k),k<wts[i][0]?"T":"K");out.set(id(b,a,k),k<wts[i][1]?"T":"K");}
 });
 return out;
});
const pin=(z,s,t,k)=>stages[z].get(id(s,t,k))??"F";
check([J,W,H].every(w=>shm(w)===w),"all actual tested words fixed individually");
const rows=[],ca=[0,0,0,0],caRank=[0,0,0], cf=[0,0,0],ck=[0,0,0],cs=[0,0,0],ct=[0,0,0];
for(const d of tags){
 const s=d[0], axis=[];
 for(const t of V)if(s!==t)for(let k=0;k<2;k++){
  const a=pin(0,s,t,k),b=pin(1,s,t,k);
  check(a===pin(1,sig[s],sig[t],k),"selector covariance under actual source reflection");
  axis.push({t,k,a,b,w:mask(s,t)});
 }
 const conflict=axis.filter(v=>[v.a,v.b].sort().join(",")==="K,T");
 const live=conflict.length?0:1;
 const stats={s,live,conflict:conflict.map(v=>[v.t,v.k]),weights:[1,1,live],obs:[0,1,2].map(z=>new Map([[mask(s),z===2?live:1]])),axis};
 for(let z=0;z<3;z++){
  const act=z===2?live:1;caRank[z]+=act;cs[z]+=act;ck[z]+=1-act;
  for(const a of axis){
   if(z===2){
    if(a.a==="F"&&a.b==="F"){cf[z]++;caRank[z]++;continue;}
    if(act&&(a.a==="T"||a.b==="T")){ct[z]++;stats.weights[z]++;stats.obs[z].set(a.w,1+(stats.obs[z].get(a.w)??0));}
    else ck[z]++;
   }else{
    const x=z===0?a.a:a.b;
    if(x==="F"){caRank[z]++;cf[z]++;continue;}
    if(x==="T"){ct[z]++;stats.weights[z]++;stats.obs[z].set(a.w,1+(stats.obs[z].get(a.w)??0));}
    else ck[z]++;
   }
  }
 }
 rows.push(stats);ca[s]++;
}
check(ca.every(c=>c===6)&&caRank.join(",")==="72,72,12","actual raw stage/intersection ranks");
const representative=V.map(s=>rows.find(r=>r.s===s));
check(representative.map(r=>r.weights.join(",")).join(";")==="4,4,5;4,4,6;4,3,0;3,4,0","inherited exact source norm after raw intersection");
check(representative.map(r=>r.conflict.join(":")).join(";")===";;3,1;2,1","actual unit-conflict raw addresses");
check(cf.join(",")==="48,48,0"&&cs.join(",")==="24,24,12"&&ct.join(",")==="66,66,54"&&ck.join(",")==="30,30,102","all positions of 168 raw axes tracked per chart");
const key=(a,m)=>a.reduceRight((s,x)=>s*m+((x%m)+m)%m,0);
const project=(c,x,ws)=>ws.map(w=>x.reduce((s,n,i)=>s+n*(representative[i].obs[c].get(w)??0),0));
const dims=[];
for(const m of [2,3,4,8]){
 // independence of each actual x/tag: explicitly intersect the two sets of
 // possible values on each raw axis at every scalar x in the cap.
 for(const r of representative){
  let states=0;for(let x=0;x<m;x++){
   let possible=1;
   for(const a of r.axis){
    let n=0;for(let y=0;y<m;y++) if((a.a==="F"||(a.a==="T"?y===x:y===0))&&(a.b==="F"||(a.b==="T"?y===x:y===0)))n++;
    possible*=n;
   }
   check(possible===(r.live||x===0?1:0),"literal intersection commute after reduction");
   states+=possible;
  }
  check(states===(r.live?m:1),"primitive raw source or anchor");
 }
 const ext=[new Set(),new Set(),new Set()], small=[new Set(),new Set(),new Set()];
 for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let c=0;c<m;c++)for(let d=0;d<m;d++){
  const x=[a,b,c,d];
  for(let z=0;z<3;z++){
   if(z===2&&(c||d))continue;
   const y=project(z,x,[J,W,H]);
   ext[z].add(key(y,m));small[z].add(key(y.slice(0,2),m));
  }
 }
 const [old,carried,raw]=ext;
 check(small.every(S=>[...S].every(k=>small[0].has(k))&&S.size===m*m/(m%2===0?2:1)),"actual common primitive-source map pays same parity");
 check([...old].every(k=>carried.has(k))&&old.size===carried.size&&old.size===m*small[0].size&&raw.size===small[0].size&&[...raw].every(k=>k<m*m),"separate capped images agree but the literal shared-source held image collapses");
 const e2=[0,0,1,0],e3=[0,0,0,1],ref=x=>V.map(i=>x[sig[i]]);
 for(const [x,w] of [[e2,2],[e3,1]]){
  check(project(0,x,[J,W,H]).join(",")==="0,0,"+w&&project(1,ref(x),[J,W,H]).join(",")==="0,0,"+w,"fixed held source witnesses transported");
  check(raw.has(key([0,0,w],m))===(w%m===0),"held failure at predicted cap");
 }
 dims.push({m,U:small.map(s=>s.size),held:ext.map(s=>s.size)});
}
const qr=(c,x)=>x.reduce((s,t,i)=>s+t*t*representative[i].weights[c],0); // multiply physical squared norm by six
const e0=[1,0,0,0],e1=[0,1,0,0];
check([e0,e1].every(x=>project(0,x,[J,W]).join(",")===project(2,x,[J,W]).join(","))&&[qr(0,e0),qr(2,e0),qr(0,e1),qr(2,e1)].join(",")==="4,5,4,6","literal admitted unit marks give sharp cost ratios");
return {raw:{tagCount:tags.length,axes:168,sources:cs,tied:ct,free:cf,killed:ck,ranks:caRank,bySite:representative.map(r=>({s:r.s,weights:r.weights,conflict:r.conflict}))},caps:dims,heldWeights:[2,1],squaredNormRatios:["5/4","3/2"]};
})();
console.log(JSON.stringify(report, null, 2));
