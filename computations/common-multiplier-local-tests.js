// Independent AP‑005.3b finite filter and motion controls, standard Node.
const assert=(ok,...m)=>{if(!ok)throw new Error(m.join(" "));};
const det=(M)=>M.length===0?1:M[0].reduce((z,x,j)=>z+(-1)**j*x*det(M.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);
const comb=(n,k,j=0)=>k===0?[[]]:Array.from({length:Math.max(n-k-j+1,0)},(_,x)=>x+j).flatMap(i=>comb(n,k-1,i+1).map(a=>[i,...a]));
const mod=(a,p)=>(a%p+p)%p;
const val=(x,p)=>{if(!x)return Infinity;let n=0;while(x%p===0){x/=p;++n;}return n;};
let seed=402983497;
const rng=(m)=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%m;};
const range=n=>[...Array(n).keys()];
const digit=(a,p,k)=>range(k).map(j=>Math.floor(a/p**j)%p);
const rank=(A,p)=>{if(!A.length)return 0;for(let k=Math.min(A.length,A[0].length);k>=1;k--)for(const rows of comb(A.length,k))for(const cols of comb(A[0].length,k))if(mod(det(rows.map(i=>cols.map(j=>A[i][j]))),p))return k;return 0;};
let pluckerCases=0,basisCases=0,motionCases=0;
for(const p of [2,3,5])for(let t=0;t<45;t++){
 const n=2+rng(4),k=1+rng(Math.min(3,n)),A=range(n).map(i=>range(n).map(j=>+(i===j)));
 for(let j=0;j<12;j++){const h=rng(n),i=rng(n),c=rng(5)-2;if(i!==h)A[i]=A[i].map((x,u)=>x+c*A[h][u]);}
 const U=A.map(r=>r.slice(0,k)),b=t%2&&n===4?[2,1,1,0]:range(n).map(()=>rng(3));
 const worst=Math.max(...comb(n,k).map(I=>I.reduce((x,i)=>x+b[i],0)-val(det(I.map(i=>U[i])),p)));
 const B=Math.max(...b),image=new Set;
 for(let a=0;a<p**(B*k);a++){
  const v=digit(a,p**B,k);
  image.add(U.map((u,j)=>mod(u.reduce((x,z,i)=>x+z*v[i],0),p**b[j])).join(","));
 }
 assert(image.size===p**worst,"wrong saturated index",p,n,k,b,worst,image.size);++pluckerCases;
}
for(const p of [2,3,5])for(let t=0;t<40;t++){
 const n=3+rng(5),k=1+rng(3),A=range(n).map(()=>range(k).map(()=>rng(p))),w=range(n).map(()=>rng(7));
 if(rank(A,p)!==k)continue;
 const min=Math.min(...comb(n,k).filter(I=>rank(I.map(i=>A[i]),p)===k).map(I=>I.reduce((x,i)=>x+w[i],0)));
 const cost=range(Math.max(...w)).reduce((x,u)=>x+k-rank(A.filter((_,i)=>w[i]<=u),p),0);
 assert(min===cost,"bad rank-flag cost",p,n,k,w,min,cost);++basisCases;
}
const isPrime=n=>n>1&&range(Math.floor(Math.sqrt(n))-1).every(x=>n%(x+2));
for(let N=2;N<=220;N++)for(const p of range(N+2).filter(isPrime)){
 const xs=[0,1,N,N+1],E=comb(4,2).map(([i,j])=>[i,j,xs[i]-xs[j]]),bad=E.filter(([i,j,d])=>d%p===0);
 if(!bad.length)continue;
 let y=[0,0,0,0],lambda=0;
 if(N%p===0) y[2]=p**val(N,p);
 else if(p===2){lambda=1;for(const [i,j,d] of bad)y[i]=d*val(d,p)/2;}
 else {assert(bad.length===1);y[range(4).find(i=>i!==bad[0][0]&&i!==bad[0][1])]=1;}
 for(const [i,j,d] of E){
  const e=val(d,p);
  if(e)assert(mod(y[i]-y[j]-lambda*d*e/p,p**e)===0,"nonmotion",N,p,y,lambda,i,j);
 }
 assert(val(y[3]-y[2]-y[1]+y[0],p)===val(N,p),"bad quotient image",N,p,y);++motionCases;
}
console.log(JSON.stringify({pluckerCases,basisCases,motionCases}));