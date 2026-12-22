// Node.js, no dependencies. One bit per physical address site; axes (v,j)
// are oriented edges v -> v|2^j. The four source tags are beta,g0,g1,g2.
"use strict";
const A=(ok,what)=>{if(!ok) throw Error(what);};
const bit=j=>1<<j, key=(v,j)=>v+":"+j;
const T="123 124 135 146 156 236 245 256 345 346".split(" ");
const corners=[], labels=[], E=[], id=new Map(), V=new Set();
for (const t of T) for (const p of t) {
  const [j,k]=[...t].filter(x=>x!==p).map(x=>Number(x)-1);
  const v=bit(Number(p)-1);
  for (const x of [v,v|bit(j),v|bit(k),v|bit(j)|bit(k)]) V.add(x);
  const b=[[v,j,1],[v|bit(j),k,1],[v|bit(k),j,-1],[v,k,-1]];
  corners.push(b.map(([x,d,s])=>{
    const e=key(x,d);
    if(!id.has(e)){id.set(e,E.length); E.push([x,d]);}
    return [id.get(e),s];
  }));
  labels.push(t+"@"+p);
}
const F=labels.map((_,f)=>f), I=E.map((_,e)=>e);
A(V.size===31&&I.length===60&&F.length===30,"cell counts");
const zeros=n=>Array(n).fill(0);
const dotColumns=(C,c)=>Array.from({length:C[0].length},(_,i)=>
  C.reduce((z,v,j)=>z+v[i]*c[j],0));
const unit=(n,i)=>{const a=zeros(n); a[i]=1; return a;};
const B=F.map(f=>{const b=zeros(60); for(const [e,s] of corners[f]) b[e]=s; return b;});
for(const f of F){
  const bd=zeros(64);
  for(const [e,s] of corners[f]){const [v,j]=E[e]; bd[v]-=s; bd[v|bit(j)]+=s;}
  A(bd.every(x=>x===0),"signed boundary "+labels[f]);
}
const adj=I.map(e=>F.filter(f=>B[f][e]!==0));
A(adj.every(a=>a.length===2),"two incident squares on each original edge");
const S=zeros(30), queue=[0], tree=[]; S[0]=1;
for(let n=0;n<queue.length;n++) for(const [e] of corners[queue[n]]){
  const f=queue[n], g=adj[e].find(x=>x!==f);
  if(!S[g]){S[g]=-S[f]*B[f][e]*B[g][e]; tree.push(e); queue.push(g);}
}
A(tree.length===29,"dual spanning tree");
const bad=I.filter(e=>adj[e].reduce((z,f)=>z+S[f]*B[f][e],0)!==0);
A(bad.length>0,"twisted edge");
function det(M){ // exact fraction-free determinant
  M=M.map(r=>r.map(BigInt)); let prev=1n,sgn=1n, n=M.length;
  for(let k=0;k<n-1;k++){
    const i=M.findIndex((r,i)=>i>=k&&r[k]!==0n); if(i<0) return 0n;
    if(i!==k){[M[k],M[i]]=[M[i],M[k]]; sgn=-sgn;}
    const v=M[k][k];
    for(let i=k+1;i<n;i++) for(let j=k+1;j<n;j++){
      const a=v*M[i][j]-M[i][k]*M[k][j];
      A(a%prev===0n,"Bareiss exact division"); M[i][j]=a/prev;
    }
    for(let i=k+1;i<n;i++) M[i][k]=0n;
    prev=v;
  }
  return sgn*M[n-1][n-1];
}
const abs=x=>x<0n?-x:x;
for(const g of F) A(abs(det(tree.map(e=>F.filter(f=>f!==g).map(f=>B[f][e]))))===1n,
  "unit minor after omitting "+labels[g]);
