const result=(()=>{
const P=Array.from({length:15},(_,i)=>i+1), Y=Array.from({length:8},(_,i)=>i);
const pop=x=>x.toString(2).split('1').length-1, dot=(x,y)=>pop(x&y)&1;
const e=k=>Y.map(j=>+(j===k));const q=x=>Y.map((_,y)=>y===0?1:-dot(x,y));
const choose=(xs,k,i=0)=>!k?[[]]:xs.slice(i).flatMap((a,m)=>choose(xs,k-1,i+m+1).map(z=>[a,...z]));
const span=a=>[...new Set(a.reduce((S,x)=>S.concat(S.map(b=>b^x)),[0]))];
const F=choose(P,4).filter(a=>span(a).length===16);
const apply=(M,v)=>Y.map(i=>M.reduce((z,x,j)=>z+v[j]*x[i],0));
const prod=(A,B)=>B.map(x=>apply(A,x));
const J=Y.map(e), Z=()=>Y.map(_=>0), eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), trans=x=>Y.map(y=>y===0?q(x):e(y).map(v=>dot(x,y)?-v:v));
function pi(i,L){
 const H=span(L), D=H.filter(l=>l<8), t=D.length===8?0:Y.find(y=>y&&D.every(a=>!dot(y,a)));
 if(i>=8){
  const u=trans(i&7),p=Y.map(y=>!y||y===t?e(0):Z());
  return prod(prod(u,p),u);
 }
 const ext=H.find(x=>x>=8),u=trans(ext&7),
  p=Y.map(y=>!y?Z():dot(y,i)?e(y):e(y^t).map(x=>-x));
 return prod(prod(u,p),u);
}
function ok(M,l){
 if(l<8)return Y.filter(y=>dot(l,y)).every(y=>M[y].every((x,j)=>!x||dot(l,j)));
 const a=q(l&7),u=apply(M,a);return eq(u,a.map(x=>x*u[0]));
}
const zs=J.map(_=>Z()),add=(A,B)=>A.map((v,i)=>v.map((x,j)=>x+B[i][j])),neg=A=>A.map(v=>v.map(x=>-x)), comp=A=>add(J,neg(A));
function re(p,i,bits, pos){let m=pos?p[i]:comp(p[i]), k=0;
 for(let j=0;j<4;j++)if(j!==i){m=prod(m,(bits>>k&1)?p[j]:comp(p[j]));k++;}
 return m;
}
function preserves(M,l){
 if(l<8)return Y.filter(y=>dot(l,y)).every(y=>M[y].every((x,j)=>!x||dot(l,j)));
 const a=q(l&7),u=apply(M,a);return eq(u,a.map(x=>x*u[0]));
}
function make(a,i,j){
 const b=a.map((x,k)=>k===i?x^a[j]:x);
 const M=a.map((u,k)=>pi(u,a.filter((v,j)=>k!==j))),N=b.map((u,k)=>pi(u,b.filter((v,j)=>k!==j)));
 let X=zs;for(let s=0;s<8;s++)X=add(X,prod(re(N,i,s,true),re(M,i,s,false)));
 return {X,M,N,b};
}

const allPerm=(xs)=>xs.length?xs.flatMap(x=>allPerm(xs.filter(y=>x!==y)).map(r=>[x,...r])):[[]];
const reps=new Map();for(let x of F){for(let p of allPerm(x)){const k=p.reduce((z,x,i)=>z|(+(x>=8)<<i),0);if(!reps.has(k))reps.set(k,p);}if(reps.size===15)break;}
function transport(A,B){
 const map=(v)=>{for(let m=0;m<16;m++)if(A.reduce((z,x,i)=>z^((m>>i&1)?x:0),0)===v)return B.reduce((z,x,i)=>z^((m>>i&1)?x:0),0);throw "not in frame";};
 const k=map(8)&7, g=Y.map(map), Yinv=Y.map(i=>g.indexOf(i));
 return Y.map(y=>{
  if(y===0)return q(k);
  const w=Y.find(j=>Y.every(x=>dot(y,Yinv[x])===dot(j,x)));
  return e(w).map(v=>dot(w,k)?-v:v);
 });
}
const phi=new Map();
for(const [m,a] of reps)if(m.toString(2).split('1').length>2)for(let i=0;i<4;i++)if(m>>i&1){
 const j=[0,1,2,3].find(j=>j!==i&&(m>>j&1));
 const {X,b}=make(a,i,j);
 const targ=reps.get(m^(1<<i));
 const M=prod(transport(b,targ),X);
 phi.set(m+','+i,M);
}

const O=J.map(_=>Z()), det=A=>A.length?A[0].reduce((z,x,i)=>x?z+((i%2)?-1:1)*x*det(A.slice(1).map(a=>a.filter((_,k)=>k!==i))):z,0):1;
const dotZ=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0),ab=Array.from({length:8},(_,i)=>1<<i);
const vec=r=>r.reduce((z,x,i)=>(x&1)?z|ab[i]:z,0);
function rk(F){const V=Array(8).fill(0);
 for(let v of F.map(vec))while(v){const i=31-Math.clz32(v);if(!V[i]){V[i]=v;break;}v^=V[i];}return V.filter(x=>x).length;}
