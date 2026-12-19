"use strict";
// Replay for a scoped zero-cut histogram obstruction on the original 15 binary forms.
// The model pool is finite and explicitly described below. No general obstruction is claimed.
// No floating-point LP dependency: verify one given integer linear functional.
// To print the indexed inventory and all columns, run with --inventory.
// Inherited geometric proofs: primitive spread triodes, graphic exterior clique/forest
// decompositions, and the rank-8 affine translation comb.
//
// Type order: E empty, S one positive, D two positive, F full, P a rank-2 triode.
// First block is T+two independent spectators, compressed by actual GL-form symmetry
// and overall sign dual to type and number of positive spectators. Second block uses the
// unordered pair of types on each complementary two-plane pair. All entries use one
// common integer probability denominator. Plane mass counts TWO ranks, not copies.

const report=typeof console!=="undefined"?x=>console.log(JSON.stringify(x)):x=>text(x);
const base=(()=>{

const s=n=>Array.from({length:n},(_,i)=>i), pairs=S=>S.flatMap((a,i)=>S.slice(i+1).map(b=>[a,b]));
const C=[0,1,2,4,8,15],edges=pairs(s(6)), ed=edges.map(([a,b])=>(C[a]^C[b])-1);
const forms=s(15), mask=S=>S.reduce((m,i)=>m|1<<i,0);
const TRI= forms.flatMap((a,i)=>forms.slice(i+1).map(b=>[a,b,((a+1)^(b+1))-1]).filter(x=>x[2]>x[1]));
if(TRI.length!==35)throw Error('wrong triangle count');
const TRIbits=TRI.map(mask), comp=pairs(s(35)).filter(([a,b])=>!(TRIbits[a]&TRIbits[b]));
const Q1=TRI.flatMap((a,o)=>pairs(forms.filter(b=>!(TRIbits[o]>>b&1))).filter(([b,c])=>!(TRIbits[o]>>(((b+1)^(c+1))-1)&1)).map(z=>[a,z]));
const Q2=comp.map(([a,b])=>[TRI[a],TRI[b]]);
if(Q1.length!==1680||Q2.length!==280)throw Error('wrong product port counts');
const pairTypes=s(5).flatMap(a=>s(5).slice(a).map(b=>[a,b]));
const dualType=a=>a<4?3-a:4;
const tyL=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>pairTypes.findIndex(([a,b])=>Math.min(i,j)===a&&Math.max(i,j)===b))); const ty=(a,b)=>tyL[a][b];
const pd=s(30).map(i=>i<15?dualType(Math.floor(i/3))*3+2-i%3:15+ty(...pairTypes[i-15].map(dualType)));
const keep=s(30).filter(i=>i<=pd[i]);
const pop=new Uint8Array(32768);for(let i=1;i<pop.length;i++)pop[i]=pop[i>>1]+(i&1);
const spec=Q1.map(([a,b])=>[mask(a),mask(b)]),opp=Q2.map(([a,b])=>[mask(a),mask(b)]),both=[...Q1,...Q2];
const Qm=[...spec,...opp];
const Qv=2*1680*96;
const lam=[2,3,3,2,2];
const target=keep.map(i=>i<15?(Qv*lam[Math.floor(i/3)]*[1,2,1][i%3]/48):(Qv*lam[pairTypes[i-15][0]]*lam[pairTypes[i-15][1]]*(pairTypes[i-15][0]===pairTypes[i-15][1]?1:2)/144));
const models=new Map();
const enc=(kind,d,activeMask,outcomes,meta={})=>{
 let before=models.size, ds=0;
 const inactiveMask=32767^activeMask;
 for(let dec=inactiveMask;;dec=(dec-1)&inactiveMask){
  ds++;
  const ctr=new Int32Array(30);
  for(let i=0;i<1960;i++){
   const [m,n]=Qm[i];
   const isP=i>=1680, D=dec&(m|n);
   const v=outcomes?outcomes[i]:[0];
   for(const z of v){
    const t=(z&32767)|D;
    const a=z&32768?4:pop[t&m];
    const b=z&65536?4:pop[t&n];
    const c=isP?15+ty(a,b):3*a+b;ctr[c]++;
   }
  }
  const arr=keep.map(i=>(ctr[i]+ctr[pd[i]])*(i<15?1:6)*96/d);
  if(arr.some(a=>a%1))throw Error('noninteger same denominator');
  const id=arr.join(",");
  if(!models.has(id))models.set(id,{arr,kind,dec,d,activeMask,...meta});
  if(!dec)break;
 }
 return [kind,meta,ds,models.size-before];
};
const gf=(x,y)=>(x*y&3)^(((x&2)&&(y&2))?3:0)^(((x&2)&&(y&1))?2:0)^(((x&1)&&(y&2))?2:0)^((x&1)&&(y&1)?1:0);
const mul=(x,y)=>{let r=0;for(let i=0;i<2;i++)if(y>>i&1)r^=x<<i;if(r&8)r^=14;if(r&4)r^=7;return r;};
const spread=[...s(4).map(n=>[1,2,3].map(x=>(x|(mul(n,x)<<2))-1)),[3,7,11]];
if(new Set(spread.flat()).size!==15||spread.some(T=>!(TRIbits.includes(mask(T)))))throw Error('spread wrong');
const buildS=k=>{
 const group=spread.slice(0,k),activeMask=mask(group.flat()),dim=1<<k;
 const data=both.map(([a,b],i)=>{
  const present=mask(a)|mask(b);
  const local=group.map(G=>{
   const live=G.filter(j=>present>>j&1),g=mask(G);
   if(live.length===3){
    if(g===mask(a))return [32768,32768];
    if(i>=1680&&g===mask(b))return [65536,65536];
    throw Error('unrepresented triple');
   }
   if(live.length===2)return [1<<live[0],1<<live[1]];
   if(live.length===1)return [0,1<<live[0]];
   return [0,0];
  });
  return s(dim).map(u=>local.reduce((t,g,j)=>t|g[u>>j&1],0));
 });
 return enc('spread',dim,activeMask,data,{k});
};
const buildE=(activeMask,d,k,meta={})=>{
 const w=s(1<<d).filter(m=>pop[m]===k);
 const data=both.map(([a,b],i)=>{
  const labels=[a,b],pl=[mask(a),mask(b)], plane=labels.map((T,j)=>(j===0||i>=1680)&&T.length===3&&pl[j]=== (pl[j]&activeMask));
  const live=(a.concat(b)).filter(e=>(activeMask>>e&1)&&!plane.some((m,j)=>m&&pl[j]>>e&1));
  const d0=2*plane.filter(Boolean).length;
  if(live.length+d0>d)throw Error('not a product graphic basis');
  return w.map(u=>{
   let z=0,j=0;
   for(let q=0;q<2;q++)if(plane[q]){
    const c=pop[(u>>j)&3];if(c===2)z|=pl[q];else if(c===1)z|=32768<<q;j+=2;
   }
   live.forEach((v,u0)=>{if(u>>(j+u0)&1)z|=1<<v});
   return z;
  });
 });
 return enc('exterior',w.length,activeMask,data,{k,rank:d,...meta});
};
const clique=m=>mask(edges.flatMap(([a,b],i)=>a<m&&b<m?[ed[i]]:[]));
const summary=[enc('coordinate',1,0,null)];
for(let k=1;k<=5;k++)summary.push(buildS(k));
for(let u of [4,5])for(let k=1;k<u-1;k++)summary.push(buildE(clique(u),u-1,k,{clique:u}));

