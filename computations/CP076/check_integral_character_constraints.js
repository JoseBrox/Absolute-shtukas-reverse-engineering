// CP-076: integral necessary character constraints, extending CP-075.
// AP148 and A214 supply the character equations; not a global Galois solver.
function exactLocal(){
 const M=2n**80n,mod=(a,m=M)=>(a%m+m)%m,check=(v,s)=>{if(!v)throw Error(s)};
 const vp=a=>{if(!a)return Infinity;let n=0;while(a%2n===0n){a/=2n;n++}return n};
 const inv=(a,m=M)=>{let b=m,x=1n,y=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}check(a===1n,"nonunit");return mod(x,m)};
 const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j))),zero=(n,m)=>Array.from({length:n},()=>Array(m).fill(0n));
 const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>mod(r.reduce((s,x,i)=>s+x*B[i][j],0n))));
 const add=(A,B,s=1n)=>A.map((r,i)=>r.map((v,j)=>mod(v+s*B[i][j])));
 const inv2=g=>{let [[a,b],[c,d]]=g;let q=inv(a*d-b*c);return [[d,-b],[-c,a]].map(r=>r.map(x=>mod(q*x)))};
 const choose=(n,k)=>{let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
 const dual=g=>{let [[a,b],[c,d]]=inv2(g),S=zero(5,5);for(let j=0;j<5;j++)for(let i=0;i<=4-j;i++)for(let l=0;l<=j;l++)S[j][i+l]=mod(S[j][i+l]+choose(4-j,i)*a**BigInt(4-j-i)*c**BigInt(i)*choose(j,l)*b**BigInt(j-l)*d**BigInt(l));return S};
 const chi=g=>Number(g[0][1]/2n%2n),r0=g=>Number(mod(g[0][1]/4n+(g[1][1]-1n)/4n,2n));
 function system(p,sw,mask){
  let A,gs;
  if(p){
   let B=p===3?[[0n,1n],[1n,0n]]:[5,43].includes(p)?[[0n,1n],[1n,-1n]]:id(2);
   B=mul(B,[[1n,0n],[0n,BigInt(sw)]]);
   gs=[[[BigInt(p),0n],[0n,1n]],[[1n,2n],[0n,1n]]].map(g=>{g=mul(mul(inv2(B),g),B);if(g[1][1]%4n===3n)g=g.map(r=>r.map(x=>mod(-x)));return g});
   let D=dual(gs[0]),E=dual(gs[1]),P=id(5),S=zero(5,5);for(let i=0;i<p;i++){S=add(S,P);P=mul(P,E)}let L=add(id(5),P,-1n),R=add(D,S,-1n);A=L.map((r,i)=>r.concat(R[i]));
  }else{gs=[[[M-1n,0n],[0n,1n]]];A=add(id(5),dual(gs[0])).filter((_,i)=>i%2===0)}
  let rhs=Array(A.length).fill(0n),n=gs.length*5,con=[];
  function constrain(j,row,b,d){con.push([Array(5*j).fill(0n).concat(row.map(BigInt),Array(n-5*j-5).fill(0n)),BigInt(b),BigInt(d)])}
  gs.forEach((g,j)=>{
   for(let i=0;i<5;i++)constrain(j,id(5)[i],i===3?chi(g):0,2);
   let t=mask>>(4*j);
   constrain(j,[1,0,0,0,0],8*(t&1),16);
   constrain(j,[0,0,0,0,1],4*chi(g)+8*((t>>1)&1),16);
   constrain(j,[0,1,0,0,0],2*((t>>2)&1),4);
   constrain(j,[1,4,6,4,1],8*(r0(g)+((t>>3)&1)),16);
  });
  A=A.map(r=>r.concat(Array(con.length).fill(0n)));
  con.forEach(([row,b,d],i)=>{let aux=Array(con.length).fill(0n);aux[i]=d;A.push(row.concat(aux));rhs.push(b)});
  return {A,rhs};
 }
 function eliminate(A,b){
  A=A.map((row,i)=>row.concat([b[i]]).map(x=>mod(x)));const n=A[0].length-1,N=A.length;let maxPiv=0,feasible=true;
  for(let k=0;k<N;k++){
   let v=Infinity,bi=-1,bj=-1;
   for(let i=k;i<N;i++)for(let j=k;j<n;j++)if(vp(A[i][j])<v){v=vp(A[i][j]);bi=i;bj=j;}
   check(v<80,"missing full-row-rank certificate");maxPiv=Math.max(maxPiv,v);
   [A[k],A[bi]]=[A[bi],A[k]];for(let i=0;i<N;i++)[A[i][k],A[i][bj]]=[A[i][bj],A[i][k]];
   const d=2n**BigInt(v),unit=inv(A[k][k]/d);
   for(let j=k;j<=n;j++)A[k][j]=mod(unit*A[k][j]);
   if(A[k][n]%d)feasible=false;
   for(let i=k+1;i<N;i++){check(A[i][k]%d===0n,"pivot");const c=A[i][k]/d;for(let j=k;j<=n;j++)A[i][j]=mod(A[i][j]-c*A[k][j])}
  }
  return {maxPiv,feasible}
 }
 const U=[-1,2,3,5,7,17,43],modn=(x,p)=>(x%p+p)%p;
 const val=(a,p)=>{let v=0;while(a%p===0){a/=p;v++}return v};
 const leg=(a,p)=>{let z=1;for(let i=0;i<(p-1)/2;i++)z=modn(z*a,p);check(z===1||z===p-1,"unit");return +(z===p-1)};
 const local=(u,p)=>{if(!p)return [+(u<0)];let [a,b]=p===3?[96,215]:[5,43].includes(p)?[215,96]:[119,215];let t=modn((a/p)*Number(inv(BigInt(16*b),BigInt(p))),p),v=val(u,p);return [leg(u/p**v,p)^(v%2*leg(t,p)),v%2]};
 const hilbert=(a,b)=>{let i=val(a,2),j=val(b,2),u=a/2**i,v=b/2**j;return modn((u-1)/2*((v-1)/2)+i*(v*v-1)/8+j*(u*u-1)/8,2)};
 const parity=x=>{let s=0;for(;x;x&=x-1)s^=1;return s};
 const report=[],globalRows=[];let total=0;
 for(const p of [3,5,7,17,43,0]){
  const feasible=new Set(),sizes=[];let maxPiv=0;
  for(const sw of p?[1,3]:[1]){
   let count=0;
   for(let b=0;b<(p?256:16);b++){
    let {A,rhs}=system(p,sw,b);let q=eliminate(A,rhs);maxPiv=Math.max(maxPiv,q.maxPiv);total++;if(q.feasible){feasible.add(b);count++}
   }
   sizes.push(count)
  }
  const f=[...feasible];check(f.length>0,"empty set");let rows=0;
  for(let mask=1;mask<(p?256:16);mask++){let bit=parity(mask&f[0]);if(f.every(x=>parity(mask&x)===bit)){
   let row=0;for(let j=0;j<(p?8:4);j++)if(mask>>j&1)for(let i=0;i<7;i++)row^=local(U[i],p)[j>>2]<<(7*(j%4)+i);
   globalRows.push(row|(bit<<28));rows++;
  }}
  check((rows+1)*f.length===(p?256:16),"not affine");
  report.push({p,sizes,union:f.length,maxPiv});
 }
 const piv={};for(let row of globalRows){for(let j=27;j>=0;j--)if(row>>j&1){if(piv[j]!==undefined)row^=piv[j];else{piv[j]=row;row=0;break}}check(row===0,"inconsistent")}
 const decide=t=>{for(let j=27;j>=0;j--)if(t>>j&1){if(piv[j]===undefined)return null;t^=piv[j]}return t>>28&1};
 let target=0,d=0;[-10,1,10,-5].forEach((a,j)=>U.forEach((u,i)=>target^=hilbert(u,a)<<(7*j+i)));U.forEach((u,i)=>d^=hilbert(u,2)<<(7+i));
 check(decide(target)===1&&decide(d)===null,"global parity test");
 return {total,report,rank:Object.keys(piv).length,bCombination:decide(target),d:decide(d)}
}
console.log(JSON.stringify(exactLocal(),null,2));
