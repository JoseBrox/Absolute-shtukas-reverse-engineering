// CP-H15 exact diagnostics. Run node computations/CP-H15/check.js.
// Modular Pell seeds, determinant support, derived Tor multiplicities, orbit clearing, content.
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const choose=(n,j)=>{if(j<0||j>n)return 0n;j=Math.min(j,n-j);let a=1n;for(let i=1;i<=j;i++)a=a*BigInt(n-j+i)/BigInt(i);return a};
 const vp=(x,p)=>{x=abs(x);p=BigInt(p);ok(x!==0n,"zero valuation");let v=0;while(x%p===0n){x/=p;v++}return v};
 const primes=x=>{let out=[];for(let p=2n;p*p<=x;p++){if(x%p===0n){out.push(p);while(x%p===0n)x/=p}}if(x>1n)out.push(x);return out};
 const isPrime=x=>x>=2n&&primes(x).length===1&&primes(x)[0]===x;
 function pellPow(n,mod){let x=1n,y=0n,a=3n,b=2n;while(n>0n){if(n&1n)[x,y]=[(x*a+2n*y*b)%mod,(x*b+y*a)%mod];[a,b]=[(a*a+2n*b*b)%mod,2n*a*b%mod];n>>=1n;}return[x,y]}
 const ords=[[3,2],[5,3],[7,3],[13,7],[31,15],[53,27],[743,371],[1487,743],[77323,38662],[773231,386615],[1546463,773231]];
 let ordChecks=0,primeChecks=0;
 for(const [p0,o0] of ords){const p=BigInt(p0),o=BigInt(o0);ok(isPrime(p),"seed prime");primeChecks++;let [x,y]=pellPow(2n*o,p);ok(x===1n&&y===0n,"order upper");ordChecks++;for(const q of primes(o)){[x,y]=pellPow(2n*o/q,p);ok(x!==1n||y!==0n,"order exact");ordChecks++}}
 const n0=27n*5n*7n*13n*53n*743n*1487n*77323n*773231n;
 ok(n0===43009932947869241773965n,"seed n0");
 const pp=primes(n0);ok(pp.length===9,"seed support rank");
 for(const p of pp){const o=ords.find(([q])=>BigInt(q)===p);ok(o&&2n*n0%BigInt(o[1])===0n,"closed order")}
 let seedSquares=0;
 for(const [p0,m0] of [[13,7],[31,15],[1546463,773231]]){let p=BigInt(p0),m=BigInt(m0);ok(n0%m===0n&&m%p!==0n,"seed rank divides");let [x,y]=pellPow(m,p*p);ok(y===0n,"extra square");seedSquares++; }
 const Zseed=13n*31n*1546463n;ok(Zseed===623224589n,"extra seed constant");
 // Reference stable field: exact Sylvester resultant/discriminant.
 function det(B){let a=B.map(v=>v.slice()),D=1n,s=1n,n=a.length;for(let k=0;k<n-1;k++){let j=k;while(j<n&&!a[j][k])j++;if(j===n)return 0n;if(j!==k){[a[j],a[k]]=[a[k],a[j]];s=-s}let p=a[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let v=a[i][j]*p-a[i][k]*a[k][j];ok(v%D===0n,"Bareiss");a[i][j]=v/D}D=p;}return s*a[n-1][n-1]}
 function res(a,b){let n=a.length-1,m=b.length-1,N=n+m,B=Array.from({length:N},()=>Array(N).fill(0n));for(let i=0;i<m;i++)for(let j=0;j<=n;j++)B[i][i+j]=a[j];for(let i=0;i<n;i++)for(let j=0;j<=m;j++)B[m+i][i+j]=b[j];return det(B)}
 const P=[1n,-28n,-144n,0n,-1728n],C=[108n,-2268n,-7776n,0n],D=res(P,P.slice(0,-1).map((a,i)=>a*BigInt(4-i))),RC=res(P,C);
 ok(D===-(2n**20n)*3n**17n&&RC===-(2n**20n)*3n**29n,"reference discriminant/resultant");
 ok(864n*32n*1000n<Zseed,"strict charge bound");
 // Bigraded multiplicities for the coherent ideals' FULL derived tensor.
 const key=(a,b)=>a+","+b;
 const add=(M,a,b,v)=>M.set(key(a,b),(M.get(key(a,b))||0n)+v);
 const eq=(M,N)=>[...new Set([...M.keys(),...N.keys()])].every(k=>(M.get(k)||0n)===(N.get(k)||0n));
 let T=new Map(),tensorCounts=0,gradeCounts=0,orbitCases=0,strictCases=0,extraCases=0,examples=[];
 for(let i=1;i<=24;i++){
  let L=new Map(),R=new Map();
  for(let l=0;l<i;l++)add(L,0,l,1n);
  for(const [k,v] of T){let [a,b]=k.split(",").map(Number);add(L,a,b,v);add(L,a+1,b,v)}
  // Direct derived convolution of specialized free W or length-j torsion.
  for(let t=1;t<=i;t++)for(let q=0;q<t;q++)add(R,q,i-t+q,choose(i,t)*choose(t-1,q));
  ok(eq(L,R),"direct derived specialization");tensorCounts++;
  for(let m=2;m<=9;m++)for(let j=1;j<m;j++){
   let l0=new Map(),r0=new Map();
   for(const [k,v] of L){let [a,b]=k.split(",").map(Number);if((m-b*j%m)%m<j)add(l0,a,0,v)}
   for(const [k,v] of R){let [a,b]=k.split(",").map(Number);if((m-b*j%m)%m<j)add(r0,a,0,v)}
   ok(eq(l0,r0),"coarse graded counts");gradeCounts++;
  }
  let next=new Map();for(let l=1;l<=i;l++)add(next,0,l,1n);
  for(const [k,v] of T){let [a,b]=k.split(",").map(Number);add(next,a,b,v);add(next,a,b+1,v);add(next,a+1,b+1,v)}
  T=next;
 }
 for(let k=1;k<=64;k++)for(let p of [2,3,5,7,11,13])for(let e=1;e<=3;e++){
  let bmax=0,ordinary=0,derived=0,strict=0;
  for(let i=0;i<=k;i++){
   let b=e*vp(choose(k,i),p),vertex=0,edge=0;
   for(let l=0;l<=i;l++){
    vertex=Math.max(vertex,vp(choose(i,l),p));if(l<i)edge=Math.max(edge,vp(choose(i,l)*BigInt(i-l),p));
   }
   ok((edge>0||vertex>0)===(i>=p),"edge orbit obstruction");orbitCases++;
   bmax=Math.max(bmax,b);ordinary=Math.max(ordinary,b+Number(vertex>0));derived=Math.max(derived,b+Number(i>=p));strict=Math.max(strict,b+e*Math.max(vertex,edge));
  }
  ok(ordinary<=derived&&derived<=bmax+1&&derived<=strict,"clearing order");strictCases++;
  if(derived>ordinary)extraCases++;
  if(p===2&&e===1&&[3,5,6,7,8].includes(k))examples.push({p,k,free:bmax,ordinary,derived,strict});
 }
 // Fixed-point local content: evaluated block symmetric monomials.
 let contentCases=0;
 function ceil(a,b){return Math.floor((a+b-1)/b)}
 for(let p of [2,3,5,7])for(let m=2;m<=8;m++)for(let j=1;j<m;j++)for(let e=1;e<=2;e++)for(let z=-4;z<=4;z++)for(const ks of [[1,1],[1,2,3],[1,4,6],[2,2,2],[3,5]]){
  const k=ks.reduce((a,b)=>a+b,0),c=i=>ceil(i*j,m),vmin=n=>Math.min(...Array.from({length:n+1},(_,i)=>e*vp(choose(n,i),p)+i*z-c(i)));
  const source=ks.reduce((a,n)=>a+vmin(n),0),target=vmin(k);
  ok(source===ks.reduce((a,n)=>a+Math.min(0,n*z-c(n)),0),"source pure content");
  ok(target===Math.min(0,k*z-c(k)),"target pure content");
  ok(target-source===(z>=1?0:ks.reduce((a,n)=>a+c(n),0)-c(k)),"content gap");contentCases++;
 }
 return {seedN:n0.toString(),primeChecks,ordChecks,seedSquares,extraSeed:Zseed.toString(),referenceDiscriminant:D.toString(),referenceResultant:RC.toString(),tensorCounts,gradeCounts,orbitCases,strictCases,extraCases,examples,contentCases};
}
console.log(JSON.stringify(verify(),null,2));
