import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except e.HTTPError as y:sys.exit(p+str(y.code))
def S(i):
 r=i//4;return F[(i%4)*2+r%2]+str(r+1)
def J(b,i,p,s,a):
 r,f=i//4,(i%4)*2+i//4%2;o=[]
 for dr,df in D:
  if abs(p)<2 and dr!=s:continue
  m=(r+dr)*4+(f+df)//2;l=(r+2*dr)*4+(f+2*df)//2
  if 0<=r+2*dr<8 and 0<=f+2*df<8 and b[m]*s<0 and not b[l]:
   c=b[:];c[i]=0;c[m]=0;w=abs(p)<2 and (r+2*dr)==(7 if s>0 else 0);c[l]=2*s if w else p
   if w:o.append((a+[l],c))
   else:
    z=J(c,l,p,s,a+[l]);o+=z if z else [(a+[l],c)]
 return o
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=J(b,i,p,s,[i])
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p*s>0:
   r,f=i//4,(i%4)*2+i//4%2
   for dr,df in D:
    if abs(p)<2 and dr!=s:continue
    l=(r+dr)*4+(f+df)//2
    if 0<=r+dr<8 and 0<=f+df<8 and not b[l]:
     c=b[:];c[i]=0;w=abs(p)<2 and r+dr==(7 if s>0 else 0);c[l]=2*s if w else p;q.append(([i,l],c))
 return q
def E(b):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=(i%4)*2+r%2;v=100 if abs(p)<2 else 170
   if abs(p)<2:v+=(r if p>0 else 7-r)*6+ (5 if (p>0 and r==0) or (p<0 and r==7) else 0)
   else:v+=8-abs(r-3)-abs(f-3)
   t+=v if p>0 else -v
 return t
T={};C=[0];L=[9000];X=[0];W=[0]
def A(b,s,d,a,be):
 C[0]+=1
 if C[0]>L[0]:X[0]=1;return 0
 if d<=0:return Q(b,s,a,be,4)
 m=G(b,s)
 if not m:return -9999-d
 k=(tuple(b),s,d);tt=T.get(k);bp=None
 m.sort(key=lambda z:(z[0]!=tt,-len(z[0])))
 v=-99999
 for pa,c in m:
  w=-A(c,-s,d-1,-be,-a)
  if w>v:v=w;bp=pa
  if v>a:a=v
  if a>=be:break
 if bp:T[k]=bp
 return v
def Q(b,s,a,be,d):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=J(b,i,p,s,[i])
 if not c or d<=0:return E(b)*s
 v=-99999
 for _,x in c:
  w=-Q(x,-s,-be,-a,d-1)
  if w>v:v=w
  if v>a:a=v
  if a>=be:break
 return v
def choose(pos,legal):
 b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in pos.split()[0]]
 s=1 if pos.split()[1]=="b" else -1
 best=legal[0];C[0]=0;T.clear()
 if W[0]>300000:L[0]=4000
 for d in (4,6,8,10):
  X[0]=0;v=-99999;cur=best
  m=[( "".join(S(i) for i in p),c) for p,c in G(b,s) if "".join(S(i) for i in p) in legal]
  if not m:return best
  m.sort(key=lambda z:z[0]!=best)
  for mv,c in m:
   w=-A(c,-s,d-1,-99999,99999)
   if w>v:v=w;cur=mv
   if X[0]:break
  if X[0]:break
  best=cur
 W[0]+=C[0]
 return best
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
  print("game",g["game"],g.get("outcome"),file=sys.stderr)
