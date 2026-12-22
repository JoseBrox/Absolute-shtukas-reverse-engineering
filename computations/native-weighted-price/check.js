console.log((() => {
const assert = (ok, msg) => { if (!ok) throw Error(msg); };
const ids = n => Array.from({length: n}, (_, i) => i);
const bit = (x, j) => (x >> j) & 1;
const wt = x => x ? (x & 1) + wt(x >> 1) : 0;
const abs = x => x < 0n ? -x : x;
const gcd = (a,b) => b ? gcd(b,a%b) : abs(a);
// Rows of each actual basis inverse, in coordinates e1,e2,Q (Q=q*e3).
const inverse = [[[1,-1,0],[0,1,0],[0,0,1]],
                 [[-1,1,0],[1,0,0],[0,0,1]]];
let rankChecks=0, idealChecks=0;
for (const n of [1,2,3]) {
  const B=2**n, D=3**n, S=ids(n), W=ids(B), C=ids(D);
  const c=C.map(i=>S.map(j=>Math.floor(i/3**j)%3));
  const tests=[];
  for (const g of W) {
    for (const i of C) {
      const row=C.map(k=>BigInt(S.reduce((v,j)=>v*inverse[bit(g,j)][c[i][j]][c[k][j]],1)));
      const names=W.filter(w=>S.every(j=>c[i][j]===2 || +(c[i][j]===0)===bit(w,j)));
      tests.push({row, mask: names.reduce((m,w)=>m|(1<<w),0)});
      for (let h=1;h<=n;h++) {
        const exps=W.filter(J=>wt(J)===h && S.every(j=>!bit(J,j)||c[i][j]===2||c[i][j]===bit(g,j)))
          .map(J=>S.filter(j=>bit(J,j)&&c[i][j]===2).length);
        const u=S.filter(j=>c[i][j]===bit(g,j)).length, v=S.filter(j=>c[i][j]===2).length;
        assert(Math.min(...exps)===(u+v<h?Infinity:Math.max(h-u,0)),"coordinate ideal");
        idealChecks++;
      }
    }
  }
  for(const T of ids(1<<B)) {
    const piv=Array(D).fill(null), labels=W.filter(w=>bit(T,w));
    for (const {row,mask} of tests) if (!(T&mask)) {
      let x=row.slice();
      for (const j of C) if (x[j]) {
        if (!piv[j]) { piv[j]=x; break; }
        const u=x[j],v=piv[j][j];
        x=x.map((a,k)=>a*v-piv[j][k]*u);
        const d=x.reduce(gcd,0n);
        if(d>1n)x=x.map(a=>a/d);
      }
    }
    const observed=D-piv.filter(Boolean).length;
    const predicted=W.reduce((r,K)=>{
      const projected=new Set(labels.map(w=>w&K));
      return r+W.filter(A=>(A&K)===A && W.every(H=>(H&A)!==H||projected.has(H))).length;
    },0);
    const price=labels.reduce((r,w)=>r+2**(n-wt(w)),0);
    assert(observed===predicted&&observed>=price,"literal annihilators vs profile");
    rankChecks++;
  }
}
return {rankChecks,idealChecks};
})());
