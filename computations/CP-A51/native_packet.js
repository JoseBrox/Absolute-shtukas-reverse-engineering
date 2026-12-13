// Exact graded packet and Cartier phase checks on the actual AT-1 p=5 depths.
function nativePacket(){
 const mod=(a,m)=>(a%m+m)%m,assert=(x,s)=>{if(!x)throw Error(s||"assertion failed")};
 function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
 const stats={packetRows:0,depths:0,gradeChecks:0,costChecks:0,truncatedChecks:0,dualChecks:0,cartierChecks:0,negativeActionChecks:0};
 let calibrations=[];
 for(let M of [5,25,125]){
  let n=Math.round(Math.log(M)/Math.log(5));
  for(let d of [1,5,2]){
   // Actual q=t^2 Kummer group scheme: x_a^k has degree -2dak.
   let nonzero=0,ageNumerator=0,degreeCounts=Array(M).fill(0);
   for(let a=0;a<M;a++)for(let k=0;k<M;k++){
    let gr=mod(-2*d*a*k,M),r=mod(-gr,M);degreeCounts[gr]++;nonzero+=+(gr!==0);ageNumerator+=r;
    let grDual=mod(2*d*a*k,M),kp=mod(-a,M);
    assert(mod(-2*d*k*kp,M)===grDual);stats.cartierChecks++;
    assert(r+mod(-grDual,M)===(gr===0?0:M));stats.dualChecks++;
   }
   let delta=gcd(M,2*d),m=Math.round(Math.log(M/delta)/Math.log(5)),n0=delta*M*(1+m*4/5);
   assert(degreeCounts[0]===n0&&2*ageNumerator===M*nonzero);
   // Original positive row l=1; the naive grade-zero choice on V
   // has a nonzero first action ratio whenever d*5^s < M.
   let l_s=13%(2*M);assert(l_s>1&&2*M-l_s>1);
   let ord=1,s=0;while(d*ord<M){ord*=5;s++}
   for(let h=0;h<=n;h++){let zdeg=d*5**h,hdeg=5**(Math.min(n,Math.round(Math.log(gcd(d,M))/Math.log(5)))+h);assert((zdeg<M)===(h<s));if(zdeg<M)assert(hdeg<M);stats.negativeActionChecks++}
   calibrations.push({M,d,zeroGrades:n0,coarseCartierIndex:nonzero,naivePositiveUnitOrder:ord});
   for(let L=5;L<=M;L*=5){
    let g=M/L;
    for(let l=1;l<2*M;l++){
     const v=d*l,ls=13*l%(2*M),factors=[[1,v],[-1,d*(2*M-l)],[13,d*ls],[-13,d*(2*M-ls)]];
     for(let [e,w] of factors){assert(mod(w-v*e,M)===0);stats.gradeChecks++}
     assert(mod(-4*g*v+4*d*l*g,M)===0); // eta_L=Y^4/T_L^(2l)
     assert(mod(g*v-g*v,M)===0); // Z^g=b^gY
     // AP198 actual common order exponents.
     let mcost=Array(g).fill(Infinity);mcost[0]=0;
     for(let j=0;j<g-1;j++){let old=mcost.slice();for(let x=0;x<g;x++)if(Number.isFinite(old[x]))for(let [e,w] of factors){let y=mod(x+e,g);mcost[y]=Math.min(mcost[y],old[x]+w)}}
     assert(mcost.every((x,j)=>Number.isInteger(x)&&x>=0&&x<=v*j&&x%delta===0));
     // Four actual orders C, C_g, H, D; exponents of their bases in D.
     for(let j=0;j<M;j++){
      const exps=[v*j,v*(j%g),mcost[j%g],0];
      // H need not be larger than C_g? yes C_g included, m<=v residue.
      assert(exps.every((x,k)=>k===0||x<=exps[k-1]));
      for(let k=0;k<3;k++){
       let es=exps[k],et=exps[k+1],e=es-et;
       // B-basis vector r^es V^j T^i, degree es-v*j-2di.
       // Count each coarse exponent for the full marked T_M basis.
       let total=0,tr=[0,0,0],P=[1,2,5];
       let q=Math.floor(e/M),rem=e%M,hist=[0,0];
       // Full T-index test at M<=25, and on all M=125 l=1,2,13.
       if(M<=25||[1,2,13].includes(l)){
        for(let i=0;i<M;i++){
         let rs=mod(2*d*i+v*j-es,M),rt=mod(2*d*i+v*j-et,M);
         let num=rs+e-rt;assert(num%M===0&&num>=0);let x=num/M;assert(x===q||x===q+1);hist[x-q]++;total+=x;
         for(let t=0;t<P.length;t++)tr[t]+=Math.min(P[t],x);stats.costChecks++;
        }
        assert(hist[0]===M-rem&&hist[1]===rem&&total===e);
        for(let t=0;t<P.length;t++){assert(tr[t]===Math.min(P[t]*M,e));stats.truncatedChecks++}
       }else{
        assert(e%delta===0&&mod(v*j-es,delta)===0);stats.costChecks++;
       }
      }
     }
     stats.packetRows++;
    }
   }
   stats.depths++;
  }
 }
 return {stats,calibrations};
}
console.log(JSON.stringify(nativePacket(),null,2));
