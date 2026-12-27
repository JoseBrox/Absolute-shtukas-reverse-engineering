"use strict";

function assert(ok,msg) { if(!ok) throw Error(msg); }
function lg(n,p) {
  let k=0;
  while(n>1 && n%p===0){n/=p;k++}
  assert(n===1,"not a p-power cardinality"); return k;
}
const range = n => Array.from({length:n}, (_,i)=>i);
const mod = (x,q) => (x%q+q)%q;
let lines=0,directSums=0,capChecks=0,hiddenCases=0,nuisanceCases=0;

for(const p of [2,3]) {
  // Synthetic ordinary Y={(a,b):b-alpha*a in p^r Z}, X=p^s Z(1,beta).
  for(let r=1;r<=3;r++) for(let s=0;s<=3;s++)
  for(let alpha=0;alpha<=3;alpha++) for(let beta=0;beta<=3;beta++) {
    const t=p**r, scale=p**s, q=p**Math.max(r,s);
    if(mod(scale*(beta-alpha),t)!==0)continue;
    const points=range(q).map(k=>[k,mod(k*beta,q)]);
    const x=points.filter(([k])=>k%scale===0);
    const inside=points.filter(([a,b])=>mod(b-alpha*a,t)===0);
    const oldImage=new Set(points.map(([a,b])=>mod(b-alpha*a,t)));
    assert(points.length/x.length===oldImage.size*inside.length/x.length,"P -> U with hidden kernel");
    assert(new Set(points.filter(([a])=>a===0).map(([a,b])=>mod(b-alpha*a,t))).size===1,
      "hat X intersect nuisance is zero here");
    const P=lg(points.length/x.length,p), U=lg(oldImage.size,p), hid=lg(inside.length/x.length,p);
    assert(P===U+hid,"exact projected quotient length");
    if(hid)hiddenCases++;
    // Ancestor's projection is all I: forgetting nuisance kills U exactly.
    if(U)nuisanceCases++;
    for(let h=0;h<=4;h++) {
      const ph=p**h;
      const tail=new Set([...oldImage].map(b=>mod(ph*b,t))).size;
      const tailAncestor=new Set(range(t).map(b=>mod(ph*b,t))).size;
      assert(tail<=tailAncestor && U-lg(tail,p)<=h,"visible cap and fixed ancestor tail");
      const absCap=h;
      const j=Math.max(absCap-Number(p===3),0);
      assert((p!==3&&j===h)||(p===3&&j===Math.max(h-1,0)),"paid-depth convention");
      capChecks++;
    }
    lines++;
  }
  // Synthetic ordinary Y=p^a Z e + p^r Z f, X=p^b Z e + p^s Z f.
  for(let a=0;a<=3;a++) for(let r=0;r<=3;r++)
  for(let b=a;b<=3;b++) for(let s=r;s<=3;s++) {
    const qa=p**a,qr=p**r,qb=p**b,qs=p**s;
    const apos=range(qb), zpos=range(qs);
    const S=new Set(apos.flatMap(x=>zpos.map(z=>x%qa+qa*(z%qr))));
    const SZ=new Set(zpos.map(z=>qa*(z%qr)));
    const U=lg(S.size/SZ.size,p);
    const hid=lg(apos.filter(x=>x%qa===0).length,p);
    assert(U+hid===b,"P -> U in a nuisance-bearing direct sum");
    assert(U===lg(new Set(apos.map(x=>x%qa)).size,p),"early projection happens to agree here");
    if(hid)hiddenCases++;
    for(let h=0;h<=4;h++){
      const mul=p**h;
      const capTail=new Set(apos.map(x=>mod(mul*x,qa))).size;
      const ancestorTail=new Set([...S].map(w=>mod(mul*(w%qa),qa)+qa*mod(mul*Math.floor(w/qa),qr))).size;
      assert(capTail<=ancestorTail && U-lg(capTail,p)<=h,"direct cap/tail bound");
      capChecks++;
    }
    directSums++;
  }
}
assert(hiddenCases>0 && nuisanceCases>0,"negative controls");
console.log(JSON.stringify({
  scope:"Synthetic raw integer lattice tests only; no native strictness, hidden-kernel decay or W result.",
  lines,directSums,capChecks,hiddenCases,nuisanceCases
},null,2));