return {Qv,target,keep,pairTypes,pd,models:[...models.values()],summary};
})();
const hybModes=(()=>{

const s=n=>Array.from({length:n},(_,i)=>i), pairs=S=>S.flatMap((a,i)=>S.slice(i+1).map(b=>[a,b]));
const perm=S=>S.length?S.flatMap(a=>perm(S.filter(b=>b!==a)).map(r=>[a,...r])):[[]];
const C=[0,1,2,4,8,15],edges=pairs(s(6)), ed=edges.map(([a,b])=>(C[a]^C[b])-1);
const forms=s(15), mask=S=>S.reduce((m,i)=>m|1<<i,0);
const TRI= forms.flatMap((a,i)=>forms.slice(i+1).map(b=>[a,b,((a+1)^(b+1))-1]).filter(x=>x[2]>x[1]));
const T=TRI.map(mask), comp=pairs(s(35)).filter(([a,b])=>!(T[a]&T[b]));
const pop=new Uint8Array(32768);for(let i=1;i<pop.length;i++)pop[i]=pop[i>>1]+(i&1);
const all=mask(ed.filter((e,i)=>edges[i][1]!==5)),perm5=perm(s(5)).map(p=>[...p,5]);
const acts=perm5.map(p=>{const f=Array(15).fill(null);edges.forEach(([a,b],i)=>{f[ed[i]]=(C[p[a]]^C[p[b]])-1});return f;});
const act=(m,f)=>forms.reduce((z,i)=>z+((m>>i&1)?1<<f[i]:0),0);
const sub=m=>{const out=[];for(let x=m;;x=(x-1)&m){out.push(x);if(x===0)return out}};
const unique=sub(all).filter(m=>T.some(t=>(t&m)===t)&&acts.every(f=>act(m,f)>=m));
function rank(g){
 const r=s(6), root=a=>{while(a!==r[a])a=r[a];return a;};
 edges.forEach(([a,b],i)=>{if(g>>ed[i]&1)r[root(a)]=root(b)});
 return 6-new Set(s(6).map(root)).size;
}
const opp=p=>T.map(a=>pop[a&p]===3);
const bin=(n,k)=>{if(k<0||k>n||n<0)return 0;let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return z};
const letSortKey=G=>G.map(i=>i.toString().padStart(5,'0')).join(",");
function cl(m){
 const rem=32767^m, tribe=T.filter(t=>(t&rem)===t), auto=acts.filter(f=>act(m,f)===m);
 const retval=[];
 function rec(idx,used,usedMask){
  if(used.length)retval.push(used.slice());
  for(let i=idx;i<tribe.length;i++)if(!(tribe[i]&usedMask))rec(i+1,[...used,tribe[i]],usedMask|tribe[i]);
 }
 rec(0,[],0);
 return retval.filter(q=>{const k=letSortKey(q.slice().sort((a,b)=>a-b));return auto.every(f=>letSortKey(q.map(u=>act(u,f)).sort((a,b)=>a-b))>=k)});
}
const modes=[];for(const g of unique)for(const groups of cl(g))for(let k=1;k<rank(g);k++)modes.push({g,groups,d:rank(g),k});

return modes;
})();
const hyb=((prior,newModes)=>{

const s=n=>Array.from({length:n},(_,i)=>i), pairs=S=>S.flatMap((a,i)=>S.slice(i+1).map(b=>[a,b]));
const C=[0,1,2,4,8,15],edges=pairs(s(6)), ed=edges.map(([a,b])=>(C[a]^C[b])-1);
const forms=s(15), mask=S=>S.reduce((m,i)=>m|1<<i,0);
const TRI= forms.flatMap((a,i)=>forms.slice(i+1).map(b=>[a,b,((a+1)^(b+1))-1]).filter(x=>x[2]>x[1]));
if(TRI.length!==35)throw Error('wrong triangle count');
const TRIbits=TRI.map(mask), comp=pairs(s(35)).filter(([a,b])=>!(TRIbits[a]&TRIbits[b]));
const Q1=TRI.flatMap((a,o)=>pairs(forms.filter(b=>!(TRIbits[o]>>b&1))).filter(([b,c])=>!(TRIbits[o]>>(((b+1)^(c+1))-1)&1)).map(z=>[a,z]));
const Q2=comp.map(([a,b])=>[TRI[a],TRI[b]]);
if(Q1.length!==1680||Q2.length!==280)throw Error('wrong product port counts');
const pairTypes=s(5).flatMap(a=>s(5).slice(a).map(b=>[a,b]));
const dualType=a=>a<4?3-a:4;
const tyL=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>pairTypes.findIndex(([a,b])=>Math.min(i,j)===a&&Math.max(i,j)===b))); const ty=(a,b)=>tyL[a][b];
const pd=s(30).map(i=>i<15?dualType(Math.floor(i/3))*3+2-i%3:15+ty(...pairTypes[i-15].map(dualType)));
const keep=s(30).filter(i=>i<=pd[i]);
const pop=new Uint8Array(32768);for(let i=1;i<pop.length;i++)pop[i]=pop[i>>1]+(i&1);
const spec=Q1.map(([a,b])=>[mask(a),mask(b)]),opp=Q2.map(([a,b])=>[mask(a),mask(b)]),both=[...Q1,...Q2];
const Qm=[...spec,...opp];
const Qv=2*1680*96;
const lam=[2,3,3,2,2];
const target=keep.map(i=>i<15?(Qv*lam[Math.floor(i/3)]*[1,2,1][i%3]/48):(Qv*lam[pairTypes[i-15][0]]*lam[pairTypes[i-15][1]]*(pairTypes[i-15][0]===pairTypes[i-15][1]?1:2)/144));
const models=new Map();
const enc=(kind,d,activeMask,outcomes,meta={})=>{
 let before=models.size, ds=0;
 const inactiveMask=32767^activeMask;
 for(let dec=inactiveMask;;dec=(dec-1)&inactiveMask){
  ds++;
  const ctr=new Int32Array(30);
  for(let i=0;i<1960;i++){
   const [m,n]=Qm[i];
   const isP=i>=1680, D=dec&(m|n);
   const v=outcomes?outcomes[i]:[0];
   for(const z of v){
    const t=(z&32767)|D;
    const a=z&32768?4:pop[t&m];
    const b=z&65536?4:pop[t&n];
    const c=isP?15+ty(a,b):3*a+b;ctr[c]++;
   }
  }
  const arr=keep.map(i=>(ctr[i]+ctr[pd[i]])*(i<15?1:6)*96/d);
  if(arr.some(a=>a%1))throw Error('noninteger same denominator');
  const id=arr.join(",");
  if(!models.has(id))models.set(id,{arr,kind,dec,d,activeMask,...meta});
  if(!dec)break;
 }
 return [kind,meta,ds,models.size-before];
};
const gf=(x,y)=>(x*y&3)^(((x&2)&&(y&2))?3:0)^(((x&2)&&(y&1))?2:0)^(((x&1)&&(y&2))?2:0)^((x&1)&&(y&1)?1:0);
const mul=(x,y)=>{let r=0;for(let i=0;i<2;i++)if(y>>i&1)r^=x<<i;if(r&8)r^=14;if(r&4)r^=7;return r;};
const spread=[...s(4).map(n=>[1,2,3].map(x=>(x|(mul(n,x)<<2))-1)),[3,7,11]];
if(new Set(spread.flat()).size!==15||spread.some(T=>!(TRIbits.includes(mask(T)))))throw Error('spread wrong');
const buildS=k=>{
 const group=spread.slice(0,k),activeMask=mask(group.flat()),dim=1<<k;
 const data=both.map(([a,b],i)=>{
  const present=mask(a)|mask(b);
  const local=group.map(G=>{
   const live=G.filter(j=>present>>j&1),g=mask(G);
   if(live.length===3){
    if(g===mask(a))return [32768,32768];
    if(i>=1680&&g===mask(b))return [65536,65536];
    throw Error('unrepresented triple');
   }
   if(live.length===2)return [1<<live[0],1<<live[1]];
   if(live.length===1)return [0,1<<live[0]];
   return [0,0];
  });
  return s(dim).map(u=>local.reduce((t,g,j)=>t|g[u>>j&1],0));
 });
 return enc('spread',dim,activeMask,data,{k});
};
const buildE=(activeMask,d,k,meta={})=>{
 const w=s(1<<d).filter(m=>pop[m]===k);
 const data=both.map(([a,b],i)=>{
  const labels=[a,b],pl=[mask(a),mask(b)], plane=labels.map((T,j)=>(j===0||i>=1680)&&T.length===3&&pl[j]=== (pl[j]&activeMask));
  const live=(a.concat(b)).filter(e=>(activeMask>>e&1)&&!plane.some((m,j)=>m&&pl[j]>>e&1));
  const d0=2*plane.filter(Boolean).length;
  if(live.length+d0>d)throw Error('not a product graphic basis');
  return w.map(u=>{
   let z=0,j=0;
   for(let q=0;q<2;q++)if(plane[q]){
    const c=pop[(u>>j)&3];if(c===2)z|=pl[q];else if(c===1)z|=32768<<q;j+=2;
   }
   live.forEach((v,u0)=>{if(u>>(j+u0)&1)z|=1<<v});
   return z;
  });
 });
 return enc('exterior',w.length,activeMask,data,{k,rank:d,...meta});
};
const clique=m=>mask(edges.flatMap(([a,b],i)=>a<m&&b<m?[ed[i]]:[]));

