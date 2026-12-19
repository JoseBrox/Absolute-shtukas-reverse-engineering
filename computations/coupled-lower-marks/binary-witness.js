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


const W=[null,...I(7).map(i=>get(i+1))];
const fig=(s,L)=>reps.get(s).reduce((a,b,i)=>a^((L>>i&1)?b:0),0);
const comple=(s,L)=>{const a=fig(s,L);return a>=8?v.slice(1):y.filter(j=>!dot(j,a)).map(j=>v[j]);};
function orSlot(s,t){
 const S=W[s],T=W[t],J=id(64);
 const A=I(16).map(L=>S.A[L].flatMap(a=>v.map(b=>tensor(a,b))).concat(comple(s,L).flatMap(a=>T.A[L].map(b=>tensor(a,b)))));
 const D=I(16).map(L=>S.D[L].flatMap(a=>T.D[L].map(b=>tensor(a,b))));
 const pp=I(4).map(i=>aplus(J,tp(aplus(v,S.pp[i],-1),aplus(v,T.pp[i],-1)),-1));
 return {key:'t'+s+t,s,t,n:64,A,D,pp};
}
const groups=[[1,2,3],[4,5,6,7]];
const orterms=groups.flatMap(g=>g.flatMap(s=>g.map(t=>[s,t])));
const nodes=[...W.slice(1),...orterms.map(([s,t])=>orSlot(s,t))];

const moves=[
 [[3,2,1],[5,4,2],[7,6,2]],
 [[3,1,0],[6,4,2],[7,5,2]],
 [],[]
];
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

const L=groupBase[0],U=groupBase[1],cut=[1,2,3,8,9,10,11];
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
const lw=wBasis(L),uw=wBasis(U);
const opts=I(16).flatMap(w=>w&4?[]:lw.C[w|4].flatMap(v=>uw.R[w].map(u=>({w,u,v}))));
const rows=cut.flatMap(k=>U.B[k].flatMap(v=>L.F[k].map(a=>opts.map(({u,v:w})=>BigInt(inner(u,v)*inner(a,w))))));
const bits=I(4000).map(i=>1n<<BigInt(i)),bm=v=>v.reduce((z,x,j)=>(x&1n)?z|bits[j]:z,0n);
const hi=x=>x.toString(2).length-1,odd=x=>{let e=0;while(x){x&=x-1n;e^=1;}return e;};
const El=new Map;for(let r of rows.map(bm))while(r){const j=hi(r);if(!El.has(j)){El.set(j,r);break;}r^=El.get(j);}
const piv=[...El.keys()].sort((a,b)=>a-b),vec=[];
for(let j=0;j<opts.length;j++)if(!El.has(j)){
 let x=bits[j];for(const k of piv)if(odd(x&El.get(k)))x|=bits[k];vec.push(x);
}
const nz=M=>M.flatMap((v,i)=>v.flatMap((x,j)=>x?[[i,j,x]]:[]));
const pull=vec.map(z=>{
 let M=zeroMap(L.n,U.n);
 for(let i=0;i<opts.length;i++)if(z&bits[i]){const {u,v}=opts[i];M=aplus(M,u.map(x=>v.map(t=>t*x)));}
 M=M.map(v=>v.map(x=>x&1));
 const q2p=aplus(mx(L.Q[2],M),M,-1);
 if(q2p.some(v=>v.some(x=>x&1))||mx(M,U.Q[2]).some(v=>v.some(x=>x&1)))throw Error('shape');
 for(let i of [0,1,3])if(aplus(mx(L.Q[i],M),mx(M,U.Q[i]),-1).some(v=>v.some(x=>x&1)))throw Error('commutation');
 for(const k of cut)for(const v of U.B[k])for(const a of L.F[k])if(inner(a,ap(M,v))&1)throw Error('not actual mark');
 const rank=(V)=>{const F=new Map;for(let x of V.map(v=>bm(v.map(BigInt))))while(x){const j=hi(x);if(!F.has(j)){F.set(j,x);break;}x^=F.get(j);}return F.size;};
 const old=L.B[5].map(x=>ap(L.Q[2],x)),p=U.B[5].map(x=>ap(M,x));
 return {entries:nz(M),rank:rank(M),partnerImage:rank(p),oldRank:rank(old),extendedRank:rank(old.concat(p)),partnerVectors:p.map(z=>z.reduce((a,x,i)=>a|(x&1?1<<i:0),0))};
});
text({nv:opts.length,Qrank:echelon(rows,opts.length).original.length,F2rank:El.size,F2ker:vec.map(v=>v.toString(16)),pull});

