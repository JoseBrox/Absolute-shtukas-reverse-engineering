// CP-080: exact finite checks of coordinator refinements and actual Tate inputs.
// Does not establish gauge excision, solve global Artin data, or prove asymptotic/degree bounds.
function verify(){
 const ok=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const choose=(n,j)=>{if(j<0||j>n)return 0n;let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n+1-i)/BigInt(i);return v};
 const pow=(a,n,m)=>{let r=1n;a=mod(a,m);while(n){if(n&1n)r=mod(r*a,m);a=mod(a*a,m);n>>=1n}return r};
 const inv=(a,m)=>{let x=mod(a,m),y=m,u=1n,v=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}ok(x===1n,"nonunit");return mod(u,m)};
 const vp=(a,p)=>{if(!a)return Infinity;let t=0;while(a%p===0n){a/=p;t++}return t};
 const sig=(n,j)=>{let v=0n;for(let a=1;a<=n;a++)if(n%a===0)v+=BigInt(a)**BigInt(j);return v};
 const counts={tateSeries:0,actualTateRows:0,teichFourier:0,firstFourier:0,conductorProducts:0,schreierEdges:0,scalarValues:0,projectiveSquares:0,pencilDeterminants:0,primeContacts:0,rootCocycles:0};
 // Exact q-series Ramanujan and Tate identities.
 const N=48;
 const add=(a,b,c=1n)=>a.map((v,i)=>v+c*b[i]);
 const scale=(a,c)=>a.map(v=>v*c);
 const mul=(a,b)=>a.map((_,n)=>a.slice(0,n+1).reduce((s,v,i)=>s+v*b[n-i],0n));
 const theta=a=>a.map((v,i)=>BigInt(i)*v);
 const E2=Array.from({length:N+1},(_,i)=>i===0?1n:-24n*sig(i,1));
 const E4=Array.from({length:N+1},(_,i)=>i===0?1n:240n*sig(i,3));
 const E6=Array.from({length:N+1},(_,i)=>i===0?1n:-504n*sig(i,5));
 const D=add(mul(mul(E4,E4),E4),mul(E6,E6),-1n);
 const Bnum=add(scale(mul(E4,theta(E6)),-2n),mul(E6,theta(E4)),3n);
 const dD=theta(D),E2D=mul(E2,D);
 for(let i=0;i<=N;i++){ok(Bnum[i]===D[i]&&dD[i]===E2D[i],"Tate KS");ok((i===0?1n-E2[i]:-E2[i])%12n===0n,"integral flat shift");counts.tateSeries++}
 function nome(A,C,p,n){
  let a=A,b=16n*C;let d=vp(a,p)-vp(b,p),m=p**BigInt(n);
  ok(d>0,"small Tate domain");
  if(d>0)a/=p**BigInt(d);
  // remove common p-powers to make denominator a unit
  let v=vp(b,p);a/=p**BigInt(v);b/=p**BigInt(v);
  let u=mod(a*inv(b,m),m),z=u,pd=p**BigInt(d);
  for(let i=0;i<n+2;i++){
   let t=mod(pd*z,m),f=1n;
   for(let j=1;(2*j-1)*d<n;j++)f=mod(f*(1n+pow(t,BigInt(2*j),m))*inv(1n+pow(t,BigInt(2*j-1),m),m),m);
   let w=mod(u*pow(inv(f,m),8n,m),m);
   if(w===z)return {d,t};z=w;
  }
  throw Error("nome convergence")
 }
 let actual=[];
 for(let [p,A,C] of [[2n,96n,215n],[3n,96n,215n],[5n,215n,96n],[7n,119n,215n],[17n,119n,215n],[43n,215n,96n]]){
  let precision=96,m=p**BigInt(precision);
  const x=[[A,C],[A**p,C**p],[C**p-(C-A)**p,C**p]];
  let out=x.map(([a,b])=>{
   const {d,t}=nome(a,b,p,precision);const q=mod(t*t,m);ok(vp(q,p)===2*d,"actual squared nome");
   let shift=0n;for(let j=1;2*j*d<precision;j++)shift=mod(shift+2n*sig(j,1)*pow(q,BigInt(j),m),m);
   let order=vp(shift,p);ok(order===2*d+vp(2n,p),"flat lift shift order");counts.actualTateRows++;return {halfDepth:d,order};
  });actual.push({p:String(p),rows:out});
 }
 // Exact Teichmuller-Bernoulli transform, compare direct inverse powers.
 for(let p0 of [5,7,11,13,17,19,23,29,31,37,43]){
  let p=BigInt(p0);
  for(let r of [...new Set([...Array.from({length:Math.min(8,p0-3)},(_,i)=>i+1),Math.floor(p0/2)])].filter(r=>r<=p0-3)){
   const M=p**BigInt(r+1),Mplus=M*p, B=[1n];
   for(let j=1;j<=r;j++){let v=0n;for(let i=0;i<j;i++)v+=choose(j+1,i)*B[i];B.push(mod(-v*inv(BigInt(j+1),M),M))}
   const a=Array.from({length:p0-1},(_,i)=>BigInt(i+1));
   const omega=a.map(x=>pow(x,p**BigInt(r+1),Mplus));
   const w=a.map((x,i)=>mod((x-omega[i])/p,M)); // exact division, since residues agree mod p
   const Oinv=omega.map(x=>inv(x,M)),Ainv=a.map(x=>inv(x,M));
   const bp=Array.from({length:r+1},(_,j)=>w.map(x=>{let v=0n;for(let i=0;i<=j;i++)v+=choose(j,i)*B[i]*pow(x,BigInt(j-i),M);return mod(v,M)}));
   for(let k=1;k+r<p0;k++){
    let lhs=0n,rhs=0n;
    for(let j=0;j<=r;j++){
     let coeff=(j%2?-1n:1n)*choose(k+j-1,j)*p**BigInt(j);
     let S=Ainv.reduce((s,x)=>mod(s+pow(x,BigInt(k+j),M),M),0n);
     let T=Oinv.reduce((s,x,i)=>mod(s+pow(x,BigInt(k+j),M)*bp[j][i],M),0n);
     lhs=mod(lhs+coeff*B[j]*S,M);rhs=mod(rhs+coeff*T,M);
    }
    ok(lhs===rhs,"Teich Fourier");counts.teichFourier++;
    if(r===1&&k<=p0-3){
     ok(lhs%p===0n,"first p digit");
     let Q=a.reduce((s,x)=>mod(s+pow(inv(x,p),BigInt(k),p)*((x**(p-1n)-1n)/p),p),0n);
     ok(mod(lhs/p*inv(BigInt(k),p),p)===Q,"first Fourier");counts.firstFourier++;
    }
   }
  }
 }
 // Monic two-root conductor and adjoint on all basis products, synthetic DVR models.
 for(let M=2;M<=5;M++)for(let a of [2n,3n,5n])for(let u of [1n,-1n,7n]){
  let c=a**BigInt(M-1);
  function prod(i,j,k,l,sat){
   let W=j+l,Z=i+k,terms=W>=M?[[Z,W-M,1n],[Z+1,W-M,sat?-a:-1n]]:[[Z,W,1n]];
   let v=Array(M*M).fill(0n);
   for(let [z,w,b] of terms){let q=Math.floor(z/M);v[(z%M)*M+w]+=b*(sat?u:a**BigInt(M)*u)**BigInt(q)}
   return v;
  }
  for(let i=0;i<M;i++)for(let j=0;j<M;j++)for(let k=0;k<M;k++)for(let l=0;l<M;l++){
   let x=prod(i,j,k,l,false),y=prod(i,j,k,l,true);
   for(let d=0;d<M;d++)for(let w=0;w<M;w++){
    let idx=d*M+w;
    ok(x[idx]*a**BigInt(d)===y[idx]*a**BigInt(i+k),"ratio product");
    ok(x[idx]*a**BigInt(2*M-2-i-k)===c*y[idx]*a**BigInt(M-1-d),"adjoint product");
   }counts.conductorProducts++;
  }
 }
 // A finite nonabelian model of the exact Schreier equations; not an arithmetic group computation.
 const mm=x=>(x%16+16)%16, m8=x=>(x%8+8)%8;
 const Gmul=(g,h)=>[mm(g[0]+(g[1]?-h[0]:h[0])),(g[1]+h[1])%2,m8(g[2]+h[2])];
 const ci=g=>mm((g[1]?-1:1)*g[0]), F=i=>m8(i*i+3*i), psi=h=>{ok(ci(h)===0,"Schreier in H");return m8(4*h[1]+h[2])};
 const f=g=>m8(4*g[1]+g[2]+F(ci(g))),c=(g,h)=>m8(f(Gmul(g,h))-f(g)-f(h));
 const a=(i,g)=>c([i,0,0],g), z=(i,g)=>{const j=ci(Gmul([i,0,0],g));return psi(Gmul(Gmul([i,0,0],g),[mm(-j),0,0]))};
 const gens=[[1,0,0],[0,1,0],[0,0,1],[3,0,0],[1,1,0],[0,0,3],[2,1,1]],v=[0];
 for(let i=0;i<15;i++){ok(z(i,gens[0])===0,"tree");v.push(m8(v[i]+f(gens[0])+a(i,gens[0])))}
 for(let i=0;i<16;i++)for(let g of gens){let j=ci(Gmul([i,0,0],g));ok(m8(z(i,g)+v[j]-v[i]-a(i,g))===f(g),"Schreier equation");counts.schreierEdges++}
 for(let k=0;k<16;k++)for(let j=0;j<2;j++)for(let b=0;b<8;b++){
  let g=[k,j,b];for(let i=0;i<16;i++)ok(m8(z(i,g)+v[ci(Gmul([i,0,0],g))]-v[i]-a(i,g))===f(g),"constancy all g");
  counts.scalarValues++;
 }
 // Half-precision invariance of square ideal generator, exact finite models.
 for(let n=3;n<=9;n++)for(let a of [1n,3n,5n])for(let b of [0n,2n,4n])for(let x of [0n,1n,3n])for(let y of [0n,1n,2n]){
  let M=2n**BigInt(n),h=M/2n;
  const sq=(a,b)=>[a*a,2n*a*b,b*b].map(v=>mod(v,M));ok(sq(a+h*x,b+h*y).every((v,i)=>v===sq(a,b)[i]),"square half precision");counts.projectiveSquares++;
 }
 // Weighted Vandermonde determinant on synthetic nodes, both signs.
 function det(A){if(!A.length)return 1n;if(A.length===1)return A[0][0];return A[0].reduce((s,x,i)=>s+(i%2?-1n:1n)*x*det(A.slice(1).map(r=>r.filter((_,j)=>j!==i))),0n)}
 function subs(n,k,start=0){if(!k)return [[]];return Array.from({length:n-start},(_,i)=>i+start).filter(i=>n-i>=k).flatMap(i=>subs(n,k-1,i+1).map(a=>[i,...a]))}
 for(let m=1;m<=4;m++)for(let t of [[1n,2n,3n,4n],[0n,-2n,3n,7n]])for(let w of [[1n,2n,3n,4n],[1n,-2n,3n,-4n]]){
  let A=Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>t.reduce((s,x,k)=>s+w[k]*x**BigInt(i+j),0n)));
  let rhs=subs(t.length,m).reduce((s,I)=>{let v=I.reduce((x,k)=>x*w[k],1n);for(let i=0;i<I.length;i++)for(let j=i+1;j<I.length;j++)v*=(t[I[j]]-t[I[i]])**2n;return s+v},0n);
  ok(det(A)===rhs,"Hankel determinant");counts.pencilDeterminants++;
 }
 // Multiplicative-order uniqueness and deep contact count on small coprime precursor pools.
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};let ratios=[];
 for(let c0=2n;c0<=30n;c0++)for(let a0=1n;a0<c0;a0++)if(gcd(c0,a0)===1n&&[a0,c0].every(x=>{for(let p of [2n,3n,5n])while(x%p===0n)x/=p;return x===1n}))ratios.push([a0,c0]);
 for(let p of [7n,11n,13n,17n,19n,31n,41n,61n,73n,97n]){
  let Dp=1;while(p**BigInt(Dp)<=900n)Dp++;
  let seen=new Set(),ds=[0,0,0];for(let [a,b] of ratios){
   let n=mod(a*inv(b,p),p),m=1n,z=n;while(z!==1n){z=mod(z*n,p);m++}
   let hits=0;for(let [i,w] of [3n,5n,7n].entries())if(m===w||m===2n*w||m===4n*w){hits++;let v=vp(b**(4n*w)-a**(4n*w),p);ok(v>0,"order");if(v>=Dp)ds[i]++}
   ok(hits<=1,"unique exponent");let x=mod(a*inv(b,p**BigInt(Dp)),p**BigInt(Dp)).toString();ok(!seen.has(x),"ratio separation");seen.add(x);counts.primeContacts++;
  }
  for(let i=0;i<3;i++)ok(ds[i]<=4*[3,5,7][i],"deep count");
 }
 // Independently replay the two RA185 representatives' actual root cocycle formula mod 4.
 const mon=[];for(let d=0;d<=4;d++)for(let x=0;x<=4-d;x++)for(let y=0;y<=4-d-x;y++)mon.push([d,x,y,4-d-x-y]);
 function action(v,chi,s,M){
  let out=Array(mon.length).fill(0n),map=new Map(mon.map((w,i)=>[w.join(),i]));
  for(let i=0;i<v.length;i++)if(v[i]){let [d,x,y,z]=mon[i];for(let a=0;a<=x;a++)for(let b=0;b<=y;b++)for(let c=0;c<=z;c++){
   let w=[d+x-a+y-b+z-c,a,b,c],j=map.get(w.join());
   out[j]=mod(out[j]+v[i]*chi**BigInt(d+1)*choose(x,a)*choose(y,b)*choose(z,c)*s[0]**BigInt(x-a)*s[1]**BigInt(y-b)*s[2]**BigInt(z-c),M)
  }}return out;
 }
 const vec=terms=>mon.map(w=>terms.reduce((s,[x,v])=>s+(w.join()===x.join()?v:0n),0n));
 for(let p of [2,5]){
  let j=vec([[[1,2,0,1],1n],...(p===5?[[[2,1,0,1],2n]]:[])]),cor=p===2?vec([[[1,3,0,0],3n]]):vec([]);
  const gens=p===2?[[-1n,[0n,0n,0n]],[5n,[2n,12n,4n]],[1n,[4n,24n,8n]],[1n,[10n,20n,2n]]]:[[5n,[0n,0n,2n]],[1n,[2n,10n,4n]]];
  gens.forEach(([chi,s],i)=>{
   let v=j.map((x,h)=>mod(x-cor[h],4n)),a=action(v,chi,s,4n);
   let expected=vec((p===2?i===1:i===0)?[[[2,2,0,0],2n]]:[]);
   ok(a.every((x,h)=>mod(x-v[h],4n)===expected[h]),"RA185 actual root cocycle");counts.rootCocycles+=mon.length;
  });
 }
 return {counts,actual,total:Object.values(counts).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(verify(),null,2));
