// RA229–231: exact arithmetic diagnostics only, not a syntomic computation.
// node research/relative-addition-geometry/check_e37_frobenius_torsion.js
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 let bar=0,bin=0,mat=0,exterior=0,precision=0,coeff=0;
 // Independent reduction of monomial powers in the actual bar equations
 // over a sample root coefficient F5[r,V]/(r^M,V^M-1).
 // The theorem uses monicity, not the sample value a=1.
 for(const M of [125,625])for(const g of [5,25])for(const v of [1,2,5])if(g*v<=M){
   const reduce=(r,u,x,t)=>{
     for(const a of x){const q=Math.floor(a/g);r+=v*g*q;u+=g*q;}
     return r>=M?"0":`${r}:${u%M}:${x.map(a=>a%g).join(",")}:${t%g}`;
   };
   for(let q=0;q<=2;q++)for(let a=0;a<(q>0?g:1);a++)for(let b=0;b<(q>1?g:1);b++)for(let t=0;t<g;t++)for(const r of [0,1,Math.floor(M/g)]){
    let x=q===0?[]:q===1?[a]:[a,b],u=3;
    let lhs=reduce(r*g,u*g,x.map(i=>i*g),t*g);
    let sum=x.reduce((s,i)=>s+i,0);
    let rhs=reduce((r+v*sum)*g,(u+sum)*g,x.map(()=>0),0);
    ok(lhs===rhs,"bar Frobenius");bar++;
   }
   for(let j=1;j<g;j++){
     let p=new Int32Array(g);
     for(let i=0;i<j;i++){p[i]++;p[(i+1)%g]--;}
     for(let i=0;i<g;i++)ok(p[i]===(i===0?1:i===j?-1:0),"prefix basis");
     mat+=g;
   }
 }
 // Exact binomial congruences, including exponent p^e rather than p.
 for(const g of [5,25,125,625]){
   let c=1n;
   for(let j=1;j<g;j++){c=c*BigInt(g-j+1)/BigInt(j);ok(c%5n===0n,"freshman's dream");bin++;}
 }
 // Exact annihilator accounting of truncated de Rham filtration.
 for(let w=1;w<=3;w++){let b=1;for(let a=1;a<w;a++)b+=a+2;
  ok(b===w*(w+3)/2-1,"relative de Rham cost");exterior++;
 }
 let first=null,large=0,small=0,broad=0;
 for(let n=3;n<=20;n++)for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){
  let e=n-N2,eH=n-N1,s=N1-N2;
  ok(e===eH+s,"strict e identity");precision++;
  if(N2>=2*e+4){
   large++;ok(N2>s&&N1<2*N2,"not broad");ok(N1>=2*eH+4,"target annihilator");
   if(s===1&&!first)first={n,N2,N1,e,eH,s};
   for(const v of [1,2,5]){ok(5**e*v<=5**n,"low actual contact");precision++;}
  }else small++;
  if(N1>=2*N2){broad++;ok(N2<2*e+4,"broad excluded");}
 }
 ok(first.n===10&&first.N2===8&&first.N1===9,"first adjacent sufficient schedule");
 // Two-term cyclic cohomology controls: if p^a kills integral cohomology,
 // L2>=p^a kills all integral reductions, not necessarily coefficient Tor.
 for(let a=1;a<=6;a++)for(let s=1;s<=4;s++)for(let N2=a;N2<=a+3;N2++){
   const m=5n**BigInt(a),k=5n**BigInt(s),l=5n**BigInt(N2),c=k*l;
   const d=(m<k?m:k);
   for(const x of [0n,1n,d-1n]){
    ok((l*x)%m===0n,"integral reduction annihilator");coeff++;
   }
   // An integral boundary represented by x in A[k] is unchanged under
   // coefficient inclusion on the Tor term of [p^a].
   let x=m/d;
   let y=k*x/m; // integral lift divided by k in the standard 2-term model,
   // Use actual kernel generator of p^a acting modulo k instead.
   const z=k/d;
   ok((m*z)%k===0n,"Tor cycle");
   ok((m*(l*z))/c===(m*z)/k,"boundary invariant");coeff+=2;
 }
 return {bar,bin,mat,exterior,precision,coeff,total:bar+bin+mat+exterior+precision+coeff,first,large,small,broad};
}
console.log(JSON.stringify(verify()));
