// CP081: exact leading-term local enumeration, not independent global frame realization.
// CP081, exact tame leading coefficient model; audit scope in checkpoint.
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
function checkLeading(){
 const K=tameLeading();let data=[];
 for(let p of [5,7,17,43]){
  let c=K.chart(p),{K:F,fpair,lin,lp,lm,ld,sign,ln,rr,la,L,unity,eq}=c,rows=[];
  for(let frame=0;frame<2;frame++){
   let b=K.P[p].B,A=[b[0],b[2]],B=[b[1]*(frame?3:1),b[3]*(frame?3:1)];
   let a0=fpair(...A)[0],b1=fpair(...B)[1],r=lp(a0,2),s=lp(b1,2);
   K.ok(eq(lp(r,2),c.lr(c.lam))&&eq(lp(s,2),c.lr(c.mu)),"r,s square");
   for(let o=1;o<8;o+=2){
    let ig=F.exp(F.zeta,2n*BigInt(o)),s2=F.add(F.exp(F.zeta,BigInt(o)),F.exp(F.zeta,-BigInt(o)));
    let u=ld(fpair(...lin(A,B,1,2))[0],a0),v=ld(fpair(...lin(A,B,2,1))[1],b1);
    if(!eq(u,[0,F.neg(ig)])||!eq(v,[0,ig]))continue;
    let row=[0,1].map(i=>lm(L(0,s2),lm(...fpair(...lin(A,B,2*i,1)))));
    let col=[0,1].map(j=>lm(L(0,F.mul(s2,ig)),lm(fpair(...lin(A,B,1,2*j))[0],fpair(...lin(A,B,1,2*(1-j)))[1])));
    let vs=sign(lm(...row),lm(...col));
    let prodSign=sign(lm(...row),lm(L(0,F.mul(p-2,ig)),lm(r,s)));
    rows.push({frame,o,r:F.dec(r[1]),rVal:r[0],s:F.dec(s[1]),sVal:s[0],vs,prodSign,row:row.map(x=>[x[0],F.dec(x[1])]),col:col.map(x=>[x[0],F.dec(x[1])])});
   }
  }
  data.push({p,n:c.K.n,pol:c.K.f,g:c.K.g,zeta:c.K.dec(c.K.zeta),rows})
 }
 return data;
}

