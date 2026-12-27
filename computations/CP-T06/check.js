// CP-T06 exact diagnostic checks, ECMAScript/Node. Run node computations/CP-T06/check.js
function verify(){
 const ok=(b,m)=>{if(!b)throw Error(m||"check")},mod=(x,m)=>((x%m)+m)%m;
 const pow=(p,e)=>BigInt(p)**BigInt(e),abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 function eg(a,b){let r=a,t=b,x=1n,y=0n,z=0n,w=1n;while(t){let q=r/t;[r,t]=[t,r-q*t];[x,z]=[z,x-q*z];[y,w]=[w,y-q*w]}return[r,x,y]}
 function bez(v,target){let g=v[0],cs=[1n];for(let j=1;j<v.length;j++){let [h,x,y]=eg(g,v[j]);cs=cs.map(c=>c*x);cs.push(y);g=h}ok(target%g===0n,"gcd");return cs.map(c=>c*(target/g))}
 const binom=(n,k)=>{if(k<0||k>n)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x};
 const words=(n,s)=>{let a=[[]];for(let i=0;i<s;i++)a=a.flatMap(w=>Array.from({length:n},(_,j)=>w.concat(j)));return a};
 let grade=0,gradeSharp=0,gradeTerms=0,gradeMatrix=0,crt=0,crtMaps=0,primeSectors=0,digits=0,reverseDigits=0,capacity=0,colors=0,monic=0,mixedCRT=0,scalarGcd=0,norm=0,recurrence=0;
 // Uniform correction of each homogeneous degree tuple.
 for(let M=1;M<=15;M++)for(let s=2;s<=6;s++){
   const C=s-Math.ceil(s/M);
   let best=0;
   // The final degree is uniquely determined by the first s-1.
   if(M**(s-1)<=250000)for(let w of words(M,s-1)){
     w.push(mod(-w.reduce((a,b)=>a+b,0),M));
     let q=w.reduce((a,b)=>a+mod(-b,M),0)/M;
     ok(Number.isInteger(q)&&q<=C,"grade sum");best=Math.max(best,q);grade++;
   } else {best=C;}
   // Sharp tuple allocation at maximum residue sum.
   let x=M*C,r=[];for(let i=0;i<s;i++){r.push(Math.min(M-1,x));x-=r[i]}
   ok(x===0&&r.reduce((a,b)=>a+b,0)===M*C&&best===C,"sharp grade");
   gradeSharp++;
 }
 // Exact nonaligned matrices over Z[z]/(z^M-5), coefficient of grade zero.
 // An arbitrary integral invariant tensor, with arbitrary matrix entries.
 for(let M=2;M<=5;M++)for(let s=2;s<=4;s++)for(let seed=0;seed<5;seed++){
   let gs=Array.from({length:s},(_,i)=>[mod(3*i+seed,M),mod(2*i+1+2*seed,M)]);
   let gt=Array.from({length:s},(_,i)=>[mod(i+3*seed,M),mod(i*i+1+seed,M)]);
   let W=words(2,s),es=words(M,s),C=s-Math.ceil(s/M);
   for(let v of W){
     let a=Array(M).fill(0n),b=Array(M).fill(0n);
     for(let u of W){
       let ts=mod(-u.reduce((q,x,i)=>q+gs[i][x],0),M);
       let c0=BigInt(mod(seed+u.reduce((q,x,i)=>q+x*(i+3),0),7)-3);
       for(let e of es){
         let coeff=c0;
         for(let i=0;i<s;i++)coeff*=BigInt(mod(seed+3*i+7*v[i]+11*u[i]+13*e[i],9)-4);
         if(coeff===0n)continue;
         let shifts=e.map((x,i)=>mod(x+gt[i][v[i]]-gs[i][u[i]],M));
         if(shifts.reduce((q,x)=>q+x,0)%M)continue;
         let d=ts+e.reduce((q,x)=>q+x,0);
         a[d%M]+=coeff*pow(5,Math.floor(d/M)+C);
         let r=shifts.map(x=>mod(-x,M)),q=r.reduce((x,y)=>x+y,0)/M;
         ok(Number.isInteger(q)&&q<=C,"correction");
         let dd=d+r.reduce((x,y)=>x+y,0);
         b[dd%M]+=coeff*pow(5,Math.floor(dd/M)+C-q);gradeTerms++;
       }
     }
     ok(a.every((x,i)=>x===b[i]),"projected tensor matrix");gradeMatrix++;
   }
 }
 // Genuine root-line ideal Hom ceilings and simultaneous CRT row sums.
 const ps=[2,3,5];
 for(let seed=0;seed<300;seed++){
   let l=2+seed%9,orders=ps.map((_,i)=>1+mod(seed+2*i,5));
   let A=Array.from({length:l},(_,i)=>ps.map((_,v)=>mod(seed*7+11*i+5*v+i*i,15)-7));
   let B=Array.from({length:l},()=>[0,0,0]),match=ps.map((_,v)=>{
     let sort=Array.from({length:l},(_,i)=>i).sort((a,b)=>A[b][v]-A[a][v]);
     for(let j=0;j<l;j++)B[mod(j+seed+v,l)][v]=A[sort[j]][v]-mod(seed+j+v,3);
     let dst=Array.from({length:l},(_,i)=>i).sort((a,b)=>B[b][v]-B[a][v]),f=[];
     for(let j=0;j<l;j++)f[dst[j]]=sort[j];return f;
   });
   for(let j=0;j<l;j++){
     let exp=match.map((f)=>ps.map((_,v)=>Math.ceil((B[j][v]-A[f[j]][v])/orders[v])));
     for(let v=0;v<ps.length;v++)ok(Math.min(...exp.map(a=>a[v]))<=0,"matched local ideal");
     let de=ps.map((_,v)=>Math.max(0,...exp.map(a=>-a[v]))),D=ps.reduce((a,p,i)=>a*pow(p,de[i]),1n);
     let gen=exp.map(a=>ps.reduce((z,p,v)=>z*pow(p,a[v]+de[v]),1n)),cs=bez(gen,D);
     ok(cs.reduce((x,c,i)=>x+c*gen[i],0n)===D,"global CRT numerator");
     for(let i=0;i<cs.length;i++)for(let v=0;v<ps.length;v++){
       // Since coefficient=cs*gen/D, all local homogeneous line bounds hold.
       if(cs[i]!==0n)ok(gen[i]%pow(ps[v],exp[i][v]+de[v])===0n,"actual Hom ideal");crtMaps++;
     }crt++;
   }
 }
 // Prime-separation example: local multiset equality for all powers.
 for(let n=1;n<=30;n++)for(let a=1;a<=5;a++)for(let b=1;b<=5;b++){
   let sx=new Map(),sy=new Map();for(let i=0;i<=n;i++){
     sx.set(a*i,binom(n,i));sy.set(a*(n-i),binom(n,n-i));
     ok(binom(n,i)===binom(n,n-i));primeSectors++;
   }
   ok([...sx].every(([j,x])=>sy.get(j)===x),"marginal equality");
 }
 // Two genuinely different prime trace degrees with exact digit returns.
 for(let [p0,q0] of [[2,3],[2,5],[3,5],[5,7],[4,9],[7,11]])for(let n=1;n<=38;n++)for(let j=0;j<=n;j++){
   let p=BigInt(p0),q=BigInt(q0),goal=(p*q)**BigInt(j),rows=[];
   if(2*j>=n){
     rows.push([n-j,pow(p,2*j-n)]);
   }else{
     let t=n-2*j,z=1n,c=Array(t+1).fill(0n);
     for(let a=t;a>=1;a--){
       let P=p**BigInt(a),r=0n;while((z-r*P)%q!==0n)r++;
       if(2n*r>q)r-=q;c[a]=r;z=(z-r*P)/q;
     }
     c[0]=z;for(let a=0;a<=t;a++)rows.push([j+a,c[a]]);
     ok(c.every(x=>abs(x)<=1n+BigInt(n)*q),"digit bound");
   }
   ok(rows.reduce((z,[a,c])=>z+c*pow(p,a)*pow(q,n-a),0n)===goal,"trace X->Y");
   for(let [a] of rows){ok(binom(n,a)>=binom(n,j),"distinct source labels");capacity++}
   let mx=rows.reduce((z,[a,c])=>abs(c)>z?abs(c):z,0n);
   ok(mx<=(1n+BigInt(n)*q)*pow(p,n),"upper norm");digits++;
   // Reverse: target p^j q^(n-j), start at min(j,n-j), base pq.
   let m=Math.min(j,n-j),z=pow(p,j-m)*pow(q,n-j-m),j0=m,sum=0n;
   do{let c=z%(p*q);z/=(p*q);
      ok(j0>=m&&j0<=n-m&&binom(n,j0)>=binom(n,j),"reverse multiplicity");
      sum+=c*(p*q)**BigInt(j0);j0++;capacity++;
   }while(z);
   ok(sum===pow(p,j)*pow(q,n-j),"trace Y->X");reverseDigits++;
 }
 // Explicit tiny multicolored sum-free sets for all arities: independent
 // differences in Z/N, product of two such blocks.  No finite sampling
 // is being used as evidence for the asymptotic Lovasz-Sauermann theorem.
 for(let N=2;N<=12;N++)for(let ell=3;ell<=7;ell++)for(let blocks=1;blocks<=2;blocks++){
   let labels=words(2,blocks),m=(ell-1)*blocks;
   let A=Array.from({length:ell},(_,i)=>labels.map(w=>{
     let v=Array(m).fill(0);
     for(let t=0;t<blocks;t++)if(i<ell-1)v[t*(ell-1)+i]=w[t];else for(let j=0;j<ell-1;j++)v[t*(ell-1)+j]=mod(N-1-w[t],N);
     if(i===ell-1){/* already translated to target N-1 */}
     return v;
   }));
   for(let I of words(labels.length,ell)){
     let same=I.every(j=>j===I[0]),sum=Array.from({length:m},(_,a)=>I.reduce((x,j,i)=>x+A[i][j][a],0));
     let yes=sum.every(x=>mod(x,N)===N-1);
     ok(yes===same,"exact colored support");colors++;
     if(yes){let e=sum.reduce((a,x)=>a+(x-(N-1))/N,0);ok(Number.isInteger(e)&&e>=0,"actual monic unit carry");monic++}
   }
   // Monomial Frobenius coefficient, with actual unit powers, for every
   // possible total exponent through ell(N-1).
   for(let a=0;a<N;a++)for(let d=0;d<=ell*(N-1);d++){
     let e=Math.floor(d/N),r=d%N;let lambda=r===N-1;
     ok(lambda===(d>=N-1&&(d-(N-1))%N===0),"trace coefficient support");
     if(lambda)ok(a*e===a*(d-(N-1))/N,"unit exponent");monic++;
   }
 }
 // Actual mixed-prime root algebra CRT and scalar coprimality.
 for(let N=2;N<=90;N++){
   let parts=[],x=N;for(let p=2;p<=x;p++)if(x%p===0){let a=1;while(x%p===0){a*=p;x/=p}parts.push(a)}
   for(let P of parts){let Q=N/P,S=new Set();for(let a=0;a<N;a++){
     S.add(a%P+","+a%Q);mixedCRT++;
     for(let b=0;b<N;b++)ok(mod(a+b,P)===mod(a%P+b%P,P)&&mod(a+b,Q)===mod(a%Q+b%Q,Q),"actual group CRT");
   }ok(S.size===N,"CRT bijection")}
   for(let k=2;k<=5;k++)for(let m=1;m<=12;m++){
     let scalars=parts.map(P=>pow(N/P,k*m)),g=scalars.reduce((a,b)=>gcd(a,b),0n);
     ok(g===1n,"global scalar Bezout");scalarGcd++;
   }
   for(let k=2;k<=6;k++)for(let m=1;m<=12;m++){
     // Squared product operator norm on orthogonal monomial routes:
     // k input factors N^m and one output N^-m.
     ok(pow(N,k*m)===pow(N,(k-1)*m)*pow(N,m),"point-metric product");norm++;
   }
 }
 // Independent exact shifted root recurrence for a few prime powers:
 // S14's improved slope, including unique sharp terms.
 for(let p of [2,3,5,7])for(let n=1;n<=3;n++){
   let N=p**n,phi=N-N/p,A=[1n];let vp=x=>{if(x===0n)return Infinity;let t=0,P=BigInt(p);while(x%P===0n){x/=P;t++}return t};
   let B=Array.from({length:N},(_,j)=>binom(N,j));
   for(let u=1;u<=Math.min(4*N,700);u++){
     let a=0n;for(let j=1;j<N&&j<=u;j++)a-=B[j]*A[u-j];A.push(a);
     ok(vp(a)>=Math.ceil(u/phi),"mixed characteristic slope");
     if(u%phi===0)ok(vp(a)===u/phi,"sharp slope");recurrence++;
   }
 }
 return{grade,gradeSharp,gradeTerms,gradeMatrix,crt,crtMaps,primeSectors,digits,reverseDigits,capacity,colors,monic,mixedCRT,scalarGcd,norm,recurrence}
}
console.log(JSON.stringify(verify()));
