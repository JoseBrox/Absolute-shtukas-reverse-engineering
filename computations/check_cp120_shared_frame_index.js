"use strict";
const ok = (b, message) => { if (!b) throw new Error(message); };
const binomial = (n,k) => {
  let x=1n; for(let i=1;i<=k;i++) x=x*BigInt(n+1-i)/BigInt(i);
  return x;
};
// L=2, K=3: multiplication by x+y+z on the square-zero monomial basis.
const mats=[];
for(let d=0;d<3;d++){
 const weight=i=>((i&1)>0)+((i&2)>0)+((i&4)>0);
 const src=[0,1,2,3,4,5,6,7].filter(i=>weight(i)===d);
 const dst=[0,1,2,3,4,5,6,7].filter(i=>weight(i)===d+1);
 mats.push(dst.map(y=>src.map(x=>+((x&y)===x))));
}
const a=mats[1], det=a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
 -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
 +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);
ok(Math.abs(det)===2,"middle determinant");
ok(a[0][0]*a[1][1]-a[0][1]*a[1][0]===-1,"unit minor makes exact index two");
ok(mats[0].some(row=>row[0]===1)&&mats[2][0].some(x=>x===1),"outer blocks primitive");
// Three antipodal phase pairs for m=6, distinguished directions (0,3,a), a=0,1,2.
const finiteIndex=Math.abs(det)**3;
const B=binomial(216,108), total=1n<<216n;
ok(18n*B<total,"q=5 all-directions central probability < 1/18");
// p=2, m=6, k=1 gives D=6; thus the rank gap exceeds (1/12-1/18)*b=b/36.
ok(36n*(18n-12n)===12n*18n,"normalized lower bound");
console.log(JSON.stringify({finiteIndex,allDirections:{q:5,m:6,L:2,K:216,p:2,D:6,rankGapStrictlyGreaterThan:"b/36"}}));
