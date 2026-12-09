"use strict";
// Exact arithmetic checks for the stated algebraic identities, not cohomology computations.
function runChecks() {
  function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
  function bin(n,j){if(j<0||j>n)return 0n;let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n+1-i)/BigInt(i);return v}
  function fact(n){let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a}
  function vp(a,p){if(!a)throw Error("zero valuation");let i=0;while(a%p===0n){a/=p;i++}return i}
  function assert(x,msg){if(!x)throw Error(msg)}
  let boundary=0,stencils=0,logs=0,support=0,sym=0,digits=0;
  const xi=[[0n,1n,-1n],[-1n,0n,1n],[1n,-1n,0n]];
  for(let c=2n;c<=160n;c++)for(let a=1n;2n*a<=c;a++){
    let b=c-a;if(gcd(a,b)!==1n)continue;let v=[a,b,-c];
    for(let i=0;i<3;i++)for(let j=0;j<3;j++){
      for(let r=0;r<3;r++)assert(v[i]*xi[j][r]-xi[j][i]*v[r]===v[j]*xi[i][r],"marked difference projection");
      // Numerator with common denominator 3*v_i for projection of standard label g_j.
      let h=[0,1,2].map(r=>3n*v[i]*(r===j?1n:0n)-v[i]-(3n*(i===j?1n:0n)-1n)*v[r]);
      assert(h[i]===0n&&h.reduce((x,y)=>x+y,0n)===0n,"boundary vanishing");
      boundary++;
    }
  }
  for(let k=2;k<=16;k+=2)for(let start=-5;start<=5;start++){
    for(let r=0;r<=k+1;r++){
      let total=0n;for(let j=0;j<=k+1;j++) total+=((-1n)**BigInt(k+1-j))*bin(k+1,j)*BigInt(start+j)**BigInt(r);
      assert(total===(r===k+1?fact(k+1):0n),"stencil");stencils++;
    }
  }
  let L=1n;for(let n=1n;n<=39n;n+=2n)L=L*n/gcd(L,n);
  for(let p0 of [2,3,5,7,11,13,17,19,23,29,31,37,43]){
    let p=BigInt(p0);
    for(let k of [2,4,6,8,10,12])for(let d=1;d<=6;d++){
      let t=p**BigInt(d),N=0n;
      for(let n=1n;n<=39n;n+=2n){
        let s=0n;for(let j=1n;j<=n;j++)if(n%j===0n)s+=j**BigInt(k+1);
        N+=s*t**n*(L/n);
      }
      assert(vp(N,p)-vp(L,p)===d,"AP35 finite logarithmic sum");logs++;
    }
  }
  for(let r=1;r<=8;r++)for(let s of [1,2]){
    let m=2n**BigInt(r),h=m**BigInt(s),components=m**BigInt(2-s);
    assert(components*(24n*h)===24n*m*m,"full support");
    assert(24n*(h-1n)+(components-1n)*24n*h===24n*(m*m-1n),"support kernel");
    // Monomial kernel of reduction at the identity.
    let ker=0n;for(let i=0n;i<24n*h;i++)if(i>=24n)ker++;
    assert(ker===24n*(h-1n),"identity truncation");support++;
  }
  // G^* in degree one has a unimodular left shear of diag(m,m,1).
  // For monomials with a+b+c=k, direct expansion of (m*x)^a(m*y)^b(z+v1*x+v2*y)^c
  // has coefficients m^(a+b)*binomial(c,i)*binomial(c-i,j)*v1^i*v2^j.
  // Check column content and the inverse unimodular shear on each monomial.
  for(let k=1;k<=12;k++)for(let m of [2n,4n,8n,16n,27n]){
    let exp=0;
    for(let a=0;a<=k;a++)for(let b=0;b<=k-a;b++){
      let c=k-a-b,base=m**BigInt(a+b),g=0n;
      for(let i=0;i<=c;i++)for(let j=0;j<=c-i;j++){
        let coeff=base*bin(c,i)*bin(c-i,j)*2n**BigInt(i)*3n**BigInt(j);g=gcd(g,coeff)
      }
      assert(g===base,"column content");exp+=a+b;sym++;
    }
    assert(exp===k*(k+1)*(k+2)/3,"det exponent");
  }
  // A205's stable hyperplane after removing c_2 is F_2^3, digit map
  // (c_1,c_3,c_4) -> (c_4,c_4,c_1). Every 2-plane has nonzero image.
  for(let normal=1;normal<8;normal++){
    let img=new Set;
    for(let v=0;v<8;v++){
      let par=0;for(let b=0;b<3;b++)par^=((v>>b)&1)*((normal>>b)&1);
      if(!par){let c1=v&1,c4=(v>>2)&1;img.add(3*c4+4*c1)}
    }
    assert(img.size>=2,"A205 digit rank on 2-plane");digits++;
  }
  return {boundary,stencils,logs,support,sym,digits};
}
console.log(JSON.stringify(runChecks()));
