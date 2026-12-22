"use strict";
for (let m=2; m<=6; m++) {
  const n=2**m, gray=Array.from({length:n},(_,i)=>i^(i>>1));
  const A=gray.map(()=>Array(n).fill(0n));
  for (let j=0; j<n; j++) {
    const u=gray[j], v=gray[(j+1)%n], bit=u^v;
    if (!bit || (bit&(bit-1))) throw Error("not an original edge");
    for (let i=0; i<n; i++) if (gray[i]===u || gray[i]===v)
      for (let f=0; f<2; f++)
        A[i][j]+=((gray[i]&bit)===(u&bit)) ? 1n-BigInt(f) : -1n;
  }
  for (let i=0;i<n;i++) for (let j=i+1;j<n;j++)
    if (A[i][i]*A[j][j]-A[i][j]*A[j][i]!==1n) throw Error("pair minor");
  let prev=1n;
  for (let i=0;i<n-1;i++) {
    const pivot=A[i][i];
    for (let j=i+1;j<n;j++) {
      for (let k=i+1;k<n;k++) {
        const a=pivot*A[j][k]-A[j][i]*A[i][k];
        if (a%prev!==0n) throw Error("fraction-free division");
        A[j][k]=a/prev;
      }
      A[j][i]=0n;
    }
    prev=pivot;
  }
  if (A[n-1][n-1]!==1n-(1n<<BigInt(n))) throw Error("cycle determinant");
  console.log("m="+m+", original rows="+n+", determinant="+A[n-1][n-1].toString());
}
