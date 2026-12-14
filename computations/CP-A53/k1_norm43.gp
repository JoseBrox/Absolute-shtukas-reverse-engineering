\\ BNF is a search oracle. The final extension checks are separate.
default(parisizemax,3000000000);default(realprecision,100);
main()={
 my(P=y^16-2304*y^14+2547936*y^12-2155382784*y^10+1923627159936*y^8-721934430289920*y^6+102109223550597120*y^4+12028459768941772800*y^2+1482955601072505753600,S=[2,3,5,7,17,43],B,N,R,C,n,PS,s,A,cc,Q,p,rhs,w,j,c,H,K,D,E,vals,want,found=0,cyclic,pp,Lp,T);
 addprimes([2,3,5,7,11,17,43,191,349,1069,47513]);
 if(!polisirreducible(P),error("bad field"));
 B=bnfinit(P,1);N=B.nf;
 cc=nfcertify(N);print("field discriminant ",B.disc," nf certificate ",cc);if(#cc,error("nf certificate failed"));
 R=bnrinit(B,1,1);C=R.cyc;n=#C;
 PS=concat(vector(#S,j,idealprimedec(N,S[j])));s=#PS;
 A=matrix(s+n,n,i,j,if(i<=s,bnrisprincipal(R,PS[i],0)[j],if(i-s==j,C[j],0)));
 print("class cyclic factors ",C);print("prime class rows ",A);
 for(q=1,1,
  Q=2^q;
  for(ip=6,6,
   if(found,break);p=S[ip];
   rhs=vectorv(s+n,i,if(i<=s,if(PS[i].p==p,Q/2*(PS[i].f%2),0),0));
   w=matsolvemod(A,Q,rhs);
   if(type(w)!="t_COL",next);
   w=lift(w%Q);print("candidate q,p,w ",[Q,p,w]);
   if(A*w%Q!=rhs%Q,error("character equation"));
   if(sum(i=1,n,w[i]%2)==0,next);
   j=1;while(w[j]%2==0,j++);c=lift(1/Mod(w[j],Q));
   H=matid(n);H[j,j]=Q;for(i=1,n,if(i!=j,H[j,i]=-lift(Mod(c*w[i],Q))));
   H=mathnf(H);if(abs(matdet(H))!=Q,error("kernel index"));
   print("kernel HNF ",H);print("constructing relative class field");
   K=bnrclassfield(R,H,1); print("relative polynomial ",lift(K));
   if(poldegree(K)!=Q,error("wrong degree"));
   D=rnfdisc(N,K);print("relative discriminant norm ",idealnorm(N,D[1]));
   if(idealnorm(N,D[1])!=1,error("ramified certificate"));
   if(matsize(nffactor(N,K))[1]!=1,error("relative reducible"));
   if(!rnfisabelian(N,K),error("not abelian"));
   E=rnfinit(N,K);
   cyclic=(Q==2);
   if(!cyclic,forprime(pp=2,101,if(!cyclic,
    Lp=idealprimedec(N,pp);
    for(jj=1,#Lp,T=rnfidealprimedec(E,Lp[jj]);if(#T==1 && T[1].e==Lp[jj].e && T[1].f==Q*Lp[jj].f,print("cyclicity inert prime ",[pp,jj]);cyclic=1;break))
   )));
   if(!cyclic,error("cyclicity unverified"));
   vals=vector(s,i,my(t=rnfidealprimedec(E,PS[i]));for(jj=1,#t,if(t[jj].e!=PS[i].e,error("ramified")));#t);
   want=vector(s,i,if(PS[i].p==p && PS[i].f%2,Q/2,Q));
   print("split counts ",vals);print("expected ",want);
   if(vals!=want,error("wrong splitting"));
   print("VERIFIED cyclic class-field certificate degree ",Q," for rational norm valuation ",p);
   found=1;break
  );
  if(found,break)
 );
 if(!found,error("NO explicit verified certificate in search"));return(found);
};
iferr(main(),err,print("CERTIFICATE FAILURE ",err);quit(1));
quit(0);