for(const m of prior.models)models.set(m.arr.join(","),m);
function hybrid({g,groups,d,k}){
 const w=s(1<<d).filter(m=>pop[m]===k), gam=groups.reduce((u,m)=>u|m,0)|g;
 const it=groups.map(m=>forms.filter(j=>(m>>j)&1)), gdim=1<<groups.length;
 const data=both.map(([a,b],i)=>{
  const labels=[a,b],pl=[mask(a),mask(b)], present=pl[0]|pl[1];
  const geom=labels.map((T,j)=>(j===0||i>=1680)&&T.length===3&&pl[j]=== (pl[j]&g));
  const live=(a.concat(b)).filter(e=>(g>>e&1)&&!geom.some((m,j)=>m&&pl[j]>>e&1));
  if(live.length+2*geom.filter(Boolean).length>d)throw Error('not a product graphic basis');
  const gOut=w.map(u=>{
   let z=0,j=0;
   for(let q=0;q<2;q++)if(geom[q]){
    const c=pop[(u>>j)&3];if(c===2)z|=pl[q];else if(c===1)z|=32768<<q;j+=2;
   }
   live.forEach((v,u0)=>{if(u>>(j+u0)&1)z|=1<<v});
   return z;
  });
  const local=it.map((T,t)=>{
   const u=T.filter(v=>present>>v&1);
   if(u.length===3){
    if(groups[t]===pl[0])return [32768,32768];
    if(i>=1680&&groups[t]===pl[1])return [65536,65536];
    throw Error('unrepresented triple');
   }
   if(u.length===2)return [1<<u[0],1<<u[1]];
   if(u.length===1)return [0,1<<u[0]];
   return [0,0];
  });
  const cOut=s(gdim).map(u=>local.reduce((t,g,j)=>t|g[u>>j&1],0));
  return gOut.flatMap(j=>cOut.map(k=>j|k));
 });
 return enc('hybrid',w.length*gdim,gam,data,{g,groups,k,rank:d});
}
const summary=[];
for(const M of newModes)summary.push(hybrid(M));
const r={Qv,target,keep,pairTypes,pd,models:[...models.values()],summary};

