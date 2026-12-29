'use strict';
/* G2810: exact named support and global Gram-swap controls. */
const U={'0231':1,'1320':-2,'2103':4,'3102':51,'3120':-59,'0123/2/0':28,'0123/2/1':-28};
const V={'1320':1,'2031':-2,'3021':-29172,'3210':29176,'0132':1428,'0321':-1428,'0123/2/0':-17,'0123/2/1':17};
const tags=[...new Set([...Object.keys(U),...Object.keys(V)].filter(s=>!s.includes('/')))].sort();
const points=[];for(const t of tags){const s=Number(t[0]);points.push([t+'/-1/-1',t]);for(let k=0;k<(s===3?1:2);k++)points.push([t+'/'+((s+1)%4)+'/'+k,t]);points.push([t+'/'+((s+3)%4)+'/0',t]);}
points.push(['0123/2/0','0123/2/0'],['0123/2/1','0123/2/1']);
const copies=[];
for(const [g,j] of [[['0213','0231','0312','0321'],2],[['1023','1032','1203','1230','1302','1320'],3],[['2013','2031','2103','2130','2301','2310'],0],[['3012','3021','3102','3120'],1]])for(const t of g)for(const k of [0,1]){const p=t+'/'+j+'/'+k;if(!['0213/2/0','3012/1/1'].includes(p))copies.push(p);}
const held=new Set(['0123/2/0','0123/2/1','0132/2/0','0132/2/1']);
function ck(b,m){if(!b)throw Error(m);}
ck(points.length===38&&copies.length===38&&new Set([...copies,...points.map(a=>a[0])]).size===76,'literal disjoint support and copy');
ck(copies.every(c=>!held.has(c)&&(Number(c[0])+2)%4===Number(c.split('/')[1])),'opposite unheld ports');
const xc=points.map(a=>BigInt(U[a[1]]??0)),yc=points.map(a=>BigInt(V[a[1]]??0));
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
ck(dot(xc,xc)===19898n&&dot(xc,yc)===-960n&&dot(yc,yc)===5123047750n,'physical Gram replay');
const N=33649n;
function X(k,c){return xc.map((x,i)=>k*x+c*yc[i]);}
for(const n of [4n,5n,13n])for(const e of [0n,1n,841n,1000066001088n]){
 const g=(2n*N)**n,A=1n+g*e, x=X(1n,5n),xx=x.map(z=>A*z), z=X(7n,-13n),zz=z.map(a=>(1n+g*2n)*a);
 const L=x.concat(xx),R=xx.concat(x),Lz=z.concat(zz),Rz=zz.concat(z);
 ck(dot(L,Lz)===dot(R,Rz)&&dot(L,L)===dot(R,R)&&R.every((a,k)=>(a-L[k])%g===0n),'Gram swap and old caps');
}
console.log('ten root tags, 38 physical old coordinates, 38 disjoint unit copies, and fixed raw Gram verified');

const UU={'0213':1167,'0312':-1107,'1032':-120,'2130':240,'3201':-480,'0132/2/0':-180880,'0132/2/1':171360};
const VV={'0213':-48,'0312':48,'1032':60,'2130':-120,'3201':240,'0132/2/0':109820,'0132/2/1':-104040};
const alt=[];
for(const t of ['0213','0312','1032','2130','3201']){const s=Number(t[0]);alt.push([t+'/-1/-1',t]);for(let k=0;k<(s===3?1:2);k++)alt.push([t+'/'+((s+1)%4)+'/'+k,t]);alt.push([t+'/'+((s+3)%4)+'/0',t]);}
alt.push(['0132/2/0','0132/2/0'],['0132/2/1','0132/2/1']);
ck(alt.length===21&&new Set([...points.map(a=>a[0]),...alt.map(a=>a[0]),...copies.slice(0,21)]).size===80,'fixed-anchor support');
const ax=alt.map(a=>BigInt(UU[a[1]]??0)),ay=alt.map(a=>BigInt(VV[a[1]]??0));
ck(dot(ax,ax)===62093152552n&&dot(ax,ay)===-37693462208n&&dot(ay,ay)===22885017232n,'alternate expanded Gram');
for(const [k,c] of [[1n,0n],[0n,1n],[7n,-13n],[3n,11n]]){
 const val=t=>k*BigInt(UU[t]??0)+c*BigInt(VV[t]??0);
 const L=c-2n*k,g=17n*c-28n*k;
 ck(val('0213')+val('0312')===60n*k&&val('1032')===60n*L&&val('2130')===-120n*L&&val('3201')===240n*L,'alternate aggregate reads');
 ck(60n*(255n*k-204n*c+220n*L)-184n*val('0213')-204n*val('0312')===0n,'strict actual hold');
 ck(111n*val('0132/2/0')+117n*val('0132/2/1')===60n*17n*g,'expanded correction');
 const orig=X(k,c),inc=ax.map((a,i)=>a*k+ay[i]*c),zero=Array(21).fill(0n);
 const l=orig.concat(zero,inc),r=orig.concat(inc,zero),u=xc.concat(zero,zero),v=yc.concat(zero,zero);
 ck(dot(l,l)===dot(r,r)&&dot(l,u)===dot(r,u)&&dot(l,v)===dot(r,v),'fixed old anchors');
}
console.log('21-axis disjoint held section, expanded exact holds, actual Gram and fixed original anchors checked');
