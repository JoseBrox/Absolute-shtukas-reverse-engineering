"""CB72 global Bockstein input: even monomial lift of the short w15 class."""
from pathlib import Path
import sys
sys.path[:0]=[str(Path(__file__).resolve().parents[1]/"CP-A39"),str(Path(__file__).resolve().parents[1])]
from a39 import *
count=0
for a,b,c,d in product(range(8),repeat=4):
 if not(a%2 and b%2==c%2==0 and d%4==1):continue
 # coefficient of X^(4-i)Y^i in (aX+cY)^(4-j)(bX+dY)^j
 def col(j):
  return [sum(comb(4-j,u)*comb(j,i-u)*a**(4-j-u)*c**u*b**(j-i+u)*d**(i-u) for u in range(5-j) if 0<=i-u<=j)%8 for i in range(5)]
 assert col(0)==[1,0,0,0,0] and col(4)==[0,0,0,0,1]
 assert col(2)==[4*(b//2%2),4*(b//2%2),1,4*(c//2%2),4*(c//2%2)]
 count+=1
assert count==128
for p in (2,3,5,7,17,43,0):
 assert hilp(1290,15,p)==hilp(25585,15,p)==0
print('short-class checks:',count,'matrix cases; 14 Hilbert symbols zero')
