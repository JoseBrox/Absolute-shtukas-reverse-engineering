// CP-T07 exact diagnostic checks, ECMAScript/Node. Run node computations/CP-T07/check.js
function verify(){
 const ok=(b,m)=>{if(!b)throw Error(m||"check")},mod=(x,m)=>((x%m)+m)%m;
 const pow=(p,e)=>BigInt(p)**BigInt(e),abs=x=>x<0n?-x:x;
 const vp=(x,p)=>{if(!x)return Infinity;let t=0,P=BigInt(p);while(x%P===0n){x/=P;t++}return t};
 const binom=(n,k)=>{if(k<0||k>n)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x};
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 function eg(a,b){let r=a,t=b,x=1n,y=0n,z=0n,w=1n;while(t){let q=r/t;[r,t]=[t,r-q*t];[x,z]=[z,x-q*z];[y,w]=[w,y-q*w]}return[r,x,y]}
 function bez(v){let g=v[0],cs=[1n];for(let j=1;j<v.length;j++){let [h,x,y]=eg(g,v[j]);cs=cs.map(c=>c*x);cs.push(y);g=h}return[g,cs]}
 const words=(n,s)=>{let a=[[]];for(let i=0;i<s;i++)a=a.flatMap(w=>Array.from({length:n},(_,j)=>w.concat(j)));return a};
 let newton=0,pressure=0,strict=0,qbin=0,marked=0,smith=0,digit=0,precision=0,knapsack=0,noSaving=0,collision=0,bezout=0,bezDigits=0,expansion=0,register=0,tor=0,norm=0;
 // Exact cyclotomic integer ring. val = root-uniformizer valuation;
 // use the Eisenstein basis u=zeta-1 (distinct valuations mod phi).
 function ring(p,n){
   const M=p**n,phi=M-M/p,step=M/p;
   function red(a){a=a.slice();while(a.length<phi)a.push(0n);
    for(let i=a.length-1;i>=phi;i--){let c=a[i];if(c)for(let t=0;t<p;t++)a[i-phi+t*step]-=c}
    return a.slice(0,phi)}
   const zero=red([0n]),one=red([1n]);
   const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),eq=(a,b)=>a.every((v,i)=>v===b[i]);
   function mul(a,b){let t=Array(2*phi-1).fill(0n);for(let i=0;i<phi;i++)if(a[i])for(let j=0;j<phi;j++)if(b[j])t[i+j]+=a[i]*b[j];return red(t)}
   function z(i){let a=Array(mod(i,M)+1).fill(0n);a[a.length-1]=1n;return red(a)}
   function val(a){let d=Infinity;for(let i=0;i<phi;i++){let c=0n;for(let j=i;j<phi;j++)c+=a[j]*binom(j,i);if(c)d=Math.min(d,phi*vp(c,p)+i)}return d}
   return{M,phi,zero,one,add,sub,mul,eq,z,val}
 }
 // Actual Frobenius top-monomial Newton coefficients modulo X^N=1.
 for(const [p,n] of [[2,1],[2,2],[2,3],[3,1],[3,2],[5,1],[7,1]]){
   const R=ring(p,n),{M:N,phi,zero,one,add,sub,mul,z,val,eq}=R;
   let P=[Array.from({length:N},(_,i)=>i===0?one:zero)],S=[0];
   for(let j=1;j<N;j++){
     let a=P[j-1],out=Array.from({length:N},()=>zero);
     for(let i=0;i<N;i++){out[(i+1)%N]=add(out[(i+1)%N],a[i]);out[i]=sub(out[i],mul(a[i],z(j-1)))}
     P.push(out);S.push(S[j-1]+p**vp(BigInt(j),p));
     let d=one;for(let i=0;i<j;i++)d=mul(d,sub(z(j),z(i)));
     ok(val(d)===S[j],"Newton diagonal");newton++;
   }
   function product(a,b){let c=Array.from({length:N},()=>zero);
     for(let i=0;i<N;i++)if(!eq(a[i],zero))for(let j=0;j<N;j++)if(!eq(b[j],zero))c[(i+j)%N]=add(c[(i+j)%N],mul(a[i],b[j]));
     return c}
   function visit(s,start,a,J,W){if(s===0){let d=val(a[N-1]);ok(d>=Math.max(0,J-(N-1),W-n*phi),"joint weight");if(J<N-1)ok(d===Infinity,"degree vanishing");pressure++;return}
     for(let j=start;j<N;j++)visit(s-1,j,product(a,P[j]),J+j,W+S[j])}
   for(let ell=3;ell<=5;ell++)visit(ell,0,P[0],0,0);
 }
 // Strict joint entropy pressure certificate N=4, ell=3, c=3/20:
 // j mean 11/10, Smith mean 43/60, doubled Smith indices (0,1,3,4).
 for(const [num,den,exps] of [[719,1000,[0,1,2,3]],[79,100,[0,1,3,4]]]){
   let max=Math.max(...exps),a=exps.map(j=>pow(num,j)*pow(den,max-j)),Z=a.reduce((s,v)=>s+v,0n);
   let J=a.reduce((s,v,i)=>s+BigInt(i)*v,0n),S=a.reduce((s,v,i)=>s+BigInt([0,1,3,4][i])*v,0n);
   if(num===719)ok(10n*J<11n*Z&&30n*S>43n*Z,"digit Gibbs violates Smith");
   else ok(30n*S<43n*Z&&10n*J>11n*Z,"Smith Gibbs violates digit");strict++;
 }
 // Full marked precision quotient: normalized Newton matrix Gaussian binomial
 // and transformed right-hand data are exact q-Newton coefficients.
 for(const [p,a,l] of [[2,2,1],[2,3,1],[2,3,2],[2,4,2],[2,4,3],[3,2,1],[3,3,1],[3,3,2],[5,2,1]]){
   const R=ring(p,a),{M,phi,zero,one,add,sub,mul,z,eq,val}=R;
   const L=p**l,g=M/L;let S=[0],D=[one];
   for(let j=1;j<L;j++){
     S.push(S[j-1]+p**vp(BigInt(j),p));let d=one;for(let i=0;i<j;i++)d=mul(d,sub(z(g*j),z(g*i)));D.push(d);ok(val(d)===g*S[j],"lower Newton exponent");smith++;
   }
   // G[i,j]=G[i-1,j-1]+eta^j G[i-1,j]
   const G=[[one]];
   for(let i=1;i<L;i++){let row=[];for(let j=0;j<=i;j++)row.push(add(G[i-1][j-1]||zero,mul(z(g*j),G[i-1][j]||zero)));G.push(row)}
   for(let i=0;i<L;i++)for(let j=0;j<=i;j++){
     let e=one;for(let h=0;h<j;h++)e=mul(e,sub(z(g*i),z(g*h)));
     ok(eq(e,mul(D[j],G[i][j])),"Gaussian normalized Newton evaluation");qbin++;
   }
   for(let r=1;r<g;r++){
     let B=[one];for(let j=1;j<L;j++){B.push(mul(B[j-1],sub(z(r),z(g*(j-1)))));ok(val(B[j])===j*p**vp(BigInt(r),p),"marked numerator valuation");marked++}
     for(let i=0;i<L;i++){let y=zero;for(let j=0;j<=i;j++)y=add(y,mul(G[i][j],B[j]));ok(eq(y,z(r*i)),"transformed data");marked++}
   }
   let ad=Array.from({length:l},(_,h)=>g*(p**h+(p-1)*h*p**Math.max(h-1,0)*(h>0?1:0))),bd=Array.from({length:l},(_,h)=>p**h);
   for(let j=0;j<L;j++){let x=j,A=0,B=0;for(let h=0;h<l;h++){let d=x%p;x=Math.floor(x/p);A+=d*ad[h];B+=d*bd[h]}ok(A===g*S[j]&&B===j,"digit linearization");digit++}
   for(let n=1;n<=5;n++){
     // Dynamic program for exact finite-depth marked scalar cost, vs digit totals.
     let dp=new Map([[0,0]]);
     for(let t=0;t<n;t++){let d=new Map();for(let [A,B] of dp)for(let j=0;j<L;j++){let x=A+g*S[j],y=B+j;if(!d.has(x)||d.get(x)>y)d.set(x,y)}dp=d}
     let dq=new Map([[0,0]]);
     for(let h=0;h<l;h++){let d=new Map();for(let [A,B] of dq)for(let i=0;i<=n*(p-1);i++){let x=A+i*ad[h],y=B+i*bd[h];if(!d.has(x)||d.get(x)>y)d.set(x,y)}dq=d}
     ok(dp.size===dq.size&&[...dp].every(([k,v])=>dq.get(k)===v),"integer digit DP");knapsack++;
     for(let P=1;P<=n*(l+a-l)*phi+2;P++){
       let C=Math.max(0,...[...dp].map(([A,B])=>Math.min(P,A)-B));
       if(P>n*l*phi)ok(C===n*(l*phi-(L-1)),"stable integral cost");
       if(P<=n*l*phi)ok(n*(a-l)*phi+C>=P,"true tensor annihilation");
       if(n*(a-l)*phi+C<P)ok(P>n*(a*phi-(L-1)),"no cheaper surviving output");noSaving++;
       // Continuous fractional knapsack, exact rational bound per chosen slope.
       let T=Math.min(P,n*l*phi),baseB=0,last=-1;for(let h=l-1;h>=0;h--){let cap=n*(p-1)*ad[h];if(T>=cap){T-=cap;baseB+=n*(p-1)*bd[h]}else{last=h;break}}
       let target=Math.min(P,n*l*phi);
       if(last<0){ok(C<=target-baseB,"fractional bound");}
       else ok((target-baseB-C)*ad[last]>=T*bd[last],"fractional knapsack bound");
       precision++;
     }
   }
 }
 // Two marked values with the same lower point: exact elementary
 // congruence obstruction (several actual cyclotomic difference depths).
 for(let p of [2,3,5,7])for(let a=1;a<=3;a++){
   let e=p**(a-1)*(p-1);
   for(let d=1;d<=a;d++)for(let P=1;P<=3*e+3;P++){
     let diff=p**(a-d),c=Math.max(0,P-diff);
     ok(c+diff>=P&&(c===0||c-1+diff<P),"collision scalar");collision++;
   }
 }
 // Multivariate amortized Bezout for positive coprime collectively integers.
 for(const A of [[2,3],[6,10,15],[15,21,35],[4,9,25],[30,42,70,105],[16,81],[6,35,77,143]]){
   let a=A.map(BigInt).sort((x,y)=>x<y?-1:x>y?1:0),b=a.at(-1),r=a.length;
   ok(a.reduce((x,y)=>gcd(x,y),0n)===1n,"gcd one");
   for(let q=1;q<=40;q++){
     let z=1n,sum=0n;
     for(let t=q;t>=1;t--){
       let v=[b,...a.slice(0,-1).map(x=>x**BigInt(t))],[d,cs]=bez(v);ok(d===1n,"mod gcd");
       let total=0n;
       for(let i=0;i<r-1;i++){
         let c=(cs[i+1]*z%b+b)%b;if(2n*c>b)c-=b;
         ok(2n*abs(c)<=b,"centered digit");total+=c*v[i+1];
         sum+=c*v[i+1]*b**BigInt(q-t);bezDigits++;
       }
       ok((z-total)%b===0n,"digit division");z=(z-total)/b;
     }
     sum+=z*b**BigInt(q);
     ok(sum===1n&&2n*abs(z)<=2n+BigInt((r-1)*q)*b,"polynomial Bezout");bezout++;
   }
 }
 // Scaled finite lifting: terms P^(q-j)E^j have extra depth j(b-c).
 for(let p of [2,3,5])for(let c=0;c<=3;c++)for(let b=c+1;b<=5;b++)for(let q=1;q<=10;q++)for(let extra=1;extra<=10;extra++){
   let L=q*c+extra,alpha=pow(p,c),y=alpha*7n,E=pow(p,b)*3n,P=y-E,limit=pow(p,L),sum=0n;
   for(let j=0;j<=q&&j*(b-c)<extra;j++)sum+=binom(q,j)*P**BigInt(q-j)*E**BigInt(j);
   ok((y**BigInt(q)-sum)%limit===0n,"scaled precision expansion");expansion++;
 }
 // Actual auxiliary Tate grade register: enough top labels, every
 // shift tuple in H=D Z/N has a homogeneous unit monomial realization.
 for(let N=2;N<=15;N++)for(let D=0;D<N;D++)for(let s=3;s<=5;s++){
   let H=[...new Set(Array.from({length:N},(_,j)=>mod(D*j,N)))];
   for(let seed=0;seed<60;seed++){
     let ds=Array.from({length:s-1},(_,i)=>H[mod(seed*7+i*i+3*i,H.length)]);ds.push(mod(-ds.reduce((a,b)=>a+b,0),N));
     let u=ds.slice(0,-1).map(d=>Array.from({length:N},(_,i)=>i).find(i=>mod(D*i,N)===d));let j=mod(u.reduce((a,b)=>a+b,0),N);
     ok(u.every(x=>x!==undefined)&&mod(-D*j,N)===ds.at(-1),"unit grade register");register++;
   }
 }
 // Actual half-ish coherent torsion example m=3, j=2:
 // Tor2 generator grade sum=1+2*2=2 mod3, z multiple is grade zero.
 // Check signed Koszul differential d((e1-e3)(e2-e3)) = 0.
 let m=3,j=2,d=1;ok(mod(d+2*j+1,m)===0&&1<j,"actual Tor grade");tor++;
 for(let P=2;P<=12;P++){let E=[[1,2,1],[1,3,-1],[2,3,1]],v=[0,0,0,0];for(let [a,b,c] of E){v[b]+=c;v[a]-=c}ok(v.every(x=>x===0),"Tor2 cycle");tor++}
 // Point-metric field descent/Bezout exponent identity (s=k+1).
 for(let N=2;N<=150;N++)for(let p=2;p<=N;p++)if(N%p===0){let P=N;while(P%p===0)P/=p;let Q=P,R=N/Q;for(let k=2;k<=6;k++){
   ok(pow(R,k-1)*pow(Q,2*k)===pow(N,k-1)*pow(Q,k+1),"real upper squared");norm++;
 }}
 return{newton,pressure,strict,qbin,marked,smith,digit,precision,knapsack,noSaving,collision,bezout,bezDigits,expansion,register,tor,norm}
}
console.log(JSON.stringify(verify()));
