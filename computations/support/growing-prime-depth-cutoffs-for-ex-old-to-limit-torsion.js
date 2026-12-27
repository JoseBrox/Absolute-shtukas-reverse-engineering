#!/usr/bin/env node
// Exact finite-module consistency check for the ordinary cap lemma.
// No measured EX local valuations or native positive examples.
"use strict";
let exactArrows=0,distinctSubgroups=0,strictUpperBounds=0,mandatoryCor=0,maxGroup=0;
const A=(ok,msg)=>{if(!ok)throw Error(msg)};
for(const p of [2,3])for(let a=1;a<=3;a++)for(let b=1;b<=3;b++){
 const Q=p**a,R=p**b,N=Q*R,elts=Array.from({length:N},(_,i)=>i);
 maxGroup=Math.max(maxGroup,N);
 const add=(x,y)=>(x%Q+y%Q)%Q+Q*((Math.floor(x/Q)+Math.floor(y/Q))%R);
 const mul=(x,t)=>(x%Q*t)%Q+Q*((Math.floor(x/Q)*t)%R);
 const canon=(x,S)=>Math.min(...S.map(y=>add(x,y)));
 const sg=new Map();
 for(const x of elts){
   const T=[...new Set(elts.slice(0,Math.max(Q,R)).map(k=>mul(x,k)))].sort((a,b)=>a-b);
   sg.set(T.join(","),T);
 }
 // Test noncyclic groups as well, using a fixed additional genuine coordinate axis in U.
 for(const x of elts)for(const y of [1,Q]){
   const T=[...new Set(elts.slice(0,Math.max(Q,R)).flatMap(k=>elts.slice(0,Math.max(Q,R)).map(l=>add(mul(x,k),mul(y,l)))))].sort((a,b)=>a-b);
   sg.set(T.join(","),T);
 }
 distinctSubgroups+=sg.size;
 for(const T of sg.values()){
   const ts=new Set(T), I=elts.map(x=>canon(x,T));
   for(let H=1;H<=4;H++)for(let k=1;k<=H;k++){
     const UHi=new Set(elts.map(x=>mul(x,p**H)));
     const V=T.filter(x=>UHi.has(x)), pkT=[...new Set(T.map(x=>mul(x,p**k)))];
     const map=new Map();
     for(const x of elts){
       const v=mul(x,p**(H-k)), pv=mul(v,p**k);
       if(!ts.has(pv))continue;
       const im=canon(pv,pkT), c=I[v];
       if(map.has(c))A(map.get(c)===im,"well-defined lift mod p^k T");
       map.set(c,im);
     }
     const actual=[...new Set(V.map(x=>canon(x,pkT)))].sort((a,b)=>a-b);
     const seen=[...new Set(map.values())].sort((a,b)=>a-b);
     A(actual.join()===seen.join(),"right source surjects onto hidden finite-cap classes");
     const cap=T.length/pkT.length, seenCap=(T.length/V.length)*map.size;
     A(cap<=seenCap,"cap theorem");
     if(cap<seenCap)strictUpperBounds++;
     if(cap>T.length/V.length)mandatoryCor++;
     exactArrows++;
   }
 }
}
console.log(JSON.stringify({exactArrows,distinctSubgroups,strictUpperBounds,mandatoryCor,maxGroup,scope:"Finite algebra consistency only; no native measured EX value."},null,2));