function evaluateLocal(T,candidates){
 const {ok,mod,inv,parse,rat,rmul,rdiv,rsub,rpow,unit,lam,mu}=T;
 const W=[
 [0,0,16,0,8,0,16,8,16,4,4,0,8,0,0,0,0,8,0,8,8,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,8,0,0,0,8,8,1,0,0,0,0,0,0,0,0,1],
 [24,0,0,0,8,0,16,8,16,4,4,0,8,0,0,12,0,0,0,8,8,0,8,0,0,4,0,8,0,0,0,0,0,0,0,12,8,8,0,8,12,0,8,8,8,5,0,0,0,0,4,0,0,0,1],
 [0,0,16,0,24,0,16,8,16,4,4,0,8,0,0,0,0,0,0,0,8,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,8,0,1,0,0,0,0,0,0,0,0,1],
 [8,0,0,0,24,0,16,8,16,4,4,0,8,0,0,4,0,8,0,0,8,0,0,0,8,4,0,8,0,0,0,0,0,0,0,4,8,8,0,0,4,0,8,8,0,5,0,0,0,0,4,0,0,0,1]
 ];
 const STEP=[2,4,4,1,1,1],PARAMS=[parse("2"),lam,mu,parse("3"),parse("5"),parse("7")],BAS=[-1n,2n,3n,5n,7n,17n,43n];
 const chunk=(x,n)=>Array.from({length:x.length/n},(_,i)=>x.slice(i*n,(i+1)*n));
 const id=[1,0,0,1],mm=(g,h,m)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,m));
 const det=(g,m)=>mod(g[0]*g[3]-g[1]*g[2],m),mi=(x,m)=>Number(inv(BigInt(x),BigInt(m)));
 const inv2=(g,m)=>[g[3],-g[1],-g[2],g[0]].map(x=>mod(x*mi(det(g,m),m),m));
 const bin=(n,k)=>{if(k<0||k>n)return 0;let v=1;for(let i=1;i<=k;i++)v=v*(n-i+1)/i;return v};
 const rho=(g,m)=>{let [a,b,c,d]=g,q=det(g,m);return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>{let s=0;for(let h=Math.max(0,i-j);h<=Math.min(i,4-j);h++)s+=bin(4-j,h)*bin(j,i-h)*a**(4-j-h)*c**h*b**(j-i+h)*d**(i-h);return mod(q*s,m)}))};
 const row=(g)=>rho(g,128)[3].map((x,i)=>{let y=x-+(i===3);ok(y%4===0,"row");return mod(y/4,32)});
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),ap=(A,x,m)=>A.map(r=>mod(dot(r,x),m));
 const avadd=(x,y,m)=>x.map((v,i)=>mod(v+y[i],m));
 const eps=g=>{let [a,b,c,d]=g,q=det(g,8);return [+(q===3||q===5),mod(c/2+2*((a-1)/2)*(1-(c/2)%2),4),mod(b/2+2*((d-1)/2)*(1-(b/2)%2),4),0,0,0]};
 const log5=(v,m)=>{let u=1;for(let i=0;i<m/4;i++,u=u*5%m)if(u===v)return i;throw Error("log5")};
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
 function makeCoc(case0){
  let AV=chunk(W[case0].slice(0,30).map(x=>2*x%32),5),B0=chunk(W[case0].slice(30).map(x=>2*x%32),5),BV=[4,0,1,2,3].map(i=>B0[i]);
  let gg=[[1,0,2,1],[31,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1]],ords=[16,2,8,8,16],one={g:id,k:Array(6).fill(0),x:Array(5).fill(0)};
  const multi=(X,Y)=>({g:mm(X.g,Y.g,32),k:avadd(X.k,Y.k.map(v=>v*det(X.g,32)),32),x:avadd(X.x,ap(rho(X.g,32),Y.x,32),32)});
  const pw=gg.map((g,i)=>{let a=[one],h={g,k:eps(g),x:BV[i]};for(let j=0;j<ords[i];j++)a.push(multi(a.at(-1),h));return a});
  const memo=new Map();
  function normal(g){
   let key=g.join();if(memo.has(key))return memo.get(key);
   let [a,b,c,d]=g,ai=mi(a,32),s=+(a%4===3),i=mod(c*ai,32)/2,j=mod(b*ai,32)/2,u=log5(mod(s?-a:a,32),32),v=log5(det(g,32)*ai%32,32),z=one;
   for(let [t,l] of [i,s,u,v,j].entries())z=multi(z,pw[t][l]);ok(z.g.join()===key,"normal");memo.set(key,z);return z;
  }
  function coc(g,k){let z=normal(g.map(x=>mod(x,32))),d=k.map((x,i)=>mod(x-z.k[i],32));ok(d.every((x,i)=>x%STEP[i]===0),"K coset");let out=z.x.map((x,j)=>mod(x+d.reduce((s,v,i)=>s+v/STEP[i]*AV[i][j],0),32));return out}
  return {AV,coc}
 }
 const proj=x=>{ok(x.every((v,i)=>v%([2,16,16,16,2][i])===0),"project");return [x[4]/2%8,mod(x[0]/2+(x[1]+x[2])/16,2)]};
 function gauss(g){return [mod(g[1]/2*mi(g[0],8),8),mod(g[2]/2*mi(g[0],8),8)]}
 const cA=g=>g[2]/2%2,cB=g=>g[1]/2%2,cS=g=>(g[0]-1)/2%2,F0=g=>log5(mod(g[0]%4===3?-g[0]:g[0],32),32);
 // The actual good-frame row/column sign calculation (A42), independently expressed over F_2857.
 function goodRows(){
  const p=2857, l=96*mi(215,p)%p, mu=mod(1-l,p), A=[231,2726],B=[262,2508],i4=896,s2=200;
  function ec(P,Q){if(!P)return Q;if(!Q)return P;let [x,y]=P,[u,v]=Q;if(x===u&&mod(y+v,p)===0)return null;let t=x===u?mod((3*x*x-2*(1+l)*x+l)*mi(2*y,p),p):mod((v-y)*mi(u-x,p),p);let z=mod(t*t+1+l-x-u,p);return[z,mod(t*(x-z)-y,p)]}
  const em=(n,P)=>{let Q=null;for(let j=0;j<mod(n,8);j++)Q=ec(Q,P);return Q};
  const pt=(a,c)=>ec(em(a,A),em(c,B));
  const f0=([x,y])=>mod((x*x-l)*mi(2*y,p),p),f1=([x,y])=>mod(((x-1)**2-mu)*mi(2*y,p),p);
  const ru=[0,1].map(j=>mod(s2*f0(pt(2*j,1))*f1(pt(2*j,1)),p)),cv=[0,1].map(j=>mod(s2*f0(pt(1,2*j))*i4*f1(pt(1,2*(1-j))),p));
  ok(ru[0]===954&&ru[1]===1087&&cv[0]===1026&&cv[1]===309,"good frame");
  return g=>{let [a,b,c,d]=g.map(x=>mod(x,8)),aa=c/2%2,bb=b/2%2,sg=(a-1)/2%2,ch=det(g,8),ch2=+(ch===3||ch===5);
   let Q=pt(b+2*bb*a,d+2*bb*c),gu=mod((-1)**ch2*s2*f0(Q)*f1(Q),p);
   let P0=pt(a+2*aa*b,c+2*aa*d),P1=pt(a+2*(1-aa)*b,c+2*(1-aa)*d),gv=mod((-1)**(ch2+sg)*s2*f0(P0)*i4*f1(P1),p);
   let r=gu*mi(ru[0],p)%p,s=gv*mi(cv[0],p)%p;ok([1,p-1].includes(r)&&[1,p-1].includes(s),"good sign");return [+(r===p-1),+(s===p-1)]
  }
 }

 const good=goodRows();
 const p=41,lg=96*mi(215,p)%p,leg=(x)=>{let a=mod(x,p);if(!a)return 0;let z=1;for(let i=0;i<20;i++)z=z*a%p;return z===1?1:-1};
 const tr=-Array.from({length:p},(_,x)=>leg(x*(x-1)*(x-lg))).reduce((a,b)=>a+b,0);
 ok(tr===10,"actual good prime trace");
 const g0=T.field(p).g,logs=Array.from({length:p-1},(_,i)=>Number(T.mod(BigInt(g0)**BigInt(i),BigInt(p))));
 const vals=PARAMS.map(([a,b],i)=>{let z=Number(mod(a*inv(b,41n),41n));if(i===1)z=mi(z,p);return logs.indexOf(z)});
 ok(vals.every(i=>i>=0),"unit logs");
 const cases=[2,3],cocs=cases.map(makeCoc),allowed=cases.map(()=>new Set());let matrices=0,cochains=0;
 const read=(g,x)=>{let [Y,Z]=proj(x),[R,S]=gauss(g),A=cA(g),B=cB(g),C0=A^B^cS(g),[Tr,Tc]=good(g);ok((Y-S)%4===0,"mod4");return [mod((Y-S)/4,2)^(Math.floor(S/2)%2)^Tc^(A*C0),Math.floor(R/2)%2^Z^Tr]};
 for(let a=1;a<32;a+=2)for(let b=0;b<32;b+=2)for(let c=0;c<32;c+=2)for(let d=1;d<32;d+=4){
  let g=[a,b,c,d];if(det(g,32)!==9||mod(a+d,32)!==tr||cA(g)!==+(leg(1290)===-1)||cB(g)!==+(leg(25585)===-1))continue;
  matrices++;
  for(let o of [1,3,5,7]){
   let k=vals.map(x=>mod(o*x,8));if(!eps(g).every((x,i)=>mod(k[i]-x,STEP[i])===0))continue;
   cocs.forEach((v,i)=>{allowed[i].add(read(g,v.coc(g,k)).join());cochains++});
  }
 }
 const al=allowed.map(x=>[...x].sort());ok(al.every(x=>x.join(";")==="0,0;1,1"),"good prime patterns");
 const surviving=candidates.filter(q=>al[q.case-2].includes([+(leg(q.alpha)===-1),+(leg(q.beta)===-1)].join()));
 ok(surviving.length===8&&surviving.every(q=>q.case===3),"case3 forced");
 return {trace:tr,matrices,cochains,allowed:al,surviving:surviving.map(q=>[q.alpha,q.beta])};
}

