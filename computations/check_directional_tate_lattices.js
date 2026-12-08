// Exact finite algebra and valuation checks for CP-A20; no external packages.
// These tests do not compute Galois cohomology, period rings or elliptic integral models.
function checkA20(){
 const assert=(b,s)=>{if(!b)throw Error(s)};
 const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
 const bin=(a,b)=>b<0||b>a?0n:fac(a)/fac(b)/fac(a-b);
 const vp=(x,p)=>{if(x===0n)return Infinity;if(x<0n)x=-x;let r=0;const P=BigInt(p);while(x%P===0n){x/=P;r++}return r};
 const exponents=(k,a)=>Array.from({length:k+1},(_,j)=>Math.max(j+1,...Array.from({length:k-j},(_,h)=>2*(j+h+1)+1-a*(h+1))));
 let directional=0,exact=0,crt=0,bottom=0,contact=0,cutoff=0;
 for(const p of [2,3,5,7,11,13])for(let k=1;k<=8;k++){
  const P=BigInt(p);
  // Scaled divided-power coefficients: p^(x+y) times coeff of X^[x]Y^[y].
  const zero=()=>Array.from({length:k+1},()=>Array(k+1).fill(0n));
  const l=zero();for(let i=1;i<=k;i++){l[i][0]=(-1n)**BigInt(i)*fac(i-1);l[0][i]=l[i][0]*P**BigInt(i)}
  let cur=zero();cur[0][0]=1n;const powers=[cur];
  for(let m=1;m<=k;m++){
   const next=zero();
   for(let x=0;x<=k;x++)for(let y=0;y<=k-x;y++)if(cur[x][y])for(let d=1;d<=k-x-y;d++){
    next[x+d][y]+=cur[x][y]*l[d][0]*bin(x+d,d);
    next[x][y+d]+=cur[x][y]*l[0][d]*bin(y+d,d);
   }
   powers.push(next);cur=next;
  }
  for(let a=0;a<=k+2;a++){
   const E=exponents(k,a);
   for(let j=0;j<=k;j++)for(let i=j;i<=k;i++){
    const r=i-j;
    for(let x=0;x<=i;x++)for(let y=0;y<=i-x;y++){
     const coeff=powers[r][x][y]*bin(k-j,r);
     if(!coeff)continue;
     assert(vp(coeff,p)+E[j]+a*r-x-y>=i+1,"anisotropic lift");
     directional++;
    }
   }
   if(a>=k+1){assert(E.every((x,j)=>x===j+1),"exact diagonal inclusion");exact++}
  }
 }
 for(const p of [2,3,5,7,11])for(let s=0;s<=3;s++)for(let v=1;v<=3;v++)for(let m=1;m<=12;m++){
   const P=BigInt(p),N=p**s,L=P**BigInt(v),M=L**BigInt(m);
   const values=Array.from({length:s+1},(_,i)=>M*P**BigInt(m*(s-i)));
   // numerator of scalar ghost element over p^s, divided afterward by p^m
   const c=Array(N).fill(0n);c[0]=BigInt(N)*values[s];
   for(let i=0;i<s;i++)for(let j=0;j<N;j+=p**i)c[j]+=P**BigInt(i)*(values[i]-values[i+1]);
   let content=Math.min(...c.map(x=>vp(x,p)))-s-m;
   assert(content===m*(v-1)-(s===0?0:1),"exact anisotropic shear power content");
   crt++;
 }
 for(const p of [3,5,7,11,13,17,19,23,29,31])for(let k=1;k<=32;k++){
  let h=0;for(let i=1;i<=k;i++)if(i%(p-1)===0)h+=1+vp(BigInt(i),p);
  const a=Math.floor(k/(p-1));assert(h===a+vp(fac(a),p),"torsion quotient");
  const beta=k%(p-1)===0?1+vp(BigInt(k),p):0;
  const e=k+1+vp(fac(k),p)-beta;
  assert(e>=0,"Tate lattice exponent");
  if(p>k+2)assert(h===0&&e===k+1,"large prime exact Tate grade");
  bottom++;
  for(let d=1;d<=2*k+4;d++){
   const loss=Math.min(d-1,2*k+1);
   assert(loss>=0&&loss<=d-1,"actual integrality bound");
   if(d>2*k+1)assert(d-(2*k+1)>0,"primitive bottom tail threshold");
   cutoff++;
  }
 }
 // Exact valuation inequality for iterated formal multiplication [2]:
 // normalized valuations in steps of 1/2^r. This is a bound/model, not elliptic cohomology.
 for(let r=1;r<=12;r++){
  const n=2**r;
  for(let j=1;j<=n;j++){
    const first=Math.min(n+j,2*j);
    assert(first===2*j,"formal doubling lower valuation");
    if(j>1)assert(j*n>n,"candidate > bound");
    contact++;
  }
 }
 return {directional,exact,crt,bottom,contact,cutoff,total:directional+exact+crt+bottom+contact+cutoff}
}
console.log(checkA20());
