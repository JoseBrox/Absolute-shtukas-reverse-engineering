'use strict';
for(const gap of [1,2]){
const p=7,N=p**4,W=N+1;
const P=1132255201n,Q=P*P;
const q=Number(Q/BigInt(N)%BigInt(N));
function mod(a,m){return (a%m+m)%m;}
function inv(x,m){let a=1,b=0,y=m;while(y){const k=Math.floor(x/y);[x,y]=[y,x%y];[a,b]=[b,a-k*b];}if(x!==1)throw Error('inv');return mod(a,m);}
const iq=inv(q,N);
if(q!==625||iq!==2013)throw new Error('CRT multiplier');
const dest=new Int16Array(N);
for(let u=0;u<N;u++){
 let r=u*q%N;const a=r%p,b=Math.floor(r/p)%p,c=Math.floor(r/(p*p))%p,d=Math.floor(r/(p**3))%p;
 const y=(a+gap*b+gap*gap*c+gap**3*d)%p+p*((b+2*gap*c+3*gap*gap*d)%p)+p*p*((c+3*gap*d)%p)+p**3*d;
 dest[u]=y*iq%N;
}
if(new Set(dest).size!==N)throw new Error('translation is not a permutation');
const cs=[1,0,-1,0],tab=[];
for(let i=0;i<2;i++)for(let j=0;j<2;j++){
 const B=new Int16Array(W*W);
 for(let u=0;u<N;u++){
  const v=dest[u],incr=cs[(u+i)&3]*cs[(v+j)&3];
  const old=W*u,next=old+W;
  let hold=0;
  for(let k=1;k<=N;k++){if(k===v+1)hold=incr;B[next+k]=B[old+k]+hold;}
 }
 tab.push(B);
}
let best=0,where=null;
for(let a=0;a<N;a++)for(let b=0;b<N;b++){
 const z=a*W+b, sa=a*W+N,sb=N*W+b,zz=N*W+N;
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){
  const B=tab[2*i+j],U=tab[2*(i^1)+j],V=tab[2*i+(j^1)],T=tab[2*(i^1)+(j^1)];
  const ci=i===0?1:-1,cj=j===0?1:-1;
  const t=B[zz]-B[sa]-B[sb]+B[z]+ci*(U[sa]-U[z])+cj*(V[sb]-V[z])+ci*cj*T[z];
  if(Math.abs(t)>best){best=Math.abs(t);where=[a,b,i,j,t];}
 }
}
if(best!==(gap===1?38:32))throw new Error('certified phase maximum');
const [a,b,i,j,t]=where; let direct=0;
for(let u=0;u<N;u++)direct+=cs[(u+i+N*(u<a))&3]*cs[(dest[u]+j+N*(dest[u]<b))&3];
if(direct!==t)throw new Error('direct extremal check');
console.log(JSON.stringify({prime:p,N,q,gap,inverse:iq,best,where}));

}

const D=[1,-4,6,-4,1];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function raw(p,r,d,balanced){
 const m=(x,p)=>(x%p+p)%p;
 const lift=x=>balanced?m(x+(p-1)/2,p)-(p-1)/2:m(x,p);
 return lift(r)+p*lift(d);
}
const rows=[];
for(const p of [7,11,19,23]){
 const a=Math.ceil(p/4),b=Math.floor((p-1)/6)+1;
 const r=Array.from({length:5},(_,t)=>(raw(p,a*t,a,false)-a*raw(p,t,1,false))/p);
 const c=Array.from({length:5},(_,t)=>(raw(p,b*(t-1),b,true)-b*raw(p,t-1,1,true))/p);
 if(![...r,...c].every(Number.isInteger)||dot(D,r)!==-1||dot(D,c)!==(p===7?3:-1))throw new Error('row lattice carry witness');
 rows.push([p,dot(D,r),dot(D,c)]);
}
console.log(JSON.stringify({rowLatticeCarryWitnesses:rows}));
