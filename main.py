from math import gcd,isqrt;import os
def t(n):
 for p in range(2,62):
  if n%p<1:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in range(2,38):
  x=pow(a,d,n)
  if x-1 and x+1-n:
   for _ in range(s-1):
    x=x*x%n
    if x+1==n:break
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
    for _ in range(512):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=512
   r*=2
  if g==n:
   g=1
   while g<2:ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
  c+=1
def v(n,d):
 if t(n):d[n]=d.get(n,0)+1;return
 r=isqrt(n)
 if r*r==n:v(r,d);v(r,d);return
 p=o(n);v(p,d);v(n//p,d)
def w(x):
 d={};v(x,d);s=1
 for p,e in d.items():s*=(p**-~e-1)//(p-1)
 return s
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I)if'.i'in x][0]
a=[*map(int,open(I+'/'+f).read().split())][1:]
C={}
for x in a:C[x]=C.get(x)or w(x)
os.makedirs(O,exist_ok=1)
open(O+'/'+f[:-3]+'.out','w').write('\n'.join(map(str,map(C.get,a)))+'\n')
