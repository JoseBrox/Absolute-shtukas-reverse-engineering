// AP006.2 ordinary scalar graph: exact point-set comparisons in finite prime-power rings.
// Node without dependencies. Counts are for rank one; direct sums give the rank-r theorem.
const assert=(x,s)=>{if(!x)throw Error(s)};
const mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const val=(a,p)=>{if(a===0)return Infinity;let n=0;while(a%p===0){a/=p;n++}return n};
function equal(A,B){
 if(A.size!==B.size)return false;
 for(const x of A)if(!B.has(x))return false;
 return true
}
function ideal(p,t,e){
 const Q=p**t,k=p**e,z=new Set();
 for(let i=0;i<Q;i+=k)z.add(i);
 return z
}
function compare(p,N,a,b){
 assert(gcd(a,b)===1&&b!==0,"coprime scalar pair");
 const P=p**N,M=P*P;
 const lifts1=[],lifts2=[],liftsG=[];
 // Enumerate the actual primitive graph in R_{2N}^2, not its separate low-depth images.
 for(let q=0;q<M;q++){
  const x=mod(b*q,M),y=mod(a*q,M);
  if(x%P===0)lifts1.push(x/P);
  if(y%P===0)lifts2.push(y/P);
  if(x%P===0&&y%P===0)liftsG.push([x/P,y/P]);
 }
 for(let t=1;t<=N;t++){
  const Q=p**t,pair=(x,y)=>(x%Q)*Q+(y%Q);
  const projected=s=>new Set(s.map(x=>x%Q));
  const graphAtT=new Set(Array.from({length:Q},(_,q)=>pair(mod(b*q,Q),mod(a*q,Q))));
  assert(equal(new Set(liftsG.map(([x,y])=>pair(x,y))),graphAtT),"identity output");
  const lossB=Math.min(t,Math.max(0,val(b,p)-N));
  const lossA=a===0?t:Math.min(t,Math.max(0,val(a,p)-N));
  assert(equal(projected(lifts1),ideal(p,t,lossB)),"first projection output");
  assert(equal(projected(lifts2),ideal(p,t,lossA)),"second projection output");
  // Raw finite axis contacts computed by testing the physical graph coordinates.
  const source=p**(N+t), horizontal=new Set(),vertical=new Set(),hRaw=new Set(),vRaw=new Set();
  for(let q=0;q<source;q++){
   const x=mod(b*q,source),y=mod(a*q,source);
   if(y===0)horizontal.add(x%Q);
   if(x===0)vertical.add(y%Q);
  }
  for(let q=0;q<Q;q++){
   const x=mod(b*q,Q),y=mod(a*q,Q);
   if(y===0)hRaw.add(x);
   if(x===0)vRaw.add(y);
  }
  assert(equal(horizontal,ideal(p,t,t-lossA)),"surviving horizontal contact");
  assert(equal(vertical,ideal(p,t,t-lossB)),"surviving vertical contact");
  assert(hRaw.size===p**Math.min(t,val(a,p))&&vRaw.size===p**Math.min(t,val(b,p)),"raw depth-t contact");
 }
}
let coprimeCases=0,extraCases=0;
for(const p of [2,3,5])for(let N=1;N<=3;N++){
 const pairs=[[0,1],[1,-1],[p+1,p+2],[-p,p+1]];
 for(let u=0;u<=2*N+1;u++){
  pairs.push([1,p**u]);pairs.push([-(p**u),1]);
 }
 for(const [a,b] of pairs){compare(p,N,a,b);coprimeCases+=N}
 for(let u=0;u<=2*N+1;u++){
  const c=p**u, P=p**N,M=P*P, lifts=[];
  const a=1,b=p+1;
  // Directly solve c(-a,b)x=0 mod p^{2N}, x=p^N*y; every discarded y is then existential.
  for(let x=0;x<P;x++)for(let y=0;y<P;y++)
   if(mod(c*(-a*x+b*y)*P,M)===0)lifts.push([x,y]);
  for(let t=1;t<=N;t++){
   const Q=p**t,read=new Set(lifts.map(([x,y])=>(x%Q)*Q+(y%Q)));
   assert(read.size===p**(t+Math.min(t,Math.max(0,u-(N-t)))),"nonprimitive wire excess");
   extraCases++;
  }
 }
}
const escaping=[11,13,17,19,23,29,31];
for(const p of escaping)compare(p,1,p,1);
console.log({coprimeCases,extraCases,escaping,conclusion:"actual finite output/contact sets match all exact formulae"});
