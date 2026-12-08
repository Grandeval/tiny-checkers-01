import json,os,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL","")
def T(p,b):
 try:return json.loads(u.urlopen(E+p,json.dumps(b).encode()).read())
 except:return{}
def N(f,r,a,b,k):
 x,y=f+k*a,r+k*b
 return y*4+(x>>1)if not((x|y)&~7)else-1
S=[-1]*128;J=[-1]*128
for s in range(32):
 r,f=s>>2,(s&3)*2+((s>>2)&1)
 for d in range(4):
  a=-1 if d%2==0 else 1;b=1 if d<2 else-1
  S[s*4+d]=N(f,r,a,b,1);J[s*4+d]=N(f,r,a,b,2)
MN=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
KG=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
V=150;VL=[[100+x for x in MN],[V+x for x in KG]];VL+=[r[::-1]for r in VL]
ZB=[(i+1)*2654435761 for i in range(129)];ZS=ZB[128]
MT=10**5;MX=10000;B=W=K=0;sd=0;sc=mt=np=qu=nd=lm=hh=0;TT={};KL=[(0,0)]*128;HH=[0]*1024;UN=[]
def P(t):
 global B,W,K,sd,sc,mt,np,qu,hh
 p=t.split();B=W=K=sc=mt=np=0;hh=0
 for s,c in enumerate(p[0]):
  k='bBwW'.find(c)
  if k<0:continue
  q=1-2*(k>1)
  if k<2:B|=1<<s
  else:W|=1<<s
  if k&1:K|=1<<s
  sc+=q*VL[k][s];mt+=q*(V if k&1 else 100);np+=1;hh^=ZB[k*32+s]
 sd=0 if p[1]=='b'else 1
 if sd:hh^=ZS
 qu=int(p[2])
def G():
 u=(B,W)[sd];e=(W,B)[sd];o=B|W;out=[];p=u
 while p:
  b=p&-p;p^=b;s=b.bit_length()-1;k=(K>>s)&1
  d0,d1=(0,3)if k else(2*sd,2*sd+1)
  _J(s,s,k,d0,d1,o^b,e,0,out)
 if out:return out
 p=u
 while p:
  b=p&-p;p^=b;s=b.bit_length()-1;k=(K>>s)&1
  d0,d1=(0,3)if k else(2*sd,2*sd+1)
  for d in range(d0,d1+1):
   t=S[s*4+d]
   if t>=0 and not(o>>t)&1:
    out.append(s|(t<<5)|((1-k)*(t//4==7-7*sd)<<10))
 return out
def _J(a,s,k,d0,d1,o,e,tk,out):
 f=0
 for d in range(d0,d1+1):
  l=J[s*4+d]
  if l<0 or(o>>l)&1:continue
  m=S[s*4+d]
  if not(e>>m)&1:continue
  f=1;t2=tk|(1<<m)
  if(1-k)and l//4==7-7*sd:out.append(a|(l<<5)|(1<<10)|(t2<<11))
  else:_J(a,l,k,d0,d1,o&~(1<<m),e&~(1<<m),t2,out)
 if not f and tk:out.append(a|(s<<5)|(tk<<11))
def M(m):
 global B,W,K,sd,sc,mt,np,qu,hh
 f=m&31;t=(m>>5)&31;tk=m>>11;cr=(m>>10)&1
 UN.append((B,W,K,sc,mt,np,qu,hh));wk=(K>>f)&1;sg=1-sd*2
 sc-=sg*VL[sd*2+wk][f];hh^=ZB[(sd*2+wk)*32+f];c=tk
 while c:
  b=c&-c;c^=b;s=b.bit_length()-1;ck=(K>>s)&1;ci=(1-sd)*2+ck
  sc+=sg*VL[ci][s];hh^=ZB[ci*32+s];mt+=sg*(V if ck else 100);np-=1
 if sd==0:B^=(1<<f)|(1<<t);W&=~tk
 else:W^=(1<<f)|(1<<t);B&=~tk
 nk=wk or cr
 if wk:K^=(1<<f)|(1<<t)
 elif nk:K|=1<<t
 K&=~tk;sc+=sg*VL[sd*2+nk][t];hh^=ZB[(sd*2+nk)*32+t]
 if cr:mt+=sg*(V-100)
 qu=0 if tk else qu+1;sd^=1;hh^=ZS
def U():
 global B,W,K,sd,sc,mt,np,qu,hh
 B,W,K,sc,mt,np,qu,hh=UN.pop();sd^=1
def SR(d,al,be,pl):
 global nd
 nd+=1
 if nd>=lm>0:raise Exception
 if qu>=40:return 0
 ms=G()
 if not ms:return-MT+pl
 if d<=0 and not(ms[0]>>11):
  e=sc+mt*(24-np)//96;return e if sd==0 else-e
 k=hh^qu;en=TT.get(k);tt=0
 if en and en[1]>=d:
  s,_,fl,tt=en
  s+=pl*(s<-MT+1000)-pl*(s>MT-1000)
  if(fl==1)|(fl==2 and s>=be)|(fl==3 and s<=al):return s
 ms=sorted(ms,key=lambda m:(m!=tt,not(m>>11),-(m>>11).bit_count(),(m&1023)not in KL[pl],-HH[m&1023]));bs=-MT-1;bm=ms[0];a0=al
 for j,m in enumerate(ms):
  M(m)
  try:
   if j>2 and d>=3 and not(m>>11):
    s=-SR(d-2,-al-1,-al,pl+1)
    if s>al:s=-SR(d-1,-be,-al,pl+1)
   else:s=-SR(d-1,-be,-al,pl+1)
  finally:U()
  if s>bs:bs=s;bm=m
  if s>al:al=s
  if al>=be:
   if m<1024:
    c=m&1023;KL[pl]=(c,KL[pl][0]);HH[c]+=d*d
   break
 TT[k]=(bs-pl*(bs<-MT+1000)+pl*(bs>MT-1000),d,1+(bs>=be)+2*(bs<=a0),bm)
 if len(TT)>300000:TT.clear()
 return bs
def Q(s):return(int(s[1])-1)*4+((ord(s[0])-97)>>1)
def CH(lg):
 global nd,lm
 D={}
 for mv in lg:
  D[(Q(mv[:2]),Q(mv[-2:]))]=mv
 ms=G()
 if len(ms)==1:return D[((ms[0]&31),(ms[0]>>5)&31)]
 oc=ms;d=1
 while d<=64:
  nd=0;lm=MX*(d>1);al=-MT-1;sco=[]
  try:
   for c in oc:
    M(c)
    try:s=-SR(d-1,-MT-1,-al,1)
    finally:U()
    sco.append((s,c))
    if s>al:al=s
  except Exception:break
  sco.sort(key=lambda x:-x[0]);oc=[c for _,c in sco]
  if sco[0][0]>=MT-99:break
  d+=1
 return D[((oc[0]&31),(oc[0]>>5)&31)]
while(g:=T("/game",{})).get("status")!="done":
 while g.get("status")=="your_move":
  P(g["position"]);mv=CH(g["legal_moves"]);g=T("/move",{"game":g["game"],"move":mv})
