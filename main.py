import json,os,sys,urllib.request as R
U=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('no env')
F='abcdefgh'
N=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+r%2
 for d,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:N[s][d]=x*4+(y>>1)
def nm(s):return F[(s&3)*2+(s>>2)%2]+str(s//4+1)
def po(p):
 r=p.split();b=[0,0,0,0]
 for i,c in enumerate(r[0]):
  if c!='.':b['bBwW'.index(c)]|=1<<i
 return tuple(b),0 if r[1]=='b' else 1,int(r[2])
def P(h,d):
 q=R.Request(U+h,data=json.dumps(d).encode())
 try:
  with R.urlopen(q,timeout=9)as r:return json.load(r)
 except Exception as e:sys.exit(e)
def gn(B,s):
 bm,bk,wm,wk=B
 om,ok,em,ek=(wm,wk,bm,bk)if s else(bm,bk,wm,wk)
 on=om|ok;en=em|ek;cp=[]
 ds=(2*s,2*s+1)
 def jp(c,p,t,A,C,E,G,k):
  x=0
  for d in((0,1,2,3)if k else ds):
   m=N[c][d]
   if m<0 or not(E|G)>>m&1:continue
   l=N[m][d]
   if l<0 or(A|C|E|G)>>l&1:continue
   x=1;a,b=E,G
   if E>>m&1:a&=~(1<<m)
   else:b&=~(1<<m)
   if k:A2,C2=A,C&~(1<<c)|(1<<l)
   else:A2,C2=A&~(1<<c)|(1<<l),C
   if not k and(l>>2)==7-7*s:cp.append((p+(l,),t+(m,)))
   else:jp(l,p+(l,),t+(m,),A2,C2,a,b,k)
  if not x and len(p)>1:cp.append((p,t))
 bb=on
 while bb:
  l=bb&-bb;i=l.bit_length()-1;bb^=l
  jp(i,(i,),(),om,ok,em,ek,bool(ok>>i&1))
 if cp:return cp,len(cp)
 st=[]
 bb=on
 while bb:
  l=bb&-bb;i=l.bit_length()-1;bb^=l
  k=bool(ok>>i&1)
  for d in((0,1,2,3)if k else ds):
   t=N[i][d]
   if t>=0 and not(on|en)>>t&1:st.append(((i,t),()))
 return st,0
def ap(B,s,m):
 p,t=m;a=p[0];e=p[-1];b=list(B);i=s*2
 if b[i]>>a&1:
  b[i]&=~(1<<a)
  if(e>>2)==7-7*s:b[i+1]|=1<<e
  else:b[i]|=1<<e
 else:b[i+1]&=~(1<<a);b[i+1]|=1<<e
 j=2-i
 for q in t:
  if b[j]>>q&1:b[j]&=~(1<<q)
  else:b[j+1]&=~(1<<q)
 return tuple(b)
def ev(B,s):
 v=0;bm,bk,wm,wk=B
 b=bm
 while b:
  l=b&-b;i=l.bit_length()-1;b^=l;v+=100+(i>>2)*7+(6 if i<4 else 0)
 b=wm
 while b:
  l=b&-b;i=l.bit_length()-1;b^=l;v-=100+(7-(i>>2))*7+(6 if i>=28 else 0)
 v+=256*(bk.bit_count()-wk.bit_count())
 return v if s==0 else -v
T={};ND=0;NB=5000;K=[[0,0]for _ in range(16)]
class X(Exception):pass
def sr(B,s,d,a,b,pl,nc):
 global ND
 ND+=1
 if ND>NB:raise X
 if nc>=40:return 0
 ms,n=gn(B,s)
 if not ms:return -10000+pl
 if d<=0:return q(B,s,a,b,pl,nc)
 k=(B,s);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  if e[2]==2 and e[1]<b:b=e[1]
  if a>=b:return e[1]
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 for m in K[pl]:
  if m and m in ms:ms.remove(m);ms.insert(0,m)
 ao=a;bv=-99999;bm=None
 for m in ms:
  v=-sr(ap(B,s,m),1-s,d-1,-b,-a,pl+1,0 if m[1] else nc+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:
   if not m[1]:K[pl][1]=K[pl][0];K[pl][0]=m
   break
 T[k]=(d,bv,0 if ao<bv<b else 1 if bv>=b else 2,bm)
 return bv
def q(B,s,a,b,pl,nc):
 global ND
 ND+=1
 if ND>NB:raise X
 if nc>=40:return 0
 v=ev(B,s)
 if v>=b:return b
 if v>a:a=v
 ms,n=gn(B,s)
 if not ms:return -10000+pl
 for m in ms[:n]:
  v=-q(ap(B,s,m),1-s,-b,-a,pl+1,0)
  if v>=b:return b
  if v>a:a=v
 return a
def st(m):return ''.join(nm(q)for q in m[0])
def ch(B,s,nc):
 global ND,NB
 ms,n=gn(B,s)
 if len(ms)==1:return st(ms[0])
 pc=(B[0]|B[1]|B[2]|B[3]).bit_count()
 NB=5000 if pc>14 else 10000 if pc>8 else 30000
 best=ms[0];om=list(ms);ND=0
 if len(T)>200000:T.clear()
 for d in(2,4,6,8,10,12):
  try:
   bv=-99999;bm=None;a=-99999
   for m in om:
    v=-sr(ap(B,s,m),1-s,d-1,-99999,-a,1,0 if m[1] else nc+1)
    if v>bv:bv=v;bm=m
    if v>a:a=v
   best=bm;om.remove(bm);om.insert(0,bm)
  except X:break
 return st(best)
g=P('/game',{})
while g.get('status')!='done':
 while g['status']=='your_move':
  B,s,nc=po(g['position'])
  mv=ch(B,s,nc)
  if mv not in g['legal_moves']:mv=g['legal_moves'][0]
  g=P('/move',{'game':g['game'],'move':mv})
 print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
 g=P('/game',{})
print('done:',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
