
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


function qOR(m,i){const X=Ps.get(m)[i],K=comp(X),M=K.flatMap(a=>K.map(b=>tensor(a,b)));return id(64).map((w,j)=>vd(w,M[j]));}
const A35=combF(3,"OR",false),B35=combF(5,"OR",false), V35=[];
for(let w=0;w<8;w++)if(!(w&2)){
 const U=A35.U[w].concat(A35.U[w|8]),V=B35.V[w|2].concat(B35.V[w|2|8]);
 for(const u of U)for(const v of V)V35.push({u,v});
}
if(V35.length!==424)throw "original word-coordinate width";
const sparse35=[[24,-1],[25,-1],[26,1],[27,1],[56,-1],[57,-1],[58,1],[59,1],[88,-1],[89,-1],[90,1],[91,1],[120,-1],[121,-1],[122,1],[123,1],[174,1],[175,-1],[182,1],[183,-1],[190,1],[191,-1],[198,1],[199,-1],[206,1],[207,-1],[214,1],[215,-1],[222,1],[223,-1],[230,1],[231,-1],[238,-1],[239,1],[246,-1],[247,1],[254,-1],[255,1],[262,-1],[263,1],[270,1],[271,-1],[278,1],[279,-1],[286,1],[287,-1],[294,1],[295,-1],[302,-1],[303,1],[310,-1],[311,1],[318,-1],[319,1],[326,-1],[327,1],[334,-1],[335,1],[342,-1],[343,1],[350,-1],[351,1],[358,-1],[359,1],[366,-1],[367,1],[374,-1],[375,1],[382,-1],[383,1],[390,-1],[391,1],[398,1],[399,-1],[406,1],[407,-1],[414,1],[415,-1],[422,1],[423,-1]];
const port=id(64).map((_,j)=>sparse35.reduce((z,[k,c])=>{
 const {u,v}=V35[k],a=c*u[j];return a?z.map((x,t)=>x+a*v[t]):z;
},Array(64).fill(0)));
const T0=transport(reps.get(5).map((a,j)=>reps.get(5)[j===1?2:j===2?1:j]),reps.get(3)),T=T0.flatMap(a=>T0.map(b=>tensor(a,b)));
const mir=M=>mul(mul(T,M),T);

