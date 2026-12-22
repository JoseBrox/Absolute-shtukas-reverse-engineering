"use strict";

function audit() {
  const B = -4441n;
  const P = [2221, 4409, 4801];
  const names = [["LL", "HL", "LK", "HK"], ["MH", "KH", "MM", "KM"]];
  // AP26B's exact local surplus pairs, in the same original ordered names.
  const grades = [
    {LL:[1,1], HL:[0,0], LK:[0,0], HK:[-1,-1],
     MH:[1,-1], KH:[0,0], MM:[0,0], KM:[-1,1]},
    {LL:[0,0], HL:[-1,1], LK:[1,-1], HK:[0,0],
     MH:[0,0], KH:[-1,-1], MM:[1,1], KM:[0,0]}
  ];
  const need = (condition, message) => {if (!condition) throw Error(message);};
  const bits = (n,k) => (n >> k) & 1;
  const range = n => Array.from({length:n}, (_,i) => i);
  const parity = n => (n ^ (n >> 1) ^ (n >> 2)) & 1;
  const abs = n => n < 0n ? -n : n;
  const mod = (a,p) => ((a % p) + p) % p;
  const localName = (g,r,c) => names[g][2*r+c];
  const letter = (s,i) =>
    ({L:[1n,0n], M:[0n,1n], H:[7n,2n], K:[2n,s ? 7n*B : 7n]})[i];
  const tensor = (a,b) => a.flatMap(x => b.map(y => x*y));

  // For s=1 the B output has been site-unswapped; its name is not swapped.
  const vector = (s,w) => tensor(letter(s,w[0]),letter(1-s,w[1]));
  for (const s of [0,1]) for (const g of [0,1])
    for (const r of [0,1]) for (const c of [0,1]) {
      const col = vector(s,localName(g,r,c));
      for (const [q,k] of [[2n,2*g+r],[7n,[[0,2],[3,1]][g][c]]])
        need(col.every((x,j)=>Boolean(x%q)===(j===k)),"wrong residue coordinates");
    }

  function word(n,g,r,c) {
    return range(n).map(j => localName(bits(g,j),bits(r,j),bits(c,j)));
  }
  function allowed(n,g,r,c,s) {
    const grade = word(n,g,r,c).map((w,j)=>grades[bits(s,j)][w]);
    return [0,1].every(k=>grade.reduce((sum,z)=>sum+z[k],0)===0);
  }
  function active(n,g,r,c,s) {
    return word(n,g,r,c).some((w,j)=>grades[bits(s,j)][w].some(x=>x!==0));
  }
  function column(n,g,r,c,s) {
    return word(n,g,r,c).reduce((a,w,j)=>tensor(a,vector(bits(s,j),w)),[1n]);
  }

  // Exhaust the actual row/column/color quotas at R=1 in one block.
  function latin(n,g,rows,cols,colors) {
    const d = rows.length, L=rows.map(()=>cols.map(()=>-1)), out=[];
    const step=k=>{
      if(k===d*d){out.push(L.map(x=>x.slice()));return;}
      const i=Math.floor(k/d),j=k%d;
      for(const s of colors)
        if(allowed(n,g,rows[i],cols[j],s) &&
           !L[i].includes(s) && !L.some(a=>a[j]===s)){
          L[i][j]=s; step(k+1); L[i][j]=-1;
        }
    };
    step(0);
    return out;
  }

  // Determinants of the normalized 16-column matrices. Arguments are rows
  // of the transpose; the determinant is unchanged. Every division is exact.
  function det(M) {
    const A=M.map(a=>a.slice()), n=A.length;
    let last=1n,sign=1n;
    for(let i=0;i<n-1;i++){
      if(!A[i][i]){
        const j=A.findIndex((a,k)=>k>i && a[i]!==0n);
        if(j<0)return 0n;
        [A[i],A[j]]=[A[j],A[i]]; sign=-sign;
      }
      const u=A[i][i];
      for(let j=i+1;j<n;j++)for(let k=i+1;k<n;k++){
        const a=u*A[j][k]-A[j][i]*A[i][k];
        need(a%last===0n,"Bareiss nonexact division");
        A[j][k]=a/last;
      }
      for(let j=i+1;j<n;j++)A[j][i]=0n;
      last=u;
    }
    return sign*A[n-1][n-1];
  }
  function receipt(d,p) {
    need(d>0n,"zero determinant");
    const q=BigInt(p);
    let e=0;
    while(d%q===0n){d/=q;++e;}
    return [e,Number(mod(d,q))];
  }

  const F=range(4), tables=F.map(g=>latin(2,g,F,F,F));
  need(tables.every(x=>x.length===2),"N2 group count");
  let canonical, fullSwitch, min, minimizers=0, total=0;
  let cells=F.map(()=>[null,null,null]); // switches 0,1,2 in this pattern
  for(const a of tables[0])for(const b of tables[1])
    for(const c of tables[2])for(const d of tables[3]){
      const chosen=[a,b,c,d], D=[], moves=[];
      for(const s of F) {
        const vectors=F.flatMap(g=>F.map(r=>{
          const c=chosen[g][r].indexOf(s);
          need(c>=0,"missing color");
          return column(2,g,r,c,s);
        }));
        const move=F.reduce((k,g)=>k+F.filter(r=>
          active(2,g,r,chosen[g][r].indexOf(s),s)).length,0);
        need(move%2===0 && move<=4,"N2 switch footprint");
        moves.push(move/2);
        const d=abs(det(vectors)); D.push(d);
        need(d%2n!==0n && d%7n!==0n,"N2 normalized determinant 2/7 loss");
        if(cells[s][move/2]===null)cells[s][move/2]=d;
        need(cells[s][move/2]===d,"N2 equal switch-count determinants");
      }
      const prod=D.reduce((x,y)=>x*y,1n);
      if(min===undefined||prod<min){min=prod;minimizers=1;}
      else if(prod===min)minimizers++;
      if(moves.every(x=>x===0))canonical=prod;
      if(moves.every(x=>x===2))fullSwitch=prod;
      ++total;
    }
  need(total===16 && minimizers===1 && min===canonical,"N2 optimum");
  const S=2221n**2n*4409n*4801n;
  need(canonical===S**16n && fullSwitch>canonical,"N2 all-prime price");

  const vTable=cells.map(row=>P.map(p=>row.map(d=>receipt(d,p)[0])));
  const wanted=[
    [[8,5,4],[8,5,4],[0,0,0]],
    [[8,5,4],[4,2,0],[4,2,0]],
    [[8,5,4],[4,2,0],[4,2,0]],
    [[8,5,4],[0,0,0],[8,5,4]]
  ];
  need(JSON.stringify(vTable)===JSON.stringify(wanted),"N2 valuation table");
  const residues=cells.map(row=>P.map(p=>receipt(row[2],p)[1]));
  need(JSON.stringify(residues)===JSON.stringify([
    [927,2220,2338],[2046,658,386],[2046,658,386],[1634,1307,4657]
  ]),"N2 determinant residues");

  function ratioInterval(a,b,k,lo,hi) {
    const top=cells[a][k]*cells[b][k], bottom=cells[a][0]*cells[b][0];
    need(BigInt(lo)*bottom<1000n*top && 1000n*top<BigInt(hi)*bottom,
         "N2 ratio interval");
  }
  ratioInterval(0,3,1,1185,1186);ratioInterval(1,2,1,1185,1186);
  ratioInterval(0,3,2,1387,1388);ratioInterval(1,2,2,1405,1406);

  const T=range(8), blockReceipts=[];
  for(const g of T)for(const r of T)for(const c of T)for(const s of T)
    if(allowed(3,g,r,c,s))
      need(parity(s)===(1^parity(r)^parity(c)),"N3 color parity");
  for(const g of T)for(const a of [0,1])for(const b of [0,1]){
    const rows=T.filter(r=>parity(r)===a), cols=T.filter(c=>parity(c)===b);
    const colors=T.filter(s=>parity(s)===(1^a^b));

    // Independently verify the all-R local allowed incidence of AP26D
    // directly against the original surplus sums, not against 4 colorings.
    const re=a^parity(g) ? 7 : 0, ce=b ? 7 : 0;
    for(const r of rows)for(const c of cols){
      const u=r^g^re, v=c^ce;
      need(!parity(u)&&!parity(v),"N3 row/column normal form");
      const q=7^u^v;
      const expected=[q];
      if(u!==0&&v!==0) {
        const i=range(3).find(i=>bits(u,i)===0);
        const j=range(3).find(j=>bits(v,j)===0);
        if(i===j)expected.push(...range(3).filter(k=>k!==i)
             .map(k=>(1<<i)^(1<<k)^7));
        else expected.push(7);
      }
      const actual=colors.filter(s=>allowed(3,g,r,c,s))
                         .map(s=>s^g^re^ce).sort((a,b)=>a-b);
      expected.sort((a,b)=>a-b);
      need(JSON.stringify(actual)===JSON.stringify(expected),"N3 incidence");
    }

    const opt=latin(3,g,rows,cols,colors);
    const footprints=opt.map(L=>rows.reduce((z,r,i)=>z+cols.filter((c,j)=>
                       active(3,g,r,c,L[i][j])).length,0)).sort((x,y)=>x-y);
    need(JSON.stringify(footprints)==="[0,4,4,4]","N3 block count / quota");
    blockReceipts.push(footprints);
  }
  need(blockReceipts.length===32,"N3 number of independent blocks");

  function rankMod(A,p) {
    const q=BigInt(p), M=A.map(row=>row.map(x=>mod(x,q))); let r=0;
    for(let j=0;j<M[0].length;j++){
      const i=M.findIndex((row,k)=>k>=r && row[j]!==0n);
      if(i<0)continue;
      [M[r],M[i]]=[M[i],M[r]];
      for(let k=r+1;k<M.length;k++)if(M[k][j]!==0n) {
        const u=M[r][j], v=M[k][j];
        for(let l=j;l<M[k].length;l++)M[k][l]=mod(u*M[k][l]-v*M[r][l],q);
      }
      ++r;
    }
    return r;
  }
  const zr=P.map(p=>[0,1].map(s=>rankMod(names.flat().filter(w=>
    grades[s][w].every(g=>g===0)).map(w=>vector(s,w)),p)));
  need(JSON.stringify(zr)==="[[3,3],[3,4],[4,3]]","native zero-grade ranks");
  return {N2:{choices:tables.map(x=>x.length),total,minimizers,vTable,residues,
    ratioIntervals:["(1.185,1.186) both single-switch pairs",
                    "(1.387,1.388) pure pair","(1.405,1.406) mixed pair"]},
    N3:{blocks:blockReceipts.length,footprints:blockReceipts[0],localZeroRanks:zr,
      R1ActiveCap:32*4,R1RankCap2221:8*3**3+32*4,R1Loss2221:512-(8*3**3+32*4)}};
}

console.log(JSON.stringify(audit(), null, 2));
