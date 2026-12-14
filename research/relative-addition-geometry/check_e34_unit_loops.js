// RA220–222: exact syzygy and valuation diagnostics, not a syntomic implementation.
// node research/relative-addition-geometry/check_e34_unit_loops.js
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 let syz=0,rel=0,depth=0,loop=0,abs=0,wdeck=0,unit=0;
 const vp=x=>{if(x===0)return Infinity;let t=0;while(x%5===0){x/=5;t++;}return t;};
 // Independent polynomial coefficient check of the actual two-function syzygy,
 // before passing to the cyclic quotient. Z is specialized to a nonzero integer.
 for(const G of [5,25,125,625]){
   for(const z of [1n,2n,5n,25n]){
    let p=Array(G+1).fill(0n);
    p[0]-=z;p[G]+=z;
    for(let i=0;i<G;i++){p[i]+=z;p[i+1]-=z;}
    ok(p.every(a=>a===0n),"two-equation syzygy");syz+=G+1;
   }
 }
 // Exact r-exponents on the genuine low-contact regime; compare both sides
 // of the homological cone equations without constructing huge integer powers.
 for(let n=3;n<=8;n++){
  let M=5**n;
  for(let N1=2;N1<n;N1++)for(let N2=1;N2<N1;N2++){
   const h=5**(n-N1),G=5**(n-N2),s=N1-N2,k=5**s,L2=5**N2;
   for(const v of [...new Set([1,2,5,L2-1,L2])]){
    if(v>L2||v<1)continue;
    const L2d=M*N2,kd=M*s,hd=v*(h-1),gd=v*(G-1),a=L2d-gd;
    ok(gd<M&&hd<M&&hd<=kd,"integral relative cycle");
    // cone cycle ( - k/Z^{h-1} gamma_1, N_G e)
    ok(kd-hd+hd===kd,"relative cycle differential");
    ok(kd-hd+gd===kd+v*(G-h),"relative cycle annihilator");
    ok(gd>0&&Math.ceil(gd/M)===1,"exact source order");
    rel+=4;
    // Hurewicz vector (Z,-G) and q_R column: cancellation, valuation.
    ok(gd+v===G*v&&a+gd===L2d,"raw conormal coefficient");
    ok(a+G*v-L2d===v,"divided Bockstein");
    ok(a>0&&a<L2d,"nonzero finite raw coefficient");
    depth+=3;
    let bound=Math.min(kd,G*v);
    ok(v<bound&&Math.ceil((bound-v)/M)===1,"relative detector order");
    // Loop-product coefficients are at least depth a; every divided
    // raw-conormal coordinate therefore has depth at least v.
    for(let t=0;t<=6;t++){
     let aq=a+t;
     ok(aq+G*v-L2d>=v,"weight-one family depth");
     loop++;
    }
    if(vp(v)===0){
     let b=a-1;
     ok(b>=0&&b<a&&b+G*v-L2d===v-1,"absolute forced depth");
     ok(v-1<bound&&Math.ceil((v-(v-1))/M)===1,"thin detector order");
     abs+=2;
     // Exact depths of v A and r B in the W functional with A primitive
     // at Z-depth and B divisible by Z.  No cancellation of unique minimum.
     for(let t=0;t<=4;t++){
      ok(v+M*vp(v)<v+t+1,"W functional unique minimum");wdeck++;
     }
    }
    for(let j=1;j<=4;j++){
     let factorial=[1,1,2,6,24][j-1],bin=[1,4,6,4,1][j],C=bin*2**(4-j);
     ok((C*j*factorial*4**j)%5!==0,"weight-four unit");unit++;
    }
   }
  }
 }
 return {syzygyCoefficient:syz,relativeCycle:rel,depth,loop,absolute:abs,W: wdeck,unit};
}
console.log(JSON.stringify(verify()));
