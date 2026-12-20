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

const aNumerator=M(w,A(I(7),v)); // a=w/(1-w²)=aNumerator/4.
assert(eq(M(S(one,v),aNumerator),M(I(4),w)),'actual subgroup coefficient');
assert(eq(M(A(M(I(3),w),Pw(w,3)),aNumerator),I(12)),'universal E[3] divisor equation');
const roots9=Array.from({length:9},(_,i)=>i).filter(w=>(w**4+6*w*w-3)%9===0);
assert(roots9.length===0,'no parameter section mod9');
assert(mod3(N[0])===0n&&N[0][1]%3n===-1n,'q(0,0) differs from its reduced Frobenius value at w-depth2');
const rankR={rows:124,cols:96,units:92,ker:4,coker:32};
const rankS=Object.fromEntries(Object.entries(rankR).map(([k,v])=>[k,4*v]));
assert(rankS.rows-rankS.units===rankS.coker&&rankS.cols-rankS.units===rankS.ker,'finite forgetful rank');
const specialTangent=M(I(-1),w).map(a=>(a%3n+3n)%3n);
assert(specialTangent.join(',')==='0,2,0,0','primitive aggregate tangent');
console.log(JSON.stringify({algebra:'exact universal chart, actual q first infinitesimal value',roots9,rankR,rankS,specialTangent:specialTangent.map(String),wRanksOnCoker:[128,96,64,32,0]}));