return r;
})(base,hybModes);

let priorComb={...hyb,models:hyb.models.slice()};
const combS=[[336,4032,336],[1680,2688,1680],[1680,2688,1680],[336,4032,336],[2688,0,2688]].flat();
const combP={EP:896,FP:896,SD:672,ED:336,FS:336,ES:336,FD:336,SS:336,DD:336};
const symbol=["E","S","D","F","P"];
const combOO=hyb.pairTypes.map(([i,j])=>combP[symbol[i]+symbol[j]]??combP[symbol[j]+symbol[i]]??0);
const combArr=hyb.keep.map(i=>i<15?12*combS[i]:72*combOO[i-15]);
priorComb.models.push({arr:combArr,kind:"combDual",d:16});

const pruned=((prior)=>{

const s=n=>Array.from({length:n},(_,i)=>i), pairs=S=>S.flatMap((a,i)=>S.slice(i+1).map(b=>[a,b]));
const C=[0,1,2,4,8,15],edges=pairs(s(6)), ed=edges.map(([a,b])=>(C[a]^C[b])-1);
const forms=s(15), mask=S=>S.reduce((m,i)=>m|1<<i,0);
const TRI= forms.flatMap((a,i)=>forms.slice(i+1).map(b=>[a,b,((a+1)^(b+1))-1]).filter(x=>x[2]>x[1]));
if(TRI.length!==35)throw Error('wrong triangle count');
const TRIbits=TRI.map(mask), comp=pairs(s(35)).filter(([a,b])=>!(TRIbits[a]&TRIbits[b]));
const Q1=TRI.flatMap((a,o)=>pairs(forms.filter(b=>!(TRIbits[o]>>b&1))).filter(([b,c])=>!(TRIbits[o]>>(((b+1)^(c+1))-1)&1)).map(z=>[a,z]));
const Q2=comp.map(([a,b])=>[TRI[a],TRI[b]]);
if(Q1.length!==1680||Q2.length!==280)throw Error('wrong product port counts');
const pairTypes=s(5).flatMap(a=>s(5).slice(a).map(b=>[a,b]));
const dualType=a=>a<4?3-a:4;
const tyL=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>pairTypes.findIndex(([a,b])=>Math.min(i,j)===a&&Math.max(i,j)===b))); const ty=(a,b)=>tyL[a][b];
const pd=s(30).map(i=>i<15?dualType(Math.floor(i/3))*3+2-i%3:15+ty(...pairTypes[i-15].map(dualType)));
const keep=s(30).filter(i=>i<=pd[i]);
const pop=new Uint8Array(32768);for(let i=1;i<pop.length;i++)pop[i]=pop[i>>1]+(i&1);
const spec=Q1.map(([a,b])=>[mask(a),mask(b)]),opp=Q2.map(([a,b])=>[mask(a),mask(b)]),both=[...Q1,...Q2];
const Qm=[...spec,...opp];
const Qv=2*1680*96;
const lam=[2,3,3,2,2];
const target=keep.map(i=>i<15?(Qv*lam[Math.floor(i/3)]*[1,2,1][i%3]/48):(Qv*lam[pairTypes[i-15][0]]*lam[pairTypes[i-15][1]]*(pairTypes[i-15][0]===pairTypes[i-15][1]?1:2)/144));
const models=new Map();
const enc=(kind,d,activeMask,outcomes,meta={})=>{
 let before=models.size, ds=0;
 const inactiveMask=32767^activeMask;
 for(let dec=inactiveMask;;dec=(dec-1)&inactiveMask){
  ds++;
  const ctr=new Int32Array(30);
  for(let i=0;i<1960;i++){
   const [m,n]=Qm[i];
   const isP=i>=1680, D=dec&(m|n);
   const v=outcomes?outcomes[i]:[0];
   for(const z of v){
    const t=(z&32767)|D;
    const a=z&32768?4:pop[t&m];
    const b=z&65536?4:pop[t&n];
    const c=isP?15+ty(a,b):3*a+b;ctr[c]++;
   }
  }
  const arr=keep.map(i=>(ctr[i]+ctr[pd[i]])*(i<15?1:6)*96/d);
  if(arr.some(a=>a%1))throw Error('noninteger same denominator');
  const id=arr.join(",");
  if(!models.has(id))models.set(id,{arr,kind,dec,d,activeMask,...meta});
  if(!dec)break;
 }
 return [kind,meta,ds,models.size-before];
};
const gf=(x,y)=>(x*y&3)^(((x&2)&&(y&2))?3:0)^(((x&2)&&(y&1))?2:0)^(((x&1)&&(y&2))?2:0)^((x&1)&&(y&1)?1:0);
const mul=(x,y)=>{let r=0;for(let i=0;i<2;i++)if(y>>i&1)r^=x<<i;if(r&8)r^=14;if(r&4)r^=7;return r;};
const spread=[...s(4).map(n=>[1,2,3].map(x=>(x|(mul(n,x)<<2))-1)),[3,7,11]];
if(new Set(spread.flat()).size!==15||spread.some(T=>!(TRIbits.includes(mask(T)))))throw Error('spread wrong');
const buildS=k=>{
 const group=spread.slice(0,k),activeMask=mask(group.flat()),dim=1<<k;
 const data=both.map(([a,b],i)=>{
  const present=mask(a)|mask(b);
  const local=group.map(G=>{
   const live=G.filter(j=>present>>j&1),g=mask(G);
   if(live.length===3){
    if(g===mask(a))return [32768,32768];
    if(i>=1680&&g===mask(b))return [65536,65536];
    throw Error('unrepresented triple');
   }
   if(live.length===2)return [1<<live[0],1<<live[1]];
   if(live.length===1)return [0,1<<live[0]];
   return [0,0];
  });
  return s(dim).map(u=>local.reduce((t,g,j)=>t|g[u>>j&1],0));
 });
 return enc('spread',dim,activeMask,data,{k});
};
const buildE=(activeMask,d,k,meta={})=>{
 const w=s(1<<d).filter(m=>pop[m]===k);
 const data=both.map(([a,b],i)=>{
  const labels=[a,b],pl=[mask(a),mask(b)], plane=labels.map((T,j)=>(j===0||i>=1680)&&T.length===3&&pl[j]=== (pl[j]&activeMask));
  const live=(a.concat(b)).filter(e=>(activeMask>>e&1)&&!plane.some((m,j)=>m&&pl[j]>>e&1));
  const d0=2*plane.filter(Boolean).length;
  if(live.length+d0>d)throw Error('not a product graphic basis');
  return w.map(u=>{
   let z=0,j=0;
   for(let q=0;q<2;q++)if(plane[q]){
    const c=pop[(u>>j)&3];if(c===2)z|=pl[q];else if(c===1)z|=32768<<q;j+=2;
   }
   live.forEach((v,u0)=>{if(u>>(j+u0)&1)z|=1<<v});
   return z;
  });
 });
 return enc('exterior',w.length,activeMask,data,{k,rank:d,...meta});
};
const clique=m=>mask(edges.flatMap(([a,b],i)=>a<m&&b<m?[ed[i]]:[]));

