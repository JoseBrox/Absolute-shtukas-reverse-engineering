"use strict";
// Replay in Z[z]/(z²+z+1) and F_3[t]/(t³).
const assert = (ok) => { if (!ok) throw Error("identity failed"); };
const add = ([a,b],[c,d]) => [a+c,b+d];
const mul = ([a,b],[c,d]) => [a*c-b*d,a*d+b*c-b*d];
const neg = ([a,b]) => [-a,-b];
const z = [0,1], pi = [-1,1], one = [1,0], zero = [0,0];
const zi = mul(z,z);
const pmul = (p,q) => {
  const r = Array.from({length:p.length+q.length-1},()=>zero);
  p.forEach((v,i)=>q.forEach((w,j)=>{r[i+j]=add(r[i+j],mul(v,w));}));
  return r;
};
const factored = pmul(pmul([zero,one],[neg(one),one]),[neg(add(one,z)),one]);
const expanded = [zero,neg(zi),neg(mul(pi,zi)),one];
assert(JSON.stringify(factored) === JSON.stringify(expanded));
const qCubed = pmul(pmul([one,pi],[one,pi]),[one,pi]);
qCubed[0] = add(qCubed[0],neg(one));
assert(JSON.stringify(qCubed) === JSON.stringify(expanded.map(c=>mul(c,mul(mul(pi,pi),pi)))));
const mod3 = (x) => ((x%3)+3)%3;
const actions = [0,1,2].map(s=>[0,1,s]); // image of t under t -> t + s t²
assert(new Set(actions.map(String)).size === 3);
for (let s=0;s<3;s++) for (let t=0;t<3;t++) {
  const P = actions[s], Q = actions[t];
  // Modulo t³, each square contributes only t².
  const composition = [0,P[1]*Q[1],mod3(P[1]*Q[2]+P[2]*Q[1]*Q[1])];
  assert(JSON.stringify(composition) === JSON.stringify(actions[mod3(s+t)]));
}
console.log("integral saturation and all nine residual compositions checked");
