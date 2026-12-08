// E08 finite lattice and chart arithmetic checks. No cohomology computed.
function run() {
 const counts={rawPaths:0,saturatedPaths:0,relativeBoundary:0,euler:0,principalCharts:0,weightFactor:0,polynomialRank:0};
 const A=(b,s)=>{if(!b)throw Error(s)};
 // Finite-rational quotient model. An edge has independent marked directions h_i,h_{i+1},D;
 // coordinates of the mismatch are exactly (v_i,-v_{i+1},-c).
 for(const p of [2n,3n,7n])for(let n=1;n<=4;n++){
  const M=p**BigInt(n);
  for(let b0=0;b0<=n;b0++)for(let b1=0;b1<=n;b1++){
   for(let v=0n;v<M && v<40n;v++){
    const admiss=(v*p**BigInt(b0))%M===0n&&(v*p**BigInt(b1))%M===0n;
    const cOK=v===0n;
    // In the normalized edge relation basis, the D coordinate cannot be changed by vertex torsion.
    for(let k=0;k<=2;k++){const a=p**BigInt(k),b=(a+v)%M;const edge=[a%M,(-b+M)%M,(-v+M)%M];
     A((edge[2]===0n)===cOK,"raw edge defect");counts.rawPaths++;}
    A(admiss===((v*p**BigInt(Math.min(b0,b1)))%M===0n),"saturated common line");counts.saturatedPaths++;
   }
  }
  for(let l=0;l<=n+2;l++){const m=p**BigInt(Math.max(0,n-l));const step=p**BigInt(l);A((m*step)%M===0n,"boundary order");if(m>1n)A((m/p*step)%M!==0n,"boundary exact");counts.relativeBoundary++;}
 }
 // Euler signs and lower bound in a finite path of trivial torsion top groups:
 for(let N=1;N<=8;N++)for(let d=1;d<=8;d++){
  const s=Array.from({length:N+1},(_,i)=>Math.max(0,d+2*i-3));
  const z=Array.from({length:N},(_,i)=>Math.max(0,2*d+4*i-3));
  const ell=z.map((v,i)=>v+s[i]+s[i+1]+(i%3));
  const e=ell.reduce((a,b)=>a+b,0)-s.reduce((a,b)=>a+b,0);
  A(e>=s.slice(1,-1).reduce((a,b)=>a+b,0)+z.reduce((a,b)=>a+b,0),"Euler bound");counts.euler++;
 }
 // Action chart group law and inverses modulo finite rings. T need not be a unit.
 const mod=(a,M)=>(a%M+M)%M;
 const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
 for(let m of [4n,8n,9n,16n,25n])for(let t=0n;t<m;t++){
  const good=[];for(let x=0n;x<m;x++)if(gcd(mod(1n+t*x,m),m)===1n)good.push(x);
  const add=(a,b)=>mod(a+b+t*a*b,m);
  for(const a of good)for(const b of good){
   A(mod(1n+t*add(a,b),m)===mod((1n+t*a)*(1n+t*b),m),"chart multiplication");counts.principalCharts++;
   for(let k of [1,2,4]){let bpow=0n;for(let i=0;i<k;i++)bpow=add(bpow,b);A(mod(1n+t*bpow,m)===mod((1n+t*b)**BigInt(k),m),"power chart");counts.principalCharts++}
  }
 }
 // [32]Q on theta-thickening and weighted Poincare coefficient factors.
 for(let h=1;h<=32;h++)for(let k=4;k<=32;k+=2){A(h<=k|| (2n**BigInt(h)>=24n&&2**(k+1)>=32),"rigidification threshold");counts.weightFactor++;}
 // Distinct lowest degrees of secondary scalar functions for finite iterated power paths.
 for(let p of [7n,11n,13n,17n])for(let N=1;N<=8;N++){
  const ex=[];for(let i=0;i<=N;i++){ex.push(p**BigInt(i));ex.push(2n*p**BigInt(i))}
  A(new Set(ex.map(String)).size===2*(N+1),"distinct analytic degrees");counts.polynomialRank++;
 }
 return counts;
}
console.log(JSON.stringify(run()));
