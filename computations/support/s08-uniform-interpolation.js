function run(){
 const lines=[]; let cards=0,jets=0,trans=0,fourier=0,extract=0,alloc=0,correction=0;
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let c=a%b;a=b;b=c}return a};
 const rat=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);assert(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const pow=(a,k)=>rat(a[0]**BigInt(k),a[1]**BigInt(k));
 const C=(n,k)=>{if(k<0||k>n)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x};
 const fact=n=>{let x=1n;for(let i=1;i<=n;i++)x*=BigInt(i);return x};
 const pm=(a,b)=>{let c=Array.from({length:a.length+b.length-1},()=>rat(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=add(c[i+j],mul(a[i],b[j]));return c};
 const jet=(a,x,h)=>a.reduce((z,c,k)=>k<h?z:add(z,mul(c,mul(rat(C(k,h)),pow(x,k-h)))),rat(0));
 const card=(m,nu,i,h)=>{
 let F=[rat(1)],inv=[rat(1)],lin=[rat(-i),rat(1)],n=m*nu;
 for(let j=0;j<m;j++)if(j!==i){
   const q=[rat(-j,i-j),rat(1,i-j)];
   for(let k=0;k<nu;k++)F=pm(F,q);
   const v=Array.from({length:nu-h},(_,k)=>rat((k%2?-1n:1n)*C(nu+k-1,k),BigInt(i-j)**BigInt(k)));
   inv=pm(inv,v).slice(0,nu-h);
 }
 let pol=[rat(0)],power=[rat(1)];
 for(let k=0;k<h;k++)power=pm(power,lin);
 for(let k=0;k<nu-h;k++){
   let term=power.map(x=>mul(x,inv[k]??rat(0)));
   while(pol.length<term.length)pol.push(rat(0));
   for(let l=0;l<term.length;l++)pol[l]=add(pol[l],term[l]);
   power=pm(power,lin)
 }
 return pm(F,pol);
 };
 for(let m=2;m<=6;m++)for(let nu=1;nu<=4;nu++){
 const N=m*nu,den=fact(m-1)**BigInt(2*nu-1);
 for(let i=0;i<m;i++)for(let h=0;h<nu;h++){
 const p=card(m,nu,i,h);cards++;assert(p.length<=N,"degree");
 for(const x of p)assert(den%x[1]===0n,"cardinal factorial denominator");
 for(let j=0;j<m;j++)for(let k=0;k<nu;k++){assert(eq(jet(p,rat(j),k),rat(i===j&&h===k?1:0)),"cardinal jet");jets++;}
 for(const lam of [2,3,7])for(const t of [-2,1,3]){
  let scaled=pow(rat(lam),N-1);
  let u=mul(scaled,jet(p,add(rat(i),rat(t,lam)),h));
  assert(den%u[1]===0n,"cleared nonunit shift");trans++;
 }
 // Correction row identity for coefficient Z^u via expansion, independently of binomial factorisation.
 for(let k=0;k<nu;k++)for(let u=0;u<nu-k;u++){
  let x=rat(i+2), lhs=p.reduce((z,c,j)=>j<k+u?z:add(z,mul(c,mul(rat(C(j,k)*C(j-k,u)),pow(x,j-k-u)))),rat(0));
  let rhs=mul(rat(C(k+u,u)),jet(p,x,k+u));assert(eq(lhs,rhs),"Taylor correction row");correction++;
 }
 }}
 for(const M of [2,4,8,16,32])for(let b=0;b<M;b++)for(let j=0;j<12;j++)for(let k=0;k<12;k++){
 let a=rat(1);for(let i=0;i<k;i++)a=mul(a,rat(j-b-i*M,M*(i+1)));
 assert(BigInt(M)**BigInt(2*k)%a[1]===0n,"Fourier binomial denominator");fourier++;
 }
 // Extraction commutes with ordinary translation by F_p elements when P is a p-power.
 const mod=(a,p)=>((a%p)+p)%p;
 for(const p of [2,3,5,7])for(const s of [2,3]){
 let P=p**(s-1),D=3*P+2, poly=Array.from({length:D+1},(_,i)=>(i*i+3*i+1)%p);
 const shift=(a,x)=>{let b=Array(a.length).fill(0);for(let j=0;j<a.length;j++)for(let h=0;h<=j;h++){
  let xx=BigInt(x)**BigInt(j-h)%BigInt(p); b[h]=mod(b[h]+Number(BigInt(a[j])*C(j,h)%BigInt(p)*xx%BigInt(p)),p);
 }return b;};
 const ex=a=>a.filter((_,i)=>i%P===P-1);
 for(let x=0;x<p;x++){let A=ex(shift(poly,x)),B=shift(ex(poly),x);assert(A.join()===B.join(),"residue extraction");extract++;}
 }
 // Rational aperture allocation with rational surrogate square roots, exact inequalities.
 for(let l=1;l<=32;l++)for(let trial=1;trial<=16;trial++){
 let root=Array.from({length:l},(_,i)=>BigInt(1+(trial*37+i*i*11)%101)), S=root.reduce((a,b)=>a+b,13n);
 let sum=rat(0),cost=rat(0);
 for(const z of root){let a=mul(rat(1,4),add(rat(1,1+l),rat(z,S)));sum=add(sum,a);assert(a[0]*BigInt(4*(l+1))>=a[1],"floor");cost=add(cost,rat(z*z*a[1],a[0]));}
 assert(2n*sum[0]<=sum[1],"aperture sum");assert(cost[0]<=4n*S*S*cost[1],"weighted cost");alloc++;
 }
 lines.push("PASS: "+cards+" cardinal polynomials; "+jets+" exact Hermite jet identities; "+trans+" cleared shift tests; "+correction+" Taylor row identities.");
 lines.push("PASS: "+fourier+" Fourier denominator checks; "+extract+" finite-field residue extraction tests; "+alloc+" rational aperture allocations.");
 return lines.join("\n");
}
console.log(run());
