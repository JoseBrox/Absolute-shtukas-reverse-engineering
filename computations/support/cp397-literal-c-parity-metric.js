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
const p2=primes.map(p=>p*p);
function crtPair(a,mods){const P=mods.reduce((a,b)=>a*b,1n);return mod(a.reduce((s,x,i)=>{const m=mods[i],n=P/m;return s+x*n*inv(n,m);},0n),P);}
function chambers(deta,dxi){
 const res=Array.from({length:16},(_,b)=>crtPair([mod(deta,4n),...p2.map((m,i)=>mod((deta-dxi-4n*BigInt((b>>i)&1))*inv(P/m,m),m))],[4n,...p2]));
 assert(new Set(res.map(String)).size===16,'distinct chambers');
 const circ=d=>d<4n*P-d?d:4n*P-d;
 const min=res.map(circ).reduce((a,b)=>a<b?a:b);
 return {min,res};
}
const Kactive=chambers(1n,0n),Ki0=chambers(3n,2n),Ki1=chambers(1n,2n);
const Ca=chambers(2n,3n),Ci0=chambers(-1n,0n),Ci1=chambers(1n,0n);
assert([Kactive,Ki0,Ki1].every(({min})=>25n*(min-4n)>=4n*P),'both kappa lift populations exceed P/25');
for(const {res} of [Ca,Ci0,Ci1]){
 const found=res.some(d=>100n*(d-4n)>=4n*P&&100n*(4n*P-d-4n)>=4n*P);
 assert(found,'c chamber with both lift populations exceeds P/100');
}
for(let a=0n;a<4n;a++){
 const jj=[0n,1n,2n,3n];const k=h=>jj.filter(j=>mod(a+j,4n)/2n===h);
 assert([0n,1n].some(h=>k(h)[1]-k(h)[0]===1n),'some high class permits adjacent kappa lifts');
}
const FP=p2.map(m=>{const n=P/m;return n*mod(inv(n,m)**2n,m);});
for (const v of [0n,1n,-1n,P**4n,-(P**4n),P+1n]) {
 const r=p2.map(m=>mod(v*inv(3n*inv(P/m,m),m),m));
 assert(mod(r.reduce((s,x,i)=>s+3n*x*FP[i],0n)-v,P)===0n,'fine steps 3 is unit');
}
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

const fixtures=[
 [[0,0,0,1],0],[[0,0,0,1],1],[[0,0,0,2],0],[[0,0,0,2],1],
 [[0,1,0,1],0],[[0,1,0,1],1],[[0,1,0,2],0],[[0,1,0,2],1]
];
const rows=[
 ["000+/001+","100+/100-","000+/001+","100+/101+","000+/010+","100+/110+","000+/010+","101+/111+"],
 ["000+/000-","100+/100-","000+/001+","100+/101+","000+/010+","100+/110+","000+/010+","101+/111+"]
];
const targets=[
 [[[0,-4],[0,-2]],[[2,-3],[2,-1]],[[0,-3],[0,1]],[[2,-4],[3,-4]],[[0,-3],[1,-3]],[[2,-4],[3,-4]],[[0,-3],[1,-3]],[[2,-4],[3,-4]]],
 [[[0,-3],[0,-1]],[[2,-4],[2,-2]],[[0,-4],[0,-2]],[[2,-3],[3,-3]],[[0,-4],[1,-4]],[[2,-3],[3,-3]],[[0,-4],[1,-4]],[[2,-3],[3,-3]]]
];
const expected=[
 [[0,0,2,1],[0,0,2,0],[0,0,0,2],[0,3,0,0],[3,3,0,0],[3,1,0,0],[3,3,0,0],[3,3,0,0]],
 [[0,0,2,2],[0,0,2,0],[0,0,3,2],[3,0,0,0],[3,3,0,0],[1,3,0,0],[3,3,0,0],[3,3,0,0]]
];
function physical(L,desc,fixture){
 return row(BigInt(L),...desc.slice(0,3).split('').map(BigInt),desc[3]==='+'?1n:-1n,fixture);
}
const covers=[];
for (const L of [0,1]){
 const zh=1-L, zr=2*zh;
 assert((zr>>1)===zh&&((zh^L)===1),'zero-odd-c target orientation parity');
 const zero=physical(L,L?'001+':'100+',[0n,0n,0n,0n]);
 assert(zero[2]%P===0n&&zero[3]%P===0n,'zero-odd-c row normalization');
 const first=[0,0,Number(mod(-zero[2]/P,4n)),Number(mod(-zero[3]/P,4n))];
 assert(first.join(',')===(L?'0,0,2,1':'0,0,3,0'),'zero-odd-c witness');
 let cover=[[0,0,0,0],first];const keys=new Set();
 for(let i=0;i<8;i++){
  const [values,h]=fixtures[i],fx=values.map(BigInt),[A,B]=node(fx);
  assert(B!==0n,'nonzero fiber');
  const key=String(A)+':'+String(B<Q-B?B:Q-B)+':'+String(h);
  assert(!keys.has(key),'distinct nonconjugate parity strata');keys.add(key);
  const [[r1,t1],[r2,t2]]=targets[L][i].map(a=>a.map(BigInt));
  for (const [r,t] of [[r1,t1],[r2,t2]]) {
   assert(r>=0n&&r<4n&&t>=-4n&&t<4n,'target ranges');
   assert(mod(A+Q*r,4n)/2n===BigInt(h)&&mod(B+Q*t,2n)===BigInt(h^L),'target split');
  }
  const both=rows[L][i].split('/').map(u=>{assert(Number(u[0])===h,'source split');return physical(L,u,fx);});
  const w=both[1].map((x,j)=>{
   const d=x-both[0][j];assert(d%P===0n,'row difference divisible');
   const n=(j<2?r1-r2:t1-t2)*d/P;assert(j<2||n%2n===0n,'normalized even c');
   return Number(mod(j<2?n:n/2n,4n));
  });
  assert(w.every((x,j)=>x===expected[L][i][j]),'residue witness');
  const all=cover.concat(cover.map(a=>a.map((x,j)=>(x+w[j])%4)));
  cover=[...new Map(all.map(a=>[a.join(','),a])).values()];
 }
 assert(cover.length===256,'all parity-split quotient targets');
 covers.push(cover.length);
}
console.log(JSON.stringify({P:String(P),kappaChamberMinima:[Kactive,Ki0,Ki1].map(x=>String(x.min)), cChamberMinima:[Ca,Ci0,Ci1].map(x=>String(x.min)), fine:FP.map(String),residueCoverage:covers}));
