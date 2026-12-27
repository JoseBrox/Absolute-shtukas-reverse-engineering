"use strict";
// Replay after freezing original CP396/397 dyadic pins and literal singleton-0 deletion.
const A=(ok,msg)=>{if(!ok)throw Error(msg);};
const sum=xs=>xs.reduce((a,b)=>a+b,0), range=n=>Array.from({length:n},(_,i)=>i);
const perms=xs=>xs.length?xs.flatMap((x,i)=>perms(xs.filter((_,j)=>i!==j)).map(p=>[x,...p])):[[]];
const V=range(4), tags=perms(V), word=(s,j=s)=>(1<<s)|(1<<j);
const cyc=[[0,1],[1,2],[2,3],[3,0]], pins=new Map(), axkey=(s,j,b)=>[s,j,b].join();
for(const [i,[s,j]] of cyc.entries()) for(const b of [0,1]){
  pins.set(axkey(s,j,b),1); pins.set(axkey(j,s,b),+(i!==3&&b===0));
}
const axes=new Map(), gens=new Map(), nID=(d,j=-1,b=-1)=>[d.join(""),j,b].join(":");
const swap=d=>d.map(t=>t===0?1:t===1?0:t);
function record(d,j,b,w){
  const k=nID(d,j,b);
  A(!axes.has(k),"duplicate original coordinate");
  axes.set(k,w); return k;
}
let tied=0,killed=0,free=0;
for(const d of tags){
  const s=d[0], k=nID(d), g=[record(d,-1,-1,word(s))];
  for(const j of V)if(j!==s)for(const b of [0,1]){
    const axis=record(d,j,b,word(s,j)), mark=pins.get(axkey(s,j,b));
    if(mark===undefined){free++;gens.set(axis,[axis]);}
    else if(mark){tied++;g.push(axis);}
    else killed++;
  }
  gens.set(k,g);
}
A(axes.size===168&&tags.length===24&&gens.size===72&&free===48&&tied===66&&killed===30,"raw stock");
const kept=[word(0,1),word(2,3),word(3,0)], full=[...kept,word(0)];
const words=[...new Set(axes.values())];
const accepts=(w,positive,negative)=>(w&positive)===positive&&!(w&negative);
A(words.filter(w=>kept.some(m=>accepts(w,m,0))).length===3 &&
  words.filter(w=>accepts(w,1,14)).join()==="1","literal pair and singleton projections");
const view=(g,W)=>W.map(w=>sum(g.map(x=>+(axes.get(x)===w))));
const short=tags.map(d=>view(gens.get(nID(d)),kept)), long=tags.map(d=>view(gens.get(nID(d)),full));
const expected=[[2,0,0],[1,0,0],[0,2,0],[0,1,2]], W=[3,4,4,4], Vplus=[3,1,2,3], Vminus=[2,1,2,3];
const key=x=>x.join(","), add=(x,y)=>x.map((a,i)=>a+y[i]), scl=(a,x)=>x.map(y=>a*y);
for(const [i,d] of tags.entries()){
  const s=d[0], g=gens.get(nID(d));
  A(key(short[i])===key(expected[s])&&long[i][3]===+(s===0),"original tagged observer");
  A(g.length===W[s]&&sum(long[i])===Vplus[s]&&sum(short[i])===Vminus[s],"original generator weights");
  const pair=tags.findIndex(t=>key(t)===key(swap(d)));
  // Integral section b_0 and its same-source tagged lift a_0, generator by generator.
  const got0=s===0?scl(2,long[pair]):long[i];
  A(key(got0)===key([...short[i],0]),"integral commuting square");
  // Horizontal b_* and a_* after clearing 19, including the same physical tag pairing.
  const got19=s===0?add(scl(16,long[i]),scl(6,long[pair])):
                s===1?add(scl(8,long[pair]),scl(3,long[i])):scl(19,long[i]);
  A(key(got19)===key([...scl(19,short[i]),8*short[i][0]]),"localized commuting square");
}
for(const [k,g] of gens) if(g.length===1){
  A(key(view(g,full))==="0,0,0,0","hidden noncycle rows");
}
const mod=(a,q)=>(a%q+q)%q;
const vecs=(n,q)=>Array.from({length:q**n},(_,z)=>range(n).map(i=>Math.floor(z/q**i)%q));
const apply=(x,cols)=>cols.reduce((a,v,i)=>add(a,scl(x[i],v)),Array(cols[0].length).fill(0));
const longCols=expected.map((g,s)=>[...g,+(s===0)]);
const caps=[];
for(const q of [2,3,4,5,8,16]){
  const X=vecs(4,q), I=new Set(), J=new Set();
  for(const x of X){
    const t=apply(x,longCols).map(v=>mod(v,q));I.add(key(t));J.add(key(t.slice(0,3)));
  }
  let first=0,second=0,all=0;
  const inv19=range(q).find(n=>19*n%q===1);
  for(const y of vecs(3,q)){
    const admitted=J.has(key(y));
    A(admitted===I.has(key([...y,0])),"all-cap integral section");
    A(admitted===I.has(key([...y,mod(8*inv19*y[0],q)])),"all-cap localized metric section");
    if(q===4){
      const f=y[2]%2===0, d=(y[2]-2*y[1])/2;
      if(f) first++;
      if(admitted) second++;
      A(admitted===(f&&mod(d,2)===0),"first-cap/second-cap retained line");
      for(const h of range(q)){
        const compatible=vecs(4,2).filter(x=>key(apply(x,longCols).map(v=>mod(v,2)))===key([...y,h].map(v=>mod(v,2))));
        A(!!compatible.length===f,"same first-cap admission");
        for(const x of compatible){
          A(mod((y[2]-apply(x,longCols)[2])/2,2)===mod(d,2),"same divided read");
          all++;
        }
        A(I.has(key([...y,h]))===admitted,"singleton signed target not erased in diagram");
      }
    }
  }
  caps.push([q,I.size,J.size,first,second,all]);
}
for(const x of vecs(4,2))if(apply(x,expected).every(v=>v%2===0)){
  A(apply(x,expected)[2]/2%2===0,"beta short zero");
  if(x[0]===0) A(apply(x,longCols)[2]/2%2===0,"beta full zero");
}
let energy=0;
for(let y=-19;y<=19;y++)for(let h=-19;h<=19;h++){
  const raw19=19*(W[0]*h*h+W[1]*(y-2*h)**2);
  A(raw19-12*y*y===(19*h-8*y)**2,"raw real quotient square");
  A(((8*y)%19===0)===(y%19===0),"global horizontal domain");
  energy++;
}
A(2*19-2*3===32&&3*19===57&&8*2<19,"exact norm/excess and nearest integer at held mark");
A(range(19).every(h=>(19*h-8)%19!==0),"marked obstruction at extra prime");
console.log(JSON.stringify({axes:axes.size,tags:tags.length,free,tied,killed,weights:W,visible:[Vplus,Vminus],
   caps,energy,holdout:{mark:[1,0,0],hidden:"8/19",short:"2/19",leastIntegralTargetExtension:"2/3",excess:"32/57",horizontalIndex:19}}));
