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

const N=120,mr=[1,2,4],Hes={1:[3,5],2:[3],4:[5]};
const pw=I(N).map(i=>1n<<BigInt(i)), zero120=()=>Array(N).fill(0n);
const bitrow=(u,m)=>u.reduce((z,x,j)=>(x&1)?z^pw[8*(m-1)+j]:z,0n);
const apply2=(A,v)=>{let x=0n;for(let i=0;i<N&&v;i++,v>>=1n)if(v&1n)x^=A[i];return x;};
const dot2=(x,y)=>{let z=x&y,s=0;while(z){z&=z-1n;s^=1;}return s;};
const tr=(A)=>I(N).map(i=>A.reduce((z,x,j)=>((x>>BigInt(i))&1n)?z^pw[j]:z,0n));
function rank2(V){
 const P=new Map();
 for(let v of V)while(v){const c=v.toString(2).length-1;if(!P.has(c)){P.set(c,v);break;}v^=P.get(c);}
 return P.size;
}
const W=L.flatMap(m=>C[m].word);
let edges=0,modes=0;
const dif=Object.fromEntries(mr.map(h=>[h,zero120()]));
for(const m of L)for(const h of mr){
 if(!(m&h)||pop(m&7)<2)continue;
 const t=m^h, B=hom(C[m],C[t],h,7^h).K;
 if(!B.length)throw ["no pure selected native edge",m,h];
 edges++;modes+=B.length;
 for(const u of B)for(const [a,w] of u.entries())dif[h][8*(m-1)+a]^=bitrow(w,t);
}
const mk=d=>V=>V.reduce((z,i)=>z^pw[i],0n);
const all=[
  Object.fromEntries(mr.map(h=>[h,W.map((w,i)=>(w&h?pw[i]:0n)^dif[h][i])])),
  Object.fromEntries(mr.map(h=>[h,tr(W.map((w,i)=>(w&h?pw[i]:0n)^dif[h][i])).map((c,i)=>c^pw[i])]))
];
const result=[];
for(const [d,Ds] of all.entries()){
 const signed=W.map(w=>d?(w^7):w);
 const px=Object.fromEntries(mr.map(h=>[h,signed.flatMap((w,i)=>w&h?[i]:[])]));
 const positive=Object.fromEntries(mr.map(h=>[h,mk(d)(px[h])]));
 const marks=Object.fromEntries(L.map(l=>[l,L.flatMap(m=>(d?C[m].ann:C[m].mark)[l].map(x=>bitrow(x,m)))]));
 const ann=Object.fromEntries(L.map(l=>[l,L.flatMap(m=>(d?C[m].mark:C[m].ann)[l].map(x=>bitrow(x,m)))]));
 const checks={d,markRanks:L.map(l=>rank2(marks[l])),idemp:0,image:0,fixed:0,carried:0,comm:[],rank:[]};
 for(const h of mr){
  const A=Ds[h],P=positive[h];
  if(rank2(marks[h])!==px[h].length||marks[h].some(c=>c&~P))throw ["literal positive different from actual natural rank",h,d];
  for(const [i,x] of A.entries()){
   if(apply2(A,x)!==x)throw "not idempotent";checks.idemp++;
   if(x&~P)throw "image outside";checks.image++;
   if(signed[i]&h){if(x!==pw[i])throw "literal not fixed";checks.fixed++;}
  }
  for(const l of L.filter(l=>!(h&l)))for(const x of marks[l]){
   const y=apply2(A,x);
   for(const z of ann[l]){if(dot2(y,z))throw ["actual native carry fail",h,d,l];checks.carried++;}
  }
  for(const p of Hes[h]){
   const S=marks[p],M=S.map(v=>apply2(A,v)),r=rank2(M);
   if(S.length!==px[h].length||r!==px[h].length)throw ["partner not unit",h,p,d,r];
   checks.rank.push([h,p,px[h].length,S.length,r]);
  }
 }
 for(const [i,h] of mr.entries())for(const k of mr.slice(i+1)){
  let n=0;
  for(let j=0;j<N;j++)if(apply2(Ds[h],Ds[k][j])!==apply2(Ds[k],Ds[h][j]))n++;
  if(n)throw ["pair doesn't commute",d,h,k,n];
  checks.comm.push([h,k,N,n]);
 }
 result.push(checks);
}
const old=all.map((D,d)=>{
 const words=W.map(x=>d?(x^7):x);
 return {d,word:I(8).map(w=>words.filter(z=>w===z).length),
 ranks:mr.flatMap(h=>Hes[h].map(p=>{
 const X=L.flatMap(m=>(d?C[m].ann:C[m].mark)[p].map(x=>bitrow(x,m)));
 const mask=words.reduce((z,w,i)=>w&h?z^pw[i]:z,0n);
 return [h,p,rank2(X.map(v=>v&mask))];}))};
});console.log(JSON.stringify({edges,modes,result,old},null,2));

