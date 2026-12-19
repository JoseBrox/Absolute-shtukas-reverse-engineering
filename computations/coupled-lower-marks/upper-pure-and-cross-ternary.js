const text=x=>console.log(JSON.stringify(x));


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
const flat=M=>M.flat().map(BigInt), unflat=M=>y.map(i=>y.map(j=>Number(M[8*i+j])));
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
const prim=x=>{const d=x.reduce(gcd,0n);return d?x.map(a=>a/d):x;};
function echelon(rows,n){const p=Array(n).fill(null),original=[];
 for(let a of rows){let r=a;for(let i=0;i<n;i++)if(r[i]){
   if(p[i]){const k=p[i];let aa=r[i],bb=k[i];const g=gcd(aa,bb);aa/=g;bb/=g;
    r=prim(r.map((t,j)=>t*bb-k[j]*aa));
   }else{p[i]=prim(r);original.push(a);break;}
 }}return {p,original};}
function kernel(rows,n){const {p}=echelon(rows,n);
 return p.flatMap((a,k)=>a?[]:[(()=>{let r=I(n).map(j=>+(j===k)).map(BigInt);
   for(let i=n-1;i>=0;i--)if(p[i]){const a=p[i],s=a.reduce((t,b,j)=>t+b*r[j],0n);
    r=r.map(x=>x*a[i]);r[i]=-s;r=prim(r);
   }return r;
 })()]);
}
const mark=l=>l>=8?[q(l&7)]:y.filter(i=>dot(l,i)).map(i=>v[i]);
const ann=l=>kernel(mark(l).map(x=>x.map(BigInt)),8).map(x=>x.map(Number));
const id=n=>I(n).map(i=>I(n).map(j=>+(i===j))), zeroMap=(d,s)=>I(s).map(_=>I(d).map(_=>0));
const aplus=(A,B,k=1)=>A.map((v,i)=>v.map((x,j)=>x+k*B[i][j]));
const ap=(A,x)=>{const u=Array(A[0].length).fill(0);for(let i=0;i<x.length;i++)if(x[i])A[i].forEach((a,j)=>{if(a)u[j]+=x[i]*a;});return u;};
const mx=(A,B)=>B.map(x=>ap(A,x));
const tensor=(x,y)=>x.flatMap(a=>y.map(b=>a*b));
const inner=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
const tp=(M,N)=>M.flatMap(a=>N.map(b=>tensor(a,b)));
const equal=(A,B)=>A.every((x,i)=>x.every((z,j)=>z===B[i][j]));
function get(s,or=false){const F=reps.get(s),n=or?64:8,Id=id(n),P=F.map((l,i)=>pi(l,F.filter((_,k)=>i!==k)));
 const pp=or?P.map(M=>{const C=aplus(v,M,-1);return aplus(Id,tp(C,C),-1);}):P;
 const phys=L=>F.reduce((s,x,i)=>s^((L>>i&1)?x:0),0);
 const A=I(16).map(L=>{
   const l=phys(L), B=mark(l);
   if(!or)return B;
   const C=l>=8?v.slice(1):y.filter(j=>!dot(l,j)).map(j=>v[j]);
   return B.flatMap(a=>B.concat(C).map(b=>tensor(a,b))).concat(C.flatMap(a=>B.map(b=>tensor(a,b))));
 });
 const D=I(16).map(L=>{
   const B=ann(phys(L));
   return or?B.flatMap(v=>B.map(w=>tensor(v,w))):B;
 });
 return {n,pp,A,D,s,or};
}
let maxZ=0,nUnits=0;
function primitive(A){
 let pivot=0, C=A.map(x=>x.slice());
 while(C.length&&C[0].length){
  let k=-1,l=-1;
  for(let j=0;j<C[0].length;j++){let i=C.findIndex(x=>Math.abs(x[j])===1);if(i>=0){k=i;l=j;break;}}
  if(k<0){if(C.some(u=>u.some(Boolean)))throw Error("nonunit remainder");break;}
  let x=C.splice(k,1)[0],p=x[l];nUnits++;pivot++;
  C=C.map(u=>{
   const t=p*u[l]; const row=u.flatMap((v,j)=>j===l?[]:[v-t*x[j]]);
   maxZ=Math.max(maxZ,...row.map(Math.abs));if(maxZ>1e6)throw Error('growth');
   return row;
  }).filter(r=>r.some(Boolean));
 }
 return pivot;
}


