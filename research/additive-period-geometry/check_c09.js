function run() {
  const cnt={root_labels:0,distribution:0,smoothing:0,partition:0,series:0,detector_valuations:0,polylog_transition:0};
  const assert=(cond,msg)=>{if(!cond)throw Error(msg)};
  const mod=(a,m)=>((a%m)+m)%m;
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a<0n?-a:a};
  const vp=(x,p)=>{if(x===0n)return Infinity;let r=0;while(x%p===0n){x/=p;r++}return r};
  const sigma=(n,k)=>{if(!Number.isInteger(n)||n<1)return 0n;let s=0n;for(let l=1;l<=n;l++)if(n%l===0)s+=BigInt(l)**BigInt(k);return s};
  for(const p of [2,3,5,7,11])for(let r=1;r<=3;r++){
    const M=p**r, C=p===5?13:5;
    const pos=new Set(),neg=new Set();
    for(let i=0;i<M;i++)for(let j=0;j<3;j++){
      pos.add(2*i+1+2*M*j);neg.add(2*M*(j+1)-(2*i+1));
    }
    assert(pos.size===3*M&&neg.size===3*M,"partition cardinality");
    for(let l=1;l<6*M;l+=2){assert(pos.has(l)&&neg.has(l),"odd partition");cnt.partition++}
    for(const a of Array.from({length:M},(_,i)=>2*i+1))for(const e of [0,1]){
      for(const b of [0,1,M-1]){
        for(let j=0;j<3;j++){
          const l=a+2*M*j;
          assert(mod(2*l,M)===mod(2*a,M),"positive top");
          const l2=2*M*(j+1)-a, b2=mod(-b-e,M);
          assert(mod(2*l2,M)===mod(-2*a,M),"negative top");
          assert(mod(4*b2+2*e,M)===mod(-(4*b+2*e),M),"negative bottom");
          cnt.root_labels++;
        }
        const aa=mod(C*a,2*M), bb=mod(C*b+(C-1)*e/2,M);
        assert(aa%2===1&&mod(2*aa,M)===mod(C*2*a,M),"smooth top");
        assert(mod(4*bb+2*e,M)===mod(C*(4*b+2*e),M),"smooth bottom");
        cnt.smoothing++;
        for(let j=0;j<p;j++){
          const liftb=b+j*M;
          assert(mod(4*liftb+2*e,M)===mod(4*b+2*e,M),"root reduction");
          cnt.distribution++;
        }
      }
    }
  }
  for(const k of [2,4,6,8,12,16,20,24]){
    const pow=2n**BigInt(k);
    for(let n=1;n<=120;n++){
      const H2=2n*sigma(n/2,k+1),H4=4n*sigma(n/4,k+1),F=n%2?sigma(n,k+1):0n;
      let plus=0n,minus=0n,iso=0n;
      for(let l=1;l<=n;l++)if(n%l===0){
        const a=BigInt(l)**BigInt(k+1),s=(n/l)%2?-1n:1n;
        if(l%2){plus+=a;minus+=a*s}else{iso+=a*s}
      }
      assert(2n*plus===H2-pow*H4+2n*F,"moving plus");
      assert(2n*minus===H2-pow*H4-2n*F,"moving minus");
      assert(iso===pow*(-H2+H4),"isolated");
      assert(plus+minus+iso===(1n-pow)*H2,"sum");
      for(const [a,eps] of [[plus,1n],[minus,-1n]]){
        assert(2n*(iso-a)-(4n*pow-1n)*H2===-2n*eps*F-6n*pow*H2+3n*pow*H4,"non-isolated exterior");
      }
      cnt.series+=6;
    }
    const N=79;let den=1n;
    for(let n=1;n<=N;n++)den=den*BigInt(n)/gcd(den,BigInt(n));
    for(const p0 of [2,3,5,7,11,13,17,19]){
      const p=BigInt(p0);
      for(const d of [1,2,4,9])for(const u0 of [1,2,3,5,7])if(u0%p0){
        const t=p**BigInt(d)*BigInt(u0);
        let f=0n,h2=0n,h4=0n;
        for(let n=1;n<=N;n++){
          const s=sigma(n,k+1)*den/BigInt(n);
          if(n%2)f+=s*t**BigInt(n);
          h2+=s*t**BigInt(2*n);h4+=s*t**BigInt(4*n);
        }
        const vd=vp(den,p);
        assert(vp(f,p)-vd===d,"F leading");
        assert(vp(h2,p)-vd===2*d,"H2 leading");
        assert(vp(h4,p)-vd===4*d,"H4 leading");
        for(const e of [1n,-1n]){
          const a=-e*f-3n*pow*h2+3n*(pow/2n)*h4;
          assert(vp(a,p)-vd===d,"all-cusp valuation");
          cnt.detector_valuations++;
        }
      }
    }
  }
  for(let n=2;n<=40;n++)for(let j=0;j<n;j++){
    // Falling factorial model e_i^(n)=n!/(n-i)! times a^(n-i)b^i.
    let f=1n,g=1n;
    for(let i=0;i<j+1;i++)f*=BigInt(n-i);
    for(let i=0;i<j+1;i++)g*=BigInt(n-1-i);
    assert(f*BigInt(n-j-1)===BigInt(n)*g,"normalized projection");
    cnt.polylog_transition++;
  }
  return cnt;
}
console.log(JSON.stringify(run(), null, 2));
