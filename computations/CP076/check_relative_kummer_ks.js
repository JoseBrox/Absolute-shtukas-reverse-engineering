// CP-076: actual local Kummer variations and elementary evaluation/Euler checks.
// Independent of any assertion of supported higher descent or global positivity.
function verify(){
 const count={nome:0,relativeDerivatives:0,relativeVariations:0,dualIdeal:0,toricEuler:0};
 const check=(v,s)=>{if(!v)throw Error(s)};
 const mod=(a,m)=>(a%m+m)%m;
 const vp=(x,p)=>{if(x===0n)return Infinity;let n=0;while(x%p===0n){x/=p;n++}return n};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const inv=(a,m)=>{let b=m,x=1n,y=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}check(a===1n,"nonunit");return mod(x,m)};
 const pow=(a,n,m)=>{let r=1n;a=mod(a,m);while(n){if(n&1n)r=mod(r*a,m);a=mod(a*a,m);n>>=1n}return r};
 const frac=(a,b)=>{let g=gcd(a,b);return [a/g,b/g]};
 const split=([a,b],p)=>{let v=vp(a,p)-vp(b,p);return [v,v>=0?frac(a/p**BigInt(v),b):frac(a,b/p**BigInt(-v))]};
 const ratmod=([a,b],m)=>mod(a*inv(b,m),m);
 const endpoints=([a,b],p)=>[[a,b],frac(a**p,b**p),frac(b**p-(b-a)**p,b**p)];
 function nome([a,b],p,N){
  const M=p**BigInt(N),[d,u0]=split(frac(a,16n*b),p),u=ratmod(u0,M);
  check(d>0,"nome domain");
  const pd=p**BigInt(d);
  function f(t){let z=1n;for(let j=1;(2*j-1)*d<N;j++)z=mod(z*(1n+pow(t,BigInt(2*j),M))*inv(1n+pow(t,BigInt(2*j-1),M),M),M);return z}
  let z=u;
  for(let i=0;i<N+2;i++){let w=mod(u*pow(inv(f(pd*z),M),8n,M),M);if(w===z){count.nome++;return[d,z,mod(pd*z,M)]}z=w}
  throw Error("nonconvergence");
 }
 function logunit(u,p,N){
  let M=p**BigInt(N),v=p===2n?(mod(u,4n)===1n?u:-u):pow(u,p-1n,M),w=mod(v-1n,M),s=0n;
  for(let j=1;j<=2*N+2;j++){let J=BigInt(j),q=p**BigInt(vp(J,p)),term=pow(w,J,M*q)/q*inv(J/q,M);s=mod(s+(j%2?term:-term),M)}
  return p===2n?s:mod(s*inv(p-1n,M),M)
 }
 function g(t,d,p,N){let M=p**BigInt(N),v=1n;for(let n=1;n*d<N;n++){let T=pow(t,BigInt(n),M);v=mod(v+8n*BigInt(n)*(n%2?-1n:1n)*T*inv(1n+T,M),M)}return v}
 const out=[];
 for(const [P,A0,C0] of [[2,96,215],[3,96,215],[5,215,96],[7,119,215],[17,119,215],[43,215,96]]){
  const p=BigInt(P),A=BigInt(A0),C=BigInt(C0),N=32,M=p**32n,s=p===2n?4n:p,m=M/s;
  const es=endpoints([A,C],p),ts=es.map(x=>nome(x,p,N)),d=ts.map(x=>BigInt(x[0])),l=ts.map(x=>{let v=logunit(x[1],p,N);check(v%s===0n,"log normalization");return v/s});
  const r=[d[1]*l[2]-d[2]*l[1],d[2]*l[0]-d[0]*l[2],d[0]*l[1]-d[1]*l[0]].map(x=>mod(x,m));
  check(r.some(x=>x%p!==0n)&&mod(r.reduce((z,x,i)=>z+x*d[i],0n),m)===0n&&mod(r.reduce((z,x,i)=>z+x*l[i],0n),m)===0n,"relation");
  const [v,ratio]=split(frac(p*A*(C-A)**(p-1n),C**p-(C-A)**p),p);
  check(v===0,"derivative order");
  const xd=[1n,p,ratmod(ratio,m)],c=ts.map((t,i)=>mod(xd[i]*inv(g(t[2],t[0],p,N),m),m));
  const kr=mod(r.reduce((z,x,i)=>z+x*c[i],0n),m),ord=vp(kr,p);
  check(ord===(P===2?4:0),"KS order");count.relativeDerivatives++;
  for(let j=ord+1;j<=ord+3;j++)for(const u of [1n,-1n,2n,-3n,5n])if(u%p!==0n){
   const S=u*p**BigInt(j),newts=endpoints(frac(A*(1n+S),C),p).map(x=>nome(x,p,N));let val=1n;
   newts.forEach((t,i)=>{check(t[0]===ts[i][0],"contact");val=mod(val*pow(mod(t[1]*inv(ts[i][1],M),M),r[i],M),M)});
   check(vp(val-1n,p)===ord+j&&vp(mod(val*val-1n,M),p)===ord+j+vp(2n,p)&&mod(val-1n-kr*S,p**BigInt(2*j))===0n,"relative variation");count.relativeVariations++;
  }
  out.push({p:P,r:r.map(x=>String(mod(x,p**8n))),derivatives:c.map(x=>String(mod(x,p**8n))),kappa:String(mod(kr,p**8n)),order:ord,squaredOrder:ord+vp(2n,p),leadingDigit:String(mod(kr/p**BigInt(ord),p))});
 }
 for(const p of [2n,3n,5n])for(let n=1;n<=3;n++){let M=p**BigInt(n);for(let a=0n;a<M;a++)for(let b=0n;b<M;b++){const g=gcd(gcd(a,b),M);check(g===p**BigInt(Math.min(vp(a,p),vp(b,p),n))&&(M/g)*g===M,"transpose evaluation ideal");count.dualIdeal++}}
 const choose=(n,k)=>{let z=1;for(let j=1;j<=k;j++)z=z*(n-j+1)/j;return z};
 for(let r=1;r<=16;r++)for(let m=1;m<=20;m++){let H=Array(r+3).fill(0);H[0]=m;H[1]=2*m;for(let b=1;b<=r;b++)H[b+1]+=m*choose(r,b);check(H.reduce((z,x,i)=>z+(i%2?-x:x),0)===0,"Euler length");count.toricEuler++}
 return {counts:count,total:Object.values(count).reduce((a,b)=>a+b,0),relative:out}
}
console.log(JSON.stringify(verify(),null,2));
