const repair = (()=>{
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
  const arcs = ms.length===4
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
const base=[[3,2,1],[7,6,5,4]].map(Pgroup);
const tensorGroups=base.slice(0,2);
function unitRank(A){
 const rows=A.map(a=>[...a]);let used=0;
 while(used<rows.length){
  let r=-1,c=-1;
  for(let i=used;i<rows.length&&r<0;i++){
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
let checks=[];
for(let i=0;i<4;i++)for(let L=1;L<16;L++)if(!(L>>i&1)){
 const X=1<<i,P=X|L,g0=[],g1=[];
 for(const a of base){
  const x=a.marks[X].length,p=a.marks[P].length,r=unitRank(a.marks[P].map(v=>app(a.Rs[i],v)));
  g0.push([x,p,r]);
 }
 for(const a of tensorGroups){
  const [x0,p0,t0]=g0[base.indexOf(a)],n=a.ds, ker=n-x0, s=p0-t0;
  const x=n*n-ker*ker,p=n*n-(n-p0)*(n-p0),r=p-ker*ker+(ker-s)*(ker-s);
  g1.push([x,p,r]);
 }
 checks.push({i,L,sum:g0.concat(g1).reduce((r,x)=>r.map((v,j)=>v+x[j]),[0,0,0]),pure:g0,orb:g1});
}
return {rank:base.reduce((z,a)=>z+a.ds,0)+tensorGroups.reduce((z,a)=>z+a.ds**2,0),base:base.map(a=>({m:a.ms,rows:a.rows,images:a.images})), checks};
})();
console.log(JSON.stringify({repair},null,2));
const columns = (()=>{
const vs=Array.from({length:8},(_,i)=>i), ab=vs.map(i=>1<<i), P=Array.from({length:15},(_,j)=>j+1);
const bt=Array.from({length:256},()=>0);for(let n=1;n<256;n++)bt[n]=bt[n>>1]+(n&1);
const dot=(x,y)=>bt[x&y]&1, rank1=F=>{
 const V=Array(8).fill(0);
 for(let v of F)while(v){const i=31-Math.clz32(v);if(!V[i]){V[i]=v;break;}v^=V[i];}
 for(let i=0;i<8;i++)if(V[i])for(let j=i+1;j<8;j++)if(V[j]&ab[i])V[j]^=V[i];
 return V.filter(Boolean);
};
const key=V=>V.join(","), ortMemo=new Map(),interMemo=new Map();
const ort=V=>{
 const k=key(V);if(!ortMemo.has(k))ortMemo.set(k,rank1(Array.from({length:256},(_,j)=>j).filter(x=>V.every(v=>!dot(x,v)))));
 return ortMemo.get(k);
};
const inter=(A,B)=>{
 const k=[key(A),key(B)].sort().join(";");
 if(!interMemo.has(k))interMemo.set(k,ort(rank1(ort(A).concat(ort(B)))));
 return interMemo.get(k);
};
const mark=l=>l>=8?[vs.reduce((q,y)=>q|(y===0||dot(l&7,y)?ab[y]:0),0)]:vs.filter(y=>dot(l,y)).map(i=>ab[i]);
const Tswap=l=>(l&3)|((l&4)<<1)|((l&8)>>1);
const mats=[P.map(mark),P.map(l=>mark(Tswap(l)))];
const R=[...new Set(P.flatMap((x,i)=>P.slice(i+1).map(y=>[x,y,x^y].sort((a,b)=>a-b).join(","))))].map(x=>x.split(",").map(Number));
const span=A=>[...new Set(A.reduce((S,x)=>S.concat(S.map(b=>b^x)),[0]))];
const spectators=R.map(T=>P.flatMap((x,i)=>P.slice(i+1).filter(y=>span(T.concat([x,y])).length===16).map(y=>[x,y])));
const complements=R.flatMap((T,i)=>R.slice(i+1).flatMap(U=>span(T.concat(U)).length===16?[[T,U]]:[]));
if(R.length!==35||spectators.some(x=>x.length!==48)||complements.length!==280)throw "physical test census incorrect";
const I=ab;
function obs(T,M){
 const [A,B,C]=T.map(l=>M[l-1]),AB=inter(A,B),AC=inter(A,C),BC=inter(B,C);
 return [I,A,B,C,AB,AC,BC,inter(AB,C),rank1(A.concat(B,C))];
}
function inv(y){
 const [w,a,b,c,ab,ac,bc,f,u]=y;
 const d0=ab-f,d1=ac-f,d2=bc-f,p=a+b+c-u-d0-d1-d2-2*f;
 const s0=a-d0-d1-f-p,s1=b-d0-d2-f-p,s2=c-d1-d2-f-p;
 return [w-s0-s1-s2-d0-d1-d2-f-2*p,s0,s1,d0,s2,d1,d2,f,p];
}
const Tp=Array.from({length:9},(_,i)=>i), typeDim=t=>t===8?2:1, type=t=>t===8?4:bt[t], td=t=>t===8?8:7^t;
const getI=(X,S)=>X.map(A=>inter(A,S).length);
function TS(T,S,M){ // [spectator mask][triangle microtype]
 const A=obs(T,M),[X,Y]=S.map(l=>M[l-1]);
 const one=inv(A.map(a=>a.length)),x=inv(getI(A,X)),y=inv(getI(A,Y)),xy=inv(getI(A,inter(X,Y)));
 const w=[one.map((z,j)=>z-x[j]-y[j]+xy[j]),x.map((z,j)=>z-xy[j]),y.map((z,j)=>z-xy[j]),xy];
 if(w.flat().some(t=>t<0)||w.flat().reduce((z,x,j)=>z+x*typeDim(j%9),0)!==8)throw "invalid triangle and spectators";
 return w;
}
function TT(T,U,M){
 const A=obs(T,M),B=obs(U,M),d=A.map(a=>B.map(b=>inter(a,b).length)),v=d.map(inv),w=Tp.map(j=>inv(Tp.map(i=>v[i][j])));
 const C=Tp.map(i=>Tp.map(j=>w[j][i]));
 if(C.flat().some(t=>t<0)||C.flat().reduce((z,x,j)=>z+x*typeDim(j%9)*typeDim(Math.floor(j/9)),0)!==8)throw "invalid complementary triangles";
 return C;
}
function product(t,s){
 if(t===8&&s===8)return [[3,1],[5,1],[6,1],[7,1]];
 if(t!==8&&s!==8)return [[t|s,1]];
 const m=t===8?s:t;
 if(!m)return [[8,1]];
 if(m===7)return [[7,2]];
 if(bt[m]===2)return [[m,1],[7,1]];
 return ab.slice(0,3).filter(i=>!(m&i)).map(i=>[i|m,1]);
}
const prod=Tp.map(t=>Tp.map(s=>product(t,s))), combos=Array.from({length:5},(_,i)=>Array.from({length:5-i},(_,j)=>[i,i+j])).flat();
const order=(t,u)=>combos.findIndex(([i,j])=>i===Math.min(t,u)&&j===Math.max(t,u));
function hist(cross){
 const s=Array(15).fill(0), c=Array(15).fill(0),M0=mats[0],M1=mats[cross?1:0];
 const tuple=(st,t,k)=>{s[type(t)*3+bt[st]]+=k*typeDim(t);s[type(td(t))*3+bt[3^st]]+=k*typeDim(t);};
 const pair=(t,u,k)=>{c[order(type(t),type(u))]+=k*typeDim(t)*typeDim(u);c[order(type(td(t)),type(td(u)))]+=k*typeDim(t)*typeDim(u);};
 for(let j=0;j<R.length;j++)for(const a of spectators[j]){
  const X=TS(R[j],a,M0),Y=TS(R[j],a,M1);
  for(let f=0;f<4;f++)for(let g=0;g<4;g++)for(let t of Tp)if(X[f][t])for(let u of Tp)if(Y[g][u]){
   const k=X[f][t]*Y[g][u];for(const [v,r] of prod[t][u])tuple(f|g,v,k*r);
  }
 }
 for(const [T,U] of complements){
  const A=TT(T,U,M0),B=TT(T,U,M1);
  for(let t of Tp)for(let u of Tp)if(A[t][u])for(let a of Tp)for(let b of Tp)if(B[a][b]){
   const k=A[t][u]*B[a][b];for(const [p,x] of prod[t][a])for(const [q,y] of prod[u][b])pair(p,q,k*x*y);
  }
 }
 if(s.reduce((z,x)=>z+x,0)!==215040||c.reduce((z,x)=>z+x,0)!==35840)throw "normalized weights not total 1";
 const den=22579200, nums=s.map(x=>den*x/215040).concat(c.map(x=>den*x/35840));
 return {spect:s,comp:c,den,nums};
}
return {tied:hist(false),cross:hist(true)};
})();
const direct = (()=>{
const vs=Array.from({length:8},(_,i)=>i), ab=vs.map(i=>1<<i), P=Array.from({length:15},(_,j)=>j+1);
const bt=Array.from({length:256},()=>0);for(let n=1;n<256;n++)bt[n]=bt[n>>1]+(n&1);
const dot=(x,y)=>bt[x&y]&1, rank1=F=>{
 const V=Array(8).fill(0);
 for(let v of F)while(v){const i=31-Math.clz32(v);if(!V[i]){V[i]=v;break;}v^=V[i];}
 for(let i=0;i<8;i++)if(V[i])for(let j=i+1;j<8;j++)if(V[j]&ab[i])V[j]^=V[i];
 return V.filter(Boolean);
};
const key=V=>V.join(","), ortMemo=new Map(),interMemo=new Map();
const ort=V=>{
 const k=key(V);if(!ortMemo.has(k))ortMemo.set(k,rank1(Array.from({length:256},(_,j)=>j).filter(x=>V.every(v=>!dot(x,v)))));
 return ortMemo.get(k);
};
const inter=(A,B)=>{
 const k=[key(A),key(B)].sort().join(";");
 if(!interMemo.has(k))interMemo.set(k,ort(rank1(ort(A).concat(ort(B)))));
 return interMemo.get(k);
};
const mark=l=>l>=8?[vs.reduce((q,y)=>q|(y===0||dot(l&7,y)?ab[y]:0),0)]:vs.filter(y=>dot(l,y)).map(i=>ab[i]);
const Tswap=l=>(l&3)|((l&4)<<1)|((l&8)>>1);
const mats=[P.map(mark),P.map(l=>mark(Tswap(l)))];
const R=[...new Set(P.flatMap((x,i)=>P.slice(i+1).map(y=>[x,y,x^y].sort((a,b)=>a-b).join(","))))].map(x=>x.split(",").map(Number));
const span=A=>[...new Set(A.reduce((S,x)=>S.concat(S.map(b=>b^x)),[0]))];
const spectators=R.map(T=>P.flatMap((x,i)=>P.slice(i+1).filter(y=>span(T.concat([x,y])).length===16).map(y=>[x,y])));
const complements=R.flatMap((T,i)=>R.slice(i+1).flatMap(U=>span(T.concat(U)).length===16?[[T,U]]:[]));
if(R.length!==35||spectators.some(x=>x.length!==48)||complements.length!==280)throw "physical test census incorrect";
const I=ab;
function obs(T,M){
 const [A,B,C]=T.map(l=>M[l-1]),AB=inter(A,B),AC=inter(A,C),BC=inter(B,C);
 return [I,A,B,C,AB,AC,BC,inter(AB,C),rank1(A.concat(B,C))];
}
function inv(y){
 const [w,a,b,c,ab,ac,bc,f,u]=y;
 const d0=ab-f,d1=ac-f,d2=bc-f,p=a+b+c-u-d0-d1-d2-2*f;
 const s0=a-d0-d1-f-p,s1=b-d0-d2-f-p,s2=c-d1-d2-f-p;
 return [w-s0-s1-s2-d0-d1-d2-f-2*p,s0,s1,d0,s2,d1,d2,f,p];
}
const Tp=Array.from({length:9},(_,i)=>i), typeDim=t=>t===8?2:1, type=t=>t===8?4:bt[t], td=t=>t===8?8:7^t;
const getI=(X,S)=>X.map(A=>inter(A,S).length);
function TS(T,S,M){ // [spectator mask][triangle microtype]
 const A=obs(T,M),[X,Y]=S.map(l=>M[l-1]);
 const one=inv(A.map(a=>a.length)),x=inv(getI(A,X)),y=inv(getI(A,Y)),xy=inv(getI(A,inter(X,Y)));
 const w=[one.map((z,j)=>z-x[j]-y[j]+xy[j]),x.map((z,j)=>z-xy[j]),y.map((z,j)=>z-xy[j]),xy];
 if(w.flat().some(t=>t<0)||w.flat().reduce((z,x,j)=>z+x*typeDim(j%9),0)!==8)throw "invalid triangle and spectators";
 return w;
}
function TT(T,U,M){
 const A=obs(T,M),B=obs(U,M),d=A.map(a=>B.map(b=>inter(a,b).length)),v=d.map(inv),w=Tp.map(j=>inv(Tp.map(i=>v[i][j])));
 const C=Tp.map(i=>Tp.map(j=>w[j][i]));
 if(C.flat().some(t=>t<0)||C.flat().reduce((z,x,j)=>z+x*typeDim(j%9)*typeDim(Math.floor(j/9)),0)!==8)throw "invalid complementary triangles";
 return C;
}
function product(t,s){
 if(t===8&&s===8)return [[3,1],[5,1],[6,1],[7,1]];
 if(t!==8&&s!==8)return [[t|s,1]];
 const m=t===8?s:t;
 if(!m)return [[8,1]];
 if(m===7)return [[7,2]];
 if(bt[m]===2)return [[m,1],[7,1]];
 return ab.slice(0,3).filter(i=>!(m&i)).map(i=>[i|m,1]);
}
const prod=Tp.map(t=>Tp.map(s=>product(t,s))), combos=Array.from({length:5},(_,i)=>Array.from({length:5-i},(_,j)=>[i,i+j])).flat();
const order=(t,u)=>combos.findIndex(([i,j])=>i===Math.min(t,u)&&j===Math.max(t,u));
function hist(cross){
 const s=Array(15).fill(0), c=Array(15).fill(0),M0=mats[0],M1=mats[cross?1:0];
 const tuple=(st,t,k)=>{s[type(t)*3+bt[st]]+=k*typeDim(t);s[type(td(t))*3+bt[3^st]]+=k*typeDim(t);};
 const pair=(t,u,k)=>{c[order(type(t),type(u))]+=k*typeDim(t)*typeDim(u);c[order(type(td(t)),type(td(u)))]+=k*typeDim(t)*typeDim(u);};
 for(let j=0;j<R.length;j++)for(const a of spectators[j]){
  const X=TS(R[j],a,M0),Y=TS(R[j],a,M1);
  for(let f=0;f<4;f++)for(let g=0;g<4;g++)for(let t of Tp)if(X[f][t])for(let u of Tp)if(Y[g][u]){
   const k=X[f][t]*Y[g][u];for(const [v,r] of prod[t][u])tuple(f|g,v,k*r);
  }
 }
 for(const [T,U] of complements){
  const A=TT(T,U,M0),B=TT(T,U,M1);
  for(let t of Tp)for(let u of Tp)if(A[t][u])for(let a of Tp)for(let b of Tp)if(B[a][b]){
   const k=A[t][u]*B[a][b];for(const [p,x] of prod[t][a])for(const [q,y] of prod[u][b])pair(p,q,k*x*y);
  }
 }
 if(s.reduce((z,x)=>z+x,0)!==215040||c.reduce((z,x)=>z+x,0)!==35840)throw "normalized weights not total 1";
 const den=22579200, nums=s.map(x=>den*x/215040).concat(c.map(x=>den*x/35840));
 return {spect:s,comp:c,den,nums};
}

const abb=Array.from({length:64},(_,i)=>1n<<BigInt(i));
function bb(a){let d=0;while(a){a&=a-1n;d^=1;}return d;}
function bigrank(F){
 const V=Array(64).fill(0n);
 for(let v of F)while(v){const j=v.toString(2).length-1;if(!V[j]){V[j]=v;break;}v^=V[j];}
 for(let i=0;i<64;i++)if(V[i])for(let j=i+1;j<64;j++)if(V[j]&abb[i])V[j]^=V[i];
 return V.filter(Boolean);
}
const ok=new Map(),ik=new Map(),kB=X=>X.map(x=>x.toString(16)).join(",");
function Ort64(X){
 const k=kB(X);if(ok.has(k))return ok.get(k);
 const B=Array(64).fill(0n);
 for(const v of X)B[v.toString(2).length-1]=v;
 const R=[];
 for(let i=0;i<64;i++)if(!B[i]){
  let x=abb[i];
  for(let j=0;j<64;j++)if(B[j]&&bb(x&B[j]))x^=abb[j];
  R.push(x);
 }
 const Z=bigrank(R);ok.set(k,Z);return Z;
}
function ino(X,Y){
 const k=[kB(X),kB(Y)].sort().join(";");
 if(!ik.has(k))ik.set(k,Ort64(bigrank(Ort64(X).concat(Ort64(Y)))));
 return ik.get(k);
}
function ten(a,b){
 let u=0n;for(let i=0;i<8;i++)if(a&ab[i])u|=BigInt(b)<<BigInt(8*i);
 return u;
}
const BB=P.map((_,j)=>bigrank(mats[0][j].flatMap(a=>ab.map(e=>ten(a,e))).concat(mats[1][j].flatMap(b=>ab.map(e=>ten(e,b)))))), obsMemo=new Map();
function obn(T){
 const k=T.join(",");
 if(!obsMemo.has(k)){
  const [A,B,C]=T.map(l=>BB[l-1]),AB=ino(A,B),AC=ino(A,C),BC=ino(B,C);
  obsMemo.set(k,[abb,A,B,C,AB,AC,BC,ino(AB,C),bigrank(A.concat(B,C))]);
 }
 return obsMemo.get(k);
}
function spectatorDirect(T,S){
 const A=obn(T),[X,Y]=S.map(l=>BB[l-1]),XY=ino(X,Y);
 const one=inv(A.map(a=>a.length)),x=inv(A.map(a=>ino(a,X).length)),y=inv(A.map(a=>ino(a,Y).length)),xy=inv(A.map(a=>ino(a,XY).length));
 return [one.map((z,j)=>z-x[j]-y[j]+xy[j]),x.map((z,j)=>z-xy[j]),y.map((z,j)=>z-xy[j]),xy];
}
function complementaryDirect(T,U){
 const X=obn(T),Y=obn(U),z=X.map(a=>inv(Y.map(b=>ino(a,b).length))),V=Tp.map(j=>inv(Tp.map(i=>z[i][j])));
 return Tp.map(i=>Tp.map(j=>V[j][i]));
}
let n1=0,n2=0;
for(let j=0;j<R.length;j++)for(const a of spectators[j]){
 const T=R[j],X=TS(T,a,mats[0]),Y=TS(T,a,mats[1]),Z=Array.from({length:4},()=>Array(9).fill(0));
 for(let f=0;f<4;f++)for(let g=0;g<4;g++)for(let t of Tp)if(X[f][t])for(let u of Tp)if(Y[g][u]){
  const k=X[f][t]*Y[g][u];for(const [v,r] of prod[t][u])Z[f|g][v]+=k*r;
 }
 if(JSON.stringify(Z)!==JSON.stringify(spectatorDirect(T,a)))throw "direct OR spectator substitution disagrees";
 n1++;
}
for(const [T,U] of complements){
 const A=TT(T,U,mats[0]),B=TT(T,U,mats[1]),Z=Tp.map(()=>Tp.map(()=>0));
 for(let t of Tp)for(let u of Tp)if(A[t][u])for(let a of Tp)for(let b of Tp)if(B[a][b]){
  const k=A[t][u]*B[a][b];for(const [p,x] of prod[t][a])for(const [q,y] of prod[u][b])Z[p][q]+=k*x*y;
 }
 if(JSON.stringify(Z)!==JSON.stringify(complementaryDirect(T,U)))throw "direct OR complementary substitution disagrees";
 n2++;
}
return {n1,n2,uniqueOrts:ok.size,uniqueIntersections:ik.size};
})();

const published={"order":["E0","E1","E2","S0","S1","S2","P0","P1","EE","ES","ED","EF","EP","SS","SD","SP","PP"],"keep":[0,1,2,3,4,5,12,13,15,16,17,18,19,20,21,23,29],"target":[940800,1881600,940800,1411200,2822400,1411200,940800,1881600,627200,1881600,1881600,1254400,1254400,1411200,2822400,1881600,627200],"old":[[282240,3386880,282240,1411200,2257920,1411200,2257920,0,0,1693440,1693440,0,4515840,1693440,3386880,0,0],[58240,949760,1518720,672000,4166400,1774080,707840,2885120,0,349440,1935360,2392320,376320,1491840,4838400,3118080,806400],[2903040,1935360,645120,3870720,1935360,0,0,0,1935360,5806080,0,1290240,0,2903040,0,0,0],[11289600,0,0,0,0,0,0,0,11289600,0,0,0,0,0,0,0,0],[35280,1128960,1234800,882000,3951360,2363760,282240,2822400,0,211680,3175200,1411200,0,2328480,4656960,1693440,1693440],[0,994560,1666560,322560,3628800,1774080,806400,4193280,0,0,2257920,2580480,483840,967680,3870720,3386880,1935360],[1478400,3252480,268800,2661120,1209600,806400,1344000,537600,725760,4515840,1612800,0,2419200,1209600,0,806400,0],[4838400,2150400,107520,3225600,645120,322560,0,0,3870720,5806080,645120,0,0,967680,0,0,0]],"oldW":["94315/1520802","96460/253467","1505/506934","108517/4055472","78080/760401","230125/3041604","998935/3041604","84875/4055472"]};
const residual=["163380556/3060614025","55452836/145743525","327449/50693400","97538533/3264654960","37994092/437230575","5454127/76040100","601767083/1748922300","661939/93275856"];
const abs=n=>n<0n?-n:n,gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return abs(a)};
function F(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
const add=(a,b)=>F(a[0]*b[1]+a[1]*b[0],a[1]*b[1]), neg=a=>[-a[0],a[1]],mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),str=([n,d])=>n+"/"+d,parse=s=>F(...s.split("/").map(BigInt));
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const {keep,target,old,oldW}=published, cross=keep.map(k=>BigInt(columns.cross.nums[k]));
if(!keep.every((k,j)=>columns.tied.nums[k]===old[4][j]))throw "tied OR certificate differs";
const R=target.map((_,i)=>old.map(o=>F(BigInt(o[i]))).concat([F(cross[i])]));
for(let k=0;k<8;k++){
 const j=R.findIndex((r,i)=>i>=k&&r[k][0]);if(j<0)throw "not rank 8";
 [R[k],R[j]]=[R[j],R[k]];const q=R[k][k];R[k]=R[k].map(x=>div(x,q));
 for(let i=0;i<R.length;i++)if(i!==k&&R[i][k][0]){const v=R[i][k];R[i]=R[i].map((x,z)=>add(x,neg(mul(v,R[k][z]))));}
}
if(R.slice(8).some(z=>z.some(c=>c[0])))throw "outside old span";
const c=R.slice(0,8).map(r=>r[8]), co=c.map((v,i)=>add(mul(F(144n,207n),v),F(i===0?7n:i===4?56n:0n,207n)));
const eps=F(1n,50n), w=residual.map(parse);
if(w.some(v=>v[0]<=0n)||!eq(w.reduce(add,eps),F(1n)))throw "positive weight failure";
for(let i=0;i<8;i++)if(!eq(w[i],add(parse(oldW[i]),neg(mul(eps,co[i])))))throw "solution mismatch";
const ratios=co.map((v,i)=>v[0]>0?div(parse(oldW[i]),v):null).filter(Boolean);
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1], max=ratios.reduce((a,b)=>lt(a,b)?a:b);
const terminal=co.map((v,i)=>add(parse(oldW[i]),neg(mul(max,v))));
if(!eq(max,F(78085n,2580372n))||!terminal.slice(0,7).every(x=>x[0]>0n)||terminal[7][0]!==0n)throw "terminal sharpness failed";
const pairs=Array.from({length:5},(_,i)=>Array.from({length:5-i},(_,j)=>[i,i+j])).flat(), dual=k=>k===4?4:3-k;
const at=(s,t)=>pairs.findIndex(([i,j])=>i===Math.min(s,t)&&j===Math.max(s,t));
const comp=k=>{
 if(k<15){const c=Math.floor(k/3),r=k%3;return 3*dual(c)+2-r;}
 const [i,j]=pairs[k-15];return 15+at(dual(i),dual(j));
};
const unpack=arr=>{
 const M=Array.from({length:30},(_,j)=>{
  const k=keep.indexOf(j),l=keep.indexOf(comp(j));
  if(k<0&&l<0)throw "incomplete dual representatives";return BigInt(arr[k<0?l:k]);
 });
 return M.slice(0,15).map(x=>F(x)).concat(Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>F(M[15+at(i,j)],i===j?1n:2n))).flat());
};
const old40=old.map(unpack), new40=unpack(cross), target40=unpack(target);
let rows=0;
for(let j=0;j<40;j++){
 const cone=mul(F(1n,207n),add(add(mul(F(7n),old40[0][j]),mul(F(56n),old40[4][j])),mul(F(144n),new40[j])));
 const out=w.reduce((z,x,i)=>add(z,mul(x,old40[i][j])),mul(eps,cone));
 if(!eq(out,target40[j]))throw "calibration failure at row "+j;rows++;
}
console.log(JSON.stringify({direct,rows,cross:cross.map(String),span:c.map(str),cone:co.map(str),weight:str(eps),residual:w.map(str),max:str(max),terminal:terminal.map(str)},null,2));

