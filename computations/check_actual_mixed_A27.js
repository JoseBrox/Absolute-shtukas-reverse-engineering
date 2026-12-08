"use strict";
// A141: actual finite affine Galois generators, not random lattice models.
// A140/A142: exact normalized leading coefficients of the actual period formulas.
const {solveMod,verify}=require("./check_joint_finite_cohomology.js");
const {mixedTest}=require("./check_mixed_membership_A26.js");
function mod(a,m){return ((a%m)+m)%m}
function vp(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
function bin(n,j){if(j<0||j>n)return 0n;let x=1n;for(let i=1;i<=j;i++)x=x*BigInt(n+1-i)/BigInt(i);return x}
function inv(a,p){let x=1n;for(let i=0n;i<p-2n;i++)x=mod(x*a,p);if(mod(a*x,p)!==1n)throw Error("nonunit");return x}
function invmod(a,m){let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}if(a!==1n)throw Error("nonunit");return mod(x,m)}
function power(a,n,m){let x=1n;for(;n;n>>=1n){if(n&1n)x=x*a%m;a=a*a%m}return mod(x,m)}
const gens=[[-1n,0n],[5n,0n],[1n,1n]];
function affine(k){return gens.map(([chi,c])=>Array.from({length:k+1},(_,i)=>Array.from({length:k+1},(_,j)=>i<j?0n:bin(k-j,i-j)*(2n*c)**BigInt(i-j)*chi**BigInt(j+1))))}
function dyadic(k,d,u){
 // u=3 or 5, d odd. sqrt(t) is NOT cyclotomic; the full affine
 // image is certified by the argument of A136, including the three generators.
 if(d%2!==1||![3,5].includes(u))throw Error("scope");
 const C=2+Math.floor(Math.log2(k+1)),s=d===1?0:d-2;
 if(d>1&&d>vp(BigInt(k),2n)+2)throw Error("scope");
 const actions=affine(k),eta=[],H=[],Z=[];
 for(const [chi,c] of gens){
  const km=mod((chi-1n)/2n,2n),k2=mod((chi*chi-1n)/8n,2n);
  const k5=mod(c+k2+(u===3?km:0n),2n);
  // eta reduces modulo 2 to the augmentation reference R.
  // Its valuation is d, odd, so a=0 and its relation column vanishes
  // in the actual modulus. No higher eta residues are assumed.
  eta.push(Array.from({length:k+1},(_,j)=>j===0?mod(c,2n):0n));
  Z.push(Array.from({length:k+1},(_,j)=>j===k?k2:0n));
  // H'=H/(u_k/2), Z'=Z/Q_k; all omitted rZ terms vanish in the
  // modulus 2^(1+s). Z' need only be known mod 2.
  if(d===1){
   const plus=u===5?km:mod(km+k5,2n);
   const minus=u===5?mod(km+k5,2n):km;
   H.push(Array.from({length:k+1},(_,j)=>mod((j===0?plus:0n)+minus*bin(k,j),2n)));
  }else H.push(Array.from({length:k+1},(_,j)=>j===0?0n:2n**BigInt(s)*k5*mod(bin(k,j),2n)));
 }
 const out=mixedTest(solveMod,2n,1,0,s,C,actions,eta,H,Z);
 if(!verify(out.matrix,out.rhs,2n,out.exponent,out))throw Error("bad congruence certificate");
 const expected=d>1&&(k&(k-1))===0;
 if(out.ok!==expected)throw Error("unexpected actual mixed order "+JSON.stringify({k,d,u,got:out.ok,expected}));
 return {k,d,u,normalizedBAtLeastOne:out.ok,certificateType:out.ok?"solution":"annihilator"};
}
function bottom(p,r){
 const m=p**BigInt(r);let x=0n;
 for(let a=1n;a<m;a++)if(a%p!==0n)x+=((a&1n)?-1n:1n)*power(invmod(a,m),5n,m);
 return mod(x*invmod(2n,m),m);
}
function diagonal(p){
 const L1=bottom(p,1),L2=bottom(p,2);
 const nu=vp(L2,p);if(nu>1)throw Error("more precision needed");
 const d=p**5n,k=4n,a=5n,s=d-k-1n,b=BigInt(nu+1),bm=a>b?a:b,e=bm-b;
 const plane=s+(a<b?a:b),triple=s+a+b;
 if(triple-plane!==bm||2n*d-k-1n<a)throw Error("order inconsistency");
 return {p:String(p),bottom1:String(L1),bottom2:String(L2),nu,d:String(d),s:String(s),b:String(b),e:String(e),bMix:String(bm),plane:String(plane),triple:String(triple)};
}
function det3(M){return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])}
function edge(p){
 // k=4. Dominant minor after taking the bottom entry in PZ(t^p).
 // Rows 0..2 are X(t), Z^an(t), -B(t) where B=S-a_*Z minus constant.
 // Row 3 of PX(t^p) contributes u*Gamma_3. p^5 and p from P in row3
 // were factored, along with t,t^2,t^4,t^p.
 let gamma=j=>{let a=(-2n)**BigInt(j);for(let i=0;i<j;i++)a*=BigInt(4-i);return a};
 let lambda=j=>24n*2n**BigInt(4-j)*gamma(j), u=-16n;
 let ast=mod(-21n*inv(32n,p),p);
 let M=Array.from({length:3},(_,j)=>[mod(u*gamma(j),p),mod(lambda(j),p),mod(-ast*lambda(j)*inv(2n**BigInt(j+1),p),p)]);
 const lead=mod(det3(M)*u*gamma(3),p);
 if(!lead)throw Error("leading coefficient cancellation");
 const nu=vp(bottom(p,2),p);if(nu>1)throw Error("more bottom precision needed");
 const d=BigInt(12+nu),w=BigInt(5+nu);
 const dominant=w+(p+7n)*d+6n;
 const bounds=[w+(3n*p+5n)*d+5n,w+(3n+3n*p)*d+3n,(7n+3n*p)*d+8n,(7n+3n*p)*d+6n];
 if(bounds.some(x=>x<=dominant))throw Error("not strict");
 const c0lead=mod(det3(M)*(u*gamma(3)*lambda(4)-u*gamma(4)*lambda(3)),p);
 if(!c0lead)throw Error("constant-free leading coefficient cancellation");
 let chamberChecks=0;
 for(let a=1n;a<=3n;a++)for(let d0=1n;d0<=4n;d0++){
  const m=p**a;
  if(4n*(m-1n)*d0<=5n*a || (2n*m-4n)*d0<=3n*a)throw Error("chamber inequalities");
  const e0=(7n+3n*m)*d0+6n*a,e1=(7n+m)*d0+6n*a;
  if(e0-e1!==2n*m*d0)throw Error("critical depth");
  chamberChecks++;
 }
 return {p:String(p),d:String(d),leadingMinorUnit:String(lead),constantFreeLeadingMinorUnit:String(c0lead),detOrder:String(dominant),strictOtherTerms:bounds.map(String),chamberChecks};
}
function run(){
 let n=0,yes=0,no=0;
 for(let k=4;k<=64;k+=2)for(let d=1;d<=vp(BigInt(k),2n)+2;d+=2)for(const u of [3,5]){
  let x=dyadic(k,d,u);n++;if(x.normalizedBAtLeastOne)yes++;else no++;
 }
 let diagonals=[11n,13n,37n].map(diagonal);
 let edges=[11n,13n,17n,19n,23n,29n,37n,41n].map(edge);
 return {actualDyadicMixedTests:n,solvable:yes,obstructed:no,diagonals,edges};
}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run,dyadic,diagonal,edge};
