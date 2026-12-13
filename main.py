import glob;f,=glob.glob('/input/*')
a=[*open(f)][1:];w=open(f'/output/{f[7:-2]}out','w')
while a:
 r,t=map(int,a[0].split());m=s=e=d=0
 for c in''.join(a[1:r+1]):m+=m+(c>'#');s+=s+(c>'R');e+=e+(c=='E')
 while s&e==0<s:m-=s;s=(s<<1|s>>1|s<<t+1|s>>t+1)&m;d+=1
 a=a[r+1:];print(s and d or-1,file=w)