function plus(A,B){return A.map((a,i)=>a.map((x,j)=>x+B[i][j]));}
function minus(A){return A.map(a=>a.map(x=>-x));}
const mark=l=>l>=8?[q(l&7)]:Y.filter(y=>dot(l,y)).map(i=>e(i));
const ort=l=>l>=8?Y.slice(1).map(y=>e(y).map((w,j)=>j===0?dot(y,l&7):w)):Y.filter(y=>!dot(l,y)).map(i=>e(i));
const Ps=new Map([...reps].map(([m,a])=>[m,a.map((l,i)=>pi(l,a.filter((e,j)=>i!==j)))]));
const cells=new Map([...Ps].map(([m,P])=>{
 const Cs=Array.from({length:16},(_,x)=>{
   let q=J;for(let i=0;i<4;i++)q=prod((x>>i&1)?P[i]:comp(P[i]),q);
   const r=q.reduce((s,a,i)=>s+a[i],0);
   return choose(q,r).find(F=>rk(F)===r);
 });
 const Big=Cs.flat(),M=Y.map(i=>Big.map(a=>a[i])),d=det(M);
 if(Math.abs(d)!==1)throw "not a primitive full base";
 const inv=Y.map(j=>Y.map(i=>(((i+j)%2)?-1:1)*det(M.filter((_,k)=>k!==i).map(a=>a.filter((_,k)=>k!==j)))/d));
 let off=0;const duals=Cs.map(T=>{const out=inv.slice(off,off+T.length);off+=T.length;return out;});
 return [m,{Cs,duals}];
}));
const bs=(m,t)=>m.toString(2).split('1').length-1;
const S=new Map([...phi].map(([key,v])=>{const [m,i]=key.split(',').map(Number);return [m+','+(1<<i),minus(v)];}));
let cubeCache=new Map();
function M(S,m,D,i){
 if(!(D>>i&1))return O;
 const cacheKey=m+','+D+','+i;if(cubeCache.has(cacheKey))return cubeCache.get(cacheKey);
 let v=minus(S.get(m+','+D)??O);
 for(let e=(D-1)&D;e>0;e=(e-1)&D){
   const t=S.get(m+','+e);
   if(t)v=plus(v,minus(prod(M(S,m^e,D^e,i),t)));
 }cubeCache.set(cacheKey,v);return v;
}
function variables(m,D,n=m^D){
 const V=[];
 for(let x=0;x<16;x++)if(!(x&D)){
  const C=cells.get(m).duals[x],B=cells.get(n).Cs[x|D];
  for(let u of C)for(let b of B)V.push(Y.map(i=>b.map(x=>x*u[i])));
 }return V;
}

const abs=x=>x<0n?-x:x;
function gcd(a,b){while(b){[a,b]=[b,a%b]}return abs(a);}
function nullBasis(rows,W){
 const GA=new Map();
 for(let i=0;i<rows.length;i++){
  let v=rows[i];
  for(let k=W-1;k>=0;k--)if(v[k]){
   if(GA.has(k)){
     const h=GA.get(k),q=h[k],r=v[k];v=v.map((t,j)=>t*q-h[j]*r);
   }else{const g=v.reduce((z,x)=>gcd(z,x),0n);GA.set(k,v.map(x=>x/g));break;}
  }
 }
 const out=[];
 for(let f=0;f<W;f++)if(!GA.has(f)){
  const v=Array(W).fill(0n);v[f]=1n;
  for(let i=0;i<W;i++)if(GA.has(i)){
   const a=GA.get(i),b=-v.reduce((z,x,j)=>j<i?z+x*a[j]:z,0n);
   if(b%a[i])throw 'fractional basis';
   v[i]=b/a[i];
  }out.push(v.map(Number));
 }
 return out;
}
function transposeTest(i,L,m,n,N){
 const p=reps.get(m).reduce((q,x,j)=>q^((L>>j&1)?x:0),reps.get(m)[i]);
 const o=reps.get(n).reduce((q,x,j)=>q^((L>>j&1)?x:0),reps.get(n)[i]);
 const D0=Ps.get(m)[i],D1=Ps.get(n)[i];
 const cx=reps.get(m)[i],cy=reps.get(n)[i],inA=mark(p),inB=mark(o),
   K0=cx>=8?[0]:Y.filter(y=>dot(cx,y)),K1=cy>=8?[0]:Y.filter(y=>dot(cy,y));
 const mat=[...inA.map(x=>K0.map(k=>apply(D0,x)[k]).concat(K1.map(k=>0))),
            ...inB.map(x=>K0.map(k=>apply(N,x)[k]).concat(K1.map(k=>apply(D1,x)[k]))) ];
 return det(mat);
}

