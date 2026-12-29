'use strict';
function assert(x,s){if(!x)throw new Error(s);}
const primes=[7n,11n,19n,23n],P=primes.reduce((a,p)=>a*p*p,1n),Q=P*P;
function mod(a,m){return (a%m+m)%m;}
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;return b===0n?a:gcd(b,a%b);}
function inv(a,m){let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}assert(a===1n,'inverse');return mod(x,m);}
function crt(a){return mod(a.reduce((s,x,i)=>{const m=primes[i]**4n,n=Q/m;return s+x*n*inv(n,m);},0n),Q);}
function row(L,h,k,l,s,fixture=[0n,0n,0n,1n]){
 const d=2n*h+k,e=2n*l+2n-(h^L),dd=2n*l+(k^h^l),ee=2n*h+2n-(l^L);
 const ss=(k^h)?-s:s;
 const [ak,ac,bk,bc]=L?[fixture[2],fixture[3],fixture[0],fixture[1]]:fixture;
 const u=[],su=[],w=[],sw=[];
 for(const p of primes) {
  const D=p*p,I=inv(4n,D);
  const a=mod((ak-d)*I,D),b=mod((ss*bc-ee)*I,D);
  const c=mod((s*ac-e)*I,D),d0=mod((bk-dd)*I,D);
  u.push(a+D*b);su.push(b+D*a);w.push(c+D*d0);sw.push(d0+D*c);
 }
 const first=[4n*crt(u)+d,s*(4n*crt(w)+e)];
 const second=[4n*crt(sw)+dd,ss*(4n*crt(su)+ee)];
 const [a,b]=L?[second,first]:[first,second];return [a[0],b[0],a[1],b[1]];
}
const pick=[[0n,0n,0n,-1n],[0n,0n,1n,1n],[0n,1n,0n,1n],[0n,0n,1n,-1n],[1n,0n,0n,1n]];
const expected=[
 [[215356172n,0n,-4098308460n,-4098308460n],[-2372188488n,1024577115n,107678086n,-3289087517n],[-1024577115n,3289087517n,2372188488n,-6470496948n],[-2156832316n,1024577115n,-4205986546n,-5338241747n],[-2049154230n,916899029n,-916899029n,-6793531206n]],
 [[215356172n,0n,-6578175034n,-2049154230n],[1024577115n,-2156832316n,-1239933287n,107678086n],[3289087517n,-1239933287n,-4421342718n,2372188488n],[1132255201n,-2264510402n,-4313664632n,1132255201n]]
];
const out=[];
for(const L of [0n,1n]){
 const base=row(L,0n,0n,0n,1n),ps=L?[0,1,2,4]:[0,1,2,3,4];
 const rows=ps.map((i,k)=>row(L,...pick[i]).map((x,j)=>{const d=x-base[j];assert(d%P===0n,'lattice normalization');assert(d/P===expected[Number(L)][k][j],'witness row');return d/P;}));
 const gs=[0,2].map(j=>{let v=0n;for(let i=0;i<rows.length;i++)for(let k=i+1;k<rows.length;k++)v=gcd(v,rows[i][j]*rows[k][j+1]-rows[i][j+1]*rows[k][j]);return v;});
 assert(gs.every(g=>g===1n),'both projected lattices saturated');
 out.push({label:String(L),rows:rows.map(r=>r.map(String)),gcd:gs.map(String)});
}

