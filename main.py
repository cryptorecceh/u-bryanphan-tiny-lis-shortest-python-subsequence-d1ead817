import os;from bisect import*;f=os.listdir('/input')[0];a=[*map(int,open('/input/'+f).read().split())];w=open('/output/'+f[:-2]+'out','w');i=1
for _ in[0]*a[0]:
 d=[]
 for v in a[i+1:i+1+a[i]]:d[(j:=bisect_left(d,v)):j+1]=v,
 i=a[i]+i+1
 print(len(d),file=w)