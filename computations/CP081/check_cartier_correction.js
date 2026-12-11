function checkCartier(){
 const mod=(a,m)=>(a%m+m)%m;
 const ok=(b,s)=>{if(!b)throw Error(s)};
 let cases=0,assoc=0,profile=[];
 // On the rank-two relation complex use the actual exponents in a DVR.
 // The synthetic arithmetic model uses uniformizer 2; only valuations matter.
 for(let [p,M,n] of [[3,3,1],[3,9,2],[5,5,1],[5,25,2],[5,125,3],[7,7,1],[7,49,2]]){
  for(let v=1;v<=20;v++){
   let N=M*v,mu=M*n,modulus=2n**BigInt(N),u=2n**BigInt(mu),b=2n**BigInt(v);
   let h0=Math.min(v,Math.max(n,Math.ceil(2*n-v/M)));
   let hfound=-1;
   for(let h=0;h<=v;h++){
    let rhs=mod(2n**BigInt(M*h),modulus);
    if(!rhs){hfound=h;break}
    if(rhs%u!==0n)continue;
    let x=rhs/u,by=mod(b*x,modulus),d=2n**BigInt(Math.min(mu,N));
    if(by%d===0n){hfound=h;break}
    // Corrections of x are divisible by 2^(N-mu), strictly higher valuation
    // than x, so they cannot remove this nondivisible leading term.
    ok(N>mu&&N-mu> M*h-mu,"leading correction");
   }
   ok(hfound===h0,"exact class order");cases++;
   if(p===5&&n<=2&&[1,5,2].includes(v))profile.push({M,n,v,exponent:h0});
  }
 }
 // Test the explicit multiplicative correction in square-zero quotient
 // over synthetic B=Z, b=2, a=3. This is not a gauge computation.
 for(let M=2;M<=5;M++){
  let b=2n,a=3n,N=b**BigInt(M);
  const basis=Array.from({length:M*M},(_,i)=>[Math.floor(i/M),i%M]);
  // Pair product: S-part and f coefficient of the square-zero thickening.
  function mon(x,y){
   let i=x[0]+y[0],j=x[1]+y[1],e=Math.floor(j/M),q=j%M;
   let A=Array(M*M).fill(0n),C=A.slice();
   for(let [z,c] of (e?[[i,1n],[i+1,-b]]:[[i,1n]])){
    let m=Math.floor(z/M),k=z%M,idx=k*M+q;ok(m<=1,"one wrap");
    A[idx]+=c*(m?a:1n);if(m)C[idx]+=c;
   }
   return [A,C.map(v=>mod(v,N))];
  }
  let P=basis.map(x=>basis.map(y=>mon(x,y)));
  // Verify Hochschild cocycle identity for section defect in J=S/(b^M).
  for(let i=0;i<basis.length;i++)for(let j=0;j<basis.length;j++)for(let k=0;k<basis.length;k++){
   let [ij,di]=P[i][j],[jk,dj]=P[j][k],z=Array(M*M).fill(0n);
   for(let l=0;l<basis.length;l++)for(let h=0;h<basis.length;h++)
    z[h]+=ij[l]*P[l][k][1][h]+di[l]*P[l][k][0][h]-jk[l]*P[i][l][1][h]-dj[l]*P[i][l][0][h];
   ok(z.every(v=>mod(v,N)===0n),"Hochschild defect");assoc++;
  }
 }
 return {cases,assoc,profile};
}
console.log(JSON.stringify(checkCartier(),null,2));
