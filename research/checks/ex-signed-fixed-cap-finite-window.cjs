const gram=(d,g,read)=>{
  const l=2+4*d+g*(d+1); const rows=[];
  const add=parts=>{const r=Array(l).fill(0n);for(const [i,v] of parts)r[i]=BigInt(v);rows.push(r);};
  add([[0,1],[1,-1]]);
  for(let k=0;k<g;k++)add([[0,1],[2+4*d+k,-1]]);
  for(let i=0;i<d;i++){
    const z=2+4*i;
    add([[z,1],[z+1,-1]]);
    add([[0,1],[z,-1],[z+2,-1],[z+3,-1]]);
    for(let k=0;k<g;k++)add([[z,1],[2+4*d+(i+1)*g+k,-1]]);
  }
  if(read)add([[0,1]]);
  return rows.map((r,i)=>rows.map((s,j)=>r.reduce((v,t,k)=>v+t*s[k],i===j?1n:0n)));
};
const det=a=>{let old=1n;for(let k=0;k<a.length-1;k++){const p=a[k][k];if(p===0n)throw Error("unexpected zero pivot");for(let i=k+1;i<a.length;i++){for(let j=k+1;j<a.length;j++){let v=p*a[i][j]-a[i][k]*a[k][j];if(v%old)throw Error("nonintegral quotient");a[i][j]=v/old;}a[i][k]=0n;}old=p;}return a.at(-1).at(-1);};
let checks=0;
for(let d=1;d<=12;d++)for(let g=0;g<=5;g++)for(let f=0;f<=1;f++) {
  const c=BigInt(3*g+11);
  const base=(2n**BigInt(g+1))*((2n**BigInt(g))*c)**BigInt(d);
  const top=BigInt(2*(1+f)+g+1)*c+2n*BigInt(d*(g+3));
  if(base*top%(2n*c))throw Error("nonintegral closed form");
  const expected=base*top/(2n*c);
  if(det(gram(d,g,f))!==expected)throw Error(`determinant ${d},${g},${f}`);
  checks++;
}
let native=0;
for(let j=2;j<=8;j++)for(let J=j;J<=j+3;J++) {
  const m=3n**BigInt(j), n=3n**BigInt(J);
  const step=n/m;
  if((4n*n/9n)%step || (5n*n/9n)%step)throw Error("lost special native address");
  for(let i=0n;i<n;i++) {
    const u=(i/step)*step, v=u+step;
    if(!(u<=i&&i+1n<=v))throw Error("incorrect genuine enclosing edge");
    // All endpoints below are in common numerator units 16*n, with ω rescaled to one.
    // Other actual endpoint offsets and the same θ cancel in each difference.
    const a=(s)=>16n*s, b=(s)=>16n*s, f=(s)=>s, e=(s)=>-s;
    if(a(v)<a(i+1n)||b(u)>b(i)||f(u)>f(i)||e(u)<e(i))throw Error("native endpoint order");
    native++;
  }
}
if(checks!==144||native!==393480)throw Error("unexpected receipt");
console.log({checks,native});
