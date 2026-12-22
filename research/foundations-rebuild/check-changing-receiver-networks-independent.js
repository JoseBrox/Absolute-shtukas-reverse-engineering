// Independent bounded audit of artuskg PR #75, not a reconstruction of the native carrier.
"use strict";

function run() {
  const mod = (x, q) => ((x % q) + q) % q;
  const require = (condition, name) => {
    if (!condition) throw Error(name);
  };
  const moduli = [2,3,4,5,7,8,9,11,14,16,25,27,32,49,81,98];
  let cells=0, addClasses=0, scaledPairs=0, pathChecks=0, signsChecks=0;
  for (const q of moduli) {
    const residues = Array.from({length:q}, (_,i) => i);
    const B = (u,v,h) => mod(14*(9*u+7*v-16*h),q)===0;

    // Compare the weighted equation to equality of the two literal reads.
    for (const u of residues) for (const v of residues) for (const h of residues) {
      require(B(u,v,h) === (mod(126*(u-h),q)===mod(-98*(v-h),q)), "cell");
      cells++;
    }

    // Enumerate all actual projected addition outcomes of the three B cells.
    const P = residues.map(x => residues.filter(t => B(t,0,x)));
    const Q = residues.map(y => residues.filter(t => B(0,t,y)));
    for (const x of residues) for (const y of residues) {
      const out = new Set();
      for (const a of P[x]) for (const b of Q[y])
        for (const z of residues) if (B(a,b,z)) out.add(z);
      for (const z of out)
        require(mod(224*(z-x-y),q)===0, "addition error");
      addClasses += out.size;

      const X=mod(63*x,q), Y=mod(63*y,q), Z=mod(63*(x+y),q);
      const U=mod(112*x,q), V=mod(144*y,q);
      require(B(U,0,X) && B(0,V,Y) && B(U,V,Z), "scaled addition witness");
      require(B(X,mod(-81*x,q),0), "scaled measurement witness");
      scaledPairs++;
    }

    // Compose the actual one-step relation as finite sets, not by normal form.
    const step = residues.map(() => new Set());
    for (const t of residues) step[mod(-98*t,q)].add(mod(126*t,q));
    let current=step.map(a=>new Set(a)), un=-7, vn=9;
    for (let n=1; n<=6; n++) {
      const expected=residues.map(()=>new Set());
      for (const t of residues) expected[mod(14*un*t,q)].add(mod(14*vn*t,q));
      for (const x of residues) {
        require(current[x].size===expected[x].size
                  && [...current[x]].every(y=>expected[x].has(y)), "path projection");
        pathChecks++;
      }
      const terminal=new Set(current.flatMap(a=>[...a]));
      const ivec=new Set(residues.map(t=>mod(vn*t,q)));
      for (const x of residues) for (const y of residues) {
        const observed=terminal.has(mod(14*(y-x),q)) && current[mod(y+x,q)].has(0);
        const predicted=ivec.has(mod(y-x,q)) && mod(vn*(y+x),q)===0;
        require(observed===predicted, "two-sign observation");
        signsChecks++;
      }
      current=current.map(a=>new Set([...a].flatMap(y=>[...step[y]])));
      un=mod(-7*un,q); vn=mod(9*vn,q);
    }
  }
  return {cells,addClasses,scaledPairs,pathChecks,signsChecks};
}

console.log(JSON.stringify(run()));
