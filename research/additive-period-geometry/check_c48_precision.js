// Exact CP-C48 strict precision diagram identities in Q[H^+-1,Z^+-1].
function checkPrecisionC48(){
  const stats={pairs:0,triangles:0,identities:0};
  const assert=(x,m)=>{if(!x)throw Error(m)};
  const ab=x=>x<0n?-x:x;
  function gcd(a,b){a=ab(a);b=ab(b);while(b){let t=a%b;a=b;b=t;}return a||1n}
  function f(n,d){if(d<0n){n=-n;d=-d;}let g=gcd(n,d);return [n/g,d/g]}
  // Laurent monomials H^a Z^b over Q, no specializations.
  const O=new Map();
  function t(n=1,d=1,a=0,b=0){n=BigInt(n);d=BigInt(d);return n?new Map([[`${a},${b}`,f(n,d)]]):O}
  function plus(a,b){let r=new Map(a);for(const [k,[x,y]]of b){let [z,w]=r.get(k)??[0n,1n];let [nn,dd]=f(x*w+z*y,y*w);if(nn)r.set(k,[nn,dd]);else r.delete(k)}return r}
  function prod(a,b){let r=O;for(const [k,[x,y]]of a)for(const [l,[z,w]]of b){let e=k.split(",").map(Number),h=l.split(",").map(Number);r=plus(r,t(x*z,y*w,e[0]+h[0],e[1]+h[1]));}return r}
  const neg=a=>prod(t(-1),a);
  const eq=(a,b)=>plus(a,neg(b)).size===0;
  const mm=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((r,x,i)=>plus(r,prod(x,b[i][j])),O)));
  const ma=(a,b)=>a.map((row,i)=>row.map((x,j)=>plus(x,b[i][j])));
  function meq(a,b,msg){for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++){assert(eq(a[i][j],b[i][j]),msg+" "+i+","+j);stats.identities++}}
  const one=t();
  for(let n=3;n<=5;n++){
    const M=5**n,mp=t(M),lam=t(M,1,M-1,0),A=[[lam,one],[O,mp]];
    // Use m=H^M (unit times the actual scalar 5^D). Linearity in m
    // verifies every scalar multiple, with actual integrality checked separately.
    const m=t(1,1,M,0);
    function chart(g){let L=M/g,J=(g-1)*L;
      const B=[[t(g,1,0,g-1),O,t(g-1,1,1,-1),one],[t(-1,1,0,g),t(L),t(-1,1,1,0),O],[O,O,mp,O],[O,O,O,mp]];
      const I1=[[t(J,1,M,-g),O],[neg(m),O],[O,one],[O,O]],I0=[[t(g-1,1,1,-1),O],[t(-1,1,1,0),O],[O,one],[O,O]];
      const R1=[[O,t(-1),O,O],[O,O,m,O]],R0=[[t(-1,1,M-1,1),t(-g,1,M-1,0),O,t(1,M,M-1,1)],[O,O,m,O]];
      return {B,I1,I0,R1,R0}
    }
    function arrow(g,h){let k=g/h,dh=t(k-1,1,1,-h);
      return {T1:[[t(k,1,0,g-h),O,dh,O],[O,one,O,O],[O,O,one,O],[O,O,O,one]],T0:[[one,O,O,O],[O,t(k),O,O],[O,O,one,O],[O,O,O,one]],S:[[dh,O],[O,O],[O,O],[O,O]]};
    }
    for(let i=1;i<n-1;i++)for(let j=i+1;j<n;j++){
      const g=M/5**i,h=M/5**j,G=chart(g),H=chart(h),T=arrow(g,h);
      meq(mm(H.B,T.T1),mm(T.T0,G.B),"actual strict chain");
      meq(mm(H.R1,T.T1),G.R1,"reverse conormal naturality");
      meq(mm(H.R0,T.T0),G.R0,"reverse form naturality");
      meq(mm(T.T1,G.I1),ma(H.I1,mm(T.S,A)),"forward conormal homotopy");
      meq(mm(T.T0,G.I0),ma(H.I0,mm(H.B,T.S)),"forward form homotopy");
      meq(mm(H.R1,T.S),[[O,O],[O,O]],"return kills canonical homotopy");
      stats.pairs++;
      for(let l=j+1;l<n;l++){
        let z=M/5**l,U=arrow(h,z),V=arrow(g,z);
        meq(mm(U.T1,T.T1),V.T1,"conormal composition");
        meq(mm(U.T0,T.T0),V.T0,"form composition");
        meq(ma(mm(U.T1,T.S),U.S),V.S,"homotopy composition");
        stats.triangles++;
      }
    }
  }
  return stats
}
console.log(JSON.stringify(checkPrecisionC48(),null,2));
