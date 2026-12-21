"use strict";
const assert=(ok)=>{ if(!ok) throw Error("marked calculation failed"); };
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
const algebra=(caps)=>{
  const exps=[[]];
  for(const stop of caps){
    const old=exps.splice(0);
    for(let i=0;i<stop;i++) for(const e of old) exps.push([...e,i]);
  }
  const pos=new Map(exps.map((e,i)=>[e.join(","),i]));
  const basis=(e)=>exps.map((x)=>same(x,e)?1:0);
  const one=basis(caps.map(()=>0)), neg=(a)=>a.map(x=>-x);
  const add=(a,b)=>a.map((x,i)=>x+b[i]);
  const mul=(a,b)=>{
    const c=exps.map(()=>0);
    for(let i=0;i<a.length;i++) if(a[i]) for(let j=0;j<b.length;j++) if(b[j]){
      const e=exps[i].map((x,k)=>x+exps[j][k]), k=pos.get(e.join(","));
      if(k!==undefined) c[k]+=a[i]*b[j];
    }
    return c;
  };
  const pow=(a,n)=>{let b=one; while(n--) b=mul(b,a); return b;};
  return {exps,pos,basis,one,neg,add,mul,pow};
};
const M=algebra([4,2]), B=algebra([2,2,2]);
const a=M.basis([1,0]), b=M.basis([0,1]), atoms=[[1,0,0],[0,1,0],[0,0,1]].map(B.basis);
const transport=(A,values)=> A.add(values.reduce((f,x)=>A.mul(f,A.add(A.one,x)),A.one),A.neg(A.one));
const Fc=Array.from({length:8},(_,i)=>M.pow(transport(M,[a,b]),i));
const direct=Array.from({length:8},(_,i)=>B.pow(transport(B,atoms),i));
const apply=(cols,v)=>v.reduce((sum,c,i)=>sum.map((x,j)=>x+c*cols[i][j]),cols[0].map(()=>0));
const pivotF=[[0,0],[1,0],[2,0],[3,0],[3,1]].map(e=>M.pos.get(e.join(",")));
const checks=[];
for(const [inner,outer] of [[[0,1],2],[[1,2],0]]){
  const aa=transport(B,inner.map(i=>atoms[i])), bb=atoms[outer];
  const Gc=M.exps.map(([i,j])=>B.mul(B.pow(aa,i),B.pow(bb,j)));
  assert(Fc.every((c,i)=>same(apply(Gc,c),direct[i])));
  assert(Fc.slice(5).every(c=>c.every(x=>x===0)));
  for(let i=0;i<5;i++){
    assert(Fc[i][pivotF[i]]===(i===4?4:1));
    for(let j=i+1;j<5;j++) assert(Fc[j][pivotF[i]]===0);
  }
  assert(same(Gc[M.pos.get("3,0")],B.one.map(()=>0)));
  assert(same(Gc[M.pos.get("3,1")],B.one.map(()=>0)));
  const L=c=>c[B.pos.get("0,1,0")]-c[B.pos.get("1,1,0")]-c[B.pos.get("0,1,1")]+(c[B.pos.get("1,0,1")]+c[B.pos.get("1,1,1")])/2;
  assert(same(direct.map(L),[0,0,0,3,0,0,0,0]));
  assert(same(Gc.map(L),M.basis([2,1]).map((v,i)=>v-2*M.basis([2,0])[i])));
  for(let h=1;h<=3;h++){
    const n=3**h, mod=x=>((x%n)+n)%n;
    let directCount=0, fresh=0, extra=0;
    for(let y=0;y<n;y++) for(let z=0;z<n;z++){
      const c=Fc[3].map((x,i)=>mod(y*x+z*Fc[4][i]));
      if(apply(Gc,c).every(x=>mod(x)===0)) {
        fresh++;
        assert(y%(n/3)===0);
        if(y===0) directCount++; else extra++;
      }
    }
    assert(directCount===n&&fresh===3*n&&extra===2*n);
    const digit=Fc[3].map(x=>mod((n/3)*x));
    assert(same(digit,M.basis([3,0]).map(x=>x*n/3)));
    assert(L(direct[3])*(n/3)/n===1);
    checks.push([outer,h,directCount,fresh]);
  }
}
console.log("both bracketings and [outer,depth,direct,fresh]: "+JSON.stringify(checks));
