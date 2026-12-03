import json,os
from urllib.request import urlopen,Request
E=os.getenv("MAKEFUN_ENV_URL")
def post(p,b):
 return json.load(urlopen(Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})))
NB=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;nb=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  nb.append((r+dr)*4+(f+df)//2 if 0<=r+dr<8 and 0<=f+df<8 else-1)
 NB.append(nb)
JP=[[NB[NB[i][d]][d]if NB[i][d]>=0 else-1 for d in range(4)]for i in range(32)]
PST=[];KST=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 PST.append(100+(0,5,11,19,29,41,55,0)[r]+(4 if 2<=f<=5 else 0)+(7,2,0,0,0,0,0,0)[r])
 KST.append(300+4*(3-abs(2*r-7)//2)+2*(3-abs(2*f-7)//2))
def G(B,BK,W,WK,sd):
 occ=B|BK|W|WK
 men,kings,foe,fd,pr=(W,WK,B|BK,(2,3),0)if sd else(B,BK,W|WK,(0,1),7)
 mv=[];pl=[i for i in range(32)if(men|kings)>>i&1]
 def dfs(pos,occ,foe,cap,path,kg):
  ext=0
  for d in((0,1,2,3)if kg else fd):
   m=NB[pos][d];l=JP[pos][d]
   if l>=0 and foe>>m&1 and not occ>>l&1:
    ext=1;c2=cap|(1<<m)
    if not kg and l//4==pr:mv.append((path[0],l,c2,1,path+(l,)))
    else:dfs(l,occ^(1<<pos)^(1<<m)^(1<<l),foe^(1<<m),c2,path+(l,),kg)
  if not ext and cap:mv.append((path[0],pos,cap,0,path))
 for i in pl:dfs(i,occ,foe,0,(i,),kings>>i&1)
 if mv:return mv,1
 for i in pl:
  kg=kings>>i&1
  for d in((0,1,2,3)if kg else fd):
   l=NB[i][d]
   if l>=0 and not occ>>l&1:mv.append((i,l,0,1 if not kg and l//4==pr else 0,(i,l)))
 return mv,0
def A(B,BK,W,WK,sd,m):
 fr,to,cap,cr,_=m;f,t=1<<fr,1<<to
 if not sd:
  if B&f:B^=f;B|=t*(1-cr);BK|=t*cr
  else:BK^=f;BK|=t
  W&=~cap;WK&=~cap
 else:
  if W&f:W^=f;W|=t*(1-cr);WK|=t*cr
  else:WK^=f;WK|=t
  B&=~cap;BK&=~cap
 return B,BK,W,WK
def V(B,BK,W,WK,sd):
 s=0
 for i in range(32):
  if B>>i&1:s+=PST[i]
  if BK>>i&1:s+=KST[i]
  if W>>i&1:s-=PST[31-i]
  if WK>>i&1:s-=KST[31-i]
 bc,wc,bk,wk=B.bit_count(),W.bit_count(),BK.bit_count(),WK.bit_count();n=bc+wc+bk+wk
 if n<18:s+=(100*(bc-wc)+300*(bk-wk))*(18-n)//20
 return -s if sd else s
TT={};KL={};HS={};PATH=set();NODES=0;MATE=10**5
class Ab(Exception):pass
def O(mv,BK,WK,ttm,ply,sd):
 mv.sort(key=lambda m:-(HS.get((sd,m[0],m[1]),0)+4100*m[2].bit_count()+200*((BK|WK)&m[2]).bit_count()+2000*m[3]+((1<<28)if m==ttm else 0)+(1500 if KL.get(ply)==m else 0)))
def S(B,BK,W,WK,sd,dep,a,b,nc,ply):
 global NODES;NODES+=1
 if NODES>42e3:raise Ab
 if nc>=40:return 0
 key=(B,BK,W,WK,sd)
 if key in PATH:return 0
 mv,cp=G(B,BK,W,WK,sd)
 if not mv:return-MATE+ply
 if dep<=0 and not cp:return V(B,BK,W,WK,sd)
 ttm=None
 if dep>0:
  ent=TT.get(key)
  if ent:
   ttm=ent[3]
   if ent[0]>=dep and(ent[1]==0 or(ent[1]==1 and ent[2]>=b)or(ent[1]==2 and ent[2]<=a)):return ent[2]
 O(mv,BK,WK,ttm,ply,sd)
 PATH.add(key);best=-MATE;bm=mv[0];a0=a
 for k,m in enumerate(mv):
  nc2=0 if m[2] else nc+1
  if k==0:v=-S(*A(B,BK,W,WK,sd,m),sd^1,dep-1,-b,-a,nc2,ply+1)
  else:
   v=-S(*A(B,BK,W,WK,sd,m),sd^1,dep-1,-a-1,-a,nc2,ply+1)
   if a<v<b:v=-S(*A(B,BK,W,WK,sd,m),sd^1,dep-1,-b,-a,nc2,ply+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:KL[ply]=m;HS[(sd,m[0],m[1])]=HS.get((sd,m[0],m[1]),0)+dep*dep;break
 PATH.discard(key)
 if dep>0:TT[key]=(dep,1 if best>=b else 2 if best<=a0 else 0,best,bm)
 return best
def P(B,BK,W,WK,sd,nc):
 global NODES
 mv=G(B,BK,W,WK,sd)[0]
 if len(mv)==1:return mv[0]
 for d in(TT,KL,HS):d.clear()
 PATH.clear();NODES=0;best=mv[0];O(mv,BK,WK,None,0,sd)
 for dep in range(1,25):
  cur=mv[0];bs=-MATE;a=-MATE
  try:
   for m in mv:
    v=-S(*A(B,BK,W,WK,sd,m),sd^1,dep-1,-MATE,-a,0 if m[2] else nc+1,1)
    if v>bs:bs=v;cur=m
    if v>a:a=v
  except Ab:break
  best=cur;mv.remove(best);mv.insert(0,best)
  if bs>MATE-1000 or dep>=16:break
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();sd=ps[1]=="w";nc=int(ps[2]);B=BK=W=WK=0
  for i,ch in enumerate(ps[0]):
   B|=(ch=="b")<<i;BK|=(ch=="B")<<i;W|=(ch=="w")<<i;WK|=(ch=="W")<<i
  mv="".join("abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)for i in P(B,BK,W,WK,sd,nc)[4])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})