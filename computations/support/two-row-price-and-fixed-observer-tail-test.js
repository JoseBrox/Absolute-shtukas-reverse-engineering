function replay() {
  const ok=(b,s)=>{if(!b)throw Error(s);};
  const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-a,-b];
  const sub=(a,b)=>add(a,neg(b)), P=([a,b])=>[a,0], R=([a,b])=>[0,b];
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const shear=(x,y,t)=>[x,add(R(y),P(t)),sub(y,t)];
  const invert=(x,s,g)=>[x,add(s,P(g)),sub(s,R(g))];
  const raw=(z,q,l,r,a,b)=>[sub(z,q),sub(sub(z,l),r),add(add(z,a),b)];
  const decode=(z,q,a,r,g)=>{
    const l=neg(add(P(g),a)), b=neg(add(R(g),r));
    return raw(z,q,l,r,a,b);
  };
  let sourceBasis=0, targetBasis=0;
  // Exhaust the chosen actual eight column components in the fixed earlier P(v)/R(v) split.
  for(let k=0;k<8;k++){
    const u=Array.from({length:8},(_,i)=>Number(i===k));
    const z=u.slice(0,2),q=u.slice(2,4),l=[u[4],0],r=[0,u[5]],a=[u[6],0],b=[0,u[7]];
    const orig=raw(z,q,l,r,a,b), got=shear(...orig);
    ok(eq(got,[sub(z,q),sub(add(z,a),r),neg(add(add(l,r),add(a,b)))]),"actual row shear");
    ok(eq(invert(...got),orig),"shear inverse");
    sourceBasis++;
  }
  for(let k=0;k<8;k++){
    const u=Array.from({length:8},(_,i)=>Number(i===k));
    const z=u.slice(0,2),q=u.slice(2,4),a=[u[4],0],r=[0,u[5]],g=u.slice(6,8);
    ok(eq(shear(...decode(z,q,a,r,g)),[sub(z,q),sub(add(z,a),r),g]),"free held component solution");
    targetBasis++;
  }
  const M=[[1,-1,0,0],[1,0,1,-1]];
  const gram=M.map(r=>M.map(s=>r.reduce((n,x,i)=>n+x*s[i],0)));
  const det=m=>m[0][0]*m[1][1]-m[0][1]*m[1][0];
  const minor=det(M.map(r=>[r[1],r[2]])), gramDet=det(gram);
  ok(eq(gram,[[2,1],[1,3]])&&minor===-1&&gramDet===5,"actual compiler pivots");
  return {sourceBasis,targetBasis,gram,unitMinor:minor,gramDet,
    doubleBudget:"log 10",retainedRawRows:2,auxiliaryFreeRows:1};
}

console.log(JSON.stringify(replay()));
