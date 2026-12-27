const assert=(x,m)=>{if(!x)throw Error(m)};
const pow=(p,n)=>p**BigInt(n);
const mod=(a,n)=>(a%n+n)%n;
const inv=(x,m)=>{let a=x,b=m,s=1n,t=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[s,t]=[t,s-q*t];}assert(a===1n,"not a unit");return mod(s,m)};
const crt=(N)=>{const a=pow(2n,N),b=pow(7n,N),M=a*b;return [a,b,M,mod(b*inv(b,a),M),mod(a*inv(a,b),M)]};
let crtWindows=0,crtTransitions=0,paidCoefficients=0,guards=0,nativeEdges=0,wholeRight=0,gramChecks=0;
const dot=(u,v)=>u.reduce((a,t,i)=>a+t*v[i],0n);
const unit=(i,n)=>Array.from({length:n},(_,j)=>BigInt(i===j));
const add=(a,b)=>a.map((x,j)=>x+b[j]);
const sc=(k,a)=>a.map(x=>k*x);
const eq=(a,b)=>a.every((x,j)=>x===b[j]);
const RAW=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const b1=[1n,2n,0n],b2=[1n,1n,1n],b3=[1n,0n,3n];
for(let N=1;N<=24;N++){
 const [a,b,M,e2,e7]=crt(N);
 assert(mod(e2,a)===1n&&mod(e2,b)===0n&&mod(e7,a)===0n&&mod(e7,b)===1n,"same scalar CRT");
 assert(mod(e2*e2-e2,M)===0n&&mod(e7*e7-e7,M)===0n&&mod(e2*e7,M)===0n&&mod(e2+e7,M)===1n,"orthogonal coefficient idempotents");
 assert(mod(3n*inv(3n,M),M)===1n,"original paid scalar at the common two-prime cap");crtWindows++;
 for(let h=1;h<=N;h++){
  const [aa,bb,m,f2,f7]=crt(h);
  assert(M%m===0n&&aa*bb===m&&mod(e2,m)===f2&&mod(e7,m)===f7,"same symbols under genuine cap transition");
  const xi=[-3n,2n,1n],i=[1n,2n,0n],orig=sc(3n,i);
  assert(mod(dot(xi,i),m)===1n&&dot(xi,orig)===3n,"literal xi/i and its paid coefficient only");
  for(const p of [2n,7n]){let q=pow(p,h);assert(mod(3n*inv(3n,q),q)===1n,"keep 3 unit without requiring 2 unit");paidCoefficients++;}
  crtTransitions++;
 }
}
assert(dot(RAW[1],b1)===2n&&dot(RAW[1],b2)===1n&&dot(RAW[1],RAW[1])===1n,"literal filler coefficients");
assert(dot(RAW[2],b2)===1n&&dot(RAW[2],b3)===3n&&dot(RAW[2],RAW[2])===1n&&dot(RAW[0],RAW[0])===1n,"literal slot2 and left1 pivot");
for(const q of [4n,49n,196n]){
 const S=unit(0,4),alpha=unit(1,4),gamma=unit(2,4),v=unit(3,4);
 // The coefficient check is DJ (8),(9), separately on genuine I,J,K_0 rows.
 const AI=add(S,sc(3n,alpha)),EKI=add(S,sc(2n,alpha));
 const CJ=add(S,sc(3n,gamma)),EKJ=sc(-1n,gamma);
 assert(eq(sc(3n,EKI),add(S,sc(2n,AI)))&&eq(sc(3n,EKJ),add(S,sc(-1n,CJ))),"integer-only I/J recipe");
 assert(sc(3n,v).map(x=>mod(x,q))[3]===mod(3n,q),"actual K0 paid row");guards+=3;
}
// Exact legal native reference parameters r=16, omega=1, lambda=1/16, eta=1/512.
// Common scaled numerator 65536*n, holding one theta across every genuine head.
for(let j=2;j<=6;j++)for(let k=j;k<=j+2;k++){
 const m=pow(3n,j),n=pow(3n,k),step=n/m,unit=65536n*n;
 const special1=4n*n/9n,special2=5n*n/9n;
 assert(special1%step===0n&&special2%step===0n,"both original special leaf addresses");
 for(let i=0n;i<n;i++){
  const u=(i/step)*step,v=u+step;
  assert(u<=i&&i+1n<=v,"coarse/fine same edge");
  for(let o=-2n;o<=2n;o++){
   const theta=o*8n*n,a=s=>-24n*unit+65536n*s-theta,b=s=>24n*unit+65536n*s+theta;
   const f=s=>-16n*unit+4096n*s+theta,e=s=>16n*unit-4096n*s-theta;
   assert(a(v)>=a(i+1n)&&b(u)<=b(i)&&f(u)<=f(i)&&e(u)>=e(i),"literal zero and terminal inequalities");
   nativeEdges++;
  }
 }
 for(let o=-2n;o<=2n;o++){
   const theta=o*8n*n,a=s=>-24n*unit+65536n*s-theta,b=s=>24n*unit+65536n*s+theta;
   const f=s=>-16n*unit+4096n*s+theta,e=s=>16n*unit-4096n*s-theta;
   const fThin=-(unit/32n)+theta,eThin=unit/32n-theta;
   assert(a(n)<b(0n)&&b(0n)<b(special2)&&b(special2)<b(n)&&f(n)<fThin&&fThin<eThin&&eThin<e(n),"absolute full B_R and genuine thin terminal");
   wholeRight++;
 }
}
function det(A){
 let old=1n;
 for(let k=0;k<A.length-1;k++){
  const p=A[k][k];assert(p!==0n,"Gram positive pivot");
  for(let i=k+1;i<A.length;i++){
   for(let j=k+1;j<A.length;j++){
    const x=A[i][j]*p-A[i][k]*A[k][j];assert(x%old===0n,"Bareiss exact");A[i][j]=x/old;
   }
   A[i][k]=0n;
  }
  old=p;
 }
 return A.at(-1).at(-1);
}
for(let g=0;g<=16;g++)for(let b=0;b<=1;b++){
 // EQ compiler for the actual earlier B_R read of the unchanged thin T.
 const cols=6+g;const u=i=>unit(i,cols);const m=(a,b)=>add(a,sc(-1n,b));
 const A=[m(u(0),u(1)),m(u(2),u(3)),m(m(m(u(0),u(2)),u(4)),u(5))];
 for(let j=0;j<g;j++)A.push(m(u(0),u(6+j)));
 if(b)A.push(u(2));
 const G=A.map((x,i)=>A.map((y,j)=>dot(x,y)+BigInt(i===j)));
 assert(det(G)===pow(2n,g)*BigInt(b?17*g+61:11*g+39),"exact fixed-format right guard charge");
 gramChecks++;
}
console.log(JSON.stringify({crtWindows,crtTransitions,paidCoefficients,guards,nativeEdges,wholeRight,gramChecks},null,2));
