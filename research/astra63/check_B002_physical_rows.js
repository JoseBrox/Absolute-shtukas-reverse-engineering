// G-003 independent physical-row control. Run with node.
function replayG003(){
  const sites=[0,1,2,3], rings=[0,2,3,4,8,9,25];
  const M=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
  const perm=(xs)=>xs.length?xs.flatMap(x=>perm(xs.filter(y=>y!==x)).map(p=>[x,...p])):[[]];
  const P=perm(sites), modes=[1,-1,0];
  const D=P, key=d=>d.join(""), bit=i=>1<<i;
  const tags=Object.fromEntries(D.map(d=>[key(d), d]));
  const rows=D.flatMap(d=>[{d,k:"s",i:-1,w:bit(d[0])},...M.flatMap((m,i)=>
    ["l","h"].map(k=>({d,k,i,w:bit(d[0])|bit(m[d[0]])})))]);
  const index=(r)=>`${key(r.d)}:${r.i}:${r.k}`;
  const native=new Map(rows.map(r=>[index(r),r]));
  const mask=(w,pos,neg)=>((w&pos)===pos&&(w&neg)===0);
  const rename=(w,p)=>sites.reduce((v,s)=>v+((w&bit(s))?bit(p[s]):0),0);
  const copy=(d,i)=>M[i][d[0]]===d[1]?0:d[2]===M[i][d[0]]?1:2;
  const need=(c)=>{if(!c)throw Error("failed check");};
  let rowChecks=0, maskChecks=0, signed=0;
  for(const p of P)for(const r of rows){
    const dp=r.d.map(i=>p[i]);
    const k=r.i<0?-1:M.findIndex(m=>sites.every(s=>m[p[s]]===p[M[r.i][s]]));
    const s=native.get(index({d:dp,i:k,k:r.k}));
    need(s&&s.w===rename(r.w,p)&&s.k===r.k&&(r.i<0||copy(r.d,r.i)===copy(dp,k)));
    rowChecks++;
    for(const a of modes)for(const b of modes)for(const c of modes)for(const d of modes){
      const zz=[a,b,c,d],pos=sites.reduce((w,i)=>w+(zz[i]===1?bit(i):0),0),
        neg=sites.reduce((w,i)=>w+(zz[i]===-1?bit(i):0),0);
      need(mask(r.w,pos,neg)===mask(s.w,rename(pos,p),rename(neg,p)));maskChecks++;
    }
  }
  const p=[0,2,1,3], K=d=>key(d.map(i=>p[i]));
  need(K(tags["0213"])==="0123"&&K(tags["0231"])==="0132");
  const carrier=rows.filter(r=>r.d[0]===0);
  for(const q of rings)for(const v of [-1,1]){
    const mod=x=>q?(x%q+q)%q:x;
    const value=r=>r.k==="h"?0:key(r.d)==="0123"?mod(v):key(r.d)==="0132"?mod(-v):0;
    for(const [neg,isCarried] of [[bit(2),true],[bit(1),false]]){
      const keep=carrier.filter(r=>mask(r.w,bit(0),neg));
      const tagged=keep.filter(r=>r.k==="l"&&copy(r.d,r.i)===0);
      const nzTagged=tagged.filter(r=>value(r)!==0);
      const nzRaw=keep.filter(r=>value(r)!==0);
      need(tagged.length===4&&nzTagged.length===(isCarried?2:0)&&nzRaw.length===6);
      need(nzTagged.every(r=>r.i===0));
      for(const i of [-1,0,1,2]){
        need(mod(keep.filter(r=>r.i===i&&r.k!=="h").reduce((z,r)=>z+value(r),0))===0);
      }
    }
    signed++;
  }
  return {rowChecks,maskChecks,signed};
}
console.log(replayG003());