const fullDet=det([...tree,bad[0]].map(e=>F.map(f=>B[f][e])));
A(abs(fullDet)===2n,"full minor of size 2");
// Independent direct raw-image check. Odd pivots split free coordinates
// over Z/2^h; at h=2 the remaining even matrix is reduced after division by 2.
function loss(C,q){
  const mod=x=>(x%q+q)%q;
  const M=I.map(e=>C.map(v=>mod(v[e]))); let r=0;
  for(let j=0;j<C.length&&r<60;j++){
    const i=M.findIndex((v,i)=>i>=r&&v[j]%2===1); if(i<0) continue;
    [M[i],M[r]]=[M[r],M[i]];
    const p=M[r][j]; for(let l=0;l<C.length;l++) M[r][l]=mod(M[r][l]*p);
    for(let k=r+1;k<60;k++){const a=M[k][j];
      for(let l=0;l<C.length;l++) M[k][l]=mod(M[k][l]-a*M[r][l]);}
    r++;
  }
  if(q===2) return 60-r;
  const N=M.slice(r).map(v=>v.map(x=>{A(x%2===0,"even residual"); return x/2;}));
  let s=0;
  for(let j=0;j<C.length&&s<N.length;j++){
    const i=N.findIndex((v,i)=>i>=s&&v[j]); if(i<0) continue;
    [N[i],N[s]]=[N[s],N[i]];
    for(let k=s+1;k<N.length;k++) if(N[k][j])
      for(let l=j;l<C.length;l++) N[k][l]^=N[s][l];
    s++;
  }
  return 2*(60-r)-s;
}
for(const q of [2,4]){
  const P=F.map(f=>[B[f],...corners[f].slice(0,3).map(([e,s])=>
    B[f].map((x,i)=>x-(i===e?q*s:0)))]);
  const raw=P.flat(), qEdge=F.map(f=>corners[f].map(([e,s],i)=>{
    const c=i<3?unit(4,0).map((x,j)=>s*(x-Number(j===i+1))):[s*(q-3),s,s,s];
    A(dotColumns(P[f],c).every((x,j)=>x===(j===e?q:0)),"actual q-edge lift");
    return c;
  }));
  function subtractPorts(c,keep){
    const res=dotColumns(raw,c);
    for(const e of I) if(res[e]){
      const f=adj[e].find(f=>keep(f)); A(f!==undefined&&res[e]%q===0,"port lift exists");
      const d=qEdge[f][corners[f].findIndex(x=>x[0]===e)];
      for(let t=0;t<4;t++) c[4*f+t]-=res[e]/q*d[t];
    }
    A(dotColumns(raw,c).every(x=>x===0),"literal source relation");
  }
  const cycle=zeros(120);
  for(const f of F) cycle[4*f]=q/2*S[f];
  subtractPorts(cycle,()=>true);
  A(F.every(f=>Math.abs(cycle.slice(4*f,4*f+4).reduce((a,b)=>a+b,0)%q)===q/2),
    "real original relation with nonzero order-two face class");
  const full=loss(raw,q); A(full===(q===2?31:61),"closed actual raw image");
  for(const g of F){
    const omitted=loss(F.filter(f=>f!==g).flatMap(f=>P[f]),q);
    A(omitted===(q===2?31:62),"omitted actual raw image "+labels[g]);
    if(q===2) for(let t=0;t<4;t++){
      const c=zeros(120);
      for(const f of F) if(f!==g) c[4*f]=-1;
      c[4*g+t]=1;
      subtractPorts(c,f=>f!==g); // the omitted column is an integral sum of retained ones
      A(c.slice(4*g,4*g+4).every((x,i)=>x===Number(i===t)),"retained names only");
    }
  }
  console.log("q="+q+": raw logs base 2 "+full+" -> "+(q===2?31:62)+
    "; all 30 omissions; actual nonzero order-two source relation checked");
}
console.log("31 vertices, 60 oriented edges, 30 named faces; all 30 unit minors; full minor "+
  fullDet.toString()+"; "+bad.length+" twisted non-tree edges; q=2 literal equality for all 120 omitted generators");