function diff(f,which){
 const a=row(0n,0n,0n,0n,1n,f), b=row(0n,1n,1n,0n,1n,f);
 return b.map((x,j)=>{assert((x-a[j])%P===0n,'normalization');return (x-a[j])/P*(which===2?2n:1n);});
}
const base=[0n,57n,2355n,2n];
const Gk1=diff(base,0),Gk2=diff([0n,57n,2355n,981289043n],0);
const Gc1=diff(base,2),Gc2=diff([981289041n,57n,2355n,2n],2);
assert(Gk1[0]-Gk2[0]===4n*P&&Gk1[1]===Gk2[1],'exact actual gross kappa switch');
assert(Gc1[3]-Gc2[3]===8n*P&&Gc1[2]===Gc2[2],'exact actual gross c switch');
const pmods=primes.map(p=>p*p);
const coeff=pmods.map(m=>{const n=P/m;return n*mod(inv(n,m)**2n,m);});
for(let i=0;i<4;i++)for(let j=0;j<4;j++)checkCoeff(i,j);
function checkCoeff(i,j){
 const m=pmods[j];
 assert(mod(coeff[i],m)===(i===j?inv(P/m,m):0n),'global P division CRT coefficient');
}
for (const a of [-(P**4n), -P-2n, -1n, 0n, 1n, 2n, P+3n, P**4n]) {
 const rs=pmods.map(m=>mod(a*(P/m),m));
 assert(mod(rs.reduce((t,r,i)=>t+r*coeff[i],0n)-a,P)===0n,'fine then gross correction');
}
const residueTable=[
 [[0,0,4,4],[0,0,4,2],[0,0,0,4],[0,1,0,0],[0,2,6,3],[3,3,0,0],[2,2,4,4],[0,0,2,4],[0,2,3,2],[3,1,0,0]],
 [[0,0,4,4],[0,0,2,6],[0,0,6,6],[0,0,6,4],[1,0,0,0],[2,0,1,6],[3,3,0,0],[2,2,2,0],[2,0,4,7],[1,3,0,0]]
];
function jets(A,B,p){
 const a=A[0],b=A[1],E=B[0]-a-b,F=B[1]-b,c=3n*E-F,d=F-2n*E;
 return [a+2n*b+4n*c+8n*d,b+4n*c+12n*d,c+6n*d,d].map(x=>mod(x,p));
}
function node(f){
 const [A,C,B,D]=f;
 const cr=[],ci=[];
 for(const p of primes) {
  const x=jets([mod(A,p),mod(A/p,p)],[mod(B,p),mod(B/p,p)],p);
  const mid=(p-1n)/2n, bal=(r)=>mod(r+mid,p)-mid;
  const lo=n=>bal(n), hi=n=>bal((n-lo(n))/p);
  const y=jets([lo(C),hi(C)],[lo(D),hi(D)],p).map(bal);
  cr.push(mod(x.reduceRight((s,d)=>s*p+d,0n),p**4n));
  ci.push(mod(y.reduceRight((s,d)=>s*p+d,0n),p**4n));
 }
 return [crt(cr),crt(ci)];
}
const fxs=[[0,0,0,1],[0,0,0,2],[0,1,0,1],[0,1,0,2],[0,2,0,1],[0,2,0,2],[0,0,1,1],[0,0,1,2],[0,1,1,1],[0,1,1,2]].map(a=>a.map(BigInt));
const rowSpecs=[
 ["000+/000-","000+/001+","000+/001+","000+/001+","000+/001+","000+/010+","000+/010+","000+/100+","000+/100+","001+/011+"],
 ["000+/000-","000+/000-","000+/000-","000+/001+","000+/001+","000+/001+","000+/010+","000+/010+","000+/100+","001+/011+"]
];
const target=[
 [[[0,-4],[2,-3]],[[0,-3],[0,-1]],[[0,-3],[0,1]],[[0,-3],[1,-3]],[[0,-3],[2,-4]],[[0,-4],[1,-4]],[[0,-4],[2,-3]],[[0,-3],[0,-1]],[[0,-3],[2,-4]],[[0,-3],[1,-3]]],
 [[[0,-3],[0,-1]],[[0,-4],[2,-3]],[[0,-4],[2,-3]],[[0,-4],[0,-2]],[[0,-4],[1,-4]],[[0,-3],[2,-4]],[[0,-3],[1,-3]],[[0,-4],[2,-3]],[[0,-4],[2,-3]],[[0,-4],[1,-4]]]
];
const residues=[4n,4n,8n,8n];
for(const L of [0,1]){
 const keys=new Set();let cover=[[0,0,0,0]];
 for(let i=0;i<10;i++){
  const [A,B]=node(fxs[i]);
  assert(B!==0n,'nonzero fiber');
  const key=String(A)+':'+String(B<Q-B?B:Q-B);
  assert(!keys.has(key),'distinct nonconjugate fibers');keys.add(key);
  const [[r1,t1],[r2,t2]]=target[L][i].map(a=>a.map(BigInt));
  for (const [r,t] of [[r1,t1],[r2,t2]]) {
   assert(r>=0n&&r<4n&&t>=-4n&&t<4n,'target ranges');
   assert(((mod(A+Q*r,4n)/2n)^mod(B+Q*t,2n))===BigInt(L),'target clock');
  }
  const both=rowSpecs[L][i].split('/').map(u=>row(BigInt(L),...u.slice(0,3).split('').map(BigInt),u[3]==='+'?1n:-1n,fxs[i]));
  const w=both[1].map((x,j)=>{
   const d=x-both[0][j];assert(d%P===0n,'row difference divisible');
   return Number(mod((r1-r2)*(j<2?d/P:0n)+(t1-t2)*(j>=2?d/P:0n),residues[j]));
  });
  assert(w.every((x,j)=>x===residueTable[L][i][j]),'residue witness');
  cover=cover.concat(cover.map(a=>a.map((x,j)=>(x+w[j])%Number(residues[j]))));
  assert(new Set(cover.map(a=>a.join(','))).size===cover.length,'one-use coverage doubles');
 }
 assert(cover.length===1024,'all quotient targets');
}
console.log(JSON.stringify({P:String(P),Q:String(Q),coeff:coeff.map(String),residueCoverage:[1024,1024],out}));
