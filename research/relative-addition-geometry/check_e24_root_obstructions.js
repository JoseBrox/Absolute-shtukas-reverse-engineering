// CP-E24: explicit root-fixed quotient representatives, dyadic inertia cocycle denominators, raw weight-section exponent.
// Local action inputs: AKS32/35, CB72 and RA176. The proof of the global annihilation is in RA185.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m||"check")};
 const comps=(k,n)=>n===1?[[k]]:Array.from({length:k+1},(_,i)=>comps(k-i,n-1).map(a=>[i,...a])).flat();
 const B=comps(4,4), U=B.filter(v=>v.slice(1).filter(x=>x>0).length<=1), R=B.filter(v=>v[2]===0&&v[3]===0);
 const b2=[2,2,0,0];
 const bin=(n,k)=>{let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n+1-i)/BigInt(i);return r};
 const pow=(a,n)=>a**BigInt(n);
 const eq=(v,w)=>v.join()===w.join();
 let checked=0;
 function act(v,chi,s,m,sub=true){const [d,x,y,z]=v,arr=B.map(()=>0n);
 for(let i=0;i<=x;i++)for(let j=0;j<=y;j++)for(let k=0;k<=z;k++){
 let w=[d+x-i+y-j+z-k,i,j,k],ri=B.findIndex(u=>eq(u,w));
 arr[ri]+=pow(chi,d+1)*bin(x,i)*bin(y,j)*bin(z,k)*pow(s[0],x-i)*pow(s[1],y-j)*pow(s[2],z-k);
 }if(sub)arr[B.findIndex(w=>eq(v,w))]-=1n;return arr.map(a=>(a%m+m)%m)}
 function inconsistent(A,b,M){
 const mod=x=>(x%M+M)%M;
 const vp=x=>{if(x===0n)return Number(M.toString(2).length-1);let k=0;while(x%2n===0n){x/=2n;k++}return k};
 const inv=a=>{let b=M,x=1n,y=0n;a=mod(a);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}assert(a===1n,"inverse");return mod(x)};
 let C=A.map((r,i)=>[...r,b[i]].map(mod)),n=A[0].length;
 let steps=0;
 for(let j=0;j<n;j++){
 let p=-1,q=-1,best=vp(0n);
 for(let i=j;i<C.length;i++)for(let h=j;h<n;h++)if(vp(C[i][h])<best){best=vp(C[i][h]);p=i;q=h}
 if(p<0)break;
 [C[j],C[p]]=[C[p],C[j]];for(let r of C)[r[j],r[q]]=[r[q],r[j]];
 let d=1n<<BigInt(best),u=inv(C[j][j]/d);C[j]=C[j].map(x=>mod(x*u));
 for(let i=j+1;i<C.length;i++){assert(C[i][j]%d===0n);let c=C[i][j]/d;C[i]=C[i].map((x,h)=>mod(x-c*C[j][h]))}
 for(let h=j+1;h<n;h++){assert(C[j][h]%d===0n);let c=C[j][h]/d;for(let i=0;i<C.length;i++)C[i][h]=mod(C[i][h]-c*C[i][j])}
 steps++;
 }
 for(let i=0;i<C.length;i++){let d=i<steps?C[i][i]:0n;if((d===0n&&C[i][n]!==0n)||(d!==0n&&C[i][n]%d!==0n))return{pivot:String(d),rhs:String(C[i][n]),steps};}
 return null;
 }
 let results=[];
 for(let p of [2,5]){
 const M=1n<<BigInt(p===2?5:13);
 const gens=p===2?[[-1n,[0n,0n,0n]],[5n,[2n,12n,4n]],[1n,[4n,24n,8n]],[1n,[10n,20n,2n]]]:[[5n,[0n,0n,2n]],[1n,[2n,10n,4n]]];
 // Representatives for both t=3 and t=4 are in J_{<=3}.
 let terms=[[[1,2,0,1],M/4n]];
 if(p===5)terms.push([[2,1,0,1],M/2n]);
 const co=gens.map(([chi,s])=>B.map((_,j)=>terms.reduce((v,[w,a])=>v+a*act(w,chi,s,M)[j],0n)%M));
 const prim=p===2?[[1,3,0,0],3n*M/4n]:null;
 for(let i=0;i<gens.length;i++)for(let j=0;j<B.length;j++){
  const [chi,s]=gens[i],v=B[j];
  if(!R.some(w=>eq(w,v)))assert(co[i][j]===0n,"root valued");
  let cob=prim?prim[1]*act(prim[0],chi,s,M)[j]:0n;
  const want=eq(v,b2)&&i===(p===2?1:0)?M/2n:0n;
  assert((co[i][j]-cob-want)%M===0n,"mod2 representative");checked++;
 }
 // If the Q_div class had an invariant J_div lift, it could be taken at
 // precision M by the bounds on invariants of J. All unknown differences
 // are pure U monomials, in either J_{<=3} or J_{<=4}.
 const A=[],rhs=[];
 for(let i=0;i<gens.length;i++){let [chi,s]=gens[i],cols=U.map(v=>act(v,chi,s,M));
 for(let j=0;j<B.length;j++){A.push(cols.map(v=>v[j]));rhs.push(-co[i][j])}}
 let cert=inconsistent(A,rhs,M);assert(cert,"invariant lift impossible");
 results.push({p,M:String(M),nonlift:cert,rows:A.length,mod2:"B^2 X_*^2",generator:p===2?"chi=5, c_2=1":"Frob_5"});
 }
 // cocycle identity for sum of powers integral even shears
 let polyTests=0;
 for(let k=1;k<=12;k++)for(let n of [2n,4n,6n,10n])for(let j=0;j<=k;j++){
  const num=bin(k,j)*pow(n,j);assert(num%(1n<<BigInt(v2(BigInt(j+1))))===0n,"dyadic integrality");
  for(let m of [3n,5n,7n]) {
   // integral of x^j expansion; multiply by j+1 to check exact identity
   // (exp(mN)-1)/N = sum exp(rN)*(exp(N)-1)/N
   let sum=0n;for(let r=0n;r<m;r++)sum+=(r+1n)**BigInt(j+1)-r**BigInt(j+1);
   assert(sum===m**BigInt(j+1),"telescope");polyTests++;
  }
 }
 function v2(a){let n=0;while(a%2n===0n){n++;a/=2n;}return n}
 // exact normalized finite row section index via residue exponents
 let sectionTests=0;
 for(let p of [2,3,5,7])for(let n=1;n<=5;n++){let M=BigInt(p)**BigInt(n);
 let first=-1;for(let r=0;r<=n;r++){let ok=4n*BigInt(p)**BigInt(r)%M===0n;if(ok&&first<0)first=r}
 assert(first===Math.max(0,n-(p===2?2:0)));sectionTests++;
 }
 return {results,checked,polyTests,sectionTests};
}
console.log(JSON.stringify(run(),null,2));