const Vp=[];
for(let w=0;w<8;w++)if(!(w&2)){
 const PA=primal(3),U=PA.U[w].concat(PA.U[w|8]),V=B35.V[w|2].concat(B35.V[w|2|8]);
 for(const u of U)for(const v of V)Vp.push({u,v});
}
if(Vp.length!==104)throw "pure-to-OR word coefficient width";
const sparsePure=[[16,1],[17,-1],[18,1],[19,-1],[48,1],[49,-1],[50,1],[51,-1],[76,-1],[77,1],[84,-1],[85,1],[92,1],[93,-1],[100,1],[101,-1]];
const gp=id(8).map((_,j)=>sparsePure.reduce((z,[k,c])=>{
 const {u,v}=Vp[k],a=c*u[j];return a?z.map((x,t)=>x+a*v[t]):z;
},Array(64).fill(0)));
const ORx=port,ORmirror=mir(port);
const slots=[2,3,4,5,-2,-3,-4,-5], d=a=>a>0?64:8, normal=Math.abs;
const data=new Map(slots.map(a=>[a,a>0?combF(a,"OR",false):primal(-a)])), Kkey=(a,b)=>a+","+b;
const Zm=(a,b)=>Array.from({length:d(a)},()=>Array(d(b)).fill(0));
const aplus=(A,B)=>A.map((v,j)=>v.map((x,k)=>x+B[j][k])), amin=A=>A.map(v=>v.map(x=>-x)), nz=M=>M.some(v=>v.some(Boolean));
const E=Array.from({length:3},(_,i)=>new Map(slots.map(a=>[Kkey(a,a),a>0?qOR(a,i):Ps.get(-a)[i]])));
const Fm=new Map();
for(const [m,n,j] of [[3,2,1],[5,4,2]])for(const sign of [1,-1]){
 const fr=reps.get(m).slice();fr[0]^=fr[j];
 const G=transport(fr,reps.get(n)),U=sign===1?G.flatMap(a=>G.map(b=>tensor(a,b))):G;
 const a=sign*m,b=sign*n,p=E[0].get(Kkey(a,a));
 Fm.set(Kkey(a,b),mul(mul(E[0].get(Kkey(b,b)),U),id(d(a)).map((x,j)=>vd(x,p[j]))));
}
const G0=[new Map(),new Map([[Kkey(3,5),ORx]]),new Map([[Kkey(5,3),ORmirror]])];
const GM=[new Map(),new Map([...G0[1],[Kkey(-3,5),gp]]),new Map([...G0[2],[Kkey(-5,3),mul(mul(T,gp),T0)]])];
function prodBlk(A,B,a,b){
 let out=Zm(a,b);for(const c of slots){const X=A.get(Kkey(c,b)),Y=B.get(Kkey(a,c));if(X&&Y)out=aplus(out,mul(X,Y));}return out;
}
function makeMix(ports){
 return E.map((D0,i)=>{
  const P0=new Map(D0);for(const [k,M] of ports[i])P0.set(k,M);
  const out=new Map(P0);
  for(const a of slots)for(const b of slots){
   const sum=aplus(prodBlk(P0,Fm,a,b),amin(prodBlk(Fm,P0,a,b)));
   if(nz(sum)){const k=Kkey(a,b);out.set(k,aplus(out.get(k)??Zm(a,b),sum));}
   for(const c of slots)if(Fm.has(Kkey(a,c))&&nz(prodBlk(Fm,P0,c,b)))throw "missing quadratic term";
  }
  return out;
 });
}
const Rm=makeMix(GM), Bas=makeMix([new Map(),new Map(),new Map()]), Don=makeMix(G0), checks=[];
for(let i=0;i<3;i++){
 let n=0, im=0;
 for(const a of slots)for(const b of slots){
  const Q=Rm[i].get(Kkey(a,b))??Zm(a,b);
  if(!eq(prodBlk(Rm[i],Rm[i],a,b),Q))throw ["not idempotent",i,a,b];
  for(let j=0;j<i;j++)if(!eq(prodBlk(Rm[j],Rm[i],a,b),prodBlk(Rm[i],Rm[j],a,b)))throw ["commutator",i,j,a,b];
  for(const v of Q)for(const z of data.get(b).ann[1<<i]){if(dotZ(v,z))throw ["fixed image",i,a,b];im++;}
  if(!nz(Q))continue;
  for(let l=1;l<16;l++)if(!(l>>i&1))for(const x of data.get(a).marks[l]){
   const y=app(Q,x);for(const z of data.get(b).ann[l]){if(dotZ(y,z))throw ["physical native",i,a,b,l];n++;}
  }
 }
 checks.push([i,n,im]);
}
function compare(R,i,l){
 const X=slots.reduce((z,a)=>z+rankUnit(data.get(a).marks[1<<i]),0),
 P=slots.reduce((z,a)=>z+rankUnit(data.get(a).marks[l]),0);
 const v=slots.flatMap(a=>data.get(a).marks[l].map(x=>slots.flatMap(b=>app(R[i].get(Kkey(a,b))??Zm(a,b),x))));
 return [P,X,rankUnit(v)];
}
const compareRows=[[0,3],[0,5],[1,3],[2,5]].map(([i,l])=>[i,l,compare(Bas,i,l),compare(Don,i,l),compare(Rm,i,l)]);
return {checks,compareRows,dimension:slots.reduce((z,a)=>z+d(a),0),slots,frames:Object.fromEntries(slots.filter(m=>m>0).map(m=>[m,reps.get(m)])),raw0:Bas.map(x=>[...x]),raw1:Don.map(x=>[...x]),raw2:Rm.map(x=>[...x])};})();
function rawNativeCombFamily(kind,normals,frames){
 const L=Array.from({length:15},(_,j)=>j+1),H=L.slice(0,7),axes=[1,2,4],V=[1,2,4,8],
 I=Array.from({length:8},(_,j)=>Array.from({length:8},(_,i)=>+(i===j))), zero=()=>Array(8).fill(0);
 const dZ=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0),ap=(v,M)=>M[0].map((_,j)=>v.reduce((z,x,k)=>z+x*M[k][j],0)),
 Pm=(A,B)=>A.map(v=>ap(v,B)),sub=(A,B)=>A.map((v,j)=>v.map((x,k)=>x-B[j][k])),
 add=(A,B)=>A.map((v,j)=>v.map((x,k)=>x+B[j][k])),is0=A=>!A.some(v=>v.some(Boolean)),
 ident=d=>Array.from({length:d},(_,j)=>Array.from({length:d},(_,i)=>+(i===j))),H3=H.concat([0]);
 const choose=(A,k)=>k===0?[[]]:A.flatMap((x,i)=>choose(A.slice(i+1),k-1).map(z=>[x,...z]));
 const dot=(x,y)=>{let r=0;for(let z=x&y;z;z&=z-1)r^=1;return r;},tf=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
 const qm=(m)=>{let j=1;const a=L.find(x=>(x&m)===x);return V.map(x=>{const t=x&m?8:0;if(x===a)return t;const u=j;j*=2;return u|t;});};
 const gp=(g,x)=>g.reduce((z,t,j)=>z^((x&(1<<j))?t:0),0),q=x=>Array.from({length:8},(_,j)=>j?-dot(x&7,j):1);
 const comb=l=>l<8?H.filter(y=>dot(l,y)).map(y=>I[y]):[q(l)],an=l=>l<8?[0,...H.filter(y=>!dot(l,y))].map(y=>I[y]):H.map(y=>I[y].map((x,i)=>i===0?dot(l^8,y):x));
 function er(x,k){
  const E=[];
  if(x<8){const y0=k&7,s=(k&8)?-1:1;
    E.push(k&8?H.reduce((a,j)=>a.map((y,i)=>i===j&&dot(j,x)?1:y),zero()):zero());
    for(const y of H)E.push(dot(y,x)?I[y]:I[y^y0].map(t=>-s*t));
  }else{const a=comb(x)[0],y0=k&7; E.push(!y0||k&8?a:zero());for(const y of H)E.push(y===y0?a.map(t=>t*((k&8)?1:-1)):zero());}
  return E;}
 const T=choose(Array.from({length:8},(_,j)=>j),3),tens=(A,B)=>A.flatMap(u=>B.map(v=>tf(u,v))),
 wedge=(a,b,c)=>T.map(([i,j,k])=>a[i]*(b[j]*c[k]-b[k]*c[j])-a[j]*(b[i]*c[k]-b[k]*c[i])+a[k]*(b[i]*c[j]-b[j]*c[i])),
 r=l=>l<8?2:1, d=kind==="comb"?8:kind==="or"?64:56,Id=ident(d);
 function unitRows(A,k){
  const B=A.map(a=>[...a]);let h=0;
  for(let j=0;j<k;j++){let i=h;while(i<B.length&&Math.abs(B[i][j])!==1)i++;
   if(i===B.length){if(B.slice(h).some(a=>a[j]))throw Error('nonunit native cut');continue;}
   [B[h],B[i]]=[B[i],B[h]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
   for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const n=B[z][j];B[z]=B[z].map((x,k)=>x-n*B[h][k]);}h++;
  }return B.slice(0,h);
 }
 function occ(M,t){
  const N=sub(I,M);
  return T.map(J=>{let w=Array(56).fill(0);
   for(let s=0;s<8;s++){
    if((s&1)+((s>>1)&1)+((s>>2)&1)<t)continue;
    const v=wedge(...J.map((a,b)=>s&(1<<b)?M[a]:N[a]));w=w.map((x,j)=>x+v[j]);
   }
   return w;
  });
 }
 function fLift(M){if(kind==="comb")return M;if(kind==="or")return tens(M,M);return T.map(J=>wedge(...J.map(a=>M[a])));}
 function chart(m){
  const g=frames[m],p=Object.fromEntries(axes.map(h=>[h,er(gp(g,h),L.find(k=>L.every(l=>dot(k,gp(g,l))===+(!!(l&h)))))])),
    E=Object.fromEntries(axes.map(h=>[h,kind==="comb"?p[h]:kind==="or"?sub(Id,tens(sub(I,p[h]),sub(I,p[h]))):occ(p[h],r(gp(g,h)))])),
    Ac={},An={};
  for(const l of L){const x=gp(g,l),A=comb(x),B=an(x),k=r(x);
   if(kind==="comb"){Ac[l]=A;An[l]=B;continue;}
   if(kind==="or"){Ac[l]=unitRows(tens(A,I).concat(tens(I,A)),64);An[l]=unitRows(tens(B,B),64);continue;}
   Ac[l]=unitRows(choose(A,k).flatMap(v=>choose(I,3-k).map(w=>wedge(...v,...w))),56);
   An[l]=unitRows(choose(B,4-k).flatMap(v=>choose(I,k-1).map(w=>wedge(...v,...w))),56);
  }
  return {m,g,Ac,An,p,E};
 }

 const Ms=normals,W=Object.fromEntries(Ms.map(m=>[m,chart(m)]));
 const N=Object.fromEntries(Ms.map(m=>[m,Object.fromEntries(axes.map(h=>[h,Id.map(v=>v.map(()=>0))]))]));
 return {kind,d,Ms,W,N}; }
