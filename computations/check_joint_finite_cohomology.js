// Exact finite-cohomology linear algebra for A119/A129. Requires certified finite Galois action and cocycles; no local splitting-field constructor.
// p is prime, N,C are safe integer exponents, coefficients BigInt-compatible. The torsionBound input must be an actual cyclotomic value (or congruent sufficiently deeply).
// Run: node computations/check_joint_finite_cohomology.js
function mod(a,m){a%=m;return a<0n?a+m:a;}

function vp(a,p,cap){if(a===0n)return cap;let v=0;while(v<cap&&a%p===0n){a/=p;v++;}return v;}

function inverse(a,m){let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y];}if(a!==1n)throw Error("nonunit");return mod(x,m);}

function matvec(A,x,m){return A.map(row=>mod(row.reduce((s,a,j)=>s+a*x[j],0n),m));}

function solveMod(A,b,p,N){
 p=BigInt(p);const m=p**BigInt(N), R=A.length, C=A[0]?.length??0;
 if(p<2n||N<1||R===0||A.some(row=>row.length!==C)||b.length!==R)throw Error("bad matrix or modulus; p must be prime");
 const M=A.map(row=>row.map(a=>mod(BigInt(a),m))), v=b.map(a=>mod(BigInt(a),m));
 const L=Array.from({length:R},(_,i)=>Array.from({length:R},(_,j)=>i===j?1n:0n));
 const T=Array.from({length:C},(_,i)=>Array.from({length:C},(_,j)=>i===j?1n:0n));
 function rowAdd(i,j,q){for(let c=0;c<C;c++)M[i][c]=mod(M[i][c]+q*M[j][c],m);v[i]=mod(v[i]+q*v[j],m);for(let c=0;c<R;c++)L[i][c]=mod(L[i][c]+q*L[j][c],m);}
 function rowScale(i,q){M[i]=M[i].map(x=>mod(q*x,m));v[i]=mod(q*v[i],m);L[i]=L[i].map(x=>mod(q*x,m));}
 function colAdd(i,j,q){for(let t=0;t<R;t++)M[t][i]=mod(M[t][i]+q*M[t][j],m);for(let t=0;t<C;t++)T[t][i]=mod(T[t][i]+q*T[t][j],m);}
 let k=0;
 while(k<Math.min(R,C)){
  let a=N,ii=-1,jj=-1;
  for(let i=k;i<R;i++)for(let j=k;j<C;j++){const w=vp(M[i][j],p,N);if(w<a){a=w;ii=i;jj=j;}}
  if(ii<0)break;
  [M[ii],M[k]]=[M[k],M[ii]];[v[ii],v[k]]=[v[k],v[ii]];[L[ii],L[k]]=[L[k],L[ii]];
  for(const row of M)[row[jj],row[k]]=[row[k],row[jj]];for(const row of T)[row[jj],row[k]]=[row[k],row[jj]];
  const d=p**BigInt(a);rowScale(k,inverse(M[k][k]/d,m));
  for(let i=k+1;i<R;i++)rowAdd(i,k,-M[i][k]/d);
  for(let j=k+1;j<C;j++)colAdd(j,k,-M[k][j]/d);
  k++;
 }
 const x=Array(C).fill(0n);
 for(let i=0;i<R;i++){
  const d=i<k?M[i][i]:m;
  if(v[i]%d!==0n){return {ok:false,certificate:L[i].map(a=>mod(a*(m/d),m))};}
  if(i<k)x[i]=v[i]/d;
 }
 return {ok:true,solution:matvec(T,x,m)};
}

function classTest(p,N,C,actions,cocycles,relation=null){
 p=BigInt(p);if(!actions.length||actions.length!==cocycles.length||N<1||C<0)throw Error("bad data");
 const r=actions[0].length, scale=p**BigInt(C), A=[],b=[];
 for(let g=0;g<actions.length;g++){
  if(actions[g].length!==r||cocycles[g].length!==r||actions[g].some(row=>row.length!==r)||(relation&&relation[g].length!==r))throw Error("bad dimension");
  for(let i=0;i<r;i++){const row=actions[g][i].map((x,j)=>BigInt(x)-(i===j?1n:0n));if(relation)row.push(scale*BigInt(relation[g][i]));A.push(row);b.push(scale*BigInt(cocycles[g][i]));}
 }
 const result=solveMod(A,b,p,N+C);
 return {...result, matrix:A,rhs:b, modulus:p**BigInt(N+C)};
}

function jointTest(p,B,s,C,actions,H,Z){
 if(B===0)return {ok:true,lambda:0n};if(B<0||s<0)throw Error("clear denominators and supply nonnegative integral order");
 p=BigInt(p);const r=classTest(p,B+s,C,actions,Z.map(row=>row.map(x=>p**BigInt(s)*BigInt(x))),H);
 if(r.ok)r.lambda=mod(r.solution.at(-1),p**BigInt(B));
 return r;
}

