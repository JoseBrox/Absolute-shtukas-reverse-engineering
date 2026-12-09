// CP-C24/AP105: exact finite anchor and class-number product checks.
function run() {
 const mod=(a,m)=>((a%m)+m)%m;
 function pow(a,n,m){let b=1n;a=mod(a,m);while(n){if(n&1n)b=b*a%m;a=a*a%m;n>>=1n;}return b;}
 function val(a,p){if(a===0n) return Infinity;let n=0;while(a%p===0n){a/=p;n++;}return n;}
 function primes(n){let out=[];for(let i=3;i<=n;i+=2){if(!out.some(p=>i%p===0))out.push(i)}return out}
 function bareiss(A){A=A.map(r=>r.slice());let sign=1n,old=1n;for(let i=0;i<A.length-1;i++){if(A[i][i]===0n){let j=i+1;while(j<A.length&&A[j][i]===0n)j++;if(j===A.length)return 0n;[A[i],A[j]]=[A[j],A[i]];sign=-sign;}let v=A[i][i];for(let j=i+1;j<A.length;j++){for(let k=i+1;k<A.length;k++){let x=A[j][k]*v-A[j][i]*A[i][k];if(x%old!==0n)throw Error("nonexact elimination");A[j][k]=x/old}A[j][i]=0n}old=v;}return sign*A[A.length-1][A.length-1];}
 let counts={primes:0,anchor_identity:0,integrality:0,bernoulli_congruence:0,exact_class_number:0};let examples=[];
 for(const p of primes(257)){counts.primes++;const P=BigInt(p),N=5n,M=P**N;let w=Array.from({length:p},(_,a)=>a?pow(BigInt(a),P**(N-1n),M):0n);
  let bern=[1n]; for(let m=1;m<=p-3;m++){let c=1n,s=0n;for(let j=0;j<m;j++){s=mod(s+c*bern[j],P);c=mod(c*BigInt(m+1-j)*pow(BigInt(j+1),P-2n,P),P)}bern.push(mod(-s*pow(BigInt(m+1),P-2n,P),P))}
  let sum=0,irreg=[];
  for(let b=0;b<=p-3;b+=2){const exp=BigInt(p-2-b);let A=0n,E=0n;for(let a=1;a<p;a++){let chi=pow(w[a],exp,M);A=mod(A+BigInt(a)*chi,M);if(a%2===0)E=mod(E+chi,M)}
    if(mod(P*E-(1n-2n*pow(w[2],exp,M))*A,M)!==0n)throw Error("anchor");counts.anchor_identity++;
    if((A%P===0n)!==(b!==0))throw Error("integrality");counts.integrality++;
    if(b!==0){let m=p-1-b; if(A===0n)throw Error("insufficient precision");let v=val(A,P)-1;sum+=v;if(v)irreg.push([m,v]);if(mod(A/P,P)!==mod(bern[m]*pow(BigInt(m),P-2n,P),P))throw Error("Kummer sign");counts.bernoulli_congruence++;}
  }
  if(p<=97){let g=2n;while(new Set(Array.from({length:p-1},(_,j)=>String(pow(g,BigInt(j),P)))).size!==p-1)g++;let m=(p-1)/2;let coeff=Array.from({length:m},(_,j)=>pow(g,BigInt(j),P)-pow(g,BigInt(j+m),P));let A=Array.from({length:m},()=>Array(m).fill(0n));for(let j=0;j<m;j++)for(let i=0;i<m;i++){let t=i+j;A[t%m][j]+=t<m?coeff[i]:-coeff[i]};let det=bareiss(A),num=2n*P*((m%2)?-det:det),den=(2n*P)**BigInt(m);if(num%den!==0n||num/den<=0n)throw Error("class formula");let H=num/den;if(val(H,P)!==sum)throw Error("class valuation");counts.exact_class_number++;if(sum)examples.push({p,hminus:String(H),sum,irreg});}
  else if(sum)examples.push({p,sum,irreg});
 }
 return {counts,examples};
}
console.log(JSON.stringify(run(), null, 2));