const vr=[0,1,2,4,8], edge=new Map(vr.flatMap((x,i)=>vr.slice(i+1).map((y,j)=>[x^y,[i,i+1+j]])));
const perm=(xs)=>xs.length?xs.flatMap(x=>perm(xs.filter(y=>x!==y)).map(r=>[x,...r])):[[]];
const repsG=(dec)=>{
 const te=Array.from({length:16},(_,i)=>i), out=[], seen=new Set();
 const gs=perm([0,1,2,3,4]).map(p=>{
  const vv=[1,2,4,8].map((x,i)=>vr[p[i+1]]^vr[p[0]]);
  return te.map(x=>vv.reduce((q,z,j)=>q^(x>>j&1?z:0),0));
 }).filter(g=>te.every(x=>x===0||edge.has(x)||((dec>>(x-1))&1)===((dec>>(g[x]-1))&1)));
 for(const a of F)for(const p of perm(a)){
  if(seen.has(p.join(",")))continue;out.push(p);
  for(const g of gs)seen.add(p.map(x=>g[x]).join(","));
 }
 return {gs:gs.length,frames:out};
};
const id=d=>Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>+(i===j)));
const app=(M,v)=>M[0].map((_,i)=>M.reduce((z,c,j)=>z+c[i]*v[j],0));
const mul=(A,B)=>B.map(v=>app(A,v));
const tor=(M)=>M.map((_,j)=>M.map(row=>row[j]));
const loc=(a,l)=>a.reduce((q,x,j)=>q^(l>>j&1?x:0),0);
const er=[0,1,2,3], wp=er.flatMap((x,i)=>er.slice(i+1).map(y=>[x,y]));
const wedge=(v,w)=>wp.map(([i,j])=>v[i]*w[j]-v[j]*w[i]);
const vd=(a,b)=>a.map((x,j)=>x-b[j]);
function useGraph(a,dec,k,dual){
 const F=Array.from({length:16},(_,l)=>loc(a,l)), I=id(4), vec=x=>I.map((v,j)=>+(x===j+1));
 const Ed=Array.from({length:16},(_,l)=>{
  if(!edge.has(l))return null;
  const [u,v]=edge.get(l), b=vd(vec(v),vec(u)), j=b.findIndex(x=>x!==0);
  const an=I.filter((_,k)=>k!==j).map((w,k)=>w.map((x,t)=>x-(t===j?dotZ(b,w)/b[j]:0)));
  return {b,an};
 });
 const pp=a.map((l,i)=>{
  if(!Ed[l])return I.map(v=>v.map(x=>x*((dec>>(l-1))&1)));
  const phi=vr.slice(1).map(x=>F.indexOf(x)>>i&1), c=dotZ(phi,Ed[l].b);
  if(Math.abs(c)!==1)throw "physical edge covector not unit";
  return I.map((_,j)=>Ed[l].b.map(x=>x*phi[j]*c));
 });
 const uq=Array.from({length:16},(_,w)=>{
  let A=I;for(let i=0;i<4;i++)A=mul(w>>i&1?pp[i]:I.map((e,j)=>vd(e,pp[i][j])),A);
  const r=A.reduce((z,v,j)=>z+v[j],0);
  return choose(A,r).find(B=>rk(B)===r);
 });
 const Big=uq.flat(),M=tor(Big),d=det(M);
 if(Math.abs(d)!==1)throw "graph word base not primitive";
 const inv=er.map(j=>er.map(i=>(((i+j)%2)?-1:1)*det(M.filter((_,k)=>k!==i).map(a=>a.filter((_,k)=>k!==j)))/d));
 let off=0;const U=uq.map(T=>{const out=inv.slice(off,off+T.length);off+=T.length;return out;});
 const deg2=T=>{
  const bag=T.flatMap((V,w)=>V.map(v=>[w,v])), B=Array.from({length:16},()=>[]);
  for(let i=0;i<bag.length;i++)for(let j=i+1;j<bag.length;j++)B[bag[i][0]|bag[j][0]].push(wedge(bag[i][1],bag[j][1]));
  return B;
 };
 const V0=k===1?uq:deg2(uq), U0=k===1?U:deg2(U);
 const marks0=F.map(l=>Ed[l]?(k===1?[Ed[l].b]:I.map(e=>wedge(Ed[l].b,e)).filter(v=>v.some(Boolean))):((dec>>(l-1))&1)?id(k===1?4:6):[]);
 const an0=F.map(l=>Ed[l]?(k===1?Ed[l].an:Ed[l].an.flatMap((e,i)=>Ed[l].an.slice(i+1).map(f=>wedge(e,f)))):((dec>>(l-1))&1)?[]:id(k===1?4:6));
 return dual?{V:U0.slice().reverse(),U:V0.slice().reverse(),marks:an0,ann:marks0}:{V:V0,U:U0,marks:marks0,ann:an0};
}
const primal=m=>({U:cells.get(m).duals,V:cells.get(m).Cs,
 marks:Y.concat(Y.map(v=>v+8)).map(L=>L?mark(loc(reps.get(m),L)):[]),
 ann:Y.concat(Y.map(v=>v+8)).map(L=>L?ort(loc(reps.get(m),L)):[])});
function nullAny(rows,W){
 const GA=new Map();
 for(let i=0;i<rows.length;i++){
  let v=rows[i];
  for(let k=W-1;k>=0;k--)if(v[k]){
   if(GA.has(k)){const h=GA.get(k),q=h[k],r=v[k];v=v.map((t,j)=>t*q-h[j]*r);}
   else{const g=v.reduce((z,x)=>gcd(z,x),0n);GA.set(k,v.map(x=>x/g));break;}
  }
 }
 const out=[];
 for(let f=0;f<W;f++)if(!GA.has(f)){
  let v=Array(W).fill(0n);v[f]=1n;
  for(let i=0;i<W;i++)if(GA.has(i)){
   const a=GA.get(i),b=-v.reduce((z,x,j)=>j<i?z+x*a[j]:z,0n);
   if(b%a[i]){v=v.map(x=>x*a[i]);v[i]=b;}else v[i]=b/a[i];
  }
  const g=v.reduce((z,x)=>gcd(z,x),0n);out.push(v.map(x=>Number(x/g)));
 }
 return out;
}
function closed(A,B,i){
 const V=[];
 for(let w=0;w<16;w++)if(!(w>>i&1))for(const u of A.U[w])for(const v of B.V[w|(1<<i)])V.push([u,v]);
 if(!V.length)return [];
 const rows=[];for(let L=1;L<16;L++)if(!(L>>i&1))for(const a of A.marks[L])for(const b of B.ann[L]){
  rows.push(V.map(([u,v])=>BigInt(dotZ(u,a)*dotZ(v,b))));
 }
 return nullAny(rows,V.length).map(x=>x.flatMap((z,j)=>z?[[z,V[j][0],V[j][1]]]:[]));
}
const cs=[
 [5,[[ -1,0,6,0,6],[1,0,6,2,6],[-1,0,10,0,6],[-1,2,3,0,2],[-1,2,3,2,6],[-1,2,11,0,6]]],
 [6,[[1,1,5,0,6],[1,1,5,2,6],[-1,1,9,0,6],[-1,2,3,0,2],[1,2,3,0,6],[-1,2,11,0,6]]]];

