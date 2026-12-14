// Exact CP-C48 algebraic diagnostics; not syntomic computation.
function checkC48() {
  const count={chain_cases:0,chain_identities:0,integral_entries:0,form_smith_entries:0,strict_path_schedules:0,coefficient_depth_cases:0,exterior_charge_cases:0};
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const abs=x=>x<0n?-x:x;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t;}return a||1n}
  function frac(n,d){if(d<0n){n=-n;d=-d;}let g=gcd(n,d);return [n/g,d/g]}
  function vp(x){if(x===0n)throw Error("zero valuation");let k=0;x=abs(x);while(x%5n===0n){x/=5n;k++}return k}
  for(let n=3;n<=4;n++){
    const M=5**n;
    for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){
      for(const v of [1,2,5])for(const eps of [-1,1])for(const g of [M/5**N2,M/5**N1]){
        const L=M/g,D=v*(2*M-1),J=(g-1)*L;
        const zero=()=>new Map();
        function mono(a=1n,b=1n,r=0,z=0,y=0,u=0){
          a=BigInt(a);b=BigInt(b);if(!a)return zero();
          let q=Math.floor(z/g);z-=q*g;r+=q*v*g;y+=q;
          q=Math.floor(y/L);y-=q*L;u+=q;if(eps===-1&&q%2!==0)a=-a;
          q=Math.floor(r/M);r-=q*M;if(q>=0)a*=5n**BigInt(q);else b*=5n**BigInt(-q);
          return new Map([[`${r},${z},${y},${u}`,frac(a,b)]]);
        }
        function add(a,b){const out=new Map(a);for(const [k,[n,d]] of b){const [x,y]=out.get(k)??[0n,1n];let [nn,dd]=frac(x*d+n*y,y*d);if(nn)out.set(k,[nn,dd]);else out.delete(k)}return out}
        function mul(a,b){let out=zero();for(const [k,[x,y]] of a)for(const [l,[z,w]] of b){let e=k.split(",").map(Number),f=l.split(",").map(Number);out=add(out,mono(x*z,y*w,...e.map((t,i)=>t+f[i])))}return out}
        const neg=a=>mul(mono(-1),a);
        const eq=(a,b)=>add(a,neg(b)).size===0;
        function mm(a,b){return a.map(row=>b[0].map((_,j)=>row.reduce((s,x,i)=>add(s,mul(x,b[i][j])),zero())))}
        function meq(a,b,msg){assert(a.length===b.length&&a[0].length===b[0].length,msg);for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++){assert(eq(a[i][j],b[i][j]),msg+" "+i+","+j);count.chain_identities++}}
        const P=(d)=>mono(1,1,M*d);
        const H=(e=1)=>mono(1,1,e*v*(2*M-g),e*(g-1),-e,2*e);
        const z=mono(1,1,0,1), zg=mono(1,1,0,g);
        const gp=mono(g), Mp=mono(M), Lp=mono(L);
        const one=mono(), O=zero(), m=P(D), hm=H(M);
        const alpha=mul(mono(g-1,1,0,-1),H());
        const lam=mul(Mp,H(M-1));
        const uf=mono(J,1,0,-g);
        const a=mono(M*(g-1),1,0,-1);
        const b=mono(g,1,0,g-1),c=mono(1,g-1,0,g),zd=mono(1,g-1,0,1);
        const A=[[lam,one],[O,Mp]];
        const B0=[[b,O,alpha,one],[neg(zg),Lp,neg(H()),O],[O,O,Mp,O],[O,O,O,Mp]];
        const B1=[[a,b,alpha,one],[O,c,O,zd],[O,O,Mp,O],[O,O,O,Mp]];
        const conBasis=[[uf,one,O,O],[mono(-1),O,O,O],[O,O,one,O],[O,O,O,one]];
        const formBasis=[[one,O,O,O],[neg(zd),one,O,O],[O,O,one,O],[O,O,O,one]];
        const IF=[[hm,O],[O,O],[O,one],[O,O]], Iform=[[alpha,O],[O,O],[O,one],[O,O]];
        const IF0=[[mul(uf,hm),O],[neg(hm),O],[O,one],[O,O]], Iform0=[[alpha,O],[neg(H()),O],[O,one],[O,O]];
        const ma=mono(1,g-1,M*D-v*(2*M-g),2-g,1,-2);
        const mh=mul(m,H(-M));
        const maG=mul(mono(-g*(g-1),1,0,-1),ma);
        const maM=mul(mono(g-1,M),ma);
        const RF=[[mh,O,O,O],[O,O,m,O]], Rform=[[ma,maG,O,maM],[O,O,m,O]];
        meq(mm(B0,conBasis),mm(formBasis,B1),"basis");
        meq(mm(conBasis,IF),IF0,"conormal substitution");
        meq(mm(formBasis,Iform),Iform0,"form substitution");
        meq(mm(B0,IF0),mm(Iform0,A),"ambient forward chain");
        meq(mm(B1,IF),mm(Iform,A),"new forward chain");
        meq(mm(Rform,B1),mm(A,RF),"reverse chain");
        meq(mm(RF,IF),[[m,O],[O,m]],"conormal return");
        meq(mm(Rform,Iform),[[m,O],[O,m]],"form return");
        assert(eq(mul(alpha,ma),m),"alpha division");
        assert(eq(mul(alpha,mono(1,g-1,0,2,0,-2)),P(2*v)),"sharp scalar form");
        assert(eq(hm,mul(mono(eps,1,0,0,0,2*M-1),m)),"high constant");
        for(const mat of [A,B0,B1,conBasis,formBasis,IF,Iform,IF0,Iform0,RF,Rform])for(const row of mat)for(const entry of row)for(const [key,[x,y]] of entry){
          assert(y%5n!==0n,"nonintegral "+key);count.integral_entries++;
        }
        for(let l=0;l<g;l++){
          const prod=mul(alpha,mono(1,1,0,l));assert(prod.size===1,"monomial");
          const [key,[x,y]]=prod.entries().next().value;
          const depth=Number(key.split(",")[0])+M*(vp(x)-vp(y));
          assert(depth===(l<2?v*(2*M-g):2*M*v),"Smith form factor");
          count.form_smith_entries++;
        }
        count.chain_cases++;
      }
    }
  }
  for(let n=3;n<=10;n++){
    const M=5**n;
    for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){
      const G=M/5**N2,h=M/5**N1,k=G/h,s=N1-N2;
      for(const v of [1,2,5]){
        const D=v*(2*M-1),a=G*v,b=h*v;
        assert(a<=M&&b<=M/k&&v<b&&v*(2*M-1)>=b&&M*D>=b,"path depth");
        assert(M*D>2*M*v&&D>=n+2*v,"return depth");
        count.strict_path_schedules++;
        for(let N=s;N<=n+3;N++){
          const depth=M*N-(h-1)*v;
          assert(depth<M*N&&depth+M>=M*N&&M*N-b+v===depth,"relative representative");
          assert(M*N-b>=0&&depth+b-M*N===v,"boundary depth");
          assert(v<b&&v+M>=b,"boundary order");
          assert(M+v>=b&&n*M+v>=b,"clearing kills boundary");
          count.coefficient_depth_cases++;
        }
        for(let j=1;j<=6;j++)for(let i=0;i<=j;i++)for(const form of [0,1]){
          const exact=i*D+form*2*v;
          const maxDepth=M*i*D+form*2*M*v;
          assert(Math.ceil(maxDepth/M)===exact&&exact<=j*D+2*v,"exterior charge");
          count.exterior_charge_cases++;
        }
      }
    }
  }
  return count;
}
console.log(JSON.stringify(checkC48(),null,2));
