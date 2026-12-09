"use strict";
// CP-057 finite checks: congruence transfer, compensation, tame translation and order models.
// This does not compute global Selmer groups, actual period rings or general local cohomology.
function run(){
  const A=(b)=>{if(!b)throw Error("assertion failed")};
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
  const vp=(x,p)=>{if(!x)return Infinity;let n=0;x=abs(x);while(x%p===0n){x/=p;n++}return n};
  const rad=x=>{let z=1n;for(let p=2n;p*p<=x;p++){if(x%p===0n){z*=p;while(x%p===0n)x/=p}}return x>1n?z*x:z};
  const mod=(a,m)=>(a%m+m)%m;
  const inv=(a,m)=>{let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}A(a===1n);return mod(x,m)};
  const pow=(a,n,m)=>{let x=1n;while(n){if(n%2n)x=x*a%m;a=a*a%m;n/=2n}return mod(x,m)};
  const count={transfer:0,markedRows:0,offGcd:0,localMinimum:0,translation:0,tameInvariant:0,mixedDepth:0,anchors:0,edge:0,windows:0};
  const ps=[3n,5n,7n,11n], AA=ps.reduce((a,b)=>a*b,1n);
  for(let m0=-2;m0<=2;m0++)for(let m1=-2;m1<=2;m1++)for(let m2=-2;m2<=2;m2++)for(let m3=-2;m3<=2;m3++){
    const ms=[m0,m1,m2,m3];let u=1n,v=1n;ms.forEach((m,i)=>{if(m>0)u*=ps[i]**BigInt(m);if(m<0)v*=ps[i]**BigInt(-m)});
    if(u===v)continue;
    const a=u<v?u:v,c=u>v?u:v,b=c-a, R=rad(a)*rad(b)*rad(c);
    A(gcd(a,b)===1n);
    for(const Q of [2n,4n,8n,16n,32n,64n,128n]){
      if(b%Q!==0n)continue;A(R*Q<=AA*b*rad(Q));A(rad(a)*rad(c)<=AA);A(b>=Q);count.transfer++;
    }
  }
  for(let a=1n;a<=60n;a++)for(let b=1n;b<=60n;b++){
    if(gcd(a,b)!==1n)continue;let c=a+b;
    for(const p of [5n,7n,11n,13n,17n,19n,23n,29n,31n])if(a*b*c%p===0n){
      const f=[-a-2n*b,2n*a+b,b-a];A(f.reduce((x,y)=>x+y,0n)===0n);
      A(f.every(x=>x%p!==0n));count.markedRows++;
    }
  }
  for(let a=1n;a<=16n;a++)for(let b=1n;b<=16n;b++)for(let c=1n;c<=16n;c++){
    const S=[2n,3n,5n],d=[a,b,c];
    for(const ell of [2n,3n,5n,7n,11n,13n]){
      const e=Math.min(...d.filter((x,i)=>S[i]!==ell).map(x=>vp(x,ell)));
      A(e<=vp(a*b,ell));count.offGcd++;
    }
  }
  // Exact channel-wise denominator minimization in finite valuation models.
  for(let m=-2;m<=4;m++)for(let n=-2;n<=4;n++)for(let w=-4;w<=4;w++){
    let best=Infinity;
    for(let i=0;i<=8;i++)for(let j=0;j<=8;j++)if(Math.min(m-i,n-j)<=w)best=Math.min(best,i+j);
    A(best===Math.max(0,Math.min(m,n)-w));count.localMinimum++;
  }
  // Polynomial falling-factorial basis, ascending powers of x; e1=1.
  function mul(a,b){const z=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z}
  function choose(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n+1-i)/BigInt(i);return z}
  function shift(a,n){const z=a.map(()=>0n);for(let j=0;j<a.length;j++)for(let i=0;i<=j;i++)z[i]+=a[j]*choose(j,i)*n**BigInt(j-i);return z}
  for(let n=1n;n<=20n;n++)for(let k=1;k<=12;k++){
    let P=[1n];for(let m=1;m<=k;m++){const old=P;P=mul(P,[-BigInt(m-1)*n,1n]);const diff=shift(P,n).map((x,i)=>x-P[i]);A(diff.slice(0,-1).every((x,i)=>x===BigInt(m)*n*old[i])&&diff[m]===0n);count.translation++}
  }
  // At ell>k, p=1 mod ell^a, the invariant-top congruences are translation by u.
  for(const ell of [3n,5n,7n])for(let a=1;a<=2;a++)for(let k=1;k<=2;k++){
    if(BigInt(k)>=ell)continue;const q=ell**BigInt(a);
    for(const u of [0n,1n,ell,ell+1n]){
      let m=Infinity;
      for(let x=0n;x<q;x++)for(let y=0n;y<q;y++){
        if(k===1){const f=[x,y];if(shift(f,u).every((z,i)=>mod(z-f[i],q)===0n))m=Math.min(m,vp(y,ell));continue}
        for(let z=0n;z<q;z++){const f=[x,y,z];if(shift(f,u).every((v,i)=>mod(v-f[i],q)===0n))m=Math.min(m,vp(z,ell))}
      }
      // zero top mod q represents a multiple of q in the original lattice.
      m=Math.min(m,a);A(m===Math.max(0,a-vp(u,ell)));count.tameInvariant++;
    }
  }
  for(const p of [7n,11n,13n,17n,19n,37n])for(let k=4;k<=Number(p)-3;k+=2)for(let a=1;a<=5;a++){
    let d=p**BigInt(a);
    A(2n*d-BigInt(2*k+1)>=BigInt(a));count.mixedDepth++;
  }
  for(const [p,expected] of [[11n,0],[13n,0],[37n,1]]){
    const q=p*p;let v=0n;for(let x=1n;x<q;x++)if(x%p!==0n)v+=((x%2n===0n)?1n:-1n)*pow(inv(x,q),5n,q);
    v=mod(v*inv(2n,q),q);A(v!==0n&&vp(v,p)===expected);count.anchors++;
  }
  for(const p of [11n,13n,37n])for(let a=1;a<=5;a++)for(let d=1n;d<=10n;d++){
    const m=p**BigInt(a),aa=BigInt(a);
    A(4n*(m-1n)*d>5n*aa);
    A(2n*(m-1n)*d+2n*aa>0n);
    A((2n*m-4n)*d-3n*aa>0n);
    count.edge++;
  }
  for(let A0=2;A0<=20;A0++)for(let N=1;N<=10;N++){
    const q=BigInt(2*(A0+1)),L0=100n;
    for(let j=0;j<N-1;j++){let L=L0*q**BigInt(j);A(BigInt(A0)*L<q*L/2n);count.windows++}
  }
  return count;
}
const counts=run();console.log(JSON.stringify(counts));console.log("total",Object.values(counts).reduce((a,b)=>a+b,0));
