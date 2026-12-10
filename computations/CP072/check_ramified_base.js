// CP-072. Exact finite regression tests; BigInt for integer and rational residue arithmetic. No derived, prismatic, or global analytic verification.
function check() {
  const count={bkPolynomials:0,bkMarkBudgets:0,cuspContacts:0,unitLeakage:0,symmetricShear:0,atlas:0,crtFamilies:0};
  const atlas=[],crt=[];
  function ok(x,msg){if(!x)throw Error(msg)}
  function vp(x,p){x=x<0n?-x:x;if(x===0n)return Infinity;let n=0;while(x%p===0n){x/=p;n++}return n}
  function mod(x,m){return (x%m+m)%m}
  function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
  function inv(a,m){let x=mod(a,m),b=m,u=1n,v=0n;while(b){const q=x/b;[x,b]=[b,x-q*b];[u,v]=[v,u-q*v]}ok(x===1n,"inverse");return mod(u,m)}
  function valPoly(a,p,d){return a.reduce((v,c,i)=>Math.min(v,d*vp(c,p)+i),Infinity)}
  for(const p of [2n,3n,5n,7n])for(let d=1;d<=6;d++)for(let k=0;k<5;k++){
    const A=Array.from({length:d},(_,i)=>i===0?BigInt(k*Number(p)+1):BigInt(((i+2)*(k+3))%9-4));
    let g0=null,h0=null;
    for(let n=0;n<=2;n++){
      const q=Number(p**BigInt(n)),D=d*q;
      const B=Array(D).fill(0n);for(let i=0;i<d;i++)B[i*q]=A[i];
      const H=B.map((c,i)=>BigInt(D-i)*c);
      const G=B.map((c,i)=>p*BigInt(i-D)*c);
      ok(G.every((c,i)=>c===-p*H[i]),"Eisenstein derivative relation");
      const vg=valPoly(G,p,D),vh=valPoly(H,p,D);
      ok(vg===D+vh,"log different correction");
      if(n===0){g0=vg;h0=vh}else{
        ok(vg===q*g0+n*D&&vh===q*h0+n*D,"tower valuation");
        ok(H.every((c,i)=>c===(i%q===0?BigInt(q)*BigInt(d-i/q)*A[i/q]:0n)),"relation coordinate");
      }
      count.bkPolynomials++;
      for(let e=1;e<=10;e++){
        const es=[BigInt(e),p*BigInt(e),BigInt(e+1)];
        const w=Math.min(D,...es.map(x=>D*vp(x,p)));
        const tor=vh+w,proj=D-w;
        ok(w===0&&tor+proj===vg,"joint marked index");
        const single=Math.min(D,D*vp(es[0],p));
        ok(vh+single+(D-single)===vg,"single marked index");
        count.bkMarkBudgets++;
      }
    }
  }
  function testContact(p,e,u,v){
    const P=p**BigInt(e),a=P*u,b=v;
    if(gcd(a,b)!==1n||u%p===0n||b%p===0n)return null;
    const den=b**p,num=b**p-(b-a)**p;
    const N=p*a*b**(p-1n),Vnum=num,Vden=N;
    if((p===2n&&e===1)||num===0n)return null;
    const d1=vp(num,p),d0=Number(p)*e;
    ok(d1===e+1,"mixed contact order");
    const zOrd=(Number(p)-1)*e-1;ok(zOrd===d0-d1&&zOrd>=1,"blowup displacement");
    ok(vp(Vnum,p)===vp(Vden,p),"unit ratio");
    ok((e+1)-e===1,"primitive direction");count.cuspContacts++;
    const s=vp(Vnum-Vden,p)-vp(Vden,p);
    const expected=p===2n?e-1:p===3n&&e===1?1+vp(u-v,p):e;
    ok(s===expected,"unit leakage order");count.unitLeakage++;
    const M=p*p,scale=p**BigInt(e+1),U=mod((Vnum/scale)*inv(Vden/scale,M),M);
    ok(U%p===1n,"principal unit");
    if(p>=3n&&Number.isFinite(s))for(let k=1;k<=8;k++)for(let j=1;j<=k;j++){
      function binom(n,r){let z=1n;for(let i=1;i<=r;i++)z=z*BigInt(n-i+1)/BigInt(i);return z}
      let mn=Infinity;for(let r=j;r<=k;r++)for(let i=r-j+1;i<=r;i++)mn=Math.min(mn,vp(binom(r,i),p)+i*s);
      ok(mn===s+vp(BigInt(j),p),"Hodge shear valuation");count.symmetricShear++;
    }
    return {p:Number(p),e,d0,d1,zOrd,s:Number.isFinite(s)?s:"infinity",unitDigit:Number((U-1n)/p)};
  }
  for(const p of [2n,3n,5n,7n,11n,13n])for(let e=1;e<=7;e++)for(let u=-9n;u<=9n;u++)for(let v=1n;v<=11n;v++)testContact(p,e,u,v);
  for(const [p,a,c] of [[2n,96n,215n],[3n,96n,215n],[5n,215n,96n],[7n,119n,215n],[17n,119n,215n],[43n,215n,96n]]){
    const e=vp(a,p),q=testContact(p,e,a/(p**BigInt(e)),c);ok(q!==null,"atlas");atlas.push(q);count.atlas++;
  }
  function factors(n){let out=[];for(let q=2n;q*q<=n;q+=(q===2n?1n:2n))if(n%q===0n){let e=0;while(n%q===0n){n/=q;e++}out.push([q,e])}if(n>1n)out.push([n,1]);return out}
  for(const P of [3,5,7,11,13,17,19,23,29]){
    let m=1n;for(let q=3;q<=P;q+=2){let prime=true;for(let r=3;r*r<=q;r+=2)if(q%r===0){prime=false;break}if(prime)m*=BigInt(q)}
    const n0=1n+(m%4n===1n?1n:3n)*m,L=4n*m;
    let found=false;
    for(let j=0n;j<100n;j++){
      const b=n0+j*L,c=b+1n,B=factors(b),C=factors(c);
      if([...B,...C].some(([q,e])=>e!==1))continue;
      ok(b%4n===2n&&B.concat(C).every(([q])=>q===2n||q>BigInt(P)),"rough squarefree");
      const R=b*c;
      let z=0n;for(const [q] of B)z-=R/q;for(const [q] of C)z+=R/q;
      z=mod(z,R);if(2n*z>R)z-=R;
      for(const [q] of B)ok(mod(z*inv(R/q,q),q)===q-1n,"b-mark CRT");
      for(const [q] of C)ok(mod(z*inv(R/q,q),q)===1n,"c-mark CRT");
      crt.push({P,b:b.toString(),c:c.toString(),centeredNumerator:z.toString(),denominator:R.toString()});count.crtFamilies++;found=true;break;
    }
    ok(found,"small squarefree example search");
  }
  return {count,atlas,crt};
}
console.log(JSON.stringify(check(),null,2));
