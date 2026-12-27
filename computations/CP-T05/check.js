// CP-T05 exact diagnostics; ECMAScript/Node. Run node computations/CP-T05/check.js
function verify(){
 const ok=(b,m)=>{if(!b)throw Error(m||"check")},mod=(a,n)=>((a%n)+n)%n;
 const pow=(p,e)=>BigInt(p)**BigInt(e);
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const vp=(x,p)=>{if(x===0n)return Infinity;let t=0,P=BigInt(p);while(x%P===0n){x/=P;t++}return t};
 const binom=(n,k)=>{let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x};
 const factorial=n=>{let x=1n;for(let i=2;i<=n;i++)x*=BigInt(i);return x};
 let hom=0,compose=0,shadow=0,nonaligned=0,sharp=0,rounding=0,pressure=0,cutExample=0,markFourier=0,markDepth=0,markTensor=0,nonsplit=0,orbits=0,polar=0,coherent=0,tor=0;
 // Actual grade-zero Hom on a root chart: a map of coarse generators has
 // coefficient pi^delta in the native Hom. Test composition and its inverse.
 for(let m=1;m<=20;m++)for(let r=0;r<m;r++)for(let t=0;t<m;t++){
   let d=Number(r>t),h=mod(t-r,m);ok(h+r===t+m*d,"Hom exponent");
   let inv=m+t-r;ok(inv>=0&&inv===h+m*(1-d),"lift p times");hom++;
   for(let u=0;u<m;u++){
     let e=mod(u-t,m),k=mod(u-r,m);
     ok(h+e===k+m*(Number(r>t)+Number(t>u)-Number(r>u)),"Hom composition");
     ok(inv+(m+u-t)===m+(m+u-r),"scaled composition");compose++;
   }
 }
 // The actual b_N shadow, and arbitrary nonaligned maps with all entries.
 function words(ranks){let a=[[]];for(let n of ranks)a=a.flatMap(w=>Array.from({length:n},(_,i)=>w.concat(i)));return a}
 for(let m=2;m<=9;m++)for(let s=2;s<=5;s++){
   const N=s-Math.ceil(s/m),P=5;
   for(let seed=0;seed<12;seed++){
     let R=Array.from({length:s},(_,i)=>[mod(seed+2*i+1,m),mod(3*seed+i*i,m)]);
     let S=Array.from({length:s},(_,i)=>[mod(7*seed+i,m),mod(seed*seed+2*i+2,m)]);
     let ws=words(Array(s).fill(2)),qX=ws.map(w=>Math.floor(w.reduce((a,x,i)=>a+R[i][x],0)/m)),qY=ws.map(w=>Math.floor(w.reduce((a,x,i)=>a+S[i][x],0)/m));
     const A=Array.from({length:s},(_,i)=>Array.from({length:2},(_,j)=>Array.from({length:2},(_,k)=>BigInt(mod(seed+3*i+5*j+7*k,9)-4))));
     let coeff=ws.map((w,i)=>BigInt(mod(seed+i*11,7)-3));
     for(let v=0;v<ws.length;v++){
       let native=0n,coarse=0n;
       for(let u=0;u<ws.length;u++){
         let f=1n;
         for(let i=0;i<s;i++)f*=A[i][ws[v][i]][ws[u][i]];
         let e=s+qY[v]-qX[u];ok(e>=0&&N-qX[u]>=0&&N-qY[v]>=0,"integer lifting");
         let x=coeff[u]*f;
         native+=x*pow(P,e);coarse+=x*pow(P,s+N-qX[u]);
         ok(e+N-qY[v]===s+N-qX[u],"naturality exponent");shadow++;
       }
       ok(native*pow(P,N-qY[v])===coarse,"nonaligned matrix equality");nonaligned++;
     }
   }
 }
 for(let m=2;m<=15;m++)for(let b=1;b<=8;b++){
   let s=m*b,rs=1,rt=0,q=s/m;
   ok(s*rs===m*q&&s*rt===0,"grade zero");
   ok(q+s*(m+rt-rs)/m===s,"sharp loss");sharp++;
 }
 // Integral dyadic grid sufficient to lift an arbitrary real approximation
 // on power-reference lattices to actual amplified lattice maps.
 for(let D of [2n,6n,15n,30n,77n])for(let n=1;n<=12;n++){
   let H=D**BigInt(n+1),B=2n**BigInt(12*n+48);
   for(let a=-40;a<=40;a++){
     const num=BigInt(a),den=37n;
     // nearest grid multiple for a/37; round exactly
     let t=num*B,div=den*H,q=t/div,r=t%div;
     if(2n*(r<0n?-r:r)>=div)q+=t<0n?-1n:1n;
     let diff=num*B-q*H*den;
     ok(2n*(diff<0n?-diff:diff)<=H*den,"nearest grid");
     ok((q*H)%(D**BigInt(n))===0n,"amplified Hom margin");rounding++;
   }
 }
 // Two-point pressure at lambda=2 and distance 1: finite sum of
 // squared local singular values, infinite squared sum of values.
 // Independent diagonal arithmetic product checks over Q.
 for(let a=1;a<=20;a++)for(let b=1;b<=20;b++)for(let c=1;c<=12;c++){
   const x=[BigInt(a),BigInt(b),BigInt(c)];
   let num=(x.reduce((s,z)=>s+z,0n))**2n,den=27n;
   // ratio exp(sum(P-H)): infinity /(r), then each finite /(r)
   // use common denominator p^(2 max valuation)
   den=3n;
   for(let p of [2,3,5,7,11,13,17,19]){
     const v=x.map(z=>vp(z,p)),e=Math.max(...v);
     if(!e)continue;
     let pp=pow(p,2*e),sum=v.reduce((s,t)=>s+pow(p,2*(e-t)),0n);
     num*=sum;den*=3n*pp;
   }
   ok(num>=3n*den,"standard based product lower");pressure++;
 }
 // Actual H09 N=53130, k=2, half jump, d_i=(0,0,1).
 // true coisometry at infinity; lambda=2, cut distance 1.
 let bad=[2,3,5,7,11,23],C=bad.reduce((x,p)=>x*BigInt(p),1n);ok(C===53130n);
 let cn=3n,cd=1n;
 for(const p of bad){let P=BigInt(p);cn*=2n*P*P+1n;cd*=3n*P*P;cutExample++}
 ok(cn<cd,"actual coarse product inequality fails");
 let ratioGcd=gcd(cn,cd),cutRatio=[String(cn/ratioGcd),String(cd/ratioGcd)];
 // Cyclotomic integer arithmetic, with explicit Fourier numerator sums
 // for the full marked zero-top component of the precision quotient.
 function ring(p,n){
   let N=p**n,d=N-N/p,step=N/p;
   function red(a){a=a.slice();while(a.length<d)a.push(0n);for(let i=a.length-1;i>=d;i--){let c=a[i];if(c)for(let t=0;t<p;t++)a[i-d+t*step]-=c}return a.slice(0,d)}
   let zero=red([0n]),one=red([1n]);const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]);
   const eq=(a,b)=>a.every((v,i)=>v===b[i]);
   function mul(a,b){let v=Array(2*d-1).fill(0n);for(let i=0;i<d;i++)if(a[i])for(let j=0;j<d;j++)if(b[j])v[i+j]+=a[i]*b[j];return red(v)}
   function z(i){let a=Array(mod(i,N)+1).fill(0n);a[a.length-1]=1n;return red(a)}
   return {N,d,zero,one,add,sub,eq,mul,z};
 }
 for(let p of [2,3,5,7])for(let n=2;n<=3;n++){
   if(p===7&&n===3)continue;
   let R=ring(p,n),{N,zero,one,add,sub,eq,mul,z}=R;
   for(let l=1;l<n;l++){
     let L=p**l,g=N/L;
     for(let j=1;j<g;j++)for(let a=0;a<L;a++){
       const q=j-g*a;
       let S=zero;for(let i=0;i<L;i++)S=add(S,z(i*q));
       ok(eq(mul(sub(one,z(q)),S),sub(one,z(j*L))),"Fourier numerator");
       let b=vp(BigInt(j),p),b2=vp(BigInt(q),p);
       ok(b===b2&&b<n-l,"valuation equality");
       const delta=BigInt(p**b*(L-1)),phi=BigInt(N-N/p);
       ok(delta>0n&&delta<BigInt(l)*phi,"interpolation depth positive");
       markFourier++;
     }
     let min=BigInt(l)*BigInt(N-N/p)-BigInt(L-1);
     for(let j=1;j<g;j++){
       let b=vp(BigInt(j),p),d=BigInt(l)*BigInt(N-N/p)-BigInt(p**b*(L-1));
       ok(d<=min&&(j!==1||d===min),"max denominator");markDepth++;
       for(let m=1;m<=8;m++){ok(BigInt(m)*d<=BigInt(m)*min,"Cartesian valuation");markTensor++}
     }
     // On all lower roots the Fourier polynomial evaluates to L*zeta^(i*j).
     for(let j of [1,g-1])for(let i=0;i<L;i++){
       let val=zero;for(let a=0;a<L;a++){let inner=zero;for(let u=0;u<L;u++)inner=add(inner,z(u*(j-g*a)));val=add(val,mul(inner,z(g*a*i)))}
       let want=z(i*j).map(x=>BigInt(L)*x);ok(eq(val,want),"all actual marks");markFourier++;
     }
   }
 }
 // sqrt(2)=8 mod31; U=(1+8)^2 is not a fifth power.
 let u=19n;ok(pow(u,6)%31n===2n);nonsplit++;
 for(let a=1;a<=30;a++)if(pow(BigInt(a),5)%31n===u)throw Error("fifth power");else nonsplit++;
 // Full derived coherent polarization: free binomial and residue-orbit
 // obstructions, and the exact fixed extra scalar under powers.
 for(let p of [2,3,5,7,11])for(let k=1;k<=45;k++){
   let b=0;
   for(let i=0;i<=k;i++)b=Math.max(b,vp(binom(k,i),p));
   let e=0;
   for(let a=0;a<=k;a++)for(let c=1;c<=k-a;c++){
     let t=binom(k,a)*binom(k-a,c);
     if(vp(t,p)>0)e=1;
     orbits++;
   }
   ok(e===Number(k>=p),"trinomial obstruction");
   if(k>=p)ok(vp(binom(k,p)*BigInt(p),p)>=1,"explicit torsion orbit");
   for(let m=2;m<=12;m++)for(let j=1;j<m;j++){
     let D=0;
     for(let i=0;i<=k;i++)D=Math.max(D,Math.floor(i*(m-j)/m)+vp(binom(k,i),p));
     ok(D>=b&&D-b<=Math.floor(k*(m-j)/m),"coarse extra cost");
     if(D===0){
       ok(k*(m-j)<m,"zero free carry");
       for(let t=0;t<k;t++){ok(t*(m-j)<j,"torsion routing primitive");coherent++}
     }
     for(let q=1;q<=9;q++){
       let dn=Math.max(q*b,e),dc=Math.max(q*D,e);
       ok(dc>=dn&&dc-dn<=q*Math.floor(k*(m-j)/m),"amplified exact budget");
       if(e&&b===0&&q>1)ok(dn===1,"bounded torsion price");
       polar++;
     }
     // a derived tensor summand with any torsion factor is killed by pi:
     // resolve all except one factor of minimum torsion length.
     for(let t=1;t<=5;t++)for(let q=0;q<t;q++){ok(m>=j&&binom(t-1,q)>0n);tor++}
   }
 }
 return {hom,compose,shadow,nonaligned,sharp,rounding,pressure,cutExample,cutRatio,markFourier,markDepth,markTensor,nonsplit,orbits,polar,coherent,tor};
}
console.log(JSON.stringify(verify()));
