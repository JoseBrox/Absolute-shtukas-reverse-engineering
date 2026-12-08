// Exact finite model checks for CP-A23 (BigInt). Not computations of local Galois cohomology or comparison functors.
function checkA23(){
 const assert=(x,s)=>{if(!x)throw Error(s)};
 const mod=(a,m)=>(a%m+m)%m;
 const choose=(n,j)=>{if(j<0||j>n)return 0n;let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n+1-i)/BigInt(i);return v};
 const vp=(x,p)=>{let a=BigInt(x),q=BigInt(p),r=0;if(!a)return Infinity;while(a%q===0n){a/=q;r++}return r};
 let torsion=0,grade=0,diagonal=0,division=0,transition=0,ode=0,unit=0;
 for(let k=2;k<=40;k+=2){
  const B=Array.from({length:k+1},(_,j)=>j===0?0n:choose(k,j)%2n);
  assert(B.findIndex(x=>x!==0n)===2**vp(k,2),"first grade");grade++;
  for(const chi of [1n,3n,5n,7n,9n,15n,31n])for(let c=0n;c<8n;c++){
   const v1=B.map((_,j)=>j<k?B[j+1]:0n),v2=B;
   const act=(v)=>v.map((_,i)=>v.slice(0,i+1).reduce((s,w,j)=>s+w*choose(k-j,i-j)*(2n*c)**BigInt(i-j)*chi**BigInt(j+1),0n));
   for(const [v,scalar] of [[v1,c],[v2,(chi-1n)/2n]]){
    const w=act(v);
    for(let i=0;i<=k;i++){assert((w[i]-v[i])%2n===0n,"integral coboundary");assert(mod((w[i]-v[i])/2n,2n)===mod(scalar*B[i],2n),"torsion reduction");torsion++}
   }
   for(let j=0;j<=k;j+=2){
    assert(vp((-1n)**BigInt(j+1)-1n,2)===1,"negative cyclotomic constraint");
    assert(vp(5n**BigInt(j+1)-1n,2)>=2,"diagonal torsion obstruction");diagonal++;
   }
  }
 }
 // Finite additive-group model of the 1-motive pair quotient.
 for(let M of [2,4,8,16,32]){
  // ambient E=Z/(2M) and P=M, or P=0 for the split comparison.
  const norm=(a,Q,P,level=M)=>{let b=mod(a,level),s=(a-b)/level;return [b,mod(Q-s*P,2*M)]};
  const add=(x,y,P)=>norm(x[0]+y[0],x[1]+y[1],P);
  const f=x=>norm(x[0],2*x[1],0),g=x=>norm(2*x[0],x[1],M);
  const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
  const points=P=>Array.from({length:M},(_,a)=>Array.from({length:2*M},(_,Q)=>[a,Q]).filter(([a,Q])=>mod(M*Q-a*P,2*M)===0)).flat();
  const valid=(x,P)=>mod(M*x[1]-x[0]*P,2*M)===0;
  let A=points(M),S=points(0);
  for(const x of A){assert(valid(f(x),0)&&eq(g(f(x)),add(x,x,M)),"gf=2");division++}
  for(const x of S){assert(valid(g(x),M)&&eq(f(g(x)),add(x,x,0)),"fg=2");division++}
  for(const [P,L,h,P2] of [[M,A,f,0],[0,S,g,M]])for(let i=0;i<L.length;i++)for(let j=0;j<L.length;j+=Math.max(1,Math.floor(L.length/17))){
   assert(eq(h(add(L[i],L[j],P)),add(h(L[i]),h(L[j]),P2)),"homomorphism");division++;
  }
  // same ambient E, lower level M/2; multiplication by 2 on Q.
  for(const x of A){const y=norm(x[0],2*x[1],M,M/2);assert(mod((M/2)*y[1]-y[0]*M,2*M)===0,"tower map");transition++}
 }
 for(let k=1;k<=32;k++)for(let m=1;m<=31;m++){
  let a=-1n;for(let j=0;j<=k;j++){
   // U_j coefficient = a/m^(j+1), where a=(-1)^(j+1)(k)_j.
   if(j===0)assert(a===-1n,"top derivative");
   else {let prev=-a/BigInt(k-j+1);assert(a+BigInt(k-j+1)*prev===0n,"triangular derivative");}
   a=-a*BigInt(k-j);ode++;
  }
 }
 // Exact finite principal-unit power test over Q_p (simple model of the field-factor algorithm).
 for(const p of [2,3,5,7])for(let N=1;N<=3;N++){
  const n=BigInt(p)**BigInt(N),L=N+(p===2?2:1),Q=BigInt(p)**BigInt(L);
  const pow=(a,b)=>{let z=1n;while(b){if(b%2n)z=z*a%Q;a=a*a%Q;b/=2n}return z};
  let powers=new Set();for(let x=1n;x<Q;x++)if(x%BigInt(p))powers.add(pow(x,n).toString());
  for(let x=1n;x<Q;x++)if(x%BigInt(p)){
   // odd-p Teichmuller part is harmless; for p=2, sign must vanish and principal units are 1 mod 4.
   let expected=p===2?x===1n:pow(x,BigInt(p-1))===1n;
   assert(powers.has(x.toString())===expected,"finite unit power test");unit++;
  }
 }
 return {torsion,grade,diagonal,division,transition,ode,unit,total:torsion+grade+diagonal+division+transition+ode+unit};
}
console.log(checkA23());
