"use strict";
// AP192: exact independent binomial leading-term and inverse-depth checks.
function exactExceptionalProfiles(){
 function ok(x,s){if(!x)throw Error(s||"assertion")}
 function vp(x,p){let n=0;while(x%BigInt(p)===0n){x/=BigInt(p);n++}return n}
 const out=[];let checks=0,inverseChecks=0;
 for(const p of [3,5,7])for(let n=1;n<=3;n++){
  const M=p**n,limit=M*(n+2),tables=[];
  for(let j=0;j<=n;j++){
   const N=p**j,terms=[];let bin=1n;
   for(let i=1;i<=N;i++){bin=bin*BigInt(N-i+1)/BigInt(i);let val=vp(bin,p);terms.push([i,M*val,Number(bin/BigInt(p)**BigInt(val)%BigInt(p))])}
   let table=[null];
   for(let s=1;s<=limit;s++){
    let best=Infinity,at=-1,count=0,unit=-1;
    for(let [i,v,u]of terms){let w=v+s*i;if(w<best){best=w;at=i;count=1;unit=u}else if(w===best)count++}
    let value=s,shallow=0;for(let i=0;i<j;i++){if((p-1)*value<M){value*=p;shallow++}else value+=M}
    ok(count===1&&best===value&&at===p**shallow&&unit===1,JSON.stringify({p,n,j,s,best,at,count,unit,value,shallow}));
    table.push({value,lead:at});checks++;
   }tables.push(table)
  }
  const inverse=new Map();for(let s=1;s<=limit;s++){let y=tables[n][s].value;ok(!inverse.has(y),"strict");inverse.set(y,s)}
  const hist=Array(n+1).fill(0);
  for(let v=1;v<=limit;v++){
   let e=n;
   for(let t=0;t<n;t++){
    const target=tables[t][v],s=inverse.get(target.value);
    ok(target.value<M*v,"nonzero");
    const possible=s!==undefined&&target.lead%tables[n][s].lead===0;
    ok(possible===((p-1)*(v-(n-t)*M)>M),JSON.stringify({p,n,v,t,s,possible}));
    if(possible)e=Math.min(e,t);inverseChecks++;
   }
   const jmax=Math.min(n,Math.max(0,Math.floor(((p-1)*v-M)/((p-1)*M))));ok(e===n-jmax,"order");hist[e]++;
  }
  out.push({p,n,M,limit,hist,actual:p===5&&n<=2?[1,5,2].map(v=>({v,exponent:n-Math.min(n,Math.max(0,Math.floor(((p-1)*v-M)/((p-1)*M))))})):undefined});
 }return {checks,inverseChecks,out}
}
console.log(JSON.stringify(exactExceptionalProfiles(),null,2));
