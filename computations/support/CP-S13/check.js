function run(){
 const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 const cnt={extrema:0,fractionalEntries:0,composition:0,tensor:0,grouping:0,refinement:0,crossOrder:0,actualCosts:0,mixedJump:0,targetBoundary:0,sectorUnits:0,absoluteTests:0,finiteColon:0};
 const mod=(a,h)=>(a%h+h)%h;
 const A=(s,h)=>Math.floor(s*(h-1)/h);
 const B=(s,h)=>Math.ceil(s*(h-1)/h);
 for(let h=1;h<=18;h++)for(let s=0;s<=5;s++)for(let t=0;t<=5;t++){
  let min=Infinity,max=-Infinity;
  for(let a=0;a<=s*(h-1);a++)for(let b=0;b<=t*(h-1);b++){
   let E=(a-b+mod(b-a,h))/h;
   assert(E===Math.ceil((a-b)/h),"signed Hom exponent");
   assert(-A(t,h)<=E&&E<=B(s,h),"directional bounds");
   min=Math.min(min,E);max=Math.max(max,E);cnt.extrema++;
  }
  assert(min===-A(t,h)&&max===B(s,h),"sharp extrema");
 }
 // Actual homogeneous component-generator arithmetic. A monomial is r^x U^y.
 // U^q is an invariant unit, q=M/h; r^M=p. This tests the grades and
 // exact residual-ideal exponents, not the numerical monic radicands.
 const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
 const neg=a=>[-a[0],-a[1]];
 const sum=a=>a.reduce((x,y)=>x+y,0);
 const total=a=>a.reduce(plus,[0,0]);
 function gen(c,M,h){c=mod(c,M);return [c%h,Math.floor(c/h)]}
 function tupleMap(X,Y,M,h){
  const u=total(X.map(x=>gen(-x,M,h))),v=total(Y.map(x=>gen(-x,M,h)));
  const w=gen(sum(X)-sum(Y),M,h),out=plus(plus(u,w),neg(v));
  let E=Math.ceil((sum(X.map(x=>mod(-x,h)))-sum(Y.map(x=>mod(-x,h))))/h);
  assert(mod(out[0]+h*out[1],M)===0,"map coefficient invariant");
  assert(out[0]===h*E&&mod(out[1]+E,M/h)===0,"exact residual Cartier ideal");
  cnt.fractionalEntries++;
  return {out,w,E};
 }
 for(let p of [2,3,5,7])for(let n=1;n<=4;n++){
  let M=p**n;
  for(let j=0;j<=n;j++){
   let h=p**j;
   for(let a=0;a<90;a++){
    let X=Array.from({length:a%6},(_,i)=>mod((a+1)*(i+5)+i*i,M));
    let Y=Array.from({length:(a*3+1)%7},(_,i)=>mod(a*(2*i+1)+7*i+1,M));
    let Z=Array.from({length:(a*5+2)%5},(_,i)=>mod((a+3)*(i+1)-i*i,M));
    const xy=tupleMap(X,Y,M,h),yz=tupleMap(Y,Z,M,h),xz=tupleMap(X,Z,M,h);
    // Exact comparison of a composite generator with the direct generator:
    // their ratio is a regular invariant scalar times a unit.
    const extra=plus(plus(xy.w,yz.w),neg(xz.w));
    assert(mod(extra[0]+h*extra[1],M)===0&&extra[0]>=0&&extra[0]%h===0,"composition factor");
    assert(xy.E+yz.E===xz.E+extra[0]/h,"composition depth");
    const l=plus(xy.out,yz.out),r=plus(xz.out,extra);
    assert(l[0]===r[0]&&l[1]===r[1],"composition literal monomial equality");
    cnt.composition++;
    const yz2=tupleMap(Y,Z,M,h);
    const all=tupleMap([...X,...Y],[...Y,...Z],M,h);
    const tf=plus(plus(xy.w,yz2.w),neg(all.w));
    assert(xy.E+yz2.E===all.E+tf[0]/h,"tensor degree carry");cnt.tensor++;
    const rxs=X.map(x=>mod(-x,h)),d=sum(rxs),midx=Math.floor(X.length/2);
    const d1=sum(rxs.slice(0,midx)),d2=sum(rxs.slice(midx));
    assert(Math.floor(d/h)===Math.floor(d1/h)+Math.floor(d2/h)+Math.floor((d1%h+d2%h)/h),"grouping tensor carry");
    cnt.grouping++;
    for(const f of [2,3,5]){
     const inherited=tupleMap(X.map(x=>f*x),Y.map(y=>f*y),M*f,h*f);
     assert(inherited.E===xy.E&&inherited.out[0]===f*xy.out[0]&&inherited.out[1]===xy.out[1],"inherited refinement");
     cnt.refinement++;
    }
   }
   for(let s=0;s<=16;s++){
    for(let i=0;i<=j;i++){
     let hs=p**i,q=h/hs;
     assert(q*A(s,h)>=A(s,hs)&&q*B(s,h)>=B(s,hs),"cross-order ideal inclusion");
     cnt.crossOrder++;
    }
    const aa=Math.ceil(h*A(s,h)/M),bb=Math.ceil(h*B(s,h)/M);
    assert(aa*M>=h*A(s,h)&&bb*M>=h*B(s,h),"original base clearing");
    assert(aa===0||(aa-1)*M<h*A(s,h),"sharp forward base exponent");
    assert(bb===0||(bb-1)*M<h*B(s,h),"sharp reverse base exponent");
    cnt.actualCosts++;
   }
  }
 }
 // Exact unequal short torsion jump comparison on the root chart.
 for(let m=2;m<=20;m++)for(let j1=1;j1<m;j1++)for(let j2=j1;j2<m;j2++){
  for(let r1=0;r1<m;r1++)for(let r2=0;r2<m;r2++){
   // Choose the first factor as discrete native pivot.
   let a1=Math.ceil((j1-r1)/m),a2=Math.ceil((j2-r2)/m);
   assert((a1===0||a1===1)&&(a2===0||a2===1),"coarse residue length");
   let rel=r2+m*a2-j2;
   assert(rel===mod(r2-j2,m)&&j2+rel===m*a2+r2,"graded chain map");
   if(a1&&a2){
    for(let J=0;J<=1;J++){
     let exponent=r1+r2+J*(m-j2);
     let residue=mod(r1+r2-J*j2,m);
     assert(mod(exponent,m)===residue,"target grade");
     assert(exponent>=0,"integrality");
     if(exponent<j1)assert(residue===exponent&&residue<j1,"nonzero short block");
     cnt.mixedJump++;
    }
   }else{
    // At least one coarse short factor is zero, so native homology alone
    // remains; each native invariant block is either zero or one residue.
    assert(a1===0||a2===0,"vanishing coarse factor");cnt.mixedJump++;
   }
  }
 }
 const vp=(x,p)=>{if(x===0)return Infinity;let n=0;x=Math.abs(x);while(x%p===0){x/=p;n++}return n};
 const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r};
 const fact=n=>{let r=1;for(let i=1;i<=n;i++)r*=i;return r};
 // Root-depth + unit exponent representation of the actual monomial
 // Hodge coordinates. Scalar p factors are represented by r^M; V is kept
 // as a separate unit variable. Common eta_j includes U^-1 and is not
 // approximated or evaluated by this diagnostic.
 const mul=(x,y)=>[x[0]+y[0],x[1]+y[1]];
 const div=(x,y)=>[x[0]-y[0],x[1]-y[1]];
 const same=(x,y)=>x[0]===y[0]&&x[1]===y[1];
 for(let n=3;n<=8;n++)for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){
  let M=5**n,h=5**(n-N1),G=5**(n-N2),s=N1-N2,k=5**s,L2=5**N2;
  for(let v of new Set([1,2,5,L2,Math.max(1,L2-1),Math.min(10,L2)])){
   let z=[v,1],bh=[h*v,h],aG=[G*v,G];
   assert(bh[0]<=M&&bh[0]<=M*s&&aG[0]<=M,"low contact divisibilities");
   for(let P=s;P<=n;P++){
    const c=[M*P,0],five=[M,0],kr=[M*s,0];
    const gamma=div(five,[(h-1)*v,h-1]);
    assert(gamma[0]>=0,"genuine target negative loop depth");
    assert(same(div(mul(bh,gamma),five),z),"order-five target boundary coefficient");
    const raw=mul(div(c,bh),z);
    assert(raw[0]>=0&&same(div(mul(bh,raw),c),z),"relative integral path boundary");
    const srcRaw=mul(div(c,kr),z);
    assert(same(mul(div(kr,bh),srcRaw),raw),"strict path triangular coordinate");
    assert(z[0]<bh[0]&&z[0]+M>=bh[0],"exact order five");
    assert(same(div(mul(c,div(five,bh)),five),div(c,bh)),"coefficient inclusion");
    cnt.targetBoundary++;
    let xr=[M*vp(v,5)+v-1,1];
    let absRaw=mul(div(c,bh),xr);
    assert(absRaw[0]>=0&&same(div(mul(bh,absRaw),c),xr),"absolute path boundary");
    assert((xr[0]<bh[0])===(v%5!==0),"absolute nonzero range");
    if(v%5!==0)assert(xr[0]===v-1&&xr[0]<v&&xr[0]+M>=bh[0],"thin absolute layer");
    // All loop-product boundaries have depth at least v, with possible
    // base-derivative term M r^(M-1)/c killed in the quotient.
    assert(M*(n-P)+M-1>=bh[0],"absolute base derivative vanishes");
    cnt.absoluteTests++;
   }
   for(let ell=1;ell<=22;ell++)if(ell%5)for(let j=1;j<=4;j++){
    const scalar=choose(4,j)*(2*ell)**(4-j)*j*fact(j-1)*4**j;
    const den=4**(j-1)*fact(j-1);
    assert(scalar%5!==0&&den%5!==0&&scalar%den===0,"actual sector unit normalization");
    cnt.sectorUnits++;
   }
  }
 }
 // Independent finite cyclic DVR tests of the exact cycle/colon ideal used
 // in the norm-loop versus arbitrary Hodge-cycle depth comparison.
 for(let p of [2,3,5])for(let w=1;w<= (p===5?4:6);w++)
 for(let b=1;b<=w;b++)for(let v=1;v<b;v++){
  const q=p**w,B=p**b,Z=p**v;
  let all=0,loop=0,images=new Set();
  for(let x=0;x<q;x++)if(B*x%q===0){all++;if(x%p**(w-b+v)===0){loop++;images.add((B*x/q)%B)}}
  assert(all===p**b&&loop===p**(b-v)&&images.size===p**(b-v),"finite raw loop image");
  for(let y of images)assert(y%Z===0,"loop boundary thin layer");
  cnt.finiteColon++;
 }
 return {method:"exact integer arithmetic: component-generator/carry identities, actual root-depth and sector units, finite cyclic DVR proxies. No syntomic or higher-gauge computation, no kernel replay",counts:cnt,total:Object.values(cnt).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(run(),null,2));
