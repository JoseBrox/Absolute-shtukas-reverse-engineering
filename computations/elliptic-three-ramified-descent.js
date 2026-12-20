// Exact p=3 varying-target evaluator in Z[w]/(w^4+6w^2-3), then reduction (w).
const assert=(v,m='failed')=>{if(!v)throw Error(m)};
const z=[0n,0n,0n,0n], one=[1n,0n,0n,0n], w=[0n,1n,0n,0n];
function A(a,b){return a.map((v,i)=>v+b[i])}
function I(n){return [BigInt(n),0n,0n,0n]}
function M(a,b){let q=Array(7).fill(0n);for(let i=0;i<4;i++)for(let j=0;j<4;j++)q[i+j]+=a[i]*b[j];for(let i=6;i>=4;i--){q[i-2]-=6n*q[i];q[i-4]+=3n*q[i]}return q.slice(0,4)}
function Pw(a,n){let r=one;for(let i=0;i<n;i++)r=M(r,a);return r}
function S(a,b){return A(a,M(b,I(-1)))}
function eq(a,b){return a.every((v,i)=>v===b[i])}
function pA(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,i)=>A(a[i]||z,b[i]||z))}
function pS(a,b){return pA(a,b.map(k=>M(I(-1),k)))}
function pM(a,b){let r=Array(a.length+b.length-1).fill(z);a.forEach((v,i)=>b.forEach((u,j)=>r[i+j]=A(r[i+j],M(v,u))));return r}
function pP(a,n){let r=[one];for(let i=0;i<n;i++)r=pM(r,a);return r}
const peq=(a,b)=>pS(a,b).every(k=>eq(k,z));
const v=Pw(w,2), d=S(one,M(I(2),v)), ell=A(I(13),M(I(2),v));
assert(eq(M(d,ell),one),'integral unit inverse');
assert(eq(M(Pw(w,4),ell),I(3)),'Eisenstein identity');
const a2=M(M(w,A(one,v)),ell);
const a4=A(S(M(A(I(2),v),ell),M(Pw(w,6),Pw(ell,3))),M(Pw(w,4),Pw(ell,2)));
const a6=S(S(M(Pw(w,5),Pw(ell,4)),M(Pw(w,11),Pw(ell,5))),M(M(I(4),w),Pw(ell,2)));
assert(eq(M(Pw(w,3),a2),M(I(3),A(one,v))),'Vélu a2');
assert(eq(M(Pw(w,6),a4),A(M(I(3),S(Pw(A(one,v),2),I(10))),M(I(9),v))),'Vélu a4');
assert(eq(M(Pw(w,9),a6),A(S(S(Pw(A(one,v),3),M(I(30),A(one,v))),I(70)),M(A(M(I(9),A(one,v)),I(42)),v))),'Vélu a6');
const D=[I(-1),w];
const N=[S(z,a2),M(Pw(w,6),Pw(ell,2)),S(z,A(M(Pw(w,3),ell),w)),one];
const Ndw=[M(Pw(w,5),Pw(ell,2)),M(I(-2),A(M(v,ell),one)),M(Pw(w,3),ell)];
assert(peq(Ndw.map(k=>M(k,w)),N.slice(1).map((k,i)=>M(k,I(i+1)))),'divided derivative');
const H=pS(pM(Ndw,D),N.map(k=>M(I(2),k)));
const f=[z,I(-1),z,one];
const RHS=pA(pA(pP(N,3),pM([a2],pM(pP(N,2),pP(D,2)))),pA(pM([a4],pM(N,pP(D,4))),pM([a6],pP(D,6))));
assert(peq(pM(f,pP(H,2)),RHS),'exact target relation');
const mod3=x=>(x[0]%3n+3n)%3n;
assert([a2,a4,a6].map(mod3).join(',')==='0,2,0','literal target special');
assert(N.map(mod3).join(',')==='0,0,0,1','X reduces x^3');
assert(H.map(mod3).join(',')==='0,2,0,1','Y reduces y(x^3-x)=y^3');

const b2=M(I(4),a2),b4=M(I(2),a4),b6=M(I(4),a6),b8=S(M(I(4),M(a2,a6)),Pw(a4,2));
const c4=S(Pw(b2,2),M(I(24),b4));
const dis=A(S(S(M(I(-1),M(Pw(b2,2),b8)),M(I(8),Pw(b4,3))),M(I(27),Pw(b6,2))),M(I(9),M(M(b2,b4),b6)));
const cub=Pw(c4,3);
assert([dis,cub].every(q=>q[1]===0n&&q[3]===0n),'j quadratic');
const DA=dis[0],DB=dis[2];
const denominator=DA*(DA-6n*DB)-3n*DB*DB;
const ja=M(cub,[DA-6n*DB,0n,-DB,0n]);

const j=[143266752n,0n,22165248n,0n];
assert(eq(cub,M(j,dis)),'exact actual target j');
assert(22165248n%3n===0n&&22165248n%9n!==0n,'first j depth uses v₃=1');
const vals=[0,1,-1];
const modn3=n=>(n%3+3)%3;
// Over F3[e]/e², q's even affine coordinate is x³+e(2x⁴−x²−1).
const xq=x=>[modn3(x**3),modn3(2*x**4-x*x-1)];
const A2=(a,b)=>a.map((v,i)=>modn3(v+b[i]));
const M2=(a,b)=>[modn3(a[0]*b[0]),modn3(a[0]*b[1]+a[1]*b[0])];
const powers=(a,n)=>{let r=[1,0];for(let i=0;i<n;i++)r=M2(r,a);return r};
const f0=X=>A2([1,0],M2([0,1],X));
const f1=X=>A2(X,[0,1]);
const f2=X=>A2(powers(X,2),M2([0,1],X));
for(const a of vals){
 const X=xq(a); assert(f1(X).join(',')===M2([modn3(a),0],f0(X)).join(','),'match first even jet');
 assert(f2(X).join(',')===M2([modn3(a*a),0],f0(X)).join(','),'match second even jet');
}
const W=(q)=>q[1]===0n&&q[3]===0n;
assert(!W(a2)&&W(a4)&&!W(a6),'coefficient parity supports signed pointed isomorphism');
assert(a2[0]%3n===0n&&a2[1]%3n===1n,'nonzero first deformation coefficient');
console.log(JSON.stringify({j:j.map(String),a2modw2:'w',betaCost:'depth two, exact four frame',qModuloW2:vals.map(xq)}));
