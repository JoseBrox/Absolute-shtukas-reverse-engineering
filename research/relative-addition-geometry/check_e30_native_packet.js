// RA208–210: native equivariance, graph conormal and actual AP199 Smith profiles.
// Run node research/relative-addition-geometry/check_e30_native_packet.js
// Exact safe integers on M<=125; BigInt for aggregate profiles.
function check(){
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 const mod=(a,m)=>((a%m)+m)%m;
 let grades=0, transitions=0, profiles=0, coarse=0, conormal=0, exactIdentity=0, uniform=0;
 for(const n of [1,2,3]){
  const M=5**n;
  for(let N=1;N<=n;N++){
   const L=5**N,g=M/L;
   for(const d of [1,5,2]){
    // All actual row grades, including the four smoothed factor coordinates.
    for(let ell=1;ell<2*M;ell++){
     const v=d*ell;
     const Y=mod(-g*v,M), T=mod(-2*d,M), TL=mod(g*T,M);
     assert(mod(Y*L,M)===0,"Y equation");
     assert(mod(4*Y-2*ell*TL,M)===0,"actual phase");
     assert(mod(g*v+Y,M)===0,"Z equation");
     const s=mod(13*ell,2*M);
     for(const [e,w] of [[1,v],[-1,d*(2*M-ell)],[13,d*s],[-13,d*(2*M-s)]]){
      assert(mod(w-e*v,M)===0,"factor grade");
      assert(mod(g*w+e*Y,M)===0,"monic equation"); grades++;
     }
     let ell0=mod(ell,2*L);
     assert(mod(-g*v+g*d*ell0,M)===0,"row mixing grade");
     assert(mod(TL-(-2*d*g),M)===0,"T_L action");transitions++;
    }
    const v=d*(2*M-1), a=v+n-2*d;
    assert(a>=N,"conormal vanishes mod output");
    assert(M*N>=d*g,"middle coefficient multiple of 5^v");
    // Monomial graph identities in r,u,Y,X exponents.
    const Kr=d*(2*M-g), Ku=-2*(g-1), Dr=d*g, Du=2*g;
    assert(M*Kr+L*(g-1)*Dr===M*v,"graph first scale");
    assert(M*Ku+L*(g-1)*Du===0,"graph unit cancellation");
    assert(M-L*(g-1)===L,"graph Y power");
    assert(Kr+(g-1)*d===v,"graph relation");
    assert(Ku+(g-1)*2===0,"graph relation unit"); exactIdentity+=5;
    const min=(x,y)=>Math.min(x,y);
    const lo=M*min(v,a), hi=min(M*v,M*a+d*g);
    let sum=0;
    for(let j=0;j<g;j++){
     let c0=M*a+(j===g-1?d*g:0), c2=M*v;
     let ex=min(c0,c2);
     assert(ex===(j===g-1?hi:lo),"Smith conormal");
     assert(ex>=M*N,"zero mod L");
     sum+=ex; conormal++;
    }
    assert(sum===(g-1)*lo+hi,"length");
    assert(hi>=lo,"scalar contraction");
    for(let P of [N,n,2*n]){
     let raw=0;for(let j=0;j<g;j++)raw+=min(M*P,j===g-1?hi:lo);
     assert(raw===(g-1)*min(M*P,lo)+min(M*P,hi),"derived reduction");
     conormal++;
    }
    // Actual AP199 exponents; no split-point evaluation.
    let E=[];
    for(let j=0;j<M;j++){
      const i=j%g,m=i?d*(g-i):0;
      const e=v*j-m;
      assert(e===d*(2*M*j-g*Math.ceil(j/g)),"exact exponent");
      if(j>0)assert(e-E[j-1]>M,"monotone separated");
      E.push(e);profiles++;
    }
    let rawPos=0n, floorPos=0n, ceilNeg=0n, nonint=0n;
    for(let j=0;j<M;j++)for(let k=0;k<j;k++){
      const x=E[j]-E[k];
      const f=Math.floor(x/M), c=Math.ceil(x/M);
      rawPos+=BigInt(x);floorPos+=BigInt(f);ceilNeg+=BigInt(c);nonint+=BigInt(x%M!==0);
      assert(c-f===Number(x%M!==0),"rounding");
      coarse++;
    }
    let S=0n;
    for(let h=0;h<L;h++)S+=BigInt(h*g+1)*BigInt(M-h*g-1);
    const formula=BigInt(d)*BigInt(M)*BigInt(M*M-1)/3n*BigInt(M)-BigInt(d*g)*S;
    // Division by 3 is exact here since M=5^n.
    assert(rawPos===formula,"exact balanced sum");
    assert(ceilNeg-floorPos===nonint,"rounding sign");
    // Uniform grade from the actual T_1 of character -2.
    for(let z=0;z<M;z++)assert(mod(2*z,M)!==mod(2*(z+1),M),"unit grade step");
    assert(new Set(Array.from({length:M},(_,z)=>mod(2*z,M))).size===M,"uniform grade");
    for(let j of [0,1,M-1])for(let k of [0,1,M-1]){
     let x=E[j]-E[k], s=0;
     for(let q=0;q<M;q++)s+=Math.floor((q+x)/M);
     assert(s===x,"exact averaging");uniform++;
    }
    assert(rawPos*12n>=BigInt(d)*BigInt(M*M)*(4n*BigInt(M*M-1)-3n*BigInt(M)),"cost lower bound");
   }
  }
 }
 return {grades,transitions,profiles,coarse,conormal,exactIdentity,uniform};
}
console.log(JSON.stringify(check()));

