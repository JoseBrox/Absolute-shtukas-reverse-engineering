// CP081 independent 119 tame residue and modular linear algebra check, on A43 inputs.
function tameLeading(){
 const ok=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 const inv=(a,m)=>{let x=mod(a,m),y=m,u=1n,v=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}ok(x===1n,"nonunit");return mod(u,m)};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const rat=(a,b=1n)=>{let g=gcd(a,b);if(b<0n)g=-g;return[a/g,b/g]};
 const parse=s=>{let [a,b="1"]=s.split("/");return rat(BigInt(a),BigInt(b))};
 const rmul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]),rdiv=(x,y)=>rat(x[0]*y[1],x[1]*y[0]),rsub=(x,y)=>rat(x[0]*y[1]-x[1]*y[0],x[1]*y[1]);
 const rpow=(x,n)=>n<0?rpow([x[1],x[0]],-n):rat(x[0]**BigInt(n),x[1]**BigInt(n));
 const vp=(x,p)=>{ok(x!==0n,"zero valuation");let n=0;while(x%p===0n){x/=p;n++}return n};
 function unit(x,p){let d=vp(x[0],p)-vp(x[1],p);return [d,rmul(x,rpow([p,1n],-d))]}
 function primitive(p){for(let g=2;g<p;g++){let a=1;for(let i=1;i<=p-1;i++){a=a*g%p;if(a===1){if(i===p-1)return g;break}}}throw Error("primitive")}
 const lg=(a,g,p)=>{let v=1;for(let i=0;i<p-1;i++,v=v*g%p)if(v===a)return i;throw Error("log")}
 function field(p){
  let n=1,N=8n*BigInt(p-1);while((BigInt(p)**BigInt(n)-1n)%N)n*=2;
  const pn=p**n, order=BigInt(pn)-1n;
  ok(Number.isSafeInteger(pn)&&n<=8,"field size");
  const dec=a=>{let z=[];for(let j=0;j<n;j++){z.push(a%p);a=Math.floor(a/p)}return z};
  const enc=a=>a.reduceRight((s,x)=>s*p+mod(x,p),0);
  const add=(a,b)=>{const B=dec(b);return enc(dec(a).map((x,i)=>x+B[i]))}, neg=a=>enc(dec(a).map(x=>-x)), sub=(a,b)=>add(a,neg(b));
  let f;
  const mul=(a,b)=>{
   if(!a||!b)return 0;
   let A=dec(a),B=dec(b),z=Array(2*n-1).fill(0);
   for(let i=0;i<n;i++)if(A[i])for(let j=0;j<n;j++)if(B[j])z[i+j]+=A[i]*B[j];
   for(let j=2*n-2;j>=n;j--){let c=mod(z[j],p);if(c)for(let k=0;k<n;k++)z[j-n+k]-=c*f[k]}
   return enc(z.slice(0,n))
  };
  const exp=(a,e)=>{let b=1;if(e<0n){ok(a!==0,"inverse zero");e=mod(e,order)}for(;e>0n;e>>=1n,a=mul(a,a))if(e&1n)b=mul(b,a);return b};
  const trim=a=>{a=a.map(v=>mod(v,p));while(a.length&&a.at(-1)===0)a.pop();return a};
  function rem(a,b){a=trim(a);b=trim(b);let iv=Number(inv(BigInt(b.at(-1)),BigInt(p)));while(a.length>=b.length){let j=a.length-b.length,c=a.at(-1)*iv%p;for(let i=0;i<b.length;i++)a[i+j]=mod(a[i+j]-c*b[i],p);a=trim(a)}return a}
  function pgcd(a,b){while(b.length)[a,b]=[b,rem(a,b)];return a}
  if(n===1)f=[0];else{
   let found=false;
   for(let k=1;k<pn&&!found;k++){
    f=dec(k);if(!f[0])continue;
    let X= p, y=exp(X,BigInt(p)**BigInt(n/2));
    if(pgcd([...f,1],trim(dec(sub(y,X)))).length!==1)continue;
    if(exp(y,BigInt(p)**BigInt(n/2))!==X)continue;
    found=true
   }ok(found,"irreducible polynomial")
  }
  const g=primitive(p);let omega=0;
  for(let a=2;a<pn;a++){
   let x=exp(a,order/N),b=exp(x,8n);
   if(exp(x,N/2n)===1)continue;
   if(b===0||b>=p)continue;
   let l=lg(b,g,p);if(gcd(BigInt(l),BigInt(p-1))!==1n)continue;
   let j=inv(BigInt(l),BigInt(p-1));x=exp(x,j);
   if(exp(x,8n)===g&&exp(x,N/2n)!==1){omega=x;break}
  }
  ok(omega!==0,"residue roots");
  const zeta=exp(omega,BigInt(p-1)),z4=exp(zeta,2n);
  ok(exp(zeta,4n)===p-1,"zeta8");
  const div=(a,b)=>{ok(b!==0,"field div");return mul(a,exp(b,order-1n))};
  return {p,n,f,g,omega,zeta,z4,add,sub,neg,mul,div,exp,dec,enc,order}
 }
 const lam=parse("96/215"),mu=parse("119/215");
 const P={5:{pi:parse("215/1536"),B:[0,1,1,-1],e:[1,-1]},7:{pi:parse("119/3440"),B:[1,0,0,1],e:[0,1]},17:{pi:parse("119/3440"),B:[1,0,0,1],e:[0,1]},43:{pi:parse("215/1536"),B:[0,1,1,-1],e:[1,-1]}};
 function chart(p){
  let K=field(p),{g,omega,zeta,z4,add,sub,neg,mul,div,exp}=K;
  const base=n=>mod(n,p),fr=(a,b)=>Number(mod(BigInt(a)*inv(BigInt(b),BigInt(p)),BigInt(p)));
  const L=(v,c)=>{ok(c!==0,"zero leading coefficient");return [v,c]};
  const lm=(x,y)=>L(x[0]+y[0],mul(x[1],y[1])),ld=(x,y)=>L(x[0]-y[0],div(x[1],y[1])),lp=(x,j)=>L(x[0]*j,exp(x[1],BigInt(j))),ln=x=>[x[0],neg(x[1])];
  const la=(x,y)=>x[0]!==y[0]?(x[0]<y[0]?x:y):L(x[0],add(x[1],y[1]));
  function lr(x){
   let [d,u]=unit(x,BigInt(p));u=rdiv(u,rpow(unit(P[p].pi,BigInt(p))[1],d));
   let a=Number(mod(u[0]*inv(u[1],BigInt(p)),BigInt(p)));return [4*d,a]
  }
  function rr(x,n){let [v,c]=lr(x),l=lg(c,g,p);ok(8%n===0,"root lead val");return L(v/n,exp(omega,BigInt(8*l/n)))}
  const unity=[0,1];
  const scale=p===5||p===43?lr(rmul([-4n,1n],lam)):[0,4];
  const rootScale=p===5||p===43?rr(rmul([-4n,1n],lam),2):[0,2];
  function fpair(a,c,sig=1,ord=8){
   a=mod(a,ord);c=mod(c,ord);ok(a%2||c%2,"primitive torsion");
   let z=exp(omega,BigInt(8*(p-1)/ord)*BigInt(a)),x,y;
   if(c===0){x=L(0,div(z,exp(sub(1,z),2n)));y=L(0,div(mul(z,add(1,z)),exp(sub(1,z),3n)))}
   else if(c<ord/2){x=L(8*c/ord,z);y=x}
   else if(c>ord/2){x=L(8*(ord-c)/ord,exp(z,-1n));y=ln(x)}
   else {x=L(4,add(z,exp(z,-1n)));y=L(4,sub(z,exp(z,-1n)))}
   return P[p].e.map(e=>{
    let n;
    if(e===0){
     n=c===0?lm(x,la(x,L(0,fr(1,2)))):lm(x,L(0,fr(1,2)))
    }else{
     let d=L(4,base(-e));
     n=c===ord/2?d:la(lp(x,2),d)
    }
    let ans=lm(ld(n,y),rootScale);
    return sig===1?ans:ln(ans)
   })
  }
  const lin=(A,B,i,j)=>[A[0]*i+B[0]*j,A[1]*i+B[1]*j];
  const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
  const sign=(x,y)=>{ok(x[0]===y[0],"sign valuations "+x+" "+y);if(x[1]===y[1])return 0;if(x[1]===neg(y[1]))return 1;throw Error("not signs "+x+" "+y)};
  const egt=(x,gen)=>gen===0?L(x[0],exp(x[1],BigInt(p))):L(x[0],mul(exp(z4,BigInt(x[0])),x[1]));
  function rootSign(x,y,gen,a){
   // w^2=y; sign of g(w)/(x^a w^(1-2a)), where a=chi_y(g) for the conjugated radical.
   let yy;
   if(gen===0)yy=L(y[0]*a,exp(y[1],BigInt((p-1)/2+a)));
   else yy=L(y[0]*a,mul(exp(zeta,BigInt(y[0])),exp(y[1],BigInt(a))));
   return sign(ld(yy,lp(x,a)),unity)
  }
  const Kodd=x=>{let [v,u]=lr(x);return [lg(u,g,p),v/4]};
  return {K,p,lr,rr,unity,scale,rootScale,fpair,lin,L,lm,ld,lp,ln,la,eq,sign,egt,rootSign,Kodd,lam,mu}
 }
 return {field,chart,mod,inv,rat,parse,rmul,rdiv,rsub,rpow,unit,lg,P,lam,mu,ok}
}

