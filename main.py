import os;f,=os.listdir('/input');a=open('/input/'+f);o=open('/output/'+f[:-2]+'out','w')
for _ in' '*int(next(a)):
 r,c=map(int,next(a).split());g='#'*c+''.join(next(a)for _ in' '*r)+'#'*c;s={g.find('S')};v=s;d=0
 while g.find('E')not in s and s:s={j for i in s for j in(i-1,i+1,i-c-1,i+c+1)if g[j]>'#'}-v;v|=s;d+=1
 print(-1 if g.find('E')not in s else d,file=o)