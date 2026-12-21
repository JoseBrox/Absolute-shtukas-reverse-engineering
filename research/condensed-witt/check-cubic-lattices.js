"use strict";
// Coordinates of pi*tau, up to a common unit, in P/pi P.
const v = [1,2,1], w = [1,1,1], e1 = [0,1,0];
const mod = x => ((x%3)+3)%3;
const span = vectors => {
  let result = new Set(["0,0,0"]);
  for (const w of vectors) {
    const next = new Set();
    for (const item of result) for (let c=0;c<3;c++)
      next.add(item.split(",").map((x,i)=>mod(Number(x)+c*w[i])).join(","));
    result = next;
  }
  return result;
};
const exact = (a,b) => a.size===b.size && [...a].every(x=>b.has(x));
const A=span([v]), B=span([w]), H=span([v,w]);
if (!exact(new Set([...A].filter(x=>B.has(x))),span([])) ||
    H.size!==9 || !exact(H,span([v,e1])) ||
    span(v.map((x,i)=>v.map((_,j)=>i===j?x:0))).size!==27)
  throw Error("residue lattice comparison failed");
console.log("checked two distinct residue lines, common plane, and full projected span");
