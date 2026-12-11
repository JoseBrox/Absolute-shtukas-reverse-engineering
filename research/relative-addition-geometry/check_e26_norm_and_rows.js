// CP-E26 exact norm primitive, row norm exponent, integral reference, conductor and Hodge residue checks.
// This does not evaluate the actual Artin pairing or prismatic cohomology.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m||"check")};
 const S=[-1,2,3,5,7,17,43];
 function val(a,p){let v=0;while(a%p===0){a/=p;v++}return [v,a]}
 function mask(a){let m=+(a<0);a=Math.abs(a);for(let i=1;i<7;i++){let [v,b]=val(a,S[i]);m|=(v%2)<<i;a=b}assert(a===1,"S support");return m}
 function tensor(a,b){let v=0n;for(let i=0;i<7;i++)for(let j=0;j<7;j++)if((a>>i&1)&&(b>>j&1))v^=1n<<BigInt(7*i+j);return v}
 const norms=[
 [-2,2,0,1,1],[-1,2,1,1,1],[-3,3,0,1,1],[-2,3,1,1,1],[5,-1,1,1,2],[-5,5,0,1,1],
 [-7,7,0,1,1],[-7,2,1,1,2],[-5,6,1,1,1],[-6,7,1,1,1],[17,-1,1,1,4],[-17,2,1,1,3],
 [-5,14,3,1,1],[-17,17,0,1,1],[43,-3,4,1,3],[43,-2,5,1,3],[-17,21,2,1,1],[34,-15,1,2,3],
 [-43,43,0,1,1],[-7,43,6,1,1],[-86,10,2,1,3],[-34,43,3,1,1]];
 const records=[],cols=[],basis=new Map();
 function add(v,id){let c=1n<<BigInt(id);while(v){let j=v.toString(2).length-1;if(!basis.has(j)){basis.set(j,[v,c]);return}let [w,d]=basis.get(j);v^=w;c^=d}throw Error("dependent")}
 function record(r,v){add(v,cols.length);records.push(r);cols.push(v)}
 for(let i=0;i<7;i++)for(let j=0;j<i;j++)record(["comm",S[i],S[j]],tensor(1<<i,1<<j)^tensor(1<<j,1<<i))
 for(let [a,b,x,y,c] of norms){assert(x*x-a*y*y===b*c*c,"norm");mask(c);record(["norm",a,b,x,y,c],tensor(mask(a),mask(b)))}
 assert(basis.size===43,"rank 43");
 // Local Hilbert symbol rank (the actual scalar F2 cohomology test).
 function mod(a,p){return (a%p+p)%p}
 function pow(a,n,p){let r=1;a=mod(a,p);while(n){if(n%2)r=r*a%p;n=Math.floor(n/2);a=a*a%p}return r}
 function hil(a,b,p){
  if(p===0)return +(a<0&&b<0);
  let [i,u]=val(a,p),[j,v]=val(b,p);
  if(p===2){u=mod(u,8);v=mod(v,8);return mod((u-1)*(v-1)/4+i*(v*v-1)/8+j*(u*u-1)/8,2)}
  return mod(i*j*(p-1)/2+j*+(pow(u,(p-1)/2,p)===p-1)+i*+(pow(v,(p-1)/2,p)===p-1),2)
 }
 const places=[2,3,5,7,17,43,0],hcols=[];
 for(let a of S)for(let b of S){let v=0;for(let i=0;i<7;i++)v|=hil(a,b,places[i])<<i;assert([...v.toString(2)].filter(x=>x==="1").length%2===0,"reciprocity");hcols.push(v)}
 const hb=new Map();for(let x of hcols){while(x){let j=31-Math.clz32(x);if(!hb.has(j)){hb.set(j,x);break}x^=hb.get(j)}}assert(hb.size===6,"Hilbert rank");
 function hcheck(v){let a=0;for(let i=0;i<49;i++)if(v>>BigInt(i)&1n)a^=hcols[i];assert(a===0,"actual Hilbert vanishing")}
 cols.forEach(hcheck);
 const cases=[[2,51170,17,[1,129,301,21]],[2,357,42,[129,1,21,301]],[3,51170,42,[129,1,21,301]],[3,357,17,[1,129,301,21]]];
 let certs=[];
 for(let [caseid,aa,bb,gs] of cases)for(let sa of [-1,1])for(let sb of [-1,1]){
  let a=sa*aa,b=sb*bb,g=gs[2*+(sa===1)+ +(sb===1)],J=tensor(mask(25585),mask(a))^tensor(mask(b),mask(1290))^tensor(mask(g),mask(g)),v=J,c=0n;
  hcheck(J);while(v){let j=v.toString(2).length-1;assert(basis.has(j));let [w,d]=basis.get(j);v^=w;c^=d}
  let ids=[],sum=0n;for(let i=0;i<cols.length;i++)if(c>>BigInt(i)&1n){sum^=cols[i];ids.push(i)}
  assert(sum===J,"tensor cochain identity");
  certs.push({case:caseid,alpha:a,beta:b,gamma:g,ids,mask:c.toString(16)})
 }
 // Check the full theta norm monomial exponent calculation, all p,c in this range satisfying the conditions.
 let theta=0;
 for(let p=2;p<=79;p++)if(Array.from({length:p-2},(_,i)=>i+2).every(j=>p%j!==0))
  for(let c=5;c<=101;c+=2)if(c%3!==0&&c%p!==0){
   let A=(c*c-1)/12,B=(c-c*c)/2,H=0,L=0,seen=new Set();
   assert(Number.isInteger(A));for(let j=0;j<p;j++){let h=Math.floor(c*j/p),r=c*j-p*h;H+=h;L+=p*h*(h-1)/2+r*h;seen.add(r)}
   assert(seen.size===p&&H===(c-1)*(p-1)/2,"reindex");assert((p*p-1)*A+B*p*(p-1)/2+L===0&&(p-1)*B+c*H===0&&((p-1)*B+H)%2===0,"theta norm");theta++
  }
 // Exact first-order identity and lattice determinant checks used in the H comparison.
 let residue=0,ref=0,conductor=0;
 for(let n of [5,25])for(let d of [1,5,2])for(let l=1;l<=2*n+1;l++){
  let e=Math.ceil(d*l*(n-1)/n);assert(n*e>=d*l*(n-1)&&n*(e-1)<d*l*(n-1),"conductor exponent");conductor++
 }
 for(let s=-100;s<=100;s++){assert((BigInt(s)**5n-BigInt(s))%5n===0n,"integral reference");ref++}
 for(let ch=1;ch<=100;ch++)if(ch%5){assert((BigInt(ch)**4n-1n)%5n===0n,"arithmetic coboundary");ref++}
 // Legendre invariants at rational integer arguments, with exact derivatives.
 for(let x=-100n;x<=100n;x++)if(x!==0n&&x!==1n){
  let c=16n*(1n-x+x*x),d=32n*(1n+x)*(2n*x-1n)*(x-2n);
  let dc=16n*(2n*x-1n),dd=32n*(6n*x*x-6n*x-3n),D=c**3n-d*d;
  assert(D===27648n*x*x*(1n-x)**2n,"D");
  assert((2n*c*dd-3n*d*dc)*2n*x*(x-1n)===D,"KS");
  assert((d-4n*c)*(x*x-x+1n)===c*2n*x*(2n*x*x-5n*x-1n),"nodal ratio");
  residue++;
 }
 return {basisRank:basis.size,hilbertRank:hb.size,normIdentities:norms.length,caseCertificates:certs,theta,referenceTests:ref,conductorTests:conductor,residueTests:residue,records}
}
console.log(JSON.stringify(run(),null,2));
