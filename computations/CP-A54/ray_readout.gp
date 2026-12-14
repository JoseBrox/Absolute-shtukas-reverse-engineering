\\ A-044: degree-eight restriction of actual Y4, not a transfer.
default(parisizemax,2000000000);default(realprecision,100);
\\ Check a compact principal generator without expanding huge unit powers.
checkrelation(N,I,d,z,PS,M)={
 my(F=idealfactor(N,I),primes=Vec(F[,1]),nf=matsize(z)[1],f,B,C,b,pr,v,y,j,t,sg=vector(N.sign[1],j,1),n);
 for(k=1,nf,f=idealfactor(N,z[k,1]);primes=concat(primes,Vec(f[,1])));
 primes=Set(primes);
 for(j=1,#primes,pr=primes[j];
   if(sum(k=1,nf,z[k,2]*nfeltval(N,z[k,1],pr))!=d*idealval(N,I,pr),error("ideal mismatch"))
 );
 for(j=1,#PS,pr=PS[j];n=pr.e*valuation(M,pr.p);
   B=idealstar(N,idealpow(N,pr,n),2);C=B.cyc;b=vectorv(#C,j,0);v=0;
   for(k=1,nf,t=nfeltval(N,z[k,1],pr,&y);v+=z[k,2]*t;
     b+=z[k,2]*ideallog(N,y,B)
   );
   if(v || sum(k=1,#C,b[k]%C[k]!=0),error("bad compact ray congruence"))
 );
 for(k=1,nf,if(z[k,2]%2,sg=vector(#sg,j,sg[j]*nfeltsign(N,z[k,1],j))));
 if(sg!=vector(#sg,j,1),error("bad compact real sign"));
 return(1);
};
main()={
 my(S=[2,3,5,7,17,43],mu=119/215,lam=96/215,P,B,N,w,v,s,u,A,M,R,C,fac,pr,bits,sg,z,d,i,q,rows=List(),nr,ar,relation,PS,rho);
 P=y^8-119*215^3*y^4-119*576*215^5;
 if(!polisirreducible(P),error("field reducible"));
 B=bnfinit(P,1);N=B.nf;
 print("base P ",P," signature ",N.sign," disc ",N.disc," nf certificate ",nfcertify(N));
 w=Mod(y,P);v=2*w/215;s=(v^4-8*mu)/(4*(1+mu));u=v^2/(2*(1+s));
 if(s^2!=mu||u^2!=s||u^4!=mu||v^2!=2*u*(1+u^2),error("field identity"));
 A=u*(160+215*s);
 print("radicand A ",lift(A)," norm ",nfeltnorm(N,A));
 M=32*3*5*7*17*43; ar=vector(N.sign[1],j,1);
 R=bnrinit(B,[M,ar],1);C=R.cyc;print("ray cyclic factors ",C);print("class cyclic factors ",B.cyc);
 PS=concat(vector(#S,j,idealprimedec(N,S[j])));nr=#PS;
 for(i=1,#C,
   if(valuation(C[i],2)>=3 || valuation(C[i],2)==0,next);
   d=C[i];fac=idealfactor(N,R.gen[i]);
   bits=vector(8,j,0);
   for(k=1,matsize(fac)[1],
     pr=fac[k,1];if(M%pr.p==0,error("not coprime"));
     if(fac[k,2]%2,
       bits[1]= (bits[1]+1-nfislocalpower(N,pr,A,2))%2;
       for(j=1,7, q=if(j==1,-1,S[j-1]);bits[j+1]=(bits[j+1]+1-nfislocalpower(N,pr,q,2))%2)
     )
   );
   print("candidate restriction row ",[i,d,bits]);
   if(!sum(j=1,8,bits[j]),next);
   relation=bnrisprincipal(R,idealpow(N,R.gen[i],d),5);
   if(relation[1]!=vectorv(#C,j,0),error("not principal"));
   z=relation[2];
   if(!checkrelation(N,R.gen[i],d,z,PS,M),error("failed compact certificate"));
      print("CERTIFIED relation ",[i,d,bits]);
   print("ideal HNF ",idealhnf(N,R.gen[i]));
   print("generator z ",z);
   listput(rows,bits)
 );
 print("all exact exclusion rows ",Vec(rows));
 print("completed exact necessary constraints; no class group completeness claimed");
};
iferr(main(),err,print("FAIL ",err);quit(1));quit(0);
