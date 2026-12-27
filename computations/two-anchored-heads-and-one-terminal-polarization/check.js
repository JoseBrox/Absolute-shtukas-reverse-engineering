// Exact synthetic tests for the CH invariant-slice minimax formulas.
// No dependencies; does not create, supply, or measure a native physical Gram.
const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a};
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>q(-a[0],a[1]), sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>q(a[0]*b[1],a[1]*b[0]), sq=a=>mul(a,a);
const z=q(0), u=q(1), two=q(2), le=(a,b)=>sub(a,b)[0]<=0n, eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
const dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),z);
const det2=(a,b,c,d)=>sub(mul(a,d),mul(b,c));
const det3=A=>add(sub(mul(A[0][0],det2(A[1][1],A[1][2],A[2][1],A[2][2])),
                      mul(A[0][1],det2(A[1][0],A[1][2],A[2][0],A[2][2]))),
                  mul(A[0][2],det2(A[1][0],A[1][1],A[2][0],A[2][1])));
function isPSD(A){
  for(let i=0;i<3;i++){
    if(!le(z,A[i][i]))return false;
    for(let j=i+1;j<3;j++)if(!le(z,det2(A[i][i],A[i][j],A[j][i],A[j][j])))return false;
  }
  return le(z,det3(A));
}
const multiplier=(A,G,x)=>G.map((row,i)=>row.map((g,j)=>sub(mul(x,g),dot(A[i],A[j]))));
// Matrices supplied by columns in the basis (orthonormal W plane, z);
// all outputs lie in W, and G is the actual trial full Gram on that basis.
function matrices(a,b,c,ux,uy){
  const g=[[u,z,ux],[z,u,uy],[ux,uy,u]];
  const hn=[[u,z],[z,u],[add(a,b),c]], rho=[[u,z],[z,u],[z,z]], ho=[[u,z],[neg(div(b,c)),z],[a,z]];
  return {g,hn,rho,ho};
}
const expected={low_free:301,low_strict:1160,high_free:1974,high_strict:885};
let counts={low_free:0,low_strict:0,high_free:0,high_strict:0};
let trials=0, matricesChecked=0, boundary=0, gridChecked=0;
for(let d=1;d<=6;d++)for(let ai=1;ai<=8;ai++)for(let bi=-7;bi<=7;bi++)for(let ci=1;ci<=6;ci++){
  const a=q(ai,d), b=q(bi,d), c=q(ci,d), wx=add(a,b), wy=c;
  const L=add(sq(wx),sq(wy)), K=add(sq(b),sq(c)), p2=div(K,sq(c)), low=le(L,two);
  const x=low?q(1,2):div(u,L), ux=mul(x,wx),uy=mul(x,wy),v=sub(u,add(sq(ux),sq(uy)));
  const f=add(u,div(add(sq(sub(wx,ux)),sq(sub(wy,uy))),v)), g=div(u,v);
  const h=add(p2,div(sq(sub(a,sub(ux,mul(div(b,c),uy)))),v));
  const pair=low?div(u,sub(u,div(L,q(4)))):L;
  assert(eq(f,pair)&&le(g,pair),'pair value');
  const short=low?le(mul(q(4),sq(b)),sq(add(K,mul(a,b)))):le(p2,add(sub(L,sq(a)),div(sq(a),L)));
  const M=matrices(a,b,c,ux,uy);
  for(const [A,vv] of [[M.hn,f],[M.rho,g],[M.ho,h]]){
    const C=multiplier(A,M.g,vv);
    assert(isPSD(C)&&eq(det3(C),z),'operator squared norm fails PSD and singularity certificate');
    matricesChecked++;
  }
  assert(short===le(h,pair)&&short===isPSD(multiplier(M.ho,M.g,pair)),'third-projector threshold');
  counts[(low?'low':'high')+'_'+(short?'free':'strict')]++;
  if(eq(L,two))boundary++;
  // Sample generic (not generally collinear) trial cross blocks for bounded inputs.
  if(d<=2&&ai<=3&&bi>=-2&&bi<=2&&ci<=3){
    for(let ix=-4;ix<=4;ix++)for(let iy=-4;iy<=4;iy++){
      const ux0=q(ix,5),uy0=q(iy,5),tt=sub(u,add(sq(ux0),sq(uy0)));
      if(le(tt,z))continue;
      const F=add(u,div(add(sq(sub(wx,ux0)),sq(sub(wy,uy0))),tt)), G=div(u,tt);
      assert(le(pair,F)||le(pair,G),'grid cross block below pair value');
      if(eq(F,pair)&&le(G,pair)||eq(G,pair)&&le(F,pair))assert(eq(ux0,ux)&&eq(uy0,uy),'grid equality not unique');
      gridChecked++;
    }
  }
  trials++;
}
for(const key of Object.keys(expected))assert(counts[key]===expected[key],'population drift');
function oldMinusPair(a,b,c){
  const L=add(sq(add(a,b)),sq(c)),p2=add(u,sq(div(b,c))),low=le(L,two),
    x=low?q(1,2):div(u,L), t=sub(u,mul(sq(x),L)), pair=low?div(u,sub(u,div(L,q(4)))):L;
  const h=add(p2,div(sq(mul(sub(u,x),a)),t));
  assert(le(p2,pair),'old bar alone should pass');
  return sub(h,pair);
}
assert(eq(oldMinusPair(q(1,2),q(1,8),q(3,8)),q(10,333)),'low strict example');
assert(eq(oldMinusPair(q(1,4),q(7,8),q(7,8)),q(1,2080)),'high strict example');
console.log(JSON.stringify({trials,matricesChecked,boundary,gridChecked,...counts,scope:'synthetic exact rational tests; no native Gram or whole-carrier conclusion'},null,2));
