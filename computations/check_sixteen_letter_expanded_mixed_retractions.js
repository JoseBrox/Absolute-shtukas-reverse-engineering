const balance = (()=>{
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


const old={"firstDim":38,"meta":[{"D":5,"I":5,"O":38,"rows":188},{"D":6,"I":5,"O":38,"rows":188}],"W":50,"rank":15,"scales":[1,1],"delta5":[1,1,1,1,-1],"delta6":[1,1,1,1,-1],"Ucoeff":[0,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"residuals":376},third={"bridges":[[0,1,6,38],[1,0,5,38]],"rank":9,"scales":[-1,-1,-1,1],"rows":188,"diag":[-1,0,0,0,0],"U":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,1]};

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
const i=0,PP=3,XX=1, bit=1<<i, rest=[0,2,4,6,8,10,12,14], isUpper=t=>rest.every((r,j)=>!(t>>j&1)||rest.every((b,k)=>(b&r)!==r||(t>>k&1)));
const allowed=Array.from({length:256},(_,j)=>j).filter(isUpper);
const candidates=[];
for(const typ of ["P","O"])for(let m=1;m<=15;m++){
 const A=typ==="P"?primal(m):combF(m,"OR",false), e={typ,m,used:typ==="P"?m<=7:[3,5,6].includes(m),dimP:rankUnit(A.marks[PP]),dimX:rankUnit(A.marks[XX]),gaps:[],absolute:[]};
 for(const t of allowed){
  const q=A.U.flatMap((z,w)=>t>>(rest.indexOf(w&~bit))&1?[]:z);
  const a=e.dimP-rankUnit(A.marks[PP].map(v=>q.map(u=>dotZ(u,v))));
  const b=e.dimX-rankUnit(A.marks[XX].map(v=>q.map(u=>dotZ(u,v))));
  e.gaps.push(a-b);e.absolute.push([a,b]);
 }
 candidates.push(e);
}
const current=allowed.map((t,i)=>({t,d:candidates.filter(x=>x.used).reduce((z,x)=>z+x.gaps[i],0),W:rest.filter((r,j)=>t>>j&1)}));
const j=current.findIndex(x=>x.t===204);
const used=candidates.filter(c=>c.used);

const orSlots=candidates.filter(c=>c.typ==="O"), addedPairs=[];
for(let i=0;i<orSlots.length;i++)for(let j=i;j<orSlots.length;j++){
 const g=current.map((c,r)=>c.d+orSlots[i].gaps[r]+orSlots[j].gaps[r]);
 if(g.at(-1)===0&&g.every(x=>x<=0))addedPairs.push({pair:[orSlots[i].m,orSlots[j].m],g});
}
return {current,candidates,singleX2:used.reduce((z,c)=>z.map((x,i)=>x+c.absolute[current.findIndex(x=>x.t===204)][i]),[0,0]),add:addedPairs};
})();
const repair = (literalBase)=>{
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


const old={"firstDim":38,"meta":[{"D":5,"I":5,"O":38,"rows":188},{"D":6,"I":5,"O":38,"rows":188}],"W":50,"rank":15,"scales":[1,1],"delta5":[1,1,1,1,-1],"delta6":[1,1,1,1,-1],"Ucoeff":[0,-1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"residuals":376},third={"bridges":[[0,1,6,38],[1,0,5,38]],"rank":9,"scales":[-1,-1,-1,1],"rows":188,"diag":[-1,0,0,0,0],"U":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,1]};
const P0="p",O0="o", PID=m=>P0+m,OID=m=>O0+m;
const slots=[];
for(let m=1;m<=7;m++)slots.push({key:PID(m),t:P0,m,d:8,...primal(m),literal:Ps.get(m)});
for(const m of [2,3,5,6,7]){
 const h=combF(m,"OR",false),T=Array.from({length:4},(_,i)=>mat(h.V.flatMap((C,w)=>w>>i&1?C.map((v,j)=>[1,h.U[w][j],v]):[]),64,64));
 slots.push({key:OID(m),t:O0,m,d:64,...h,literal:T});
}
const get=new Map(slots.map(r=>[r.key,r])), N=new Map();
const key=(a,b)=>a+','+b, g=(a,b)=>N.get(key(a,b));
const add2=(A,B)=>A.map((v,j)=>v.map((a,i)=>a+B[j][i]));
const neg2=A=>A.map(v=>v.map(a=>-a));
const zeroM=(s,t)=>Array.from({length:s},()=>Array(t).fill(0));
function scaleSum(A,c,s,t){
 let M=zeroM(s,t);for(let z=0;z<A.length;z++)if(c[z])M=add2(M,A[z].map(v=>v.map(a=>a*c[z])));return M;
}
function set(a,b,A){if(!A.some(v=>v.some(Boolean)))throw "unexpected zero chosen leg";N.set(key(a,b),A);}
for(const [k,A] of S){
 const [m,D]=k.split(",").map(Number);if(m<=7)set(PID(m),PID(m^D),A);
}
for(const [D,c] of [[5,old.delta5],[6,old.delta6],[3,third.diag]])set(PID(7),PID(7^D),scaleSum(variables(7,D,7^D),c,8,8));
for(const [m,i,c,ends] of [[3,2,old.Ucoeff,[0,1]],[6,0,third.U.slice(0,38),[1]],[5,1,third.U.slice(38),[0]]]){
 const A=get.get(PID(7)),B=get.get(OID(m));
 const U=closed(A,B,i).map(u=>mat(u,8,64));
 set(A.key,B.key,scaleSum(U,c,8,64));
 for(const j of ends){
  const C=get.get(PID(m^(1<<j))),V=closed(B,C,j);
  if(V.length!==1)throw "lost primitive second arrow";
  set(B.key,C.key,mat(V[0],64,8));
 }
}
const N2=new Map();
for(const a of slots)for(const b of slots){
 let sum=zeroM(a.d,b.d),found=false;
 for(const c of slots)if(g(a.key,c.key)&&g(c.key,b.key)){sum=add2(sum,mul(g(c.key,b.key),g(a.key,c.key)));found=true;}
 if(found)N2.set(key(a.key,b.key),sum);
}
for(const [k] of N2){const [a,b]=k.split(",");if(slots.some(c=>g(b,c.key)))throw "third depth occurs";}
const Q=[];
let closedDots=0,nonzeroBlocks=0;
for(let i=0;i<4;i++){
 const qq=new Map();
 for(const a of slots)for(const b of slots){
  let R=a===b?a.literal[i]:zeroM(a.d,b.d);
  const x=g(a.key,b.key),x2=N2.get(key(a.key,b.key));
  if(x)R=add2(R,add2(mul(x,a.literal[i]),neg2(mul(b.literal[i],x))));
  if(x2)R=add2(R,mul(b.literal[i],x2));
  for(const c of slots)if(g(a.key,c.key)&&g(c.key,b.key))R=add2(R,neg2(mul(g(c.key,b.key),mul(c.literal[i],g(a.key,c.key)))));
  if(!R.some(v=>v.some(Boolean)))continue;
  qq.set(key(a.key,b.key),R);nonzeroBlocks++;
  for(let L=1;L<16;L++)if(!(L>>i&1))for(const u of a.marks[L]){
   const y=app(R,u);
   for(const z of b.ann[L]){if(dotZ(y,z))throw "full cone native closure failed";closedDots++;}
  }
 }
 Q.push(qq);
}


if(literalBase) for(let i=0;i<4;i++)Q[i]=new Map(slots.map(a=>[key(a.key,a.key),a.literal[i]]));
const G=new Map(), E=new Map();
for(const a of slots){
 E.set(key(a.key,a.key),id(a.d));
 const m=(a.m&2)?a.m^1:a.m,b=get.get(a.t+m);
 if(!b)throw "partner orbit left carrier";
 const f=reps.get(a.m).slice();f[0]^=f[1];
 const T=transport(f,reps.get(m));
 G.set(key(a.key,b.key),a.t===P0?T:T.flatMap(u=>T.map(v=>tensor(u,v))));
}
function compBlock(A,B){
 const R=new Map();
 for(const a of slots)for(const b of slots){
  let M=zeroM(a.d,b.d);
  for(const c of slots){
   const f=A.get(key(c.key,b.key)),g=B.get(key(a.key,c.key));
   if(f&&g)M=add2(M,mul(f,g));
  }
  if(M.some(v=>v.some(Boolean)))R.set(key(a.key,b.key),M);
 }
 return R;
}
function plusBlock(A,B,sign=1){
 const R=new Map();
 for(const a of slots)for(const b of slots){
  const k=key(a.key,b.key),v=A.get(k),w=B.get(k);
  if(!v&&!w)continue;
  const M=add2(v??zeroM(a.d,b.d),sign===1?w??zeroM(a.d,b.d):neg2(w??zeroM(a.d,b.d)));
  if(M.some(v=>v.some(Boolean)))R.set(k,M);
 }
 return R;
}
const PG=compBlock(Q[0],G), Move=compBlock(PG,plusBlock(E,Q[0],-1)), Qstar=plusBlock(Q[0],Move);
const gg=plusBlock(compBlock(G,G),E,-1).size;
if(gg)throw "non-physical involution";
if(plusBlock(compBlock(Qstar,Qstar),Qstar,-1).size)throw "candidate not idempotent";
let closes=0, PnotFixed=0;
for(const a of slots)for(const b of slots){
 const A=Qstar.get(key(a.key,b.key));
 if(!A)continue;
 for(let L=1;L<16;L++)if(!(L&1))for(const u of a.marks[L]){
  const y=app(A,u);
  for(const z of b.ann[L]){if(dotZ(y,z))throw "one-axis repaired closure failed";closes++;}
 }
 for(const v of A)for(const w of b.ann[1])if(dotZ(v,w))throw "extended projection output leaves its image";
}
const dims=slots.reduce((z,a)=>z+a.d,0);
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
 if(rows.slice(used).some(r=>r.some(Boolean)))throw "nonprimitive unit reduction";
 return used;
}
const tests=[];
for(let L=1;L<16;L++)if(!(L&1)){
 const Xrank=slots.reduce((g,a)=>g+a.literal[0].reduce((z,x,j)=>z+x[j],0),0), m=L|1;
 const P=slots.reduce((z,a)=>z+unitRank(a.marks[m]),0);
 const stack=R=>slots.flatMap(a=>a.marks[m].map(v=>slots.flatMap(b=>{
  const T=R.get(key(a.key,b.key));return T?app(T,v):Array(b.d).fill(0);
 })));
 const prior=unitRank(stack(Q[0]));
 let after;try{after=unitRank(stack(Qstar));}catch(e){after=String(e);}
 tests.push({L,Xrank,P,prior,after});
}

