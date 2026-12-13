function run(){
 let count={newton:0,mixed:0,phase:0,smith:0,sharp:0,interval:0,angle:0,pascal:0};
 const ck=(ok,msg)=>{if(!ok)throw new Error(msg)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let c=a%b;a=b;b=c}return a};
 const vp=(x,p)=>{if(!x)return Infinity;let n=0;while(x%BigInt(p)===0n){x/=BigInt(p);n++}return n};
 const choose=(n,k)=>{if(k<0||k>n)return 0n;let c=1n;for(let i=1;i<=k;i++)c=c*BigInt(n+1-i)/BigInt(i);return c};
 const sets=(n,k,l=0)=>{if(!k)return [[]];let a=[];for(let i=l;i<=n-k;i++)for(let v of sets(n,k-1,i+1))a.push([i,...v]);return a};
 const det=A=>{if(!A.length)return 1n;if(A.length===1)return A[0][0];return A[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(A.slice(1).map(row=>row.filter((_,k)=>k!==j))),0n)};
 const minor=(A,I,J)=>det(I.map(i=>J.map(j=>A[i][j])));
 const pow=(a,b)=>BigInt(a)**BigInt(b);
 const mod=(a,p)=>(a%p+p)%p;
 const rank=(M,p)=>{let A=M.map(row=>row.map(x=>mod(x,p))),s=0,n=A[0].length;for(let j=0;j<n&&s<A.length;j++){let i=s;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[s],A[i]]=[A[i],A[s]];let u=1;while(mod(u*A[s][j],p)!==1)u++;A[s]=A[s].map(x=>mod(x*u,p));for(let l=s+1;l<A.length;l++){let c=A[l][j];A[l]=A[l].map((x,k)=>mod(x-c*A[s][k],p))}s++}return s};
 const pm=(x,n,p)=>{let y=1;while(n-- >0)y=y*x%p;return y};
 const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true};
 // Independent valuations in the actual ramified cyclotomic polynomial quotient.
 for(const [p,a] of [[2,1],[2,2],[2,3],[2,4],[3,1],[3,2],[5,1],[7,1],[11,1]]){
  const N=p**a,e=N-N/p,L=Array(e+1).fill(0n);
  for(let i=0;i<p;i++)for(let j=0;j<=i*N/p;j++)L[j]+=choose(i*N/p,j)*(j%2?-1n:1n);
  if(L[e]===-1n)for(let j=0;j<=e;j++)L[j]=-L[j];
  ck(L[e]===1n,"monic cyclotomic");
  const red=A=>{A=A.slice();for(let i=A.length-1;i>=e;i--){let x=A[i];for(let j=0;j<e;j++)A[i-e+j]-=x*L[j]}return Array.from({length:e},(_,i)=>A[i]??0n)};
  const one=red([1n]),zeta=red([1n,-1n]),pi=red([0n,1n]);
  const mul=(A,B)=>{let v=Array(2*e-1).fill(0n);for(let i=0;i<e;i++)for(let j=0;j<e;j++)v[i+j]+=A[i]*B[j];return red(v)};
  const val=A=>Math.min(...A.map((x,i)=>e*vp(x,p)+i));
  let roots=[one];for(let i=1;i<=N;i++)roots.push(mul(roots[i-1],zeta));
  ck(roots[N].every((x,i)=>x===one[i]),"root order");
  let s=[];for(let j=0;j<N;j++){let t=j;for(let l=1;l<a;l++)t+=(p**l-p**(l-1))*Math.floor(j/p**l);s.push(t)}
  for(let i=0;i<N;i++){let f=one;for(let j=0;j<N;j++){
    if(i>=j){let v=val(f);ck(v>=s[j],"Newton divisibility");if(i===j)ck(v===s[j],"Newton diagonal");
      let scaled=f;for(let k=0;k<j;k++)scaled=mul(scaled,pi);
      ck(val(scaled)===v+j,"scaled Newton valuation");count.newton++;
    }f=mul(f,roots[i].map((x,k)=>x-roots[j][k]));
  }}
  ck(s[N-1]===e*a,"Fourier max");
  for(let j=0;j<N;j++)ck(s[j]+s[N-1-j]===e*a,"Fourier symmetry");
 }
 // Mixed tame/wild orders: compare the consecutive-difference calculation to the floor formula.
 for(let p of [2,3,5,7])for(let a=0;a<=3;a++)for(let t=1;t<=9;t++)if(t%p!==0&&t*p**a<=120){
  let N=t*p**a; const f=k=>a&&k%t===0?p**vp(BigInt(k/t),p):0;
  let s=Array.from({length:N},(_,j)=>{let v=a?Math.floor(j/t):0;for(let l=1;l<a;l++)v+=(p**l-p**(l-1))*Math.floor(j/(t*p**l));return v});
  for(let i=0;i<N;i++){let v=0;for(let j=0;j<=i;j++){if(j)v+=f(i-j+1);ck(v>=s[j],"mixed consecutive valuation");if(i===j)ck(v===s[j],"mixed diagonal");count.mixed++}}
  for(let j=0;j<N;j++)ck(s[j]+s[N-1-j]===s[N-1],"mixed symmetry");
  ck(s[N-1]===a*(a?p**a-p**(a-1):0),"mixed max");
 }
 // Exact phase-code ranks at split good primes, and actual reduction at wild primes.
 for(let N=2;N<=9;N++){
  let l=N+1;while(!prime(l)||l%N!==1)l++;
  let z=1;for(let u=2;u<l;u++)if(pm(u,N,l)===1&&Array.from({length:N-1},(_,i)=>i+1).every(i=>pm(u,i,l)!==1)){z=u;break}
  ck(z!==1,"primitive root");
  for(let k=0;k<N;k++){
    // support (a,b) | (a,c), phase exponent kbc+ab+ac.
    let A=Array.from({length:N*N},(_,i)=>Array.from({length:N*N},(_,j)=>{let a=Math.floor(i/N),b=i%N,c=j%N;return a===Math.floor(j/N)?pm(z,k*b*c+a*b+a*c,l):0}));
    ck(rank(A,l)===N*N/Number(gcd(BigInt(N),BigInt(k))),"phase rank");count.phase++;
    for(let p=2;p<=N;p++)if(prime(p)&&N===p**Math.round(Math.log(N)/Math.log(p))){
      let B=A.map(row=>row.map(x=>x?1:0));ck(rank(B,p)===N,"wild phase collapse");count.phase++;
    }
  }
 }
 // Fractional Smith profile bound tested after clearing common denominators.
 for(let p of [2,3,5,7])for(let n=1;n<=4;n++)for(let t=0;t<45;t++){
   let R=t%(n+1),b=t%3,q=1+t%4,exp=Array.from({length:R},(_,j)=>((t+3*j)%7)-b).sort((a,b)=>a-b);
   let Z=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j&&i<R?pow(p,b+exp[i]):0n));
   for(let i=0;i<n-1;i++){let c=BigInt((t+i)%5-2);Z[i+1]=Z[i+1].map((x,j)=>x+c*Z[i][j]);for(let k=0;k<n;k++)Z[k][i]+=c*Z[k][i+1]}
   let B=Z.map((row,i)=>row.map((x,j)=>x+pow(p,q+b)*BigInt((11*t+3*i-7*j+i*j)%11-5)));
   for(let s=1;s<=n;s++){let v=Array.from({length:s},(_,j)=>Math.min(exp[j]??Infinity,q)+b).reduce((a,b)=>a+b,0);
     for(let I of sets(n,s))for(let J of sets(n,s)){ck(vp(minor(B,I,J),p)>=v,"Smith truncated minor bound");count.smith++}
     let S=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?pow(p,b+Math.min(exp[i]??Infinity,q)):0n));
     ck(vp(minor(S,sets(n,s)[0],sets(n,s)[0]),p)===v,"sharp local profile");count.sharp++;
   }
 }
 // Primitive adjacent interval syzygies, finite torsion and squared principal angle products.
 for(let d=2;d<=8;d++)for(let t=0;t<100;t++){
  let a=Array.from({length:d},(_,i)=>BigInt(1+(t*13+i*11+t*i*7)%60)*BigInt((t+i)%2?-1:1));
  let g=a.reduce(gcd,0n),adj=Array.from({length:d-1},(_,i)=>gcd(a[i],a[i+1]));
  let numerator=g*a.slice(1,-1).reduce((z,x)=>z*abs(x),1n),den=adj.reduce((z,x)=>z*x,1n);
  ck(numerator%den===0n,"adjacent index integrality");
  let A=Array.from({length:d},(_,i)=>Array.from({length:d-1},(_,j)=>i===j?a[j+1]/adj[j]:i===j+1?-a[j]/adj[j]:0n));
  let index=sets(d,d-1).reduce((x,I)=>gcd(x,minor(A,I,sets(d-1,d-1)[0])),0n);
  ck(index===numerator/den,"primitive wedge index");
  for(let p of [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59]){
   let v=a.map(x=>vp(x,p)),total=0;
   for(let i=0;i<d;i++)for(let j=i+2;j<d;j++)total+=Math.max(0,Math.min(...v.slice(i+1,j))-Math.max(v[i],v[j]));
   ck(total===vp(index,p),"interval torsion telescope");count.interval++;
  }
  let sq=a.map(x=>x*x),L=1n,D=1n;for(let i=0;i<d;i++)for(let j=i+2;j<d;j++){
   let S=sq.slice(i+1,j).reduce((x,y)=>x+y,0n);
   L*=S*(S+sq[i]+sq[j]);D*=(S+sq[i])*(S+sq[j]);
  }
  let ln=sq.reduce((x,y)=>x+y,0n)*sq.slice(1,-1).reduce((x,y)=>x*y,1n);
  let ld=Array.from({length:d-1},(_,i)=>sq[i]+sq[i+1]).reduce((x,y)=>x*y,1n);
  ck(L*ld===D*ln,"angle product");count.angle++;
 }
 // Integral fermionic crossing: restricted compounds of the Pascal matrix.
 for(let n=2;n<=7;n++)for(let m=1;m<=Math.min(3,n);m++)for(let E=0;E<2*n*m;E++){
   const I=sets(n,m).filter(S=>S.reduce((a,b)=>a+2*b+1,0)<=E);
   const C=I.map(S=>I.map(T=>minor(Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>choose(i,j))),S,T)));
   for(let i=0;i<I.length;i++)for(let j=0;j<I.length;j++){
    let M=I[i].map(a=>I[j].map(b=>choose(a+b,a)));
    let dot=C[i].reduce((x,y,k)=>x+y*C[j][k],0n);
    ck(dot===det(M),"energy-downset Cauchy-Binet");ck(j<=i||C[i][j]===0n,"lower triangular");if(i===j)ck(C[i][j]===1n,"unimodular");
    count.pascal++;
   }
 }
 return JSON.stringify(count,null,2);
}
console.log(run());
