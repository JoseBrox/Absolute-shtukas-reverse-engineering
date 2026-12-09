"use strict";
// CP-060: exact generalized Bernoulli and class-number valuation checks,
// finite character-group projection models and interval counts.
// Does not compute actual global Selmer groups or filtered trace functors.
function run(){
 const assert=(x,s)=>{if(!x)throw Error(s||"assertion failed")};
 const abs=x=>x<0n?-x:x;
 const mod=(a,m)=>(a%m+m)%m;
 function pow(x,n,m){x=mod(x,m);let y=1n;while(n>0n){if(n%2n)y=y*x%m;x=x*x%m;n/=2n}return y}
 function vp(x,p){if(!x)return Infinity;let n=0;x=abs(x);while(x%p===0n){x/=p;n++}return n}
 function inverse(x,m){let a=mod(x,m),b=m,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}assert(a===1n);return mod(u,m)}
 function det(M){let A=M.map(r=>r.slice()),d=1n,sgn=1n;const n=A.length;for(let k=0;k<n-1;k++){let i=k;while(i<n&&!A[i][k])i++;if(i===n)return 0n;if(i!==k){[A[i],A[k]]=[A[k],A[i]];sgn=-sgn}let a=A[k][k];for(let i=k+1;i<n;i++){for(let j=k+1;j<n;j++){let v=A[i][j]*a-A[i][k]*A[k][j];assert(v%d===0n,"Bareiss");A[i][j]=v/d}A[i][k]=0n}d=a}return sgn*A[n-1][n-1]}
 const counts={cosetMass:0,anchor:0,altAnchor:0,classNumber:0,branchBudget:0,selmer:0,window:0};
 const data=[];
 for(const p of [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]){
   const P=BigInt(p), n=(p-1)/2, precision=8n, M=P**precision, Mp=M*P;
   let a=2;while(new Set(Array.from({length:p-1},(_,i)=>String(pow(BigInt(a),BigInt(i),P)))).size!==p-1)a++;
   const w=Array.from({length:p},(_,x)=>pow(BigInt(x),P**precision,Mp));
   const coefficients=Array.from({length:n},(_,i)=>2n*pow(BigInt(a),BigInt(i),P)-P);
   const A=Array.from({length:n},()=>Array(n).fill(0n));
   for(let j=0;j<n;j++)for(let i=0;i<n;i++)A[(i+j)%n][j]+=(i+j<n?1n:-1n)*coefficients[i];
   const D=abs(det(A));assert(D!==0n);
   const H=vp(D,P)-(n-1);assert(H>=0&&H<=p);
   let sum=0;
   for(let b=2;b<=p-3;b+=2){
     const chi=x=>pow(w[x],BigInt(p-2-b),Mp); // omega^(-b-1)
     let B=0n;for(let x=1;x<p;x++)B=mod(B+BigInt(x)*chi(x),Mp);
     assert(B%P===0n);B/=P;const order=vp(B,P);assert(order<Number(precision));sum+=order;
     const c=(s,r)=>mod((BigInt(s)*mod(inverse(BigInt(s),P)*BigInt(r),P)-BigInt(r))/P-BigInt(s-1)*inverse(2n,M),M);
     let mass=0n;for(let r=1;r<p;r++)mass=mod(mass+c(a,r),M);
     assert(mass===0n);counts.cosetMass++;
     let value=0n;for(let x=1;x<p;x++)value=mod(value+c(a,x)*chi(x),M);
     const factor=mod(BigInt(a)*chi(a)-1n,M);
     assert(vp(factor,P)===0);
     assert(value===mod(factor*B,M),"anchor identity");counts.anchor++;
     let alt=0n;for(let x=1;x<p;x++)alt=mod(alt+(x%2===0?-1n:1n)*chi(x),M);
     alt=mod(alt*inverse(2n,M),M);
     assert(alt===mod((2n*chi(2)-1n)*B,M),"alternating anchor");counts.altAnchor++;
   }
   assert(sum===H,"relative class-number valuation");counts.classNumber++;
   assert(2*sum<=2*p);counts.branchBudget++; if(H>0)data.push([p,H]);
 }
 // Finite model for projected marked scalar lifting defect. Dloc is represented
 // by a finite character group, and all annihilators use its perfect pairing.
 // The image of A0 is a submodule of A1; DP is nested in DW. Compare the
 // cardinality of the scalar cokernel with the intersection quotient.
 for(const p of [2,3,5]){
  const m=p*p,points=Array.from({length:m*m},(_,i)=>[i%m,Math.floor(i/m)]);
  const key=x=>x[0]+m*x[1], add=(x,y)=>[mod(BigInt(x[0]+y[0]),BigInt(m)),mod(BigInt(x[1]+y[1]),BigInt(m))].map(Number);
  const sum=(X,Y)=>{const S=new Set();for(const x of X)for(const y of Y)S.add(key(add(x,y)));return [...S].map(i=>points[i])};
  const subgroup=g=>{let s=new Set();for(let i=0;i<m;i++)s.add(key([(g[0]*i)%m,(g[1]*i)%m]));return [...s].map(i=>points[i])};
  const dot=(x,y)=>(x[0]*y[0]+x[1]*y[1])%m;
  const ann=X=>points.filter(y=>X.every(x=>dot(x,y)===0));
  const gens=[[1,0],[0,1],[1,1],[p,0],[0,p],[p,p],[1,p]];
  for(const a of gens)for(const b of gens)for(const c of gens.slice(0,4)){
   const A0=subgroup(a), A1=sum(A0,subgroup(b)), DP=subgroup(c), z=[0,1], DW=sum(DP,subgroup(z));
   const S=sum(A0,DP), T=sum(A1,DP), U=sum(A0,DW);
   const g=X=>new Set(ann(X).map(y=>dot(z,y))).size;
   const us=new Set(U.map(key));
   assert(g(S)*S.length===g(T)*T.filter(x=>us.has(key(x))).length,"projected defect");counts.selmer++;
  }
 }
 for(const p of [3,5,7,11,37,101])for(let L of [4,10,19,32,63,100,211,509])for(let R=1;R<=3;R++){
   const mod0=(p-1)*p**R, W=Array.from({length:L+1},(_,i)=>L+i).filter(k=>k>=4&&k%2===0);
   for(let residue=0;residue<Math.min(mod0,30);residue++)assert(W.filter(k=>k%mod0===residue).length<=Math.floor(L/mod0)+1);
   counts.window++;
 }
 return {counts,data};
}
const res=run();console.log(JSON.stringify(res));console.log("total",Object.values(res.counts).reduce((a,b)=>a+b,0));
