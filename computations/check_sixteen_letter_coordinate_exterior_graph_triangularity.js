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



const tri=choose(y,3),J56=id(56),tor=A=>A[0].map((_,j)=>A.map(v=>v[j]));
const wedge=(a,b,c)=>tri.map(([i,j,k])=>a[i]*(b[j]*c[k]-b[k]*c[j])-a[j]*(b[i]*c[k]-b[k]*c[i])+a[k]*(b[i]*c[j]-b[j]*c[i]));
const act=(F,L)=>F.reduce((s,j,i)=>s^(L&(1<<i)?j:0),0);
function rawQuota(l){
 if(l<8){
  return [tri.flatMap((C,i)=>C.filter(j=>dot(l,j)).length>=2?[J56[i]]:[]),tri.flatMap((C,i)=>C.filter(j=>dot(l,j)).length<2?[J56[i]]:[])];
 }
 const z=q(l&7),D=y.slice(1).map(j=>v[j].map((x,i)=>i===0?dot(l&7,j):x));
 return [choose(y.slice(1),2).map(([i,j])=>wedge(z,v[i],v[j])),choose(D,3).map(([a,b,c])=>wedge(a,b,c))];
}
const rank3=(A,n)=>{
 const v=Array(n);let r=0;
 for(const z of A){
  const u=z.map(x=>(x+300)%3);
  for(let i=0;i<n;i++)if(u[i]){
   if(!v[i]){v[i]=u.map(x=>x*u[i]%3);r++;break;}
   const q=u[i];for(let j=i;j<n;j++)u[j]=(6+u[j]-q*v[i][j])%3;
  }
 }
 return r;
};
const Q=I(16).map(l=>l?rawQuota(l):null);
let K=0,maxDef=0,countNeg=new Map();
for(const m of I(15).map(i=>i+1))for(const i of [0,1]){
 const A=get(m),F=reps.get(m),head=1<<i,star=I(15).map(i=>i+1).filter(l=>!(l&head)),omit=choose(star,3).filter(C=>C.reduce((a,b)=>a^b,0)!==0);
 if(omit.length!==28)throw Error('wrong star census');
 const P=A.pp[i],C=aplus(v,P,-1),th=F[i]<8?2:1,neg=zeroMap(56,56);
 for(const w of I(8))if(pop(w)<th){
  const e=tri.map(t=>wedge(...t.map((a,j)=>((w>>j)&1)?P[a]:C[a])));
  for(let j=0;j<56;j++)for(let k=0;k<56;k++)neg[j][k]+=e[j][k];
 }
 if(!equal(mx(neg,neg),neg))throw Error('native negative projector');
 for(const d of [0,1]){
  const T=d?tor(aplus(J56,neg,-1)):neg,nn=T.reduce((a,x,i)=>a+x[i],0),small=star.map(l=>Q[act(F,l)][d].map(v=>ap(T,v)));
  countNeg.set(nn,(countNeg.get(nn)??0)+1);
  if(rank3(T,56)!==nn)throw Error('negative rank not primitive');
  for(const S of omit){
   const rows=star.flatMap((l,j)=>S.includes(l)?[]:small[j]);
   const d=nn-rank3(rows,56);maxDef=Math.max(d,maxDef);
   K++;if(d)throw Error('four-star exact fails '+[m,i,S,d]);
  }
 }
}
text({K,maxDef,countNeg:[...countNeg]});

