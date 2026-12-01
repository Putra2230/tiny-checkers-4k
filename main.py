import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL","")
def P(p,b):
 if not U:sys.exit("e")
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(p+":"+str(e))
R=lambda i:i>>2
F=lambda i:(i&3)*2+((i>>2)&1)
I=lambda r,f:r*4+((f-(r&1))>>1)
S=[-1]*128;J=[-1]*128
A=[1,1,-1,-1];B=[-1,1,-1,1]
for i in range(32):
 r=R(i);f=F(i)
 for d in range(4):
  a=r+A[d];b=f+B[d]
  if 0<=a<8 and 0<=b<8:S[i*4+d]=I(a,b)
  c=a+A[d];e=b+B[d]
  if 0<=c<8 and 0<=e<8:J[i*4+d]=I(c,e)
V=[0,0,2,4,7,11,16,0]
MB=[0]*32;MW=[0]*32;KB=[0]*32
for i in range(32):
 r=R(i);f=F(i);v=V[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 MB[i]=v;KB[i]=3*(min(f,7-f)+min(r,7-r))-6
for i in range(32):
 r=R(i);f=F(i);MW[i]=MB[I(7-r,7-f)]
def ps(t):
 a=[I(int(t[i+1])-1,ord(t[i])-97) for i in range(0,len(t),2)]
 c=0
 for x,y in zip(a,a[1:]):
  if abs(R(x)-R(y))==2:
   r=(R(x)+R(y))//2;f=(F(x)+F(y))//2;c|=1<<I(r,f)
 return a[0],c,a[-1]
def jm(c,s,g,f,l,o,t,k,mv,cr):
 w=0
 for d in range(f,l+1):
  n=J[c*4+d]
  if n<0 or o>>n&1:continue
  e=S[c*4+d]
  if not t>>e&1:continue
  w=1;u=k|1<<e
  if not g and cr>>n&1:mv.append((s,u,n))
  else:jm(n,s,g,f,l,o&~(1<<e),t&~(1<<e),u,mv,cr)
 if not w and k:mv.append((s,k,c))
def gn(b,w,k,sd):
 u=b if sd==0 else w;t=w if sd==0 else b;o=b|w;cr=4026531840 if sd==0 else 15;m=[]
 v=u
 while v:
  q=v&-v;v^=q;s=q.bit_length()-1;g=(k>>s)&1;f=0 if g or sd==0 else 2;l=3 if g or sd==1 else 1
  jm(s,s,g,f,l,o^q,t,0,m,cr)
 if m:m.sort();return list(dict.fromkeys(m)),1
 v=u
 while v:
  q=v&-v;v^=q;s=q.bit_length()-1;g=(k>>s)&1;f=0 if g or sd==0 else 2;l=3 if g or sd==1 else 1
  for d in range(f,l+1):
   x=S[s*4+d]
   if x>=0 and not o>>x&1:m.append((s,0,x))
 return m,0
def ap(b,w,k,sd,m):
 a,c,d=m;g=(k>>a)&1;n=k&~(1<<a)&~c
 if g or (d>27 if sd==0 else d<4):n|=1<<d
 if sd==0:return b&~(1<<a)|(1<<d),w&~c,n,1
 return b&~c,w&~(1<<a)|(1<<d),n,0
def ev(b,w,k,sd):
 M=0;P=0;n=0;x=b|w
 while x:
  q=x&-x;x^=q;s=q.bit_length()-1;n+=1;g=(k>>s)&1;v=130 if g else 100
  if b>>s&1:M+=v;P+=KB[s] if g else MB[s]
  else:M-=v;P-=KB[s] if g else MW[s]
 s=M+P+M*(24-n)//96
 return s if sd==0 else -s
TT={}
C=[0];N=[0]
class X(Exception):pass
def sr(b,w,k,sd,q,d,al,be):
 C[0]+=1
 if C[0]>N[0]:raise X
 if q>=40:return 0
 y=(b,w,k,sd,q);e=TT.get(y)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 if d<=0:return ev(b,w,k,sd)
 mv,cp=gn(b,w,k,sd)
 if not mv:return -100000-d
 nd=d if cp else d-1
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 a=al;bs=-1000000;bb=None
 for m in mv:
  p2,r2,s2,t2=ap(b,w,k,sd,m)
  v=-sr(p2,r2,s2,t2,0 if m[1] else q+1,nd,-be,-a)
  if v>bs:bs=v;bb=m
  if v>a:a=v
  if a>=be:break
 TT[y]=(d,bs,0 if al<bs<be else 1 if bs>=be else 2,bb)
 return bs
def bm(b,w,k,sd,q,pl,gm=0):
 n=(b|w).bit_count()
 t=8000 if n>19 else 11000 if n>13 else 18000 if n>8 else 24000
 N[0]=int(t*(1 if gm<7 else .7 if gm<13 else .5));C[0]=0
 mv,cp=gn(b,w,k,sd)
 if len(mv)==1:return mv[0]
 mv.sort(key=lambda m:-m[1].bit_count())
 be=mv[0];d=1
 while d<64:
  try:
   a=-1000000;bb=mv[0]
   for m in mv:
    p2,r2,s2,t2=ap(b,w,k,sd,m)
    v=-sr(p2,r2,s2,t2,0 if m[1] else q+1,d-1,-1000000,-a)
    if v>a:a=v;bb=m
   be=bb;d+=1
   mv.remove(be);mv.insert(0,be)
  except X:break
 return be
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=g["position"].split();b=w=k=0
  for i,ch in enumerate(s[0]):
   if ch!=".":
    v=1<<i
    if ch in "bB":b|=v
    else:w|=v
    if ch.isupper():k|=v
  m=bm(b,w,k,0 if s[1]=="b" else 1,int(s[2]),g["plies"],g["game"])
  c=g["legal_moves"][0]
  for lm in g["legal_moves"]:
   if ps(lm)==m:c=lm;break
  g=P("/move",{"game":g["game"],"move":c})