for(const x of prior.models)models.set(x.arr.join(","),x);
const parity=v=>pop[v]&1, q=x=>1+s(7).reduce((u,y)=>u+(parity(x&(y+1))<<(y+1)),0);
function basisStates(a,b,i){
 const vv=[a,b], isT=[true,i>=1680], inside=a.concat(b).filter(x=>x<7), outside=a.concat(b).filter(x=>x>=7);
 const mixed=vv.flatMap((G,j)=>isT[j]&&G.filter(v=>v>=7).length===2?[{j,h:G.find(v=>v<7),ex:G.filter(v=>v>=7)}]:[]);
 const space=[...outside.filter(v=>!mixed.some(m=>m.ex.includes(v))).map(v=>({p:0,tag:v})),...mixed.map(m=>({p:m.j===0?32768:65536,tag:m.ex[0],h:m.h}))];
 const diff=space.length?space.slice(1).map(z=>(z.tag+1)^(space[0].tag+1)):[];
 const constraints=inside.map(y=>y+1).concat(diff);
 const remove=new Set(),out=[];
 for(const m of mixed){
  const y=s(7).map(i=>i+1).find(y=>parity(y&(m.h+1))&&constraints.every(z=>z===m.h+1||!parity(y&z)));
  if(!y)throw Error('inside dual pivot');remove.add(y);
 }
 for(let z of diff){
  const y=s(7).map(i=>i+1).find(y=>parity(z&y)&&constraints.every(t=>z===t||!parity(t&y)));
  if(!y)throw Error('outside dual pivot');remove.add(y);
 }
 if(!outside.length)out.push(0);
 for(const x of space){
  if(x.p)out.push(x.p,x.p);
  else out.push(1<<x.tag);
 }
 for(const y of s(7).map(i=>i+1))if(!remove.has(y))out.push(mask(inside.filter(l=>parity(y&(l+1)))));
 if(out.length!==8)throw Error('rank '+JSON.stringify([a,b,i,out,remove.size]));
 return out;
}
const T0=both.map(([a,b],i)=>basisStates(a,b,i));
function evalComb(inactive,dec){
 const counts=new Int32Array(30);
 for(let i=0;i<1960;i++){
  const [m,n]=Qm[i], isP=i>=1680, D=dec&(m|n);
  for(let j=0;j<T0[i].length;j++){
   const z=T0[i][j]; let t=(z&32767&~inactive)|D, tag=z&~32767;
   const hit=tag===32768?m:n;
   if(tag&&(hit&inactive)){
    const live=hit&~inactive;
    if(live){
     const x=live&-live;
     const a0=t|x,a1=t|(live^x);
     const j0=isP?15+ty(pop[a0&m],pop[a0&n]):3*pop[a0&m]+pop[a0&n];
     const j1=isP?15+ty(pop[a1&m],pop[a1&n]):3*pop[a1&m]+pop[a1&n];
     counts[j0]++;counts[j1]++;
    }else{
     const k=isP?15+ty(pop[t&m],pop[t&n]):3*pop[t&m]+pop[t&n];
     counts[k]+=2;
    }
    if(T0[i][j+1]!==z)throw Error('plane pair not consecutive');
    j++;
   }else{
    const a=tag&32768?4:pop[t&m],b=tag&65536?4:pop[t&n];
    counts[isP?15+ty(a,b):3*a+b]++;
   }
  }
 }
 return keep.map(i=>(counts[i]+counts[pd[i]])*(i<15?1:6)*12);
}
const base=evalComb(0,0);
if(base.join(",")!==prior.models.at(-1).arr.join(","))throw Error('comb basis mismatch'+JSON.stringify({base,given:prior.models.at(-1).arr}));
const sGL=[];for(let a=1;a<8;a++)for(let b=1;b<8;b++)for(let c=1;c<8;c++){
 const f=x=>((x&1)?a:0)^((x&2)?b:0)^((x&4)?c:0);
 if(new Set(s(8).map(f)).size!==8)continue;
 for(let t=0;t<8;t++)sGL.push(s(15).map(y=>y<7?f(y+1)-1:7+(f(y-7)^t)));
}
const bins=new Map();let total=0,columns=0;
function sym(m,g){let z=0;for(let y=0;y<15;y++)if((m>>y)&1)z|=1<<g[y];return z;}
// Select a subpool by decoration-only flips as well as affine symmetries.
// A decoration-only flip need not give an equivalent histogram; omitted mates are not certified.
const seen=new Uint8Array(32768);for(let K=1;K<32768;K++)if(!seen[K]){
 const transforms=sGL.map(g=>sym(K,g));for(const q of transforms)seen[q]=1;
 const stabilizer=sGL.filter((_,i)=>transforms[i]===K);
 let qs=0;
 for(let d=K;;d=(d-1)&K){
  if(stabilizer.every(g=>{const p=sym(d,g);return d<=p&&d<=(p^K)})){
   total++;qs++;
   const arr=evalComb(K,d),id=arr.join(",");
   if(!models.has(id)){models.set(id,{arr,kind:"combPruned",d:8,prune:K,dec:d});columns++;}
  }
  if(!d)break;
 }
 bins.set(pop[K],(bins.get(pop[K])??0)+qs);
}
const out={Qv,keep,target,pairTypes,pd,models:[...models.values()]};
return {out,total,columns,bins:[...bins]};
})(priorComb);

