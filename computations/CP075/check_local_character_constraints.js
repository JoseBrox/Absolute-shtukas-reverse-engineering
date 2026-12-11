// CP-075. AP148 sparse certificate multipliers credited to C30 (pinned 29089b086).
// Independent local pattern elimination extension; not a global Galois solver.
function auditCharacters() {
 const mod=(a,m)=>((a%m)+m)%m, id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), zero=(n,m)=>Array.from({length:n},()=>Array(m).fill(0));
 const mul=(A,B,m)=>A.map(r=>B[0].map((_,j)=>mod(r.reduce((s,x,i)=>s+x*B[i][j],0),m)));
 const add=(A,B,s,m)=>A.map((r,i)=>r.map((v,j)=>mod(v+s*B[i][j],m)));
 const inv=(x,m)=>{for(let a=1;a<m;a++)if(mod(a*x,m)===1)return a;throw Error("nonunit")};
 const inv2=(g,m)=>{let [[a,b],[c,d]]=g;let q=inv(a*d-b*c,m);return [[d,-b],[-c,a]].map(r=>r.map(x=>mod(q*x,m)))};
 const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r};
 const dual=(g,m)=>{let [[a,b],[c,d]]=inv2(g,m),S=zero(5,5);for(let j=0;j<5;j++)for(let i=0;i<=4-j;i++)for(let l=0;l<=j;l++)S[j][i+l]=mod(S[j][i+l]+choose(4-j,i)*a**(4-j-i)*c**i*choose(j,l)*b**(j-l)*d**l,m);return S};
 const chi=g=>mod(g[0][1]/2,2), r0=g=>mod(Math.floor(g[0][1]/4)+Math.floor((g[1][1]-1)/4),2);
 const check=(v,s)=>{if(!v)throw Error(s)};
 const G=[];for(let a=1;a<8;a+=2)for(let b=0;b<8;b+=2)for(let c=0;c<8;c+=2)for(let d of [1,5])G.push([[a,b],[c,d]]);
 let num=0;for(let g of G)for(let h of G){check(mod(r0(mul(g,h,8))-r0(g)-r0(h),2)===mod((g[0][0]-1+g[1][0]+g[0][1])/2,2)*chi(h),"norm-torsor defect");num++;}
 const cert=[
 [3,0x76,0,[[0,30],[1,40],[3,6],[8,1]],[[0,30],[1,48],[2,40],[3,30],[4,60],[10,63],[12,1],[14,1]]],
 [5,0x8c,1,[[0,25],[1,58],[2,52],[3,46],[4,21],[10,62],[16,1],[18,1]],[[0,57],[1,46],[2,52],[3,42],[4,9],[10,50],[14,1],[18,1],[19,2]]],
 [7,0x8a,0,[[0,8],[1,18],[2,48],[3,28],[4,10],[12,1]],[[0,12],[1,10],[2,8],[3,28],[4,10],[11,1],[14,1],[16,1]]],
 [17,0x0a,0,[[1,50],[2,40],[3,12],[4,2],[11,1],[18,4],[19,4]],[[1,22],[3,20],[4,6],[11,1],[18,4],[19,4]]],
 [43,0x77,0,[[0,14],[1,62],[2,50],[3,54],[4,40],[6,1],[10,3],[14,1],[16,1]],[[0,14],[1,10],[2,2],[3,2],[4,40],[10,3],[16,1]]],
 [0,0x02,0,[[4,2]],null]
 ];
 const U=[-1,2,3,5,7,17,43], vp=(a,p)=>{if(!a)return Infinity;let v=0;while(a%p===0){a/=p;v++}return v};
 const leg=(a,p)=>{let z=1;for(let i=0;i<(p-1)/2;i++)z=mod(z*a,p);check(z===1||z===p-1,"unit");return +(z===p-1)};
 const local=(u,p)=>{if(!p)return [+(u<0)];let [a,b]=p===3?[96,215]:[5,43].includes(p)?[215,96]:[119,215];let t=mod((a/p)*inv(16*b,p),p),v=vp(u,p);return [leg(u/p**v,p)^(v%2*leg(t,p)),v%2]};
 const hilbert=(a,b)=>{let i=vp(a,2),j=vp(b,2),u=a/2**i,v=b/2**j;return mod((u-1)/2*((v-1)/2)+i*(v*v-1)/8+j*(u*u-1)/8,2)};
 function system(p,sw,m){
  let gs,A,rhs=Array(5).fill(0);
  if(p){let B=p===3?[[0,1],[1,0]]:[5,43].includes(p)?[[0,1],[1,-1]]:id(2);B=mul(B,[[1,0],[0,sw]],m);
   gs=[[[p,0],[0,1]],[[1,2],[0,1]]].map(M=>{let g=mul(mul(inv2(B,m),M,m),B,m);if(g[1][1]%4===3)g=g.map(r=>r.map(x=>mod(-x,m)));check(g[1][1]%4===1,"frame");return g});
   let D=dual(gs[0],m),E=dual(gs[1],m),P=id(5),S=zero(5,5);for(let i=0;i<p;i++){S=add(S,P,1,m);P=mul(P,E,m)}let L=add(id(5),P,-1,m),R=add(D,S,-1,m);A=L.map((r,i)=>r.concat(R[i]));
   check(gs.every((g,j)=>chi(g)===local(25585,p)[j]),"mu character");
  }else{gs=[[[m-1,0],[0,1]]];A=add(id(5),dual(gs[0],m),1,m);}
  let n=5*gs.length,at=(j,row)=>Array(5*j).fill(0).concat(row,Array(n-5*j-5).fill(0));
  function constrain(j,row,b,d){A.push(at(j,row).map(x=>mod(x*m/d,m)));rhs.push(mod(b*m/d,m))}
  gs.forEach((g,j)=>{for(let i=0;i<5;i++)constrain(j,id(5)[i],i===3?chi(g):0,2);constrain(j,[1,0,0,0,0],0,8);constrain(j,[0,0,0,0,1],4*chi(g),8);constrain(j,[1,4,6,4,1],0,8)});
  return {gs,A,rhs,n,at,constrain};
 }
 let global=0,constant=0,verified=0;
 for(let [p,mask,c,w1,w3] of cert){
  constant^=c;for(let j=0;j<(p?8:4);j++)if(mask>>j&1)for(let i=0;i<7;i++)global^=local(U[i],p)[j>>2]<<(7*(j%4)+i);
  for(let sw of (p?[1,3]:[1])){
   let {gs,A,rhs,n,at}=system(p,sw,64),l=Array(n).fill(0),C=8*c;
   gs.forEach((g,j)=>[[1,0,0,0,0],[0,0,0,0,1],[0,4,0,0,0],[1,4,6,4,1]].forEach((row,h)=>{if(mask>>(4*j+h)&1){l=l.map((x,i)=>mod(x+4*at(j,row)[i],64));if(h===1)C+=4*chi(g);if(h===3)C+=8*r0(g)}}));
   let w=sw===1?w1:w3;
   for(let j=0;j<n;j++)check(mod(w.reduce((s,[i,v])=>s+v*A[i][j],0),64)===l[j],"certificate column "+p+" "+sw+" "+j);
   check(mod(w.reduce((s,[i,v])=>s+v*rhs[i],0),64)===mod(4*C,64),"certificate constant "+p+" "+sw);verified++;
  }
 }
 let target=0;[-10,1,10,-5].forEach((a,j)=>U.forEach((u,i)=>target^=hilbert(u,a)<<(7*j+i)));
 check(global===target&&constant===1,"global Hilbert relation");
 function solvable(A,b,m){
  A=A.map((row,i)=>row.concat([b[i]]));const n=A[0].length-1,N=A.length;let k=0;
  for(;k<Math.min(n,N);k++){let v=Infinity,bi=-1,bj=-1;for(let i=k;i<N;i++)for(let j=k;j<n;j++)if(vp(A[i][j],2)<v){v=vp(A[i][j],2);bi=i;bj=j;}
   if(!Number.isFinite(v))break;[A[k],A[bi]]=[A[bi],A[k]];for(let i=0;i<N;i++)[A[i][k],A[i][bj]]=[A[i][bj],A[i][k]];
   const d=2**v,unit=inv(A[k][k]/d,m);for(let j=k;j<=n;j++)A[k][j]=mod(unit*A[k][j],m);
   if(A[k][n]%d)return false;
   for(let i=k+1;i<N;i++){const c=A[i][k]/d;check(Number.isInteger(c),"pivot");for(let j=k;j<=n;j++)A[i][j]=mod(A[i][j]-c*A[k][j],m)}
   for(let j=k+1;j<n;j++)A[k][j]=0;
  }
  for(let i=k;i<N;i++)if(A[i][n])return false;return true;
 }
 const parity=x=>{let s=0;for(;x;x&=x-1)s^=1;return s};
 const places=[3,5,7,17,43,0], report=[];
 for(const m of [64,128]){
  const globalRows=[];
  for(const p of places){
   const feasible=new Set(),sizes=[];
   for(const sw of p?[1,3]:[1]){
    let count=0;
    for(let b=0;b<(p?256:16);b++){
     let {gs,A,rhs,constrain}=system(p,sw,m);
     gs.forEach((g,j)=>{let t=b>>(4*j);constrain(j,[1,0,0,0,0],8*(t&1),16);constrain(j,[0,0,0,0,1],4*chi(g)+8*((t>>1)&1),16);constrain(j,[0,1,0,0,0],2*((t>>2)&1),4);constrain(j,[1,4,6,4,1],8*(r0(g)+((t>>3)&1)),16)});
     if(solvable(A,rhs,m)){feasible.add(b);count++;}
    }sizes.push(count);
   }
   check(feasible.size>0,"empty local");
   const f=[...feasible],rows=[];
   for(let mask=1;mask<(p?256:16);mask++){let bit=parity(mask&f[0]);if(f.every(x=>parity(mask&x)===bit)){
    let row=0;for(let j=0;j<(p?8:4);j++)if(mask>>j&1)for(let i=0;i<7;i++)row^=local(U[i],p)[j>>2]<<(7*(j%4)+i);
    globalRows.push(row|(bit<<28));rows.push([mask,bit]);
   }}
   check((rows.length+1)*feasible.size===(p?256:16),"exact affine set");
   report.push({m,p,sizes,union:feasible.size,affineConstraints:rows.length});
  }
  const piv={};for(let row of globalRows){for(let j=27;j>=0;j--)if(row>>j&1){if(piv[j]!==undefined)row^=piv[j];else{piv[j]=row;row=0;break}}check(row===0,"inconsistent global constraints")}
  const decide=t=>{for(let j=27;j>=0;j--)if(t>>j&1){if(piv[j]===undefined)return null;t^=piv[j]}return t>>28&1};
  let d=0;U.forEach((u,i)=>d^=hilbert(u,2)<<(7+i));
  check(decide(target)===1&&decide(d)===null,"global test");
  report.push({m,globalRank:Object.keys(piv).length,bFunctional:decide(target),dFunctional:decide(d),dMask:"0x"+d.toString(16)});
 }
 return {num,verified,global:"0x"+global.toString(16),constant,theta:constant^1,report};
}
console.log(JSON.stringify(auditCharacters(),null,2));