const comms=Array.from({length:3},(_,j)=>{
 const C=plusBlock(compBlock(Qstar,Q[j+1]),compBlock(Q[j+1],Qstar),-1);
 const defects=[];
 for(const a of slots)for(const b of slots){
  const A=C.get(key(a.key,b.key));
  if(!A)continue;
  const vl=[];
  for(let L=1;L<16;L++)if(!(L>>(j+1)&1)){
   let count=0,max=0;
   for(const u of a.marks[L]){
    const y=app(A,u);
    for(const z of b.ann[L]){const k=dotZ(y,z);if(k){count++;max=Math.max(max,Math.abs(k));}}
   }
   if(count)vl.push({L,count,max});
  }
  defects.push({block:key(a.key,b.key),nonzero:A.flat().filter(Boolean).length,coeff:[...new Set(A.flat().filter(Boolean))].sort((a,b)=>a-b),vl});
 }
 return defects;
});
return {dims,closes,comms,tests};
};
const mixed=repair(false), literal=repair(true);
const ranks=x=>x.tests.map(z=>z.after).join(',');
if(ranks(mixed)!=='157,157,157,157,157,157,157'||ranks(literal)!=='157,154,154,157,157,154,154'||literal.comms.map(x=>x.length).join(',')!=='1,0,0'||literal.comms[0][0].block!=='o7,o6')throw Error('rank or commutation assertion failed');
console.log(JSON.stringify({balance,mixed,literal},null,2));
