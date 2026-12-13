// Exact small-model checks of the common-list and repair interfaces of IR77-U.
// Node.js, no dependencies. Not a test of the external packet or tensor theorem.
function verify(){
 const fail=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,p)=>((a%p)+p)%p;
 const gcd=(a,b)=>{while(b){let c=a%b;a=b;b=c}return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
 const zero=(m,n)=>Array.from({length:m},()=>Array(n).fill(0));
 const mul=(a,b,p)=>a.map(row=>b[0].map((_,j)=>mod(row.reduce((t,x,k)=>t+x*b[k][j],0),p)));
 const add=(a,b,p)=>a.map((row,i)=>row.map((x,j)=>mod(x+b[i][j],p)));
 const sub=(a,b,p)=>a.map((row,i)=>row.map((x,j)=>mod(x-b[i][j],p)));
 const scale=(a,c,p)=>a.map(row=>row.map(x=>mod(c*x,p)));
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const kron=(a,b)=>a.flatMap(ar=>b.map(br=>ar.flatMap(x=>br.map(y=>x*y))));
 const perm=(p)=>{let a=zero(p.length,p.length);p.forEach((v,j)=>a[v][j]=1);return a};
 const invperm=p=>{let a=[];p.forEach((v,j)=>a[v]=j);return a};
 const inverse=(x,p)=>{for(let a=1;a<p;a++)if(mod(a*x,p)===1)return a;throw Error("nonunit")};
 function rank(A,p){let a=A.map(r=>r.map(x=>mod(x,p))),k=0;for(let j=0;j<a[0].length&&k<a.length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j]!==0);if(i<0)continue;[a[i],a[k]]=[a[k],a[i]];let z=inverse(a[k][j],p);a[k]=a[k].map(x=>mod(x*z,p));for(i=k+1;i<a.length;i++){let b=a[i][j];if(b)a[i]=a[i].map((x,h)=>mod(x-b*a[k][h],p));}k++;}return k}
 let state=1234567;const rnd=n=>{state=(1664525*state+1013904223)>>>0;return state%n};
 const shuffle=x=>{x=x.slice();for(let i=x.length-1;i>0;i--){let j=rnd(i+1);[x[i],x[j]]=[x[j],x[i]]}return x};
 const repeat=(list,k)=>list.flatMap(x=>Array(k).fill(x));
 function biject(a,b){let q=new Map();b.forEach((x,i)=>{if(!q.has(x))q.set(x,[]);q.get(x).push(i)});return a.map(x=>{let c=q.get(x);if(!c||!c.length)throw Error("different laws");return c.pop()})}
 let refined=0,repair=0,compositions=0,commonKernel=0;
 // Distinct symbolic labels 0,1 may have the same evaluation. Check exact
 // equal-law permutations on independently repeated/shuffled stage lists.
 for(let a=2;a<=8;a++)for(let r=1;r<=5;r++)for(let s=1;s<=5;s++){
   const syms=Array.from({length:a},(_,i)=>i),A=shuffle(repeat(syms,r)),B=shuffle(repeat(syms,s)),D=lcm(A.length,B.length);
   const aa=repeat(A,D/A.length),bb=repeat(B,D/B.length),p=biject(aa,bb);
   fail(new Set(p).size===D&&p.every((j,i)=>bb[j]===aa[i]),"symbolic refinement");
   fail(syms.every(x=>aa.filter(y=>y===x).length===D/a),"equal fiber");
   refined++;
 }
 // Exact permutation repair at composite precision, including a common
 // scalar which is a nonunit at the assigned prime.  An arbitrary
 // completion of the offset permutation cannot spoil its inverse pairing.
 for(let ell of [3,5,7])for(let n=2;n<=9;n++)for(let r=0;r<7;r++){
   let M=ell**3,p=shuffle(Array.from({length:n},(_,i)=>i)),P=perm(p),Pi=perm(shuffle(p)),Pii=Pi[0].map((_,j)=>Pi.map(row=>row[j]));
   let C=I(n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)C[i][j]+=M*(rnd(7)-3);
   let G=mul(Pii,mul(C,Pi,M),M);
   fail(eq(G,I(n)),"whole-list repair congruence");
   let S=scale(I(n),ell,M),T=mul(S,mul(P,S,M),M),H=mul(S,mul(G,mul(P,S,M),M),M);
   fail(eq(T,H),"cleared common path congruence");repair++;
 }
 // Actual sections splitting a common projection in a small linear model.
 // Verify the exact composition formula and simultaneous common-kernel rank
 // with one literally common first matrix, including arbitrary scalar units.
 const p=17,b=2,v=4;
 const section=(x)=>[[1,0],[0,1],[x%p,(x*x)%p],[(3*x+1)%p,(x+7)%p]];
 const sections=(xs)=>{let z=zero(xs.length*v,xs.length*b);xs.forEach((x,i)=>section(x).forEach((row,j)=>row.forEach((a,k)=>z[i*v+j][i*b+k]=a)));return z};
 const disc=(R,F0,F1)=>sub(mul(kron(R,I(v)),F0,p),mul(F1,kron(R,I(b)),p),p);
 for(let D of [4,6,8,12])for(let t=0;t<16;t++){
   let x=Array.from({length:D},(_,i)=>i%3),p0=shuffle(Array.from({length:D},(_,i)=>i)),P0=perm(p0),y=Array(D);
   p0.forEach((v,i)=>y[v]=x[i]);y[rnd(D)]=rnd(p);
   if(t%2)P0=scale(P0,3,p);
   let F0=sections(x),F1=sections(y),delta0=disc(P0,F0,F1),stack=[];
   for(let label=0;label<5;label++){
      let qi=shuffle(Array.from({length:D},(_,i)=>i)),Q=perm(qi),z=Array(D);qi.forEach((v,i)=>z[v]=y[i]);
      z[rnd(D)]=rnd(p);if(label%2)Q=scale(Q,5,p);
      let F2=sections(z),R=mul(Q,P0,p),E=mul(kron(Q,I(v)),delta0,p),Ep=mul(disc(Q,F1,F2),kron(P0,I(b)),p);
      fail(eq(disc(R,F0,F2),add(E,Ep,p)),"discrepancy identity");
      fail(rank(Ep,p)<=rank(disc(Q,F1,F2),p),"individual bound");
      stack.push(...E);compositions++;
   }
   fail(rank(stack,p)===rank(delta0,p),"simultaneous common quotient");
   commonKernel++;
 }
 return {symbolic_refinements:refined,buffer_and_nonunit_congruences:repair,discrepancy_compositions:compositions,simultaneous_kernel_tests:commonKernel};
}
console.log(JSON.stringify(verify()));