const {out,total,columns,bins}=pruned;
const y=[4,0,0,22,24,0,0,-2,6,0,0,5,7,0,-2,0,-2];
const dot=(a,b)=>a.reduce((z,v,i)=>z+v*b[i],0);
const score=arr=>dot(y,arr);
const min=Math.min(...out.models.map(m=>score(m.arr)));
const tv=score(out.target);
if(min!==1583712||tv!==1581440||out.models.length!==6268||out.Qv!==322560||total!==9327)throw Error("changed scoped witness");
// Independent four-bit check: use two of the three triangle marks plus both spectators.
// The plane gives exactly one positive among the two; scalar k gives the hypergeometric row.
const hv=[[3,0,0],[1,2,0],[0,2,1],[0,0,3],[0,3,0]];
function hamming(arr){
 const full=Array.from({length:15},(_,i)=>arr[out.keep.indexOf(Math.min(i,out.pd[i]))]);
 const a=[0,0,0,0,0];
 for(let k=0;k<5;k++)for(let q=0;q<3;q++)for(let t=0;t<3;t++)
   a[q+t]+=full[3*k+q]*hv[k][t];
 // denominator 3*Qv; no assumptions about unused four-bit cells.
 return a;
}
const independent=hamming(out.target);
if(independent.join()!==[1,4,6,4,1].map(x=>x*3*out.Qv/16).join())throw Error("wrong native bit orbit");
let sha=2166136261; // non-cryptographic inventory fingerprint
const kinds={};
for(const m of out.models){
 for(const x of m.arr)sha=Math.imul(sha^x,16777619)>>>0;
 kinds[m.kind]=(kinds[m.kind]??0)+1;
}
const summary={denominator:out.Qv,base:base.summary,hybridModes:hybModes.length,hybridNew:hyb.models.length-base.models.length,allColumns:out.models.length,combPruneOrbits:total,pruneBins:bins,combNew:columns,kinds,inventoryFingerprint:sha,minSeparatorNumerator:min,targetNumerator:tv,gapNumerator:min-tv,independentBitHammingNumerators:independent,independentBitHammingDenominator:3*out.Qv};
if(typeof process!=="undefined"&&process.argv.includes("--inventory")) console.log(JSON.stringify({summary,keep:out.keep,target:out.target,y,columns:out.models.map((m,i)=>({i,...m,hamming:hamming(m.arr)}))}));
else report(summary);
