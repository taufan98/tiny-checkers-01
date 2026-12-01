from json import dumps,load
from urllib.request import Request,urlopen
U=__import__("os").environ["MAKEFUN_ENV_URL"]
S=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):S.append((r+a)*4+(f+b)//2 if 0<=r+a<8 and 0<=f+b<8 else -1)
S=tuple(S)
J=tuple(S[S[i]*4+i%4]if S[i]+1 else -1 for i in range(128))
M=[c-48 for c in b"/848000/155247736::7;>>:?@@@000/"]
K=[c-54 for c in b"06936<936<?9<B?99?B<9?<639<63960"]
V=tuple((100+30*k)+(M,K)[k][q]for k in(0,1)for q in range(32))
W=tuple(-((100+30*k)+(M,K)[k][31-q])for k in(0,1)for q in range(32))
Z=(V,W);T=10**5
B=C=G=D=E=Q=L=0
TT={};n=0;LM=10000;ab=0;hs=[];st=[];kl=[0]*128
def ju(s,q,k,a,b,o,t,x,v,z,c):
 y=0
 for d in range(a,b+1):
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  m=S[q*4+d]
  if not t>>m&1:continue
  y=1;u=x|1<<m;w=v+100+30*(G>>m&1)
  if not k and c>>l&1:z.append((s|l<<5|1024,u,w))
  else:ju(s,l,k,a,b,o&~(1<<m),t&~(1<<m),u,w,z,c)
 if not y and x:z.append((s|q<<5,x,v))
def gn():
 global B,C,G,D
 u,t=(B,C)if D==0 else(C,B);o=B|C
 c=(15,0xF0000000)[D==0];p=[];e=[];m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=G>>q&1
  a,b=(0,3)if k else(0,1)if D==0 else(2,3)
  for d in range(a,b+1):
   l=J[q*4+d]
   if l>=0 and not o>>l&1:
    w=S[q*4+d]
    if t>>w&1:
     if not k and c>>l&1:p.append((q|l<<5|1024,1<<w,100+30*(G>>w&1)))
     else:ju(q,l,k,a,b,o&~(1<<w),t&~(1<<w),1<<w,100+30*(G>>w&1),p,c)
     continue
   y=S[q*4+d]
   if y>=0 and not o>>y&1:e.append((q|y<<5|(1024 if not k and c>>y&1 else 0),0,0))
 return p if p else e
def mk(v):
 global B,C,G,D,E,Q,L
 m,x,_=v;f=m&31;t=m>>5&31;r=m>>10&1;w=G>>f&1
 st.append((B,C,G,D,E,Q,L))
 A_=Z[D];O_=Z[1-D]
 E-=A_[w*32+f];y=x
 while y:
  b=y&-y;q=b.bit_length()-1;y^=b;z=G>>q&1
  E-=O_[z*32+q]
 z=w or r;E+=A_[z*32+t]
 if D==0:B=B^(1<<f)|(1<<t);C&=~x
 else:C=C^(1<<f)|(1<<t);B&=~x
 G&=~x
 if w:G^=(1<<f)|(1<<t)
 elif z:G|=1<<t
 Q=0 if x else Q+1;L+=1;D^=1
def um():
 global B,C,G,D,E,Q,L
 B,C,G,D,E,Q,L=st.pop()
def pa(o):
 global B,C,G,D,E,Q
 t,s,q=o.split();B=C=G=E=0
 for i,ch in enumerate(t):
  if ch==".":continue
  c=ch in"wW";k=ch.isupper();A_=Z[c]
  if c:C|=1<<i
  else:B|=1<<i
  if k:G|=1<<i
  E+=A_[k*32+i]
 D=0 if s=="b" else 1;Q=int(q)
def od(v,t,p):
 return sorted(v,key=lambda z:9000000 if z[0]==t else(5000000+z[2]*10 if z[1] else 0)+400000*(z[0]>>10&1)+(300000 if z[0]==kl[p] else 0)+hs[z[0]&1023],reverse=True)
def ng(d,a,b,p):
 global n,ab
 n+=1
 if n>=LM:ab=1;return 0
 if Q>=40 or L>=400:return 0
 v=gn()
 if not v:return -T+p
 if d<=0 and not v[0][1]:y=E*(120-(B|C).bit_count())//96;return y if D==0 else -y
 k=(B,C,G,D,Q);e=TT.get(k);t=-1
 if e:
  if e[0]>=d:
   if e[2]==1:return e[1]
   if e[2]==2 and e[1]>=b:return e[1]
   if e[2]==3 and e[1]<=a:return e[1]
  t=e[3]
 v=od(v,t,p);be=-T-1;bm=v[0][0];a0=a
 for z in v:
  mk(z);s=-ng(d-1,-b,-a,p+1);um()
  if ab:return 0
  if s>be:be=s;bm=z[0]
  if s>a:a=s
  if a>=b:
   if z[1]==0:kl[p]=z[0];hs[z[0]&1023]+=d*d+1
   break
 f=3 if be<=a0 else 2 if be>=b else 1
 TT[k]=(d,be,f,bm)
 return be
def rt(pl):
 global L,hs,n,ab
 L=pl;v=gn()
 if len(v)==1:return v[0]
 hs=[0]*1024;o=list(range(len(v)));s=[0]*len(v);be=v[0]
 for d in range(1,33):
  n=0;ab=0;a=-T-1;ok=1
  for i in o:
   z=v[i];mk(z);x=-ng(d-1,-T-1,-a,1);um()
   if ab:ok=0;break
   s[i]=x
   if x>a:a=x
  if not ok:break
  o.sort(key=lambda i:-s[i]);be=v[o[0]]
  if s[o[0]]>=T-200:break
 return be
def pf(v,g):
 f=v[0]&31;t=v[0]>>5&31;x=v[1]
 for c in g:
  q=[(int(n[1])-1)*4+(ord(n[0])-97)//2 for n in[c[i:i+2]for i in range(0,len(c),2)]]
  if q[0]!=f or q[-1]!=t:continue
  y=0
  for a,b in zip(q,q[1:]):
   if abs((b>>2)-(a>>2))==2:y|=1<<(a+b+((a>>2)&1))//2
  if y==x:return c
 return g[0]
def po(p,b):
 with urlopen(Request(U+p,data=dumps(b).encode()))as z:return load(z)
while 1:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:pa(g["position"]);m=pf(rt(g["plies"]),g["legal_moves"])
  except Exception:m=g["legal_moves"][0]
  try:g=po("/move",{"game":g["game"],"move":m})
  except Exception:g=po("/move",{"game":g["game"],"move":g["legal_moves"][0]})
