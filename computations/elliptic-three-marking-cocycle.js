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

const f3=[I(-1),z,I(-6),z,I(3)];
const nu=S(z,M(A(I(4),v),ell)); // u=3/(w w')=-(4+w²)c
const fQ=pM(D,pS(N.map(k=>M(M(Pw(w,3),ell),k)),pP(D,2).map(k=>M(nu,k))));
assert(peq(fQ,f3),'actual normalized q/v frame identity');
function evalHomPoly(a,X,Z) {return a.reduce((r,c,k)=>A(r,M(c,M(Pw(X,k),Pw(Z,a.length-1-k)))),z)}
// At source x=-1/w multiply numerator by w³ and denominator by w².
const xminuswn=evalHomPoly(N,I(-1),w);
const wrec=S(z,Pw(w,3)); // w'=-w³/(4+w²).
assert(eq(xminuswn,M(I(-4),A(I(4),v))),'v reciprocal in actual q target');
// Tangent planes in the original even projective coordinates at x=0, infinity, 1.
const projective=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++){
 const tangent=[c===0,a===0,(a+b+c)%3===0];
 if(tangent.every(Boolean)) projective.push([a,b,c]);
}
assert(JSON.stringify(projective)==='[[0,0,0]]','three independent conic jets');
console.log(JSON.stringify({algebra:'exact first frame cocycle',vReciprocal:'exact',tangentIntersection:projective}));
