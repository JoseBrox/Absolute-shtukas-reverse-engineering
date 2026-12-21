'use strict';
const assert=require('node:assert/strict');
const val=(x,p,h)=>{let j=0;while(j<h&&x%p===0n){j++;x/=p;}return j;};
function cok(roots,p,h){
  const m=p**BigInt(h), mod=x=>(x%m+m)%m, n=roots.length;
  const A=roots.map(z=>Array.from({length:n},(_,j)=>mod(z**BigInt(j))));
  let sum=0;
  for(let k=0;k<n;k++){
    let e=h,I=k,J=k;
    for(let i=k;i<n;i++)for(let j=k;j<n;j++){
      const t=val(A[i][j],p,h);
      if(t<e){e=t;I=i;J=j;}
    }
    if(e===h){sum+=(n-k)*h;break;}
    [A[I],A[k]]=[A[k],A[I]];
    for(const row of A)[row[J],row[k]]=[row[k],row[J]];
    const P=p**BigInt(e), mm=m/P;
    let a=A[k][k]/P,b=mm,s=1n,t=0n;
    while(b){const q=a/b;[a,b]=[b,a-q*b];[s,t]=[t,s-q*t];}
    for(let i=k+1;i<n;i++){
      const c=(A[i][k]/P*s)%mm;
      for(let j=k;j<n;j++)A[i][j]=mod(A[i][j]-c*A[k][j]);
    }
    sum+=e;
  }
  return sum;
}
let checks=0;
for(const p of [2n,3n,5n,7n])for(const q of [2n,3n,5n,7n,8n,9n,11n,17n]){
  if(q%p===0n)continue;
  for(let n=2;n<=9;n++){
    const z=Array.from({length:n},(_,i)=>q**BigInt(i)), S=z.slice(0,-1);
    const a=S.reduce((s,_,i)=>s+val(q**BigInt(i+1)-1n,p,100),0);
    const b=a-val(q-1n,p,100);
    for(let h=1;h<=Math.max(3,a+1);h++){
      const target=cok(z,p,h)-cok(S,p,h);
      let faces=0;
      for(let i=0;i<S.length;i++){
        const P=S.filter((_,j)=>i!==j);
        faces=Math.max(faces,cok([...P,z.at(-1)],p,h)-cok(P,p,h));
      }
      assert.equal(target,Math.min(h,a));
      assert.equal(faces,Math.min(h,b));
      checks++;
    }
  }
}
console.log(checks+' independent finite-window calculations passed.');
