"use strict";
const report = (() => {
const check=(x,s)=>{if(!x)throw Error(s);}, V=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(t=>[x,...t])):[[]];
const tags=perm(V), mask=(i,j=-1)=>(1<<i)|(j===-1?0:1<<j), sig=[2,1,0,3], sm=w=>V.reduce((z,i)=>z|(w&(1<<i)?1<<sig[i]:0),0);
const p=mask(0,1),q=mask(1,2),j=mask(1),z=mask(0),c=mask(2,3);
const tau=w=>w===p?q:w===q?p:w,row=w=>[(w>>1)&1,(w>>3)&1].join(",");
check(row(p)===row(q)&&V.every(i=>tau(mask(i))===mask(i))&&Array.from({length:16},(_,i)=>i).filter(w=>tau(w)!==w).length===2,"exact published-type cell transposition");
check([j,p,q].every(w=>tau(w)===sm(w))&&[z,c].every(w=>tau(w)!==sm(w)),"local alphabet match and literal held failures of global site match");
const shp=[[2,1],[2,1],[2,1],[1,1]], dirs=V.map(i=>[i,(i+1)%4]), id=(s,n,k)=>[s,n,k].join(",");
function chart(recode){
 const pins=new Map(), ax=new Map(), src=[]; let tied=0,killed=0,free=0;
 dirs.forEach(([s,n],i)=>{const [a,b]=shp[i];s=recode(s);n=recode(n);
   for(let k=0;k<2;k++){pins.set(id(s,n,k),k<a);pins.set(id(n,s,k),k<b);}
 });
 const axisId=(d,n,k)=>[d.join(""),n,k].join("/");
 for(const d of tags){const s=d[0], read=new Map([[mask(s),1]]);let weight=1;
  ax.set(axisId(d,-1,-1),{status:"source",word:mask(s)});
  for(const n of V)if(n!==s)for(let k=0;k<2;k++){
   const pin=pins.get(id(s,n,k)),w=mask(s,n);
   ax.set(axisId(d,n,k),{status:pin===true?"tie":pin===false?"kill":"free",word:w});
   if(pin===true){++tied;++weight;read.set(w,1+(read.get(w)??0));}
   else if(pin===false)killed++; else ++free;
  }
  src.push({s,read,weight});
 }
 const stats=[ax.size,src.length,tied,free,killed];
 check(stats.join(",")==="168,24,66,48,30","actual ordered 168-axis grammar");
 for(const s of V)check(src.filter(t=>t.s===s).length===6&&src.filter(t=>t.s===s).every(t=>JSON.stringify([...t.read])===JSON.stringify([...src.find(u=>u.s===s).read])&&t.weight===[4,4,4,3][s]),"native tag weight and marks");
 return {ax,stats,col:V.map(s=>src.find(t=>t.s===s).read),weights:V.map(s=>src.find(t=>t.s===s).weight)};
}
const A=chart(x=>x),B=chart(x=>sig[x]);
for(const [ax,r] of A.ax){let [d,n,k]=ax.split("/");n=+n;
 const sa=[[...d].map(i=>sig[+i]).join(""),n<0?n:sig[n],k].join("/");
 const t=B.ax.get(sa);check(t.status===r.status&&t.word===sm(r.word),"physical raw coordinate isometry and actual pin covariance");
}
const md=(v,q)=>((v%q)+q)%q,key=(v,q)=>v.reduceRight((s,a)=>s*q+md(a,q),0);
const rd=(C,x,w)=>x.reduce((s,a,i)=>s+a*(C.col[i].get(w)??0),0);
const qenergy=(C,x)=>x.reduce((s,a,i)=>s+a*a*C.weights[i],0); // multiply inherited squared energy by six
const e=[0,0,1,0], reflect=x=>V.map(i=>x[sig[i]]);
const U=[j,p,q], normOld=qenergy(A,e), normBase=qenergy(B,reflect(e));
check(normOld===4&&normBase===4&&U.every(w=>rd(A,e,w)===rd(B,reflect(e),tau(w))),"literal real and prime-compatible base lift");
const yt=U.concat(c).map(w=>rd(A,e,w)), optNew=[1,0,0,2];
check(yt.join(",")==="0,0,1,2"&&U.concat(c).every(w=>rd(B,optNew,tau(w))===rd(A,e,w))&&qenergy(B,optNew)===16,"same held pair record changes measured norm");
check(rd(A,e,z)===0&&rd(A,e,q)===1,"same witness singleton obstruction a-prime≠2J+z");
const rows=[];
for(const m of [2,3,4,8]){
 const routes={base:[U,new Set(),new Set()],singleton:[U.concat(z),new Set(),new Set()],pair:[U.concat(c),new Set(),new Set()]};
 for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let c=0;c<m;c++)for(let d=0;d<m;d++){
  const x=[a,b,c,d], y=reflect(x);
  for(const [name,[ws,X,Y]] of Object.entries(routes)){
   const v=ws.map(w=>rd(A,x,w)), vv=ws.map(w=>rd(B,x,tau(w)));
   X.add(key(v,m));Y.add(key(vv,m));
   if(name==="base")check(v.join(",")===ws.map(w=>rd(B,y,tau(w))).join(","),"all actual base source maps intertwine");
  }
 }
 const sizes={};
 for(const [name,[ws,X,Y]] of Object.entries(routes)){
  const hit=[...X].filter(k=>Y.has(k)).length;sizes[name]=[X.size,Y.size,hit];
  if(name==="base"||name==="pair")check(hit===X.size&&hit===Y.size,"transport preserves raw projected images");
  else check(X.size===m**3&&Y.size===m**3/(m%2===0?2:1)&&hit===m*m&&!Y.has(key(ws.map(w=>rd(A,e,w)),m)),"literal held singleton failure and exact intersection");
 }
 rows.push({m,...sizes});
}
return {alphabet:{tauMoves:[p,q],tauEqualsSigmaOn:U,held:[z,c]},rawAxes:A.stats,rows,heldEnergy:[normOld+"/6",qenergy(B,optNew)+"/6"]};
})();
console.log(JSON.stringify(report, null, 2));
