// AP86: exact finite cyclotomic Kummer membership. Returns true iff j_p(k)>=N.
// Inputs p odd prime, N>=1, k even nonnegative representative of a positive weight.
// Size guard is for this implementation only; the mathematical algorithm has no such cutoff.
function cyclotomic_test(p,N) {
  const P=BigInt(p), n=p**N, e=(p-1)*p**(N-1), R=N*e+e/(p-1)+1, mod=P**BigInt(Math.ceil(R/e));
  if(!Number.isSafeInteger(n)||e>2000)throw Error("test size exceeds implementation guard");
  const res=x=>((x%mod)+mod)%mod;
  const F=Array(e+1).fill(0n);
  for(let i=0;i<p;i++){const m=i*p**(N-1);let c=1n;for(let j=0;j<=m;j++){F[j]+=c;c=c*BigInt(m-j)/BigInt(j+1);}}
  const red=a=>{a=a.map(res);for(let i=a.length-1;i>=e;i--){let c=a[i];if(c)for(let j=0;j<e;j++)a[i-e+j]=res(a[i-e+j]-c*F[j]);}return Array.from({length:e},(_,i)=>a[i]||0n)};
  const one=red([1n]), pi=red([0n,1n]), z=red([1n,1n]);
  const mul=(a,b)=>{const c=Array(2*e-1).fill(0n);for(let i=0;i<e;i++)if(a[i])for(let j=0;j<e;j++)if(b[j])c[i+j]+=a[i]*b[j];return red(c)};
  const pow=(a,k)=>{k=BigInt(k);let b=one;while(k){if(k&1n)b=mul(a,b);k>>=1n;if(k)a=mul(a,a);}return b};
  function grade(a){
    let best=R,coeff=0;
    for(let i=0;i<e;i++){let c=res(a[i]-(i===0?1n:0n));if(!c)continue;let v=0;while(c%P===0n){c/=P;v++;}let d=e*v+i;if(d<best){best=d;coeff=Number((v%2?(P-c%P):c%P)%P)}}
    return [best,coeff]
  }
  let gs=[],q=one;
  for(let i=1;i<R;i++){q=mul(q,pi);let x=q.slice();x[0]=res(x[0]+1n);x=pow(x,n);if(grade(x)[0]<R)gs.push(x)}
  const piv=Array(R).fill(null);
  for(let i=1;i<R;i++){
    let j=gs.findIndex(x=>grade(x)[0]===i);
    if(j<0)continue;
    let g=gs.splice(j,1)[0],c=grade(g)[1];piv[i]=g;
    gs=gs.map(x=>{let [d,a]=grade(x);if(d!==i)return x;let t=0;while((a+t*c)%p)t++;return mul(x,pow(g,t))}).filter(x=>grade(x)[0]<R);
    let gpow=pow(g,p);if(grade(gpow)[0]<R)gs.push(gpow)
  }
  function test(k){
    let U=one, zpow=one;
    for(let a=1;a<n;a++){zpow=mul(zpow,z);if(a%p===0)continue;let u=zpow.slice();u[0]=res(u[0]+1n);let exp=1n,b=BigInt(2*a)%BigInt(n),t=BigInt(k);while(t){if(t&1n)exp=exp*b%BigInt(n);b=b*b%BigInt(n);t>>=1n}U=mul(U,pow(u,exp))}
    U=pow(U,p-1);
    for(let i=1;i<R;i++){let [d,c]=grade(U);if(d!==i)continue;if(!piv[i])return false;let b=grade(piv[i])[1],t=0;while((c+t*b)%p)t++;U=mul(U,pow(piv[i],t))}
    if(grade(U)[0]!==R)throw Error("filtration incomplete");return true
  }
  return {e,R,test}
}
const pairs=[[3,1,[0]],[3,2,[0]],[5,1,[0]],[7,1,[0]],[11,1,[0]],[13,1,[0]],[37,1,[0,4]]];
let results=[],count=0;
for(const [p,N,expected] of pairs){const c=cyclotomic_test(p,N),per=(p-1)*p**(N-1),bad=[];for(let k=0;k<per;k+=2){if(c.test(k))bad.push(k);count++}if(JSON.stringify(bad)!==JSON.stringify(expected))throw Error('unexpected residue set');results.push({p,N,R:c.R,bad})}
console.log(JSON.stringify({count,results}));
