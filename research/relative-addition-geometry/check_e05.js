// Exact arithmetic/model checks for E05; no actual cohomology or comparison theorem is computed.
function checks(){
  const out={momentLeading:0,vandermonde:0,indexFormula:0,affineAction:0,affineAssociativity:0,powering:0,rootRatios:0};
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const mod=(a,M)=>(a%M+M)%M;
  function inverse(a,M){let x=mod(a,M),y=M,r=1n,s=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[r,s]=[s,r-q*s]}assert(x===1n,"inverse");return mod(r,M)}
  function pow(a,n,M){if(n<0n){a=inverse(a,M);n=-n}a=mod(a,M);let r=1n;while(n){if(n&1n)r=r*a%M;n>>=1n;a=a*a%M}return r}
  const fac=n=>{let a=1n;for(let i=1;i<=n;i++)a*=BigInt(i);return a};
  const bin=(n,r)=>fac(n)/(fac(r)*fac(n-r));
  function vp(n,p){let r=0;while(n&&n%p===0n){n/=p;r++}return r}
  const sig=n=>{let s=0n;for(let i=1;i<=n;i++)if(n%i===0)s+=BigInt(i)**5n;return s};
  const c=[-1n,5n,-10n,10n,-5n,1n];
  function determinantMod(M,p){M=M.map(r=>r.map(a=>mod(a,p)));let v=1n;for(let i=0;i<M.length;i++){let k=i;while(k<M.length&&!M[k][i])k++;if(k===M.length)return 0n;if(k!==i){[M[k],M[i]]=[M[i],M[k]];v=-v}const a=M[i][i];v=mod(v*a,p);const b=inverse(a,p);for(let l=i+1;l<M.length;l++){const z=mod(M[l][i]*b,p);for(let j=i;j<M.length;j++)M[l][j]=mod(M[l][j]-z*M[i][j],p)}}return mod(v,p)}
  for(const p of [7n,11n,13n,17n,29n]){
    const L=Array.from({length:5},(_,j)=>Array.from({length:5},(_,v)=>bin(4,j)*fac(5)/fac(5-j)*BigInt(v+1)**BigInt(5-j)));
    assert(determinantMod(L,p)!==0n,"top lattice");out.vandermonde++;
    for(let d=1;d<=4;d++)for(let A=1;A<=5;A++){
      const ex=Array.from({length:5},(_,j)=>d+A*(5-j));
      const t0=p**BigInt(d),t1=t0*p;
      for(let j=0;j<=4;j++){
        const prec=ex[j]+1,M0=p**BigInt(prec);
        for(let v=1;v<=5;v++){
          const u=1n+p**BigInt(A)*BigInt(v);
          const sums=[0n,0n,0n];
          for(let n=1;n<=prec+2;n++){
            const l=vp(BigInt(n),p),div=p**BigInt(l),M=M0*div;
            let pol=0n;for(let m=-2;m<=3;m++){pol+=c[m+2]*BigInt(m)**BigInt(j)*pow(u,BigInt(m*n),M)}
            const x=mod(bin(4,j)*(pow(t0,BigInt(n),M)-pow(t1,BigInt(n),M))*pol,M);
            assert(x%div===0n,"term denominator");
            const v0=mod(x/div*inverse(BigInt(n)/div,M0),M0);
            const odd=n%2===1?sig(n):0n;
            const even=(n%2===0?96n*sig(n/2):0n)-(n%4===0?96n*sig(n/4):0n);
            for(let k=0;k<3;k++)sums[k]=mod(sums[k]+v0*(odd+(k===0?0n:k===1?even:-even)),M0)
          }
          const target=mod(p**BigInt(ex[j])*L[j][v-1],M0);
          for(const s of sums){assert(s===target,"moment leading");out.momentLeading++}
        }
      }
      let e=0;for(let l=0;l<=4;l++)for(let j=0;j<=4-l;j++){const v=d+A*(5-j)-1-l;assert(v>=0,"nonnegative depth");e+=v}
      assert(e===15*(d-1)+55*A-20,"index bound");out.indexFormula++;
    }
  }
  const mons=[];for(let l=0;l<=4;l++)for(let j=0;j<=4-l;j++)mons.push([l,j]);
  const index=(l,j)=>mons.findIndex(m=>m[0]===l&&m[1]===j);
  function add(v,w,M){return v.map((x,i)=>mod(x+w[i],M))}
  function act(c,v,M){const w=Array(15).fill(0n);for(let i=0;i<15;i++){const [l,j]=mons[i];for(let s=0;s<=j;s++){const r=index(l+s,j-s);w[r]=mod(w[r]+v[i]*bin(j,s)*c**BigInt(s),M)}}return w}
  function mul(x,y,M){return [mod(x[0]+y[0],M),add(x[1],act(x[0],y[1],M),M)]}
  const eq=(x,y)=>x.every((a,i)=>a===y[i]);
  for(const M of [49n,121n,169n])for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){
    const v=mons.map(([l,j],i)=>BigInt(3*l-j+i+1)), w=mons.map(([l,j],i)=>BigInt(l*l+j+i+3)),z=mons.map(([l,j],i)=>BigInt(i*i-2*l+j));
    assert(eq(act(BigInt(a+b),v,M),act(BigInt(a),act(BigInt(b),v,M),M)),"shear composition");out.affineAction++;
    for(let cc=-1;cc<=1;cc++){
      const x=[BigInt(a),v],y=[BigInt(b),w],q=[BigInt(cc),z];const L=mul(mul(x,y,M),q,M),R=mul(x,mul(y,q,M),M);assert(L[0]===R[0]&&eq(L[1],R[1]),"affine law");out.affineAssociativity++;
    }
  }
  for(const p of [2,3,5,7,13,29])for(let d=1;d<=12;d++){
    const a=p===2?2:1,m=Math.max(0,d-a),n=Math.max(0,p*d-a),delta=n-m;
    for(const r of [1,2]){
      let cost=0,raw=0,rank=0,f=0,min=Infinity;
      for(let j=0;j<=4;j++){const mult=r===1?1:5-j,ex=4-j-(j===0?0:delta);rank+=mult;f+=j===0?0:mult;raw+=mult*ex;cost+=mult*(ex+delta);min=Math.min(min,ex)}
      assert(min===-delta&&raw===(r===1?10:40)-f*delta&&cost===(r===1?10:40)+(rank-f)*delta,"det costs");out.powering++;
    }
  }
  // finite root action groupoid: ratio multiplication is the cocycle,
  // exponent reduction is compatible with the next p-power.
  for(const p of [2,3,5])for(let n=1;n<=4;n++){const M=BigInt(p)**BigInt(n);for(let i=0;i<5;i++)for(let j=0;j<5;j++){const a=BigInt(i),b=BigInt(j),z=mod(a+b,M);assert(mod(z-a,M)===mod(b,M),"root ratio");assert(mod(BigInt(p)*mod(a+b,M*BigInt(p)),M*BigInt(p))===mod(BigInt(p)*z,M*BigInt(p)),"root tower");out.rootRatios++}}
  return out;
}
console.log(JSON.stringify(checks()));
