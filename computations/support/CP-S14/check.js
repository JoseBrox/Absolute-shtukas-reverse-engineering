function run(){
 const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 const cnt={binomialValuation:0,slope:0,recurrence:0,independentExtraction:0,sharpMultiples:0,shiftedMonic:0,wordType:0,matchingPairs:0,mixedEntries:0,descentProducts:0};
 function choose(n,k){if(k<0||k>n)return 0n;k=Math.min(k,n-k);let b=1n;for(let i=1;i<=k;i++)b=b*BigInt(n+1-i)/BigInt(i);return b}
 const vp=(x,p)=>{if(x===0n)return Infinity;let v=0;let q=BigInt(p);while(x%q===0n){x/=q;v++}return v};
 // Exact coefficient extraction in original x^N-U. This is independent of
 // the shifted monic recurrence: expand (x-beta)^q and reduce x^N to U.
 function coeff(q,N,beta,U){let a=0n;for(let j=N-1;j<=q;j+=N){a+=choose(q,j)*(-beta)**BigInt(q-j)*U**BigInt(Math.floor(j/N))}return a}
 const levels=[];
 for(let p of [2,3,5,7])for(let n=1;p**n<=125;n++){
  let N=p**n,phi=N-N/p,M=5*(N-1);
  levels.push({p,n,N});
  let C=Array.from({length:N},(_,j)=>choose(N,j));
  for(let j=1;j<N;j++){
   let v=vp(C[j],p);assert(v===n-vp(BigInt(j),p),"binomial valuation");cnt.binomialValuation++;
   assert(phi*v>=j&&(phi*v===j)===(j===phi),"unique optimal slope");cnt.slope++;
  }
  let a=[1n];for(let u=1;u<=M;u++){
   let s=0n;for(let j=1;j<N&&j<=u;j++)s-=C[j]*a[u-j];a.push(s);
   assert(vp(s,p)>=Math.ceil(u/phi),"slope recursion");cnt.recurrence++;
   if(u%phi===0){assert(vp(s,p)===u/phi,"sharp multiple");cnt.sharpMultiples++}
  }
  for(const beta of [1n,-1n,BigInt(p+1)])for(let q=0;q<=6*(N-1);q++){
   let u=q-(N-1),want=u<0?0n:beta**BigInt(u)*a[u];
   // independent binomial sum, evaluated exactly
   assert(coeff(q,N,beta,beta**BigInt(N))===want,"independent root shift");
   cnt.independentExtraction++;
  }
  // Nongeneric original monic shift by an integer residue lift; no root.
  for(const beta of [1n,BigInt(p+1)])for(const U of [1n,BigInt(1+p),BigInt(1+p*p)]){
   let B=Array.from({length:N},(_,j)=>choose(N,j)*beta**BigInt(j));B[0]=1n;B[N]=beta**BigInt(N)-U;
   let a=Array(N-1).fill(0n).concat(1n);
   for(let q=0;q<=4*(N-1);q++){
    if(q>=N){let c=0n;for(let j=1;j<=N;j++)c-=B[j]*a[q-j];a.push(c)}
    assert(a[q]===coeff(q,N,beta,U),"actual monic coefficient");
    assert(q<N-1?a[q]===0n:q===N-1?a[q]===1n:vp(a[q],p)>=Math.ceil((q-N+1)/N),"integral monic leading shape");
    cnt.shiftedMonic++;
   }
  }
 }
 // Finite induced matchings; choose a fixed site-sum class first.
 // Deterministic greedy, no claim of optimality.
 function words(N,m){let W=[[]];for(let i=0;i<m;i++)W=W.flatMap(w=>Array.from({length:N},(_,x)=>[...w,x]));return W}
 const key=w=>w.join(",");
 const sum=w=>w.reduce((a,b)=>a+b,0);
 const examples=[];
 for(const [N,m] of [[2,3],[3,3],[5,2],[5,3],[5,4]]){
  const W=words(N,m),classes=new Map(),edges=[];
  for(const a of W)for(const b of W){const c=a.map((v,i)=>N-1-v-b[i]);if(c.some(v=>v<0))continue;
   const t=[sum(a),sum(b),sum(c)],k=key(t);
   if(!classes.has(k))classes.set(k,[]);classes.get(k).push([a,b,c]);
  }
  // test a few largest classes, greedy on their actual edge sets.
  let best=[],bestWeight=null;
  function free(S){
   const A=new Set(S.map(e=>key(e[0]))),B=new Set(S.map(e=>key(e[1]))),C=new Set(S.map(e=>key(e[2])));
   if(A.size!==S.length||B.size!==S.length||C.size!==S.length)return false;
   let count=0;for(let i=0;i<S.length;i++)for(let j=0;j<S.length;j++){
    const c=S[i][0].map((x,l)=>N-1-x-S[j][1][l]);
    if(C.has(key(c)))count++;
   }
   return count===S.length;
  }
  for(const [w,L] of [...classes].sort((a,b)=>b[1].length-a[1].length).slice(0,12)){
   let s=[];for(const e of L){if(free([...s,e]))s.push(e)}
   if(s.length>best.length){best=s;bestWeight=w}
  }
  assert(free(best),"induced matching");
  for(let i=0;i<best.length;i++)for(let j=0;j<best.length;j++){
   let c=best[i][0].map((x,l)=>N-1-x-best[j][1][l]);
   let k=best.findIndex(e=>key(e[2])===key(c));
   assert(k<0||(i===j&&j===k),"free diagonal exact");cnt.matchingPairs++;
  }
  for(const e of best)assert(key(e.map(sum))===bestWeight,"equal total degree");
  // For every mixed triple test actual coefficients with different nonroot
  // shifts and radicands in the positions; no mod-p or generic approximation.
  let tables=Array.from({length:m},(_,l)=>Array.from({length:3*(N-1)+1},(_,q)=>coeff(q,N,BigInt(1+N*(l+1)),BigInt(1+N*(l+2)))));
  for(let i=0;i<best.length;i++)for(let j=0;j<best.length;j++)for(let k=0;k<best.length;k++){
   let c=1n;for(let l=0;l<m;l++)c*=tables[l][best[i][0][l]+best[j][1][l]+best[k][2][l]];
   assert(c===(i===j&&j===k?1n:0n),"mixed-characteristic diagonal");cnt.mixedEntries++;
  }
  examples.push({N,m,weight:bestWeight,sizePerTop:best.length,topCopies:N**m,totalUngradedSize:best.length*N**m,edges:best});
 }
 // Exact type upper ingredients: every feasible joint type at zero cost
 // has at least one marginal total weight <= floor(m(N-1)/3).
 for(let N=2;N<=12;N++)for(let m=1;m<=12;m++)for(let a=0;a<=m*(N-1);a++)for(let b=0;b<=m*(N-1)-a;b++){
  let c=m*(N-1)-a-b;assert(3*Math.min(a,b,c)<=m*(N-1),"degree slice");cnt.wordType++;
 }
 // B=A[r]/(r^N-p), explicit coefficient retraction L(1)=1.
 // Test on actual basis products, independent of any splitting.
 for(let p of [2,3,5,7])for(let n=1;p**n<=25;n++){
  let N=p**n;
  const mul=(a,b)=>{let out=Array(N).fill(0n);for(let i=0;i<N;i++)if(a[i])for(let j=0;j<N;j++)if(b[j])out[(i+j)%N]+=a[i]*b[j]*BigInt(p)**BigInt(Math.floor((i+j)/N));return out};
  const e=i=>Array.from({length:N},(_,j)=>i===j?1n:0n);
  for(let j=0;j<10;j++){
   let a=Array.from({length:N},(_,i)=>BigInt((i+2*j)%5-2)),b=Array.from({length:N},(_,i)=>BigInt((i*j+1)%7-3)),c=Array.from({length:N},(_,i)=>BigInt((i*i+j)%3-1));
   let v=mul(mul(a,b),c)[0],s=0n;
   for(let u=0;u<N;u++)for(let w=0;w<N;w++)s+=a[u]*b[w]*mul(mul(e(u),e(w)),c)[0];
   assert(v===s,"finite free coefficient retraction");cnt.descentProducts++;
  }
 }
 return {method:"exact integers/BigInt, classical asymptotic support theorem not numerically tested. Finite greedy free diagonals not optimal.",levels,counters:cnt,total:Object.values(cnt).reduce((a,b)=>a+b,0),examples};
}
console.log(JSON.stringify(run(),null,2));
