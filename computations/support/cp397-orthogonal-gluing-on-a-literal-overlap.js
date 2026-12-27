"use strict";
const report = (() => {
const check=(x,s)=>{if(!x)throw Error(s);}, V=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(t=>[x,...t])):[[]];
const tags=perm(V), edge=(i,j)=>[i,j].sort().join(""), words=["01","12","23","03","1"];
const shapes=[[2,1],[2,1],[2,1],[1,1]], pins=new Map(), id=(s,n,k)=>[s,n,k].join(",");
for(let s=0;s<4;s++){const n=(s+1)%4,[a,b]=shapes[s];for(let j=0;j<2;j++){pins.set(id(s,n,j),j<a);pins.set(id(n,s,j),j<b);}}
let tied=0,killed=0;const T=[],F=[];
for(const d of tags){const s=d[0], row=words.map(w=>+(w===String(s)));let weight=1;
 for(const n of V)if(n!==s)for(let k=0;k<2;k++){
  const p=pins.get(id(s,n,k));
  if(p===true){let j=words.indexOf(edge(s,n));check(j>=0,"unexpected pin");row[j]++;weight++;tied++;}
  else if(p===false)killed++;else F.push({s,weight:1,row:[0,0,0,0,0]});
 }
 T.push({s,weight,row});
}
check([T.length,tied,F.length,killed].join(",")==="24,66,48,30","raw physical carrier");
const cols=V.map(s=>T.find(r=>r.s===s).row);
check(JSON.stringify(cols)==="[[2,0,0,1,0],[1,2,0,0,1],[0,1,2,0,0],[0,0,1,1,0]]","fixed literal aggregate rows with singleton");
check(T.every(t=>t.row.join(",")===cols[t.s].join(",")&&t.weight===[4,4,4,3][t.s]),"actual ordered-tag form");
for(const r of [...T,...F]){
 const i=T.includes(r),c=+(i&&r.s===1),a=+(i&&[0,1].includes(r.s)),b=+(i&&[1,2].includes(r.s)),e=+(i&&[0,1,2].includes(r.s));
 check(a*b===c&&a+b-c===e&&r.row[4]*c===r.row[4]&&r.row[0]*a===r.row[0]&&r.row[1]*b===r.row[1],"commuting original raw source projectors");
}
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a;};
const encoded=(x,q)=>x.reduceRight((s,a)=>s*q+((a%q)+q)%q,0);
const dot=(r,s)=>r.reduce((n,x,i)=>n+x*s[i],0), Rows=words.map((_,j)=>cols.map(c=>c[j]));
const gram=(inds)=>inds.map(i=>inds.map(j=>dot(Rows[i].map((x,k)=>x*[3,3,3,4][k]),Rows[j])));
const det=A=>A.length===1?A[0][0]:A[0].reduce((s,c,i)=>s+(i%2?-1:1)*c*det(A.slice(1).map(r=>r.filter((_,j)=>j!==i))),0);
check(JSON.stringify(gram([4,0,1]))==="[[3,3,6],[3,15,6],[6,6,15]]","positive common-mark coupling cancels");
check(JSON.stringify(gram([0,2,3]))==="[[15,0,6],[0,16,4],[6,4,7]]","first hostile conditional Gram");
check(det(gram([0,2]))===240&&det(gram([0,3]))===69&&det(gram([0,2,3]))===864&&det(gram([0,2,1]))===2484,"all individual and three-row sections 7-local");
check(det(gram([0,2,1,3]))===5292,"determinant-seven full Gram (times 12 per row)");
const prime=[];
for(const q of [2,4,8,7]){
 let a=new Set(),b=new Set(),u=new Set(),j=new Set();
 for(let x0=0;x0<q;x0++)for(let x1=0;x1<q;x1++)for(let x2=0;x2<q;x2++){
  a.add(encoded([x1,2*x0+x1],q));b.add(encoded([x1,2*x1+x2],q));u.add(x1);j.add(encoded([x1,2*x0+x1,2*x1+x2],q));
 }
 let cap=0;
 for(let h=0;h<q;h++)for(let x=0;x<q;x++)for(let y=0;y<q;y++){
  const ok=(x-h)%gcd(2,q)===0;check(j.has(encoded([h,x,y],q))===ok,"dyadic held parity exactly");cap+=+ok;
 }
 check(j.size===a.size*b.size/u.size&&j.size===cap,"literal fibre product");
 prime.push({q,left:a.size,right:b.size,common:u.size,joint:j.size});
}
const hostile=[];
for(const q of [7,49]){
 const abc=new Uint8Array(q**3),abd=new Uint8Array(q**3),acd=new Uint8Array(q**3),all=new Uint8Array(q**4);
 let n1=0,n2=0,n3=0,n4=0;
 for(let x0=0;x0<q;x0++)for(let x1=0;x1<q;x1++)for(let x2=0;x2<q;x2++)for(let x3=0;x3<q;x3++){
  const a=(2*x0+x1)%q,b=(2*x1+x2)%q,c=(2*x2+x3)%q,d=(x3+x0)%q;
  let i=a+q*(c+q*b),j=a+q*(c+q*d),l=a+q*(b+q*d),v=a+q*(b+q*(c+q*d));
  check((4*a-2*b+c-d)%7===0,"actual joint residual");
  if(!abc[i]){abc[i]=1;n1++;}if(!acd[j]){acd[j]=1;n2++;}if(!abd[l]){abd[l]=1;n3++;}if(!all[v]){all[v]=1;n4++;}
 }
 check(n1===q**3&&n2===q**3&&n3===q**3&&n4===q**4/7,"proper observations vs actual four-word image");
 check(all[encoded([0,1,0,0],q)]===0&&abc[encoded([0,0,1],q)]===1&&acd[encoded([0,0,0],q)]===1,"matching but missing held test");
 hostile.push({q,leftThree:n1,rightThree:n2,unionForShared01:n2,unionForShared01And23:n4,fibreForShared01And23:q**4,sourceStates:q**4});
}
const R=v=>[4*v[0]-2*v[1]+v[2]-v[3]];
const kernel=(k,l)=>[k,-2*k,l,-2*l], M=Rows.slice(0,4);
const Y=x=>M.map(r=>dot(r,x));
check(Y(kernel(1,0)).join(",")==="0,-4,0,1"&&Y(kernel(0,1)).join(",")==="0,1,0,-2","same native hidden unit marks");
check(R(Y(kernel(1,0)))[0]===7&&R(Y(kernel(0,1)))[0]===0,"both marks physically admitted");
const costs=[kernel(1,0),kernel(0,1)].map(x=>{const [a,b,c,d]=Y(x), v=x.reduce((s,n,i)=>s+[4,4,4,3][i]*n*n,0);check(a===0&&c===0&&((v*207)%6===0),"two actual common-zero quotient energies");return v*207/6-40*b*b-115*d*d;});
check(costs.join(",")==="-65,52","joint-minus-separate q measured normalized numerator over 207");
return {axisCounts:[24,66,48,30],positive:prime,hostile,positiveClearedGram:gram([4,0,1]),offDiagonalSingleCommon:"1/3",offDiagonalDoubleCommon:"-13/40",jointMinusSideUnitMarks:["-65/207","52/207"]};
})();
console.log(JSON.stringify(report, null, 2));