const candidates=[{"case":2,"alpha":-51170,"beta":-17,"gamma":1,"xs":["128/1505","42/17"],"swaps":[[0,1],[0,2],[0,3],[0,6],[1,3],[1,4],[1,6],[2,5],[4,5]]},{"case":2,"alpha":-51170,"beta":17,"gamma":129,"xs":["1/10","1505/1377","17/42"],"swaps":[[1,2],[1,3],[1,4],[2,4],[2,6],[3,4],[3,6],[4,6]]},{"case":2,"alpha":51170,"beta":-17,"gamma":301,"xs":["21/17","306/5","301/256"],"swaps":[[0,1],[0,2],[0,3],[0,6],[1,3],[1,4],[1,6],[2,5],[3,5],[5,6]]},{"case":2,"alpha":51170,"beta":17,"gamma":21,"xs":["8/17","28/243","96/215"],"swaps":[[1,3],[1,4],[1,6],[2,5],[4,5]]},{"case":2,"alpha":-357,"beta":-42,"gamma":129,"xs":["1/10","128/1505","42/17"],"swaps":[[0,1],[0,2],[0,3],[0,6],[1,2],[1,3],[1,4],[2,3],[2,5],[3,6],[4,5]]},{"case":2,"alpha":-357,"beta":42,"gamma":1,"xs":["1505/1377","17/42"],"swaps":[[1,3],[1,4],[1,6],[2,3],[2,4],[2,6],[3,4],[4,6]]},{"case":2,"alpha":357,"beta":-42,"gamma":21,"xs":["8/17","28/243","215/96"],"swaps":[[0,1],[0,2],[0,3],[0,6],[1,3],[1,4],[1,6],[2,5],[4,5]]},{"case":2,"alpha":357,"beta":42,"gamma":301,"xs":["4/21","5/306","45/301"],"swaps":[[1,2],[1,3],[1,4],[1,5],[2,3],[2,4],[2,5],[2,6],[3,4],[4,6],[5,6]]},{"case":3,"alpha":-51170,"beta":-42,"gamma":129,"xs":["1/10","243/28","18/17"],"swaps":[[0,1],[0,2],[0,3],[0,6],[1,2],[1,5],[1,6],[2,4],[2,6],[3,4],[3,5],[3,6],[4,5],[4,6],[5,6]]},{"case":3,"alpha":-51170,"beta":42,"gamma":1,"xs":["16807/14620","17/42"],"swaps":[[1,3],[1,4],[1,6],[2,3],[2,4],[2,6],[3,4],[4,6]]},{"case":3,"alpha":51170,"beta":-42,"gamma":21,"xs":["9/8","243/215","8/17"],"swaps":[[0,1],[0,2],[0,3],[0,6],[1,2],[1,3],[1,5],[1,6],[3,5],[4,5],[5,6]]},{"case":3,"alpha":51170,"beta":42,"gamma":301,"xs":["1/10","28/243","8/17"],"swaps":[[1,2],[1,5],[1,6],[3,4],[3,5],[3,6],[4,5],[5,6]]},{"case":3,"alpha":-357,"beta":-17,"gamma":1,"xs":["243/28","18/17"],"swaps":[[0,1],[0,2],[0,3],[0,6],[1,5],[2,3],[2,4],[2,6],[3,4],[3,5],[4,5],[4,6],[5,6]]},{"case":3,"alpha":-357,"beta":17,"gamma":129,"xs":["1/10","16807/14620","17/42"],"swaps":[[1,2],[1,3],[1,4],[2,4],[2,6],[3,4],[3,6],[4,6]]},{"case":3,"alpha":357,"beta":-17,"gamma":301,"xs":["18","243/215","36/85"],"swaps":[[0,1],[0,2],[0,3],[0,6],[1,5],[2,3],[2,4],[2,6],[3,6],[4,5],[4,6],[5,6]]},{"case":3,"alpha":357,"beta":17,"gamma":21,"xs":["28/243","8/17"],"swaps":[[1,5],[2,3],[2,4],[2,6],[3,4],[3,5],[4,5],[4,6],[5,6]]}];





console.log(JSON.stringify(evaluateLocal(tameLeading(),candidates),null,2));
