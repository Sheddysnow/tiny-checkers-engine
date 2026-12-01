import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
def P(p,o):
 try:return json.loads(u.urlopen(U+p,json.dumps(o).encode()).read())
 except Exception as e:
  try:return json.loads(e.read())
  except Exception:return{'error':1}
RF=tuple(i//4 for i in range(32));FL=tuple(i%4*2+i//4%2 for i in range(32))
NM=tuple('abcdefgh'[FL[i]]+str(RF[i]+1)for i in range(32));IX={s:i for i,s in enumerate(NM)}
D=((-1,-1),(1,-1),(-1,1),(1,1))
def T(i,a,b):
 x,y=FL[i]+a,RF[i]+b;return y*4+x//2 if 0<=x<8 and 0<=y<8 else -1
ST=[tuple(T(i,a,b)for a,b in D)for i in range(32)]
def V(p,i):
 if p<0:i=31-i;p=-p
 return(100+6*RF[i]+(4 if i<4 else 0))if p==1 else(150+2*(8-abs(FL[i]-3)-abs(RF[i]-3))if p==2 else 0)
VT=tuple(tuple((1 if p>0 else-1)*V(p,i)for i in range(32))for p in(-2,-1,0,1,2))
def DR(p):return(0,1,2,3)if p*p==4 else((2,3)if p>0 else(0,1))
def CR(p,l):return p*p==1 and(l>=28 if p>0 else l<=3)
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:
   s+=VT[p+2][i]
   for k in DR(p):
    t=ST[i][k]
    if t>=0 and b[t]==0:s+=3 if p>0 else-3;break
 return s
def jp(c,cur,p,path,out,side):
 ex=0
 for k in DR(p):
  a=ST[cur][k];l=ST[a][k] if a>=0 else -1
  if a>=0 and l>=0 and c[a]*side<0 and c[l]==0:
   n=c[:];n[cur]=0;n[l]=p;n[a]=0
   if CR(p,l):out.append(path+(l,));ex=1
   else:jp(n,l,p,path+(l,),out,side);ex=1
 if not ex and len(path)>1:out.append(path)
def gen(b,side):
 cp=[];sp=[]
 for i,p in enumerate(b):
  if p*side<=0:continue
  jp(b[:],i,p,(i,),cp,side)
  if not cp:
   for k in DR(p):
    t=ST[i][k]
    if t>=0 and b[t]==0:sp.append((i,t))
 return cp or sp
def ap(b,m):
 p=b[m[0]];b[m[0]]=0
 for k in range(len(m)-1):
  a,c=m[k],m[k+1]
  if abs(RF[c]-RF[a])==2:b[(a+c)//2+(RF[a]&1)]=0
 if CR(p,m[-1]):p=2 if p>0 else-2
 b[m[-1]]=p
def ok(b,m,side,ply):
 a=m[0];p=b[a];v=side*(VT[p+2][m[-1]]-VT[p+2][a])
 if KL[ply]==m:v+=400
 for k in range(len(m)-1):
  x,y=m[k],m[k+1]
  if abs(RF[y]-RF[x])==2:v+=1000+100*abs(b[(x+y)//2+(RF[x]&1)])
 if CR(p,m[-1]):v+=300
 return v
BG=25000;N=0;TT={};KL=[0]*128
class X(Exception):pass
def qs(b,side,al,be,ply,ms):
 global N
 N+=1
 if N>BG:raise X
 if not ms:return-10000+ply
 if len(ms[0])>2 or abs(RF[ms[0][1]]-RF[ms[0][0]])==2:
  ms.sort(key=lambda m:ok(b,m,side,ply),reverse=True)
  best=-10**9
  for m in ms:
   c=b[:];ap(c,m)
   s=-qs(c,-side,-be,-al,ply+1,gen(c,-side))
   if s>best:best=s
   if s>al:al=s
   if al>=be:break
  return best
 return side*ev(b)
def sr(b,side,dep,al,be,ply):
 global N
 N+=1
 if N>BG:raise X
 k=(tuple(b),side);e=TT.get(k)
 if e:
  d0,s,f,mv=e
  if d0>=dep:
   if f==0:return s
   if f==1 and s>=be:return s
   if f==2 and s<=al:return s
 else:mv=None
 ms=gen(b,side)
 if not ms:return-10000+ply
 if dep<=0:return qs(b,side,al,be,ply,ms)
 ms.sort(key=lambda m:ok(b,m,side,ply),reverse=True)
 if mv and mv in ms:ms.remove(mv);ms.insert(0,mv)
 ao=al;best=-10**9;bm=ms[0]
 for m in ms:
  c=b[:];ap(c,m)
  s=-sr(c,-side,dep-1,-be,-al,ply+1)
  if s>best:best=s;bm=m
  if s>al:al=s
  if al>=be:KL[ply]=m;break
 if len(TT)>200000:TT.clear()
 TT[k]=(dep,best,0 if best>ao and best<be else(1 if best>=be else 2),bm)
 return best
def choose(g):
 global N
 legal=g['legal_moves']
 if len(legal)==1:return legal[0]
 s=g['position'].split();mp={'.':0,'b':1,'B':2,'w':-1,'W':-2};b=[mp[c]for c in s[0]]
 side=1 if s[1]=='b' else-1
 ms=[tuple(IX[t[i:i+2]]for i in range(0,len(t),2))for t in legal]
 ms.sort(key=lambda m:ok(b,m,side,0),reverse=True)
 best=ms[0];N=0
 for d in range(1,30):
  try:
   a=-10**9;bs=-10**9;bm=ms[0]
   for m in ms:
    c=b[:];ap(c,m)
    v=-sr(c,-side,d-1,-10**9,-a,1)
    if v>bs:bs=v;bm=m
    if v>a:a=v
   best=bm;ms.remove(bm);ms.insert(0,bm)
  except X:break
 return''.join(NM[i]for i in best)
def main():
 while True:
  g=P('/game',{})
  if g.get('status')=='done'or'error' in g:return
  n=g['game']
  while g.get('status')=='your_move':
   r=P('/move',{'game':n,'move':choose(g)})
   if'error' in r:r=P('/move',{'game':n,'move':g['legal_moves'][0]})
   if'error' in r:P('/resign',{'game':n});break
   g=r
if __name__=='__main__':main()