const tensor=(v,w)=>v.flatMap(x=>w.map(y=>x*y));
const triples=choose(Y,3), pairs8=choose(Y,2);
const wedge3=(a,b,c)=>triples.map(([i,j,k])=>a[i]*(b[j]*c[k]-b[k]*c[j])-a[j]*(b[i]*c[k]-b[k]*c[i])+a[k]*(b[i]*c[j]-b[j]*c[i]));
const wedgeSome=T=>choose(T,3).map(([a,b,c])=>wedge3(a,b,c));
const W3=id(56);
function combF(m,type,d){
 const comb=primal(m),a=reps.get(m),shape=(T)=>{
  const ans=Array.from({length:16},()=>[]);
  if(type==="OR"){
   for(let w=0;w<16;w++)for(let z=0;z<16;z++)for(const u of T[w])for(const v of T[z])ans[w|z].push(tensor(u,v));
  }else{
   const bag=T.flatMap((V,w)=>V.map(v=>[w,v]));
   for(let j=0;j<bag.length;j++)for(let k=j+1;k<bag.length;k++)for(let t=k+1;t<bag.length;t++){
    const [wu,u]=bag[j],[wv,v]=bag[k],[ww,w]=bag[t];
    let mask=0;for(let i=0;i<4;i++)if((wu>>i&1)+(wv>>i&1)+(ww>>i&1)>=(a[i]<8?2:1))mask|=1<<i;
    ans[mask].push(wedge3(u,v,w));
   }
  }
  return ans;
 };
 const V=shape(comb.V),U=shape(comb.U);
 const marks=[],ann=[];
 for(let L=0;L<16;L++){
  if(L===0){marks.push([]);ann.push([]);continue;}
  const M=comb.marks[L],N=comb.ann[L],l=loc(a,L);
  if(type==="OR"){
   marks.push(M.flatMap(v=>J.flatMap(e=>[tensor(v,e),tensor(e,v)])));
   ann.push(N.flatMap(v=>N.map(w=>tensor(v,w))));
  }else if(l<8){
   marks.push(triples.flatMap((R,i)=>R.filter(x=>dot(l,x)).length>=2?[W3[i]]:[]));
   ann.push(triples.flatMap((R,i)=>R.filter(x=>dot(l,x)).length<2?[W3[i]]:[]));
  }else{
   marks.push(pairs8.map(([i,j])=>wedge3(M[0],J[i],J[j])).filter(v=>v.some(Boolean)));
   ann.push(wedgeSome(N));
  }
 }
 return d?{V:U.slice().reverse(),U:V.slice().reverse(),marks:ann,ann:marks}:{V,U,marks,ann};
}

const addM=(A,B)=>A.map((v,j)=>v.map((x,i)=>x+B[j][i]));
const negM=A=>A.map(v=>v.map(x=>-x));
const zz=d=>Array(d).fill(0);
const eD=n=>Array.from({length:n},(_,i)=>zz(n).map((_,j)=>+(i===j)));
const fsub=(x,y)=>x.map((a,i)=>a-y[i]);
const nstd=d=>Array.from({length:d},(_,j)=>Array.from({length:d},(_,i)=>+(i===j)));
function Pgroup(ms){
 const ds=ms.length*8, E=nstd(ds), Rs=[], marks=[], ann=[];
 const index=(m,j)=>ms.indexOf(m)*8+j, embed=(v,k)=>E.map((_,j)=>j>=8*k&&j<8*(k+1)?v[j-8*k]:0);
 for(let i=0;i<4;i++){
  const R=ms.flatMap((m,k)=>Ps.get(m)[i].map(v=>embed(v,k)));
  const arcs = ms.length===8&&i<3?ms.filter(m=>m>>i&1).map(m=>[m,m^(1<<i),3]):ms.length===4
   ? (i===0?[[7,6,2],[5,4,2]]:i===1?[[7,5,2],[6,4,2]]:[])
   : ms.length===3&&i===0?[[3,2,1]]:ms.length===3&&i===1?[[3,1,0]]:[];
  for(const [m,n,j] of arcs){
   const F=reps.get(m).slice();F[i]^=F[j];const G=transport(F,reps.get(n));
   const N=mul(mul(Ps.get(n)[i],G),comp(Ps.get(m)[i]));
   for(let j=0;j<8;j++)for(let k=0;k<8;k++)R[index(m,j)][index(n,k)]+=N[j][k];
  }
  Rs.push(R);
 }
 for(let L=0;L<16;L++){
  if(!L){marks.push([]);ann.push([]);continue;}
  marks.push(ms.flatMap((m,k)=>primal(m).marks[L].map(v=>embed(v,k))));
  ann.push(ms.flatMap((m,k)=>primal(m).ann[L].map(v=>embed(v,k))));
 }
 // Check all actual K marks, fixed image, and all commutators directly on the base.
 let rows=0,images=0;
 for(let i=0;i<4;i++){
  if(!eq(mul(Rs[i],Rs[i]),Rs[i]))throw "base retraction failed";
  for(let j=0;j<i;j++)if(!eq(mul(Rs[i],Rs[j]),mul(Rs[j],Rs[i])))throw "base simultaneous commutation failed";
  for(const v of Rs[i])for(const w of ann[1<<i]){if(dotZ(v,w))throw "base image failed";images++;}
  for(let L=1;L<16;L++)if(!(L>>i&1))for(const v of marks[L]){
   const y=app(Rs[i],v);for(const w of ann[L]){if(dotZ(y,w))throw "base actual K mark fails";rows++;}
  }
 }
 return {ms,ds,E,Rs,marks,ann,rows,images};
}

