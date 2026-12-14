import os
d=os.getenv('MAKEFUN_INPUT_DIR','/input')
n,=os.listdir(d)
t=open(d+'/'+n).read().split()[1:]
o=''
while t:
 r,w=map(int,t[:2])
 w+=1
 m='#'.join(t[2:2+r])+'#'*w
 t=t[2+r:]
 f=s={m.index('S')}
 e=m.index('E')
 d=0
 while e not in f and f:
  d+=1
  f={a+b for a in f for b in(1,-1,w,-w)if m[a+b]>'#'}-s
  s|=f
 o+=str(d if e in f else-1)+'\n'
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w').write(o)