function checkPhase(){
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 let phase=0, correlations=0, averaged=0, refinements=0;
 for(const n of [1,2,3]){
  let M=5**n;
  for(let N=1;N<=n;N++){
   let L=5**N,g=M/L;
   for(const d of [1,2,5]){
    const v=d*(2*M-1), a=v+n-2*d;
    let S=0n,P=0n;
    for(let i=1;i<L;i++){
     S+=BigInt(v*g*i);
     for(let j=0;j<i;j++)P+=BigInt(v*g*(i-j));
     phase++;
    }
    assert(2n*S===BigInt(v)*BigInt(M)*BigInt(L-1),"phase multiplication");
    assert(6n*P===BigInt(v)*BigInt(M)*BigInt(L*L-1),"phase End");
    for(let j of [0,g-1])for(let q of [N,n,2*n,Math.ceil(v/2),v,v+n]){
      let h=M*q, x=M*a+(j===g-1?d*g:0), y=M*v;
      let ker=Math.min(h,x,y), im=h-ker, imx=Math.max(0,h-x),imy=Math.max(0,h-y);
      assert(im===Math.max(imx,imy),"joint image");
      assert(imx+imy-im===Math.min(imx,imy),"correlation");
      for(let t of [0,Math.floor(h/2),h]){
       const ht=h-t, k=Math.min(ht,x,y);
       const I=ht-k, i1=Math.max(0,ht-x),i2=Math.max(0,ht-y);
       assert(i1+i2-I===Math.min(i1,i2),"induced filtration");
       correlations++;
      }
    }
    for(let x of [v*g, -v*g, M*a+d*g, v*g*(L-1)]){
      let s=0;for(let j=0;j<M;j++)s+=Math.floor((j+x)/M);
      assert(s===x,"averaged invariant exponents"); averaged++;
    }
    // Same-output refinement M -> 5M with actual shift l -> l+2M j0.
    for(let ell=1;ell<2*M;ell++)for(let j0=0;j0<5;j0++){
      const Mp=5*M, ellp=ell+2*M*j0;
      // r maps to r'^5 and V maps to (V')^5 u^(-2j0).
      assert(((-d*ell*5)-(-d*ellp*5))%Mp===0,"refinement character V");
      assert((-g*d*ell*5-(-(5*g)*d*ellp))%Mp===0,"refinement character Y");
      refinements++;
    }
   }
  }
 }
 return {phase,correlations,averaged,refinements};
}
console.log(JSON.stringify(checkPhase()));
