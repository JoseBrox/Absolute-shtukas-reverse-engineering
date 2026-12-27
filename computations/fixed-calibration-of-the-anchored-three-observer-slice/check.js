// Exact synthetic controls for the fixed, orthogonal-earlier CH calibration.
// This check supplies no native realization or measured physical norm.
const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a};
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a);
const z=q(0),u=q(1),le=(a,b)=>sub(a,b)[0]<=0n,eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
const det2=(a,b,c,d)=>sub(mul(a,d),mul(b,c));
const det3=A=>add(sub(mul(A[0][0],det2(A[1][1],A[1][2],A[2][1],A[2][2])),
                      mul(A[0][1],det2(A[1][0],A[1][2],A[2][0],A[2][2]))),
                  mul(A[0][2],det2(A[1][0],A[1][1],A[2][0],A[2][1])));
function isPSD(A){for(let i=0;i<3;i++){if(!le(z,A[i][i]))return false;
 for(let j=i+1;j<3;j++)if(!le(z,det2(A[i][i],A[i][j],A[j][i],A[j][j])))return false;}
 return le(z,det3(A));}
function scaledGram(M,x,B){return M.map((row,i)=>row.map((g,j)=>sub(mul(x,g),B[i][j])))}
let systems=0,certificateRows=0,shrinks=0;
for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++)for(let c=-4;c<=4;c++)for(let k=1;k<=4;k++){
  if(a%3===0||b%3===0||k%3===0)continue; // retained nonzero first-3 marks, unchanged by norm
  const L=q(a*a+b*b+c*c), K=q(k*k), m=12*(Math.abs(a)+Math.abs(b)+Math.abs(c))+1;
  let previous;
  for(let f of [1,4,7]){
    const eta=q(3,f*m), p=sq(mul(q(k),eta));
    assert(le(mul(sq(eta),L),q(1,16)),'stipulated attenuation');
    const X=mul(p,q(a*a)), Y=mul(p,q(b*b));
    const Z=add(K,mul(p,L)), A=add(X,Y), lam=div(A,Z);
    assert(!le(lam,z)&&le(lam,q(1,17)),'slice attenuation');
    const G=[[X,z,X],[z,Y,Y],[X,Y,Z]], Pnew=[[X,z,X],[z,Y,Y],[X,Y,A]],
       Pold=[[X,z,X],[z,z,z],[X,z,X]], Rho=[[X,z,z],[z,Y,z],[z,z,z]];
    assert(!le(det3(G),z),'physical Gram positive');
    const tau=div(u,sub(u,lam)), opt=div(u,sub(u,div(lam,q(4)))), ratio=div(tau,opt);
    for(const [x,M] of [[u,Pnew],[u,Pold],[tau,Rho]]){let C=scaledGram(G,x,M);assert(isPSD(C)&&eq(det3(C),z),'exact squared norm certificate');certificateRows++;}
    assert(!le(ratio,u)&&le(ratio,q(67,64)),'actual versus trial-extension ratio');
    if(previous){assert(!le(previous,lam),'shrinking while fixing arithmetic');shrinks++;}
    previous=lam;systems++;
  }
}
assert(systems===5184&&certificateRows===15552&&shrinks===3456,'test population drift');
console.log(JSON.stringify({systems,certificateRows,shrinks,scope:'synthetic; no evaluated native Gram or unrestricted conclusion'},null,2));
