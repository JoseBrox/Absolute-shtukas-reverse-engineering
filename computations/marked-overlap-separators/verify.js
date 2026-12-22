const U=[[14,0],[0,14],[7,2],[2,7]], V=[[14,0],[0,14],[7,2],[2,-7]];
const ten=(u,v)=>u.flatMap(x=>v.map(y=>x*y));
const cols=U.flatMap((u,i)=>V.map((v,j)=>[...ten(u,v),...ten(U[j],V[i])]));
const p=101, inv=[0,1];
for(let a=2;a<p;a++) inv[a]=(p-Math.floor(p/a)*inv[p%a]%p)%p;
const rem=x=>(x%p+p)%p;
function inspect(mask) {
  const M=cols.map((c,j)=>c.map((x,i)=>rem(i>=4&&(mask>>j&1)?-x:x)));
  let r=0, J=[];
  for(let j=0;j<8;j++){
    let i=r; while(i<16&&!M[i][j]) i++;
    if(i===16) continue;
    [M[i],M[r]]=[M[r],M[i]];
    let a=inv[M[r][j]];
    for(let k=j;k<8;k++) M[r][k]=rem(a*M[r][k]);
    for(let l=0;l<16;l++) if(l!==r&&M[l][j]){
      const b=M[l][j];
      for(let k=j;k<8;k++) M[l][k]=rem(M[l][k]-b*M[r][k]);
    }
    J.push(j); r++;
  }
  if(r!==7) return [r,-1];
  const f=Array.from({length:8},(_,j)=>j).find(j=>!J.includes(j));
  const x=Array(8).fill(0); x[f]=1;
  J.forEach((j,i)=>x[j]=rem(-M[i][f]));
  if(x.slice(0,4).filter(Boolean).length!==1) throw Error("noncoordinate");
  return [r,x.slice(0,4).findIndex(Boolean)];
}
const hist=Array(9).fill(0), modes=Array(4).fill(0);
for(let s=0;s<65536;s++){const [r,i]=inspect(s);hist[r]++;if(i>=0)modes[i]++;}
console.log(hist,modes);
