// E09 exact finite algebra checks. No actual Galois/syntomic/Iwasawa cohomology computed.
function run() {
 const counts={lineIncidence:0,heckeSeries:0,traceRank:0,movingKernel:0,rootCounting:0,metricBranches:0};
 const assert=(x,s)=>{if(!x)throw Error(s)};
 const mod=(a,M)=>(a%M+M)%M;
 function inv(a,M){let x=mod(a,M),y=M,r=1n,s=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[r,s]=[s,r-q*s]}assert(x===1n,"nonunit");return mod(r,M)}
 function pow(a,n,M){a=mod(a,M);let r=1n;while(n){if(n%2n)r=mod(r*a,M);a=mod(a*a,M);n>>=1n;}return r}
 function comb(n,r){let z=1n;for(let i=0;i<r;i++){z=z*BigInt(n-i)/BigInt(i+1)}return z}
 function sig(n,k){let s=0n;for(let a=1;a<=n;a++)if(n%a===0)s+=BigInt(a)**BigInt(k+1);return s}
 for(let p0 of [3,5,7,11,13,17,19,23]){
  const p=BigInt(p0);
  const lines=Array.from({length:p0},(_,j)=>[1n,BigInt(j)]).concat([[0n,1n]]);
  for(let a=0n;a<p;a++)for(let b=0n;b<p;b++){let c=lines.filter(([x,y])=>mod(x*b-y*a,p)===0n).length;assert(c===(a===0n&&b===0n?p0+1:1),"line incidence");counts.lineIncidence++}
  for(let k=2;k<Math.min(p0,12);k+=2){
    let A=Array.from({length:k+1},(_,j)=>lines.map(([x,y])=>mod(comb(k,j)*x**BigInt(k-j)*y**BigInt(j),p)));
    let r=0;for(let col=0;col<lines.length&&r<=k;col++){let i=r;while(i<=k&&!A[i][col])i++;if(i>k)continue;[A[i],A[r]]=[A[r],A[i]];let u=inv(A[r][col],p);A[r]=A[r].map(x=>mod(x*u,p));for(let l=r+1;l<=k;l++){let c=A[l][col];A[l]=A[l].map((x,j)=>mod(x-c*A[r][j],p))}r++}
    assert(r===k+1,"symmetric trace rank");counts.traceRank++;
  }
  for(let k of [4,6,8])for(let n=1;n<=60;n++){
   const correction=n%p0===0?p**BigInt(k+1)*sig(n/p0,k):0n;
   assert(sig(p0*n,k)+correction===(1n+p**BigInt(k+1))*sig(n,k),"divisor recurrence");counts.heckeSeries++;
  }
  const C=[[1n,0n],[0n,1n],[1n,1n]];
  assert(new Set(C.map(([x,y])=>x.toString()+","+y.toString())).size===3,"three cusp directions");counts.metricBranches++;
 }
 // exact coefficients of r(t) = -2 lambda(t)/(2-lambda(t)), mod each prime
 function mul(a,b,M,N){let c=Array(N+1).fill(0n);for(let i=0;i<=N;i++)for(let j=0;j+i<=N;j++)c[i+j]=mod(c[i+j]+a[i]*b[j],M);return c}
 for(let p0 of [7,11,13,17,19,23,29,37,41]){
  const p=BigInt(p0),N=p0;
  let l=Array(N+1).fill(0n);l[1]=16n;
  for(let i=1;i<=N;i++){let b=Array(N+1).fill(0n);for(let j=0;j*i<=N;j++){let v=i%2===0?(j<=8?comb(8,j):0n):BigInt((-1)**j)*comb(7+j,j);b[j*i]=mod(v,p)}l=mul(l,b,p,N)}
  let cur=Array(N+1).fill(0n);cur[0]=1n;let r=Array(N+1).fill(0n);
  for(let j=1;j<=N;j++){cur=mul(cur,l,p,N);const b=inv(pow(2n,BigInt(j-1),p),p);for(let i=0;i<=N;i++)r[i]=mod(r[i]-cur[i]*b,p)}
  for(let i=0;i<=N;i+=2){assert(r[i]===0n,"odd relation");counts.movingKernel++}
  let v=[];for(let j=0;j<=3;j++){let a=0n;for(let n=1;2*n<=N;n++){
    const c=sig(n,4)-(n%2===0?sig(n/2,4):0n);a=mod(a+r[N-2*n]*c*inv(BigInt(n)**BigInt(j+1),p),p)}
    v.push(Number(a));
  }
  if(p0===11)assert(v.join(",")==="9,4,7,1","p11 moving relation certificate");
  counts.movingKernel++;
 }
 // exact near-root counting after discarding closest point for each progression.
 for(let p0 of [3,5,7,11])for(let n=1;n<=40;n++)for(let offset=0;offset<=3;offset++){
   const p=BigInt(p0),M=p**6n;
   const pts=Array.from({length:n},(_,i)=>(pow(1n+p,BigInt((p0-1)*(i+offset)+2),M*p)-1n)/p%M);
   for(let root of [0n,1n,3n,pts[Math.floor(n/2)]]){
    const val=x=>{let z=mod(x-root,M),s=0;while(s<6&&z%p===0n){z/=p;s++}return s};
    let vs=pts.map(val),idx=vs.indexOf(Math.max(...vs));vs.splice(idx,1);
    for(let s=1;s<=6;s++){assert(vs.filter(v=>v>=s).length<=Math.floor((n-1)/p0**s),"near root bound");counts.rootCounting++}
   }
 }
 return counts;
}
console.log(JSON.stringify(run()));