function checkNativeMixedORQuartet(C){
 const shape=C.slots,frames=C.frames,Ms=shape.filter(x=>x>0),p=rawNativeCombFamily("comb",Ms,frames),o=rawNativeCombFamily("or",Ms,frames),d=shape.map(x=>x>0?64:8),ofs=d.map((_,j)=>d.slice(0,j).reduce((a,b)=>a+b,0)),n=d.reduce((a,b)=>a+b,0),draw={W:Object.fromEntries(shape.map(x=>[x,x>0?o.W[x]:p.W[-x]]))};
 const L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],D=[false,true],wanted=[[0,3],[0,5],[1,3],[2,5]];
 const sparse=(A,dual)=>A.map(Z=>{
  const R=Array.from({length:n},()=>new Map());
  if(dual)R.forEach((v,j)=>v.set(j,1));
  for(const [name,B] of Z){
   const [s,t]=name.split(",").map(x=>shape.indexOf(Number(x))),a=ofs[s],b=ofs[t];
   if(s<0||t<0)throw Error('wrong physical slots');
   for(let i=0;i<d[s];i++)for(let j=0;j<d[t];j++)if(B[i][j]){
    const [u,v,c]=dual?[b+j,a+i,-B[i][j]]:[a+i,b+j,B[i][j]];
    const d=(R[u].get(v)??0)+c;if(d)R[u].set(v,d);else R[u].delete(v);
   }
  }return R;
 });
 function mul(A,B){return A.map(v=>{
  const out=new Map();for(const[j,x]of v)for(const[k,y]of B[j]){const z=(out.get(k)??0)+x*y;if(z)out.set(k,z);else out.delete(k);}return out;
 });}
 const same=(A,B)=>A.every((v,j)=>v.size===B[j].size&&[...v].every(([i,x])=>x===B[j].get(i)));
 const apply=(s,x,Q)=>{const a=Array(n).fill(0);for(let i=0;i<d[s];i++)if(x[i])for(const[j,y]of Q[ofs[s]+i])a[j]+=x[i]*y;return a;};
 const dot=(u,v)=>u.reduce((z,x,j)=>z+x*v[j],0),ap=(x,M)=>M[0].map((_,j)=>x.reduce((s,y,k)=>s+y*M[k][j],0));
 function coords(B){
  const n=B[0].length,R=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
  // Reverse pivot order to independently extract a primitive projection to coordinates.
  for(let j=n-1;j>=0;j--){let i=h;while(i<R.length&&Math.abs(R[i][j])!==1)i++;
   if(i===R.length){if(R.slice(h).some(a=>a[j]))throw Error('nonunit target coordinates');continue;}
   [R[h],R[i]]=[R[i],R[h]];if(R[h][j]===-1)R[h]=R[h].map(x=>-x);
   for(let z=0;z<R.length;z++)if(z!==h&&R[z][j]){const n=R[z][j];R[z]=R[z].map((x,k)=>x-n*R[h][k]);}h++;ps.push(j);
  }
  const M=R.map(v=>v.slice(n));
  if(h!==B.length)throw Error('not primitive full target');
  return x=>ap(ps.map(j=>x[j]),M);
 }
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b];}return a;}
 function rankZ(A){
  const n=A[0].length,B=A.map(v=>v.map(BigInt));let rank=0,d=1n,primitive=true;
  for(let j=0;j<n;j++){
   let i=rank;while(i<B.length&&abs(B[i][j])!==1n)i++;
   if(i===B.length){i=rank;while(i<B.length&&!B[i][j])i++;if(i===B.length)continue;primitive=false;}
   else if(i!==rank)d=-d;
   [B[rank],B[i]]=[B[i],B[rank]];const q=B[rank][j];d*=q;
   for(let t=rank+1;t<B.length;t++){
    const r=B[t][j];if(!r)continue;
    const g=gcd(q,r),u=q/g,v=r/g;for(let s=j;s<n;s++)B[t][s]=u*B[t][s]-v*B[rank][s];
    let h=0n;for(let s=j+1;s<n;s++)h=gcd(h,B[t][s]);if(h>1n){if(primitive){} else for(let s=j+1;s<n;s++)B[t][s]/=h;}
   }
   rank++;
  }
  return {rank,primitive,det:rank===n&&primitive?String(d):null};
 }
 const res=[];
 for(const dual of D){
  const mode=dual?"An":"Ac",opp=dual?"Ac":"An",A=shape.map(m=>draw.W[m]),before=sparse(C.raw0,dual),mid=sparse(C.raw1,dual),after=sparse(C.raw2,dual);
  const witness=[];
  for(const Q of [before,mid,after]){
   const checks=[];
   for(let i=0;i<3;i++){
    if(!same(mul(Q[i],Q[i]),Q[i]))throw Error("idempotent failure");
    for(let j=0;j<i;j++)if(!same(mul(Q[i],Q[j]),mul(Q[j],Q[i])))throw Error("commutator failure");
    let marks=0,img=0,ident=0;
    for(let s=0;s<shape.length;s++){
     for(let q=0;q<d[s];q++)for(let t=0;t<shape.length;t++)for(const u of A[t][opp][H[i]]){
      const x=dot(u,Array.from({length:d[t]},(_,j)=>Q[i][ofs[s]+q].get(ofs[t]+j)??0));if(x)throw Error("actual full image wrong");img++;
     }
     for(const v of A[s][mode][H[i]]){const x=apply(s,v,Q[i]);if(x.some((y,j)=>y!==(j>=ofs[s]&&j<ofs[s]+d[s]?v[j-ofs[s]]:0)))throw Error("identity on head fails");ident++;}
     for(const l of L)if(!(l&H[i]))for(const v of A[s][mode][l]){
      const x=apply(s,v,Q[i]);for(let t=0;t<shape.length;t++)for(const w of A[t][opp][l]){
       if(dot(w,x.slice(ofs[t],ofs[t]+d[t])))throw Error("actual carried mark failure");marks++;
      }
     }
    }
    checks.push({marks,img,ident});
   }
   const rank=wanted.map(([i,l])=>{
    const css=A.map(W=>coords(W[mode][H[i]])),recs=A.flatMap((W,s)=>W[mode][l].map(v=>{const x=apply(s,v,Q[i]);return css.flatMap((c,j)=>c(x.slice(ofs[j],ofs[j]+d[j])));}));
    
    const o0=A.slice(0,4).reduce((x,W)=>x+W[mode][l].length,0),o1=A.slice(0,4).reduce((x,W)=>x+W[mode][H[i]].length,0);
    const om=rankZ(recs.slice(0,o0).map(v=>v.slice(0,o1))), cm=rankZ(recs.slice(o0).map(v=>v.slice(o1)));
    const wrong=dual?recs.slice(o0).some(v=>v.slice(0,o1).some(Boolean)):recs.slice(0,o0).some(v=>v.slice(o1).some(Boolean));
    const cross=rankZ(dual?recs.slice(0,o0).map(v=>v.slice(o1)):recs.slice(o0).map(v=>v.slice(0,o1)));
    if(wrong)throw Error('wrong off-diagonal orientation');
    return [i,l,recs.length,recs[0].length,rankZ(recs),{or:om,comb:cm,cross,defectTransfer:rankZ(recs).rank-om.rank-cm.rank}];

   });
   witness.push({checks,rank});
  }
  const expected=dual?[[152,152,116,116],[152,152,118,118],[152,152,120,120]]:[[136,136,100,100],[136,136,102,102],[136,136,104,104]];
  if(!witness.every((w,j)=>w.rank.every((r,i)=>r[4].rank===expected[j][i]&&r[4].primitive)))throw Error('unexpected exact partner rank or nonprimitive image');
  
  for(let i=0;i<4;i++){
   const [F,B,C]=witness.map(a=>a.rank[i][5]);
   if(B.or.rank!==C.or.rank||B.comb.rank!==C.comb.rank||F.comb.rank!==C.comb.rank)throw Error('mixed step changed same-template comparison');
   if(C.defectTransfer!==(i>=2?2:0)||C.cross.rank!==(i>=2?2:0)||B.cross.rank!==0||F.cross.rank!==0)throw Error('incorrect independent deficiency transfer');
  }
  res.push({dual,witness});
 }
 return res;
}

console.log(JSON.stringify(checkNativeMixedORQuartet(result),null,2));
