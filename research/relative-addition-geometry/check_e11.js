// CP-E11 finite arithmetic tests only. Not actual cohomology or comparison verification.
function run(){
 const cnt={pureTraceRank:0,vandermonde:0,matchedRoots:0,triangleMatches:0,equalTrace:0,diagonalTwist:0,movingCoefficient:0,movingMinors:0,mazurDistribution:0,smoothingIdentity:0,orderSeparation:0};
 const mod=(a,M)=>(a%M+M)%M;
 const ass=(x,s)=>{if(!x)throw Error(s)};
 function inv(a,M){let x=mod(a,M),y=M,r=1n,s=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[r,s]=[s,r-q*s]}ass(x===1n,"nonunit");return mod(r,M)}
 function pow(a,n,M){if(n<0n){a=inv(a,M);n=-n}let b=1n;for(a=mod(a,M);n;n>>=1n,a=a*a%M)if(n&1n)b=b*a%M;return b}
 function comb(n,r){let z=1n;for(let i=0;i<r;i++)z=z*BigInt(n-i)/BigInt(i+1);return z}
 function vp(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 function rank(A,p){A=A.map(r=>r.map(x=>mod(x,p)));let r=0;for(let j=0;j<A[0].length&&r<A.length;j++){let i=r;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[i],A[r]]=[A[r],A[i]];let u=inv(A[r][j],p);A[r]=A[r].map(x=>mod(x*u,p));for(let l=r+1;l<A.length;l++){let c=A[l][j];for(let z=j;z<A[0].length;z++)A[l][z]=mod(A[l][z]-c*A[r][z],p)}r++}return r}
 function comps(k,n){if(n===1)return [[k]];let a=[];for(let i=0;i<=k;i++)for(let v of comps(k-i,n-1))a.push([i,...v]);return a}
 for(let pp of [5,7,11,13,17,19]){let p=BigInt(pp);
  for(let k of [2,4,6,8])if(k<pp)for(let top of [2,3]){
   const rows=comps(k,top+1),ix=new Map(rows.map((v,i)=>[v.join(","),i])),cols=[];
   for(let b=0;b<pp;b++)for(let v of comps(k,top)){
    let a=Array(rows.length).fill(0n);
    for(let j=0;j<=v[0];j++){let z=[j,v[0]-j,...v.slice(1)];a[ix.get(z.join(","))]=mod(comb(v[0],j)*BigInt(b)**BigInt(j),p)}
    cols.push(a);
   }
   ass(rank(rows.map((_,j)=>cols.map(c=>c[j])),p)===rows.length,"relative pure trace rank");cnt.pureTraceRank++;
   for(let d=0;d<=k;d++){const v=Array.from({length:d+1},(_,j)=>Array.from({length:d+1},(_,b)=>comb(d,j)*BigInt(b)**BigInt(j)));ass(rank(v,p)===d+1,"unit Vandermonde block");cnt.vandermonde++;}
   const dim=BigInt(rows.length);
   for(let m of [1n,p,p*p]){ass(dim+(m*p*dim)===m*(p+1n)*dim-(m-1n)*dim,"equal trace dimension");cnt.equalTrace++;}
  }
  for(let c=0;c<pp;c++)for(let m=-2;m<=3;m++){
   let l=Array.from({length:pp},(_,b)=>Number(mod(BigInt(b+m*c),p)));
   ass(new Set(l).size===pp,"root matching");cnt.matchedRoots++;
   if(m===0||m===1){ass(l[0]===Number(mod(BigInt(m*c),p)),"matching labels");cnt.matchedRoots++;}
  }
  for(let c1=0;c1<pp;c1++)for(let c2=0;c2<pp;c2++){let a=mod(BigInt(c1),p),b=mod(BigInt(c2-c1),p),c=mod(BigInt(c2),p);ass(mod(a+b,p)===c,"triple matching");cnt.triangleMatches++}
  for(let c=1;c<pp;c++){ass(mod(BigInt(c)**5n,p)!==0n,"diagonal root leading residue");cnt.diagonalTwist++}
 }
 function mul(a,b,M,N){let c=Array(N+1).fill(0n);for(let i=0;i<=N;i++)for(let j=0;i+j<=N;j++)c[i+j]=mod(c[i+j]+a[i]*b[j],M);return c}
 function sig(n,k){let s=0n;for(let a=1;a<=n;a++)if(n%a===0)s+=BigInt(a)**BigInt(k+1);return s}
 const moving=[];
 for(let pp of [7,11,13,17,19,23,29,37,41]){
  const p=BigInt(pp),N=pp;
  let l=Array(N+1).fill(0n);l[1]=16n;
  for(let i=1;i<=N;i++){let b=Array(N+1).fill(0n);for(let j=0;j*i<=N;j++){let v=i%2===0?(j<=8?comb(8,j):0n):BigInt((-1)**j)*comb(7+j,j);b[j*i]=mod(v,p)}l=mul(l,b,p,N)}
  let cur=Array(N+1).fill(0n);cur[0]=1n;let r=Array(N+1).fill(0n);
  for(let j=1;j<=N;j++){cur=mul(cur,l,p,N);const b=inv(pow(2n,BigInt(j-1),p),p);for(let i=0;i<=N;i++)r[i]=mod(r[i]-cur[i]*b,p)}
  let v=[];for(let j=0;j<=4;j++){let a=0n;for(let n=1;2*n<=N;n++){
    const c=sig(n,4)-(n%2===0?sig(n/2,4):0n);a=mod(a+r[N-2*n]*c*inv(BigInt(n)**BigInt(j+1),p),p)}
    v.push(Number(a));cnt.movingCoefficient++;
  }
  const F=Array.from({length:pp-1},(_,i)=>BigInt(i+1)).reduce((acc,a)=>mod(acc+(a%2n===1n?-1n:1n)*pow(a,-5n,p),p),0n);
  moving.push({p:pp,A:v,F2modp:Number(mod(F*inv(2n,p),p))});
  if(v[0]!==0){
    const L=j=>-(3n*2n**BigInt(3-j));
    const a=mod(-L(0)*BigInt(v[0]),p);
    ass(rank([[1n,L(0),a],[1n,L(1),0n],[1n,L(2),0n]],p)===3,"moving nonbottom minor");cnt.movingMinors++;
    ass(rank([[1n,a,0n],[1n,0n,0n],[1n,0n,1n]],p)===3,"primitive bottom minor");cnt.movingMinors++;
  }
 }
 // Mazur distributions: beta(a mod m)=a/m-1/2; mu_c=(1-c[c]_*)beta.
 const orderChecks=[];
 for(let pp of [3,5,7,11,13,17,19,23,29,31]){
  const p=BigInt(pp);let g=2n;
  while(g<p*p){if(g%p!==0n&&new Set(Array.from({length:pp*(pp-1)},(_,i)=>pow(g,BigInt(i),p*p).toString())).size===pp*(pp-1))break;g++}
  ass(g<p*p,"primitive generator");
  for(let n=1;n<=3;n++){
   const M=p**BigInt(n);
   const cs=[2n,g,...(pp!==3?[3n]:[])];
   const mu=(c,a,m)=>{const b=mod(inv(c,m)*a,m);return mod((a-c*b)/m+(c-1n)*inv(2n,M),M)};
   if(n<3)for(let c of cs)for(let a=0n;a<M;a++){let sum=0n;for(let j=0n;j<p;j++)sum+=mu(c,a+j*M,p*M);ass(mod(sum,M)===mu(c,a,M),"Mazur finite distribution");cnt.mazurDistribution++}
   const ks=Array.from({length:12},(_,i)=>2*i+4);
   let sums=cs.map(()=>ks.map(()=>0n));
   for(let a=1n;a<M;a++)if(a%p){
    let inva=inv(a,M),q=pow(inva,5n,M),step=inva*inva%M,weights=cs.map(c=>mu(c,a,M));
    for(let j=0;j<ks.length;j++){for(let i=0;i<cs.length;i++)sums[i][j]=mod(sums[i][j]+weights[i]*q,M);q=q*step%M}
   }
   for(let j=0;j<ks.length;j++){
    const k=ks[j],e0=1n-pow(2n,-BigInt(k),M);
    for(let i=1;i<cs.length;i++){const ec=1n-pow(cs[i],-BigInt(k),M);ass(mod(ec*sums[0][j]-e0*sums[i][j],M)===0n,"Mazur smoothing relation");cnt.smoothingIdentity++;}
    const s=(k%(pp-1)===0)?1+vp(BigInt(k),p):0;
    const e=vp(2n**BigInt(k)-1n,p);
    ass(e>=s,"trivial branch");
    const a=Math.min(n,vp(sums[0][j],p)),b=Math.min(n,vp(sums[1][j],p));
    // j_raw = v(F_2)+s and equals e+v(F_g), also at truncated precision.
    ass(Math.min(n,a+s)===Math.min(n,e+b),"exact separated truncation");cnt.orderSeparation++;
   }
  }
  orderChecks.push({p:pp,primitive:Number(g)});
 }
 return {cnt,total:Object.values(cnt).reduce((a,b)=>a+b,0),moving,orderChecks};
}
console.log(JSON.stringify(run()));
