import json,os,sys,urllib.request as U
ST=[];JP=[]
for q in range(32):
 r=q>>2;f=((q&3)<<1)|(r&1);a=[];c=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+dr,f+df;a.append(x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1)
  x,y=r+2*dr,f+2*df;c.append(x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1)
 ST.append(a);JP.append(c)
NM=["abcdefgh"[((q&3)<<1)|((q>>2)&1)]+str((q>>2)+1)for q in range(32)]
AD=[0,0,2,4,7,11,16,0]
def pm(q):
 r=q>>2;f=((q&3)<<1)|(r&1);v=AD[r]+(4 if 2<=r<=5 and 2<=f<=5 else 0)-(2 if f in(0,7)else 0)
 return v+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 6 if r==6 else 0)
PM=[pm(q)for q in range(32)]
PK=[3*(min(((q&3)<<1)|((q>>2)&1),7-(((q&3)<<1)|((q>>2)&1)))+min(q>>2,7-(q>>2)))-6 for q in range(32)]
BM=[100+p for p in PM];BK=[185+p for p in PK]
TT={};ND=[0];LIM=[9999]
class A(Exception):pass
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;R=[]
 def J(q,kg,oc,tm,p):
  a=0
  for d in((0,1,2,3)if kg else((0,1)if s==0 else(2,3))):
   l=JP[q][d]
   if l<0 or oc>>l&1:continue
   m=ST[q][d]
   if not tm>>m&1:continue
   a=1;nt=tm&~(1<<m);cr=not kg and(l>=28 if s==0 else l<4)
   if cr:R.append((p+[l],nt,1))
   else:J(l,kg,oc&~(1<<m),nt,p+[l])
  if not a and len(p)>1:R.append((p,tm,0))
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;J(q,k>>q&1,o&~(1<<q),t,[q])
 out=[]
 if R:
  for p,nt,cr in R:
   e=p[-1];f=p[0];cm=t^nt;sc=8 if cr else 0;z=cm
   while z:
    l=z&-z;sc+=18 if k>>(l.bit_length()-1)&1 else 10;z^=l
   nb,nw=(b&~(1<<f))|(1<<e),nt
   if s:nb,nw=nt,(w&~(1<<f))|(1<<e)
   nk=k&~cm&~(1<<f)
   if cr or k>>f&1:nk|=1<<e
   out.append((nb,nw,nk,p,sc,1))
  return out
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=k>>q&1
  for d in((0,1,2,3)if kg else((0,1)if s==0 else(2,3))):
   e=ST[q][d]
   if e<0 or o>>e&1:continue
   cr=not kg and(e>=28 if s==0 else e<4)
   nb,nw=(b&~(1<<q))|(1<<e),w
   if s:nb,nw=b,(w&~(1<<q))|(1<<e)
   nk=k&~(1<<q)
   if cr or kg:nk|=1<<e
   out.append((nb,nw,nk,(q,e),9 if cr else 0,0))
 return out
def E(b,w,k,s,q):
 v=0;m=b
 while m:
  l=m&-m;x=l.bit_length()-1;m^=l;v+=BK[x]if k>>x&1 else BM[x]
 m=w
 while m:
  l=m&-m;x=l.bit_length()-1;m^=l;v-=BK[31-x]if k>>x&1 else BM[31-x]
 return v if s==0 else-v
def S(b,w,k,s,d,a,be,p,q):
 ND[0]+=1
 if ND[0]>LIM[0]:raise A()
 if q>=40:return 0
 ms=G(b,w,k,s)
 if not ms:return-100000+p
 if d<=0 and not ms[0][5]:return E(b,w,k,s,q)
 key=(b,w,k,s);tm=None;en=TT.get(key)
 if en and en[0]>=d:tm=en[2]
 ms.sort(key=lambda x:x[4]+(999 if x[3]==tm else 0),reverse=True)
 bs=-10**9;bp=ms[0][3];one=len(ms)==1
 for nb,nw,nk,pt,sc,ic in ms:
  nd=d if one or d<=0 else d-1
  v=-S(nb,nw,nk,s^1,nd,-be,-a,p+1,0 if ic else q+1)
  if v>bs:bs=v;bp=pt
  if v>a:a=v
  if a>=be:break
 if d>0:TT[key]=(d,bs,bp)
 return bs
def choose(ps):
 f=ps.split();bd=f[0];s=0 if f[1]=='b'else 1;q=int(f[2]);b=w=k=0
 for i,ch in enumerate(bd):
  if ch=='b':b|=1<<i
  elif ch=='B':b|=1<<i;k|=1<<i
  elif ch=='w':w|=1<<i
  elif ch=='W':w|=1<<i;k|=1<<i
 ms=G(b,w,k,s)
 if len(ms)==1:return "".join(NM[x]for x in ms[0][3])
 pc=bin(b|w).count('1');LIM[0]=6500 if pc>14 else 10000 if pc>8 else 16000
 if len(TT)>300000:TT.clear()
 ND[0]=0;bp=ms[0][3]
 for d in range(1,17):
  try:S(b,w,k,s,d,-10**9,10**9,0,q)
  except A:break
  en=TT.get((b,w,k,s))
  if en:bp=en[2]
 return "".join(NM[x]for x in bp)
V=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL")
def post(pa,bo):
 rq=U.Request(V+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with U.urlopen(rq)as r:return json.load(r)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv=choose(g["position"])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
