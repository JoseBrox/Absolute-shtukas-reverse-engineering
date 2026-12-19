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
const Nmax=20000,bb=I(Nmax).map(i=>1n<<BigInt(i)),hi=x=>x.toString(2).length-1, low=x=>hi(x&(-x));
function fbits(v){let z=0n;for(let i=0;i<v.length;i++)if(v[i]&1)z|=bb[i];return z;}
function put(P,a){while(a){const j=hi(a);if(!P.has(j)){P.set(j,a);return;}a^=P.get(j);}}
function bas2(A){const P=new Map;for(const a of A)put(P,a);return [...P.values()];}
function factor(A,F){
 const C=F.C.flat(),R=F.R.flat(),word=F.C.flatMap((b,w)=>b.map(()=>w));
 const mark=cut.map(l=>A.B[l].map(a=>fbits(R.map(f=>inner(f,a)))));
 const ann=cut.map(l=>A.F[l].map(a=>fbits(C.map(f=>inner(f,a)))));
 return{word,mark,ann,n:word.length};
}
const dual=A=>({n:A.n,word:A.word.map(w=>15^w),mark:A.ann,ann:A.mark});
const [a,b,c]=groupBase.map((g,i)=>factor(g,[LW,UW,DW][i])),[aa,bb0,cc]=[a,b,c].map(dual);
const source=[['LL OR',a,a,'OR'],['U pure',b],['U OR',b,b,'OR'],['L/U OR',a,b,'OR'],['old dual L pure',aa],['old dual U pure',bb0],
['old dual LL AND',aa,aa,'AND'],['old dual UU AND',bb0,bb0,'AND'],['old dual LU AND',aa,bb0,'AND'],
['donor pure',c],['donor OR',c,c,'OR'],['donor dual pure',cc],['donor dual AND',cc,cc,'AND']];
function rawgen(A,B,typ,l) {
 if(!B)return A.mark[l];
 if(typ==='OR'){
  const R=[];
  for(const a of A.mark[l])for(let q=0;q<B.n;q++){
   let x=0n;for(let z=a;z;z&=z-1n)x|=bb[low(z)*B.n+q];R.push(x);
  }
  for(const b of B.mark[l])for(let p=0;p<A.n;p++)R.push(b<<BigInt(p*B.n));
  return R;
 }
 return A.mark[l].flatMap(a=>B.mark[l].map(b=>{let x=0n;for(let z=a;z;z&=z-1n)x|=b<<BigInt(low(z)*B.n);return x;}));
}
const tgt=a,tgtwords=words.map(w=>tgt.word.flatMap((t,j)=>t===(w|4)&&!(w&4)?[j]:[]));
const output=[];
for(const [name,A,B,typ] of source.slice(0,1)){
 const word=B?A.word.flatMap(a=>B.word.map(b=>typ==='OR'?a|b:a&b)):A.word;
 const ch=words.map(w=>({si:word.flatMap((t,i)=>t===w?[i]:[]),ti:tgtwords[w]}));
 let vars=0;
 for(let w=0;w<16;w++){ch[w].off=vars;vars+=ch[w].si.length*ch[w].ti.length;}
 const Q=new Map;let checks=0;
 for(let l=0;l<cut.length;l++)if(Q.size<vars){
  const groups=words.filter(w=>ch[w].ti.length&&ch[w].si.length);
  const ag=rawgen(A,B,typ,l);
  const lmask=11&~cut[l];
  const offA=Array(16).fill(0),offB=Array(16).fill(0);
  for(const w of groups){
   const z=w&lmask,S=ch[w];S.as=offA[z];S.bs=offB[z];offA[z]+=S.si.length;offB[z]+=S.ti.length;
  }
  for(let k=0;k<16;k++){
   const ws=groups.filter(w=>(w&lmask)===k);if(!ws.length)continue;
   const arows=ag.map(x=>{
    let z=0n;for(const w of ws){const S=ch[w];for(let j=0;j<S.si.length;j++)if(x&bb[S.si[j]])z|=bb[S.as+j];}return z;
   });
   const brows=tgt.ann[l].map(x=>{
    let z=0n;for(const w of ws){const S=ch[w];for(let j=0;j<S.ti.length;j++)if(x&bb[S.ti[j]])z|=bb[S.bs+j];}return z;
   });
   for(const a of bas2(arows))for(const b of bas2(brows)){
    let row=0n;
    for(const w of ws){
     const S=ch[w],u=a>>BigInt(S.as)&(bb[S.si.length]-1n),v=b>>BigInt(S.bs)&(bb[S.ti.length]-1n);
     for(let q=v;q;q&=q-1n)row|=u<<BigInt(S.off+low(q)*S.si.length);
    }
    if(row){checks++;put(Q,row);}
   }
  }
 }
 const item={name,vars,checks,rank:Q.size,nullity:vars-Q.size};output.push(item);text(item);
}
text({end:true,output});

