
function degreeOneNaturalCompanionQuartets(){
const L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],P=[3,5,7],V=[0,1,2,4,8],S=[0,2,4,6],d=4,n=16;
const v=(n,g)=>Array.from({length:n},(_,j)=>g(j)), id=n=>v(n,i=>v(n,j=>+(i===j))),I=id(4),I0=id(n),z=n=>Array(n).fill(0);
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
const ap=(x,M)=>{
 const u=z(M[0].length);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<u.length;j++)u[j]+=x[i]*M[i][j];return u;
};
const tr=M=>v(M[0].length,j=>M.map(w=>w[j])),minus=(a,b)=>a.map((x,j)=>x-b[j]),is0=x=>x.every(y=>!y);
const gp=(f,x)=>f.reduce((s,a,j)=>s^((x&(1<<j))?a:0),0),bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;};
const avec=[z(4),...I],edges=new Map();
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
 Pos[x]=x===15?I:[];Ann[x]=x===15?[]:I;
}else{
 const a=edges.get(x).v,t=a.findIndex(v=>Math.abs(v)===1);
 const B=[a,...I.filter((_,j)=>j!==t)];
 Pos[x]=[a];Ann[x]=tr(inv(B)).slice(1);
}
function native(A){
 const mask=Object.fromEntries(H.map(h=>[h,L.find(k=>L.every(l=>bt(k,gp(A,l))===+(!!(l&h))))]));
 const ps=Object.fromEntries(H.map(h=>[h,V.slice(1).map(l=>bt(mask[h],l))]));
 const E=Object.fromEntries(H.map(h=>{
  const l=gp(A,h);
  if(!edges.has(l))return [h,I.map(u=>u.map(x=>(l===15?x:0)))];
  const a=edges.get(l).v,p=ps[h],den=dot(p,a);if(Math.abs(den)!==1)throw Error("not active vertex comparison");
  return [h,p.map(x=>a.map(y=>x*y*den))];
 }));
 const P=Object.fromEntries(L.map(l=>[l,Pos[gp(A,l)]])),Q=Object.fromEntries(L.map(l=>[l,Ann[gp(A,l)]]));
 return {A,mask,ps,E,P,Q};
}
function coords(B){
 if(!B.length)return _=>[];
 const R=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
 for(let j=0;j<4;j++){let i=h;while(i<R.length&&Math.abs(R[i][j])!==1)i++;
  if(i===R.length){if(R.slice(h).some(a=>a[j]))throw Error('not unit target coordinates');continue;}
  [R[h],R[i]]=[R[i],R[h]];if(R[h][j]===-1)R[h]=R[h].map(x=>-x);
  for(let z=0;z<R.length;z++)if(z!==h&&R[z][j]){const c=R[z][j];R[z]=R[z].map((x,k)=>x-c*R[h][k]);}h++;ps.push(j);
 }
 if(h!==B.length)throw Error('target basis not full');
 const M=R.map(v=>v.slice(4));return x=>ap(ps.map(j=>x[j]),M);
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
  occ=S.map((s,i)=>W[i].P[1].length!==0),H0=occ.flatMap((x,j)=>x?[j]:[]),r=H0.length,q=occ.findIndex((_,j)=>W[j].P[1].length===4);
 if(W.some(T=>p.some((x,j)=>T.ps[1][j]!==x)))throw Error('not same phi1');
 function cross(h){
  const u=edges.get(gp(A,h));if(!u)return false;
  const r=parts[u.ij[0]],v=[0,...W[0].ps[h]].filter((_,j)=>parts[j]!==r);
  return new Set(v).size>1;
 }
 const effective=[2,4].filter(cross);
 if(q>=0&&effective.length===2)return {bad:true,part:parts,full:q,F,occ};
 const u=W.map(T=>{
  const a=edges.get(gp(T.A,1));
  if(a){const z=dot(p,a.v);if(Math.abs(z)!==1)throw Error('head not transverse');return a.v.map(x=>x*z);}
  const b=[...edges.values()].find(v=>Math.abs(dot(p,v.v))===1);
  let u=b.v.map(x=>x*dot(p,b.v));
  for(const h of [2,4])if(edges.has(gp(T.A,h)))u=minus(u,ap(u,T.E[h]));
  if(dot(p,u)!==1)throw Error('no integral unit split');return u;
 });
 function M(s){
  if(occ[s])return v(4,j=>+(j===s));
  if(r===0)return z(4);
  if(r===1||r===3)return occ.map(Number);
  if(r===2){const m=occ.flatMap((x,j)=>!x?[j]:[]);return v(4,j=>+(j===H0[m.indexOf(s)]));}
  throw Error('unhandled scalar occupancy');
 }
 const d0=s=>effective.length?S[s]&effective[0]?-1:1:1;
 const Q1=I0.map((_,i)=>{
  const s=i/4|0,b=i%4,x=I[b],a=p[b],k=x.map((v,j)=>v-a*u[s][j]),R=M(s);
  return W.flatMap((T,t)=>u[t].map((v,j)=>a*R[t]*v+(t===q?k[j]*(p[j]?d0(s)*d0(q):1):0)));
 });
 const nativeMat=h=>I0.map((_,i)=>{
  const s=i/4|0,j=i%4;return W.flatMap((A,k)=>k===s?A.E[h][j]:z(4));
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
  function aa(a,x){return W.flatMap((_,j)=>a===j?x:z(4));}
  for(let i=0;i<3;i++){
   const h=H[i],Q=RR[i];
   for(let j=0;j<W.length;j++)for(const x of W[j][ac][h]){
    const v=aa(j,x);if(ap(v,Q).some((y,k)=>y!==v[k]))throw Error('not literally identity');ident[g]++;
   }
   for(const v of Q)for(let s=0;s<4;s++)for(const x of W[s][an][h]){
    if(dot(x,v.slice(4*s,4*s+4)))throw Error('not literal image');heads[g]++;
   }
   for(const l of L)if(!(l&h))for(let s=0;s<4;s++)for(const x of W[s][ac][l]){
    const u=ap(aa(s,x),Q);
    for(let t=0;t<4;t++)for(const y of W[t][an][l]){
     if(dot(y,u.slice(4*t,4*t+4)))throw Error('not genuine K carry');
     counter[g]++;
    }
   }
  }
  const C=W.map(T=>coords(T[ac][1]));
  for(const l of P){
   const M=W.flatMap((T,s)=>T[ac][l].map(x=>{const y=ap(aa(s,x),RR[0]);return C.flatMap((f,j)=>f(y.slice(4*j,4*j+4)));}));
   const rank=W.reduce((s,T)=>s+T[ac][1].length,0);
   if(M.length!==rank||M.some(v=>v.length!==rank))throw Error('wrong literal source/target ranks');const de=det0(M);
   if(de!==1n&&de!==-1n)throw Error('not exact unit comparison');
   compare.push([dual,l,rank,String(de)]);
  }
 }
 return {bad:false,full:q,eff:effective.length,counter,ident,heads,compare};
}
const seen=new Set(),histo={},carries=[0,0],ids=[0,0],ims=[0,0],scope={},reps=[];
let total=0,bad=0;
for(const a of L)for(const b of L)if(b!==a)for(const c of L)if(c!==a&&c!==b&&c!==(a^b)){
 const Z=[0,a,b,a^b,c,c^a,c^b,a^b^c];
 for(const d of L)if(!Z.includes(d)){
  const A=[a,b,c,d],k=A.join(",");if(seen.has(k))continue;
  for(const u of S)seen.add([a^gp(A,u),b,c,d].join(","));
  total++;
  const got=atlas(A);
  if(got.bad){bad++;if(reps.length<5)reps.push(A);continue;}
  const ty=(got.full>=0?"full":"none")+":"+got.eff;scope[ty]=(scope[ty]??0)+1;
  for(let i=0;i<2;i++){carries[i]+=got.counter[i];ids[i]+=got.ident[i];ims[i]+=got.heads[i];}
  for(const [dual,l,rank,de]of got.compare){
   const k=[dual,l,rank,de].join(":");histo[k]=(histo[k]??0)+1;
  }
 }
}
if(seen.size!==20160||total!==5040)throw Error('wrong regular raw calibrated atlas');
return {total,bad,good:total-bad,scope,carries,ids,ims,reps,histo};
}

const m=degreeOneNaturalCompanionQuartets(),s0={"none:0":2064,"none:1":1536,"none:2":96,"full:0":936,"full:1":384};
if(m.total!==5040||m.bad!==24||m.good!==5016||JSON.stringify(m.scope)!==JSON.stringify(s0)||
 m.carries.some(x=>x!==3817152)||Object.values(m.histo).reduce((a,b)=>a+b,0)!==30096)throw Error('wrong literal calibrated G1 four-orbit data');
console.log(JSON.stringify(m,null,2));
