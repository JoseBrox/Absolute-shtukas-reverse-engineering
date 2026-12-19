const result = (()=>{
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

function mat(terms,d,f){
 return Array.from({length:d},(_,j)=>Array.from({length:f},(_,i)=>terms.reduce((z,[c,u,v])=>z+c*u[j]*v[i],0)));
}
function unitSolve(input,W){
 let A=input.map(r=>[...r]), p=0;const piv=[];
 while(p<A.length){
  let j=-1,k=-1;
  for(let i=p;i<A.length&&j<0;i++)for(let q=0;q<W;q++)if(Math.abs(A[i][q])===1){j=i;k=q;break;}
  if(j<0)break;
  [A[p],A[j]]=[A[j],A[p]];if(A[p][k]===-1)A[p]=A[p].map(x=>-x);
  for(let i=0;i<A.length;i++)if(i!==p&&A[i][k]){const d=A[i][k];A[i]=A[i].map((x,z)=>x-d*A[p][z]);}
  piv.push(k);p++;
 }
 if(A.slice(p).some(r=>r.some(Boolean)))return {sol:null,rank:p,remain:A.slice(p).filter(r=>r.some(Boolean)).length};
 const sol=Array(W).fill(0);for(let i=0;i<p;i++)sol[piv[i]]=A[i][W];
 if(input.some(r=>r.slice(0,W).reduce((z,x,j)=>z+x*sol[j],0)!==r[W]))throw "restoration substitution failed";
 return {sol,rank:p};
}

const m=7, H=combF(3,"OR",false),src=primal(m), UU=closed(src,H,2).map(u=>mat(u,8,64)), reports=[];
const rows=[],meta=[];
for(const D of [5,6]){
 const n=m^D,[i,j]=[0,1,2,3].filter(h=>D>>h&1), tgt=primal(n);
 const W=variables(m,D,n), V0=closed(H,tgt,i);
 if(W.length!==5||V0.length!==1)throw "unexpected repair spaces";
 const V=mat(V0[0],64,8), P=UU.map(U=>mul(V,U));
 const A=mul(S.get((m^(1<<j))+','+(1<<i)),S.get(m+','+(1<<j)));
 const B=mul(S.get((m^(1<<i))+','+(1<<j)),S.get(m+','+(1<<i)));
 const cut=rows.length;
 for(const z of [i,j])for(let L=1;L<16;L++)if(!(L>>z&1))for(const a of src.marks[L])for(const b of tgt.ann[L]){
  const xb=M=>dotZ(b,app(M,a)), Wv=W.map(xb), zero=W.map(()=>0), right=xb(z===i?A:B);
  rows.push((D===5?Wv.concat(zero):zero.concat(Wv)).concat(z===i?P.map(M=>-xb(M)):P.map(M=>0),D===5?[-right,0]:[0,-right]));
 }
 meta.push({D,I:W.length,O:P.length,rows:rows.length-cut});
}
const W=12+UU.length, basis=nullAny(rows.map(r=>r.map(BigInt)),W);
for(const v of basis)if(rows.some(r=>dotZ(r,v)!==0))throw "nullspace certificate failed";
const pairs=basis.map(x=>x.slice(-2));
const rel=pairs.filter(r=>r.some(Boolean)), best=basis.find(x=>x.slice(-2).every(Boolean));
const r0=basis.find(x=>x[W-2]===1&&x[W-1]===0),r1=basis.find(x=>x[W-2]===0&&x[W-1]===1);
if(!r0||!r1)throw "scaled solutions missing";
const z=r0.map((v,j)=>v+r1[j]);
if(rows.some(r=>dotZ(r,z)!==0)||z[W-2]!==1||z[W-1]!==1)throw "integral common repair failed";
return {firstDim:UU.length,meta,W,rank:W-basis.length,scales:z.slice(-2),delta5:z.slice(0,5),delta6:z.slice(5,10),Ucoeff:z.slice(10,-2),residuals:rows.length};
})();
console.log(JSON.stringify(result,null,2));