const L=Pgroup([3,2,1]), U=Pgroup([7,6,5,4]), D=Pgroup([8,9,10,11,12,13,14,15]);
const Ls=[1,2,3,8,9,10,11], I=2,Pmask=5,bbit=4;
function rankUnit(A){
 if(!A.length)return 0;const rows=A.map(a=>[...a]);let used=0;
 while(used<rows.length){
  let r=-1,c=-1;for(let i=used;i<rows.length&&r<0;i++){
   const j=rows[i].findIndex(x=>Math.abs(x)===1);
   if(j>=0){r=i;c=j;}
  }
  if(r<0)break;
  [rows[r],rows[used]]=[rows[used],rows[r]];
  const u=rows[used],s=u[c];used++;
  for(let j=used;j<rows.length;j++)if(rows[j][c]){
   const w=rows[j],t=w[c]*s;for(let h=0;h<w.length;h++)w[h]-=t*u[h];
  }
 }
 if(rows.slice(used).some(r=>r.some(Boolean)))throw "non-primitive rank";
 return used;
}
function pb(A){
 const n=rankUnit(A);let B=[];
 for(const a of A){
  let q;try{q=rankUnit(B.concat([a]));}catch(e){continue;}
  if(q>B.length)B.push(a);
  if(B.length===n)break;
 }
 if(B.length!==n)throw "primitive span has no pivot subset";
 return B;
}
function space(V,A){
 if(!V.length)return [];
 const rows=A.map(a=>V.map(x=>BigInt(dotZ(a,x)))).filter(r=>r.some(Boolean));
 return nullAny(rows,V.length).map(x=>V[0].map((_,j)=>x.reduce((z,c,i)=>z+c*V[i][j],0)));
}
function getWords(A){
 const Q=Array.from({length:16},(_,w)=>{
  let M=A.E;for(let i=0;i<4;i++)M=mul(w>>i&1?A.Rs[i]:A.E.map((e,j)=>fsub(e,A.Rs[i][j])),M);
  return M;
 });
 return {V:Q.map(M=>pb(M)),U:Q.map(M=>pb(tor(M))),Q};
}
const LW=getWords(L),UW=getWords(U),DW=getWords(D);
const Kold=space(U.marks[Pmask],tor(U.Rs[I])), Xold=L.marks[1<<I], outOld=pb(L.marks[Pmask].map(v=>app(L.Rs[I],v)));
const other=pb(D.E.map((v,j)=>fsub(v,D.Rs[I][j])));
function invUnit(M){
 const n=M.length,A=tor(M).map((r,j)=>r.concat(nstd(n)[j]));
 for(let i=0;i<n;i++){
  const k=A.findIndex((r,z)=>z>=i&&Math.abs(r[i])===1);
  if(k<0)throw "inverse not unit pivot";
  [A[i],A[k]]=[A[k],A[i]];if(A[i][i]===-1)A[i]=A[i].map(x=>-x);
  for(let j=0;j<n;j++)if(i!==j&&A[j][i]){const x=A[j][i];A[j]=A[j].map((v,k)=>v-x*A[i][k]);}
 }
 return tor(A.map(r=>r.slice(n)));
}
const DP=D.marks[Pmask],lift=mul(DP.concat(other),invUnit(DP.map(v=>app(D.Rs[I],v)).concat(other)));
const sv=(A,W,w,J)=>
 space(W.V[w],Ls.flatMap((L,j)=>J>>j&1?A.ann[L]:[]));
const sf=(A,W,w,J)=>
 space(W.U[w],Ls.flatMap((L,j)=>J>>j&1?[]:A.marks[L]));
const hits=(v,B)=>B.some(w=>dotZ(v,w)!==0);
const detect=(l,A)=>Ls.reduce((z,L,j)=>hits(l,A.marks[L])?z|(1<<j):z,0);
const contain=(v,A)=>Ls.reduce((z,L,j)=>!hits(v,A.ann[L])?z|(1<<j):z,0);
const key=x=>x.join(",");
const cacheV=new Map(),cacheF=new Map();
const dv=(w,J)=>{const k=w+','+J;if(!cacheV.has(k))cacheV.set(k,sv(D,DW,w,J));return cacheV.get(k);};
const df=(w,J)=>{const k=w+','+J;if(!cacheF.has(k))cacheF.set(k,sf(D,DW,w,J));return cacheF.get(k);};

