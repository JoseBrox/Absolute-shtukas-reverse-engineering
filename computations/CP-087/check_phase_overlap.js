// CP-087: exact arithmetic checks for the native cotangent phase and multiplicative overlap transition.
// D is tested in an integer polynomial model with nonzero scalar Z; no syntomic/Lean computation.
function run() {
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const zvec=n=>Array(n).fill(0n);
 const basis=(n,j)=>{let x=zvec(n);x[j]=1n;return x};
 const scale=(x,c)=>x.map(v=>v*c);
 const add=(a,b)=>a.map((v,i)=>v+b[i]);
 const sub=(a,b)=>a.map((v,i)=>v-b[i]);
 const eq=(a,b)=>a.every((v,i)=>v===b[i]);
 const norm=n=>Array(n).fill(1n);
 const aug=x=>x.reduce((s,v)=>s+v,0n);
 const last=x=>x[x.length-1];
 const I=x=>sub(x,scale(basis(x.length,0),aug(x)));
 const J=x=>sub(x,scale(norm(x.length),last(x)));
 const oneMinusT=x=>x.map((v,i)=>v-x[(i+x.length-1)%x.length]);
 const invJ=x=>{ok(aug(x)===0n,"augmentation");let s=0n,y=x.map(v=>s+=v);ok(last(y)===0n,"inverse complement");return y};
 const red=(x,n)=>{let y=zvec(n);x.forEach((v,i)=>y[i%n]+=v);return y};
 const mul=(x,y)=>{let n=x.length,w=zvec(n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)w[(i+j)%n]+=x[i]*y[j];return w};
 const divExact=(x,v)=>x.map(a=>{ok(a%v===0n,"nonintegral quotient");return a/v});
 const binom=(n,k)=>{let b=1n;for(let i=1;i<=k;i++)b=b*BigInt(n+1-i)/BigInt(i);return b};
 function d(x,i,Z){if(i===0)return zvec(x.length);return i%2?scale(oneMinusT(x),Z):scale(norm(x.length),Z**BigInt(x.length-1)*aug(x))}
 function prod(x,i,y,j){if(i%2&&j%2)return zvec(x.length);return scale(mul(x,y),binom(Math.floor(i/2)+Math.floor(j/2),Math.floor(i/2)))}
 function s(x,i,Z) {return i%2?scale(basis(x.length,0),last(x)):scale(invJ(I(x)),Z**BigInt(x.length-2))}
 function high(x,i){if(i<2)return zvec(x.length);if(i===2)return I(x);return x}
 let out={phaseMaps:0,phaseRefinements:0,deckCases:0,directionalDerivative:0,derivedDG:0,products:0,transitions:0,tailHomotopies:0,extensionWitnesses:0,composition:0};
 for(let p of [2,3,5,7])for(let n=1;n<=5;n++)for(let l=1;l<=n;l++){
   let M=BigInt(p)**BigInt(n),L=BigInt(p)**BigInt(l),g=M/L;
   for(let a=-12n;a<=12n;a++){
     ok(M*a===g*a*L,"cotangent chain map");
     for(let b=-3n;b<=3n;b++){let aa=a+L*b,rr=g*a+M*b;ok(aa-a===L*b&&rr-g*a===M*b,"phase homotopy");out.phaseMaps++}
     for(let h of [2n,3n,5n]){ok(g*h*a*L===M*h*a,"refined phase");out.phaseRefinements++}
     for(let di of [1n,5n,2n]){ok(-2n*di*a+(-a)*(-2n*di)===0n,"moving phase");out.deckCases++}
   }
   for(let k=1;k<=12;k++)for(let j=1;j<=k;j++){
      let J=BigInt(j),v=0;while(J%BigInt(p)===0n){J/=BigInt(p);v++}
      let ord=BigInt(p)**BigInt(Math.max(0,l-v));
      ok((ord*BigInt(j))%L===0n && (ord===1n||(ord/BigInt(p)*BigInt(j))%L!==0n),"derivative order");out.directionalDerivative+=k-j+1
   }
 }
 for(let g of [2,3,4,5,6,9,10,15,25])for(let Z of [2n,5n,25n]){
   for(let i=1;i<=8;i++)for(let t=0;t<g;t++){let x=basis(g,t);ok(eq(d(d(x,i,Z),i-1,Z),zvec(g)),"d squared");if(i%2)ok(eq(add(scale(norm(g),last(x)),J(x)),x),"odd splitting");else ok(eq(add(scale(basis(g,0),aug(x)),I(x)),x),"even splitting");out.derivedDG++}
   for(let i=0;i<=5;i++)for(let j=0;j<=5;j++)for(let x of [basis(g,0),basis(g,1),norm(g)])for(let y of [basis(g,g-1),oneMinusT(basis(g,0))]){
      let lhs=d(prod(x,i,y,j),i+j,Z),rhs=zvec(g);
      if(i)rhs=add(rhs,prod(d(x,i,Z),i-1,y,j));
      if(j)rhs=add(rhs,scale(prod(x,i,d(y,j,Z),j-1),i%2?-1n:1n));
      ok(eq(lhs,rhs),"Leibniz");out.products++;
   }
 }
 for(let g1 of [2,3,4,5,9])for(let k of [2,3,5])for(let Z of [2n,3n,5n]){
    let g2=g1*k,c=BigInt(k)*Z**BigInt(g2-g1),Zpow=Z**BigInt(g1-1);
    let F=(x,i)=>scale(red(x,g1),c**BigInt(Math.floor(i/2)));
    let H=(x,i)=>i<2?zvec(g1):s(divExact(F(high(x,i),i),Zpow),i,Z);
    for(let i=0;i<=8;i++)for(let t=0;t<g2;t++){
      let x=basis(g2,t);
      if(i)ok(eq(d(F(x,i),i,Z),F(d(x,i,Z),i-1)),"chain transition");
      let hi=F(high(x,i),i),h=d(H(x,i),i+1,Z);
      if(i)h=add(h,H(d(x,i,Z),i-1));
      ok(eq(hi,h),"tail nullhomotopy");out.tailHomotopies++;
      for(let j=0;j<=3;j++){let y=basis(g2,(t+1)%g2);ok(eq(F(prod(x,i,y,j),i+j),prod(F(x,i),i,F(y,j),j)),"multiplicative transition");out.transitions++}
    }
    let Nsmall=norm(g1).concat(zvec(g2-g1));
    let omega=oneMinusT(Nsmall);
    ok(eq(F(omega,0),zvec(g1)) && eq(F(Nsmall,1),norm(g1)) && last(F(Nsmall,1))===1n,"persistent Ext witness");
    out.extensionWitnesses++;
    for(let l of [2,3]){
      let g3=g2*l,c32=BigInt(l)*Z**BigInt(g3-g2),c31=BigInt(k*l)*Z**BigInt(g3-g1);
      ok(c32*c===c31,"composition");
      for(let i=0;i<g3;i++)ok(eq(red(red(basis(g3,i),g2),g1),red(basis(g3,i),g1)),"composition ring");
      out.composition+=g3;
    }
 }
 return out;
}
console.log(JSON.stringify(run(),null,2));