const W=[null,...I(15).map(i=>get(i+1))];
const fig=(s,L)=>reps.get(s).reduce((a,b,i)=>a^((L>>i&1)?b:0),0);
const comple=(s,L)=>{const a=fig(s,L);return a>=8?v.slice(1):y.filter(j=>!dot(j,a)).map(j=>v[j]);};
function orSlot(s,t){
 const S=W[s],T=W[t],J=id(64);
 const A=I(16).map(L=>S.A[L].flatMap(a=>v.map(b=>tensor(a,b))).concat(comple(s,L).flatMap(a=>T.A[L].map(b=>tensor(a,b)))));
 const D=I(16).map(L=>S.D[L].flatMap(a=>T.D[L].map(b=>tensor(a,b))));
 const pp=I(4).map(i=>aplus(J,tp(aplus(v,S.pp[i],-1),aplus(v,T.pp[i],-1)),-1));
 return {key:'t'+s+t,s,t,n:64,A,D,pp};
}
const groups=[[1,2,3],[4,5,6,7],I(8).map(i=>i+8)];
const orterms=groups.flatMap(g=>g.flatMap(s=>g.map(t=>[s,t])));
const nodes=[...W.slice(1),...orterms.map(([s,t])=>orSlot(s,t))];

const moves=[
 [[3,2,1],[5,4,2],[7,6,2]],
 [[3,1,0],[6,4,2],[7,5,2]],
 [],[]
];
for(let i=0;i<3;i++)for(const g of groups[2])if(g&(1<<i))moves[i].push([g,g^(1<<i),3]);
const bridge=moves.map(()=>new Map()),tr=moves.map(()=>new Map());let shearChecks=0;
for(let i=0;i<4;i++)for(const [a,b,j] of moves[i]){
 const repair=L=>L^((L&(1<<i))?(1<<j):0);
 const map=I(16).reduce((m,L)=>{m[fig(a,L)]=fig(b,repair(L));return m;},Array(16));
 if(new Set(map).size!==16||y.some(h=>map[h]>=8))throw Error("physical shear");
 const shift=map[8]^8,T=y.map(j=>{
    if(j===0)return q(shift);
    const k=y.find(k=>y.every(h=>dot(k,map[h])===dot(j,h)));
    return v[k].map(x=>dot(k,shift)?-x:x);
 });
 for(let L=1;L<16;L++)for(let x of W[a].A[L])for(let f of W[b].D[repair(L)]){
   shearChecks++;if(inner(f,ap(T,x)))throw Error("mark transport");
 }
 const N=mx(W[b].pp[i],mx(T,aplus(v,W[a].pp[i],-1)));
 bridge[i].set(a,[b,N]);tr[i].set(a,[b,T]);
}
const groupBase=groups.map(g=>{
 const n=8*g.length, off=(s)=>8*g.indexOf(s),emb=(s,x)=>I(n).map(j=>j>=off(s)&&j<off(s)+8?x[j-off(s)]:0),J=id(n);
 const E=I(4).map(i=>g.flatMap(s=>W[s].pp[i].map(u=>emb(s,u))));
 const Q=E.map(A=>A.map(x=>x.slice()));
 const B=I(16).map(L=>g.flatMap(s=>W[s].A[L].map(x=>emb(s,x)))),F=I(16).map(L=>g.flatMap(s=>W[s].D[L].map(x=>emb(s,x))));
 for(let i=0;i<4;i++)for(const [s,[t,N]] of bridge[i]){
  if(!g.includes(s))continue;
  for(let k=0;k<8;k++)for(let l=0;l<8;l++)Q[i][off(s)+k][off(t)+l]=N[k][l];
 }
 return {n,E,Q,B,F,J};
});

