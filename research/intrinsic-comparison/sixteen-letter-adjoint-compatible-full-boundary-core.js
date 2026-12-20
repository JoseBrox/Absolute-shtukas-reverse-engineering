
return (function(){
 const Q=v.Q, old=v.oldO, P=v.P, LA=Q.nodes.map(I=>bmm(v.pre[0].map(r=>r.slice(I.p,I.p+I.r)),P[I.a]));
 const [raw]=readAdditionalClean(D,[[1,7,8,2]]), donor=getRaw(raw,1), sys=integerRaw(Q.T.concat(donor)), C=getLineContext(donor,'Kminus'),Y=donorQuot(C);
 const hom=Q.T.map((S,i)=>{
  const k=sys.system(i,8), vars=k.J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f.map(BigInt),v.map(BigInt)]))),
        bar=vars.map(([f,v])=>({f,v,quot:bmm([C.xc(v)],Y.drop)[0]})),
        ms=components(k).flatMap(p=>exactKernelPart(p).B);
  return {bar,ms};
 });
 emit("integer marked modes "+String(hom.map(r=>r.ms.length)));
 const gm={LA,hom,Y,donor,T:Q.T,nodes:Q.nodes};
 const ss=[1040770205,634154587,4223375785,3080044039,3260963085];
 const full=ss.map(s=>fromSeed(gm,s)), rawReceipt=checkChosen(gm,{A:full});
 const base=old[0], baseM=old[2];
 function compact(A){let B=[];for(const a of A){let v=a.slice(),accept=false;for(const r of B){const i=r.findIndex(z=>z);if(v[i]%r[i]){accept=true;break;}if(v[i])v=minus(v,r,v[i]/r[i]);}if(accept||v.some(x=>x)){const g=hermiteRows(B.concat([a]),a.length,false);B=g.R.slice(0,g.d);}}
 return B;}
 function sn(A){const R=compact(A);return R.length?smithIntegral(R,R[0].length).piv.map(String):[];}
 const outU=full.map(t=>t.mat), outM=full.map(t=>{
   const sums=v.pre[2].map(x=>Array(Y.drop[0].length).fill(0n));
   for(const {slot,A}of t.blocks){const I=Q.nodes[slot], PX=bmm(v.pre[2].map(r=>r.slice(I.p,I.p+I.r)),P[I.a]), Z=bmm(bmm(PX,A).map(C.xc),Y.drop);
    if(sums[0].length!==Z[0].length)throw Error("wrong M target K quotient width");
    for(let i=0;i<Z.length;i++)for(let j=0;j<Z[i].length;j++)sums[i][j]+=Z[i][j];
   }
   return tr(sums);
 });
 const ans=[];
 for(let h=1;h<=full.length;h++){
   const U=sn(base.concat(outU.slice(0,h).flat())), M=sn(baseM.concat(outM.slice(0,h).flat()));
   ans.push({h,U,M});emit(JSON.stringify({h,U:U.length,M:M.length,nu:U.filter(x=>x!=="1"),nm:M.filter(x=>x!=="1")}));
 }
 return {targetWidth:Y.drop[0].length,ans,rawReceipt};
})();