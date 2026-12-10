import os,bisect as b
p="/input/";f=os.listdir(p)[0];d=list(map(int,open(p+f).read().split()));o=[];i=1
for _ in range(d[0]):
 n=d[i];t=[]
 for x in d[i+1:i+n+1]:
  j=b.bisect_left(t,x)
  t.append(x) if j==len(t) else t.__setitem__(j,x)
 o.append(str(len(t)));i+=n+1
os.makedirs("/output",exist_ok=1);open("/output/"+f[:-3]+".out","w").write("\n".join(o))
