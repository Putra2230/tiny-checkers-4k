import json,os,sys,urllib.request as r
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=r.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with r.urlopen(q) as s:return json.load(s)
A=[0,0,2,4,7,11,16,0];S=[];J=[];MP=[0]*32;KP=[0]*32
for s in range(32):
 t=s//4;f=s%4*2+t%2;m=A[t]
 if 2<=t<=5 and 2<=f<=5:m+=3
 if f%7==0:m-=1
 if t==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 MP[s]=m;KP[s]=3*(min(f,7-f)+min(t,7-t))-6
 for x,y in((1,1),(-1,1),(1,-1),(-1,-1)):
  a,c=f+x,t+y;S+=[c*4+a//2 if 0<=a<8 and 0<=c<8 else -1]
  a,c=f+2*x,t+2*y;J+=[c*4+a//2 if 0<=a<8 and 0<=c<8 else -1]
W=15<<28,15
KV=130;MA=100000
TT={};ND=[0];BD=[12000]
class X(Exception):pass
def jp(f,q,g,sd,o,t,a,out):
 ds=(0,1,2,3) if g else((0,1) if sd==0 else(2,3))
 y=0
 for d in ds:
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  m=S[q*4+d]
  if not t>>m&1:continue
  y=1;v=a|1<<m
  if not g and W[sd]>>l&1:
   u=(f,l,v)
   if u not in out:out.append(u)
  else:jp(f,l,g,sd,o^1<<m,t^1<<m,v,out)
 if not y and a:
  u=(f,q,a)
  if u not in out:out.append(u)
def gn(b,w,k,sd):
 u=b if sd==0 else w;t=w if sd==0 else b;o=b|w;c=[]
 m=u
 while m:
  i=m&-m;q=i.bit_length()-1;m^=i;jp(q,q,k>>q&1,sd,o^i,t,0,c)
 if c:return c,1
 v=[];m=u
 while m:
  i=m&-m;q=i.bit_length()-1;m^=i;g=k>>q&1
  for d in((0,1,2,3) if g else((0,1) if sd==0 else(2,3))):
   z=S[q*4+d]
   if z>=0 and not o>>z&1:v.append((q,z,0))
 return v,0
def ap(b,w,k,sd,f,t,a):
 x=1<<f;y=1<<t
 if sd==0:b=b^x|y;w&=~a
 else:w=w^x|y;b&=~a
 z=k&~a
 if k>>f&1:z=z&~x|y
 elif W[sd]>>t&1:z|=y
 return b,w,z
def ev(b,w,k,sd):
 m=p=0;n=b
 while n:
  i=n&-n;q=i.bit_length()-1;n^=i
  if k>>q&1:m+=KV;p+=KP[q]
  else:m+=100;p+=MP[q]
 n=w
 while n:
  i=n&-n;q=i.bit_length()-1;n^=i
  if k>>q&1:m-=KV;p-=KP[31-q]
  else:m-=100;p-=MP[31-q]
 s=m+p+int(m*(24-(b|w).bit_count())/96)
 return s if sd==0 else -s
def sr(b,w,k,sd,q,pl,dp,al,be,py):
 ND[0]+=1
 if ND[0]>=BD[0]:raise X
 if q>=40:return 0
 mv,cp=gn(b,w,k,sd)
 if not mv:return -MA+py
 if pl>=400:return 0
 if dp<=0 and not cp:return ev(b,w,k,sd)
 ky=b|w<<32|k<<64|sd<<96|q<<97|(pl-336 if pl>336 else 0)<<103
 e=TT.get(ky);tm=None
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
  tm=e[3]
 elif e:tm=e[3]
 mv.sort(key=lambda v:(-1000000 if v==tm else 0)-(1000+v[2].bit_count()*100 if v[2] else 0)-(500 if not k>>v[0]&1 and W[sd]>>v[1]&1 else 0))
 bs=-MA-1;bmv=mv[0];a0=al
 for f,t,a in mv:
  nb,nw,nk=ap(b,w,k,sd,f,t,a)
  s=-sr(nb,nw,nk,sd^1,0 if a else q+1,pl+1,dp-1,-be,-al,py+1)
  if s>bs:bs=s;bmv=(f,t,a)
  if s>al:al=s
  if al>=be:break
 fl=0 if bs>a0 and bs<be else 1 if bs>=be else 2
 TT[ky]=(dp,bs,fl,bmv)
 return bs
def bm(b,w,k,sd,q,pl,gm):
 mv,cp=gn(b,w,k,sd)
 if not mv:return None
 if len(mv)==1:return mv[0]
 n=(b|w).bit_count()
 B=8000 if n>19 else 11000 if n>13 else 18000 if n>8 else 24000
 BD[0]=B*(1 if gm<7 else .7 if gm<13 else .5)
 if len(TT)>300000:TT.clear()
 bs=mv[0];sc={}
 for d in range(1,33):
  ND[0]=0
  try:
   al=-MA-1
   for v in mv:
    f,t,a=v
    nb,nw,nk=ap(b,w,k,sd,f,t,a)
    s=-sr(nb,nw,nk,sd^1,0 if a else q+1,pl+1,d-1,-MA-1,-al,1)
    sc[v]=s
    if s>al:al=s
   mv.sort(key=lambda v:-sc[v])
   bs=mv[0]
   if sc[bs]>=MA-100:break
  except X:break
 return bs
def I(n):return (ord(n[1])-49)*4+(ord(n[0])-97)//2
def ps(mv):
 sq=[I(mv[i:i+2]) for i in range(0,len(mv),2)];t=0
 for a,c in zip(sq,sq[1:]):
  f1=(a%4)*2+(a//4)%2;r1=a//4;f2=(c%4)*2+(c//4)%2;r2=c//4
  if r2-r1 in(2,-2):t|=1<<((r1+r2)//2*4+(f1+f2)//4)
 return sq[0],sq[-1],t
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();s=p[0];b=w=k=0
  for i,ch in enumerate(s):
   if ch=="b":b|=1<<i
   elif ch=="B":b|=1<<i;k|=1<<i
   elif ch=="w":w|=1<<i
   elif ch=="W":w|=1<<i;k|=1<<i
  sd=0 if p[1]=="b" else 1
  mv=bm(b,w,k,sd,int(p[2]),g["plies"],g["game"])
  ch=None
  if mv:
   for lm in g["legal_moves"]:
    if ps(lm)==mv:ch=lm;break
  g=P("/move",{"game":g["game"],"move":ch or g["legal_moves"][0]})
 print(g["game"],g["clock_left_ms"],file=sys.stderr)
