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
let cases=0, raw=0;const listed=[];
for(const i of H)for(const m of L)for(const n of L){
 const a=hom(C[m],C[n],i),b=hom(dual(C[m]),C[n],i);cases+=2;raw+=a.R.length+b.R.length;
 if(b.K.length)throw ["dual cross nonzero",m,n,i];
 const ok=(m&i)&&n===(m^i)&&n!==0;
 if(a.K.length!==(ok?3:0))throw ["primal dimension",m,n,i,a.K.length];
 if(ok)listed.push([i,m,n]);
}
const content=([m,n,h,guard])=>hom(C[m],C[n],h,guard).K;
const matrices=[];
for(const j of [2,4]){
 const A=content([7,6,1,6]),B=content([7,7^j,j,1]),U=content([6,6^j,j,1]),V=content([7^j,6^j,1,6]);
 for(const [a,b,i,T] of [[7,6,1,A],[7,7^j,j,B],[6,6^j,j,U],[7^j,6^j,1,V]]){
  if(T.some(M=>M.some((v,r)=>v.some((x,s)=>x&&C[b].word[s] !== (C[a].word[r]|i)))))throw ["not pure",j,a,b,i];
 }
 const blocks=(u,v,[x,y])=>u.map(A=>v.map(B=>Mul(B,A)[x][y]));
 const q0=j===2?[0,6]:[0,7],q1=j===2?[2,6]:[3,7];
 const e=[blocks(A,U,q0),blocks(B,V,q0),blocks(A,U,q1),blocks(B,V,q1)];
 const ref=[[[0,0],[0,1],[0,j===2?1:-1]],[[0,0],[0,0],[0,0]],[[0,0],[0,1],[0,0]],[[0,0],[0,1],[0,0]]];
 if(JSON.stringify(e)!==JSON.stringify(ref))throw ["bilinear signs differ",j,e];
 matrices.push([j,[A.length,B.length,U.length,V.length],e]);
}
const result={cases,raw,listed,matrices};
const rnk=(A,n)=>n-ker(A,n).length;
const linear=(A, a)=>I(A[0].length).map(k=>A.reduce((z,x,j)=>z+x[k]*a[j],0));
function deficiency(s,t,h,p,M){
 const S=C[s],T=C[t], Kold=S.mark[p], Uold=T.mark[p],
  ix=S.word.flatMap((w,j)=>w&h?[j]:[]),jx=T.word.flatMap((w,j)=>w&h?[j]:[]);
 const K1=ix.map(j=>Kold.map(a=>a[j]));
 const k=ker(K1,Kold.length).map(x=>linear(Kold,x));
 const proj=Uold.map(x=>x.map((u,j)=>(T.word[j]&h)?u:0));
 const G=gaussUnit(proj,8), remain=jx.filter(j=>!G.P.includes(j));
 const F=k.map(a=>{
   let v0=op(M,a);
   for(const [j,g] of G.P.entries()){const c=v0[g];if(c)v0=v0.map((x,t)=>x-c*G.B[j][t]);}
   return remain.map(j=>v0[j]);
 });
 return {F, check:[ix.length,jx.length,Kold.length,Uold.length,Kold.length-k.length,G.P.length,k.length,remain.length]};
}
const dt=(A)=>A.length===1?A[0][0]:A[0].reduce((z,x,i)=>z+((i%2)?-1:1)*x*dt(A.slice(1).map(a=>a.filter((_,k)=>k!==i))),0);
const checks=[];
for(const j of [2,4]){
 for(const [s,t,h,p,markG,want] of [[7,6,1,1^j,6,[1,1,1]],[7,7^j,j,1^j,1,[1,1,1]],[7^j,6^j,1,j===2?5:3,6,[1,2]]]){
  const Ms=content([s,t,h,markG]),out=Ms.map(M=>deficiency(s,t,h,p,M)), Z=out.map(x=>x.F);
  if(!out.every(x=>JSON.stringify(x.check)===JSON.stringify([1,4,4,1,1,1,3,3])))throw ["not actual primitive deficiency",s,t,h,p,out];
  if(JSON.stringify(Z.map(x=>rnk(x,3)))!==JSON.stringify(want))throw "wrong separated ranks";
  const S=I(3).map(i=>I(3).map(k=>Z.reduce((z,a)=>z+a[i][k],0))),d=dt(S);
  if(Math.abs(d)!==1)throw ["needed unit",s,t,h,p,d];
  checks.push([j,s,t,h,p,d,Z.map(x=>rnk(x,3)),Z]);
 }
}
result.deficiency=checks;

const stats={checks:0,twoPivots:0,max:"1"};
const pow=x=>{x=abs(x);return x && !(x&(x-1n));};
function rankOdd(A,n){
 let R=A.filter(v=>v.some(Boolean)).map(v=>v.map(BigInt)),z=0;
 while(R.length){
  let j=-1,k=-1;
  for(let u=0;u<R.length;u++){const i=R[u].findIndex(x=>abs(x)===1n);if(i>=0){j=u;k=i;break;}}
  if(j<0)for(let u=0;u<R.length;u++){const i=R[u].findIndex(pow);if(i>=0){j=u;k=i;break;}}
  if(j<0)throw ["no dyadic pivot",n,R.map(a=>a.map(String))];
  const p=R.splice(j,1)[0],r=p[k];z++;if(abs(r)>1n)stats.twoPivots++;
  if(abs(r)>BigInt(stats.max))stats.max=String(abs(r));
  R=R.flatMap(w=>{
   if(!w[k])return [w];
   const q=w[k],v=w.map((x,i)=>x*r-q*p[i]),g=v.reduce(gcd,0n);
   return !g?[]:[v];
  });
 }return z;
}
function both(A,B,i,guard){
 const Y=hom(A,B,i,guard), d=Y.X.length;
 if(rankOdd(Y.R,d)!==d-Y.K.length)throw ["wrong all-odd rank",A.m,B.m,i,guard];
 const K=Y.K.map(M=>Y.X.map(([a,b])=>M[a][b]));
 if(rankOdd(K,d)!==K.length)throw ["kernel basis may drop at odd",A.m,B.m,i,guard];
 stats.checks++;
}
for(const i of H)for(const m of L)for(const n of L){both(C[m],C[n],i,0);both(dual(C[m]),C[n],i,0);}
for(const j of [2,4])for(const [a,b,i,w] of [[7,6,1,6],[7,7^j,j,1],[6,6^j,j,1],[7^j,6^j,1,6]])both(C[a],C[b],i,w);
result.odd=stats;
console.log(JSON.stringify(result,null,2));

