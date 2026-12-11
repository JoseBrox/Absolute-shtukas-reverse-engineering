"""Finite exact tests of the coherent dualizing ratio-chart trace; not a syntomic trace."""
from itertools import product

def mul(a,b,c):
 m=len(a);out=[0]*m
 for i,j in product(range(m),repeat=2):out[(i+j)%m]+=a[i]*b[j]*(c if i+j>=m else 1)
 return out

def run():
 count=0
 for m,z,u in product(range(1,13),[-3,-2,2,3],[-1,1,5]):
  S=z**m*u
  E=[[int(i==j) for i in range(m)] for j in range(m)]
  I=lambda a:[z**i*x for i,x in enumerate(a)]
  adj=lambda b:[z**(m-1-i)*x for i,x in enumerate(b)]
  for a,b in product(E,repeat=2):
   assert mul(I(a),I(b),u)==I(mul(a,b,S))
   assert mul(I(a),b,u)[m-1]==mul(a,adj(b),S)[m-1]
   # Ordinary trace = coefficient extractor after multiplication by the derivative.
   derC=[0]*(m-1)+[m];derD=derC
   assert mul(derC,a,S)[m-1]==m*a[0]
   assert mul(derD,b,u)[m-1]==m*b[0]
   assert m*I(a)[0]==m*a[0]
   count+=1
 print('exact coherent trace basis tests',count)
if __name__=='__main__':run()
