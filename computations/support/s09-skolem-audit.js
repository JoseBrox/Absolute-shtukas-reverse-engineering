function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let c=a%b;a=b;b=c}return a};
 const rat=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);assert(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
 const neg=a=>[-a[0],a[1]];
 const div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const ht=a=>abs(a[0])>a[1]?abs(a[0]):a[1];
 function det(A){if(!A.length)return rat(1);return A[0].reduce((z,x,j)=>add(z,mul(j%2?neg(x):x,det(A.slice(1).map(row=>row.filter((_,k)=>k!==j))))),rat(0));}
 function sets(n,k,start=0){if(!k)return [[]];let o=[];for(let i=start;i<=n-k;i++)for(let tail of sets(n,k-1,i+1))o.push([i,...tail]);return o;}
 const minor=(A,I,J)=>det(I.map(i=>J.map(j=>A[i][j])));
 const fac=n=>{let v=1n;for(let i=1;i<=n;i++)v*=BigInt(i);return v};
 let mats=0, minors=0, heights=0;
 for(let n=1;n<=5;n++)for(let trial=1;trial<=15;trial++){
  let A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>rat((trial*17+i*13+j*11+i*j*7)%23-11,1+(trial*5+i*3+j*2)%7)));
  const d=det(A);
  const bound=A.flat().reduce((z,x)=>z*ht(x),fac(n));
  assert(ht(d)<=bound,"determinant height");heights++;
  if(!d[0])continue;
  const all=sets(n,n)[0];
  const inv=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>div((i+j)%2?neg(minor(A,all.filter(x=>x!==j),all.filter(x=>x!==i))):minor(A,all.filter(x=>x!==j),all.filter(x=>x!==i)),d)));
  for(let k=1;k<=n;k++)for(let I of sets(n,k))for(let J of sets(n,k)){
    const parity=I.concat(J).reduce((a,b)=>a+b,0)%2;
    const c=minor(A,all.filter(x=>!J.includes(x)),all.filter(x=>!I.includes(x)));
    assert(eq(minor(inv,I,J),div(parity?neg(c):c,d)),"complementary minors");minors++;
  }
  mats++;
 }
 let phi=Array.from({length:20001},(_,i)=>i);
 for(let p=2;p<phi.length;p++)if(phi[p]===p)for(let k=p;k<phi.length;k+=p)phi[k]-=phi[k]/p;
 let gap=0;for(let i=1;i<phi.length;i++){assert(2*phi[i]*phi[i]>=i,"totient inequality");gap++}
 const clog2=n=>{let p=1n,k=0n;while(p<n){p*=2n;k++}return k};
 let cutoff=0;for(let i=1n;i<=4096n;i++){let L=1n+clog2(2n*i), m=4n*i*L;assert(m>i*(1n+clog2(m+1n)),"dyadic majorant at cutoff");cutoff++;}
 let repeated=0;for(let n=0n;n<=200n;n++){
  let u=(n-6n)*(2n**n+(-2n)**n)+(n===0n?12n:0n);
  assert((u===0n)===(n===0n||n===6n||n%2n===1n),"torsion repeated-root example");repeated++;
 }
 // Check the finite cyclic closure trap: saturation loses the negative visit.
 // w=-1, F(z)=Re(z) has both signs on the actual finite two-element subgroup.
 assert((-1n)**3n<0n,"odd residue negative");
 return ["PASS: "+heights+" determinant-height bounds; "+mats+" invertible matrices; "+minors+" complementary-minor identities.",
 "PASS: "+gap+" totient bounds; "+cutoff+" exact dyadic cutoff majorants; "+repeated+" repeated-root/transient recurrence values.",
 "These are finite algebraic diagnostics, not executions of EV or the external proof search, and not a Lean replay."].join("\n");
}
console.log(run());
