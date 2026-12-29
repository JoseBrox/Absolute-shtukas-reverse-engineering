'use strict';
const mod=(a,p)=>(a%p+p)%p;
function check(ok,label){if(!ok)throw new Error(label);}
function rank(input,p){
 const a=input.map(row=>row.map(x=>mod(x,p))); let r=0;
 for(let j=0;j<4;j++){
  const i=a.findIndex((v,k)=>k>=r&&v[j]); if(i<0)continue;
  [a[i],a[r]]=[a[r],a[i]];
  const inv=Array.from({length:p},(_,x)=>x).find(x=>mod(x*a[r][j],p)===1);
  a[r]=a[r].map(x=>mod(x*inv,p));
  for(let k=r+1;k<a.length;k++){const b=a[k][j];a[k]=a[k].map((x,h)=>mod(x-b*a[r][h],p));}
  r++;
 }return r;
}
const jets=Array.from({length:7},(_,t)=>[[1,t,t*t,t*t*t],[0,1,2*t,3*t*t],[0,0,1,3*t],[0,0,0,1]]);
jets.push([[0,0,0,1],[0,0,1,0],[0,1,0,0],[1,0,0,0]]);
const tests=[];
for(const p of [7,11,19,23]){
 let legal=0, splits=0, hostile=0, inverse=0;
 for(const j of jets)check(rank(j,p)===4,'new complete record rank');
 function walk(row,s,start){
  legal++;check(rank(row.flatMap((n,x)=>jets[x].slice(0,n)),p)===s,'legal prefix rank');
  for(let x=0;x<8;x++)if(!row[x])for(let n=1;n<=2;n++){
   const all=row.flatMap((m,t)=>jets[t].slice(0,m)).concat(jets[x].slice(0,n));
   check(s+n-rank(all,p)===Math.max(0,s+n-4),'source common observation dimension');
   splits++;if(s+n>4)hostile++;
  }
  for(let x=start;x<8;x++)for(let n=1;n<=2&&s+n<=4;n++){
   row[x]=n;walk(row,s+n,x+1);row[x]=0;
  }
 }
 walk(Array(8).fill(0),0,0);
 for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(let u=0;u<p;u++)for(let v=0;v<p;v++){
  const E=u-a-b,F=v-b,c=3*E-F,d=F-2*E;
  check(mod(a+b+c+d,p)===u&&mod(b+2*c+3*d,p)===v,'anchor interpolation');
  const f=t=>mod(a+b*t+c*t*t+d*t*t*t,p);
  check(mod(-f(0)+4*f(1)-6*f(2)+4*f(3),p)===f(4),'fifth-point identity');
  inverse++;
 }
 tests.push({p,legal,splits,hostile,inverse});
}
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n;
check(M*M*(M*M-1n)/24n%16n===10n,'conditional physical obstruction residue');
console.log(JSON.stringify({tests}));
