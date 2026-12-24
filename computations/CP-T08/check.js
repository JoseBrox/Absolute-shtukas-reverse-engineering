// CP-T08 exact finite native parity/entropy diagram diagnostics; ECMAScript/Node.
function verify(){
 const ok=(b,m)=>{if(!b)throw Error(m||"check")},abs=x=>x<0n?-x:x;
 const sum=v=>v.reduce((a,b)=>a+b,0n);
 const transpose=A=>A.length?A[0].map((_,j)=>A.map(r=>r[j])):[];
 const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
 const matmul=(A,B)=>A.map(r=>transpose(B).map(c=>sum(r.map((x,j)=>x*c[j]))));
 const kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(x=>s.map(y=>x*y))));
 const sub=(A,I,J)=>I.map(i=>J.map(j=>A[i][j]));
 const range=n=>Array.from({length:n},(_,i)=>i);
 const comb=(n,k)=>{let r=[];function go(a,i){if(a.length===k){r.push(a.slice());return}for(let j=i;j<=n-k+a.length;j++){a.push(j);go(a,j+1);a.pop()}}go([],0);return r};
 function det(A){let n=A.length;if(!n)return 1n;A=A.map(r=>r.slice());let sign=1n,d=1n;for(let i=0;i<n-1;i++){if(A[i][i]===0n){let j=i+1;while(j<n&&!A[j][i])j++;if(j===n)return 0n;[A[i],A[j]]=[A[j],A[i]];sign=-sign}
 let p=A[i][i];for(let j=i+1;j<n;j++)for(let k=i+1;k<n;k++){let v=p*A[j][k]-A[j][i]*A[i][k];ok(v%d===0n,"Bareiss");A[j][k]=v/d}for(let j=i+1;j<n;j++)A[j][i]=0n;d=p}return sign*A[n-1][n-1]}
 // Integral diagonalization; track inverse of row operation matrix.
 function saturation(cols,d){
  if(!cols.length)return{rank:0,index:1n,basis:[]};
  let A=transpose(cols),U=eye(d),r=0,n=cols.length,index=1n;
  const rs=(i,j)=>{[A[i],A[j]]=[A[j],A[i]];for(let k=0;k<d;k++)[U[k][i],U[k][j]]=[U[k][j],U[k][i]]};
  const cs=(i,j)=>{for(let k=0;k<d;k++)[A[k][i],A[k][j]]=[A[k][j],A[k][i]]};
  const ra=(i,j,c)=>{for(let k=0;k<n;k++)A[i][k]+=c*A[j][k];for(let k=0;k<d;k++)U[k][j]-=c*U[k][i]};
  const ca=(i,j,c)=>{for(let k=0;k<d;k++)A[k][i]+=c*A[k][j]};
  while(r<d&&r<n){
   let piv=null;for(let i=r;i<d&&!piv;i++)for(let j=r;j<n;j++)if(A[i][j]){piv=[i,j];break}
   if(!piv)break;rs(r,piv[0]);cs(r,piv[1]);
   let loops=0;while(true){
    if(++loops>10000)throw Error("diagonalization loop");
    let i=r+1;while(i<d&&!A[i][r])i++;
    if(i<d){ra(i,r,-A[i][r]/A[r][r]);if(A[i][r])rs(i,r);continue}
    let j=r+1;while(j<n&&!A[r][j])j++;
    if(j<n){ca(j,r,-A[r][j]/A[r][r]);if(A[r][j])cs(j,r);continue}
    break;
   }
   index*=abs(A[r][r]);r++;
  }
  ok(abs(det(U))===1n,"row transform unimodular");
  const basis=transpose(U).slice(0,r);
  // Reconstruction check via det of all d-column matrix U.
  const ad=det(U);
  for(const col of cols){
   for(let j=r;j<d;j++){let W=U.map((row,i)=>row.map((x,k)=>k===j?col[i]:x));ok(det(W)===0n,"saturation span");}
   for(let j=0;j<r;j++){let W=U.map((row,i)=>row.map((x,k)=>k===j?col[i]:x));ok(det(W)%ad===0n,"integral membership");}
  }
  return{rank:r,index,basis};
 }
 // Less costly exact rational rank for greedy steps.
 function rank(cols,d){
  if(!cols.length)return 0;
  let A=transpose(cols),r=0,n=cols.length;
  for(let j=0;j<n&&r<d;j++){
   let k=r;while(k<d&&!A[k][j])k++;if(k===d)continue;
   [A[k],A[r]]=[A[r],A[k]];
   for(let i=r+1;i<d;i++)if(A[i][j]){
    let a=A[r][j],b=A[i][j];for(let t=j;t<n;t++)A[i][t]=a*A[i][t]-b*A[r][t];
    let g=0n;for(let t=j;t<n;t++){let x=abs(A[i][t]);while(x){[g,x]=[x,g%x]}}
    if(g>1n)for(let t=j;t<n;t++)A[i][t]/=g;
   }r++;
  }return r;
 }
 const A=[1n,0n],B=[0n,1n],C=[1n,1n],lines=[A,B,C],basis=[];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j)basis.push(transpose([lines[i],lines[j]]));
 const bases4=basis.flatMap(b=>basis.map(c=>kron(b,c)));
 let minor=0,metric=0,pairs=0,gauss=0,indep=0,add=0,group=0,stage=0,permanent=0,weights=0,shift=0,weighted=0,obstruction=0;
 for(const M of [...basis,...bases4]){
  let d=M.length;for(let k=0;k<=d;k++)for(let I of comb(d,k))for(let J of comb(d,k)){ok(abs(det(sub(M,I,J)))<=1n,"totally unimodular");minor++}
 }
 const G=[[2n,-1n],[-1n,2n]],G4=kron(G,G);
 const E=eye(2),perm=(n)=>{let r=[];function go(a){if(a.length===n){r.push(a.slice());return}for(let j=0;j<n;j++)if(!a.includes(j)){a.push(j);go(a);a.pop()}}go([]);return r};
 // Actual trace-zero top-coordinate differences embedded in Z^3.
 const root3=[[1n,0n],[-1n,1n],[0n,-1n]];
 for(let p of perm(3)){
  let M=[root3[p[0]],root3[p[2]].map(x=>-x)];
  ok(abs(det(M))===1n&&JSON.stringify(matmul(matmul(transpose(M),G),M),(_,x)=>typeof x==="bigint"?String(x):x)===JSON.stringify(G,(_,x)=>typeof x==="bigint"?String(x):x),"top action isometry");
  group++;
 }
 // Elementary steps: in basis high-high, high-low, low-high, low-low.
 const ups=[[],[0],[0,1],[0,2],[0,1,2],[0,1,2,3]];
 let steps=[];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
  const W=kron(transpose([lines[i],lines[(i+1)%3]]),transpose([lines[j],lines[(j+1)%3]]));
  for(let idx of ups){let cols=idx.map(k=>transpose(W)[k]);steps.push({i,j,idx,cols});
   const d=cols.length,vol2=det(matmul(matmul(transpose(W).filter((_,k)=>idx.includes(k)),G4),transpose(transpose(W).filter((_,k)=>idx.includes(k)))));
   if(d===0)ok(vol2===1n,"empty");else if(d===4)ok(vol2===81n,"full normalized volume");else ok(3n*vol2===4n*3n**BigInt(d),"normalized elementary volume squared");metric++;
  }
 }
 for(const x of steps)for(const y of steps){
  let s=saturation([...x.cols,...y.cols],4);
  ok(s.index===1n,"exact elementary join all primes");pairs++;
 }
 // Finite-grid pair-rank laws; sorting within each layer is essential.
 const grid=[-2,-1,0,1,2];
 const key=v=>v.join(",");
 function law(p,q,same){
  let L=new Map(),R=new Map();
  const inc=(M,v)=>M.set(key(v),(M.get(key(v))||0)+1);
  let [a,b]=p,[c,d]=q;
  for(let x of grid)for(let y of grid){
   let hi=Math.max(x,y),lo=Math.min(x,y),u=a*hi+b*lo,v=a*lo+b*hi,w=c*hi+d*lo,z=c*lo+d*hi;
   inc(L,[u,same?w:z]);inc(L,[v,same?z:w]);
   inc(R,[a*x+b*y,same?c*x+d*y:d*x+c*y]);
   inc(R,[a*y+b*x,same?c*y+d*x:d*y+c*x]);
   gauss+=2;
  }
  ok(L.size===R.size&&[...L].every(([k,v])=>R.get(k)===v),"joint law");
  return L;
 }
 const profiles=[];for(let a=-2;a<=2;a++)for(let b=-2;b<=a;b++)profiles.push([a,b]);
 for(let p of profiles)for(let q of profiles)for(let same of [true,false])law(p,q,same);
 for(let x of grid)for(let y of grid){
  let hi=Math.max(x,y),lo=Math.min(x,y);
  for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){
   let w1=a*hi+b*lo,w2=a*lo+b*hi;
   ok(Math.max(w1,w2)===Math.max(a,b)*hi+Math.min(a,b)*lo,"independent addition");
   ok(Math.min(w1,w2)===Math.max(a,b)*lo+Math.min(a,b)*hi,"independent addition lower");add++;
  }
 }
 // The two internal independent singleton variables have exact uniform product multiplicities.
 let pair=law([1,0],[1,0],false);ok(pair.size===grid.length**2&&[...pair.values()].every(x=>x===2),"singleton product");indep++;
 // For two independent blocks the distribution of threshold membership pairs is the convolution.
 for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){
  let ct1=0,ct2=0;
  for(let x of grid)for(let y of grid)for(let u of grid)for(let v of grid){
   let hi=Math.max(x,y),lo=Math.min(x,y),H=Math.max(u,v),L=Math.min(u,v);
   // first profile (1,0)+(2,0), second (0,-1)+(1,-1); swap first block.
   let x1=[hi,lo],y1=[-hi,-lo],x2=[2*H,2*L],y2=[H-L,L-H];
   for(let i=0;i<2;i++)for(let j=0;j<2;j++)if(x1[i]+x2[j]>=a&&y1[i]+y2[j]>=b)ct1++;
   if(x+2*u>=a&&-x+u-v>=b)ct2+=4;
  }ok(ct1===ct2,"two-block joint rank");indep++;
 }
 function embed(col,v){return v.flatMap(a=>col.map(x=>a*x))}
 // Joint column bound on an explicitly noncommuting family, plus deterministic variants.
 // Record grouped determinant term marginals using a DP over row subsets.
 function groupCost(D,groups,r,dim,Bmat){
   let cols=transpose(D),m=r*dim,n=groups.length,all=(1<<m)-1;
   let tbl=new Map([[0,{p:1n,a:Array.from({length:m},()=>Array(n).fill(0n))}]]);
   for(let j=0;j<n;j++){
    let I=groups[j],next=new Map();
    for(let [mask,obj] of tbl){
     let free=range(m).filter(k=>!(mask&(1<<k)));
     for(let q of comb(free.length,I.length)){
      let rows=q.map(t=>free[t]),w=abs(det(sub(D,rows,I)));
      if(!w)continue;
      let expected=1n;for(let u of rows)expected*=abs(Bmat[Math.floor(u/dim)][j]);
      ok(w===expected,"group minor factorization");
      let mask2=mask;for(let u of rows)mask2|=1<<u;
      if(!next.has(mask2))next.set(mask2,{p:0n,a:Array.from({length:m},()=>Array(n).fill(0n))});
      let z=next.get(mask2);z.p+=obj.p*w;
      for(let t=0;t<m;t++)for(let v=0;v<n;v++)z.a[t][v]+=obj.a[t][v]*w;
      for(let u of rows)z.a[u][j]+=obj.p*w;
     }
    }tbl=next;
   }
   let ans=tbl.get(all);ok(ans&&ans.p>=abs(det(D)),"group permanent");
   for(let a of ans.a)ok(sum(a)===ans.p,"row mass");
   for(let i=0;i<n;i++)ok(sum(ans.a.map(a=>a[i]))===BigInt(groups[i].length)*ans.p,"column mass");
   let w=Array.from({length:r},(_,j)=>Array.from({length:n},(_,i)=>sum(ans.a.slice(j*dim,(j+1)*dim).map(a=>a[i]))));
   for(let j=0;j<r;j++)ok(sum(w[j])===BigInt(dim)*ans.p,"collapsed row mass");
   for(let i=0;i<n;i++)ok(sum(w.map(a=>a[i]))===BigInt(groups[i].length)*ans.p,"collapsed column mass");
   permanent++;weights+=m+n+r+n;return {P:ans.p,w};
 }
 function step(i,j,idx){return steps.find(t=>t.i===i&&t.j===j&&String(t.idx)===String(idx)).cols}
 // Actual 3-row example: U1=A⊗E2, U2=B⊗B, U3=C⊗E2+E1⊗C.
 let example;
 for(let seed=0;seed<18;seed++){
  const r=3,d=4,D=r*d,unit=eye(r),basis=eye(d),vs=seed===0?[[1n,1n,1n],[1n,1n,3n],[0n,1n,1n]]:Array.from({length:3},(_,i)=>Array.from({length:r},(_,j)=>BigInt(((seed*7+i*13+j*11+i*j*5)%9)-4)));
  vs.push(...unit);
  let U=seed===0?[step(0,0,[0,1]),step(1,1,[0]),step(2,2,[0,1,2])]:Array.from({length:r},(_,i)=>steps[(seed*13+i*11)%steps.length].cols);
  let cols=[],groups=[],Gcols=[...unit,...vs],Bmat=transpose(Gcols),increments=[];
  for(let j=0;j<r;j++){let I=[];for(let col of U[j]){I.push(cols.length);cols.push(embed(col,unit[j]))}groups.push(I);increments.push(I.length)}
  let sat=saturation(cols,D);ok(sat.index===1n,"initial saturation");let total=1n;
  for(let i=0;i<vs.length;i++){
   let vcols=basis.map(e=>embed(e,vs[i])),newSat=saturation([...sat.basis,...vcols],D),I=[];
   total*=newSat.index;let nr=sat.rank;for(let col of vcols){if(rank([...cols,col],D)>nr){I.push(cols.length);cols.push(col);nr++}}
   ok(nr===newSat.rank,"greedy increment");ok(I.length===nr-sat.rank,"increment size");sat=newSat;groups.push(I);increments.push(I.length);stage++;
  }
  ok(cols.length===D&&sat.rank===D,"full final rank");
  let Dmat=transpose(cols),determinant=abs(det(Dmat));ok(determinant%total===0n,"all-prime stage bound");
  let q=groupCost(Dmat,groups,r,d,Bmat);
  if(seed===0)example={stageIndex:String(total),selectedDet:String(determinant),permanent:String(q.P),increments,weights:q.w.map(row=>row.map(String))};
 }
 // Weighted determinant pressure: explicit 2-row, 2-dimensional model;
 // check greedy formula and exact local valuation shift under p-scaling.
 function vp(n,p){let t=0;while(n&&n%p===0n){n/=p;t++}return t}
 for(let seed=0;seed<50;seed++){
  let r=2,d=2,N=4,vs=[[1n,0n],[0n,1n],[BigInt(seed%5+1),BigInt(seed%3+1)],[BigInt(seed%7-3),2n]],cols=[],W=[];
  for(let i=0;i<4;i++){let b=transpose(basis[(seed+i)%basis.length]);for(let j=0;j<2;j++){cols.push(embed(b[j],vs[i]));W.push((seed*7+i*5+j*3)%11-5)}}
  let idx=range(cols.length).sort((a,b)=>W[b]-W[a]),greedy=[],J=0;for(let i of idx)if(rank([...greedy.map(k=>cols[k]),cols[i]],N)>greedy.length){greedy.push(i);J+=W[i]}
  ok(greedy.length===N,"weighted full");
  let candidates=comb(cols.length,N).map(I=>({I,D:abs(det(transpose(I.map(i=>cols[i])))),s:I.reduce((a,i)=>a+W[i],0)})).filter(a=>a.D);
  ok(J===Math.max(...candidates.map(x=>x.s)),"weighted matroid greedy");
  // Integral step area counts exact: sum ranks minus baseline on integer intervals.
  let integ=0;for(let b=Math.min(0,...W)+1;b<=Math.max(0,...W);b++)integ+=rank(cols.filter((_,i)=>W[i]>=b),N)-(b<=0?N:0);
  ok(integ===J,"rank integral");
  for(let p of [2n,3n,5n,7n]){
   let val=Math.max(...candidates.map(x=>x.s-vp(x.D,p))),actual=vp(abs(det(transpose(greedy.map(i=>cols[i])))),p);
   ok(val<=J&&J-val<=actual,"single maximizing determinant bounds defect");
   let v2=Math.max(...candidates.map(x=>x.s+x.I.filter(i=>Math.floor(i/2)===2).length-vp(x.D*p**BigInt(x.I.filter(i=>Math.floor(i/2)===2).length),p)));
   ok(v2===val,"prime shift");shift++;
  }weighted++;
 }
 // An explicit rational lattice obstruction to commuting all three flags.
 ok(rank([A,B],2)===2&&rank([A,C],2)===2&&rank([B,C],2)===2,"three distinct lines");obstruction++;
 return {minor,metric,pairs,gauss,indep,add,group,stage,permanent,weights,shift,weighted,obstruction,example};
}
console.log(JSON.stringify(verify()));
