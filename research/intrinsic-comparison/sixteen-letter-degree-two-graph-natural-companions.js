
function degreeTwoNaturalCompanionQuartets(){
const L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],P=[3,5,7],V=[0,1,2,4,8],S=[0,2,4,6],d=6,n=24,full=[13,14,15],Wedge=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const v=(n,g)=>Array.from({length:n},(_,j)=>g(j)), id=n=>v(n,i=>v(n,j=>+(i===j))),I=id(4),I6=id(6),I0=id(n),z=n=>Array(n).fill(0);
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
const ap=(x,M)=>{
 const u=z(M[0].length);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<u.length;j++)u[j]+=x[i]*M[i][j];return u;
};
const tr=M=>v(M[0].length,j=>M.map(w=>w[j])),minus=(a,b)=>a.map((x,j)=>x-b[j]),is0=x=>x.every(y=>!y);
const gp=(f,x)=>f.reduce((s,a,j)=>s^((x&(1<<j))?a:0),0),bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;};
const avec=[z(4),...I],edges=new Map(),w=(a,b)=>Wedge.map(([i,j])=>a[i]*b[j]-a[j]*b[i]), wedgeM=A=>Wedge.map(([i,j])=>w(A[i],A[j]));
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)edges.set(V[i]^V[j],{v:minus(avec[j],avec[i]),ij:[i,j]});
function inv(A){
 const n=A.length,B=A.map((v,j)=>v.concat(id(n)[j]));
 for(let i=0;i<n;i++){
  const j=B.findIndex((v,j)=>j>=i&&Math.abs(v[i])===1);if(j<0)throw Error('not integral unit basis');[B[i],B[j]]=[B[j],B[i]];
  if(B[i][i]===-1)B[i]=B[i].map(x=>-x);
  for(let k=0;k<n;k++)if(k!==i&&B[k][i]){const c=B[k][i];B[k]=B[k].map((x,t)=>x-c*B[i][t]);}
 }return B.map(v=>v.slice(n));
}
const Pos={},Ann={};
for(const x of L)if(!edges.has(x)){
 Pos[x]=full.includes(x)?I6:[];Ann[x]=full.includes(x)?[]:I6;
}else{
 const a=edges.get(x).v,t=a.findIndex(v=>Math.abs(v)===1);
 const B=[a,...I.filter((_,j)=>j!==t)];
 const BB=wedgeM(B);Pos[x]=BB.slice(0,3);Ann[x]=tr(inv(BB)).slice(3);
}
function native(A){
 const mask=Object.fromEntries(H.map(h=>[h,L.find(k=>L.every(l=>bt(k,gp(A,l))===+(!!(l&h))))]));
 const ps=Object.fromEntries(H.map(h=>[h,V.slice(1).map(l=>bt(mask[h],l))]));
 const E=Object.fromEntries(H.map(h=>{
  const l=gp(A,h);
  if(!edges.has(l))return [h,I.map(u=>u.map(x=>(full.includes(l)?x:0)))];
  const a=edges.get(l).v,p=ps[h],den=dot(p,a);if(Math.abs(den)!==1)throw Error("not active vertex comparison");
  return [h,p.map(x=>a.map(y=>x*y*den))];
 }));
 const P=Object.fromEntries(L.map(l=>[l,Pos[gp(A,l)]])),Q=Object.fromEntries(L.map(l=>[l,Ann[gp(A,l)]]));
 const E6=Object.fromEntries(H.map(h=>[h,wedgeM(I.map((v,j)=>minus(v,E[h][j]))).map((w,j)=>minus(I6[j],w))]));
 return {A,mask,ps,E,E6,P,Q};
}
function coords(B){
 if(!B.length)return _=>[];
 const R=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
 for(let j=0;j<6;j++){let i=h;while(i<R.length&&Math.abs(R[i][j])!==1)i++;
  if(i===R.length){if(R.slice(h).some(a=>a[j]))throw Error('not unit target coordinates');continue;}
  [R[h],R[i]]=[R[i],R[h]];if(R[h][j]===-1)R[h]=R[h].map(x=>-x);
  for(let z=0;z<R.length;z++)if(z!==h&&R[z][j]){const c=R[z][j];R[z]=R[z].map((x,k)=>x-c*R[h][k]);}h++;ps.push(j);
 }
 if(h!==B.length)throw Error('target basis not full');
 const M=R.map(v=>v.slice(6));return x=>ap(ps.map(j=>x[j]),M);
}
function det0(A){
 const n=A.length;if(A.some(v=>v.length!==n))throw Error('not square');if(!n)return 1n;
 const R=A.map(v=>v.map(BigInt));let d=1n,s=1n;
 for(let k=0;k<n-1;k++){
  let j=k;while(j<n&&!R[j][k])j++;
  if(j===n)return 0n;if(j!==k){[R[k],R[j]]=[R[j],R[k]];s=-s;}
  const q=R[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const B=q*R[i][j]-R[i][k]*R[k][j];if(B%d)throw Error('not Bareiss divisible');R[i][j]=B/d;
  }
  for(let i=k+1;i<n;i++)R[i][k]=0n;d=q;
 }
 return s*R[n-1][n-1];
}
function atlas(A){
 const F=S.map(t=>[A[0]^gp(A,t),...A.slice(1)]),W=F.map(native),p=W[0].ps[1],parts=[0,...p],
  occ=S.map((s,i)=>W[i].P[1].length!==0),fullOcc=S.map((s,i)=>W[i].P[1].length===6),q=fullOcc.filter(Boolean).length;
 if(W.some(T=>p.some((x,j)=>T.ps[1][j]!==x)))throw Error('not same phi1');
 function cross(h){
  const u=edges.get(gp(A,h));if(!u)return false;
  const r=parts[u.ij[0]],v=[0,...W[0].ps[h]].filter((_,j)=>parts[j]!==r);
  return new Set(v).size>1;
 }
 const effective=[2,4].filter(cross);
 
 const split=effective.length===2;
 const groups=split?[[0,3],[1,2]]:[[0,1,2,3]];
 const imbalance=B=>groups[0].filter(j=>B[j]).length!==groups[1].filter(j=>B[j]).length;
 if(split&&(imbalance(occ)||imbalance(fullOcc)))return {bad:true,part:parts,full:q,F,occ,why:[imbalance(occ),imbalance(fullOcc)]};
 const u=W.map(T=>{
  const a=edges.get(gp(T.A,1));
  if(a){const z=dot(p,a.v);if(Math.abs(z)!==1)throw Error('head not transverse');return a.v.map(x=>x*z);}
  const b=[...edges.values()].find(v=>Math.abs(dot(p,v.v))===1);
  let u=b.v.map(x=>x*dot(p,b.v));
  for(const h of [2,4])if(edges.has(gp(T.A,h)))u=minus(u,ap(u,T.E[h]));
  if(dot(p,u)!==1)throw Error('no integral unit split');return u;
 });

 function M(s,occ){
  const grp=groups.find(g=>g.includes(s)),H0=grp.filter(j=>occ[j]),r=H0.length;
  if(occ[s])return v(4,j=>+(j===s));
  if(r===0)return z(4);
  if(r===1||r===3)return v(4,j=>+(grp.includes(j)&&occ[j]));
  if(r===2){const m=grp.filter(j=>!occ[j]);return v(4,j=>+(j===H0[m.indexOf(s)]));}
  throw Error('unhandled scalar occupancy');
 }
 const d0=s=>effective.length?S[s]&effective[0]?-1:1:1;
 const Q1=I0.map((_,i)=>{
  const s=i/6|0,b=i%6,[a,c]=Wedge[b],k=I[a].map((x,j)=>p[a]*I[c][j]-p[c]*I[a][j]);
  const c0=I6[b].map((x,j)=>x-w(u[s],k)[j]),R=M(s,occ),F=M(s,fullOcc);
  return W.flatMap((T,t)=>{
   const g=d0(s)*d0(t),N=w(u[t],k.map((x,j)=>x*(p[j]?g:1)));
   return N.map((x,j)=>R[t]*x+F[t]*c0[j]*((p[Wedge[j][0]]+p[Wedge[j][1]])%2?g:1));
  });
 });
 const nativeMat=h=>I0.map((_,i)=>{
  const s=i/6|0,j=i%6;return W.flatMap((A,k)=>k===s?A.E6[h][j]:z(6));
 });
 const R=[Q1,nativeMat(2),nativeMat(4)],tag=[];
 for(let i=0;i<3;i++){
  if(R[i].some((v,j)=>ap(v,R[i]).some((y,k)=>y!==v[k])))throw Error('not idempotent');
  for(let j=0;j<i;j++)if(R[i].some((v,k)=>{const a=ap(v,R[j]),b=ap(R[j][k],R[i]);return a.some((x,m)=>x!==b[m]);}))throw Error('not commuting');
 }
 const compare=[],counter=[0,0],ident=[0,0],heads=[0,0];
 for(const dual of [false,true]){
  const ac=dual?"Q":"P",an=dual?"P":"Q",g=dual?1:0;
  const RR=dual?R.map(A=>tr(A).map((w,j)=>I0[j].map((a,k)=>a-w[k]))):R;
  function aa(a,x){return W.flatMap((_,j)=>a===j?x:z(6));}
  for(let i=0;i<3;i++){
   const h=H[i],Q=RR[i];
   for(let j=0;j<W.length;j++)for(const x of W[j][ac][h]){
    const v=aa(j,x);if(ap(v,Q).some((y,k)=>y!==v[k]))throw Error('not literally identity');ident[g]++;
   }
   for(const v of Q)for(let s=0;s<4;s++)for(const x of W[s][an][h]){
    if(dot(x,v.slice(6*s,6*s+6)))throw Error('not literal image');heads[g]++;
   }
   for(const l of L)if(!(l&h))for(let s=0;s<4;s++)for(const x of W[s][ac][l]){
    const u=ap(aa(s,x),Q);
    for(let t=0;t<4;t++)for(const y of W[t][an][l]){
     if(dot(y,u.slice(6*t,6*t+6)))throw Error('not genuine K carry');
     counter[g]++;
    }
   }
  }
  const C=W.map(T=>coords(T[ac][1]));
  for(const l of P){
   const M=W.flatMap((T,s)=>T[ac][l].map(x=>{const y=ap(aa(s,x),RR[0]);return C.flatMap((f,j)=>f(y.slice(6*j,6*j+6)));}));
   const rank=W.reduce((s,T)=>s+T[ac][1].length,0);
   if(M.length!==rank||M.some(v=>v.length!==rank))throw Error('wrong literal source/target ranks');const de=det0(M);
   if(de!==1n&&de!==-1n)throw Error('not exact unit comparison');
   compare.push([dual,l,rank,String(de)]);
  }
 }
 return {bad:false,full:q,eff:effective.length,counter,ident,heads,compare};
}
const seen=new Set(),histo={},carries=[0,0],ids=[0,0],ims=[0,0],scope={},reps=[];
let total=0,bad=0,why={};
for(const a of L)for(const b of L)if(b!==a)for(const c of L)if(c!==a&&c!==b&&c!==(a^b)){
 const Z=[0,a,b,a^b,c,c^a,c^b,a^b^c];
 for(const d of L)if(!Z.includes(d)){
  const A=[a,b,c,d],k=A.join(",");if(seen.has(k))continue;
  for(const u of S)seen.add([a^gp(A,u),b,c,d].join(","));
  total++;
  const got=atlas(A);
  if(got.bad){bad++;why[got.why.join()] = (why[got.why.join()]??0)+1;if(reps.length<5)reps.push(A);continue;}
  const ty=got.full+":"+got.eff;scope[ty]=(scope[ty]??0)+1;
  for(let i=0;i<2;i++){carries[i]+=got.counter[i];ids[i]+=got.ident[i];ims[i]+=got.heads[i];}
  for(const [dual,l,rank,de]of got.compare){
   const k=[dual,l,rank,de].join(":");histo[k]=(histo[k]??0)+1;
  }
 }
}
if(seen.size!==20160||total!==5040)throw Error('wrong regular raw calibrated atlas');
return {total,bad,good:total-bad,scope,carries,ids,ims,reps,histo,why};
}


const m=degreeTwoNaturalCompanionQuartets(),s0={"0:0":828,"0:1":948,"2:0":540,"2:1":180,"1:0":1584,"1:1":792,"3:0":48};
if(m.total!==5040||m.bad!==120||m.good!==4920||JSON.stringify(m.scope)!==JSON.stringify(s0)||
 m.carries.some(x=>x!==11461824)||Object.values(m.histo).reduce((a,b)=>a+b,0)!==29520||
 JSON.stringify(m.why)!==JSON.stringify({"true,false":48,"false,true":72}))throw Error('wrong literal calibrated G2 four-orbit data');
console.log(JSON.stringify(m,null,2));
