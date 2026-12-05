import json,os
from urllib.request import Request,urlopen
E=os.getenv("MAKEFUN_ENV_URL")
def post(p,b):return json.load(urlopen(Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})))
NB=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;nb=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;nb.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else-1)
 NB.append(nb)
JP=[[NB[j][d]if j>=0 else-1 for d,j in enumerate(NB[i])]for i in range(32)]
def TG(P,Q):return(P&0xE0E0E0E)<<3|(P&0xFFFFFFF)<<4|(P&0x70707070)<<5|(Q&0x70707070)>>3|(Q&0xFFFFFFF0)>>4|(Q&0xE0E0E0E)>>5
PST=[100+2*(i>>2)**2+2*(i>>2)+5*(i%4%3>0)+6*(i<4)for i in range(32)]
KST=[230-3*abs(2*(i//4)-7)-2*(7,3,1,5,5,1,3,7)[i%8]for i in range(32)]
TT={};HS=[0]*2048;MATE=10**5
class Ab(Exception):pass
def V(B,BK,W,WK,sd):
 s=0;fr=~(B|BK|W|WK)&2**32-1
 for bb,tt,sg in((B,PST,1),(BK,KST,1),(W,PST,-1),(WK,KST,-1)):
  m=bb
  while m:i=(m&-m).bit_length()-1;m&=m-1;s+=sg*tt[i^31*(sg<0)]
 s+=6*((TG(B|BK,BK)&fr).bit_count()-(TG(WK,W|WK)&fr).bit_count())
 bc,wc,bk,wk=map(int.bit_count,(B,W,BK,WK));n=bc+wc+bk+wk
 s+=(100*(bc-wc)+230*(bk-wk))*(16-n)*(n<16)>>3
 return(1-2*sd)*s
def G(B,BK,W,WK,sd):
 mn,ks,foe,fd,pr=(W,WK,B|BK,(2,3),0)if sd else(B,BK,W|WK,(0,1),7)
 occ=B|BK|W|WK
 mv=[];pth=[];pl=[i for i in range(32)if(mn|ks)>>i&1]
 def dfs(q,occ,fo,cap,kg,pa):
  ext=0
  for d in(0,1,2,3)if kg else fd:
   m=NB[q][d];l=JP[q][d]
   if l>=0 and fo>>m&1>occ>>l&1:
    ext=1;c2=cap|(1<<m)
    if not kg and l//4==pr:mv.append(pa[0]|l<<5|1<<10|c2<<11);pth.append(pa+(l,))
    else:dfs(l,occ^1<<q^1<<m^1<<l,fo^1<<m,c2,kg,pa+(l,))
  if not ext and cap:mv.append(pa[0]|q<<5|cap<<11);pth.append(pa)
 for i in pl:dfs(i,occ,foe,0,ks>>i&1,(i,))
 if mv:return mv,1,pth
 for i in pl:
  for d in(0,1,2,3)if ks>>i&1 else fd:
   l=NB[i][d]
   if l>=0 and not occ>>l&1:mv.append(i|l<<5|(not ks>>i&1 and l//4==pr)<<10);pth.append((i,l))
 return mv,0,pth
def A(B,BK,W,WK,sd,m):
 f=1<<(m&31);t=1<<(m>>5&31);cap=m>>11;cr=m>>10&1
 if not sd:
  if B&f:B=B^f|t*(1-cr);BK|=t*cr
  else:BK^=f;BK|=t
  W&=~cap;WK&=~cap
 else:
  if W&f:W=W^f|t*(1-cr);WK|=t*cr
  else:WK^=f;WK|=t
  B&=~cap;BK&=~cap
 return B,BK,W,WK
def S(B,BK,W,WK,sd,dep,a,b,nc):
 global ND;ND+=1
 if ND>BUD:raise Ab
 if nc>=40:v=V(B,BK,W,WK,sd);return-12*(v>15)+12*(v<-15)
 mv,cp,_=G(B,BK,W,WK,sd)
 if not mv:return-MATE
 if dep<=0 and not cp:return V(B,BK,W,WK,sd)
 key=B<<96|BK<<64|W<<32|WK|sd<<128
 e=dep>0 and TT.get(key);ttm=e[3]if e else 0
 if e and e[0]>=dep and(e[1]==0 or e[1]==1 and e[2]>=b or e[1]==2 and e[2]<=a):return e[2]
 mv.sort(key=lambda m:-((m==ttm)*2**29+(m>>11).bit_count()*1300+HS[sd*1024|m&1023]>>3))
 bt=-MATE;bm=mv[0];a0=a
 for k,m in enumerate(mv):
  nb=A(B,BK,W,WK,sd,m);nc2=0 if m>>11 else nc+1;nd=dep-1+(m>>11>0 and dep>1)
  if k==0:v=-S(*nb,sd^1,nd,-b,-a,nc2)
  else:
   r=k>1 and not m>>11 and dep>2
   v=-S(*nb,sd^1,nd-r,-a-1,-a,nc2)
   if v>a and(v<b or r):v=-S(*nb,sd^1,nd,-b,-a,nc2)
  if v>bt:bt=v;bm=m
  if v>a:a=v
  if a>=b:HS[sd*1024|m&1023]+=dep*dep;break
 if dep>0:TT[key]=(dep,(bt>=b)or 2*(bt<=a0),bt,bm)
 return bt
def P(B,BK,W,WK,sd,nc):
 global ND,BUD
 mv,_,pth=G(B,BK,W,WK,sd);pm=dict(zip(mv,pth))
 if len(mv)==1:return pth[0]
 BUD=14e3+12e3*((B|BK|W|WK).bit_count()<=9)
 BUD-=BUD*2//5*(MV>20)
 BUD-=BUD//3*(MV>40)
 ND=0;best=mv[0]
 for dep in range(1,30):
  cur=mv[0];bs=-MATE;a=-MATE
  try:
   for m in mv:
    v=-S(*A(B,BK,W,WK,sd,m),sd^1,dep-1,-MATE,-a,0 if m>>11 else nc+1)
    if v>bs:bs=v;cur=m
    if v>a:a=v
  except Ab:break
  best=cur;mv.remove(best);mv.insert(0,best)
 return pm[best]
gid=MV=0
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  if g["game"]!=gid:gid=g["game"];MV=0;TT.clear()
  MV+=1
  ps=g["position"].split();sd=ps[1]=="w";nc=int(ps[2]);B=BK=W=WK=0
  for i,ch in enumerate(ps[0]):B|=(ch=="b")<<i;BK|=(ch=="B")<<i;W|=(ch=="w")<<i;WK|=(ch=="W")<<i
  mv="".join(chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)for i in P(B,BK,W,WK,sd,nc))
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
