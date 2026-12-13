import glob,re
o=''
for g in re.split(r'\d.*\n',open(p:=glob.glob('/input/*')[0]).read())[2:]:
 w=g.index('\n')+1;s=g+'#'*w;v={s.index('S'):0};f=[*v]
 for x in f:
  for j in x-1,x+1,x-w,x+w:
   if s[j]>'#'and j not in v:v[j]=v[x]+1;f+=j,
 o+=f"{v.get(s.index('E'),-1)}\n"
open(p.replace('in','out'),'w').write(o)
