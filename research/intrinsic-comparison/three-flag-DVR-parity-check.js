
function verify(p,h,dual){
 const q=p**h,idx=(a,b,c)=>a+q*b+q*q*c, all=new Set(Array.from({length:q**3},(_,i)=>i));
 const key=(a,b,c)=>idx((a+q)%q,(b+q)%q,(c+q)%q), add=(x,y)=>key(x%q+y%q,Math.floor(x/q)%q+Math.floor(y/q)%q,Math.floor(x/q**2)+Math.floor(y/q**2));
 const meet=(a,b)=>new Set([...a].filter(x=>b.has(x))), sum=(a,b)=>new Set([...a].flatMap(x=>[...b].map(y=>add(x,y))));
 let A=new Set,B=new Set,C=new Set;
 if(!dual){for(let x=0;x<q;x++){A.add(key(x,0,0));B.add(key(0,x,0));C.add(key(x,x,p*x));}}
 else for(let x=0;x<q;x++)for(let y=0;y<q;y++)for(let z=0;z<q;z++){
 if(!x)A.add(idx(x,y,z));if(!y)B.add(idx(x,y,z));if((x+y+p*z)%q===0)C.add(idx(x,y,z));}
 const L=(S)=>{let n=S.size,l=0;while(n>1&&n%p===0){n/=p;l++;}if(n!==1)throw Error('not a p-group');return l};
 for(const [X,Y] of [[A,B],[A,C],[B,C]]){const pJoin=L(sum(X,Y)),pMeet=L(meet(X,Y));if(pJoin!==(dual?3:2)*h || pMeet!==(dual?1:0)*h)throw Error('pair lost');}
 const e=L(meet(meet(A,B),C)), f=3*h-L(sum(sum(A,B),C));
 const diff=L(meet(sum(A,B),C))-L(sum(meet(A,C),meet(B,C)));
 if(e+f!==diff||e!==(dual?1:0)||f!==(dual?0:1))throw Error('defect mismatch');
 return {p,h,dual,e,f,diff};
}
const ret=[];for(const [p,hMax] of [[2,4],[3,2]])for(let h=1;h<=hMax;h++)for(const d of [false,true])ret.push(verify(p,h,d));
const even=[...Array(8).keys()].map(i=>(((i>>2)&1)+((i>>1)&1)+(i&1))%2===0?3:1);
for(const [i,j] of [[0,1],[0,2],[1,2]]){let t=[0,0,0,0];for(let m=0;m<8;m++)t[2*((m>>i)&1)+((m>>j)&1)]+=even[m];if(t.join()!=='4,4,4,4')throw Error('pair margin');}
if(even[7]!==1||even.reduce((a,b)=>a+b)!==16)throw Error('triple fixture');
if(typeof text==='function')console.log(ret);else console.log(JSON.stringify(ret));