const bit=Array.from({length:40000},(_,i)=>1n<<BigInt(i));
function pp(a){let d=0;while(a){a&=a-1n;d^=1;}return d;}
const bm=v=>v.reduce((z,x,j)=>(x&1)?z|bit[j]:z,0n);
function gfBasis(A,stop){
 const P=new Map();
 for(let r of A){
  while(r){const j=r.toString(2).length-1;if(!P.has(j)){P.set(j,r);break;}r^=P.get(j);}
  if(P.size===stop)break;
 }
 return [...P.values()];
}
function layout(W,w){
 const H=[];let n=0;
 for(let r=0;r<16;r++)for(let s=0;s<16;s++)if((r|s)===w&&W.V[r].length&&W.V[s].length){
  H.push({r,s,start:n,rr:W.V[r].length,ss:W.V[s].length});n+=W.V[r].length*W.V[s].length;
 }
 return {H,n};
}
function orbSource(A,W,w,L,S0){
 const {H,n}=S0,rows=[];
 for(const a of A.marks[L]){
  const coords=W.U.map(z=>z.map(u=>dotZ(a,u)&1));
  for(let t=0;t<16;t++)if((t|w)===w){
   for(let j=0;j<W.V[t].length;j++){
    let x=0n,y=0n;
    for(const {r,s,start,rr,ss} of H){
     if(s===t)for(let k=0;k<rr;k++)if(coords[r][k])x|=bit[start+k*ss+j];
     if(r===t)for(let k=0;k<ss;k++)if(coords[s][k])y|=bit[start+j*ss+k];
    }
    if(x)rows.push(x);if(y)rows.push(y);
   }
  }
 }
 return gfBasis(rows,n);
}
function orbAnn(A,W,w,L,S0){
 const {H,n}=S0,rows=[],cs=A.ann[L].map(a=>W.V.map(z=>bm(z.map(v=>dotZ(v,a)))));
 for(const a of cs)for(const b of cs){
  let x=0n;
  for(const {r,s,start,rr,ss} of H){
   if(!a[r]||!b[s])continue;
   for(let k=0;k<rr;k++)if(a[r]&bit[k])x|=b[s]<<BigInt(start+k*ss);
  }
  if(x)rows.push(x);
 }
 return gfBasis(rows,n);
}
function kernel(src,tgt,N,M){
 const cols=N*M,V=new Map();let eqs=0;
 for(let l=0;l<Ls.length;l++){
  for(const v of src[l])for(const u of tgt[l]){
   let r=0n;for(let j=0;j<M;j++)if(u&bit[j])r|=v<<BigInt(j*N);
   if(r)eqs++;
   while(r){const j=r.toString(2).length-1;if(!V.has(j)){V.set(j,r);break;}r^=V.get(j);}
  }
 }
 const F=[];for(let j=0;j<cols;j++)if(!V.has(j)){
  let x=bit[j];for(let k=0;k<cols;k++)if(V.has(k)&&pp(V.get(k)&x))x|=bit[k];
  F.push(x.toString(16));
 }
 return {dim:F.length,F,cols,eqs};
}

function nullR(A,n){
 const R=new Map();
 for(let x of A)while(x){const j=x.toString(2).length-1;if(!R.has(j)){R.set(j,x);break;}x^=R.get(j);}
 const out=[];
 for(let j=0;j<n;j++)if(!R.has(j)){
  let x=bit[j];for(let k=0;k<n;k++)if(R.has(k)&&pp(R.get(k)&x))x|=bit[k];
  out.push(x);
 }
 return out;
}

function crossLayout(A,B,w){
 const H=[];let n=0;
 for(let r=0;r<16;r++)for(let s=0;s<16;s++)if((r|s)===w&&A.V[r].length&&B.V[s].length){
  H.push({r,s,start:n,rr:A.V[r].length,ss:B.V[s].length});n+=A.V[r].length*B.V[s].length;
 }
 return {H,n};
}
function crossAnn(A,W,B,Z,L,S0){
 const {H,n}=S0,rows=[],cs=A.ann[L].map(a=>W.V.map(z=>bm(z.map(v=>dotZ(v,a))))),ds=B.ann[L].map(a=>Z.V.map(z=>bm(z.map(v=>dotZ(v,a)))));
 for(const a of cs)for(const b of ds){
  let x=0n;
  for(const {r,s,start,rr,ss} of H){
   if(!a[r]||!b[s])continue;
   for(let k=0;k<rr;k++)if(a[r]&bit[k])x|=b[s]<<BigInt(start+k*ss);
  }
  if(x)rows.push(x);
 }
 return gfBasis(rows,n);
}

