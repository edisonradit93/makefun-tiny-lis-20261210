import os
from bisect import*
f=os.listdir('/input')[0]
o=open(f'/output/{f[:-3]}.out','w')
for l in list(open('/input/'+f))[2::2]:
 d=[]
 for x in map(int,l.split()):i=bisect_left(d,x);d[i:i+1]=[x]
 print(len(d),file=o)