const I=n=>Array.from({length:n},(_,i)=>i);
const y=I(8), v=y.map(i=>y.map(j=>+(i===j))), zero=y.map(_=>0), Z=y.map(_=>zero);
const op=(M,x)=>y.map(i=>M.reduce((t,v,j)=>t+v[i]*x[j],0));
const Mul=(A,B)=>B.map(x=>op(A,x));
const plus=(A,B)=>A.map((v,i)=>v.map((x,j)=>x+B[i][j]));
const minus=(A,B)=>A.map((v,i)=>v.map((x,j)=>x-B[i][j]));
const neg=A=>minus(Z,A);
const pop=x=>x.toString(2).split('1').length-1, dot=(x,y)=>(pop(x&y)&1);
const q=x=>y.map(z=>z===0?1:-dot(x,z));
const span=L=>L.reduce((S,x)=>S.concat(S.map(m=>m^x)),[0]);
const choose=(L,k)=>k===0?[[]]:L.flatMap((a,i)=>choose(L.slice(i+1),k-1).map(z=>[a,...z]));
const perms=L=>L.length?L.flatMap(x=>perms(L.filter(t=>t!==x)).map(l=>[x,...l])):[[]];
const reps=new Map();
for(const l of choose(I(15).map(i=>i+1),4))if(new Set(span(l)).size===16)for(const p of perms(l)){
 const s=p.reduce((u,x,i)=>u|((x>>3)<<i),0);if(!reps.has(s))reps.set(s,p);
}
const translate=x=>y.map(j=>j===0?q(x):v[j].map(k=>dot(j,x)?-k:k));
function pi(i,L){
 const H=span(L), D=H.filter(l=>l<8), t=D.length===8?0:y.find(j=>j&&D.every(a=>!dot(j,a)));
 if(i>=8){const u=translate(i&7),p=y.map(j=>!j||j===t?v[0]:zero);return Mul(Mul(u,p),u);}
 const ext=H.find(x=>x>=8),u=translate(ext&7),
 p=y.map(j=>!j?zero:dot(j,i)?v[j]:v[j^t].map(x=>-x));
 return Mul(Mul(u,p),u);
}
function cell(s,w){
 const f=reps.get(s);
 return f.reduce((a,l,i)=>{const p=pi(l,f.filter((_,k)=>k!==i));return Mul((w>>i)&1?p:minus(v,p),a);},v);
}

const L=I(15).map(i=>i+1),H=[1,2,4], full=[1,2,4,8];
function gFrame(m){
 let h=m&-m,r=1;
 return full.map(i=>{if(i===h)return 8;const z=r+(i&m?8:0);r<<=1;return z;});
}
const val=(A,w)=>A.reduce((z,x,i)=>z^((w>>i&1)?x:0),0);
function gaussUnit(A,n){
 const R=A.map(v=>v.slice()),P=[];let z=0;
 for(let j=0;j<n;j++){
  const i=R.findIndex((v,i)=>i>=z&&Math.abs(v[j])===1);
  if(i<0){if(R.slice(z).some(v=>v[j]))throw ["no unit",j];continue;}
  [R[z],R[i]]=[R[i],R[z]];if(R[z][j]<0)R[z]=R[z].map(x=>-x);
  for(let k=0;k<R.length;k++)if(k!==z&&R[k][j]){const r=R[k][j];R[k]=R[k].map((x,t)=>x-r*R[z][t]);}
  P.push(j);z++;
 }return {B:R.slice(0,z),P};
}
function inv(A){
 const R=gaussUnit(I(8).map(i=>A.map(a=>a[i]).concat(v[i])),8);
 if(R.P.length!==8)throw "not unit original adapted";
 return R.B.map(r=>r.slice(8));
}
const dz=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0), chooseInt=l=>l<8?v.filter((u,i)=>dot(i,l)):[q(l&7)];
function get(m){
 const F=gFrame(m),Proj=H.map((h,i)=>pi(F[i],F.filter((_,k)=>k!==i)));
 const W=[],word=[];
 for(let w=0;w<8;w++){
  const adj=Proj.reduce((A,P,i)=>Mul((w>>i)&1?P:minus(v,P),A),v),U=gaussUnit(adj,8).B;
  for(const a of U){W.push(a);word.push(w);}
 }
 const Q=inv(W),mark=[[]],ann=[[]];
 for(const l of L){
  const u=val(F,l),A0=u<8?v:[q(u&7),...v.slice(1)],B0=inv(A0),
  yes=I(8).map(i=>u<8?dot(i,u)!==0:i===0);
  mark.push(A0.flatMap((a,i)=>yes[i]?[Q.map(x=>dz(a,x))]:[]));
  ann.push(B0.flatMap((a,i)=>!yes[i]?[W.map(x=>dz(a,x))]:[]));
  if(mark[l].some(a=>ann[l].some(b=>dz(a,b))))throw ["mark annih",m,l];
 }
 return {m,F,word,W,Q,mark,ann};
}
const C=Object.fromEntries(L.map(m=>[m,get(m)]));
const dual=a=>({...a,mark:a.ann,ann:a.mark,word:a.word.map(w=>7^w)});
const abs=x=>x<0n?-x:x;
function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a);}
const norm=(a)=>{const d=a.reduce(gcd,0n),j=a.find(x=>x);return d?a.map(x=>x/(j<0n?-d:d)):a;};
function ker(rows,n){
 const P=new Map();
 for(const row of rows){let a=row.map(BigInt);for(let j=0;j<n;j++)if(a[j]){
  if(!P.has(j)){P.set(j,norm(a));break;}
  const b=P.get(j),d=gcd(a[j],b[j]),u=b[j]/d,v=a[j]/d;
  a=norm(a.map((x,k)=>x*u-b[k]*v));
 }}
 return I(n).flatMap(j=>{if(P.has(j))return [];
  let a=I(n).map(k=>BigInt(k===j));
  for(let i=n-1;i>=0;i--)if(P.has(i)){
   const r=P.get(i),u=r[i],z=r.reduce((z,x,k)=>z+x*a[k],0n);
   a=a.map(x=>x*u);a[i]=-z;a=norm(a);
  }
  if(a[j]<0n)a=a.map(x=>-x);
  return [a.map(Number)];
 });
}
const Z8=()=>I(8).map(()=>I(8).map(()=>0));
function hom(A,B,h,guard=0){
 const X=I(8).flatMap(a=>I(8).flatMap(b=>{
  const u=A.word[a],v=B.word[b];
  return (!(u&h)&&(v&h)&&(u&v)===u&&!((u^v)&guard))?[[a,b]]:[];
 }));
 const R=L.filter(l=>!(l&h)).flatMap(l=>A.mark[l].flatMap(a=>B.ann[l].map(b=>X.map(([j,k])=>a[j]*b[k])))).filter(x=>x.some(Boolean));
 const K=ker(R,X.length).map(x=>{
  const M=Z8();X.forEach(([a,b],j)=>M[a][b]=x[j]);return M;
 });
 return {K,X,R};
}

