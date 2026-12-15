# Padding rows with walls lets BFS expand layer by layer safely, so the first time E is reached its distance is the shortest path.
import os
f=os.listdir('/input')[0]
t=iter(open('/input/'+f).read().split()[1:])
o=''
for r in t:
 w=int(next(t))+1
 s='#'*w+'#'.join(next(t)for _ in range(int(r)))+'#'*w
 e=s.find('E');q={s.find('S')};v=set();d=0
 while q and e not in q:v|=q;q={p+n for p in q for n in(1,-1,w,-w)if s[p+n]!='#'}-v;d+=1
 o+=str(d if e in q else-1)+'\n'
os.makedirs('/output',exist_ok=1)
open('/output/'+f[:-2]+'out','w').write(o)