function wide(M,w=M[0].length){
 const A=M.map(r=>r.slice());let h=0;const piv=[];
 while(h<A.length&&h<w){
  let j=-1,i=-1;
  for(let t=0;t<w;t++)if(!piv.includes(t)){
   const k=A.findIndex((r,k)=>k>=h&&Math.abs(r[t])===1);
   if(k>=0){j=t;i=k;break;}
  }
  if(i<0){if(A.slice(h).some(r=>r.slice(0,w).some(Boolean)))throw Error('nonunit base residual');break;}
  [A[h],A[i]]=[A[i],A[h]];
  if(A[h][j]===-1)A[h]=A[h].map(x=>-x);
  for(let k=0;k<A.length;k++)if(k!==h&&A[k][j]){const c=A[k][j];A[k]=A[k].map((x,i)=>x-c*A[h][i]);}
  piv.push(j);h++;
 }
 return {B:A.slice(0,h),piv};
}
const tor=A=>A[0].map((_,i)=>A.map(x=>x[i]));
function wBasis(A) {
 const Qs=I(16).map(w=>I(4).reduce((M,i)=>mx(w&(1<<i)?A.Q[i]:aplus(A.J,A.Q[i],-1),M),A.J));
 const C=Qs.map(Z=>wide(Z).B),Z=C.flat();
 const inv=wide(tor(Z).map((w,j)=>w.concat(A.J[j])),A.n),V=[];
 inv.piv.forEach((v,i)=>V[v]=inv.B[i].slice(A.n));
 if(!equal(mx(Z,tor(V)),A.J))throw Error('word inverse');
 let off=0;const R=C.map(z=>{const s=V.slice(off,off+z.length);off+=z.length;return s;});
 return {C,R};
}

const L=groupBase[0],U=groupBase[1],cut=[1,2,3,8,9,10,11], words=I(16);
const [LW,UW,DW]=groupBase.map(wBasis);

