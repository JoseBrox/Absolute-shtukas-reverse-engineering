// RA226–228: finite linear/valuation diagnostics, not a syntomic computation.
// node research/relative-addition-geometry/check_e36_target_torsion.js
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 let schedules=0,coeff=0,span=0,chain=0,relative=0,primitive=0;
 // Dimension of a span over F5 by elimination, no assumptions about
 // linear independence of the W-relation columns.
 function rank(cols,n){
  let piv=new Map();
  for(let col of cols){
   let a=Int8Array.from(col);
   for(let i=0;i<n;i++){
    let x=a[i];if(!x)continue;
    let p=piv.get(i);
    if(p){for(let j=i;j<n;j++)a[j]=(a[j]-x*p[j]+20)%5;}
    else{let t=1;while(t*x%5!==1)t++;for(let j=i;j<n;j++)a[j]=a[j]*t%5;piv.set(i,a);break;}
   }
  }return piv.size;
 }
 for(let h of [5,25])for(let v of [1,2,5]){
  let m=h*v,d=m-v;
  // S = F5[r]/r^(hv); actual unit V may be absorbed into the basis.
  let J=[],W=[],WR=[];
  for(let j=v;j<m;j++)for(let q=0;q<2;q++){
    let a=new Int8Array(2*m);a[q*m+j]=1;J.push(a)
  }
  for(let j=0;j<m;j++){
    let a=new Int8Array(2*m);
    if(j+v<m)a[j+v]=1;
    if(j+v-1<m)a[m+j+v-1]=v%5;
    W.push(a);
    if(j>=v)WR.push(a);
  }
  let rJ=rank(J,2*m),rW=rank(W,2*m),rSum=rank(J.concat(W),2*m),rWR=rank(WR,2*m);
  ok(rJ===2*d,"two-coordinate J");ok(rJ+rW-rSum===d,"kernel length");
  ok(rSum-rW===d,"image length");
  ok(rank(J.concat(WR),2*m)===rJ,"actual Kummer-null subgroup");
  ok(rWR===(v===5?m-2*v:m-2*v+1),"actual Kummer-null image length");
  ok(d-rWR===(v===5?v:v-1),"shortfall");
  span+=6;
  for(let j=0;j<m;j++){
   // v A_V - r A_r is the W functional. At v=5 use A_r.
   const a=W[j];
   for(let q=0;q<m;q++){
    const f=v===5?a[m+q]:(v*a[q]-(q?a[m+q-1]:0)+25)%5;
    ok(f===0,"W quotient functional");span++;
   }
  }
 }
 for(let n=3;n<=8;n++){
  let M=5**n;
  for(let N1=2;N1<n;N1++)for(let N2=1;N2<N1;N2++){
   let G=5**(n-N2),h=5**(n-N1),k=5**(N1-N2),L2=5**N2,L1=5**N1;
   ok(G===h*k&&L1===k*L2,"strict pair");schedules++;
   for(let v of [1,2,5]){
    ok(G*v<=M&&h*v<=M/k,"low contact");schedules++;
    let b=h*v,a=G*v;
    // Basis cycle s_g=q_T-(g/Z)q_Z; n_g dlog -> Z*s_g.
    // Exact equality of scalar exponents in d(q_R).
    ok(a===v+(G-1)*v && b===v+(h-1)*v,"loop annihilator");chain++;
    ok(k%5===0&&(G/5)%k===0&&(G/5)===k*(h/5),"coefficient inclusions");coeff++;
    ok(a-v<M&&b-v<M&&b<=M*(N1-N2),"exponent and strict map");relative++;
    for(let d of [1,2,3,4]){
     // Q_G red_k vs [T^h] and inclusion from h; DS correction maps
     // modulo G, with actual coefficient scalar G/5.
     ok((G/5*d)%k===0,"primitive correction reduction");
     ok((k*(h/5)*d-G/5*d)%G===0,"primitive correction square");
     primitive+=2;
    }
    const aR=v%5===0?Infinity:v-1;
    ok(v<b&&((v===5&&aR===Infinity)||(v!==5&&aR<v)),"target residual depth");relative++;
   }
  }
 }
 return {schedules,coeff,span,chain,relative,primitive,total:schedules+coeff+span+chain+relative+primitive}
}
console.log(JSON.stringify(verify()));
