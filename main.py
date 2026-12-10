import os,bisect#tiny LIS
d="/input/";f=os.listdir(d)[0];a=list(map(int,open(d+f).read().split()));r=[];i=1
for _ in range(a[0]):
 n=a[i];t=[]
 for x in a[i+1:i+n+1]:
  j=bisect.bisect_left(t,x)
  t.append(x) if j==len(t) else t.__setitem__(j,x)
 r.append(str(len(t)));i+=n+1
os.makedirs("/output",exist_ok=1);open("/output/"+f[:-3]+".out","w").write("\n".join(r))