const dimI=d=>I(d).map(i=>I(d).map(j=>+(i===j)));
const invD=(A)=>gaussUnit(I(A.length).map(i=>A.map(a=>a[i]).concat(dimI(A.length)[i])),A.length).B.map(v=>v.slice(A.length));
function applyD(M,v){return I(M[0].length).map(k=>M.reduce((z,x,j)=>z+x[k]*v[j],0));}

function euclidRows(A,n){
 const R=A.map(a=>a.slice());let z=0;
 for(let j=0;j<n;j++){
  const i=R.findIndex((a,k)=>k>=z&&a[j]);
  if(i<0)continue;
  [R[z],R[i]]=[R[i],R[z]];
  for(let k=z+1;k<R.length;k++)while(R[k][j]){
   const q=Math.trunc(R[z][j]/R[k][j]);R[z]=R[z].map((x,i)=>x-q*R[k][i]);
   [R[z],R[k]]=[R[k],R[z]];
  }
  if(R[z][j]<0)R[z]=R[z].map(x=>-x);z++;
 }
 return R.slice(0,z);
}
function invEuclid(A){
 const n=A.length, R=euclidRows(I(n).map(i=>A.map(a=>a[i]).concat(dimI(n)[i])),n);
 if(R.length!==n)throw "not full unit graph basis";
 for(let j=n-1;j>=0;j--){
  if(R[j][j]!==1)throw ["nonunit determinant of graph basis",j,R[j][j]];
  for(let k=0;k<j;k++){const q=R[k][j];R[k]=R[k].map((x,i)=>x-q*R[j][i]);}
 }
 return R.map(r=>r.slice(n));
}
const pts=[0,1,2,4,8], edges=new Map(pts.flatMap((x,i)=>pts.slice(i+1).map((y,j)=>[x^y,[i,j+i+1]])));
const pairs=(P)=>P.flatMap((a,i)=>P.slice(i+1).map(b=>[a,b]));
const std4=dimI(4),st6=dimI(6),p2=pairs(I(4)),zer=d=>I(d).map(()=>0);
const evec=(l)=>{const [i,j]=edges.get(l);return I(4).map(r=>+(r+1===j)-+(r+1===i));};
const wedge=(a,b)=>p2.map(([i,j])=>a[i]*b[j]-a[j]*b[i]);
function graph(F,degree,deco,sign){
 const Fv=I(16).map(l=>val(F,l)), e=H.map(h=>{
  const l=Fv[h];if(!edges.has(l))return deco.includes(l)?std4:std4.map(x=>zer(4));
  const root=evec(l),q=L.find(b=>L.every(x=>dot(b,Fv[x])===+(!!(x&h))));
  const qv=pts.slice(1).map(x=>dot(q,x)),u=dz(root,qv);
  if(Math.abs(u)!==1)throw ["bad graph root",F,h];
  return qv.map(c=>root.map(x=>x*c*u));
 });
 const W=[],word=[];
 for(let w=0;w<8;w++){
  const out=std4.map(v=>e.reduce((a,M,i)=>{const b=applyD(M,a);return w>>i&1?b:b.map((x,j)=>a[j]-x);},v));
  for(const a of euclidRows(out,4)){W.push(a);word.push(w);}
 }
 if(W.length!==4)throw "bad graph split";
 const IW=invEuclid(W),mark=[[]],ann=[[]],std=degree===1?std4:st6;
 const tags=degree===1?word:p2.map(([i,j])=>word[i]|word[j]);
 for(const l of L){
  const u=Fv[l],is=edges.has(u);
  if(!is){mark.push(deco.includes(u)?std:[]);ann.push(deco.includes(u)?[]:std);continue;}
  const v=evec(u),k=v.findIndex(x=>x), A=[v,...std4.filter((_,i)=>i!==k)];
  const B=A.map(a=>IW.map(r=>dz(r,a))),I0=invEuclid(B);
  if(degree===1){mark.push([B[0]]);ann.push(I0.slice(1));}
  else {mark.push(p2.filter(([i])=>!i).map(([i,j])=>wedge(B[i],B[j])));
        ann.push(p2.filter(([i])=>i).map(([i,j])=>wedge(I0[i],I0[j])));}
 }
 if(sign)return {F,word:tags.map(x=>7^x),mark:ann,ann:mark};
 return {F,word:tags,mark,ann};
}
const GL=[];

