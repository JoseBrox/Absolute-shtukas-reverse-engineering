// Node.js exact F2 replay. All sums/intersections are literal subspace operations.
function nilpotentFrameTests(E=[0,2,1,0,0,1]){
 const e=i=>1n<<BigInt(i), low=x=>x&(-x), edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],labels=[1,2,4,8].concat(edges.map(([a,b])=>(1<<a)^(1<<b)));
 const choices=(s,k)=>k===0?[[]]:s.flatMap((x,i)=>choices(s.slice(i+1),k-1).map(z=>[x,...z]));
 function sum(...R){const M=new Map();for(let x of R.flat()){while(x){const k=low(x);if(!M.has(k)){M.set(k,x);break;}x^=M.get(k);}}return [...M.values()];}
 function int(B,C){const M=new Map(),res=[];
 for(let b of B){while(b){const k=low(b);if(!M.has(k)){M.set(k,[b,0n]);break;}b^=M.get(k)[0];}}
 for(const v of C){let c=v,t=v;while(c){const k=low(c);if(!M.has(k)){M.set(k,[c,t]);break;}const [a,b]=M.get(k);c^=a;t^=b;}if(!c&&t)res.push(t);}return sum(res);}
 function rankData(A,B,C){
  const AB=int(A,B),AC=int(A,C),BC=int(B,C),abc=int(AB,C).length,ad=int(A,sum(B,C)).length-sum(AB,AC).length;
  return {r:[A.length,B.length,C.length], pair:[AB.length,AC.length,BC.length],tr:abc,su:sum(A,B,C).length,ad};
 }
 function def(A,B,C){const num=int(A,sum(B,C)),den=sum(int(A,B),int(A,C));return[num,den];}
 function over(D){
   const H=new Map(D.map(v=>[low(v),v])),K=[...H.keys()].sort((a,b)=>a<b?-1:1);
   return x=>{for(const k of K)if(x&k)x^=H.get(k);return x;};
 }
 function indep(list){let S=[0];for(const g of list){if(S.includes(g))return false;S=S.concat(S.map(h=>h^g));}return true;}
 const tri=[]; for(const [a,b] of choices(labels,2)){const c=a^b;if(c>b&&a<b&&labels.includes(c))tri.push([a,b,c]);}
 const frame=choices(labels,4).filter(indep),trip=choices(labels,3).filter(indep);
 const pair=choices(tri,2).filter(([a,b])=>a.every(x=>!b.includes(x))).flatMap(([a,b])=>[[a,b],[b,a]]);
 const ts=tri.flatMap(t=>choices(labels.filter(x=>!t.includes(x)),2).filter(a=>!t.includes(a[0]^a[1])).map(s=>[t,s]));
 const acc={frame:{},trip:{},tri:{},pair:{},ts:{}},perMask=[];
 const inc=(D,key,vs)=>{if(!D[key])D[key]=Array(vs.length).fill(0);vs.forEach((v,i)=>D[key][i]+=v);};
 const shared=[...new Set(E)];
 for(let m=0;m<(1<<shared.length);m++){
  const ae=shared.filter((_,j)=>m&(1<<j)),n=1<<ae.length,R={m,n,tri:{},pair:{},ts:{}};
  const N=(j,z)=>{const a=ae.indexOf(E[j]);return a<0||z&(1<<a)?-1:z|(1<<a);};
  function P(i,j,k){
   const res=[];
   for(let a=0;a<16;a++)if(!(a&(1<<i))&&!(a&(1<<j))){
    const A=a|(1<<i),B=a|(1<<j),F=A|B;
    for(let z=0;z<n;z++){
     const nz=N(k,z);
     res.push(e(A*n+z)^e(B*n+z)^(nz<0?0n:e(a*n+nz)));
     res.push(e(F*n+z)^(nz<0?0n:e(B*n+nz)));
    }
   }return res;
  }
  const C=new Map(labels.map((a,i)=>[a,i<4?Array.from({length:16*n},(_,j)=>j).filter(j=>Math.floor(j/n)&a).map(e):P(...edges[i-4],i-4)]));
  const H=Array.from({length:16*n},(_,j)=>e(j));
  for(const [N,L] of [['trip',trip],['frame',frame]]){
   for(const f of L){const V=f.map(a=>C.get(a)),W=[H],M=1<<f.length;
    for(let k=1;k<M;k++){const a=k&(-k),j=Math.log2(a);W[k]=int(W[k^a],V[j]);}
    const dim=W.map((u,k)=>u.length-sum(...W.filter((_,t)=>t!==k&&(t&k)===k)).length);
    inc(acc[N],f.join(','),[dim.reduce((s,x)=>s+x,0),...dim]);
   }
  }
  for(const t of tri){const x=rankData(...t.map(l=>C.get(l))),vs=[x.su,x.tr,x.ad];inc(acc.tri,t.join(','),vs);R.tri[t.join(',')]=vs;}
  for(const [t,u] of pair){
   const T=t.map(l=>C.get(l)),U=u.map(l=>C.get(l));
   const [num,den]=def(...T),im=over(den),W=U.map(Q=>sum(def(...T.map(L=>int(L,Q)))[0].map(im))),x=rankData(...W),vs=[num.length-den.length,...x.r,...x.pair,x.ad];
   inc(acc.pair,t.join(',')+';'+u.join(','),vs);R.pair[t.join(',')+';'+u.join(',')]=vs;
  }
  for(const [t,z] of ts){
   const T=t.map(a=>C.get(a)),[u,v]=z.map(a=>C.get(a)),dia=int(u,v);
   const f=w=>{const [N,D]=def(...T.map(L=>int(L,w)));return N.length-D.length;};
   const vs=[f(u),f(v),f(dia)];inc(acc.ts,t.join(',')+';'+z.join(','),vs);R.ts[t.join(',')+';'+z.join(',')]=vs;
  }
  perMask.push(R);
 }
 const n=perMask.reduce((s,x)=>s+x.n,0),rank=16*n;
 const bad={trip:[],frame:[],tri:[],pair:[],ts:[]};
 for(const [L,f] of [['trip',3],['frame',4]])for(const [k,v] of Object.entries(acc[L]))if(v[0]!==rank||v.slice(1).some(x=>x*(1<<f)!==rank))bad[L].push([k,v]);
 for(const [k,v] of Object.entries(acc.tri))if(6*v[0]!==5*rank||6*v[1]!==rank||12*v[2]!==rank)bad.tri.push([k,v]);
 // Joint positive type expected ranks on Δ_T: single upper marks have factor 1/2, pair 1/4.
 for(const [k,v] of Object.entries(acc.pair))if(12*v[0]!==rank||v.slice(1,4).some(x=>24*x!==rank)||v.slice(4,7).some(x=>48*x!==rank)||144*v[7]!==rank)bad.pair.push([k,v]);
 for(const [k,v] of Object.entries(acc.ts))if(v.some((x,i)=>x*(i===2?48:24)!==rank))bad.ts.push([k,v]);
 return {counts:{trip:trip.length,frame:frame.length,tri:tri.length,ts:ts.length,pair:pair.length},rank,bad,perMask,acc};
}
const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]], opp=[[0,5],[1,4],[2,3]], tri=[[0,1,3],[0,2,4],[1,2,5],[3,4,5]];
const perm=L=>L.length?L.flatMap((x,i)=>perm(L.filter(y=>y!==x)).map(z=>[x,...z])):[[]];
const vertexPerms=perm([0,1,2,3]);
const norm=c=>{const M=new Map();return c.map(x=>{if(!M.has(x))M.set(x,M.size);return M.get(x);});};
const key=c=>vertexPerms.map(p=>norm(edges.map(([a,b])=>c[edges.findIndex(([x,y])=>Math.min(p[a],p[b])===x&&Math.max(p[a],p[b])===y)])).join("")).sort()[0];
const reps={};
for(let j=0;j<6**6;j++){
 const c=edges.map((_,i)=>Math.floor(j/6**i)%6);
 if(c.join("")!==norm(c).join("")||opp.some(([x,y])=>c[x]===c[y])||tri.some(t=>new Set(t.map(x=>c[x])).size===3))continue;
 const k=key(c);reps[k]=(reps[k]??0)+1;
}
if(JSON.stringify(Object.keys(reps).sort())!==JSON.stringify(["000111","000112"]))throw Error('color orbits');
console.log(JSON.stringify({orbits:reps}));
for(const k of Object.keys(reps).sort()){
 const O=nilpotentFrameTests([...k].map(Number));
 if(Object.entries(O.bad).some(([x,v])=>x!=='pair'&&v.length))throw Error('unexpected rank');
 const ppHist={};
 for(const row of Object.values(O.acc.pair)){
  if((144*row[7])%O.rank)throw Error('nonintegral relative defect');
  const val=144*row[7]/O.rank;ppHist[val]=(ppHist[val]??0)+1;
  if(row.slice(1,4).some(v=>24*v!==O.rank)||row.slice(4,7).some(v=>48*v!==O.rank))throw Error('unexpected induced ranks');
 }
 const expected=k==="000111"?{"1":18,"3":12}:{"1":26,"3":4};
 if(JSON.stringify(ppHist)!==JSON.stringify(expected))throw Error('PP histogram');
 console.log(JSON.stringify({coloring:k,rank:O.rank,tests:O.counts,relativeDefects:ppHist,failures:O.bad.pair}));
}
