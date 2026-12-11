"use strict";
// GF(4) polynomial representation and the full degree-one group cocycle equations.
function verifyWild(){
 const F=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]],m=(a,b)=>F[a][b],pow=(a,n)=>{let r=1;while(n--)r=m(r,a);return r},choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r};
 const rot=(v,c)=>v?1+(v-1+c)%3:0;
 const group=(order)=>{let arr=[];for(let c=0;c<order;c++)for(let v=0;v<4;v++)for(let s=0;s<2;s++)arr.push([s,v,c]);return arr};
 const product=(a,b)=>{let [s,v,c]=a,[s2,v2,c2]=b,w=rot(v2,c);let sign=v&&w?(v===w?1:+(w!==rot(v,1))):0;return [s^s2^sign,v^w,(c+c2)%3]};
 const matrix=([s,r,c])=>Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i>j?0:m(pow(3,c*(j+1)),m(choose(j,i)%2,pow(r,j-i)))));
 const mulmat=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,i)=>s^m(x,B[i][j]),0)));
 const transpose=A=>A[0].map((_,j)=>A.map(r=>r[j]));
 const equal=(A,B)=>JSON.stringify(A)===JSON.stringify(B);
 function rank(rows,n){let basis=Array(n);let r=0;for(let row of rows){let a=row.slice();for(let j=0;j<n;j++){if(!a[j])continue;if(basis[j]){let c=a[j];for(let k=j;k<n;k++)a[k]^=m(c,basis[j][k]);}else{let c=pow(a[j],2);for(let k=j;k<n;k++)a[k]=m(a[k],c);basis[j]=a;r++;break;}}}return r}
 const out=[];
 for(let order of [1,3]){
  let G=group(order),idx=new Map(G.map((x,i)=>[x.join(","),i])),n=G.length,acts=G.map(matrix),table=G.map(a=>G.map(b=>idx.get(product(a,b).join(","))));
  let inv=table.map(row=>row.indexOf(0));
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(!equal(mulmat(acts[i],acts[j]),acts[table[i][j]]))throw Error("representation");
  for(let dual of [false,true]){
   let M=dual?inv.map(j=>transpose(acts[j])):acts;
   let R=M.flatMap(A=>A.map((row,i)=>row.map((v,j)=>v^+(i===j))));let h0=5-rank(R,5);
   let rows=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let l=0;l<5;l++){let r=Array(5*n).fill(0);r[5*table[i][j]+l]^=1;r[5*i+l]^=1;for(let k=0;k<5;k++)r[5*j+k]^=M[i][l][k];rows.push(r)}
   let h1=5*n-rank(rows,5*n)-(5-h0);
   if(h0!==(order===1?2:0)||h1!==(order===1?3:1))throw Error("cohomology dimension");
   out.push({group_order:n,dual,h0,h1});
  }
 }
 return out;
}
console.log(JSON.stringify(verifyWild(),null,2));
