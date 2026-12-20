// Run Node with arguments: pinned CP409 checker, pinned public E44 JS, pinned public clean G96 JS.
function verify(cp409,Esource,Dsource) {
 const base=cp409.split('const fs=require("node:fs")')[0];
 const statsNeedle="const stats={},accepted=[],scanned=[],key0=";
 const compNeedle="   incr(U.a,'graph components');incr(U.a,'graph charts',n);";
 const returnNeedle="return{stats,accepted,scanned,rawcounts,ownerCount:";
 for(const token of [statsNeedle,compNeedle,returnNeedle])if(base.split(token).length!==2)throw Error("wrong pinned checker input");
 const src=base.replace(statsNeedle,"const byComponent=[];"+statsNeedle)
 .replace(compNeedle,compNeedle+`
    const j0=block.filter(i=>i<U.F.length);
    const overlap=j0.filter(i=>S.has(key(cf[i])));
    byComponent.push({type:U.a,rep:U.id,charts:n,scalar:block.length-n,overlap:overlap.length,
      inSame:overlap.filter(i=>U.F.some(f=>key(f)===key(cf[i]))).length,
      owners:new Set(j0.map(i=>owner.get(key(cf[i])))).size});`)
 .replace(returnNeedle,"return{stats,accepted,scanned,rawcounts,byComponent,ownerCount:");
 const cap=new Function("Esource","Dsource",src+`
  const cap=fourfoldPhysical(Esource,Dsource);return companions(Esource,Dsource,cap);`)(Esource,Dsource);
 const assert=(x,msg)=>{if(!x)throw Error(msg);};
 const Y=[1,4,5],HH=[];
 for(const a of Y)for(const d of Y)if(a!==d)for(const p of [0,2])for(const q of [0,2])HH.push([a^p,2,d^q,8]);
 const gp=(f,x)=>f.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0), key=f=>f.join();
 const set=new Set(HH.map(key));
 assert(set.size===24&&set.has("1,2,4,8"),"wrong H24 set");
 for(const u of HH)for(const v of HH)assert(set.has(key(v.map(x=>gp(u,x)))),"bad H24 closure");
 for(let l=1;l<16;l++)assert(gp([1,3,4,8],l)===(l===2?3:l===3?2:l===6?7:l===7?6:l===10?11:l===11?10:l===14?15:l===15?14:l),"wrong shear label action");
 const E=cap.byComponent.filter(x=>x.type==='E'),A=cap.byComponent.filter(x=>x.type==='A'),J=cap.byComponent.filter(x=>x.type==='J');
 assert(E.length===24&&E.every(x=>x.charts===4&&x.scalar===28&&x.overlap===1&&x.inSame===0),"wrong per-E occupied mate");
 assert(A.length===96&&A.every(x=>x.charts===1&&!x.scalar&&!x.overlap&&x.owners===1),"wrong A isolation");
 assert(J.length===24&&J.every(x=>x.charts===4&&!x.scalar&&!x.overlap&&(x.owners===2||x.owners===4)),"wrong J support");
 assert(J.filter(x=>x.owners===2).length===16&&J.filter(x=>x.owners===4).length===8,"wrong J split counts");
 assert(cap.scanned.length===96&&cap.scanned.every(o=>o.a==="A"&&o.opts===2&&o.isolated===0&&o.q1good===0&&o.q4good===2&&o.good===0),"wrong A transported matrix checks");
 assert(cap.ownerCount===76&&!cap.full&&!cap.accepted.length,"wrong owner reservations");
 return {E:[24,4,28,1,0], A:[96,192], J:[16,8], owners:cap.ownerCount,
         wholeOwners:cap.full, raw:cap.rawcounts, admissibleChartComponents:cap.accepted.length};
}
if(typeof require!=="undefined"&&require.main===module) console.log(verify(...process.argv.slice(2).map(p=>require("fs").readFileSync(p,"utf8"))));