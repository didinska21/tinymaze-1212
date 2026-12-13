import glob,re
a=''
for m in re.split(r'\d.*\n',open(q:=glob.glob('/input/*')[0]).read())[2:]:
 n=m.index('\n')+1;g=m+'#'*n;d={g.index('S'):0};b=[*d]
 for x in b:
  for y in x-n,x+n,x-1,x+1:
   if g[y]>'#'and y not in d:d[y]=d[x]+1;b+=y,
 a+=f'{d.get(g.index("E"),-1)}\n'
open(q.replace('in','out'),'w').write(a)