const DD={...D,marks:D.ann,ann:D.marks,Rs:D.Rs.map(A=>D.E.map((e,j)=>fsub(e,tor(A)[j])))}, DDW=getWords(DD);
function andLayout(W,w){
 const H=[];let n=0;
 for(let r=0;r<16;r++)for(let s=0;s<16;s++)if((r&s)===w&&W.V[r].length&&W.V[s].length){
  H.push({r,s,start:n,rr:W.V[r].length,ss:W.V[s].length});n+=W.V[r].length*W.V[s].length;
 }
 return {H,n};
}
function andSource(A,W,L,S0){
 const {H,n}=S0,rows=[],cs=A.marks[L].map(a=>W.U.map(z=>bm(z.map(v=>dotZ(v,a)))));
 for(const a of cs)for(const b of cs){
  let x=0n;for(const {r,s,start,rr,ss} of H){
   if(!a[r]||!b[s])continue;for(let k=0;k<rr;k++)if(a[r]&bit[k])x|=b[s]<<BigInt(start+k*ss);
  }
  if(x)rows.push(x);
 }
 return gfBasis(rows,n);
}
function crossSource(A,W,B,Z,w,L,S0){
 const {H,n}=S0,rows=[];
 for(const a of A.marks[L]){
  const coords=W.U.map(z=>z.map(u=>dotZ(u,a)&1));
  for(let t=0;t<16;t++)if((t|w)===w)for(let j=0;j<Z.V[t].length;j++){
   let x=0n;
   for(const {r,s,start,rr,ss} of H)if(s===t)for(let k=0;k<rr;k++)if(coords[r][k])x|=bit[start+k*ss+j];
   if(x)rows.push(x);
  }
 }
 for(const a of B.marks[L]){
  const coords=Z.U.map(z=>z.map(u=>dotZ(u,a)&1));
  for(let t=0;t<16;t++)if((t|w)===w)for(let j=0;j<W.V[t].length;j++){
   let x=0n;
   for(const {r,s,start,rr,ss} of H)if(r===t)for(let k=0;k<ss;k++)if(coords[s][k])x|=bit[start+j*ss+k];
   if(x)rows.push(x);
  }
 }
 return gfBasis(rows,n);
}
const dualOf=A=>({...A,marks:A.ann,ann:A.marks,Rs:A.Rs.map(Q=>A.E.map((e,j)=>fsub(e,tor(Q)[j])))});
const dL=dualOf(L),dU=dualOf(U), dLW=getWords(dL),dUW=getWords(dU);
function andCrossLayout(A,B,w){
 const H=[];let n=0;for(let r=0;r<16;r++)for(let s=0;s<16;s++)if((r&s)===w&&A.V[r].length&&B.V[s].length){
  H.push({r,s,start:n,rr:A.V[r].length,ss:B.V[s].length});n+=A.V[r].length*B.V[s].length;
 }
 return {H,n};
}
function andCrossSource(A,W,B,Z,L,S0){
 const {H,n}=S0,rows=[],cs=A.marks[L].map(a=>W.U.map(z=>bm(z.map(v=>dotZ(v,a))))),ds=B.marks[L].map(a=>Z.U.map(z=>bm(z.map(v=>dotZ(v,a)))));
 for(const a of cs)for(const b of ds){
  let x=0n;for(const {r,s,start,rr,ss} of H){
   if(!a[r]||!b[s])continue;for(let k=0;k<rr;k++)if(a[r]&bit[k])x|=b[s]<<BigInt(start+k*ss);
  }
  if(x)rows.push(x);
 }
 return gfBasis(rows,n);
}


const A=dL, B=dU;
const cc=W=>({...W,V:W.V.map((z,j)=>j<8?z.concat(W.V[j|8]):[]),U:W.U.map((z,j)=>j<8?z.concat(W.U[j|8]):[])});
const WA=cc(dLW),WB=cc(dUW),TC=cc(LW),G=[];
for(let r=0;r<8;r++)for(let q=0;q<8;q++)if(!(r&q))for(const u of WA.U[r])for(const v of WB.U[q])G.push([r,q,u,v]);
const mm0=G.length,nn0=TC.V[4].length,rows=[];
for(const Lb of Ls)for(const a of A.marks[Lb])for(const b of B.marks[Lb]){
 const r=G.map(([,,u,v])=>BigInt(dotZ(u,a)*dotZ(v,b)));if(!r.some(Boolean))continue;
 for(const z of L.ann[Lb]){
  const R=TC.V[4].flatMap(v=>r.map(x=>x*BigInt(dotZ(z,v))));if(R.some(Boolean))rows.push(R);
 }
}

const ww=Array.from({length:16},(_,i)=>i), na=A.ds,nb=B.ds;
const prim=(Z)=>{
 if(!Z.length)return {rank:0,basis:[],coeff:0};
 let S=new Map(), sample=[],max=0;
 for(let k=0;k<Z.length;k++){let v=Z[k].slice();for(const [j,w] of S){const a=v[j];if(a)for(let l=0;l<v.length;l++){v[l]-=a*w[l];if(!Number.isSafeInteger(v[l]))throw "unsafe";max=Math.max(max,Math.abs(v[l]));}}
  if(!v.some(Boolean))continue;
  const j=v.findIndex(x=>Math.abs(x)===1);
  if(j<0)throw ["no greedy unit",k,v];
  if(v[j]<0)v=v.map(x=>-x);
  S.set(j,v);sample.push(k);
 }
 return {rank:S.size,basis:sample,coeff:max};
};
const Qfilter=(r,s)=>((r&s)&3)!==0;
const facWord=(M,W,l)=>M.marks[l].map(a=>W.U.map(Z=>Z.map(g=>dotZ(g,a))));
const uv={c:Array(mm0*nn0).fill(0)};
for(const [i,t] of [[224,1],[225,1],[226,1],[227,1],[250,1],[255,1],[258,1],[263,1],[266,1],[267,1],[274,1],[275,1]])uv.c[i]=t;
const gg=uv.c;
const nonzero=gg.flatMap((k,t)=>k?[[t,k]]:[]);
if(rows.some(r=>r.reduce((z,x,j)=>z+x*BigInt(gg[j]),0n)!==0n))throw "G bad actual rows";
const Gr=(a,b)=>{const z=zz(L.ds);for(const [t,k] of nonzero){const [,,u,v]=G[t%mm0];const w=TC.V[4][Math.floor(t/mm0)];const c=k*dotZ(u,a)*dotZ(v,b);if(c)for(let j=0;j<z.length;j++)z[j]+=c*w[j];}return z;};
const Jr=(a,b)=>app(L.Rs[3],fsub(Gr(a,b),Gr(app(A.Rs[3],a),app(B.Rs[3],b))));




const ssword=Array.from({length:16},(_,w)=>dLW.U.flatMap((C,r)=>dUW.U.flatMap((D,s)=>(r&s)===w?C.flatMap(u=>D.map(v=>[u,v])):[])));

