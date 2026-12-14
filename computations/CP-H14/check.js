// CP-H14: exact arithmetic and coherent-presentation diagnostics.
// Run node computations/CP-H14/check.js. No period, root-field, or syntomic computation.
function verify(){
 const ok=(b,m)=>{if(!b)throw Error(m)};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const choose=(n,j)=>{if(j<0||j>n)return 0n;j=Math.min(j,n-j);let a=1n;for(let i=1;i<=j;i++)a=a*BigInt(n-j+i)/BigInt(i);return a};
 const vp=(a,p)=>{p=BigInt(p);let v=0;ok(a!==0n,"nonzero valuation");while(a%p===0n){a/=p;v++}return v};
 const rad=(a)=>{let r=1n;for(let p=2n;p*p<=a;p++){if(a%p===0n){r*=p;while(a%p===0n)a/=p}}return r*a};
 const primes=(a)=>{let r=[];for(let p=2n;p*p<=a;p++){if(a%p===0n){r.push(p);while(a%p===0n)a/=p}}if(a>1n)r.push(a);return r};
 const pell=(n)=>{let x=1n,y=0n;for(let j=0;j<n;j++)[x,y]=[3n*x+4n*y,2n*x+3n*y];return[x,y]};
 let pellCases=0,gridCases=0,seedChecks=0,algebraCases=0;
 for(let n=1;n<=13;n+=2){
  let [X,Y]=pell(n),H=X*X,R=rad(X*Y)/2n,Z=X*Y/(2n*R);
  ok(X*X-2n*Y*Y===1n,"Pell");ok(vp(Y,2)===1,"depth three");ok(2n*R*Z===X*Y,"power part");ok(gcd(X,Y)===1n,"primitive");
  let ps=primes(R);
  for(let k=1n;k<=8n;k++)for(let j=-3n;j<=3n;j++){let t=k*(1n-H)+R*j;for(let p of ps){let rp=X%p===0n?1n:0n;ok((t-k*rp)%p===0n,"actual odd node");gridCases++}}
  let [X3,Y3]=pell(3*n);ok(X3%X===0n&&Y3%Y===0n,"odd-index divisibility");
  pellCases++;
 }
 for(const n of [105,315,945,2835]){
  let [X,Y]=pell(n);for(const p of [3,5,7])ok(vp(X*Y,p)-1>=vp(BigInt(n),p),"seed lifting");ok(vp(X*Y,13)>=2&&vp(X*Y,31)>=2,"extra seed");seedChecks++;
 }
 for(const ms of [[1,3,9],[625,675,729],[1,5,7]]){
  let [a,b,c]=[BigInt(ms[2]-ms[1]),BigInt(ms[0]-ms[2]),BigInt(ms[1]-ms[0])];
  ok(a+b+c===0n&&a*BigInt(ms[0])+b*BigInt(ms[1])+c*BigInt(ms[2])===0n,"log affine relation");
  for(let x=1n;x<=9n;x++)for(let y=1n;y<=9n;y++)for(let z=1n;z<=9n;z++){
   const P=(u,v,w)=>a*v*w+b*u*w+c*u*v;
   ok(P(2n-x,2n-y,2n-z)-P(x,y,z)===2n*(a*x+b*y+c*z),"conjugate relation");
   let u=(a+c)*x,w=(a+c)*z,v=a*x+c*z;
   ok(P(u,v,w)===a*c*(a+c)*(x-z)**2n,"nonzero on mean relation");algebraCases++;
  }
 }
 ok(2*3*(625+675+729)<20*625,"beta=3/20 block");
 let binomialCases=0;
 for(let k=2;k<=256;k++){
  // At A=1/2, sum_{i>=2} A^{2i}/binom(k,i) <= 8 A^4/k^2.
  let a=0n,b=1n;for(let i=2;i<=k;i++){let q=4n**BigInt(i-2)*choose(k,i);a=a*q+b;b*=q;let g=gcd(a,b);a/=g;b/=g}
  ok(a*BigInt(k*k)<=8n*b,"uniform rounding tail");binomialCases++;
 }
 // Ordinary tensor of (pi,T): the monomial-degree relation graph. In
 // degree d a relation connects T*w_S to pi*w_{S+j}; no scalar divisions.
 let tensorGraphCases=0,graphEdges=0,annihilationChecks=0,torCountCases=0;
 for(let i=0;i<=8;i++)for(let d=0;d<=4;d++){
  let N=(1<<i)*(d+1),par=Array.from({length:N},(_,j)=>j);
  const root=(a)=>{while(par[a]!==a){par[a]=par[par[a]];a=par[a]}return a};
  const union=(a,b)=>{a=root(a);b=root(b);if(a!==b)par[b]=a};
  const idx=(s,a)=>s*(d+1)+a;
  const pop=(s)=>{let a=0;while(s){a+=s&1;s>>=1}return a};
  for(let s=0;s<(1<<i);s++)for(let l=0;l<i;l++)if(!(s&(1<<l)))for(let a=0;a<d;a++){union(idx(s,a),idx(s|(1<<l),a+1));graphEdges++}
  let comp=new Set(par.map((_,j)=>root(j))).size;
  ok(comp===(d===0?1<<i:i+d+1),"tensor presentation");
  if(d>=1)for(let l=0;l<=i;l++){let ss=Array.from({length:1<<i},(_,s)=>s).filter(s=>pop(s)===l);for(let a=0;a<=d;a++)for(let s of ss){ok(root(idx(s,a))===root(idx(ss[0],a)),"difference annihilation");annihilationChecks++}}
  tensorGraphCases++;
 }
 for(let k=1;k<=32;k++){
  let h0=0n,h1=0n,freeIndex=0n;
  for(let i=0;i<=k;i++){h0+=choose(k,i)*(2n**BigInt(i)-1n);h1+=choose(k,i)*(2n**BigInt(i)-BigInt(i)-1n);freeIndex+=choose(k,i)*BigInt(i)}
  ok(h0===3n**BigInt(k)-2n**BigInt(k)&&h1===3n**BigInt(k)-2n**BigInt(k)-BigInt(k)*2n**BigInt(k-1),"Tor totals");
  ok(h0-h1===freeIndex,"determinant cancellation");torCountCases++;
 }
 let preCases=0,rootCases=0,extraPre=0,extraSp=0;
 let examples=[];
 for(const p of [2,3,5,7,11])for(let k=1;k<=36;k++){
  let vb=Math.max(...Array.from({length:k+1},(_,i)=>vp(choose(k,i),p)));
  let eps=Array.from({length:k+1},(_,i)=>Number(Array.from({length:i+1},(_,l)=>vp(choose(i,l),p)).some(v=>v>0)));
  let ternary=false,multv=0;for(let i=0;i<=k;i++)for(let l=0;l<=i;l++)if(l>0){let a=vp(choose(k,i)*choose(i,l),p);multv=Math.max(multv,a);if(a)ternary=true}
  for(let e=1;e<=3;e++){
   let pre=Math.max(...eps.map((x,i)=>e*vp(choose(k,i),p)+x));
   let brute=0;while(!eps.every((x,i)=>brute>=e*vp(choose(k,i),p)&&(!x||brute>e*vp(choose(k,i),p))))brute++;
   ok(pre===brute&&pre>=e*vb&&pre<=e*vb+1,"coherent clearing");preCases++;
   if(pre>e*vb)extraPre++;
   for(let m=2;m<=9;m++)for(let j=1;j<m;j++){
    let sp=Math.max(m*e*vb,Math.min(j,m*e*multv));
    let a=0;while(a<m*e*vb||a<Math.min(j,m*e*multv))a++;
    ok(sp===a&&Math.ceil(sp/m)===Math.max(e*vb,Number(ternary)),"specialization clearing");
    rootCases++;
   }
   if(Math.max(e*vb,Number(ternary))>e*vb)extraSp++;
   if(e===1&&p===2&&(k===3||k===5))examples.push({p,k,free:vb,coherent:pre,specialized:Math.max(vb,Number(ternary))});
  }
 }
 return {pellCases,gridCases,seedChecks,algebraCases,block:{multipliers:[625,675,729],beta:"3/20"},binomialCases,tensorGraphCases,graphEdges,annihilationChecks,torCountCases,preCases,rootCases,extraPre,extraSp,examples};
}
console.log(JSON.stringify(verify(),null,2));
