// CP-E21: independent finite checks of actual local coordinates (AP63, AP65, A164 inputs), and algebraic model identities.
// This does not compute global Galois cohomology or supported Nygaard comparisons.
function run(){
 const assert=(x,msg="assertion")=>{if(!x)throw Error(msg)};
 const mod=(a,m)=>((a%m)+m)%m;
 function pow(a,n,m){let r=1n;a=mod(a,m);while(n){if(n&1n)r=r*a%m;a=a*a%m;n>>=1n;}return r}
 function inv(a,m){let r=m,s=mod(a,m),u=0n,v=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}assert(r===1n,"nonunit");return mod(u,m)}
 function vp(a,p){if(!a)return Infinity;let r=0;while(a%p===0n){a/=p;r++}return r}
 function bin(n,k){if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n+1-i)/BigInt(i);return a}
 function fall(n,j){let v=1n;for(let i=0;i<j;i++)v*=BigInt(n-i);return v}
 function det(A){if(!A.length)return 1n;if(A.length===1)return A[0][0];return A[0].reduce((z,x,j)=>z+((j%2)?-1n:1n)*x*det(A.slice(1).map(r=>r.filter((_,k)=>j!==k))),0n)}
 function solve(A,b,m){let n=A.length,mat=A.map((r,i)=>[...r,b[i]].map(x=>mod(x,m)));for(let i=0;i<n;i++){let p=mat.findIndex((r,j)=>j>=i&&gcd(r[i],m)===1n);assert(p>=0,"basis pivot");[mat[i],mat[p]]=[mat[p],mat[i]];let u=inv(mat[i][i],m);mat[i]=mat[i].map(x=>mod(x*u,m));for(let j=0;j<n;j++)if(j!==i){let a=mat[j][i];mat[j]=mat[j].map((x,k)=>mod(x-a*mat[i][k],m))}}return mat.map(r=>r[n])}
 function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
 function sigma(n,k){let a=0n;for(let d=1;d<=n;d++)if(n%d===0)a+=BigInt(d)**BigInt(k);return a}
 const out=[];let checks=0;
 for(const [P,a,c] of [[7,119,215],[17,119,215],[43,215,96]]){
  const p=BigInt(P),N=20,M=p**BigInt(N),k=4,D=4;
  const num=BigInt(c)**p-(BigInt(c)-BigInt(a))**p,den=BigInt(c)**p;
  assert(vp(num,p)===2&&den%p!==0n);
  let u=mod((num/p**2n)*inv(16n*den,M),M),z=u;
  function f(t){let x=1n;for(let j=1;2*(2*j-1)<N;j++){x=x*(1n+pow(t,BigInt(2*j),M))%M;x=x*inv(1n+pow(t,BigInt(2*j-1),M),M)%M}return x}
  for(let i=0;i<N+2;i++)z=u*inv(pow(f(p*p*z),8n,M),M)%M;
  assert(z===u*inv(pow(f(p*p*z),8n,M),M)%M);
  let t=p*p*z; // modulo p^N suffices for the series
  const etaPow=pow(pow(z*z,p-1n,M),inv(4n,p**BigInt(N)),M); // principal unit fourth root
  const S=Array.from({length:4},(_,j)=>Array.from({length:4},(_,i)=>{
    let n=BigInt(i+1);
    let b=(j%2===0?-1n:1n)*fall(3,j)*pow(BigInt(D)*inv(n,M),BigInt(j),M);
    if(i===0&&P<8)b+=(j%2===0?-1n:1n)*fall(3,j)*BigInt(D)**BigInt(j)*p**BigInt(P-2-j)*etaPow;
    return mod(b,M)
  }));
  function series(j,even){let s=0n;for(let n=1;n<=2*N+12;n++){
    if(!even&&n%2===0)continue;
    let r=n,e=0;while(r%2===0){r/=2;e++}
    let nn=even?r:n,v=vp(BigInt(nn),p),ex=(even?4:2)*n-(j+1)*v;
    if(ex>=N)continue;
    let unit=BigInt(nn)/p**BigInt(v);
    let cf=even?2n**BigInt(e*(4-j))*sigma(r,5):sigma(n,5);
    s=mod(s+cf*p**BigInt(ex)*pow(z,BigInt((even?2:1)*n),M)*inv(pow(unit,BigInt(j+1),M),M),M);
  }return s}
  const X=[],Z=[];
  for(let j=0;j<4;j++){let g=(-2n)**BigInt(j)*fall(4,j);X.push(mod(BigInt(4-j)*(-16n)*g*series(j,false),M));Z.push(mod(BigInt(4-j)*48n*g*2n**BigInt(3-j)*series(j,true),M))}
  const B=[0n,0n,0n,p**4n];
  let L=[X,Z,B].map(v=>solve(S,v,M).map((w,j)=>{assert(w%p**BigInt(j+1)===0n,"integral coords");return w/p**BigInt(j+1)}));
  const A=L[0].map((_,i)=>L.map(v=>v[i]));
  let w2=Infinity,w3=Infinity;
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){w2=Math.min(w2,vp(det([A[i].slice(0,2),A[j].slice(0,2)]),p));for(let k=j+1;k<4;k++)w3=Math.min(w3,vp(det([A[i],A[j],A[k]]),p));}
  assert(w2===0&&w3===1,"second lift wedge valuations");
  checks+=6+4;out.push({p:P,depth:2,wedge2:w2,wedge3:w3,delta:w3-w2});
 }
 // Finite differences: each monomial of degree at most k disappears.
 let difference=0;
 for(let k=1;k<=12;k++)for(let j=0;j<=k;j++)for(let start=-5;start<=5;start++){
   let x=0n;for(let m=0;m<=k+1;m++)x+=(-1n)**BigInt(k+1-m)*bin(k+1,m)*BigInt(m+start)**BigInt(j);
   assert(x===0n);difference++;
 }
 // Boundary top carry for primitive triples: exact relation of the three cyclic differences.
 let marked=0;
 for(let c=2;c<=160;c++)for(let a=1;a<c;a++){
  let b=c-a;if(gcd(BigInt(a),BigInt(b))!==1n)continue;
  const n=[a,b,-c].map(BigInt),xi=[[0n,1n,-1n],[-1n,0n,1n],[1n,-1n,0n]];
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){
   let w=xi[j].map((v,k)=>n[i]*v-n[j]*xi[i][k]);
   assert(w.every((v,k)=>v===xi[j][i]*n[k]));marked++;
  }
 }
 // Graded tensor-product multiplication carry, and wrap on actual Kummer components.
 let carries=0,wraps=0;
 for(let N=2;N<=20;N++){
  for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let c=0;c<N;c++){
   assert(Math.floor((a+b)/N)+Math.floor(((a+b)%N+c)/N)===Math.floor((b+c)/N)+Math.floor((a+(b+c)%N)/N));carries++;
  }
  for(let e=0;e<N;e++)for(let v=0;v<N;v++)for(let w=0;w<N;w++)for(let j=0;j<N;j++){
   let s=(e*v*j)%N,t=(e*w*j)%N,r=(e*((v+w)%N)*j)%N;
   assert((s+t-r)%N===0&&s+t-r>=0&&s+t-r<=N);wraps++;
  }
 }
 return {local:out,local_minors:checks,difference,marked,carries,wraps,total:checks+difference+marked+carries+wraps};
}
console.log(JSON.stringify(run(),null,2));
