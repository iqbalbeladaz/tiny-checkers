import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def F(q):return(q&3)*2+((q>>2)&1)
Q=[-1]*128;U=[-1]*128
for q in range(32):
 r=q>>2;f=F(q)
 for d in range(4):
  a=1-d//2*2;b=d%2*2-1
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:Q[q*4+d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:U[q*4+d]=x*4+(y>>1)
A=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Z=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
W=(0xF0000000,15);M=10**5;T={};K1=[0]*128;K2=[0]*128;H=[0]*2048;ND=0;GP=0
def j(s,q,g,t,o,h,d,m):
 n=0
 for x in range(4):
  if not g and x//2!=d:continue
  l=U[q*4+x]
  if l<0 or o>>l&1:continue
  i=Q[q*4+x]
  if not h>>i&1:continue
  n=1;w=t|1<<i
  if not g and W[d]>>l&1:m.append((s,l,w,1))
  else:j(s,l,g,w,o&~(1<<i),h&~(1<<i),d,m)
 if not n and t:m.append((s,q,t,0))
def G(bm,bk,wm,wk,d):
 v=(bm|bk,wm|wk)[d];h=(wm|wk,bm|bk)[d];k=(bk,wk)[d];o=v|h;m=[];n=v
 while n:
  b=n&-n;q=b.bit_length()-1;n^=b;j(q,q,k>>q&1,0,o^b,h,d,m)
 if m:return m
 n=v
 while n:
  b=n&-n;q=b.bit_length()-1;n^=b;g=k>>q&1
  for x in range(4):
   if not g and x//2!=d:continue
   t=Q[q*4+x]
   if t>=0 and not o>>t&1:m.append((q,t,0,1 if not g and W[d]>>t&1 else 0))
 return m
def V(bm,bk,wm,wk,d):
 s=0;p=0;n=0
 for m,v,t,g in((bm,100,A,1),(bk,130,Z,1),(wm,100,A,-1),(wk,130,Z,-1)):
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b;s+=g*v;p+=g*t[q^(31*(g<0))];n+=1
 s+=p+s*(24-n)//96
 return s if d==0 else -s
def P(bm,bk,wm,wk,d,mv,qt):
 f,t,c,r=mv
 if f==t:
  if d==0:wm&=~c;wk&=~c
  else:bm&=~c;bk&=~c
  return bm,bk,wm,wk,0
 a=1<<f;b=1<<t
 if d==0:
  if bk>>f&1:bk^=a|b
  elif r:bm^=a;bk|=b
  else:bm^=a|b
  wm&=~c;wk&=~c
 else:
  if wk>>f&1:wk^=a|b
  elif r:wm^=a;wk|=b
  else:wm^=a|b
  bm&=~c;bk&=~c
 return bm,bk,wm,wk,0 if c else qt+1
def X(bm,bk,wm,wk,d,qt,dep,al,be,ply):
 global ND
 ND+=1
 if qt>=40 or GP+ply>=400:return 0
 mv=G(bm,bk,wm,wk,d)
 if not mv:return -M+ply
 if dep<=0 and not mv[0][2]:return V(bm,bk,wm,wk,d)
 if dep<0:dep=0
 k=(bm,bk,wm,wk,d,qt)
 e=T.get(k);tt=0
 if e and e[0]>=dep:
  s=e[2]
  if s>M-1000:s-=ply
  elif s<-M+1000:s+=ply
  if e[1]==1 or e[1]==2 and s>=be or e[1]==3 and s<=al:return s
  tt=e[3]
 kg=bk|wk;ol=[]
 for a in mv:
  f,t,c,r=a
  if a==tt:sc=6000000
  elif c:sc=5000000+c.bit_count()*100+50*bool(c&kg)+10*r
  elif r:sc=4000000
  elif (f,t,c)==K1[ply]:sc=3000001
  elif (f,t,c)==K2[ply]:sc=3000000
  else:sc=min(H[d*1024+f*32+t],2999999)
  ol.append((sc,)+a)
 ol.sort(reverse=True)
 a0=al;best=-M-1;bv=mv[0]
 for _,f,t,c,r in ol:
  z=P(bm,bk,wm,wk,d,(f,t,c,r),qt)
  s=-X(*z[:4],d^1,z[4],dep-1,-be,-al,ply+1)
  if s>best:best=s;bv=(f,t,c,r)
  if s>al:al=s
  if al>=be:
   if not c and not r:
    mk=(f,t,c)
    if K1[ply]!=mk:K2[ply]=K1[ply];K1[ply]=mk
    H[d*1024+f*32+t]+=dep*dep+1
   break
 fl=3 if best<=a0 else 2 if best>=be else 1
 st=best+ply if best>M-1000 else best-ply if best<-M+1000 else best
 T[k]=(dep,fl,st,bv)
 return best
def C(bm,bk,wm,wk,d,qt):
 global ND
 mv=G(bm,bk,wm,wk,d)
 if len(mv)==1:return mv[0]
 ND=0;al=-M-1;best=mv[0];bs=-M-1
 for f,t,c,r in mv:
  z=P(bm,bk,wm,wk,d,(f,t,c,r),qt)
  s=-X(*z[:4],d^1,z[4],7,-M-1,-al,1)
  if s>bs:bs=s;best=(f,t,c,r)
  if s>al:al=s
 return best
def R(p):
 s,d,qt=p.split();bm=bk=wm=wk=0
 for i,ch in enumerate(s):
  if ch=='b':bm|=1<<i
  elif ch=='B':bk|=1<<i
  elif ch=='w':wm|=1<<i
  elif ch=='W':wk|=1<<i
 return bm,bk,wm,wk,d!='b',int(qt)
def Y(m):
 sq=[(int(b)-1)*4+(ord(a)-97)//2 for a,b in zip(m[::2],m[1::2])]
 c=0
 for a,b in zip(sq,sq[1:]):
  if abs((b>>2)-(a>>2))==2:
   r=((a>>2)+(b>>2))//2;f=(F(a)+F(b))//2;c|=1<<(r*4+(f>>1))
 return sq,c
def O(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
while True:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bm,bk,wm,wk,d,qt=R(g["position"]);GP=g["plies"]
  f,t,c,r=C(bm,bk,wm,wk,d,qt);mv=g["legal_moves"][0]
  for m in g["legal_moves"]:
   sq,cc=Y(m)
   if sq[0]==f and sq[-1]==t and cc==c:mv=m;break
  g=O("/move",{"game":g["game"],"move":mv})
