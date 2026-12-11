// CP-077: exact finite invariant calculations on the AP155 actual local action inputs.
// Independent full-group replay and new root-zero quotient test. No global cocycle solver.
function checkRootFixed(){
 const N=24,M=1n<<BigInt(N),mod=x=>(x%M+M)%M;
 const vp=x=>{if(x===0n)return N;let v=0;while(x%2n===0n){x/=2n;v++}return v};
 const inv=x=>{let a=mod(x),b=M,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("inverse");return mod(u)};
 const ok=(b,msg)=>{if(!b)throw Error(msg)};
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
 function smith(mat,n,track=false){
  let A=mat.map(r=>r.map(mod)),V=track?id(n):null,vals=[];
  for(let k=0;k<Math.min(n,A.length);k++){
   let best=N,ri=-1,cj=-1;for(let i=k;i<A.length;i++)for(let j=k;j<n;j++){let v=vp(A[i][j]);if(v<best){best=v;ri=i;cj=j}}
   if(ri<0)break;
   [A[k],A[ri]]=[A[ri],A[k]];
   for(let row of A)[row[k],row[cj]]=[row[cj],row[k]];
   if(V)for(let row of V)[row[k],row[cj]]=[row[cj],row[k]];
   const d=1n<<BigInt(best),u=inv(A[k][k]/d);
   for(let j=k;j<n;j++)A[k][j]=mod(A[k][j]*u);
   for(let i=k+1;i<A.length;i++){ok(A[i][k]%d===0n,"pivot");const q=A[i][k]/d;for(let j=k;j<n;j++)A[i][j]=mod(A[i][j]-q*A[k][j])}
   for(let j=k+1;j<n;j++){ok(A[k][j]%d===0n,"column pivot");const q=A[k][j]/d;for(let i=0;i<A.length;i++)A[i][j]=mod(A[i][j]-q*A[i][k]);if(V)for(let i=0;i<n;i++)V[i][j]=mod(V[i][j]-q*V[i][k])}
   vals.push(best);
  }
  return {vals,V}
 }
 let kernelChecks=0,rows=0;
 function kernel(A,n){
  let {vals,V}=smith(A,n,true);ok(vals.length===n,"full column rank");
  let cols=[];
  vals.forEach((v,j)=>{if(v){let c=1n<<BigInt(N-v),w=V.map(r=>mod(r[j]*c));ok(A.every(r=>mod(r.reduce((s,x,i)=>s+x*w[i],0n))===0n),"kernel");cols.push(w);kernelChecks++}});
  let length=vals.reduce((s,v)=>s+v,0);ok(spanLen(cols,n)===length,"kernel length");
  rows+=A.length;
  return {cols,length,max:Math.max(...vals)};
 }
 function spanLen(cols,n){return cols.length?smith(Array.from({length:n},(_,i)=>cols.map(c=>c[i])),cols.length).vals.reduce((a,b)=>a+N-b,0):0}
 const bin=(n,k)=>{let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n+1-i)/BigInt(i);return v};
 const comps=(k,n)=>n===1?[[k]]:Array.from({length:k+1},(_,i)=>comps(k-i,n-1).map(a=>[i,...a])).flat();
 const basis=comps(4,4);
 const topCount=v=>v.slice(1).filter(x=>x>0).length;
 const R=basis.filter(v=>v[2]===0&&v[3]===0);
 const U=basis.filter(v=>topCount(v)<=1),Q=basis.filter(v=>topCount(v)>=2),W=basis.filter(v=>v[2]!==0||v[3]!==0),A=U.filter(v=>v[2]!==0||v[3]!==0);
 function mat(b,chi,s){
  const pos=new Map(b.map((v,i)=>[v.join(),i])),n=b.length;
  let m=Array.from({length:n},()=>Array(n).fill(0n));
  for(let j=0;j<n;j++){
   let [d,x,y,z]=b[j];
   for(let i=0;i<=x;i++)for(let h=0;h<=y;h++)for(let l=0;l<=z;l++){
    const u=[d+x-i+y-h+z-l,i,h,l],r=pos.get(u.join());
    if(r===undefined)continue;
    m[r][j]=mod(m[r][j]+chi**BigInt(d+1)*bin(x,i)*bin(y,h)*bin(z,l)*s[0]**BigInt(x-i)*s[1]**BigInt(y-h)*s[2]**BigInt(z-l));
   }
  }
  return m.map((r,i)=>r.map((v,j)=>mod(v-BigInt(i===j))))
 }
 function qtype(full,small,n){
  const l0=spanLen(small,n),seq=[];
  for(let j=0;j<=N;j++){
   let cols=small.concat(full.map(v=>v.map(x=>mod(x*(1n<<BigInt(j))))));
   seq.push(spanLen(cols,n)-l0);if(seq.at(-1)===0)break;
  }
  let exp=[];for(let j=1;j<seq.length;j++){let m=seq[j-1]-2*seq[j]+(seq[j+1]||0);ok(m>=0,"quotient type");for(let k=0;k<m;k++)exp.push(j)}
  return {length:seq[0],exp}
 }
 const result=[];
 for(let P of [2,3,5,7,17,43]){
  let gens;
  if(P===2){let ds=[1n,6n,2n],ls=[6741n,5706n,11489n];const c=(a,b)=>ds.map((d,i)=>2n*(d*a+ls[i]*b));
    gens=[[-1n,c(0n,0n)],[5n,c(1n,0n)],[1n,c(2n,0n)],[1n,c(0n,1n)]];
  }else{let p=BigInt(P),m=P===5||P===17?2n:1n;gens=[[p,[0n,0n,(p-1n)*(m-1n)/m]],[1n,[2n,2n*p,4n]]]}
  const G=b=>kernel(gens.flatMap(([c,s])=>mat(b,c,s)),b.length);
  const KJ=G(basis),KQ=G(Q),KW=G(W),KU=G(U),KA=G(A),KR=G(R);
  const project=(K,b)=>K.cols.map(v=>Q.map(q=>v[b.findIndex(x=>x.join()===q.join())]));
  const IJ=project(KJ,basis),IW=project(KW,W);
  const lJ=spanLen(IJ,Q.length),lW=spanLen(IW,Q.length);
  ok(lJ===KJ.length-KU.length&&lW===KW.length-KA.length,"exact sequence image length");
  ok(spanLen(IJ.concat(IW),Q.length)===lW,"containment");
  const full=qtype(KQ.cols,IJ,Q.length),rootzero=qtype(KQ.cols,IW,Q.length),extra=qtype(IW,IJ,Q.length);
  result.push({p:P,J:KJ.length,U:KU.length,Q:KQ.length,W:KW.length,A:KA.length,R:KR.length,full,rootzero,extra,precision:N,maxPivot:Math.max(KJ.max,KQ.max,KW.max,KU.max,KA.max,KR.max)});
 }
 return {result,kernelChecks,rows};
}
console.log(JSON.stringify(checkRootFixed(),null,2));
