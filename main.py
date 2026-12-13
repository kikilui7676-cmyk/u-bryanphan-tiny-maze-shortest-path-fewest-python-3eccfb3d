def s(d):
 t=d.split();del t[0]
 while t:
  r,c=map(int,t[:2]);w=c+1;g='#'.join(t[2:2+r])+'#'*w;t=t[2+r:];i=g.index;v={i('S'):0};q=[*v]
  for x in q:
   for y in 1,-1,w,-w:
    if g[j:=x+y]>'#'and j not in v:v[j]=v[x]+1;q+=j,
  print(v.get(i('E'),-1))
import sys,os;o=open;p='/input/'
try:s(o(0).read())
except:
 for f in os.listdir(p):sys.stdout=o(f'/output/{f[:-3]}.out','w');s(o(p+f).read())