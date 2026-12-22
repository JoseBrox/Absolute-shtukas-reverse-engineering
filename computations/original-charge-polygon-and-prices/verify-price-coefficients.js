const P=[[0,-1,0,1],[0,1,0,0],[-1,0,-1,0],[0,0,-1,-1],[0,0,0,0]];
const Q=[[0,1,0,0],[1,0,0,1],[0,0,0,-1],[0,0,0,0],[0,0,-1,1]];
const U=[P,Q,P.map((r,i)=>r.map((v,j)=>v+Q[i][j]))];
const grams=U.map(A=>A.map(a=>A.map(b=>BigInt(a.reduce((s,v,j)=>s+v*b[j],0)))));
const S=grams.map((R,u)=>Array.from({length:25},(_,i)=>
  Array.from({length:25},(_,j)=>[8n,16n,1n][u]*
    R[Math.floor(i/5)][Math.floor(j/5)]*R[i%5][j%5])));
const bareiss=X=>{
  let A=X.map(r=>r.slice()),den=1n;
  for(let k=0;k<24;k++){
    const p=A[k][k]; if(!p)throw Error('zero pivot');
    for(let i=k+1;i<25;i++){
      for(let j=k+1;j<25;j++){
        const v=A[i][j]*p-A[i][k]*A[k][j];
        if(v%den)throw Error('nonexact Bareiss');
        A[i][j]=v/den;
      }
      A[i][k]=0n;
    }
    den=p;
  }
  return A[24][24];
};
const B=2n**240n,t=[B**26n,B,1n];
const M=S[0].map((r,i)=>r.map((_,j)=>S.reduce((a,T,k)=>a+t[k]*T[i][j],0n)));
const N=16n**25n, gcd=(a,b)=>b?gcd(b,a%b):a;
const expected={
 '16,7,2':'1/16384','7,16,2':'1/32','16,2,7':'1/2147483648',
 '2,16,7':'9/1048576','7,2,16':'729/288230376151711744',
 '2,7,16':'6561/72057594037927936'
};
let X=bareiss(M),seen=0,vertices=0;
for(let e=0;X>0n;e++){
  const c=X%B; X/=B;
  const a=Math.floor(e/26), b=e%26, q=[a,b,25-a-b], key=q.join(',');
  if((c>0n)!==q.every(i=>i>=2&&i<=16))throw Error('support');
  if(c)seen++;
  if(expected[key]){
    const g=gcd(c,N); if(c/g+'/'+N/g!==expected[key])throw Error('vertex');
    vertices++;
  }
}
if(seen!==165||vertices!==6)throw Error('totals');
