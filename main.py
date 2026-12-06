import json,os
from urllib.request import urlopen
E=os.getenv("MAKEFUN_ENV_URL")
def post(p,b):return json.load(urlopen(E+p,json.dumps(b).encode()))
NB=[]
for i in range(32):
 r=i>>2;f=(i%4)*2+r%2;p=r&1
 NB+=[[i+3+p if f>0>r-7 else-1,i+4+p if max(f,r)<7 else-1,i-5+p if f*r>0 else-1,i-4+p if f<7<r+7 else-1]]
def TG(P,Q):return((P&0xE0E0E0E)<<3|(P&0xFFFFFFF)<<4|(P&0x70707070)<<5|(Q&0x70707070)>>3|(Q&0xFFFFFFF0)>>4|(Q&0xE0E0E0E)>>5)&2**32-1
PST=[100+2*(i>>2)*((i>>2)+1)+9*(i%4%3>0)+10*(i<4)for i in range(32)]
KST=[250-3*abs(2*(i>>2)-7)-2*(7,3,1,5,5,1,3,7)[i%8]for i in range(32)]
PW=PST[::-1];KW=KST[::-1];RB=[0,0,6,16,30,48,70,96]
RW=[0]*32;WW=[0]*32
for i in range(32):
 j=31-i
 for d in 0,1:
  a=NB[j][d];b=NB[i][d+2]
  if a>=0:RW[j]|=1<<a|RW[a]
  if b>=0:WW[i]|=1<<b|WW[b]
TT={}
class Ab(Exception):pass
def V(B,BK,W,WK,sd):
 s=0;o=B|BK|W|WK
 for bb,tt,sg,cn,e in((B,PST,1,RW,W|WK),(BK,KST,1,0,0),(W,PW,-1,WW,B|BK),(WK,KW,-1,0,0)):
  m=bb
  while m:
   i=(m&-m).bit_length()-1;m&=m-1;s+=sg*tt[i]
   if cn and RB[(i^31*(sg<0))>>2] and not e&cn[i]:s+=sg*RB[(i^31*(sg<0))>>2]
 bc,wc,bk,wk=map(int.bit_count,(B,W,BK,WK));n=bc+wc+bk+wk;e=max(0,16-n)
 s+=(9+e//2)*((TG(B|BK,BK)&~o).bit_count()-(TG(WK,W|WK)&~o).bit_count())
 s+=(100*(bc-wc)+250*(bk-wk))*e>>3
 return(s,-s)[sd]
def G(B,BK,W,WK,sd,rt=0):
 mn,ks,foe,fd,pr=(W,WK,B|BK,(2,3),0)if sd else(B,BK,W|WK,(0,1),7)
 occ=B|BK|W|WK;al=mn|ks
 mv=[];pth=[];pa=[]
 adj=(TG(ks,al)if sd else TG(al,ks))&foe
 if TG(adj,adj)&~occ:
  def dfs(q,occ,fo,cap,kg):
   ext=0;nbq=NB[q]
   for d in(0,1,2,3)if kg else fd:
    m=nbq[d];l=NB[m][d]if m>=0 else-1
    if l>=0 and fo>>m&1>occ>>l&1:
     ext=1;c2=cap|(1<<m);pa.append(l)
     if not kg and l>>2==pr:
      mv.append(pa[0]|l<<5|1<<10|c2<<11)
      if rt:pth.append(tuple(pa))
     else:dfs(l,occ^1<<q^1<<m^1<<l,fo^1<<m,c2,kg)
     pa.pop()
   if not ext and cap:
    mv.append(pa[0]|q<<5|cap<<11)
    if rt:pth.append(tuple(pa))
  mm=al
  while mm:i=(mm&-mm).bit_length()-1;mm&=mm-1;pa=[i];dfs(i,occ,foe,0,ks>>i&1)
  if mv:return mv,pth
 mm=al
 while mm:
  i=(mm&-mm).bit_length()-1;mm&=mm-1
  for d in(0,1,2,3)if ks>>i&1 else fd:
   l=NB[i][d]
   if l>=0 and not occ>>l&1:
    mv.append(i|l<<5|(not ks>>i&1 and l>>2==pr)<<10)
    if rt:pth.append((i,l))
 return mv,pth
def A(B,BK,W,WK,sd,m):
 f=1<<(m&31);t=1<<(m>>5&31);c=m>>11;k=m>>10&1
 if sd:B,BK,W,WK=W,WK,B,BK
 if B&f:B^=f;B|=t*(1-k);BK|=t*k
 else:BK=BK^f|t
 W&=~c;WK&=~c
 return(W,WK,B,BK)if sd else(B,BK,W,WK)
def S(B,BK,W,WK,sd,dep,a,b,nc):
 global ND;ND+=1
 if ND>BUD:raise Ab
 if nc>=40:return-V(B,BK,W,WK,sd)//4
 mv,_=G(B,BK,W,WK,sd)
 if not mv:return-10**5
 if dep<=0 and not mv[0]>>11:return V(B,BK,W,WK,sd)
 key=B,BK,W,WK,sd
 e=dep>0 and TT.get(key);t=e and e[3]
 if e and e[0]>=dep and(e[2]>=b if e[1]==1 else e[2]<=a if e[1]==2 else 1):return e[2]
 mv.sort(key=lambda m:-((m==t)<<29+(m>>11).bit_count()<<10))
 bt=-10**5-1;z=a
 for k,m in enumerate(mv):
  nb=A(B,BK,W,WK,sd,m);n2=(nc+1)*(m>>11==0)
  r=k>1 and not m>>11 and dep>2
  v=-S(*nb,sd^1,dep-1-r,(-b,-a-1)[k>0],-a,n2)
  if k and a<v<b:v=-S(*nb,sd^1,dep-1,-b,-a,n2)
  if v>bt:bt=v;w=m
  if v>a:a=v
  if a>=b:break
 if dep>0:TT[key]=(dep,(bt>=b)+2*(bt<=z),bt,w)
 return bt
def P(B,BK,W,WK,sd,nc):
 global ND,BUD,TOT
 mv,pth=G(B,BK,W,WK,sd,1)
 if len(mv)==1:return pth[0]
 BUD=(6e3+460*GN+9e3*((B|BK|W|WK).bit_count()<=9))*min(1,max(.3,(12.5e6-TOT)/5e6))
 ND=0;best=mv[0]
 for dep in range(30):
  cur=mv[0];a=-10**5
  try:
   for m in sorted(mv,key=lambda m:m!=best):
    v=-S(*A(B,BK,W,WK,sd,m),sd^1,dep,-10**5,-a,(nc+1)*(m>>11==0))
    if v>a:a=v;cur=m
  except Ab:break
  best=cur
 TOT+=ND;return pth[mv.index(best)]
gid=GN=TOT=0
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  if g["game"]!=gid:gid=g["game"];GN+=1;TT.clear()
  ps=g["position"].split();sd=ps[1]=="w";bb=[0]*4
  for i,ch in enumerate(ps[0]):x="bBwW".find(ch);bb[x]|=(x>=0)<<i
  mv="".join(chr(97+(i%4)*2+(i>>2&1))+str(i//4+1)for i in P(*bb,sd,int(ps[2])))
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
