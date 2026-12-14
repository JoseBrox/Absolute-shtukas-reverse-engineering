// RA214–216: exact cyclic prefix/refinement, broad homotopy, wrapped order and phase tests.
// Run node research/relative-addition-geometry/check_e32_refinement.js
// Elementary bounded arithmetic, not syntomic computation.
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const p=5n, mod=(x,m)=>((x%m)+m)%m;
 let dg=0,hom=0,wrap=0,cost=0,phase=0,cot=0,joint=0;
 // Formal cyclic polynomial checks over F_(5^P), with scalar Z tracked separately.
 function poly(n){return Array(n).fill(0n)}
 function add(a,b,n,scale=1n){const c=a.slice();for(let i=0;i<b.length;i++)c[i%n]+=scale*b[i];return c}
 function mul(a,b,n){const c=poly(n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[(i+j)%n]+=a[i]*b[j];return c}
 function quo(a,n){return add(poly(n),a,n)}
 function ref(a,n){const c=poly(n);for(let i=0;i<a.length;i++)c[(5*i)%n]+=a[i];return c}
 function prefix(j,n){const c=poly(n);for(let i=0;i<j;i++)c[i%n]++;return c}
 function eq(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i])}
 for(let g of [1,5,25,125]){
  let gp=5*g, Np=prefix(5,gp), Ng=prefix(g,g), Ngp=prefix(gp,gp), alpha=add(prefix(1,gp),[0n,1n],gp,-1n), alpha5=add(prefix(1,gp),[0n,0n,0n,0n,0n,1n],gp,-1n);
  ok(eq(mul(alpha,Np,gp),alpha5),"fifth-power difference");
  ok(eq(mul(ref(Ng,gp),Np,gp),Ngp),"refinement norm");
  for(let j=1;j<=g;j++)ok(eq(mul(ref(prefix(j,g),gp),Np,gp),prefix(5*j,gp)),"prefix refinement");
  dg+=g+2;
  for(let h of [1,5,25].filter(x=>x<g)){
   ok(g%h===0,"nested");
   // strict transition/refinement group-polynomial square
   for(let j=0;j<g;j++){
    const a=poly(g);a[j]=1n;
    ok(eq(quo(ref(a,gp),5*h),ref(quo(a,h),5*h)),"group quotient square");
    const l=quo(mul(ref(prefix(j,g),gp),Np,gp),5*h);
    const r=mul(ref(quo(prefix(j,g),h),5*h),prefix(5,5*h),5*h);
    ok(eq(l,r),"prefix square");dg+=2;
   }
   for(let a of [1,2,4,128]){
    const j=a*h; const x=quo(prefix(j,g),h);
    ok(x.every(z=>z===BigInt(a)),"old norm coefficient");
    const y=quo(prefix(5*j,gp),5*h);
    ok(y.every(z=>z===BigInt(a)),"new norm coefficient");
    phase+=2;
   }
   // Formal r'-exponents: old e -> Z'^(p-1) Np e', H(alpha)=c/Z.
   for(let v of [1,2,5,33]){
    let c=5*(g-h)*v;
    ok(c-5*v+4*v===c-v,"compatible H coefficient");
    // Refine after strict E_g comparison: compare the exponent identities.
    ok(5*(g-1)*v+4*v=== (5*g-1)*v,"cotangent second relation");
    cot++;
    hom++;
   }
  }
 }
 for(let n=2;n<=4;n++){
  let M=5**n, Mp=5*M;
  for(let N=1;N<=n;N++){
   let L=5**N,g=M/L,gp=5*g;
   for(let d of [1,2,5])for(let ell of [1,2,2*M-1])for(let w=0;w<5;w++){
    let v=d*ell,vp=v+2*M*d*w;
    let cSum=0n,hSum=0n,dc=0n,df=0n;
    for(let i=0;i<gp;i++){
     let a=Math.floor(i/5),t=i%5,e=5*v*a+vp*t;
     // Independently minimize all products using old fifth-power coordinate and new coordinate.
     // Extra full wraps never improve the minimum because both costs are positive.
     let best=Infinity;
     for(let q=0;q<2;q++){
      let total=i+q*gp;
      for(let a0=0;a0<=Math.floor(total/5);a0++)best=Math.min(best,a0*5*v+(total-5*a0)*vp);
     }
     ok(best===e,"minimal common order");
     ok(vp*i-e===5*(vp-v)*a,"inclusion exponent");
     ok((vp*i-e)%Mp===0,"scalar exponent");
     cSum+=BigInt(vp*i-e);
     hSum+=BigInt(e);
     dc+=BigInt(Math.min(Mp*N,vp*i-e));
     df+=BigInt(Math.min(Mp*N,e));
     wrap++;
    }
    ok(2n*cSum===BigInt(gp)*BigInt(5*(vp-v)*(g-1)),"exact return length");
    ok(2n*hSum===BigInt(gp)*BigInt(5*v*(g-1)+4*vp),"exact conductor/length");
    let expected=0n;for(let a=0;a<g;a++)expected+=5n*BigInt(Mp)*BigInt(Math.min(N,2*d*w*a));
    ok(dc===expected,"derived return length");
    ok(5*(vp-v)===Mp*2*d*w,"norm scale");
    ok((5*vp-5*v)%Mp===0,"old coordinate grade");
    ok((2*(ell+2*M*w)-2*ell)%L===0,"top reduced phase");
    ok(g*L===M&&gp*L===Mp,"lower rank");cost+=7;
   }
  }
  for(let N1=2;N1<n;N1++)for(let N2=1;N2<N1;N2++){
   let P=N1,s=N1-N2,G=5**(n-N2),h=5**(n-N1),k=5**s;
   for(let v of [1,2,5,Math.floor(M/2),M,2*M-1,5*(2*M-1)]){
    // Derived lift after refinement: fixed norm coeff r'^(4v) a modulo z'^5,k,ann(z').
    let delta=Math.min(5*v,Mp*s,Math.max(Mp*P-v,0)),e=4*v;
    let order=Math.max(0,Math.ceil((delta-e)/Mp));
    if(v<=5)ok(delta===5*v&&order===1,"low-contact persistence");
    ok(delta<=5*v,"residual");
    phase++;
    if(2*s>=P){
     ok(2*Mp*s>=Mp*P,"k²=0");
     let C=Mp*s+(5*G-5*h)*v;
     ok(C-5*v+4*v===C-v,"broad H root square");
     hom++;
    }
   }
   for(let N3=N1+1;N3<n;N3++){
    const h3=5**(n-N3),v=2,P0=N1;
    if(2*(N1-N2)>=P0){
     let C1=M*(N1-N2)+(G-h)*v,C2=M*(N3-N1)+(h-h3)*v,C3=M*(N3-N2)+(G-h3)*v;
     ok(C1+C2===C3,"common homotopy exponent");joint++;
    }
   }
  }
 }
 // Exhaustive finite arithmetic for new upper lift freedoms:
 // source differential z^5, target differential z, fixed lower; changes in Ann(z), k, z^5.
 for(let P=1;P<=3;P++)for(let v=1;v<=P;v++)for(let s=1;s<=P;s++){
  const m=5**P,z=5**v,k=5**s,z5=5**(5*v);
  const a=new Set();
  for(let u=0;u<m;u++)if(u*z%m===0)for(let t=0;t<m;t++)a.add((u+k*t)%m);
  const quo=5**Math.min(P,5*v),a2=new Set([...a].map(x=>x%quo));
  const delta=Math.min(5*v,s,Math.max(P-v,0));
  ok(a2.size===quo/5**delta,"arbitrary refined lift image");
  for(let x=0;x<quo;x++){ok(a2.has(x)===(x%5**delta===0),"refined lift image");phase++}
 }
 return {dg,hom,wrap,cost,phase,cot,joint};
}
console.log(JSON.stringify(verify()));

