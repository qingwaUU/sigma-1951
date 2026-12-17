import os
from math import gcd,isqrt
P=2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61
def t(n):
 for p in P:
  if n%p<1:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in 2,325,9375,28178,450775,9780504,1795265022:
  x=pow(a,d,n)
  if a%n<1 or x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def o(n):
 c=1
 while 1:
  y=2;r=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    ys=y;q=1
    for _ in range(min(512,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=512
   r*=2
  if g==n:
   g=1
   while g<2:ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if 1<g<n:return g
  c+=1
def v(n,d):
 if n>1:
  if t(n):d[n]=d.get(n,0)+1;return
  r=isqrt(n)
  if r*r==n:v(r,d);v(r,d);return
  p=o(n);v(p,d);v(n//p,d)
def w(x):
 d={}
 for p in P:
  if p*p>x:break
  while x%p<1:d[p]=d.get(p,0)+1;x//=p
 v(x,d);s=1
 for p,e in d.items():s*=(p**(e+1)-1)//(p-1)
 return s
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I)if x[-3:]=='.in'][0]
a=list(map(int,open(I+'/'+f).read().split()));a=a[1:a[0]+1]
C={}
for x in a:C[x]=C.get(x)or w(x)
os.makedirs(O,exist_ok=1)
open(O+'/'+f[:-3]+'.out','w').write('\n'.join(str(C[x])for x in a)+'\n')
