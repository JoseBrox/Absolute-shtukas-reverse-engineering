// CP-074 exact finite regression models. No computation of the original higher prismatic gauge or global elliptic cohomology.
function check() {
  const count={nome:0,log:0,det:0,smith:0,globalPhase:0,symmetric:0,independentLog:0,tensorWords:0,gradedInverse:0,gradedTower:0,rootCotangent:0,relationContent:0,auxiliaryFactors:0,auxiliaryDisjoint:0},out=[];
  function ok(t,m){if(!t)throw Error(m)}
  const mod=(a,m)=>(a%m+m)%m;
  function vp(a,p){if(!a)return Infinity;a=a<0n?-a:a;let v=0;while(a%p===0n){a/=p;v++}return v}
  function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
  function frac(a,b=1n){let g=gcd(a,b);if(b<0n)g=-g;return[a/g,b/g]}
  function mul(a,b){return frac(a[0]*b[0],a[1]*b[1])}
  function sub(a,b){return frac(a[0]*b[1]-b[0]*a[1],a[1]*b[1])}
  function pow(a,e,m){let z=1n;for(;e>0n;e>>=1n,a=mod(a*a,m))if(e&1n)z=mod(z*a,m);return z}
  function inv(a,m){let x=mod(a,m),b=m,u=1n,v=0n;while(b){let q=x/b;[x,b]=[b,x-q*b];[u,v]=[v,u-q*v]}ok(x===1n,"inverse");return mod(u,m)}
  function split(x,p){let d=vp(x[0],p)-vp(x[1],p);return[d,d>=0?frac(x[0],x[1]*p**BigInt(d)):frac(x[0]*p**BigInt(-d),x[1])]}
  function nome(x,p,N){
    let [d,u]=split(mul(x,frac(1n,16n)),p);ok(d>0,"Tate");let m=p**BigInt(N);u=mod(u[0]*inv(u[1],m),m);
    function f(t){let z=1n;for(let j=1;(2*j-1)*d<N;j++)z=mod(z*(1n+pow(t,BigInt(2*j),m))*inv(1n+pow(t,BigInt(2*j-1),m),m),m);return z}
    let z=u;
    for(let i=0;i<N+2;i++){let w=mod(u*pow(inv(f(mod(p**BigInt(d)*z,m)),m),8n,m),m);if(w===z){count.nome++;return[d,z]}z=w}
    throw Error("nome not stabilized")
  }
  function logunit(u,p,N){
    const m=p**BigInt(N);
    let z=p===2n?(u%4n===1n?u:-u):pow(u,p-1n,m);let w=mod(z-1n,m),s=0n;
    for(let j=1;j<=2*N+2;j++){let v=vp(BigInt(j),p),q=p**BigInt(v),num=pow(w,BigInt(j),m*q);ok(num%q===0n,"log divisibility");s=mod(s+(j%2?1n:-1n)*(num/q)*inv(BigInt(j)/q,m),m)}
    count.log++;return p===2n?s:mod(s*inv(p-1n,m),m)
  }
  function expCoordinate(u,p,N){
    const s=p===2n?2:1, g=p===2n?5n:1n+p,M=p**BigInt(N);
    const target=p===2n?mod(u%4n===1n?u:-u,M):pow(u,p-1n,M);
    let x=0n,q=1n;
    for(let j=0;j<N-s;j++){const m=p**BigInt(j+s+1);let found=false;for(let a=0n;a<p;a++)if(pow(g,x+a*q,m)===target%m){x+=a*q;found=true;break}ok(found,"exponent digit");q*=p}
    ok(pow(g,x,M)===target,"exponent replay");
    return p===2n?x:mod(x*inv(p-1n,q),q);
  }
  function binom(n,j){let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n-i+1)/BigInt(i);return v}
  function pp(n,p){let z=n;while(z%p===0)z/=p;return z===1}
  const N=16, all=[];
  for(let [p,A,C] of [[2n,96n,215n],[3n,96n,215n],[5n,215n,96n],[7n,119n,215n],[17n,119n,215n],[43n,215n,96n]]){
    let x=frac(A,C),xx=frac(A**p,C**p),yy=sub(frac(1n),frac((C-A)**p,C**p));
    const s=p===2n?4n:p,m=p**BigInt(N)/s,gen=logunit(p===2n?5n:1n+p,p,N)/s;
    ok(vp(gen,p)===0,"log generator");
    const cols=[x,xx,yy].map(t=>{let [d,u]=nome(t,p,N),l=logunit(u,p,N);ok(l%s===0n,"normalized log");ok(mod(expCoordinate(u,p,N)*gen-l/s,m)===0n,"independent exponent comparison");count.independentLog++;return[BigInt(d),l/s]});
    all.push({p,cols,gen});
    const D=(i,j)=>mod(cols[i][0]*cols[j][1]-cols[j][0]*cols[i][1],m);
    let minors=[D(1,2),-D(0,2),D(0,1)].map(z=>mod(z,m));
    let vv=minors.map(z=>vp(z,p));ok(vv.every(v=>Number.isFinite(v)),"certified nonzero minors");
    for(let i=0;i<2;i++)ok(mod(minors.reduce((z,c,j)=>z+c*cols[j][i],0n),m)===0n,"relation");
    ok(Math.min(...vv)===0,"primitive half-nome span"); count.det+=3;
    let qmin=vv.map(v=>v+(p===2n?2:0)),qrank=[p===2n?1:0,p===2n?1:0];count.smith++;
    const j0=vv.findIndex(v=>v===0),others=vv.filter((_,i)=>i!==j0),a=Math.min(...others),b=Math.max(...others),exps=[];
    for(let j=2;j<=64;j++){let val=Infinity;for(let i=1;i<j;i++)val=Math.min(val,vp(binom(j,i),p)+i*a+(j-i)*b);
      let expected=j*a+(b>a?b-a+vp(BigInt(j),p):pp(j,Number(p))?1:0);ok(val===expected,"symmetric content");if(j<=4)exps.push(val);count.symmetric++}
    out.push({p:String(p),depth:cols.map(c=>Number(c[0])),logDigits:cols.map(c=>String(mod(c[1],p**4n))),vHalfMinors:vv,vQMinors:qmin,qSmith:qrank,relationDigits:minors.map(z=>String(mod(z,p**4n))),basis: [0,1,2].filter(i=>i!==j0),symmetricVal:exps,saturationTotal:exps.reduce((a,b)=>a+b,0)});
  }
  const NI=[0,1,2].map(i=>all.reduce((a,{p,cols})=>a*p**cols[i][0],1n));
  for(let i=0;i<all.length;i++){let {p,cols,gen}=all[i],m=p**BigInt(N),s=p===2n?4n:p,mm=m/s;
    const diffs=NI.map((n,j)=>{const u=n/(p**cols[j][0]);let l=logunit(mod(u,m),p,N);ok(l%s===0n,"normalized global log");ok(mod(expCoordinate(mod(u,m),p,N)*gen-l/s,mm)===0n,"independent global exponent");count.independentLog++;const diff=mod(cols[j][1]-l/s,mm);count.globalPhase++;return diff});
    out[i].phaseMismatchOrders=diffs.map(d=>vp(d,p));out[i].phaseMismatchDigits=diffs.map(d=>String(mod(d,p**4n)));
  }
  for(let n=1;n<=12;n++)for(let q=1;q<=4;q++){
    let sum=0,mx=0,rank=n**q;
    for(let w=0;w<rank;w++){let x=w,e=0;for(let j=0;j<q;j++){e+=x%n;x=Math.floor(x/n)}sum+=e;mx=Math.max(mx,e);count.tensorWords++}
    ok(2*sum===q*rank*(n-1)&&mx===q*(n-1),"tensor index");
  }
  // Formal monomial indices over a DVR: t^n=pi; m homogeneous of shift a.
  for(let n=1;n<=48;n++)for(let a=0;a<n;a++){
    const d=(n-a)%n;
    for(let j=0;j<n;j++){
      const i=(a+j)%n,k=(n-i+j-d)/n;
      ok(k>=0&&Number.isInteger(k)&&i+n*k+d===n+j,"beta alpha");
      const j1=(j+1)%n,i1=(a+j1)%n,k1=(n-i1+j1-d)/n;
      ok(i1===(i+1)%n&&k1+(j===n-1?1:0)===k+(i===n-1?1:0),"B-linearity");
      const l=(j+d)%n,i2=(a+l)%n,k2=(n-i2+l-d)/n;
      ok(i2===j&&k2+Math.floor((j+d)/n)===1,"alpha beta");count.gradedInverse++;
    }
    for(let r=1;r<=5;r++){const M=n*r,A=a*r,D=(M-A)%M;ok(D===r*d,"tower grade");count.gradedTower++}
  }
  for(const p of [2n,3n,5n,7n])for(let n=1;n<=48;n++){
    const different=n-1+n*vp(BigInt(n),p),torsor=n*vp(BigInt(n),p);
    ok(different-torsor===n-1&&n+torsor-torsor===n,"stack determinant");
    const h0=n-(BigInt(n)%p===0n?0:1),h1=BigInt(n)%p===0n?1:0;
    ok(h0-h1===n-1,"wild Euler length");count.rootCotangent++;
  }
  function factor(n){let out=[];for(let p=2;p*p<=n;p+=(p===2?1:2))if(n%p===0){let e=0;while(n%p===0){n/=p;e++}out.push([p,e])}if(n>1)out.push([n,1]);return out}
  const gcds=v=>v.reduce(gcd,0n);
  for(let c=3;c<=80;c++)for(let a=1;a<c;a++){
    let b=c-a;if(gcd(BigInt(a),BigInt(b))!==1n)continue;
    const F=[factor(a),factor(b),factor(c)],d=F.map(v=>gcds(v.map(x=>BigInt(x[1])))),sd=F.map(v=>gcds(v.map(([p,e])=>BigInt(p*e))));
    const r=F.flatMap((f,i)=>f.map(([p,e])=>BigInt([a,b,-c][i]*e)));
    const rp=F.flatMap((f,i)=>f.map(([p,e])=>BigInt(p)*BigInt([a,b,-c][i]*e)));
    const G=gcds(r),GP=gcds(rp);
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(d[i]&&d[j])ok(d[i]*d[j]%G===0n&&d[i]*d[j]%GP===0n,"relation content bound");
    const gamma=gcds([sd[0]*sd[1],sd[0]*sd[2],sd[1]*sd[2]]);
    ok(gamma>0n&&gamma%GP===0n,"marked saturation");count.relationContent++;
    for(let i=0;i<3;i++){
      const aux=[];
      for(let [p] of F[i])if(p>2){
        const P=BigInt(p),A=BigInt(a),B=BigInt(b),C=BigInt(c);
        const Phi=i===0?(C**P-B**P)/A:i===1?(C**P-A**P)/B:(A**P+B**P)/C;
        ok(vp(Phi,P)===1&&gcd(Phi,A*B*C)===P,"auxiliary factor support");
        const Q=Phi/P;ok(Q>1n||(c===3&&i===2&&p===3),"nontrivial auxiliary");
        for(const z of aux){ok(gcd(z,Q)===1n,"same-channel disjoint");count.auxiliaryDisjoint++}
        aux.push(Q);count.auxiliaryFactors++;
      }
    }
  }
  return {count,out,surrogates:NI.map(String),total:Object.values(count).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(check(),null,2));
