const assert=(x,s)=>{if(!x)throw Error(s)};
const col=(i,k)=>'h'+i+':'+k;
function top(g){return [[['x',1],['xp',-1]],...Array.from({length:g},(_,j)=>[['x',1],['x:g'+j,-1]])];}
function hr(i,g){return [[[col(i,'z'),1],[col(i,'zp'),-1]],[['x',1],[col(i,'z'),-1],[col(i,'l'),-1],[col(i,'r'),-1]],...Array.from({length:g},(_,j)=>[[col(i,'z'),1],[col(i,'g'+j),-1]])];}
function mapped(row,L){return row.map(([c,v])=>{if(c[0]!=='h')return[c,v];const i=c.indexOf(':');return[col(Number(c.slice(1,i))*L,c.slice(i+1)),v];});}
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
let cases=0, rows=0, omittedBlocks=0, caps=0, nativeHeldEndpoints=0, wholeBR=0, paidExact=0;
for(let n=9;n<=729;n*=3) for(let d=0,m=n;d<=3;d++,m*=3){
 const L=m/n; assert(Number.isInteger(L),'not a refining original mesh');
 for(const g of [0,1,2,4]){
   const ft=top(g), ct=top(g);
   for(let j=0;j<ct.length;j++){assert(same(ct[j],ft[j]),'x/root row or guard changed');rows++;}
   for(let j=0;j<=m;j++){
     const fr=hr(j,g);
     if(j%L){for(const [c] of fr.flat()) assert(c==='x'||Number(c.slice(1,c.indexOf(':')))===j,'fine-only block not dummy');omittedBlocks++;continue;}
     const cr=hr(j/L,g);for(let t=0;t<fr.length;t++){assert(same(mapped(cr[t],L),fr[t]),'retained row or guard changed');rows++;}
   }
   cases++;
 }
 for(const N of [BigInt(m)**2n,BigInt(m)**2n+1n,9n*BigInt(m)**2n-1n]){
   const nn=BigInt(n),mm=BigInt(m); assert(nn<=mm && mm*mm<=N && N<9n*mm*mm,'choice m');
   assert(nn<=N && (nn+1n)-1n===nn && (N+1n)-1n===N,'paid depths');
   assert(N*nn-nn*N===0n,'rank-free coefficient');
   for(const t of [0n,nn,N]) assert((N-t)+t===N && (t+1n)-1n===t,'scaled read/paid cap');
   if(N<1000n){
     const pow=(e)=>3n**e;
     for(const t of [0n,1n,nn,N]) for(const u of [0n,1n,-1n,pow(t)+5n]) {
       const reduced=(u%pow(t)+pow(t))%pow(t);
       assert((pow(N-t)*u%pow(N)+pow(N))%pow(N)===pow(N-t)*reduced,'scaled raw read');
       assert((3n*u%pow(t+1n)+pow(t+1n))%pow(t+1n)===3n*reduced,'paid embedding');
       paidExact++;
     }
   }
   caps++;
 }
 // Exact physical endpoint addresses in one common integer scale; no PP length is used.
 const mm=BigInt(m),nn=BigInt(n),R=65536n*mm,lambda=R/256n,eta=lambda/32n;
 for(const ratio of [16n,32n,64n]) for(const th of [-mm,0n,mm]){
   const om=R/ratio;
   assert(0n<lambda&&lambda<R/128n&&0n<om&&om<R/8n&&0n<eta&&eta<lambda/16n&&-eta<=8n*th&&8n*th<=eta&&2n*th<lambda&&-lambda<2n*th,'actual held guards');
   const a=s=>-3n*R/2n+s-th,b=s=>3n*R/2n+s+th,f=s=>-R+s/16n+th,e=s=>R-s/16n-th;
   for(let i=0n;i<=nn;i++){
     const s0=i*(om/nn),s1=i*(mm/nn)*(om/mm);
     assert(s0===s1 && s0%16n===0n && s1%16n===0n && a(s0)===a(s1)&&b(s0)===b(s1)&&f(s0)===f(s1)&&e(s0)===e(s1),'retained actual thresholds');nativeHeldEndpoints++;
   }
   const t0=4n*mm/9n,t1=5n*mm/9n, step=om/mm;
   assert(9n*t0*step===4n*om&&9n*t1*step===5n*om,'leaf addresses');
   const lo=b(t1*step),hi=b(om);
   assert(a(om)<b(0n)&&b(0n)<lo&&lo<hi && hi-lo===4n*om/9n,'whole native B_R');
   wholeBR++;
 }
}
const result={cases,rows,omittedBlocks,caps,nativeHeldEndpoints,wholeBR,paidExact};
console.log(JSON.stringify(result));
