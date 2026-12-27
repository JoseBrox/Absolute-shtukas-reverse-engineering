// Exact rank replay for AP-007.29r, section 4. No dependencies.
const pairs = Array.from({length:5}, (_,i) =>
  Array.from({length:5-i-1}, (_,k) => [i,i+k+1])).flat();
const abs = a => a < 0n ? -a : a;
function gcd(a,b) { a=abs(a); b=abs(b); while(b) [a,b]=[b,a%b]; return a; }
function rank(X) {
  const B=X.map(r=>r.map(BigInt));
  let j=0;
  for(let i=0;i<B[0].length && j<B.length;i++) {
    const k=B.findIndex((r,k)=>k>=j && r[i]!==0n);
    if(k<0) continue;
    [B[j],B[k]]=[B[k],B[j]];
    for(let k=j+1;k<B.length;k++) {
      if(!B[k][i]) continue;
      const a=B[j][i], b=B[k][i];
      B[k]=B[k].map((x,l)=>a*x-b*B[j][l]);
      const d=B[k].reduce(gcd,0n);
      if(d>1n) B[k]=B[k].map(x=>x/d);
    }
    j++;
  }
  return j;
}
function block(s) {
  return pairs.map(X=>pairs.map(Y=>{
    const xy=X.filter(j=>Y.includes(j));
    return xy.length===1 ? s[xy[0]] : 0;
  }));
}
const histogram={}, mark={};
let total=0;
for(let mask=0;mask<32;mask++) {
  const s=Array.from({length:5},(_,i)=>((mask>>i)&1)?1:-1);
  const p=s.filter(x=>x===1).length;
  const r=rank(block(s));
  const expected=(p===0||p===5)?10:10-(p-1)*(4-p);
  if(r!==expected) throw Error(`sign pattern ${mask}`);
  histogram[r]=(histogram[r]??0)+1;
  mark[p]=r; total+=r;
}
const old=rank(block([1,1,1,1,1]));
if(old!==10||total!==280) throw Error("rank check");
console.log(JSON.stringify({old,blockRankByPlusCount:mark,histogram,total,normalizedRankRatio:"7/8"}));
