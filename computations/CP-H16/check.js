// CP-H16 exact diagnostic checks, not a group-cohomology or Hodge-spectrum computation.
// Run node computations/CP-H16/check.js.
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const choose=(n,j)=>{if(j<0||j>n)return 0n;j=Math.min(j,n-j);let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n-j+i)/BigInt(i);return v};
 const vp=(x,p)=>{p=BigInt(p);let v=0;ok(x!==0n,"zero valuation");while(x%p===0n){x/=p;v++}return v};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const mod=(a,p)=>(a%p+p)%p;
 const P=21481n,roots=[10595n,7974n,2652n,288n],vals=[6502n,21101n,3694n,8737n],six=[775n,4720n,6n,2446n];
 for(let q=2n;q*q<=P;q++)ok(P%q!==0n,"prime");
 ok(P%6n===1n&&new Set(roots).size===4,"split support");
 for(let i=0;i<4;i++){let x=roots[i];ok(mod(x**4n-28n*x**3n-144n*x*x-1728n,P)===0n,"root");ok(mod(4n*x**3n-84n*x*x-288n*x,P)!==0n,"simple");ok(mod(108n*x**3n-2268n*x*x-7776n*x,P)===vals[i]&&vals[i]!==0n,"C");ok(mod(six[i]**6n,P)===vals[i],"sixth root")}
 let profiles=0,strictProfiles=0,transitionChecks=0;
 function pairNum(v){let x=0;for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)x+=2*Math.min(v[i],v[j]);return x}
 for(let d=2;d<=8;d++)for(let b=2;b<=d;b++)if(d%b===0){
  let f=d/b;
  for(let code=0;code<3**d;code++){
   let c=Array.from({length:d},(_,j)=>1+Math.floor(code/3**j)%3);
   let a=Array.from({length:b},(_,j)=>Math.max(...c.slice(j*f,(j+1)*f)));
   let z=pairNum(a),D=b*(b-1),fromLevels=0;
   for(let l=1;l<=3;l++){let n=a.filter(x=>x>=l).length;fromLevels+=n*(n-1)}
   ok(z===fromLevels&&z>=Math.min(...c)*D&&z<=Math.max(...c)*D,"pair dispersion");
   if(z>Math.min(...c)*D)strictProfiles++;
   let cc=c.map((x,j)=>x+(j%2));
   let aa=Array.from({length:b},(_,j)=>Math.max(...cc.slice(j*f,(j+1)*f)));
   ok(pairNum(aa)>=z&&pairNum(aa)<=z+D,"increment");
   profiles++;transitionChecks++;
  }
 }
 let splitProfile=[];
 for(let d=4;d<=24;d+=4){let b=d*(d-1),n=pairNum([1,...Array(d-1).fill(3)]);ok(n*d===b*(d+2*(d-2)),"one low profile");splitProfile.push({degree:d,exponent:[n,b]})}
 let cyclicWords=0,cyclicBlocks=0;
 for(const p of [2,3,5,7])for(let i=p;i<=9;i+=p){
  let count=0;
  for(let n=0;n<3**i;n++){
   let w=Array.from({length:i},(_,j)=>Math.floor(n/3**j)%3);
   if(w.filter(x=>x!==0).length>=p)continue;
   let fixed=w.every((x,j)=>x===w[Math.floor(j/p)*p+(j+1)%p]);
   ok(fixed===w.every(x=>x===0),"Tate fixed word");count++;
  }
  cyclicWords+=count;cyclicBlocks++;
 }
 const flog=(n,p)=>{let a=0;while(n>=p){a++;n=Math.floor(n/p)}return a};
 function ub(i,p,e){if(i<=1)return 0;let z=0,j=0,n=i;while(n){let digit=n%p;if(j>0)z+=digit*Math.min(p**j-1,e*j);j++;n=Math.floor(n/p)}
 return Math.min(i-1,e*flog(i,p),z)}
 function lb(i,p,e){return i<p?0:(i%p===0?Math.min(e,p-1):1)}
 let rowTests=0,bounds=0,examples=[];
 for(let i=1;i<=64;i++){
  let a=1n,b=1n;for(let l=0;l<=i;l++){a=lcm(a,choose(i,l));if(l<i)a=lcm(a,choose(i,l)*BigInt(i-l))}
  for(let n=1;n<=i;n++)b=lcm(b,BigInt(n));ok(a===b,"edge lcm");rowTests++;
  for(const p of [2,3,5,7,11,13])for(let e=1;e<=4;e++){
   ok(lb(i,p,e)<=ub(i,p,e),"coherent interval");
   if(i===p)ok(lb(i,p,e)===ub(i,p,e),"prime exact");
   let k=i,lo=0,hi=0,inv=0,strict=0;
   for(let j=0;j<=k;j++){let v=e*vp(choose(k,j),p);lo=Math.max(lo,v+lb(j,p,e));hi=Math.max(hi,v+ub(j,p,e));inv=Math.max(inv,v+Number(j>=p));strict=Math.max(strict,v+(j===0?0:e*flog(j,p)))}
   ok(inv<=lo&&lo<=hi&&hi<=strict,"full interval");bounds++;
   if((p===2&&k===3&&e===2)||(p===3&&k===8&&e===2)){ok(lo===hi,"example exact");examples.push({p,e,k,invariant:inv,equivariant:lo,strict})}
  }
 }
 let carryChecks=0,flagChecks=0;
 const ce=(a,b)=>-Math.floor(-a/b),prod=(a)=>a.reduce((x,y)=>x*y,1n);
 function tuples(ks){let a=[[]];for(const k of ks)a=a.flatMap(w=>Array.from({length:k+1},(_,j)=>w.concat(j)));return a}
 const m=20,js=[4,8,12,16,10,15],primes=[3n,5n];
 // Exact diagnostics of positive and dual weights at two actual prime supports,
 // with formal slope ratio sufficiently large; the proof uses the true h,g.
 for(const ks of [[1,2],[2,3],[1,4,6],[3,3]])for(let mask=0;mask<(1<<ks.length);mask++)for(let sh=0;sh<6;sh++){
  let neg=ks.map((k,j)=>(mask>>j)&1),tt=tuples(ks),K=ks.reduce((x,y)=>x+y,0),maxk=Math.max(...ks);
  let G=15n*BigInt(maxk); // G=e^(2h+log pi) in this exact slope-order diagnostic.
  const exp=(t,v,norm)=>ce(t.reduce((sum,j,a)=>sum+(norm?(j-ks[a]):(neg[a]?j-ks[a]:j))*js[(a+2*v+sh)%6],0),m);
  const rati=(t)=>{let S=t.reduce((a,b)=>a+b,0),num=G**BigInt(2*S),den=1n;
   for(let v=0;v<2;v++){let c=2*exp(t,v,false);if(c>=0)den*=primes[v]**BigInt(c);else num*=primes[v]**BigInt(-c)}
   for(let a=0;a<ks.length;a++){let b=choose(ks[a],t[a]);if(neg[a])den*=b;else num*=b}
   return[num,den]};
  let vals=tt.map(t=>({t,score:rati(t)}));
  for(let v of vals){let t=v.t,ell=K-t.reduce((a,b)=>a+b,0);
   for(let p=0;p<2;p++){ok(exp(t,p,true)<=0&&exp(t,p,true)>=-ell,"normalized carry");carryChecks++}
   // Compare squared normalized degree against top: product p^(2 floor(...))*binom <= G^(2 ell).
   let num=1n,den=G**BigInt(2*ell);for(let p=0;p<2;p++)num*=primes[p]**BigInt(-2*exp(t,p,true));
   for(let a=0;a<ks.length;a++){let b=choose(ks[a],t[a]);if(neg[a])den*=b;else num*=b}ok(num<=den,"nonpositive normalized degree");
   for(let a=0;a<ks.length;a++)if(t[a]<ks[a]){
    let z=t.slice();z[a]++;for(let p=0;p<2;p++){let diff=exp(z,p,false)-exp(t,p,false);ok(diff===0||diff===1,"unit carry");carryChecks++}
    let s=rati(z);ok(s[0]*v.score[1]>=v.score[0]*s[1],"monotone true line formula");
   }
  }
  vals.sort((a,b)=>{let z=b.score[0]*a.score[1]-a.score[0]*b.score[1];return z>0n?1:z<0n?-1:b.t.reduce((x,y)=>x+y,0)-a.t.reduce((x,y)=>x+y,0)});
  let pos=new Map(vals.map((v,j)=>[v.t.join(","),j]));
  for(let {t} of vals)for(let a=0;a<ks.length;a++)if(t[a]<ks[a]){let z=t.slice();z[a]++;ok(pos.get(z.join(","))<pos.get(t.join(",")),"upper closed sorted flag");flagChecks++}
 }
 return {splitPrime:Number(P),roots:roots.map(Number),sixthRoots:six.map(Number),profiles,strictProfiles,transitionChecks,splitProfile,cyclicBlocks,cyclicWords,rowTests,bounds,examples,carryChecks,flagChecks};
}
console.log(JSON.stringify(verify(),null,2));