for(const a of L)for(const b of L)if(a!==b)for(const c of L)if(!span([a,b]).includes(c))
 for(const d of L)if(!span([a,b,c]).includes(d))GL.push([a,b,c,d]);
const sym=(D)=>perms(pts).map(p=>p.slice(1).map(x=>x^p[0])).filter(s=>D.every(l=>D.includes(val(s,l))));
const frameKey=F=>F.map(x=>x.toString(16)).join("");
function representatives(D){
 const S=sym(D), seen=new Set(), reps=[];
 for(const a of GL)if(!seen.has(frameKey(a))){
  reps.push(a);for(const s of S)seen.add(frameKey(a.map(x=>val(s,x))));
 }
 return {S:S.length,reps};
}
const stats={Q:0,triageZero:0,fullRows:0,rawtest:0};
const p=3;
function f3rank(R,n){
 const P=new Map();
 for(let a of R){a=a.map(x=>((x%p)+p)%p);
  for(let i=0;i<n;i++)if(a[i]){
   if(P.has(i)){const b=P.get(i),v=a[i];a=a.map((x,j)=>(x+(p-1)*v*b[j])%p);}
   else{const u=a[i];P.set(i,a.map(x=>x*u%p));break;}
  }
  if(P.size===n)break;
 }return P.size;
}
function strict(A,B,h){
 const V=I(A.word.length).flatMap(a=>I(B.word.length).flatMap(b=>{
  const s=A.word[a],t=B.word[b];return (!(s&h)&&(t&h)&&(s&t)===s)?[[a,b]]:[];
 }));
 if(!V.length)return {V,K:[]};
 const R=L.filter(l=>!(l&h)).flatMap(l=>A.mark[l].flatMap(a=>B.ann[l].map(b=>V.map(([i,j])=>a[i]*b[j])))).filter(x=>x.some(Boolean));
 stats.rawtest++;stats.fullRows+=R.length;
 if(f3rank(R,V.length)===V.length){stats.triageZero++;return {V,K:[]};}
 stats.Q++;return {V,K:ker(R,V.length)};
}
const dims=[];
function scan(deg,D){
 const {S,reps}=representatives(D), hits=[];
 for(const F of reps)for(const s of [0,1]){
  const M=graph(F,deg,D,s);
  for(const [j,z] of [[2,6],[4,7]])for(const [f,g] of [[1,j],[j,1]]){
   const Kx=strict(C[7],M,f);
   if(!Kx.K.length)continue;
   const Uy=Kx.K.flatMap(v=>I(8).filter(a=>C[7].word[a]===0)
     .map(a=>I(M.word.length).map(b=>{if(M.word[b]!==f)return 0;const k=Kx.V.findIndex(([i,j])=>i===a&&j===b);return k<0?0:v[k];})));
   if(Uy.every(u=>u.every(x=>!x)))continue;
   const Kv=strict(M,C[7^1^j],g);
   const Vx=Kv.K.map(v=>I(M.word.length).map(a=>{if(M.word[a]!==f)return 0;const k=Kv.V.findIndex(([i,j])=>i===a&&j===z);return k<0?0:v[k];}));
   if(!Uy.some(u=>Vx.some(v=>dz(u,v))))continue;
   const rr=n=>M.word.length-ker(n,M.word.length).length;
   hits.push([j,f,F,s,rr(Uy),rr(Vx),Kx.K.length,Kv.K.length]);
  }
 }
 return {deg,S,reps:reps.length,hits};
}
console.log(JSON.stringify({g1:scan(1,[15]),g2:scan(2,[13,14,15]),stats},null,2));

