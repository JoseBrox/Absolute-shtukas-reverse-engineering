// CP-C10: finite algebraic consistency checks, not a period-ring proof.
function run() {
 const counts={frame:0,pushforward:0,series:0,valuations:0,wildContact:0,detectorCRT:0};
 const check=(v,k)=>{if(!v)throw Error(k);counts[k]++};
 const choose=(n,r)=>{if(r<0||r>n)return 0n;let z=1n;for(let i=1;i<=r;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
 const pow=(a,j)=>a**BigInt(j);
 const vp=(x,p)=>{if(x===0n)return Infinity;let v=0;while(x%p===0n){x/=p;v++}return v};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const norm=(a,m)=>(a%m+m)%m;
 const inv=(a,m)=>{let [x,y,u,v]=[a,m,1n,0n];while(y){let q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}if(x!==1n)throw Error("inverse");return norm(u,m)};
 for(let k=1;k<=20;k++)for(let i=0;i<=k;i++)for(let j=i;j<=k;j++){
  for(const a of [-3n,0n,2n])for(const b of [-2n,0n,5n]){
   let z=0n;for(let l=i;l<=j;l++)z+=choose(k-i,l-i)*pow(b,l-i)*choose(k-l,j-l)*pow(a,j-l);
   check(z===choose(k-i,j-i)*pow(a+b,j-i),"frame");
  }
  for(const l of [1n,3n,5n,11n])for(const v of [-2n,1n,5n]){
   const w=l*v,q=2n*v;
   check(choose(k-i,j-i)*pow(w,j-i)*pow(2n*l,k-j)*pow(4n,j)
     ===pow(2n*l,k-i)*pow(4n,i)*choose(k-i,j-i)*pow(q,j-i),"pushforward");
  }
 }
 for(const k of [2,4,8,12,16,20])for(let j=0;j<=k;j++)for(let n=1;n<=151;n+=2){
  let a=0n,b=0n;for(let l=1;l<=n;l+=2)if(n%l===0){a+=pow(BigInt(l),k-j)*pow(BigInt(l),j+1);b+=pow(BigInt(l),k+1)}
  check(a===b,"series");
 }
 for(const p of [2,3,5,7,11,13,17,19,23,29,31])for(let k=1;k<=40;k++){
  let B=0;if(p!==2){let pr=p,r=1;while(true){B=Math.max(B,(k+1)*r-(pr-1));if((p-1)*pr>=k+1)break;pr*=p;r++}}
  for(let n=1;n<=401;n+=2)check(n-1-(k+1)*vp(BigInt(n),BigInt(p))>=-B,"valuations");
 }
 for(const e of [1,2,3,4,6,8,12,24]){
  for(let a=0;a<=e;a++)for(let b=0;b<=e-a;b++){let c=e-a-b,depth=[0,a,b,c],z=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)z+=depth[i^j];check(z===2*e,"wildContact")}
 }
 for(let n=2;n<=30;n++){
  const ps=[5n,7n,11n,13n,17n,19n,23n], mods=ps.map((p,i)=>pow(p,i<4?n:1)), M=mods.reduce((a,b)=>a*b,1n);
  const ares=[0n,1n,1n,2n,0n,1n,1n],cres=[1n,0n,1n,1n,1n,1n,0n];
  function crt(rs){return norm(rs.reduce((s,r,i)=>{let m=M/mods[i];return s+r*m*inv(norm(m,mods[i]),mods[i])},0n),M)}
  let a=crt(ares)+M,c=crt(cres)+5n*M,g=gcd(a,c);a/=g;c/=g;let b=c-a;
  check(gcd(a,c)===1n&&a>0n&&2n*a<c,"detectorCRT");
  for(let i=0;i<7;i++)check(g%ps[i]!==0n&&norm(a*cres[i]-c*ares[i],mods[i])===0n,"detectorCRT");
  const val=(num,den,p)=>vp(num,p)-vp(den,p);
  for(let i=0;i<4;i++){
   let p=ps[i],j=a%p===0n?1-vp(a,p):b%p===0n||c%p===0n?1:0;
   let f=[[1n,1n],[a,c],[a,b],[a,a-2n*c]][i];
   check(-j-val(f[0],f[1],p)>=n-1,"detectorCRT");
  }
 }
 return counts;
}
console.log(run());
