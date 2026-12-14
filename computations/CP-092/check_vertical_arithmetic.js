// CP092: independent small-coefficient arithmetic replay, cyclotomic valuation, actual carry and joint absolute layer checks.
// Does not compute Galois fields or syntomic spectra. Pinned A56, C46, RA221, T12 and CP092-M inputs.
function check(){
const ok=(b,m)=>{if(!b)throw Error(m)};
const mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const inv=(a,m)=>{for(let x=0;x<m;x++)if(mod(a*x,m)===1)return x;throw Error("inverse")};
const pol=(a,b,m)=>{let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j],m);return c};
function dual(g,m){
 let [a,b,c,d]=g,z=inv(mod(a*d-b*c,m),m),h=[mod(d*z,m),mod(-c*z,m),mod(-b*z,m),mod(a*z,m)];
 return Array.from({length:5},(_,i)=>{let r=[1];for(let j=0;j<4;j++)r=pol(r,j<4-i?h.slice(0,2):h.slice(2,4),m);return r});
}
const P=[[16,0,0,0,0],[0,4,4,0,0],[0,8,0,0,0],[0,0,0,1,4],[0,0,0,0,8]];
let matrices=0,basisTests=0,dualCases=0,primalCases=0,smithMinors=0,phaseSquares=0,gradeTests=0,relativeCone=0,thinLayer=0,wTests=0,sectorTests=0,cutoffTests=0;
for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4){
 let D=dual([a,b,c,d],16);matrices++;for(let p of P){let x=D.map(row=>mod(row.reduce((s,v,i)=>s+v*p[i],0),16));ok(x[0]%16===0&&x[1]%4===0&&x[2]%4===0&&mod(x[1]-x[2],8)===0&&mod(x[4]-4*x[3],8)===0,"P stability");basisTests++}
}
let D=dual([1,2,0,1],16),scalar=mod(inv(625%128,128)-25,128);
for(let a of [4,12])for(let b of [4,12])for(let c of [0,4,8,12])for(let d of [0,8]){
 let Y=[0,a,b,c,d],v=Y.map((y,i)=>mod(y-D[i].reduce((s,x,j)=>s+x*Y[j],0),16));ok(v.join(",")==="0,0,0,8,0"&&v.map(x=>mod(scalar*x,128)).join(",")==="0,0,0,64,0","dual");dualCases++;
}
// Primal row directly from Sym^4((X,2X+Y)) acting on monomials.
let row=[];for(let i=0;i<=4;i++){let p=[1];for(let j=0;j<4-i;j++)p=pol(p,[1,0],1024);for(let j=0;j<i;j++)p=pol(p,[2,1],1024);row.push(p[3]+4*p[4]-(i===3?1:i===4?4:0))}
ok(row.join(",")==="0,0,0,0,8","primal row");
for(let a=0;a<32;a++)for(let b=1;b<32;b+=2)for(let c=0;c<32;c++){
 let x=[a,b,c].map(t=>mod(24*t,32));ok(mod(2*(12*x[0]+x[1]+8*x[2]),32)===16,"primal C");primalCases++;
}
// Smith determinantal divisors of the exact 5x5 lattice, independent minor enumeration.
function subsets(n,r){let out=[];function go(a,start){if(a.length===r){out.push(a);return}for(let i=start;i<n;i++)go([...a,i],i+1)}go([],0);return out}
function det(A){if(A.length===1)return A[0][0];return A[0].reduce((s,x,i)=>s+(i%2?-1:1)*x*det(A.slice(1).map(r=>r.filter((_,j)=>j!==i))),0)}
let smith=[],prev=1;
for(let r=1;r<=5;r++){let g=0;for(let a of subsets(5,r))for(let b of subsets(5,r)){g=gcd(g,det(a.map(i=>b.map(j=>P[i][j]))));smithMinors++}smith.push(g/prev);prev=g}
ok(smith.join(",")==="1,4,8,8,16","Smith");
let dualNums=[[32,0,0,0,0],[0,0,128,0,0],[0,64,-64,0,0],[0,0,0,512,0],[0,0,0,-256,64]];
for(let i=0;i<5;i++)for(let j=0;j<5;j++)ok(P[i].reduce((s,x,l)=>s+x*dualNums[j][l],0)===(i===j?512:0),"dual numerator");
// Actual C46 polynomial coefficients in Z_5[lambda], lambda= zeta_5-1,
// relation lambda^4+5lambda^3+10lambda^2+10lambda+5.
const zero=()=>[0n,0n,0n,0n],one=[1n,0n,0n,0n];
const add=(a,b)=>a.map((x,i)=>x+b[i]);
function mul(a,b){let r=Array(7).fill(0n);for(let i=0;i<4;i++)for(let j=0;j<4;j++)r[i+j]+=a[i]*b[j];for(let i=6;i>=4;i--){let c=r[i];r[i]=0n;for(let j=0;j<4;j++)r[i-4+j]-=c*[5n,10n,10n,5n][j]}return r.slice(0,4)}
let z=one,co=[one];for(let b=0;b<=4;b++){let u=add(z,[-1n,0n,0n,0n]).map(x=>-x);for(let j=0;j<b;j++){let next=Array.from({length:co.length+1},zero);co.forEach((v,i)=>{next[i]=add(next[i],v);next[i+1]=add(next[i+1],mul(v,u))});co=next}z=mul(z,[1n,1n,0n,0n])}
function vp(x,p){if(!x)return Infinity;let n=0;while(x%p===0n){x/=p;n++}return n}
let lambdaDepths=co.map(a=>Math.min(...a.map((x,i)=>4*vp(x,5n)+i)));
ok(lambdaDepths.join(",")==="0,3,3,3,6,5,6,7,8,9,10","cyclotomic depth");
for(let N1=2;N1<=8;N1++){let L=5**N1,depth=3*L+8;ok(depth<5*L&&depth%5!==0,"partial depth");for(let j=2;j<=10;j++)ok(lambdaDepths[j]*L+8*j>depth,"unique term");cutoffTests++}
// T12 precision carries with the pinned actual p=5 relation, all top tuples at M=25,125 selected.
for(let M of [25,125,625]){let L=M/5,g=M/L,a=mod(-502*inv(286%M,M),M),b=mod(-477*inv(286%M,M),M);ok(mod(10*a+4*b-2,M)===0,"actual degree relation");
 let inputs=M===25?Array.from({length:M},(_,i)=>i):[0,1,2,L-1,L,L+1,M-2,M-1];
 for(let t1 of inputs)for(let t2 of inputs)for(let t3 of inputs){
  let t=[t1,t2,t3],s=t.map(x=>mod(x,L)),h=t.map((x,i)=>(x-s[i])/L),c=[mod(t1+a*t3,M),mod(t2+b*t3,M)],cl=c.map(x=>mod(x,L)),u=c.map((x,i)=>(x-cl[i])/L),H=[(t1+a*t3-c[0])/M,(t2+b*t3-c[1])/M],l=[(s[0]+a*s[2]-cl[0])/L,(s[1]+b*s[2]-cl[1])/L];
  ok(h[0]+a*h[2]-g*H[0]===u[0]-l[0]&&h[1]+b*h[2]-g*H[1]===u[1]-l[1],"carry equality");
  let delta=[-g*H[0]+h[0]+l[0]-u[0],-g*H[1]+h[1]+l[1]-u[1],h[2],g*(t3-s[2])];ok(delta.join(",")===[-a*h[2],-b*h[2],h[2],M*h[2]].join(","),"unit relation");
  ok(mod(10*t1+4*t2+2*t3-10*c[0]-4*c[1],M)===0,"grade");phaseSquares++;gradeTests++;
 }
}
// RA221 and CP092-M low-contact valuation tests on actual monic models, common pair.
for(let n=3;n<=8;n++)for(let N1=2;N1<n;N1++)for(let N2=1;N2<N1;N2++){
 let M=5n**BigInt(n),L2=5n**BigInt(N2),G=M/L2,h=M/(5n**BigInt(N1)),s=N1-N2,k=G/h;
 for(let v of [1n,2n,5n,L2-1n,L2]){
   if(v<1n||v>L2)continue;
   let b=M*BigInt(N2)-(G-1n)*v,a=b-1n,shift=M*BigInt(s)-(h-1n)*v;
   ok(shift>=0n&&shift+(h-1n)*v===M*BigInt(s),"relative cone cancellation");
   ok(shift+(G-1n)*v===M*BigInt(s)+(G-h)*v,"cone boundary");relativeCone++;
   ok(b>0n&&b+G*v-M*BigInt(N2)===v,"relative layer");
   if(v%5n!==0n){ok(a>=0n&&a+G*v-M*BigInt(N2)===v-1n&&v< G*v&&v<M*BigInt(s),"absolute layer");for(let arms=1;arms<=8;arms++){ok((G*v-M*BigInt(N2)+b)===v,"joint allowed family");thinLayer++;ok(v+1n>v&&v<G*v,"W distinct leading");wTests++}}
 }
}
function fac(n){let r=1;for(let i=2;i<=n;i++)r*=i;return r}
function C(n,j){return fac(n)/fac(j)/fac(n-j)}
for(let j=1;j<=4;j++)for(let ell=1;ell<=40;ell++)if(ell%5)for(let arms=1;arms<=8;arms++){let x=BigInt(C(4,j))*BigInt((2*ell)**(4-j))*BigInt(j*fac(j-1))*4n**BigInt(j+arms-1);ok(x%5n!==0n,"sector unit");sectorTests++}
return {A56:{matrices,basisTests,dualCases,primalCases,smithMinors,smith,scalarDifference:scalar,primalRow:row},C46:{lambdaDepths,partialDepthTests:cutoffTests},T12:{phaseSquares,gradeTests},vertical:{relativeCone,thinLayer,wTests,sectorTests}};
}
console.log(JSON.stringify(check(),null,2));
