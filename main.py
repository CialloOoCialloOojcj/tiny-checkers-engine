import json,os,http.client
U=os.getenv("MAKEFUN_ENV_URL")
H=U.split("/")[2]
C=http.client.HTTPConnection(H,timeout=9)
F="abcdefgh";L=15000;N=[0];T={};K={};Y={}
J=[[] for _ in range(32)];W=[[] for _ in range(32)];A=[0]*32;G=[0]*32;I=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+(r&1)
 for a,b in((-1,1),(1,1),(-1,-1),(1,-1)):
  c,e=f+a,r+b
  if 0<=c<8 and 0<=e<8:
   n=e*4+(c-(e&1))//2;W[s].append((n,b));A[s]|=1<<n;(G if b==1 else I)[s]|=1<<n
   c+=a;e+=b
   if 0<=c<8 and 0<=e<8:J[s].append((n,e*4+(c-(e&1))//2,b))
M="0000112123323454567678989:;:<<<<"
P="01101221123223322332232112210110"
def d(z):
 f=z.split();v=[0,0,0,0]
 for i,ch in enumerate(f[0]):
  if ch!=".":v["bBwW".find(ch)]|=1<<i
 return *v,0 if f[1]=="b" else 1
def u(bm,bk,wm,wk,sd,s,m,l):
 if sd==0:
  if bk>>s&1:bk^=1<<s|1<<l
  elif l>=28:bm^=1<<s;bk|=1<<l
  else:bm^=1<<s|1<<l
  if m>=0:
   if wm>>m&1:wm^=1<<m
   else:wk^=1<<m
 else:
  if wk>>s&1:wk^=1<<s|1<<l
  elif l<4:wm^=1<<s;wk|=1<<l
  else:wm^=1<<s|1<<l
  if m>=0:
   if bm>>m&1:bm^=1<<m
   else:bk^=1<<m
 return bm,bk,wm,wk
def g(bm,bk,wm,wk,sd,s,p):
 op=wm|wk if sd==0 else bm|bk;oc=bm|bk|wm|wk
 k=(bk if sd==0 else wk)>>s&1;f=1 if sd==0 else -1;o=[]
 for m,l,dr in J[s]:
  if op>>m&1 and not oc>>l&1 and (k or dr==f):
   a,b,c,dd=u(bm,bk,wm,wk,sd,s,m,l)
   if not k and (l>=28 if sd==0 else l<4):o.append((p+(l,),(a,b,c,dd)))
   else:
    r=g(a,b,c,dd,sd,l,p+(l,));o+=r if r else [(p+(l,),(a,b,c,dd))]
 return o
def m(bm,bk,wm,wk,sd):
 e=bm|bk if sd==0 else wm|wk;c=[];o=[];f=1 if sd==0 else -1;b=e;oc=bm|bk|wm|wk
 while b:
  x=b&-b;s=x.bit_length()-1;b^=x;c+=g(bm,bk,wm,wk,sd,s,(s,))
  k=(bk if sd==0 else wk)>>s&1
  for l,dr in W[s]:
   if not oc>>l&1 and (k or dr==f):o.append(((s,l),u(bm,bk,wm,wk,sd,s,-1,l)))
 return c or o
def k(b,f):
 s=0
 while b:s+=f((b&-b).bit_length()-1);b&=b-1
 return s
def s(bm,bk,wm,wk,sd):
 oc=bm|bk|wm|wk;em=~oc
 v=2*(k(bm,lambda i:(G[i]&em).bit_count())+k(bk,lambda i:(A[i]&em).bit_count())-k(wm,lambda i:(I[i]&em).bit_count())-k(wk,lambda i:(A[i]&em).bit_count()))+4*((bm&15).bit_count()-(wm>>28).bit_count())
 v+=k(bm,lambda i:52+ord(M[i]))+k(bk,lambda i:127+ord(P[i]))-k(wm,lambda i:52+ord(M[31-i]))-k(wk,lambda i:127+ord(P[31-i]))
 return v if sd==0 else -v
def y(bm,bk,wm,wk,sd,al,be,py):
 N[0]+=1
 if N[0]>L:1/0
 v=m(bm,bk,wm,wk,sd)
 if not v:return -9999+py
 t=s(bm,bk,wm,wk,sd)
 if t>=be:return be
 if t>al:al=t
 if py>24:return al
 for p,(a,b,c,dd) in v:
  if abs(p[1]//4-p[0]//4)==2:
   w=-y(a,b,c,dd,1-sd,-be,-al,py+1)
   if w>=be:return be
   if w>al:al=w
 return al
def h(bm,bk,wm,wk,sd,dd,al,be,py):
 N[0]+=1
 if N[0]>L:1/0
 kk=(bm,bk,wm,wk,sd);e=T.get(kk)
 if e and e[0]>=dd and (e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=al):return e[1]
 if dd<=0:return y(bm,bk,wm,wk,sd,al,be,py)
 v=m(bm,bk,wm,wk,sd)
 if not v:return -9999+py
 z=al;t=e[3] if e else None
 v.sort(key=lambda q:-((10000 if q[0]==t else 0)+100*(len(q[0])-1)*(abs(q[0][1]//4-q[0][0]//4)//2)+(50 if K.get((py,q[0])) else 0)+Y.get(q[0][:2],0)//32))
 b=-99999;q=None
 for p,(a,b1,c,d2) in v:
  w=-h(a,b1,c,d2,1-sd,dd-1,-be,-al,py+1)
  if w>b:b=w;q=p
  if b>al:al=b
  if al>=be:K[(py,p)]=1;Y[p[:2]]=Y.get(p[:2],0)+dd**2;break
 T[kk]=(dd,b,1 if b>=be else 2 if b<=z else 0,q)
 return b
def B(bm,bk,wm,wk,sd,legal):
 if len(legal)==1:return legal[0]
 v=m(bm,bk,wm,wk,sd)
 if not v:return legal[0]
 N[0]=0;bp=v[0][0];dd=2
 while 1:
  try:
   al=-99999;bb=None
   for p,(a,b,c,d2) in v:
    w=-h(a,b,c,d2,1-sd,dd-1,-1e9,1e9,1)
    if w>al:al=w;bb=p
   bp=bb;dd+=2
  except:break
 r="".join(F[(x%4)*2+((x//4)&1)]+chr(49+x//4) for x in bp)
 return r if r in legal else legal[0]
def o(p,b):
 global C
 for _ in range(2):
  try:
   C.request("POST",p,json.dumps(b))
   r=C.getresponse()
   if r.status-200:raise SystemExit(p)
   return json.loads(r.read())
  except Exception:C=http.client.HTTPConnection(H,timeout=9)
 raise SystemExit(p)
while 1:
 z=o("/game",{})
 if z["status"]=="done":break
 while z["status"]=="your_move":
  bm,bk,wm,wk,sd=d(z["position"])
  z=o("/move",{"game":z["game"],"move":B(bm,bk,wm,wk,sd,z["legal_moves"])})
