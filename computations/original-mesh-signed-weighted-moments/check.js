"use strict";

function assert(ok, message) {
  if (!ok) throw Error(message);
}
function logSize(x,p) {
  let k=0;
  while (x>1 && x%p===0) { x/=p; k++; }
  assert(x===1,"not a p-power cardinality");
  return k;
}
const plus = x => Math.max(x,0);

// Check the scalar shifted-to-unshifted bridge exactly. All values may be
// read as numerators for a common fixed denominator.
let scalarChecks=0, capTooSmall=0;
for(let lambda=0;lambda<=8;lambda++) for(let gamma=0;gamma<=lambda;gamma++)
for(let D0=0;D0<=18;D0++) for(let D1=0;D1<=18;D1++) {
  const d=gamma+D0-D1;
  if (d<0) { capTooSmall++; continue; }
  const b=2*lambda, a=b-gamma, e=d-gamma, y=plus(e), z=plus(-e);
  assert(y<=D0 && z<=D1 && z<=gamma,"actual deficit signs");
  assert(plus(y-a)===plus(d-b),"same shifted floor");
  assert(y*y<=plus(d-b)**2+2*a*D0,"positive square");
  assert(z*z<=gamma*D1,"negative square");
  assert(e*e<=plus(d-b)**2+2*a*D0+gamma*D1,"combined square");
  scalarChecks++;
}

// Ordinary integer-lattice controls in Z^2, with actual ambient cap
// and projection from the pure first-coordinate line P.
function rank(C) {
  if(C.some(a=>C.some(b=>a[0]*b[1]!==a[1]*b[0])))return 2;
  return Number(C.some(x=>x[0]||x[1]));
}
let projectionChecks=0, gapPreservedChecks=0, nonzeroConfined=0;
for(const p of [2,3]) for(let h=1;h<=3;h++) {
  const q=p**h;
  const mod=x=>(x%q+q)%q;
  function image(C) {
    let S=new Set([0]);
    for(const [x,y] of C) {
      const T=new Set();
      for(const a of S) for(let j=0;j<q;j++)
        T.add(mod(a%q+j*x)+q*mod(Math.floor(a/q)+j*y));
      S=T;
    }
    return S;
  }
  for(const a of [[0,0],[1,1],[p,1],[1,p],[0,p],[p,0]])
  for(const b of [[0,0],[1,0],[0,1],[1,1],[p,0],[0,p]]) {
    const L=[[p**2,0]], A=[...L,a], X=[...A,b];
    const SA=image(A), SX=image(X);
    const pA=new Set([...SA].map(a=>Math.floor(a/q))), pX=new Set([...SX].map(a=>Math.floor(a/q)));
    const sA=[...SA].filter(a=>a<q).length, sX=[...SX].filter(a=>a<q).length;
    const d=logSize(SX.size/SA.size,p), dp=logSize(pX.size/pA.size,p), c=logSize(sX/sA,p);
    const r=rank(X)-rank(A), rp=rank(X.map(a=>[0,a[1]]))-rank(A.map(a=>[0,a[1]]));
    const deltaA=h*rank(A)-logSize(SA.size,p);
    const deltaX=h*rank(X)-logSize(SX.size,p);
    const dpA=h*rank(A.map(a=>[0,a[1]]))-logSize(pA.size,p);
    const dpX=h*rank(X.map(a=>[0,a[1]]))-logSize(pX.size,p);
    const commonDeficit=h-logSize(image(L).size,p);
    assert(r===rp,"generic gap preserved under primitive projection with common source");
    assert(0<=c&&c<=Math.min(d,commonDeficit)&&d===dp+c,"actual confined cap");
    assert(dpA<=deltaA&&dpX<=deltaX,"each actual projected deficit contracts");
    assert(d-h*r===deltaA-deltaX && dp-h*rp===dpA-dpX,"actual signed ambient comparison");
    assert(d-h*r===dp-h*rp+c,"signed correction under projection");
    projectionChecks++;
    if(r>0)gapPreservedChecks++;
    if(c>0)nonzeroConfined++;
  }
}
console.log(JSON.stringify({
  scope:"Synthetic exact arithmetic only; no native weighted first moment, valuations, rank sign, or physical W.",
  scalarChecks, inadmissibleScalarCases:capTooSmall, projectionChecks, gapPreservedChecks, nonzeroConfined
},null,2));
