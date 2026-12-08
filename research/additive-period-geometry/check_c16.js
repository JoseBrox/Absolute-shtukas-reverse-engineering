// CP-C16 exact finite arithmetic tests, not cohomology or comparison verification.
function run(){
 const cnt={saturation:0,depthAllowance:0,threshold:0,unitFactor:0};
 function ck(ok,key){if(!ok)throw Error(key);cnt[key]++}
 function vp(x,p){x=x<0n?-x:x;if(!x)return Infinity;let r=0;while(x%p===0n){x/=p;r++}return r}
 for(const p of [2n,3n,5n,7n])for(let n=0;n<=5;n++)for(const a of [-7n,0n,1n,4n,12n])for(const b of [-5n,0n,2n,9n])for(const c of [-3n,0n,4n])for(const d of [1n,3n,8n]){
   let m=p**BigInt(n);
   // Eta=(m,a,b), other marked row=(c,d,1).
   // Cross product defines the one-dimensional quotient.
   let f=[a-b*d,b*c-m,m*d-a*c];
   let all=Math.min(...f.map(x=>vp(x,p))),zero=Math.min(vp(f[1],p),vp(f[2],p));
   if(all===Infinity)continue;
   ck(Number.isFinite(zero)&&zero-all>=0&&zero-all<=n,"saturation");
 }
 for(let p0 of [2,3,5,7,11,13,17,19,23,29,31])for(let k=4;k<=80;k+=2){
  let beta=0;for(let r=1,pr=p0;pr<=1e6;r++,pr*=p0)beta=Math.max(beta,(k+1)*r-(pr-1));
  if(p0===2)beta=0;
  let p=BigInt(p0);
  for(let n=1;n<=400;n++){
    if(p0===2&&n%2===0)continue;
    ck(n-1-(k+1)*vp(BigInt(n),p)>=-beta,"depthAllowance");
  }
  for(let u of [-k,-3,0,2,7])for(let nu of [-k,-1,0,3,k,2*k]){
    let A=p0===2?3+Math.floor(Math.log2(k)):0;
    for(let j=1;j<=k&&p0>2;j++)if(j%(p0-1)===0)A=Math.max(A,1+vp(BigInt(j),p));
    let a=p0===2?2:1,cp=p0===2?k-1:p0===3?1:0;
    let E=2*k+1+Math.floor((k+1)/(p0-1))+beta+Math.abs(u),Ep=Math.max(E,0,-nu),T=Ep+Math.abs(nu)+A+a+2;
    for(let d of [T+1,T+2,2*T+1]){
      ck(2*d-E>nu+A && d+cp+d-Ep>nu+A,"threshold");
      ck(nu+A+d+u-(d-Ep)-a===nu+A+Ep+u-a,"threshold");
    }
  }
 }
 for(const p of [2n,3n,5n,7n])for(let z=0n;z<p**3n;z+=p)for(let a=0n;a<p;a++){
  let f=1n+z*a,den=1n+z;
  ck(vp(f,p)===0&&vp(den,p)===0,"unitFactor");
  if(a===0n)ck(vp(a-1n,p)===0,"unitFactor");
 }
 return cnt
}
console.log(JSON.stringify(run(), null, 2));
