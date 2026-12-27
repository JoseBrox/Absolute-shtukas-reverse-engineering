const assert=(x,m)=>{if(!x)throw Error(m)};
const pp=[2n,3n,5n,7n,11n,13n,17n],pow=(p,k)=>p**BigInt(k);
const abs=a=>a<0n?-a:a;
const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
const frac=(a,b)=>{let g=gcd(a,b);return [a/g,b/g]};
const mod=(a,M)=>(a%M+M)%M;
const inv=(x,M)=>{let a=x,b=M,s=1n,t=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[s,t]=[t,s-q*t];}assert(a===1n,"CRT unit");return mod(s,M)};
const dot=(u,v)=>u.reduce((a,x,i)=>a+x*v[i],0n);
const crt=(P,d)=>{
  const M=P.reduce((u,p,i)=>u*pow(p,d[i]),1n);
  return [M,P.map((p,i)=>{
    const u=pow(p,d[i]);
    if(u===1n)return 0n;
    const top=M/u;
    return mod(top*inv(top,u),M);
  })];
};
// Sign of an actual linear combination of log p via exact rational products.
const logSign=(P,k)=>{
  let a=1n,b=1n;
  k.forEach((v,i)=>{if(v>0n)a*=pow(P[i],v);else if(v<0n)b*=pow(P[i],-v);});
  return a>b?1:a<b?-1:0;
};
let cases=0,crtIdempotentChecks=0,layerChecks=0,balancingChecks=0,naiveCannotPay=0,partialCompensations=0,rankReadOnlyAtThree=0,absoluteHigherThanHighAtThree=0,nonuniformHigh=0;
for(let mask=1;mask<(1<<pp.length);mask++)for(let s=0;s<24;s++){
 const P=pp.filter((_,i)=>mask>>i&1);
 const h=P.map((p,i)=>1+((s+1)*(i+1)+Number(p))%7);
 const j=P.map((p,i)=>h[i]-Number(p===3n));
 const N=P.map((p,i)=>s%5===0?h[i]:s%5===1?2*h[i]:Math.max(1,j[i]+(s+Number(p)*(i+1))%5));
 if(s%3===0&&s%5>1&&P.includes(3n))N[P.indexOf(3n)]=Math.max(1,j[P.indexOf(3n)]);
 if(P.length===1&&P[0]===3n&&s===23){h[0]=1;j[0]=0;N[0]=1;}
 const [hi,e]=crt(P,N),[eff,f]=crt(P,j),[raw,a]=crt(P,h);
 assert(hi%eff===0n&&raw/ gcd(raw,3n)===eff,"actual effective target divides high");
 assert((3n*eff)%raw===0n,"literal 3i embeds into the absolute cap");
 assert(dot([-3n,2n,1n],[1n,2n,0n])===1n,"original paid split coefficients");
 if(P.length>1&&N.some(x=>x!==N[0]))nonuniformHigh++;
 if(P.length===1&&P[0]===3n&&j[0]===0)rankReadOnlyAtThree++;
 if(P.some((p,i)=>p===3n&&h[i]>N[i]))absoluteHigherThanHighAtThree++;
 for(let i=0;i<P.length;i++){
    const u=pow(P[i],N[i]);
    assert(e[i]===mod(e[i],hi)&&mod(e[i],u)===1n&&mod(e[i]*e[i]-e[i],hi)===0n,"canonical idempotent");
    assert(mod(e[i],eff)===f[i],"actual raw lower cap");
    assert(mod(3n*(e[i]-a[i]),raw)===0n,"CRT and literal paid embedding commute");
    for(let k=0;k<P.length;k++)if(i!==k)assert(mod(e[i],pow(P[k],N[k]))===0n&&mod(e[i]*e[k],hi)===0n,"orthogonal components");
    crtIdempotentChecks++;
    assert(h[i]-j[i]===Number(P[i]===3n)&&N[i]>=Math.max(1,j[i]),"only the original prime three loses a layer");layerChecks++;
 }
 assert(mod(e.reduce((x,y)=>x+y,0n),hi)===1n,"idempotents sum to unit");
 const r=j.map((q,i)=>frac(BigInt(q),BigInt(N[i])));
 let [dn,dd]=[0n,1n];
 for(const [a,b] of r)if(a*dd>dn*b)[dn,dd]=[a,b];
 const maskDen=N.map((n,i)=>dn*BigInt(n)-dd*BigInt(h[i]));
 const sign=logSign(P,maskDen); // sign(delta*T_hi - T_abs)
 if(sign>0)naiveCannotPay++;
 let [thetaNumer,thetaDen]=[h.map((w,i)=>BigInt(w-j[i])),N.map((n,i)=>dn*BigInt(n)-dd*BigInt(j[i]))];
 if(sign>=0){
    // For rational gamma=delta, theta=Nume/(Deno/dd), where Nume,Deno are actual log forms.
    assert(thetaDen.every(x=>x>=0n)&&logSign(P,thetaDen)>=0&&logSign(P,thetaDen.map((x,i)=>x-dd*thetaNumer[i]))>=0,"theta in [0,1]");
    assert(thetaDen.every((x,i)=>x===maskDen[i]+dd*thetaNumer[i]),"exact pooled generic coefficient identity");
    assert(r.some(([a,b])=>a*dd===b*dn),"minimal maximum is attained");
    if(sign>0&&thetaNumer.some(x=>x>0n))partialCompensations++;
 }else{
    // For gamma=T_abs/T_hi, the constant weights already cancel every local cost.
    assert(r.every(([a,b])=>logSign(P,h.map((w,i)=>b*BigInt(w)-a*BigInt(N[i])))>0),"constant pooling dominates all local rates");
 }
 assert(thetaNumer.reduce((x,y)=>x+y,0n)===BigInt(P.includes(3n)),"sole absolute/effective rank correction");
 balancingChecks+=P.length;cases++;
}
console.log(JSON.stringify({cases,crtIdempotentChecks,layerChecks,balancingChecks,naiveCannotPay,partialCompensations,rankReadOnlyAtThree,absoluteHigherThanHighAtThree,nonuniformHigh},null,2));
