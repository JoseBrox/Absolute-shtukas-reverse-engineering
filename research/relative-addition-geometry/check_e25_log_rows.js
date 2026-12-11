// CP-E25 exact auxiliary checks. Not a proof of raw prismatic descent or global higher-cocycle existence.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m||"check")};
 const choose=(n,k)=>{if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n+1-i)/BigInt(i);return v};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const vp=(x,p)=>{if(!x)return Infinity;let n=0;while(x%p===0n){x/=p;n++}return n};
 let matrix=0,refine=0,line=0,conductors=0,cyclo=0,tail=0,free=0,brute=0,polar=0;
 // Sparse polynomial vectors (powers of Z,b,a; basis index).
 function norm(v){let m=new Map;for(let [z,b,a,i,c] of v){let key=[z,b,a,i].join();m.set(key,(m.get(key)||0n)+c)}
  return [...m].filter(([k,c])=>c!==0n).sort((a,b)=>a[0].localeCompare(b[0])).map(([k,c])=>[...k.split(",").map(Number),c])}
 function eq(v,w){let x=norm(v),y=norm(w);return x.length===y.length&&x.every((t,i)=>t.every((q,j)=>q===y[i][j]))}
 function op(v,m,z,b,shift,c){return v.map(([zz,bb,aa,i,d])=>[zz+z,bb+b,aa+Math.floor((i+shift)/m),(i+shift)%m,c*d])}
 function P(v,m,r=1){return norm([...op(v,m,r,0,0,1n),...op(v,m,0,r,1,-1n)])}
 function Q(v,m,r=1){let out=[];for(let j=0;j<m;j++)out.push(...op(v,m,r*(m-1-j),r*j,j,1n));return norm(out)}
 function E(v,r){return v.map(([z,b,a,i,c])=>[z,b,a,r*i,c])}
 function L(v,m,r){let out=[];for(let j=0;j<r;j++)out.push(...op(v,m,r-1-j,j,j,1n));return norm(out)}
 for(let m of [2,3,4,5,8,9,16,25]){
  for(let i=0;i<m;i++){
   let v=[[0,0,0,i,1n]],ans=[[m,0,0,i,1n],[0,m,1,i,-1n]];
   assert(eq(P(Q(v,m),m),ans)&&eq(Q(P(v,m),m),ans),"matrix factorization");matrix+=2;
   let max=-1;for(let j=0;j<m;j++)max=Math.max(max,(i+j)%m);
   assert(max===m-1,"conductor");conductors++;
   for(let p of [2,3,5]){
    let mm=m*p;
    assert(eq(P(L(E(v,p),mm,p),mm),E(P(v,m,p),p)),"odd chain map");refine++;
    assert(eq(Q(E(v,p),mm),L(E(Q(v,m,p),p),mm,p)),"even chain map");refine++;
   }
  }
  for(let p of [2,3,5]){
   let counts=Array(m*p).fill(0);
   for(let j=0;j<m;j++)for(let r=0;r<p;r++)counts[(p*j+r)%(m*p)]++;
   assert(counts.every(x=>x===1),"invariant-line refinement");line+=counts.length;
  }
 }
 // Cyclotomic identity in Z[z',v']/(z'^(2M)-2).
 function add(A,B){let C=new Map(A);for(let [k,v] of B){let x=(C.get(k)||0n)+v;if(x)C.set(k,x);else C.delete(k)}return C}
 function mono(z,v,c,m){if(c===0n)return new Map;return new Map([[(z%m)+","+v,c*2n**BigInt(Math.floor(z/m))]])}
 function mul(A,B,m){let C=new Map;for(let [s,a] of A)for(let [t,b] of B){
  let [i,j]=s.split(",").map(Number),[u,v]=t.split(",").map(Number);
  C=add(C,mono(i+u,j+v,a*b,m));}return C}
 function eqp(A,B){return A.size===B.size&&[...A].every(([k,v])=>B.get(k)===v)}
 function aM(m){let A=[];for(let i=0;i<m;i++){let x=i===0?2n:(i%2?-1n:1n)*choose(m,i);assert(x%2n===0n);A.push(x/2n)}return A}
 for(let M of [2,4,8,16,32,64]){
  let mm=2*M,v=add(mono(mm-1,1,1n,mm),mono(0,2,-1n,mm)),pow=mono(0,0,1n,mm),ans=new Map;
  let a=aM(M);
  for(let j=0;j<=M;j++){
   let term=j===M?pow:mul(mono(2*j,0,a[j],mm),pow,mm);
   ans=add(ans,term);if(j<M)pow=mul(pow,v,mm);
  }
  let wanted=mono(0,mm,1n,mm),ap=aM(mm);
  for(let j=0;j<mm;j++)wanted=add(wanted,mono(j,j,ap[j],mm));
  assert(eqp(ans,wanted),"dyadic saturated quadratic");cyclo++;
 }
 for(let p of [2n,3n,5n,7n])for(let n=1;n<=10;n++){
  let eps=p===2n?2:1,fact=0;
  for(let j=1;j<=300;j++){
   fact+=vp(BigInt(j),p);
   assert(j*(n+eps)-vp(BigInt(j),p)>=n+eps,"log tail");
   assert(j*eps-fact>=eps,"exp tail");tail+=2;
  }
 }
 // Modular Smith image length (least-valuation pivots).
 function mod(a,m){return (a%m+m)%m}
 function inv(a,m){let b=m,u=1n,v=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}assert(a===1n,"unit");return mod(u,m)}
 function ilen(mat,p,a){
  let m=p**BigInt(a),A=mat.map(r=>r.map(x=>mod(x,m))),n=A.length,c=A[0].length,len=0;
  for(let i=0;i<Math.min(n,c);i++){let w=a,x=-1,y=-1;for(let j=i;j<n;j++)for(let k=i;k<c;k++){let v=vp(A[j][k],p);if(v<w){w=v;x=j;y=k}}
   if(x<0)break;[A[i],A[x]]=[A[x],A[i]];for(let row of A)[row[i],row[y]]=[row[y],row[i]];
   let q=p**BigInt(w),u=inv(A[i][i]/q,m);A[i]=A[i].map(z=>mod(z*u,m));assert(A[i][i]===q);
   for(let j=i+1;j<n;j++){assert(A[j][i]%q===0n);let s=A[j][i]/q;for(let k=i;k<c;k++)A[j][k]=mod(A[j][k]-s*A[i][k],m)}
   // Clearing the pivot row by column operations does not change the remaining block.
   len+=a-w;
  }return len;
 }
 function lower(p,k,f){let A=[],w=[];for(let j=1;j<k;j++){let row=[];for(let i=1;i<k;i++)row.push((i<=j?p**BigInt(i)*choose(k-i,j-i)*f**BigInt(j-i):0n)-(i===j?1n:0n));A.push(row);w.push(choose(k,j)*f**BigInt(j))}return [A,w]}
 for(let [ell,p] of [[3n,7n],[5n,11n],[5n,31n],[5n,101n],[7n,29n],[7n,197n],[11n,23n],[11n,727n]]){
  assert(vp(p-1n,ell)>0);
  for(let k=2;k<Number(ell);k+=2)for(let a=1;a<=9;a++)for(let f of [1n,2n,ell+1n]){
   let [A,w]=lower(p,k,f),v=ilen(A.map((r,j)=>r.concat(w[j])),ell,a)-ilen(A,ell,a);
   assert(v===Math.min(a,(k-1)*vp(p-1n,ell)),"phase formula");free++;
   if(a===1&&k<=4){
    let m=ell,n=k-1,ans=0n;
    for(let i=0n;i<m;i++){
     let ok=false;
     for(let q=0n;q<m**BigInt(n);q++){
      let tmp=q,x=[];for(let t=0;t<n;t++){x.push(tmp%m);tmp/=m}
      if(A.every((r,j)=>mod(r.reduce((s,z,h)=>s+z*x[h],0n)+w[j]*i,m)===0n)){ok=true;break}
     }if(ok)ans++;
    }
    assert(ans===m/ell**BigInt(v),"exhaustive top-lattice check");brute++;
   }
  }
 }
 // Independently count the two image lengths for the constant-line matrices
 // over sufficiently long finite truncations of a DVR (not Tor over the truncation).
 let inertia=0;
 for(let m of [2,3,4,5,8,9,16,25])for(let p of [2n,3n,5n])for(let h=1;h<=3;h++){
  let b=p**BigInt(h),a=h*(m-1)+3;
  let P=Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>b*(BigInt(i===j)-BigInt(i===(j+1)%m))));
  let Q=Array.from({length:m},()=>Array(m).fill(b**BigInt(m-1)));
  assert(ilen(P,p,a)===(m-1)*(a-h)&&ilen(Q,p,a)===a-h*(m-1),"cyclic matrix images");inertia+=2;
 }
 for(let k=1;k<=31;k+=2){
  let c=1n;for(let j=0;j<=k;j++){let b=choose(k,j);c=c*b/gcd(c,b)}
  for(let N of [1n,2n,11n,37n])for(let j=(k+1)/2;j<=k;j++){
   let pf=1n,num=1n,den=1n,sum=0;
   for(let r=k-j+1;r<=j-1;r++){num*=c*N**BigInt(r*2);den*=choose(k,r);sum+=2*r}
   for(let r=k-j+1;r<=(k-1)/2;r++)pf*=c*N**BigInt(k)/choose(k,r);
   assert(num===pf*pf*den,"polarized reduction");polar++;
  }
 }
 return {matrixFactorizationIdentities:matrix,refinementIdentities:refine,refinementLineCoordinates:line,conductorResiduePositions:conductors,cyclotomicPolynomialIdentities:cyclo,tailValuationInequalities:tail,phaseMatrixCases:free,exhaustiveSmallPhaseCases:brute,cyclicImageLengthChecks:inertia,polarizedReductionChecks:polar};
}
console.log(JSON.stringify(run(),null,2));
