"use strict";
function v(p,x){let k=0;while(x%p===0n){x/=p;k++;}return k;}
function mul(A,B){return A.map((r,i)=>r.map((_,j)=>A[i][0]*B[0][j]+A[i][1]*B[1][j]));}
function tr(A){return A[0][0]+A[1][1];}
function det(A){return A[0][0]*A[1][1]-A[0][1]*A[1][0];}
let count=0;
for(const p of [2n,3n,5n,7n])for(let q=-75n;q<=75n;q++)if(q!==1n&&q%p!==0n){
 const a=v(p,q-1n);
 for(let j=0;j<=a;j++){
  const h=p**BigInt(j),Y=[[0n,0n],[1n,h]],X=[[1n,0n],[(q-1n)/h,q]],XX=mul(X,X);
  if(det([[2n,tr(Y)],[tr(Y),tr(mul(Y,Y))]])!==h*h)throw Error("discriminant");
  if((X[1][0]%p!==0n)!==(j===a))throw Error("cyclicity");
  for(const t of [-2n,0n,1n,3n]){
   const H=z=>1n+2n*z-3n*z*z;
   const M=X.map((r,i)=>r.map((x,k)=>BigInt(i===k)+2n*t*x-3n*t*t*XX[i][k]));
   if(det(M)!==H(t)*H(q*t)||tr(X)!==q+1n)throw Error("mark");
  }count++;
 }
}
console.log(count+" integral marked orders checked");