function torsionBound(p,k,chi){p=BigInt(p);chi=BigInt(chi);let C=0;for(let j=1;j<=k+1;j++){let a=chi**BigInt(j)-1n;if(a===0n)throw Error("finite-order cyclotomic value");let v=0;while(a%p===0n){a/=p;v++;}C+=v;}return C;}

function corestrict(mul,actions,H,cH,m){
 m=BigInt(m);const n=mul.length,r=actions[0].length,rep=[],lookup=Array(n), hs=Array(n);
 // Identity is index 0; H is a subgroup. The input uses left cosets tH.
 if(!H.includes(0))throw Error("missing identity");
 for(let t=0;t<n;t++)if(lookup[t]===undefined){rep.push(t);for(let j=0;j<H.length;j++){let a=mul[t][H[j]];if(lookup[a]!==undefined)throw Error("bad cosets");lookup[a]=t;hs[a]=j;}}
 return Array.from({length:n},(_,g)=>{const v=Array(r).fill(0n);for(const t of rep){const a=mul[g][t],w=matvec(actions[lookup[a]],cH[hs[a]],m);for(let j=0;j<r;j++)v[j]=mod(v[j]+w[j],m);}return v;});
}

function verify(A,b,p,N,res){
 const m=BigInt(p)**BigInt(N);if(res.ok)return matvec(A,res.solution,m).every((x,i)=>x===mod(b[i],m));
 const y=res.certificate;return A[0].every((_,j)=>mod(A.reduce((s,row,i)=>s+y[i]*row[j],0n),m)===0n)&&mod(b.reduce((s,x,i)=>s+y[i]*x,0n),m)!==0n;
}

function brute(A,b,p,N){const m=BigInt(p)**BigInt(N),r=A[0].length,x=Array(r).fill(0n);for(let t=0n;t<m**BigInt(r);t++){let a=t;for(let j=0;j<r;j++){x[j]=a%m;a/=m;}if(matvec(A,x,m).every((u,i)=>u===mod(b[i],m)))return true;}return false;}

function selftest(){
 let seed=1234567n;function draw(m){seed=(1103515245n*seed+12345n)%2147483648n;return seed%m;}
 let matrices=0,classes=0,joints=0,transfers=0;
 for(const p of [2n,3n,5n])for(let N=1;N<=3;N++)for(let n=0;n<100;n++){
  let m=p**BigInt(N),r=1+n%3,c=1+(n%2),A=Array.from({length:r},()=>Array.from({length:c},()=>draw(m))),b=Array.from({length:r},()=>draw(m));
  let out=solveMod(A,b,p,N);if(!verify(A,b,p,N,out)||out.ok!==brute(A,b,p,N))throw Error("matrix check");matrices++;
 }
 // Cyclic diagonal action of an infinite procyclic pro-p group, rank one:
 // v_p(A-1)=C, every integral cocycle is torsion in rational H^1.
 for(const p of [2n,3n,5n])for(let C=0;C<=3;C++)for(let N=1;N<=3;N++)for(let c=0n;c<p**BigInt(N)&&c<40n;c++){
  const A=[[[1n+p**BigInt(C)]]],out=classTest(p,N,C,A,[[c]]);
  if(!out.ok||!verify(out.matrix,out.rhs,p,N+C,out))throw Error("torsion check");classes++;
 }
 // Free-cohomology toy action with two independent evaluation directions.
 for(const p of [2n,3n,5n])for(let s=0;s<3;s++)for(let B=1;B<=3;B++)for(let i=0;i<30;i++){
  const m=p**BigInt(B+s),h=[p**BigInt(s),0n],z=[draw(m),draw(m)];
  const out=jointTest(p,B,s,0,[[[1n,0n],[0n,1n]]],[h],[z]);
  if(out.ok!==(z[1]%p**BigInt(B)===0n)||!verify(out.matrix,out.rhs,p,B+s,out))throw Error("joint check");joints++;
 }
 // Transfer in cyclic groups with trivial coefficients, compare classical transfer formula.
 for(let n=1;n<=12;n++)for(let d=1;d<=n;d++)if(n%d===0){
  const m=12n,mul=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>(i+j)%n)),H=Array.from({length:n/d},(_,i)=>i*d),A=Array.from({length:n},()=>[[1n]]);
  for(let c=0n;c<m;c++)if(c*BigInt(n/d)%m===0n){const cc=H.map((_,j)=>[mod(c*BigInt(j),m)]),v=corestrict(mul,A,H,cc,m);if(v.some((a,g)=>a[0]!==mod(c*BigInt(g),m)))throw Error("transfer");transfers++;}
 }
 return {matrices,classes,joints,transfers};
}

if (require.main === module) console.log(JSON.stringify(selftest()));
module.exports={solveMod,classTest,jointTest,torsionBound,corestrict,verify};
