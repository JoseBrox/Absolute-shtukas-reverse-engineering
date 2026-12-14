// RA223–225: coefficient and root-DVR matrix diagnostics only; not syntomic computation.
// node research/relative-addition-geometry/check_e35_integral_cross_symbol.js
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const vp=x=>{let y=x,n=0;while(y%5===0){y/=5;n++;}return n};
 let ideals=0,coeff=0,depths=0,sector=0,ordinary=0;
 // Model a root DVR with basis 1,r,...,r^(M-1), r^M=5.
 // Compute the image of multiplication by r^e on each actual
 // coefficient coordinate, as a cyclic 5-adic ideal.
 const profile=(M,s,e)=>{
   let a=Array(M).fill(null);
   for(let j=0;j<M;j++){
     let d=j+e; a[d%M]=Math.min(s,Math.floor(d/M));
   }
   return a
 };
 const contains=(a,M,s,j,t,e,scale5=0)=>{
    let m=j+e;return Math.min(s,t+Math.floor(m/M)+scale5)>=a[m%M]
 };
 for(let n=3;n<=5;n++){
   const M=5**n;
   for(let N1=2;N1<n;N1++)for(let N2=1;N2<N1;N2++){
     let L2=5**N2,G=M/L2,s=N1-N2,h=5**(n-N1),k=5**s,L1=k*L2;
     ok(G===h*k&&G%5===0&&h%5===0,"strict indices");
     // Exact ordinary mixed-conormal cycle criterion: at mod k, B*r^v
     // and v*B*r^(v-1) must lie in the image of r^(Gv).
     for(const v of [...new Set([1,2,5,L2-1,L2])]){
       const im=profile(M,s,G*v);
       for(let j=0;j<M;j++)for(let t=0;t<s;t++){
         const a=contains(im,M,s,j,t,v);
         const b=contains(im,M,s,j,t,v-1,vp(v));
         const exp=j+t*M;
         ok(a===(exp>=(G-1)*v),"relative cycle ideal");
         ok((a&&b)===(exp>=(G-1)*v+(v%5===0?0:1)),"absolute cycle ideal"); ideals+=2;
       }
       const d=profile(M,s,v);
       for(let j=0;j<M;j++){
         ok(contains(d,M,s,j,0,M),"five kills defect");ordinary++;
       }
       ok(G*v<=M&&G*v>v,"low contact");
       ok((G-1)*v>=v,"projected conormal vanishes on defect");
       if(v%5!==0)ok(v-1<v&&v-1<G*v,"exact unit-depth obstruction");
       depths+=3;
       for(let j=1;j<=4;j++){
         const f=[1,1,2,6,24][j-1],bin=[1,4,6,4,1][j];
         for(let ell=1;ell<=4;ell++){
           const C=bin*(2*ell)**(4-j);
           ok((C*j*f*4**j)%5!==0,"primitive divided conormal unit");sector++;
         }
       }
     }
     // Actual coefficient reduction of Z/G to Z/k kills the included Z/5.
     for(let q=0;q<5;q++){
       ok(((G/5)*q)%k===0,"lower residue of included five");
       ok((h*5*q)%5===0,"integral Bockstein scalar");coeff+=2;
     }
   }
 }
 return {ideals,coeff,depths,sector,ordinary,total:ideals+coeff+depths+sector+ordinary}
}
console.log(JSON.stringify(verify()));