function evaluate119(T){
const {ok,mod,inv,parse}=T, id=[1,0,0,1];
const mm=(g,h,m)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,m));
const det=(g,m)=>mod(g[0]*g[3]-g[1]*g[2],m),mi=(x,m)=>Number(inv(BigInt(x),BigInt(m)));
const inv2=(g,m)=>[g[3],-g[1],-g[2],g[0]].map(x=>mod(x*mi(det(g,m),m),m));
function mpow(g,e,m){if(e<0)return mpow(inv2(g,m),-e,m);let h=id;while(e){if(e%2)h=mm(h,g,m);g=mm(g,g,m);e=Math.floor(e/2)}return h}
const bin=(n,k)=>{if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n+1-i)/BigInt(i);return v};
const rho=(g,m)=>{let [a,b,c,d]=g.map(BigInt),q=a*d-b*c;return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>{let s=0n;for(let h=Math.max(0,i-j);h<=Math.min(i,4-j);h++)s+=bin(4-j,h)*bin(j,i-h)*a**BigInt(4-j-h)*c**BigInt(h)*b**BigInt(j-i+h)*d**BigInt(i-h);return Number(mod(q*s,BigInt(m)))}))};
const row=g=>rho(g,512)[3].map((x,i)=>{let z=x-+(i===3);ok(z%4===0,"divided row");return mod(z/4,128)});
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),ap=(A,x,m)=>A.map(r=>mod(dot(r,x),m));
function solve(A,b,m){
 A=A.map((r,i)=>r.concat(b[i]).map(x=>mod(x,m)));let n=A[0].length-1,N=A.length,k=0,perm=Array.from({length:n},(_,i)=>i);
 while(k<Math.min(n,N)){let d=m,bi=-1,bj=-1;for(let i=k;i<N;i++)for(let j=k;j<n;j++){let v=A[i][j];if(v&&(v&-v)<d){d=v&-v;bi=i;bj=j}}if(bi<0)break;
  [A[k],A[bi]]=[A[bi],A[k]];for(let i=0;i<N;i++)[A[i][k],A[i][bj]]=[A[i][bj],A[i][k]];[perm[k],perm[bj]]=[perm[bj],perm[k]];
  let u=mi(A[k][k]/d,m/d);A[k]=A[k].map(x=>mod(u*x,m));if(A[k][n]%d)return null;
  for(let i=k+1;i<N;i++){let q=A[i][k]/d;ok(Number.isInteger(q),"pivot");for(let j=k;j<=n;j++)A[i][j]=mod(A[i][j]-q*A[k][j],m)}k++;
 }
 for(let i=k;i<N;i++)if(A[i][n])return null;
 let x=Array(n).fill(0),out=x.slice();for(let i=k-1;i>=0;i--){let v=mod(A[i][n]-dot(A[i].slice(0,n),x),m);ok(v%A[i][i]===0,"solve");x[i]=v/A[i][i]}for(let i=0;i<n;i++)out[perm[i]]=x[i];return out
}
const out=[];let matrixChecks=0,localChecks=0;
for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4){
 const t=row([a,b,c,d]);ok(t[0]%8===0&&2*t[4]%8===4*(b/2%2)&&4*t[2]%8===4*(c/2%2),"contraction");matrixChecks++;
}
for(let p of [5,7,17,43]){
 const C=T.chart(p),F=C.K,{L,lr,rr,lp,lm,ld,ln,la,sign,eq,egt,Kodd,unity}=C;
 const [log,v]=Kodd(T.mu),k=v*(p-1)/2-log;
 const values=[];
 for(let frame=0;frame<2;frame++){
  let b=T.P[p].B.slice();if(frame){b[1]*=3;b[3]*=3}
  const gs=[[p,0,0,1],[1,2,0,1]].map(g=>{g=mm(mm(inv2(b,512),g,512),b,512);return g[3]%4===3?g.map(x=>mod(-x,512)):g});
  const g=mm(mpow(gs[0],v,512),mpow(gs[1],k,512),512),t=row(g);
  ok(g[2]/2%2===0,"Steinberg Artin");
  const D=gs.flatMap(g=>rho(g,128).map((r,i)=>r.map((x,j)=>mod(x-+(i===j),128))));
  const A=Array.from({length:5},(_,i)=>D.map(r=>r[i])),z=solve(A,t,128);ok(z!==null&&ap(A,z,128).join()===t.join(),"primitive choice");
  ok(16*t[0]%128===0&&64*t[4]%128===0,"ignored offset");
  // Actual s from the marked B_4, via the independently implemented Tate f1.
  const sb=C.fpair(b[1],b[3])[1],s=lp(sb,2),sa=lm(lr(parse("215")),s);
  ok(eq(lp(sa,2),lr(parse("25585"))),"norm radicand");
  let C0=la(lr(parse("160")),sa);
  for(let o=1;o<8;o+=2){
   const ori=mi(o,8),sqrt15=lm(rr(parse("3"),2),rr(parse("5"),2)),rt=lm(lr(parse("6")),sqrt15);
   const root540=rr(parse("540"),2),off=sign(rt,root540);
   const raw=[-119,64715,540,1290].map(x=>Kodd([BigInt(x),1n]));
   const X=gs.map((gg,j)=>{
    let a=raw.map((r,i)=>mod(ori*r[j]+(i===2?(det(gg,8)-1)*off:0),8));
    return [mod(16*(a[0]+2*a[1]),128),0,64*(a[3]%2),0,mod(32*a[2],128)]
   }).flat();
   const w=solve(D,X,128);ok(w!==null&&ap(D,w,128).join()===X.join(),"119 local primitive");
   // Evaluate target-indexed h(g)=sign(g(h_{chi_a(g)})/h0).
   // Use actual tame action F^v I^k on leading monomials, and
   // h0^2=C0, h1*h0=sqrt15. No root of C0 has to be chosen.
   function act(x){let z=F.mul(x[1],F.exp(F.z4,BigInt(k*x[0])));let pow=v===1?BigInt(p):inv(BigInt(p),F.order);return L(x[0],F.exp(z,pow))}
   let a=sign(act(sa),sa),e=a?-1:1;
   let P=v===1?BigInt(p):inv(BigInt(p),2n*F.order);
   let lead=L(C0[0]*(e-1)/2,F.mul(F.exp(C0[1],(P*BigInt(e)-1n)/2n),F.exp(F.zeta,P*BigInt(e*k*C0[0]))));
   if(a)lead=lm(act(sqrt15),lead);
   const h=sign(lead,unity),q=mod(64*h-dot(t,w),128);
   values.push({frame,ori,off,h,contraction:mod(dot(t,w),128),q});localChecks++;
  }
 }
 const set=[...new Set(values.map(x=>x.q))];ok(set.length===1&&set[0]===({5:0,7:64,17:64,43:0})[p],"119 singleton");out.push({p,v,k,values,set});
}
ok(out.reduce((s,x)=>s+x.set[0],0)%128===0,"119 sum");
return {matrixChecks,localChecks,out,sum:0};
}
console.log(JSON.stringify(evaluate119(tameLeading()),null,2));
