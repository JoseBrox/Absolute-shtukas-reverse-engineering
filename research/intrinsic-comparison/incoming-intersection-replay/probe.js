
function probeRetuned(E,D,Pencils,Panel,UA,WA,role){
 const U=[1,5,13], W=[4,9,12], I=[1,4,5,9,12,13], w=role==="U"?U:role==="W"?W:I;
 const q=relativeQuarter(E,D,Pencils,w), all=q.L.map(r=>r.slice()),oldN=all.length;
 const r=(x,n)=>{const a=Array(n).fill(0);for(const [i,v]of x)a[i]=Number(v);return a;};
 function place(si,rows){
   const s=q.slots[si],t=q.R[s.t],y=r(rows,t.raw.n);
   if([...w,2].some(l=>t.raw.A[l].some(a=>dot(y,a))))throw Error("actual raw cut failure");
   const u=t.xrel(exactCoordFactory(t.raw.M[2],t.raw.n)(y));
   return [...Array(s.iu).fill(0n),...u,...Array(q.dim-s.iu-s.rel).fill(0n)];
 }
 const picked=Panel.picked.filter(([,mi])=>[3,...w].every(l=>!Panel.occ[mi].excluded.includes(l)));
 for(const [si,mi,sp]of picked)all.push(place(si,sp));
 // For the two old marginal surjections only their six named primitive OR returns are needed.
 // For I both original OR sources vanish (literal stack of annihilators has 64 unit pivots).
 const orSlots=[4,5,6,7,10,11],info=role==="U"?UA.infos:role==="W"?WA.infos:[];
 if(info.length)for(const si of orSlots)all.push(place(si,info[q.slots[si].t>>1].witnessTarget));
 function modRows(rows,p,selected=true){
   const P=Array(q.dim).fill(null),basis=[];
   const f=x=>(x+p)%p;
   const inverse=Array.from({length:p},(_,x)=>x?Array.from({length:p},(_,j)=>j).find(v=>x*v%p===1):0);
   for(const [k,row]of rows.entries()){
     let v=row.map(x=>Number((x%BigInt(p)+BigInt(p))%BigInt(p)));
     for(let j=0;j<v.length;j++)if(v[j]){
       if(!P[j]){const k0=inverse[v[j]];for(let i=j;i<v.length;i++)v[i]=v[i]*k0%p;P[j]=v;basis.push(k);break;}
       const m=v[j];for(let i=j;i<v.length;i++)v[i]=f(v[i]-m*P[j][i]%p);
     }
   }
   return basis;
 }
 function det(A){
   const M=A.map(r=>r.slice()), n=M.length;let prev=1n,sgn=1n;
   for(let j=0;j<n-1;j++){
      const i=M.findIndex((r,h)=>h>=j&&r[j]!==0n);if(i<0)return 0n;
      if(i!==j){[M[i],M[j]]=[M[j],M[i]];sgn=-sgn;}
      const p=M[j][j];
      for(let h=j+1;h<n;h++)for(let k=j+1;k<n;k++){const a=p*M[h][k]-M[h][j]*M[j][k];if(a%prev)throw Error('Bareiss division');M[h][k]=a/prev;}
      for(let h=j+1;h<n;h++)M[h][j]=0n;prev=p;
   }
   return sgn*M[n-1][n-1];
 }
 const abs=a=>a<0n?-a:a,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const out={role,p:oldN,x:q.dim,scalar:picked.length,or:all.length-oldN-picked.length,mod2:modRows(all,2).length};
 if(role!=="I"){
   let g=0n,examples=[];
   for(const p of [2,3,5,7,11,101]){
    const perm=p===2?all:all.slice().sort((a,b)=>0);
    const rows=p===2?perm:perm.slice((p-1)%perm.length).concat(perm.slice(0,(p-1)%perm.length));
    const b=modRows(rows,p);if(b.length!==q.dim){examples.push([p,b.length,null]);continue;}
    const v=det(b.map(j=>rows[j]));examples.push([p,b.length,String(v)]);g=gcd(g,v);if(g===1n)break;
   }
   out.minorExamples=examples;out.indexDivides=String(g);
 }else{
   // In the relative 66-lattice, evaluate the actual two named extra rows;
   // three alternative raw axes are a separate saturation calibration.
   const tested=[
    [[[66,1],[69,4]],[[69,3],[74,1]]],
    [[[69,1]],[[74,1]]],
    [[[66,1]],[[69,1]]],[[[66,1]],[[74,1]]]
   ];
   out.cases=tested.map(a=>String(det(all.concat(a.map(s=>place(13,s))))));
   const H=Array(q.dim).fill(null);for(const a of all)hInsert(H,a);
   const gaps=H.flatMap((v,k)=>v&&v[k]===1n?[]:[k]);
   out.gaps=gaps;out.resid=gaps.map(k=>H[k]?gaps.map(j=>String(H[k][j])):null);
   out.rawgaps=gaps.map(k=>q.slots.flatMap((s,si)=>k>=s.iu&&k<s.iu+s.rel?[[si,q.R[s.t].xb[k-s.iu].flatMap((x,j)=>x?[[j,x]]:[])]]:[]));
   if(gaps.length===3&&out.resid[0]&&out.resid.slice(1).every(a=>a===null)){
    const [a,b,c]=out.resid[0].map(BigInt),[g,x,y]=hbez(a,b),[d,u,v]=hbez(g,c);
    out.primitiveRemainder=String(d);
    if(d===1n&&g>0n){
      const zz=[[-y,x,0n],[-v*(a/g),-v*(b/g),u]];
      const added=zz.map(h=>Array.from({length:q.dim},(_,j)=>gaps.includes(j)?h[gaps.indexOf(j)]:0n));
      out.rawUnitDet=String(det(all.concat(added)));
      out.completion=zz.map(h=>{
        const R=z=>Number(z);let k=0;
        return q.slots.flatMap((s,si)=>{
         const v=Array(q.R[s.t].raw.n).fill(0n);
         for(let j=k;j<k+s.rel;j++)if(gaps.includes(j)){const row=q.R[s.t].xb[j-k],c=h[gaps.indexOf(j)];for(let l=0;l<v.length;l++)v[l]+=BigInt(row[l])*c;}
         k+=s.rel;return v.some(Boolean)?[[si,v.flatMap((a,i)=>a?[[i,String(a)]]:[])]]:[];
        });
      });
    }
   }
 }
 return out;
}
