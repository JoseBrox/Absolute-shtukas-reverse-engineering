"use strict";
// Exact tests of apolar ideals, half-nome Frobenius digits and finite lattice formulas.
// This does not compute global elliptic cohomology or prismatic gauges.
function runChecks(){
  function ok(v,m){if(!v)throw Error(m)}
  function C(n,k){if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n+1-i)/BigInt(i);return v}
  function mod(a,p){return ((a%p)+p)%p}
  function inv(a,p){a=mod(a,p);for(let z=1n;z<p;z++)if(a*z%p===1n)return z;throw Error("inverse")}
  function rank(rows,p,n){let M=rows.map(r=>r.map(x=>mod(x,p))),s=0;for(let j=0;j<n&&s<M.length;j++){let i=s;while(i<M.length&&!M[i][j])i++;if(i===M.length)continue;[M[i],M[s]]=[M[s],M[i]];let u=inv(M[s][j],p);for(let a=j;a<n;a++)M[s][a]=M[s][a]*u%p;for(let a=s+1;a<M.length;a++)if(M[a][j]){let c=M[a][j];for(let b=j;b<n;b++)M[a][b]=mod(M[a][b]-c*M[s][b],p)}s++}return s}
  function mul(a,b,M,N){let t=Array(N).fill(0n);for(let i=0;i<a.length&&i<N;i++)for(let j=0;j<b.length&&i+j<N;j++)t[i+j]=mod(t[i+j]+a[i]*b[j],M);return t}
  function pow(a,k,M,N){let t=[1n];while(k){if(k%2)t=mul(t,a,M,N);k=Math.floor(k/2);if(k)a=mul(a,a,M,N)}return t}
  function evalpoly(a,b,M,N){let t=Array(N).fill(0n);for(let i=a.length-1;i>=0;i--){t=mul(t,b,M,N);t[0]=mod(t[0]+a[i],M)}return t}
  function shift(a,M){let z=Array(a.length).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<=i;j++)z[j]=mod(z[j]+a[i]*C(i,j),M);return z}
  function lambda(M,N){let f=Array(N).fill(0n);f[0]=1n;for(let j=1;j<N;j++){let a=Array(j+1).fill(0n);a[0]=a[j]=1n;if(j%2){let b=Array(N).fill(0n);for(let k=0;k*j<N;k++)b[k*j]=((-1n)**BigInt(k))*C(k+7,7);f=mul(f,b,M,N)}else f=mul(f,pow(a,8,M,N),M,N)}return [0n,...f.slice(0,N-1).map(x=>mod(16n*x,M))]}
  let counts={apolarDegrees:0,annihilatorColumns:0,hasseCoefficients:0,tateFrobeniusDigits:0,momentLattices:0,boundaryIndices:0,graphTests:0};
  for(let pp of [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]){
    let p=BigInt(pp),a=Math.floor(pp/2),b=pp-a;
    let H=pp===2?[0n,1n]:Array.from({length:a+1},(_,i)=>C(a,i)**2n%p);
    let G=pp===2?[1n,0n]:Array(b+1).fill(0n);
    if(pp!==2){
      for(let j=1;j<=a;j++){G[j]=mod(G[j]+BigInt(j)*H[j],p);G[j+1]=mod(G[j+1]-BigInt(j)*H[j],p)}
      for(let i=0;i<=a;i++){ok(H[i]===mod((-1n)**BigInt(i)*C(a,i)*C(a+i,i),p),"Hasse Legendre identity");counts.hasseCoefficients++}
      ok(H[0]===1n&&H[a]===1n&&mod(H.reduce((s,v)=>s+v,0n),p)!==0n,"Hasse cusp values");
      for(let i=0;i<=a;i++){let h1=H[i+1]||0n;ok(mod(BigInt((i+1)**2)*h1-mod(inv(4n,p)+BigInt(i*(i+1)),p)*H[i],p)===0n,"Picard-Fuchs recurrence")}
    }
    for(let q=pp;q<=64;q*=pp){
      let r=q/pp,A=a*r,B=b*r;
      let h=Array(A+1).fill(0n),g=Array(B+1).fill(0n);
      H.forEach((v,i)=>h[r*i]=v);G.forEach((v,i)=>g[r*i]=v);
      let ell=Array.from({length:q-1},(_,i)=>(i+1)%r?0n:mod(-inv(BigInt((i+1)/r),p),p));
      for(let m=0;m<q;m++){
        let matrix=Array.from({length:q-m-1},(_,j)=>ell.slice(j,j+m+1));
        let wanted=Math.max(0,m-A+1)+Math.max(0,m-B+1);
        ok(m+1-rank(matrix,p,m+1)===wanted,"apolar dimension");
        let cols=[];
        for(let [d,f] of [[A,h],[B,g]])for(let shift=0;shift<=m-d;shift++){
          let z=Array(m+1).fill(0n);f.forEach((v,i)=>z[i+shift]=v);
          ok(matrix.every(row=>mod(row.reduce((s,v,i)=>s+v*z[i],0n),p)===0n),"annihilator column");
          cols.push(z);counts.annihilatorColumns++
        }
        ok(rank(cols,p,m+1)===wanted,"annihilator generates");
        counts.apolarDegrees++
      }
    }
    if(pp!==2){
      let N=3*pp+17,M=p*p,hshift=shift(H,p),cq=Array.from({length:pp},(_,i)=>i?mod(-C(pp,i)/p,p):0n);
      let num=mul(hshift,cq,p,pp);
      ok(num.slice(a+1).every(v=>v===0n),"minimal pole numerator degree");
      let x=lambda(M,N),xp=pow(x,pp,M,N),canonical=Array(N).fill(0n);
      for(let i=0;pp*i<N;i++)canonical[pp*i]=x[i];
      let d=canonical.map((v,i)=>{let diff=mod(v-xp[i],M);ok(diff%p===0n,"Frobenius congruence");return diff/p});
      let xt=x.map(v=>mod(v,p));xt[0]=mod(xt[0]-1n,p);
      let lhs=mul(evalpoly(H,x,p,N),d,p,N),rhs=mul(pow(x,pp,p,N),evalpoly(num,xt,p,N),p,N);
      ok(lhs.every((v,i)=>v===rhs[i]),"canonical isogeny first-order formula p="+pp);
      counts.tateFrobeniusDigits+=N;
    }
    for(let s=1;s<=pp;s++){
      let loss=0;for(let j=0;j<s;j++){if((2*j+1)%pp===0)loss++;let v=C(2*j,j);while(v%p===0n){loss+=2;v/=p}}
      ok(loss===Math.max(0,2*s-pp),"Hilbert exceptional-prime index");counts.momentLattices++;
    }
    for(let [x,y] of [[0n,1n],[1n,1n],[1n,0n]]){
      ok(mod(x*(y-x)-y*y,p)!==0n,"derangement graph unit");counts.graphTests++
    }
  }
  function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a}
  for(let c=2n;c<=160n;c++)for(let a=1n;2n*a<=c;a++){let b=c-a;if(gcd(a,b)!==1n)continue;let w=[a+2n*b,-2n*a-b,a-b],g=gcd(gcd(w[0],w[1]),w[2]);ok(g===gcd(3n,b-a),"two-mark saturation");for(let n of [a,b,-c]){ok(3n*(n<0n?-n:n)%g===0n,"boundary index");counts.boundaryIndices++}}
  return counts
}
console.log(JSON.stringify(runChecks()));
