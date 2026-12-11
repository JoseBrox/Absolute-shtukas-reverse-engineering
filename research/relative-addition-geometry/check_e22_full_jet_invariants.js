// CP-E22 exact invariants of full joint ordinary symmetric coefficients and their mixed monomial quotients.
// Local Kummer, Tate duality, and the named project inputs are proved/referenced in RA176.
function run() {
 const ok=(x,m)=>{if(!x)throw Error(m||"assertion")};
 const mod=(x,m)=>(x%m+m)%m;
 function pow(x,n,m){let r=1n;x=mod(x,m);for(;n>0n;n>>=1n,x=x*x%m)if(n&1n)r=r*x%m;return r}
 function inv(x,m){let a=mod(x,m),b=m,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ok(a===1n,"inverse");return mod(u,m)}
 function vp(a,p){if(!a)return Infinity;let r=0;while(a%p===0n){a/=p;r++}return r}
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
 function frac(a,b){let g=gcd(a,b);return[a/g,b/g]}
 function nome(a,b,p,N){
  [a,b]=frac(a,b);b*=16n;let d=vp(a,p)-vp(b,p);ok(d>0,"Tate depth");
  let M=p**BigInt(N),u=mod((a/p**BigInt(vp(a,p)))*inv(b/p**BigInt(vp(b,p)),M),M),z=u;
  function f(t){let x=1n;for(let j=1;(2*j-1)*d<N;j++)x=mod(x*(1n+pow(t,BigInt(2*j),M))*inv(1n+pow(t,BigInt(2*j-1),M),M),M);return x}
  for(let i=0;i<N+2;i++){let w=mod(u*pow(inv(f(z*p**BigInt(d)),M),8n,M),M);if(w===z)return[d,z];z=w}
  throw Error("nome");
 }
 function coord(u,p,N){
  let g=p===2n?5n:1n+p,s=p===2n?2:1, M=p**BigInt(N);
  let target=p===2n?mod(u%4n===1n?u:-u,M):pow(u,p-1n,M);
  let x=0n,q=1n;
  for(let j=0;j<N-s;j++){let m=p**BigInt(j+s+1),found=false;for(let a=0n;a<p;a++)if(pow(g,x+q*a,m)===target%m){x+=q*a;found=true;break}ok(found,"digit");q*=p}
  ok(pow(g,x,M)===target,"unit exponent replay");
  return p===2n?x:mod(x*inv(p-1n,q),q)
 }
 function comps(k,n){if(n===1)return[[k]];let out=[];for(let i=0;i<=k;i++)for(let v of comps(k-i,n-1))out.push([i,...v]);return out}
 function bin(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x}
 function trans(basis,chi,c,M){
  let pos=new Map(basis.map((v,i)=>[v.join(","),i])),d=basis.length,A=Array.from({length:d},()=>Array(d).fill(0n));
  for(let j=0;j<d;j++){
   let [b,x,y,z]=basis[j];
   for(let i=0;i<=x;i++)for(let h=0;h<=y;h++)for(let l=0;l<=z;l++){
    let u=[b+x-i+y-h+z-l,i,h,l],idx=pos.get(u.join(","));
    if(idx===undefined)continue;
    let v=pow(chi,BigInt(b+1),M)*bin(x,i)*bin(y,h)*bin(z,l)*pow(c[0],BigInt(x-i),M)*pow(c[1],BigInt(y-h),M)*pow(c[2],BigInt(z-l),M);
    A[idx][j]=mod(A[idx][j]+v,M)
   }
  }
  return A
 }
 function smith(mat,p,n,wantV=false){
  let M=p**BigInt(n),R=mat.length,d=R?mat[0].length:0,A=mat.map(r=>r.map(x=>mod(x,M))),V=wantV?Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>BigInt(i===j))):null;
  let vals=[];
  for(let s=0;s<Math.min(R,d);s++){
   let a=n,rr=-1,cc=-1;
   for(let i=s;i<R;i++)for(let j=s;j<d;j++){let v=vp(A[i][j],p);if(v<a){a=v;rr=i;cc=j}}
   if(rr<0)break;
   [A[s],A[rr]]=[A[rr],A[s]];
   for(let row of A)[row[s],row[cc]]=[row[cc],row[s]];
   if(V)for(let row of V)[row[s],row[cc]]=[row[cc],row[s]];
   let pa=p**BigInt(a),unit=inv(A[s][s]/pa,M);A[s]=A[s].map(x=>mod(x*unit,M));ok(A[s][s]===pa);
   for(let i=s+1;i<R;i++){ok(A[i][s]%pa===0n);let c=A[i][s]/pa;if(c)for(let j=s;j<d;j++)A[i][j]=mod(A[i][j]-c*A[s][j],M)}
   for(let j=s+1;j<d;j++){ok(A[s][j]%pa===0n);let c=A[s][j]/pa;if(c){for(let i=0;i<R;i++)A[i][j]=mod(A[i][j]-c*A[i][s],M);if(V)for(let i=0;i<d;i++)V[i][j]=mod(V[i][j]-c*V[i][s],M)}}
   vals.push(a)
  }
  return{vals,V}
 }
 function kernel(mat,p,n){let M=p**BigInt(n),d=mat[0].length,{vals,V}=smith(mat,p,n,true),out=[];
  for(let j=0;j<d;j++){let a=j<vals.length?vals[j]:n;if(a===0)continue;let c=p**BigInt(n-a),v=V.map(r=>mod(c*r[j],M));ok(mat.every(r=>mod(r.reduce((s,x,i)=>s+x*v[i],0n),M)===0n),"kernel");out.push(v)}
  let log=vals.reduce((s,a)=>s+a,0)+(d-vals.length)*n;
  return {out,log}
 }
 function logImage(cols,d,p,n){if(!cols.length)return 0;let mat=Array.from({length:d},(_,i)=>cols.map(c=>c[i]));return smith(mat,p,n).vals.reduce((s,a)=>s+n-a,0)}
 let tests=0;
 function calc(ell,n,gens){
  let p=BigInt(ell),M=p**BigInt(n),B=comps(4,4),mixed=B.filter(v=>v.slice(1).filter(x=>x>0).length>=2);
  function invariants(bas){let d=bas.length;let mats=gens.flatMap(([chi,c])=>trans(bas,chi,c,M).map((r,i)=>r.map((v,j)=>mod(v-BigInt(i===j),M))));
   let K=kernel(mats,p,n);ok(logImage(K.out,d,p,n)===K.log,"kernel length");return K
  }
  let J=invariants(B),Q=invariants(mixed),idx=mixed.map(v=>B.findIndex(w=>w.join(",")===v.join(","))),img=J.out.map(v=>idx.map(i=>v[i])),im=logImage(img,mixed.length,p,n);
  let logs=[];
  for(let e=0;e<=n;e++){let all=img.concat(Q.out.map(v=>v.map(x=>mod(x*p**BigInt(e),M))));logs.push(logImage(all,mixed.length,p,n)-im)}
  ok(logs[0]===Q.log-im&&logs[n]===0,"quotient length");tests+=gens.length*(B.length+mixed.length);
  let exps=[];for(let e=1;e<=n;e++){let count=logs[e-1]-logs[e]-(e<n?logs[e]-logs[e+1]:0);for(let i=0;i<count;i++)exps.push(e)}
  return {fullRank:B.length,quotientRank:mixed.length,invariantsFullLength:J.log,invariantsQuotientLength:Q.log,imageLength:im,cokerLength:logs[0],cokerExponents:exps,logs}
 }
 let out=[],off=[];
 for(let [P,A,C] of [[2,96,215],[3,96,215],[5,215,96],[7,119,215],[17,119,215],[43,215,96]]){
  let p=BigInt(P),N=12,n=P===2?5:1,M=p**BigInt(n),a=BigInt(A),b=BigInt(C),xs=[[a,b],[a**p,b**p],[b**p-(b-a)**p,b**p]];
  let h=xs.map(([x,y])=>{let[d,u]=nome(x,y,p,N);return[BigInt(d),coord(u,p,N)]});
  let c=(x,y)=>h.map(([d,l])=>mod(2n*(d*x+l*y),M)),zero=[0n,0n,0n];
  let gens=P===2?[[1n,c(2n,0n)],[1n,c(0n,1n)],[-1n,zero],[5n,c(1n,0n)]]:[[1n,c(1n,0n)],[1n,c(0n,1n)],[P===3||P===5?2n:3n,zero]];
  if(P>=7){let g=2n;while([1,2,3,4,5].some(j=>pow(g,BigInt(j),p)===1n))g++;gens[2]=[g,zero]}
  let res=calc(P,n,gens);
  out.push({p:P,ell:P,halfNomeCoordinates:h.map(v=>v.map(x=>String(mod(x,p**4n)))),precision:n,...res});
  if(P!==2){
   // Choose primitive residue generator and its 2-primary projection as explained in the proof.
   let g=2n;
   while(new Set(Array.from({length:P-1},(_,i)=>String(pow(g,BigInt(i),p)))).size!==P-1)g++;
   let logs=xs.map(([x,y])=>{let dx=vp(x,p),dy=vp(y,p);
    let z=mod((x/p**BigInt(dx))*inv(16n*(y/p**BigInt(dy)),p),p);let u=z*z%p;
    for(let i=0n;i<p-1n;i++)if(pow(g,i,p)===u)return i;
    throw Error("residue log")
   });
   let n2=0;for(let j=1;j<=5;j++)n2+=vp(p**BigInt(j)-1n,2n);
   let gs=[[1n,h.map(v=>2n*v[0])],[p,logs]];
   let r=calc(2,n2,gs);
   off.push({p:P,ell:2,primitiveResidue:String(g),unitLog:logs.map(String),precision:n2,...r});
  }
 }
 // Independent small-ring validation of modular-kernel orders by exhaustive enumeration.
 let tiny=0;
 for(let p of [2n,3n,5n])for(let n of [1,2]){
  let M=p**BigInt(n);for(let a=0n;a<p;a++)for(let b=0n;b<p;b++)for(let c=0n;c<p;c++){
   let mat=[[a,b],[c,a+b]],count=0n;
   for(let i=0n;i<M;i++)for(let j=0n;j<M;j++)if(mat.every(r=>mod(r[0]*i+r[1]*j,M)===0n))count++;
   let K=kernel(mat,p,n);ok(count===p**BigInt(K.log),"exhaustive kernel");tiny++;
  }
 }
 return {matching:out,offCoefficient:off,generatorRows:tests,smallKernelTests:tiny}
}
console.log(JSON.stringify(run(),null,2));