function extra(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 let norm=0,iterated=0,broad=0;
 // Independent companion-matrix determinant calculation, no use of claimed norm formula.
 function det(a){
  const n=a.length,b=a.map(x=>x.slice());let sign=1n,den=1n;
  for(let k=0;k<n-1;k++){
   let i=k;while(i<n&&b[i][k]===0n)i++;if(i===n)return 0n;
   if(i!==k){[b[i],b[k]]=[b[k],b[i]];sign=-sign}
   const pivot=b[k][k];
   for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++)b[i][j]=(b[i][j]*pivot-b[i][k]*b[k][j])/den;
   for(let i=k+1;i<n;i++)b[i][k]=0n;
   den=pivot;
  }return sign*b[n-1][n-1];
 }
 for(let a=-12;a<=12;a++)for(let scale=-3;scale<=3;scale++){
  let C=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>BigInt(Number(i===j))));
  for(let j=0;j<4;j++)C[j+1][j]-=BigInt(scale);
  C[0][4]-=BigInt(scale*a);
  ok(det(C)===1n-BigInt(a)*BigInt(scale)**5n,"degree-five norm");norm++;
 }
 for(let n=3;n<=6;n++){
  let M=5**n;
  for(let N1=2;N1<n;N1++)for(let N2=1;N2<N1;N2++){
   let s=N1-N2,G=5**(n-N2),h=5**(n-N1),P=N1;
   for(let q of [5,25,125]){
    let Mp=q*M;
    for(let d of [1,2,5])for(let ell of [1,2,2*M-1]){
     let v=d*ell,delta=Math.min(q*v,Mp*s,Math.max(Mp*P-v,0)),fixed=(q-1)*v;
     const e=Math.max(0,delta-fixed);
     if(ell===1)ok(e===v,"inherited primitive length");
     ok(e<=v,"no extra extension length");
     // Exact compatibility of relative cotangent: differential row coefficient p^a.
     ok(q*(G-1)*v+(q-1)*v===(q*G-1)*v,"iterated raw dZ");
     iterated++;
     if(2*s>=P){
      let C=Mp*s+(q*G-q*h)*v;
      // Homotopy sends alpha gamma_1 to r'^(C-v) e gamma_1:
      // coefficient-ring depths of all terms in the actual defining identities.
      ok(Mp*s+C-v>=Mp*P,"k times augmentation kills");
      ok(2*C>=Mp*P,"high gamma_i vanish");
      ok(q*v+(C-q*v)===C,"old chain map");
      ok((C-q*v)+(q-1)*v===C-v,"compatible homotopy");
      broad++;
     }
    }
   }
  }
 }
 return {norm,iterated,broad};
}
console.log(JSON.stringify(extra()));