const opt=[
 [3,0,[0,4,13,19,21,25,28,35,37].map(j=>[j,1])],[3,8,[0,11,13].map(j=>[j,1])],
 [1,0,[[3,1],[9,1],[13,-1],[19,-1],[21,-1],[25,-1],[31,1],[35,-1],[37,-1]]],[1,8,[[5,1],[11,-1],[13,-1]]],
 [0,0,[10,13,14,19,32,35].map(j=>[j,1])],[0,8,[6,11].map(j=>[j,1])]];
function G2(a,b) {const y=zz(L.ds);
 for(const [t,w,Ls0] of opt){let k=0;for(const [j,z] of Ls0){const [u,v]=ssword[w][j];k+=z*dotZ(a,u)*dotZ(b,v);}
 for(let h=0;h<y.length;h++)y[h]+=k*LW.V[12][t][h];
 }return y;
}
for(const l of [1,2,3,8,9,10,11])for(const a of A.marks[l])for(const b of B.marks[l]){
 const v=G2(a,b);for(const n of L.ann[l])if(dotZ(n,v))throw ["second not native",l];
}
const labels6=[5,6,7,13,14,15];
const witness=[];
const gen=(T,d)=>T.flatMap((v,i)=>v?[[i,v]]:[]);
const normvec=(v)=>v[0]<0?v.map(x=>-x):v;
function complete(l){
 const a0=A.marks[l],b0=B.marks[l],a1=a0.map(v=>app(A.Rs[2],v)),b1=b0.map(v=>app(B.Rs[2],v));
 const aI=prim(a1),bI=prim(b1);
 const ka=space(a0,tor(A.Rs[2])),kb=space(b0,tor(B.Rs[2]));
 if(aI.rank+ka.length!==a0.length||bI.rank+kb.length!==b0.length||kb.length!==0)throw ["bad old C factor kernels",l];
 const kpa=prim(ka);
 const Tsrc=L.marks[l],Ttar=L.marks[4],Tdiag=Tsrc.map(v=>app(L.Rs[2],v)), coker=space(nstd(L.ds),pb(Tdiag)), old=prim(Tdiag);
 const candidates=ka.flatMap((u,i)=>b0.map((v,j)=>({u,v,gu:G2(u,v),i,j})));
 const nz=candidates.filter(({gu})=>gu.some(Boolean));
 
 const elim=new Map();for(let v of Tdiag){v=v.slice();for(const [c,u] of elim){const t=v[c];if(t)v=v.map((x,j)=>x-t*u[j]);}
  if(v.some(Boolean)){const c=v.findIndex(x=>Math.abs(x)===1);if(c<0)throw "nonunit old diagonal";elim.set(c,v.map(x=>x*v[c]));}
 }
 const rr=nz.map(({gu})=>{let v=gu.slice();for(const [c,u] of elim){const t=v[c];if(t)v=v.map((x,j)=>x-t*u[j]);}return v;});
 const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return Math.abs(a);};
 let d1=0,d2=0,unit=null;
 for(const v of rr)for(const z of v)d1=gcd(d1,z);
 const nonzer=rr.map((v,i)=>[v,i]).filter(([v])=>v.some(Boolean));
 for(let k=0;k<nonzer.length;k++)for(let m=k+1;m<nonzer.length;m++){
  const [a,i]=nonzer[k],[b,j]=nonzer[m];
  for(let r=0;r<a.length;r++)for(let s=r+1;s<a.length;s++){
   const d=a[r]*b[s]-a[s]*b[r];d2=gcd(d2,d);
   if(Math.abs(d)===1&&!unit)unit={i,j,r,s,d,P:[[nz[i].i,nz[i].j],[nz[j].i,nz[j].j]],out:[[a[r],b[r]],[a[s],b[s]]]};
  }
 }
 const residualRank=rr.length?L.ds-nullAny(rr.map(v=>v.map(BigInt)),L.ds).length:0;
 if(residualRank!==(d1?1:0)+(d2?1:0))throw ['higher residual rank',l,residualRank];
 const outAll={rank:old.rank+residualRank};
 const smith=d2?[d1,d2/d1]:d1?[d1]:[];

 let W=null;
 pair:for(const {u,v,gu,i,j} of nz)for(const [k,h] of coker.entries()){
   const q=dotZ(h,gu);
   if(Math.abs(q)===1){
    const c=app(A.Rs[2],u),d=app(B.Rs[2],v);
    if(c.some(Boolean))throw ["u outside partner kernel",l];
    if(Tdiag.some(v=>dotZ(h,v)))throw ["not coker",l];
    W={i,j,k,a:gen(u),b:gen(v),y:gen(gu),gau:gen(h.map(x=>x*q)),pval:q,also:gen(Jr(u,v))};break pair;
   }
 }
 const oldLU=[L,U].map(M=>({p:M.marks[l].length,x:M.marks[4].length,r:prim(M.marks[l].map(v=>app(M.Rs[2],v))).rank}));
 const q=[oldLU[0].p+oldLU[1].p,oldLU[0].x+oldLU[1].x,oldLU[0].r+oldLU[1].r],n=56;
 const [p,x,t]=q, oldCP=[p+n*n-(n-p)**2,x+n*n-(n-x)**2,t+n*n-(n-p)**2-(n-x)**2+(n-p-x+t)**2];
 const total=[n*n+n+oldCP[0]-oldCP[0],n*n+n+oldCP[1]-oldCP[1],t];
 return {l,oldLU,oldCP,factor:[aI.rank,bI.rank],ker:[ka.length,kb.length],kpa:kpa.rank,TOld:old.rank,TNew:outAll.rank,candidates:nz.length,W,smith,unit};
}
return labels6.concat([12]).map(complete);
})();
console.log(JSON.stringify(result,null,2));
