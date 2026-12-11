// CP-077: exact original local nome/differential arithmetic and finite algebra tests.
// Does not verify relative prismatic comparison, global lifting, or positivity.
function verifyMomentDifferential(){
 const mod=(a,m)=>(a%m+m)%m,ok=(x,msg)=>{if(!x)throw Error(msg)};
 function vp(x,p){if(!x)return Infinity;let t=0;while(x%p===0n){x/=p;t++}return t}
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const frac=(a,b)=>{let g=gcd(a,b);return[a/g,b/g]};
 const inv=(a,m)=>{let b=m,x=1n,y=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}ok(a===1n,"nonunit");return mod(x,m)};
 const pow=(a,n,m)=>{let r=1n;a=mod(a,m);while(n){if(n&1n)r=mod(r*a,m);a=mod(a*a,m);n>>=1n}return r};
 const split=([a,b],p)=>{let v=vp(a,p)-vp(b,p);return [v,v>=0?frac(a/p**BigInt(v),b):frac(a,b/p**BigInt(-v))]};
 const ratmod=([a,b],m)=>mod(a*inv(b,m),m);
 function nome(a,b,p,N){
  let [d,u0]=split(frac(a,16n*b),p);ok(d>0,"nome domain");
  const M=p**BigInt(N),u=ratmod(u0,M),pd=p**BigInt(d);
  function f(t){let z=1n;for(let j=1;(2*j-1)*d<N;j++)z=mod(z*(1n+pow(t,BigInt(2*j),M))*inv(1n+pow(t,BigInt(2*j-1),M),M),M);return z}
  let z=u;for(let i=0;i<N+2;i++){let w=mod(u*pow(inv(f(pd*z),M),8n,M),M);if(w===z)return[d,mod(pd*z,M)];z=w}
  throw Error("nome");
 }
 function g(t,d,p,N){let M=p**BigInt(N),v=1n;for(let n=1;n*d<N;n++){let T=pow(t,BigInt(n),M);v=mod(v+8n*BigInt(n)*(n%2?-1n:1n)*T*inv(1n+T,M),M)}return v}
 let counts={actualMomentDerivatives:0,seriesIdentities:0,finiteRowNormIdentities:0,integralRootLiftTests:0,secondParityTrichotomy:0},out=[];
 function sig(n,k){let z=0n;for(let l=1;l<=n;l++)if(n%l===0)z+=BigInt(l)**BigInt(k+1);return z}
 for(const [P,A0,C0] of [[2,96,215],[3,96,215],[5,215,96],[7,119,215],[17,119,215],[43,215,96]]){
  let p=BigInt(P),A=BigInt(A0),C=BigInt(C0),N=64,M=p**BigInt(N);
  let es=[[A,C],[A**p,C**p],[C**p-(C-A)**p,C**p]];
  let xs=es.map(([a,b])=>nome(a,b,p,N));
  let [v,ratio]=split(frac(p*A*(C-A)**(p-1n),C**p-(C-A)**p),p);ok(v===0,"second endpoint derivative unit");
  let c=xs.map(([d,t],i)=>mod([1n,p,ratmod(ratio,M)][i]*inv(g(t,d,p,N),M),M));
  let res=xs.map(([d,t],i)=>{
    let S=0n,R=0n;
    for(let n=1;n*d<N;n+=2)S=mod(S+sig(n,4)*pow(t,BigInt(n),M),M);
    for(let l=1;l*d<N;l+=2){let T=pow(t,BigInt(l),M);R=mod(R+BigInt(l)**5n*T*inv(1n-T*T,M),M)}
    ok(S===R,"divisor/row derivative identity");counts.seriesIdentities++;
    let a=mod(-16n*S*c[i],M),ord=vp(a,p);
    ok(ord===d+(P===2?4:0)+(i===1?1:0),"moment derivative order "+P+" "+i+" "+ord);counts.actualMomentDerivatives++;
    return {depth:d,derivativeOrder:ord,leadingDigit:String(mod(a/p**BigInt(ord),p))};
  });
  out.push({p:P,channels:res});
 }
 for(let M=2;M<=24;M++)for(let w of [-5n,-2n,0n,2n,7n]){
  let tr=0n;
  for(let j=0;j<M;j++)for(let l=1;l<=M;l++)if((j+l)%M===j)tr+=w**BigInt(Math.floor((j+l)/M));
  ok(tr===BigInt(M)*w,"row norm trace numerator");counts.finiteRowNormIdentities++;
 }
 for(let p of [2n,3n,5n])for(let mu=1;mu<=6;mu++)for(let lam=1;lam<=8;lam++)for(let gamma=0;gamma<=7;gamma++){
  let h0=Math.max(0,mu-gamma,2*mu-gamma-lam);
  let found=-1;
  for(let h=0;h<=2*mu+1;h++){
   let M=p**BigInt(mu),rhs=p**BigInt(gamma+h);
   if(rhs%M===0n&&(p**BigInt(lam)*(rhs/M))%M===0n){found=h;break}
  }
  ok(found===h0,"two-root lifting minimality");counts.integralRootLiftTests++;
 }
 for(let a=0;a<2;a++)for(let b=0;b<2;b++){
  let x=16*a,y=64*b,possible=[];
  for(let n=2;n<=10;n++){
   let m=2**(n-2);
   if(x%Math.min(32,m)===0&&y%Math.min(128,m)===0)possible.push(n);
  }
  ok(possible.at(-1)===(a?6:b?8:10),"boundary stopping level");counts.secondParityTrichotomy++;
 }
 return {counts,out,total:Object.values(counts).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(verifyMomentDifferential(),null,2));
