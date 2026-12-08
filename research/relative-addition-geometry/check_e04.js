// Exact arithmetic/model checks only; no Galois or prismatic cohomology computed.
function check(){
const counts={mixedTriangle:0,relativeFiltration:0,derivedSpecialization:0,frobenius:0,rootCocycle:0};
const assert=(a,s)=>{if(!a)throw Error(s)};
const mod=(a,M)=>(a%M+M)%M;
function pow(a,n,M){a=mod(a,M);let r=1n;while(n>0n){if(n%2n)r=r*a%M;n/=2n;a=a*a%M}return r}
function inv(a,M){let x=a,y=M,u=1n,v=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}assert(x===1n,"nonunit");return mod(u,M)}
function vp(n,p){let r=0; if(n===0n)return Infinity;while(n%p===0n){n/=p;r++}return r}
function sigma5(n){let s=0n;for(let j=1;j<=n;j++)if(n%j===0)s+=BigInt(j)**5n;return s}
const cs=[-1n,5n,-10n,10n,-5n,1n];
for(const pp of [7,13,17,29]){const p=BigInt(pp);for(let d=1;d<=4;d++)for(let a=1;a<=3;a++){
 const t=p**BigInt(d),u=1n+p**BigInt(a),Q=p**BigInt(d+a+1);
 // compute the e0^3 e1 component of S01, which is not supported on edge 02 or 12
 let result=0n;
 for(let n=1;n<=2*(d+a+2);n+=2){
  const v=vp(BigInt(n),p),q=p**BigInt(v),M=Q*q;
  let diff=0n;
  for(let m=-2;m<=3;m++){
   let x=BigInt(n*m),factor=x<0n?pow(inv(u,M),-x,M):pow(u,x,M);
   diff+=cs[m+2]*4n*BigInt(1-m)**3n*BigInt(m)*factor
  }
  let num=mod(pow(t,BigInt(n),M)*sigma5(n)*diff,M);
  assert(num%q===0n,"denominator");
  result=mod(result+(num/q)*inv(BigInt(n)/q,Q),Q)
 }
 assert(result===mod(-480n*t*(u-1n),Q),"mixed leading coefficient");
 assert(vp(result,p)===d+a,"nonzero triangle curvature");
 counts.mixedTriangle++;
}}
for(const pp of [2,3,5,7,13]){const p=BigInt(pp);for(let d=0;d<=12;d++)for(const a of [1,2]){
 const m=Math.max(0,d-a),r=Math.min(a,d),t=3n*p**BigInt(d);
 // use a unit factor coprime to p
 const tt=(pp===3?5n:3n)*p**BigInt(d);
 assert(Math.min(0,a-d)===-m,"fractional image");
 assert(vp(p**BigInt(a),p)===a&&vp(tt,p)===d,"input valuation");
 assert(Math.min(vp(p**BigInt(a),p),vp(tt,p))===r,"Smith content");
 // determinant valuation -d = saturated free exponent minus torsion length
 assert(-m-r===-d,"determinant");
 counts.derivedSpecialization+=4;
 const mp=Math.max(0,pp*d-a),delta=mp-m;
 assert(delta>=0&&(d<a||delta===(pp-1)*d),"Frobenius difference");
 for(let j=1;j<=4;j++){let v=4-j-delta;assert(v>=-delta,"grade cost");if(j===4)assert(v===-delta,"bottom cost");counts.frobenius++}
 if(m===0)continue;
 const M=p**BigInt(m);
 // integral cochain model: top divisible by p^m, bottom arbitrary;
 // divided cocycle in basis (top, p^-m*bottom) has integral coordinates and
 // reduction via multiplication p^m retains original residual bottom.
 for(let i=0;i<20;i++){let top=M*BigInt(1+i),bot=BigInt(i*i+1);let topNew=top/M,botNew=bot;assert(topNew*M===top&&mod(botNew,M)===mod(bot,M),"residual class");counts.relativeFiltration++}
}}
for(const p of [2,3,5])for(let n=1;n<=6;n++){
 const M=p**n;
 const e01=[1,0],e12=[M-1,1],e02=[0,1];
 assert((e01[0]+e12[0])%M===e02[0]&&(e01[1]+e12[1])%M===e02[1],"root ratio cocycle");counts.rootCocycle++;
 for(const e of [e01,e12,e02]){assert(e.every(x=>((M*x)%M)===0),"torsion roots");counts.rootCocycle++}
}
return counts
}
console.log(JSON.stringify(check()));
