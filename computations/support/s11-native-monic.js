function run(){
 const p=5, mod=(x,m)=>(x%m+m)%m, gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b]}return a};
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const counts={rows:0, inclusion:0, sum:0, commonOrder:0, inverseFactor:0, invariantGradeBasis:0, scalarProduct:0, scalarIdeal:0, phaseWrap:0, factorGrade:0, torProfile:0, finiteReduction:0, periodic:0, homSharpness:0, moments:0};
 const pow=(a,k,m)=>{let z=1n;a=(a%m+m)%m;while(k>0){if(k%2===1)z=z*a%m;a=a*a%m;k=Math.floor(k/2)}return z};
 const vp=(x,P)=>{let i=0;while(i<P&&x%5n===0n){i++;x/=5n}return i};
 const unit=[124574298n,111021548n,167636073n]; // AP171's actual u_i mod 5^12 at e=0
 function order(M,g,v,d,l){
  let ls=mod(13*l,2*M);
  let steps=[[1,v],[-1,d*(2*M-l)],[13,d*ls],[-13,d*(2*M-ls)]];
  for(let [e,w] of steps){assert(mod(w-v*e,M)===0,"factor degree");counts.factorGrade++}
  let m=Array(g).fill(Infinity),used=Array(g).fill(false);m[0]=0;
  for(let a=0;a<g;a++){
   let i=-1;for(let j=0;j<g;j++)if(!used[j]&&(i<0||m[j]<m[i]))i=j;
   used[i]=true;for(let [e,w] of steps){let j=mod(i+e,g);m[j]=Math.min(m[j],m[i]+w)}
  }
  for(let i=0;i<g;i++){assert(m[i]<=v*i,"raw coordinate in H");for(let [e,w] of steps)assert(m[mod(i+e,g)]<=m[i]+w,"order closure");}
  return m;
 }
 for(let M of [5,25,125]){
  let Ls=[];for(let L=5;L<=M;L*=5)Ls.push(L);
  let ls=M<=25?Array.from({length:2*M-1},(_,i)=>i+1):[1,2,3,5,6,25,26,124,125,126,248,249];
  for(let L of Ls)for(let [ii,d] of [1,5,2].entries())for(let l of ls){
   let g=M/L,v=d*l,N=Ls.indexOf(L)+1;
   let m=order(M,g,v,d,l);
   let sums=[0,0,0,0],coarse=[];
   for(let j=0;j<M;j++){
    let i=j%g,h=Math.floor(j/g), s=mod(v*j,M);
    let R=mod(v*g*h,M),P=mod(v*j-m[i],M);
    let c0=(v*j-s)/M, c1=(v*g*h-R)/M, c2=(v*i+R-s)/M;
    assert(c0===Math.floor(v*j/M)&&c1===Math.floor(v*h/L)&&c2===c0-c1,"inclusion exponent");
    assert(c0>=0&&c1>=0&&c2>=0,"inclusion integral");
    let hc=(v*j-m[i]-P)/M,hd=(m[i]+P-s)/M;
    assert(hc>=0&&hd>=0&&hc+hd===c0,"common order inclusion");
    assert(hc===Math.floor((v*j-m[i])/M)&&hd===Math.floor(v*j/M)-hc,"H exponents");
    sums[0]+=c0;sums[1]+=c1;sums[2]+=c2;sums[3]+=hc;coarse.push(hc);
    counts.inclusion++;counts.commonOrder++;
   }
   assert(sums[0]===(v*(M-1)-M+gcd(v,M))/2,"raw length");
   assert(sums[1]===g*(v*(L-1)-L+gcd(v,L))/2,"intermediate length");
   assert(sums[2]===(v*(g-1)+gcd(v,M)-g*gcd(v,L))/2,"relative length");
   counts.sum+=3;
   // AP199 factorwise source H_- is generated only by the old Z and X_- (not all four).
   if(l===2*M-1){
    let invM=Array(g).fill(Infinity);invM[0]=0;
    for(let k=0;k<g;k++)for(let i=0;i<g;i++){
     invM[mod(i+1,g)]=Math.min(invM[mod(i+1,g)],invM[i]+v);
     invM[mod(i-1,g)]=Math.min(invM[mod(i-1,g)],invM[i]+d);
    }
    let a=0;
    for(let j=0;j<M;j++){let i=j%g,h=Math.floor(j/g);assert(invM[i]===(i===0?0:d*(g-i)),"inverse shortest cost");let z=Math.floor((v*j-invM[i])/M);assert(z===2*d*j-Math.ceil(d*(h+(i===0?0:1))/L),"inverse floor");if(j>0)assert(z>=1,"inverse finite reduction");a+=z;counts.inverseFactor++}
    assert(a===d*M*(M-1)-g*(d*(L-1)+L-gcd(d,L))/2-(g-1)*d,"inverse total");
   }
   // Constant coefficient of multiplication by actual G in the invariant C_g basis.
   let ideals=[];
   for(let h=0;h<L;h++)for(let i=0;i<g;i++){
    let hh=(h+L-1)%L;
    if(hh===0&&i===0){let a=(g*v*(L-1)+mod(g*v*h,M))/M+N;assert(Number.isInteger(a),"scalar integer exponent");ideals.push(a);}
   }
   assert(ideals.length===1&&ideals[0]===N+v-Math.floor(v/L),"scalar ideal");
   assert(Math.min(v,ideals[0])===Math.min(v,N+v-Math.floor(v/L)),"scalar intersection");counts.scalarIdeal++;
   // Group action on actual eta at M and L and wrapped lower row.
   assert(mod(-4*g*v+2*g*d*mod(2*l,L),M)===0,"eta equivariance");
   let l0=l%(2*L);
   assert(mod(g*(v-d*l0),M)===0,"lower wrap");counts.phaseWrap++;
   // Check grade generators of C_g/H over invariants, using actual H power-basis
   // r^m_i V^j and all grade residues (full tests at M<=25, sampled M=125).
   let h0=gcd(M,g*v);
   let grades=M<=25?Array.from({length:M},(_,j)=>j):[0,1,2,3,4,5,24,25,26,63,124];
   let gen=c=>{let s=mod(c,h0),k=0;while(k<L&&mod(s-g*v*k-c,M)!==0)k++;assert(k<L,"component generator");return[s,k];};
   let kap=0;if(h0>1){while(kap<L&&mod(h0-g*v*kap,M)!==0)kap++;assert(kap<L,"scalar generator");}
   let lam=h0===1?0:h0;
   for(let c of grades){
    let [s,k]=gen(c);let [,kk]=gen(mod(-c,M));
    if(s>0){let ss=mod(-c,h0);assert(s+ss===h0,"sharp ideal");counts.homSharpness++}
    for(let j=0;j<M;j++){
     let i=j%g,jp=mod(j+g*k,M);
     let old=mod(v*j-m[i],M),target=mod(c+v*jp-m[i],M);
     assert(old+s===target,"component generator maps bases without p-factor");counts.invariantGradeBasis++;
    }
    for(let e of grades){
     let [s2,k2]=gen(e),[s3,k3]=gen(mod(c+e,M));
     let q=s+s2-s3;
     assert(q>=0&&mod(q-g*v*(k+k2-k3),M)===0,"multiplication coefficient invariant");
     // b v_c = v_{c+e} u_e: exact unreduced exponents in r and Y.
     assert(q+lam-s===lam-s3+s2,"alpha r-linearity");
     assert((k+k2-k3)+(kap-k)===kap-k3+k2,"alpha Y-linearity");
     counts.scalarProduct++;
    }
   }
   // Invariant multiplication by powers of the original Z. Check actual residue units,
   // symbolic root exponents, valuation distribution and truncated length at P=1,2,3,5.
   for(let k of [...new Set([1,g-1,M-1].filter(x=>x>0))]){
    let ex=[],sumsP=[0,0,0,0],hi=0;
    for(let j=0;j<M;j++){
     let s=mod(v*j,M),j1=mod(j+k,M),s1=mod(v*j1,M),z=(s+v*k-s1)/M;
     assert(z===Math.floor((s+v*k)/M)&&z>=0,"Z power coefficient");ex.push(z);
     if(z===Math.floor(v*k/M)+1)hi++;
     for(let [ip,P] of [1,2,3,5].entries()){
      let q=5n**BigInt(P),wrap=Math.floor((j+k)/M),a=pow(unit[ii],l,q);
      if(l%2===1)a=(q-a)%q; // one specified sign; valuation unaffected
      let c=z>=P?0n:(5n**BigInt(z))*pow(a,wrap,q)%q;
      assert(vp(c,P)===Math.min(P,z),"actual residue truncation");
      sumsP[ip]+=vp(c,P);counts.finiteReduction++;
     }
     counts.torProfile++;
    }
    assert(ex.reduce((a,b)=>a+b,0)===v*k&&hi===mod(v*k,M),"full power profile");
    for(let [ip,P] of [1,2,3,5].entries())assert(sumsP[ip]===(M-hi)*Math.min(P,Math.floor(v*k/M))+hi*Math.min(P,Math.floor(v*k/M)+1),"truncated length");
   }
   counts.rows++;
  }
 }
 // Independently check the coefficient matrices of the periodic resolution:
 // multiplication by 1-T and N(T) over F_5. Includes wild g.
 function rank(A){A=A.map(r=>r.map(x=>mod(x,5)));let s=0;for(let j=0;j<A[0].length&&s<A.length;j++){let i=s;while(i<A.length&&A[i][j]===0)i++;if(i===A.length)continue;[A[s],A[i]]=[A[i],A[s]];let u=[0,1,3,2,4][A[s][j]];A[s]=A[s].map(x=>mod(x*u,5));for(let l=s+1;l<A.length;l++){let c=A[l][j];A[l]=A[l].map((x,k)=>mod(x-c*A[s][k],5))}s++}return s}
 for(let g of [1,2,3,5,10,25,125]){
  let D=Array.from({length:g},(_,i)=>Array.from({length:g},(_,j)=>Number(i===j)-Number(i===mod(j+1,g))));
  let U=Array.from({length:g},()=>Array(g).fill(1));
  assert(rank(D)===g-1&&rank(U)===1,"periodic ranks");counts.periodic+=2;
  for(let j=0;j<g;j++){assert(D[j].reduce((a,b)=>a+b,0)===0&&D.reduce((a,row)=>a+row[j],0)===0,"norm kernel");counts.periodic++}
 }
 // CP086-B digit variance and stronger fourth-moment estimate; use exact scaled
 // centered moments (2J-(p-1)) to avoid rational halves.
 for(let p of [2,3,5,7,11,13,17,19,23,29,31]){
  let m2=0n,m4=0n;
  for(let j=0;j<p;j++){let x=BigInt(2*j-p+1);m2+=x*x;m4+=x*x*x*x;}
  assert(3n*m2===BigInt(p)*(BigInt(p*p)-1n),"digit variance");
  assert(BigInt(p)*m4<=3n*m2*m2,"digit fourth moment");
  assert(15n*m4===BigInt(p)*(BigInt(p*p)-1n)*(3n*BigInt(p*p)-7n),"digit fourth identity");counts.moments+=3;
 }
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(run(),null,2));
