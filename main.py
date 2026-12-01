import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
INF=10**6;MT=100000;BG=30000
TT={};N=[0];K={};H={}
class O(Exception):pass
S=[[] for _ in range(32)];J=[[] for _ in range(32)];T=[[0]*32 for _ in range(5)]
A=(0,0,2,4,7,11,16,0)
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 c=3 if 2<=r<=5 and 2<=f<=5 else 0;e=1 if f in(0,7)else 0
 T[1][i]=A[r]+c-e+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0)
 T[2][i]=3*(min(f,7-f)+min(r,7-r))-6
 T[3][31-i]=-T[1][i];T[4][i]=-T[2][i]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2=r+dr;f2=f+df
  if 0<=r2<8 and 0<=f2<8:
   t=r2*4+f2//2;S[i].append((t,dr))
   r3=r+2*dr;f3=f+2*df
   if 0<=r3<8 and 0<=f3<8:J[i].append((r3*4+f3//2,t,dr))
V=(0,100,130,-100,-130)
def ev(b):
 m=0;s=0;n=0
 for i,x in enumerate(b):
  if x:m+=V[x];s+=T[x][i];n+=1
 return m+s+m*(24-n)//96
def cf(b,i,p,s,path,taken,res):
 for land,vic,dr in J[i]:
  if p%2 and dr!=s:continue
  v=b[vic]
  if v and(v<3)!=(s>0)and b[land]==0:
   b[i]=0;b[vic]=0;b[land]=p
   np=path+(land,);nt=taken+(vic,)
   if(p==1 and land>=28)or(p==3 and land<4):res.append((np,nt))
   else:
    q=len(res);cf(b,land,p,s,np,nt,res)
    if len(res)==q:res.append((np,nt))
   b[i]=p;b[vic]=v;b[land]=0
def caps(b,s):
 res=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):cf(b,i,p,s,(i,),(),res)
 return res
def gen(b,s):
 res=caps(b,s)
 if res:return res
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):
   for t,dr in S[i]:
    if p%2 and dr!=s:continue
    if b[t]==0:res.append(((i,t),()))
 return res
def ap(b,mv):
 path,taken=mv;nb=b[:];p=nb[path[0]];nb[path[0]]=0
 for v in taken:nb[v]=0
 if(p==1 and path[-1]>=28)or(p==3 and path[-1]<4):p+=1
 nb[path[-1]]=p;return nb
def qs(b,s,a,be,ply):
 N[0]+=1
 if N[0]>BG:raise O
 st=s*ev(b)
 if st>=be:return be
 if st>a:a=st
 cl=caps(b,s)
 if not cl:return-(MT-ply)if not gen(b,s)else a
 cl.sort(key=lambda m:-sum(V[b[v]]for v in m[1]))
 for mv in cl:
  v=-qs(ap(b,mv),-s,-be,-a,ply+1)
  if v>a:a=v
  if a>=be:break
 return a
def sc(mv,b,bm,ply):
 return 999999 if mv==bm else 10000+sum(V[b[v]]for v in mv[1])if mv[1]else 5000 if(k:=K.get(ply))and mv in k else H.get((mv[0][0],mv[0][-1]),0)
def sr(b,s,d,a,be,ply):
 N[0]+=1
 if N[0]>BG:raise O
 if d<=0:return qs(b,s,a,be,ply)
 key=(bytes(b),s);e=TT.get(key);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
  bm=e[3]
 ms=gen(b,s)
 if not ms:return-(MT-ply)
 ao=a;ms.sort(key=lambda m:-sc(m,b,bm,ply))
 best=-INF;bestm=ms[0]
 for j,mv in enumerate(ms):
  r=d-1-(j>2 and d>=3 and not mv[1])
  v=-sr(ap(b,mv),-s,r,-be,-a,ply+1)
  if r<d-1 and v>a:v=-sr(ap(b,mv),-s,d-1,-be,-a,ply+1)
  if v>best:
   best=v;bestm=mv
   if best>a:
    a=best
    if a>=be:
     if not mv[1]:
      h=(mv[0][0],mv[0][-1]);H[h]=H.get(h,0)+d*d
      kk=K.setdefault(ply,[None,None])
      if mv!=kk[0]:kk[1]=kk[0];kk[0]=mv
     break
 TT[key]=(d,best,2 if best<=ao else 1 if best>=be else 0,bestm)
 return best
def root(b,s):
 N[0]=0
 if len(TT)>150000:TT.clear()
 ms=gen(b,s);best=ms[0]
 for d in(2,4,6,8,10,12,14):
  try:
   a=-INF;bm=best;scs=[]
   for mv in ms:
    v=-sr(ap(b,mv),-s,d-1,-INF,-a,1)
    scs.append((v,mv))
    if v>a:a=v;bm=mv
   scs.sort(key=lambda x:-x[0]);ms=[m for _,m in scs];best=bm
  except O:break
 return best
def ms(path):
 return"".join("abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1)for i in path)
def post(path,body):
 req=urllib.request.Request(U+path,data=json.dumps(body).encode())
 try:
  with urllib.request.urlopen(req)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{path}: HTTP {e.code} {e.read().decode(errors='replace')}")
def pp(pos):
 f=pos.split();b=[{".":0,"b":1,"B":2,"w":3,"W":4}[ch]for ch in f[0]];return b,1 if f[1]=="b"else-1
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=pp(g["position"]);legal=g["legal_moves"]
  mv=legal[0] if len(legal)==1 else ms(root(b,s)[0])
  if mv not in legal:mv=legal[0]
  g=post("/move",{"game":g["game"],"move":mv})
