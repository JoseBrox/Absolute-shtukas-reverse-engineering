function run() {
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let c=a%b;a=b;b=c}return a};
 const pow=(a,b)=>a**BigInt(b);
 const counts={cases:0,nonsplitCases:0,stageIndex:0,primitiveKernels:0,determinantProjection:0,exactVolumeIdentity:0,weightedTraceBounds:0,matchingSupport:0,amplification:0,entropySlack:0};
 function det(M){let n=M.length;if(n===0)return 1n;let a=M.map(x=>x.slice()),prev=1n,sgn=1n;for(let k=0;k<n-1;k++){let j=k;while(j<n&&!a[j][k])j++;if(j===n)return 0n;if(j!==k){[a[j],a[k]]=[a[k],a[j]];sgn=-sgn}let p=a[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let v=a[i][j]*p-a[i][k]*a[k][j];assert(v%prev===0n,"Bareiss exact division");a[i][j]=v/prev}for(let i=k+1;i<n;i++)a[i][k]=0n;prev=p}return sgn*a[n-1][n-1]}
 function rank(C,m){if(!C.length)return 0;let a=Array.from({length:m},(_,i)=>C.map(c=>c[i])),j=0;for(let k=0;k<C.length&&j<m;k++){let i=j;while(i<m&&!a[i][k])i++;if(i===m)continue;[a[i],a[j]]=[a[j],a[i]];for(let i=j+1;i<m;i++)if(a[i][k]){let u=a[i][k],v=a[j][k];for(let h=k;h<C.length;h++)a[i][h]=v*a[i][h]-u*a[j][h];let g=a[i].slice(k).reduce(gcd,0n);if(g>1n)for(let h=k;h<C.length;h++)a[i][h]/=g}j++}return j}
 const combCache=new Map();
 function comb(n,k){let key=n+","+k;if(combCache.has(key))return combCache.get(key);let out=[];function go(a,j){if(a.length===k){out.push(a);return}for(let i=j;i<=n-(k-a.length);i++)go([...a,i],i+1)}go([],0);combCache.set(key,out);return out}
 const minor=(C,I)=>det(I.map(i=>C.map(c=>c[i])));
 function index(C,m){return comb(m,C.length).reduce((a,I)=>gcd(a,minor(C,I)),0n)}
 function bezout(a,b){let A=abs(a),B=abs(b),x=1n,y=0n,z=0n,t=1n;while(B){let q=A/B;[A,B]=[B,A-q*B];[x,z]=[z,x-q*z];[y,t]=[t,y-q*t]}return [A,a<0n?-x:x,b<0n?-y:y]}
 const col=(v,x)=>v.flatMap(a=>x.map(b=>a*b));
 const e1=[1n,0n],e2=[0n,1n],zero=[0n,0n];
 function basis(u){return u===null?[e1,e2]:u.length===0?[]:[u]}
 function vol2(K,g){if(K.length===0)return 1n;if(K.length===2)return g[0]*g[1];const [a,b]=K[0];return g[0]*a*a+g[1]*b*b}
 function runCase(U,V,g) {
  const r=U.length,m=2*r,n=V.length,B=Array.from({length:r},(_,j)=>[...Array.from({length:r},(_,i)=>i===j?1n:0n),...V.map(v=>v[j])]);
  let C=[],Cp=[],masses=[],denprod=1n,prodStage=1n,oldIndex=1n,uv=1n,kv=1n,projVol=1n;
  const lines=new Set(U.filter(u=>u!==null&&u.length===2).map(u=>{let [a,b]=u;if(a<0n||(a===0n&&b<0n)){a=-a;b=-b}return `${a},${b}`}));
  if(lines.size>2)counts.nonsplitCases++;
  for(let j=0;j<r;j++){let u=basis(U[j]),v=vol2(u,g);uv*=v;projVol*=v;masses.push(u.length);for(const x of u){let c=col(B.map(a=>a[j]),x);C.push(c);Cp.push(c)}}
  assert(index(C,m)===1n,"initial primitive direct sum");
  for(let i=0;i<n;i++){
   let v=V[i],a=col(v,e1),b=col(v,e2),R=C.length,inc=rank([...C,a,b],m)-R;
   assert(inc>=0&&inc<=2,"rank increment");
   let K=[],comp=[],ide=1n;
   if(inc===0){K=[e1,e2]}
   else if(inc===2){comp=[e1,e2];ide=index([...C,a,b],m);assert(ide%oldIndex===0n,"rank2 index ratio");ide/=oldIndex}
   else{
    let A=0n,Bb=0n,g1=0n;
    for(const I of comb(m,R+1)){let t1=minor([...C,a],I),t2=minor([...C,b],I);g1=gcd(gcd(g1,t1),t2);if(!A&&!Bb&&(t1||t2)){A=t1;Bb=t2}}
    let z=gcd(A,Bb);assert(z>0n,"kernel minor nonzero");let k=[Bb/z,-A/z];K=[k];
    assert(rank([...C,col(v,k)],m)===R,"actual rational kernel");
    let [gg,x,y]=bezout(k[0],k[1]);assert(gg===1n&&k[0]*x+k[1]*y===1n,"primitive kernel");comp=[[-y,x]];
    assert(g1%oldIndex===0n,"rank1 index ratio");ide=g1/oldIndex;counts.primitiveKernels++;
   }
   masses.push(inc);kv*=vol2(K,g);
   for(const x of comp){
    C.push(col(v,x));
    let px=x,den=1n;
    if(K.length===1){const k=K[0],s=g[0]*x[0]*k[0]+g[1]*x[1]*k[1];den=vol2(K,g);px=[den*x[0]-s*k[0],den*x[1]-s*k[1]];assert(g[0]*px[0]*k[0]+g[1]*px[1]*k[1]===0n,"orthogonal projection");denprod*=den;projVol*=vol2([px],g)}
    Cp.push(col(v,px));
   }
   if(inc===2)projVol*=vol2([e1,e2],g);
   let ni=index(C,m);
   assert(ni===oldIndex*ide,"stage index telescope");prodStage*=ide;oldIndex=ni;counts.stageIndex++;
  }
  assert(C.length===m&&masses.reduce((a,b)=>a+b,0)===m,"full final rank and mass");
  let D=abs(minor(C,Array.from({length:m},(_,i)=>i))),DP=abs(minor(Cp,Array.from({length:m},(_,i)=>i)));
  assert(D===prodStage&&DP===D*denprod,"same determinant after orthogonal projection");counts.determinantProjection++;
  const vl=g[0]*g[1];
  // Squared det F computed using original index vs independently projected domain Gram.
  let num=D*D*kv,den=uv;
  if(r>=n)num*=pow(vl,r-n);else den*=pow(vl,n-r);
  let num2=DP*DP*pow(vl,r),den2=projVol;
  assert(num*den2===num2*den,"exact normalized volume formula");counts.exactVolumeIdentity++;
  // Weighted trace AM-GM inequality with several independent rational scales.
  for(let h=0;h<4;h++){
   const t=masses.map((_,j)=>BigInt(1+(h===0?0:(j*(h+2)+h)%5)));
   let lhs=num*pow(2n,2*r);for(let i=0;i<t.length;i++)lhs*=pow(t[i],2*masses[i]);
   let rhs=den;
   for(let j=0;j<r;j++){let a=0n;for(let i=0;i<t.length;i++)a+=B[j][i]*B[j][i]*t[i]*t[i]*BigInt(masses[i]);rhs*=a*a}
   assert(lhs<=rhs,"joint weighted trace determinant bound");counts.weightedTraceBounds++;
  }
  // Independent support-only Hall check for masses (each is a dimension in d=2 units).
  const Rcols=[];for(let i=0;i<masses.length;i++)for(let j=0;j<masses[i];j++)Rcols.push(i);
  const match=Array(m).fill(-1);
  function aug(j,seen){for(let k=0;k<m;k++)if(B[Math.floor(k/2)][Rcols[j]]!==0n&&!seen[k]){seen[k]=true;if(match[k]<0||aug(match[k],seen)){match[k]=j;return true}}return false}
  for(let j=0;j<m;j++)assert(aug(j,Array(m).fill(false)),"support transportation feasible");
  counts.matchingSupport++;counts.cases++;
  return {index:String(D),masses,matrix:B.map(a=>a.map(String)),detF2:[String(num/gcd(num,den)),String(den/gcd(num,den))]};
 }
 let seed=381;
 const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const Us=[[],null,e1,e2,[1n,1n],[1n,2n],[2n,3n],[3n,-2n],[1n,-4n]];
 const examples=[];
 for(let j=0;j<420;j++){
  const r=2+j%3;
  const U=Array.from({length:r},()=>Us[rnd(Us.length)]);
  const V=Array.from({length:1+rnd(3)},()=>Array.from({length:r},()=>BigInt(rnd(7)-3)));
  for(let i=0;i<r;i++)V.push(Array.from({length:r},(_,j)=>i===j?1n:0n));
  const g=[BigInt(1+rnd(4)),BigInt(1+rnd(5))];runCase(U,V,g);
 }
 for(let M of [1n,2n,17n,1000000n]){
  let x=runCase([e1,[1n,M]],[[1n,1n]],[1n,1n]);assert(x.index===String(M),"sharp example index");assert(BigInt(x.detF2[0])*(1n+M*M)===BigInt(x.detF2[1])*M*M,"sharp example det");examples.push({M:String(M),...x});
 }
 examples.push({name:"three distinct nonsplit lines",...runCase([e1,e2,[1n,1n]],[[2n,1n,3n],[1n,2n,1n],[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]],[1n,1n])});
 // Exact arithmetic behind the released amplification estimate (no source execution).
 for(let k=1;k<=90;k++){let L=BigInt(2*k),S=0n;for(let j=0;j<k;j++)S+=pow(L-1n,j)*pow(L,k-j);assert(2n*S>=BigInt(k)*pow(L,k),"amplification lower");counts.amplification++}
 // Source row entropy refinement: log(c+n)-(1-u)log n >=0,
 // and row conditional entropy <= (1-u)log n for rational weights, exact.
 for(let n=1;n<=6;n++)for(let M=1;M<=10;M++)for(let u=0;u<=M;u++){
  const total=M-u;let a=Array.from({length:n},()=>0);for(let i=0;i<total;i++)a[rnd(n)]++;
  // H(a/total) <= log n, multiply by total and exponentiate.
  let lhs=pow(BigInt(Math.max(1,total)),total),rhs=pow(BigInt(n),total);for(let x of a)if(x)rhs*=pow(BigInt(x),x);
  assert(lhs<=rhs,"exact conditional entropy");
  for(let c=0;c<=4;c++){assert(pow(BigInt(c+n),M)>=pow(BigInt(n),total),"row slack");counts.entropySlack++}
 }
 return {method:"exact BigInt determinants, independent wedge-minor quotient indices, rational orthogonal projection, exact weighted trace determinant inequalities; elementary source amplification and entropy arithmetic controls, not Lean replay",counts,total:Object.values(counts).reduce((a,b)=>a+b,0),examples};
}
console.log(JSON.stringify(run(),null,2));
