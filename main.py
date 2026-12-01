import json,os,urllib.request as u,urllib.error as e
NM=['a1','c1','e1','g1','b2','d2','f2','h2','a3','c3','e3','g3','b4','d4','f4','h4','a5','c5','e5','g5','b6','d6','f6','h6','a7','c7','e7','g7','b8','d8','f8','h8']
IX={x:i for i,x in enumerate(NM)}
RK=[i//4 for i in range(32)]
FL=[i%4*2+i//4%2 for i in range(32)]
def q(r,f):return r*4+(f//2 if r%2==0 else(f-1)//2)if 0<=r<8 and 0<=f<8 and not(r+f)%2 else-1
DD=((1,1),(1,-1),(-1,1),(-1,-1))
NB=[[q(RK[i]+a,FL[i]+b)for a,b in DD]for i in range(32)]
JP=[[q(RK[i]+2*a,FL[i]+2*b)for a,b in DD]for i in range(32)]
class X(Exception):pass
TT={};KL=[0]*128;N=0;BG=25000
def ds(p,s):return(0,1,2,3)if abs(p)==2 else(0,1)if s>0 else(2,3)
def jp(b,i,p,pa,ac,s):
 f=0
 for d in ds(p,s):
  j=NB[i][d];l=JP[i][d]
  if j>=0 and l>=0 and b[j]*s<0 and b[l]==0:
   f=1;q=b[j];b[j]=0;b[i]=0;b[l]=p
   if abs(p)==1 and RK[l]==(7 if s>0 else 0):ac.append(pa+(l,))
   else:jp(b,l,p,pa+(l,),ac,s)
   b[l]=0;b[i]=p;b[j]=q
 if not f and len(pa)>1:ac.append(pa)
def gen(b,s):
 ac=[]
 for i,p in enumerate(b):
  if p*s>0:jp(b,i,p,(i,),ac,s)
 if ac:return ac
 ms=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in ds(p,s):
    j=NB[i][d]
    if j>=0 and b[j]==0:ms.append((i,j))
 return ms
def ap(b,m):
 p=b[m[0]];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(RK[c]-RK[a])==2:b[NB[a][(0 if RK[c]>RK[a] else 2)+(0 if FL[c]>FL[a] else 1)]]=0
 b[m[-1]]=p*2 if abs(p)==1 and RK[m[-1]]==(7 if p>0 else 0)else p
def ev(b,s,n):
 t=3*n
 for i,p in enumerate(b):
  if p:
   v=100 if abs(p)==1 else 150
   if abs(p)==1:
    v+=6*(RK[i] if p>0 else 7-RK[i])
    if RK[i]==(0 if p>0 else 7):v+=4
   else:v+=16-abs(2*RK[i]-7)-abs(2*FL[i]-7)
   t+=v if p*s>0 else -v
 return t
def ok(b,m,s,pl):
 v=900 if m==KL[pl]else 0
 for a,c in zip(m,m[1:]):
  if abs(RK[c]-RK[a])==2:
   j=NB[a][(0 if RK[c]>RK[a] else 2)+(0 if FL[c]>FL[a] else 1)]
   v+=300+40*abs(b[j])
 p=b[m[0]]
 if abs(p)==1 and RK[m[-1]]==(7 if s>0 else 0):v+=80
 return v
def sr(b,s,d,al,be,pl):
 global N
 N+=1
 if N>BG:raise X
 k=(tuple(b),s)
 t=TT.get(k)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=be:return t[1]
  if t[2]==2 and t[1]<=al:return t[1]
 ms=gen(b,s)
 if not ms:return-99999+pl
 if d<=0 and abs(RK[ms[0][1]]-RK[ms[0][0]])==1:return ev(b,s,len(ms))
 if t and t[3] in ms:ms.remove(t[3]);ms.insert(0,t[3])
 ms.sort(key=lambda m:ok(b,m,s,pl),reverse=True)
 bs=-10**9;bm=ms[0];a=al
 for m in ms:
  c=b[:];ap(c,m)
  v=-sr(c,-s,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:KL[pl]=m;break
 TT[k]=(d,bs,0 if al<bs<be else 1 if bs>=be else 2,bm)
 return bs
def choose(g):
 global N,KL
 p=g['position'].split();mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 b=[mp[c] for c in p[0]];s=1 if p[1]=='b' else -1
 ms=[tuple(IX[x[i:i+2]] for i in range(0,len(x),2))for x in g['legal_moves']]
 if not ms:return''
 if len(ms)==1:return g['legal_moves'][0]
 TT.clear();KL=[0]*128;N=0;best=ms[0]
 ms.sort(key=lambda m:ok(b,m,s,0),reverse=True)
 for d in range(1,31):
  try:
   a=-10**9;bs=-10**9;bm=best
   for m in ms:
    c=b[:];ap(c,m)
    v=-sr(c,-s,d-1,-10**9,-a,1)
    if v>bs:bs=v;bm=m
    if v>a:a=v
   best=bm;ms.remove(bm);ms.insert(0,bm)
  except X:break
 return''.join(NM[i]for i in best)
if __name__=='__main__':
 U=os.environ.get('MAKEFUN_ENV_URL')or exit(1)
 def post(p,body):
  r=u.Request(U+p,data=json.dumps(body).encode(),headers={'content-type':'application/json'})
  try:
   with u.urlopen(r)as x:return json.load(x)
  except e.HTTPError as ex:return{'e':ex.code}
  except Exception:return{'e':0}
 while True:
  g=post('/game',{})
  if g.get('status')=='done'or'e'in g:break
  while g.get('status')=='your_move':
   mv=choose(g)
   if not mv:h=post('/resign',{'game':g['game']})
   else:
    h=post('/move',{'game':g['game'],'move':mv})
    if h.get('e')==400 and g['legal_moves']:
     h=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
    if h.get('e'):h=post('/resign',{'game':g['game']})
   g=h
  print('game',g.get('game'),g.get('outcome'),g.get('reason'))
 print('done',g.get('wins'),g.get('draws'),g.get('losses'))