const z3=[0n,0n],has=z=>!!(z[0]||z[1]),swap=x=>[x[1],x[0]],bl=x=>1n<<BigInt(x),hi=x=>x.toString(2).length-1, low=x=>hi(x&(-x));
const dp=x=>x[0]|x[1];
function plus3(a,b){
  const aa=~(a[0]|a[1]),bb=~(b[0]|b[1]);
  return [(a[0]&bb)|(b[0]&aa)|(a[1]&b[1]),(a[1]&bb)|(b[1]&aa)|(a[0]&b[0])];
}
const sh=(x,k)=>k?[x[0]<<BigInt(k),x[1]<<BigInt(k)]:x;
const append=(a,b,k)=>[a[0]|(b[0]<<BigInt(k)),a[1]|(b[1]<<BigInt(k))];
const unpack=(a,k,n)=>{const K=BigInt(k),f=bl(n)-1n;return[a[0]>>K&f,a[1]>>K&f];};
const b3=v=>{let a=0n,b=0n;for(let i=0;i<v.length;i++){const c=(v[i]%3+3)%3;if(c===1)a|=bl(i);else if(c===2)b|=bl(i);}return[a,b];};
const mod3=x=>(x%3+3)%3;
function pc(x){let c=0;while(x){x&=x-1n;c++;}return c;}
function trit(x,i){return(x[0]&i)?1:((x[1]&i)?2:0);}
function ip(a,b){return mod3(pc((a[0]&b[0])|(a[1]&b[1]))-pc((a[1]&b[0])|(a[0]&b[1])));}
function red(P,r){
 while(has(r)){const i=hi(dp(r)),p=P.get(i);if(!p){P.set(i,(r[0]&bl(i))?r:swap(r));return;}r=plus3(r,(r[0]&bl(i))?swap(p):p);}
}
function mat(A){const P=new Map;for(const x of A)red(P,x);return P;}
function nullspace(P,n){
 const R=[...P.keys()].sort((a,b)=>a-b),B=[];
 for(let j=0;j<n;j++)if(!P.has(j)){let x=[bl(j),0n];
  for(const k of R){const a=ip(P.get(k),x);if(a===1)x=[x[0],x[1]|bl(k)];if(a===2)x=[x[0]|bl(k),x[1]];}B.push(x);
 }
 return B;
}
function ten(a,b,nb){
 let u=0n,v=0n;
 for(let x=a[0];x;x&=x-1n){const k=BigInt(nb*low(x));u|=b[0]<<k;v|=b[1]<<k;}
 for(let x=a[1];x;x&=x-1n){const k=BigInt(nb*low(x));u|=b[1]<<k;v|=b[0]<<k;}
 return [u,v];
}
function factor(A,F){
 const C=F.C.flat(),R=F.R.flat(),word=F.C.flatMap((b,w)=>b.map(()=>w));
 const mark=cut.map(l=>A.B[l].map(a=>b3(R.map(f=>inner(f,a)))));
 const ann=cut.map(l=>A.F[l].map(a=>b3(C.map(f=>inner(f,a)))));
 return{word,mark,ann,n:word.length};
}
const dual=A=>({n:A.n,word:A.word.map(w=>15^w),mark:A.ann,ann:A.mark});
const [a,b,c]=groupBase.map((g,i)=>factor(g,[LW,UW,DW][i])),[aa,bb0,cc]=[a,b,c].map(dual);
const source=[['U pure',b,null],['U OR',b,b,'OR'],['L/U OR',a,b,'OR'],['old dual LU AND',aa,bb0,'AND'],['donor dual AND',cc,cc,'AND']];
const tgt=[a,a,'OR'];
function project(λ,B){
 let u=0n,v=0n;for(let j=0;j<B.length;j++){const c=ip(λ,B[j]);if(c===1)u|=bl(j);if(c===2)v|=bl(j);}return[u,v];
}
function getctx(A,B,typ){
 const word=B?A.word.flatMap(a=>B.word.map(b=>typ==='OR'?a|b:a&b)):A.word, idx=words.map(()=>[]),local=Array(word.length);
 for(let j=0;j<word.length;j++){local[j]=idx[word[j]].length;idx[word[j]].push(j);}
 const Gen=[],Grid=new Map();
 function raw(l,f){
  const k=[l,f].join(',');if(Gen[k])return Gen[k];if(!B)return Gen[k]=A[f][l];
  const a=A[f][l],b=B[f][l],res=[];
  if((typ==='OR')===(f==='mark')){
   for(const v of a)for(let j=0;j<B.n;j++)res.push(ten(v,[bl(j),0n],B.n));
   for(const v of b)for(let j=0;j<A.n;j++)res.push(sh(v,j*B.n));
  }else for(const v of a)for(const w of b)res.push(ten(v,w,B.n));
  return Gen[k]=res;
 }
 function projected(l,f,w){
  const k=[l,f,w].join(',');if(Grid.has(k))return Grid.get(k);
  const F=raw(l,f).map(r=>{let f=[0n,0n];for(let z=dp(r);z;z&=z-1n){const j=low(z);if(word[j]===w)f[trit(r,bl(j))-1]|=bl(local[j]);}return f;});
  const P=mat(F),out=[...P.values()];Grid.set(k,out);return out;
 }
 return {word,idx,local,raw,projected};
}
const T=getctx(...tgt);
const selected=source.filter(x=>x[0]==='U pure'||x[0]==='L/U OR');
const results=[];
for(const [sn,A,B,typ] of selected){
 const S=getctx(A,B,typ),docs=[];let total=0,width=0,rawW=0;
 for(const w of words)if(!(w&4)){
  const t=w|4,ns=S.idx[w].length,nt=T.idx[t].length;if(!ns||!nt)continue;
  const srcAnn=cut.map((_,j)=>S.projected(j,'ann',w)),tgtAnn=cut.map((_,j)=>T.projected(j,'ann',t));
  const guard=srcAnn.map(a=>!a.length),TB=nullspace(mat(tgtAnn.flatMap((r,j)=>guard[j]?r:[])),nt),out=TB.length,n=ns*out;
  rawW+=ns*nt;width+=n;
  const C=new Map();
  for(let j=0;j<cut.length;j++)if(C.size<n&&!guard[j]){
   const X=nullspace(mat(srcAnn[j]),ns),Y=[...mat(tgtAnn[j].map(r=>project(r,TB))).values()];
   if(X.length&&Y.length)for(const a of X)for(const b of Y)red(C,ten(b,a,ns));
  }
  for(let j=0;j<cut.length;j++)if(C.size<n&&!guard[j]){
   const rawY=nullspace(mat(T.projected(j,'mark',t)),nt),Y=[...mat(rawY.map(r=>project(r,TB))).values()];
   if(Y.length)for(const a of S.projected(j,'mark',w))for(const b of Y)red(C,ten(b,a,ns));
  }
  const remain=n-C.size;if(!remain)continue;
  let pm=0n,mp=Array(n);for(let j=0;j<n;j++)if(C.has(j))pm|=bl(j);else mp[j]=total++;
  docs.push({w,t,ns,nt,out,TB,C,n,remain,pm,mp,cache:new Map()});
 }
 text({sn,rawW,width,wordResidual:total,wordSizes:docs.map(v=>[v.w,v.ns,v.nt,v.remain])});
 const P=new Map,steps=[];
 function packed(ctx,j,f,mask,side){
  const ret=I(16).map(()=>new Map),offset=Array(16).fill(0),idx=Array(ctx.word.length);
  for(const d of docs){
   const w=side==='src'?d.w:d.t,g=d.w&mask;
   d[side]=offset[g];offset[g]+=side==='src'?d.ns:d.out;
   for(const i of ctx.idx[w])idx[i]=d;
  }
  for(const r of ctx.raw(j,f)){
   const Y=I(16).map(()=>[0n,0n]);
   for(let z=dp(r);z;z&=z-1n){const a=low(z),d=idx[a];if(d)Y[d.w][trit(r,bl(a))-1]|=bl(ctx.local[a]);}
   const group=I(16).map(()=>[0n,0n]);
   for(const d of docs)if(has(Y[d.w])){
    const z=side==='src'?Y[d.w]:project(Y[d.w],d.TB),k=d.w&mask;
    group[k]=append(group[k],z,d[side]);
   }
   for(let k=0;k<16;k++)if(has(group[k]))red(ret[k],group[k]);
  }
  return ret.map(a=>[...a.values()]);
 }
 function compress(d,a,b){
  if(!has(a)||!has(b))return z3;
  const key=a.map(String).join(',')+':'+b.map(String).join(',');if(d.cache.has(key))return d.cache.get(key);
  let r=ten(b,a,d.ns),x;
  while((x=dp(r)&d.pm)){
   const j=hi(x),p=d.C.get(j);r=plus3(r,(r[0]&bl(j))?swap(p):p);
  }
  const z=[0n,0n];
  for(let q=dp(r);q;q&=q-1n){const l=low(q);z[trit(r,bl(l))-1]|=bl(d.mp[l]);}
  d.cache.set(key,z);return z;
 }
 for(const j of [2,4,5,6]){
  if(P.size===total)break;
  const mask=11&~cut[j],src=packed(S,j,'mark',mask,'src'),tg=packed(T,j,'ann',mask,'tgt');
  let nrows=0;
  for(let k=0;k<16;k++){
   const Ds=docs.filter(d=>(d.w&mask)===k);if(!Ds.length)continue;
   const aa=src[k].map(a=>Ds.map(d=>unpack(a,d.src,d.ns))),bb=tg[k].map(b=>Ds.map(d=>unpack(b,d.tgt,d.out)));
   for(const a of aa)for(const b of bb){
    let r=z3;for(let i=0;i<Ds.length;i++){const q=compress(Ds[i],a[i],b[i]);r=[r[0]|q[0],r[1]|q[1]];}
    if(has(r)){red(P,r);nrows++;}
   }
  }
  const progress={sn,cut:cut[j],rows:nrows,rank:P.size,total};steps.push(progress);text(progress);
 }
 const done={sn,total,residual:total-P.size,steps};results.push(done);text(done);
}
text({completed:true,results});

