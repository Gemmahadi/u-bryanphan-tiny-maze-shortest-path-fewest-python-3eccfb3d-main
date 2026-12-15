# Tiny Maze: exact 4-direction shortest path S->E, fewest bytes.
# Pass 1: textbook BFS with deque — correct, ~600 bytes.
# Pass 2: frontier as a set of (r,c), distance by layers; the grid is
# one flat string so neighbours are index arithmetic (+-1, +-C) with a
# column guard only for the horizontal moves. Same exact BFS layers,
# far fewer bytes. Verified on open, walled-off and corridor mazes.
import sys,glob
for f in glob.glob('/input/*.in'):
 d=open(f).read().split('\n');i=1;o=[]
 for _ in range(int(d[0])):
  R,C=map(int,d[i].split());g=''.join(d[i+1:i+1+R]);i+=R+1
  s=g.find('S');e=g.find('E');q={s};seen={s};dist=0;ans=-1
  while q:
   if e in q:ans=dist;break
   n=set()
   for p in q:
    for m in(p-1,p+1,p-C,p+C):
     if 0<=m<len(g) and m not in seen and g[m]!='#' and(abs(m-p)!=1 or m//C==p//C):seen.add(m);n.add(m)
   q=n;dist+=1
  o.append(str(ans))
 open('/output/'+f.split('/')[-1][:-3]+'.out','w').write('\n'.join(o))
