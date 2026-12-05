import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
NM,ST=[],[]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 NM.append("abcdefgh"[f]+str(r+1))
 st=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  a,b=f+df,r+dr
  st.append(b*4+(a>>1)if -1<a<8 and -1<b<8 else -1)
 ST.append(st)
JM=[[(ST[s][d],ST[ST[s][d]][d]if ST[s][d]>=0 else -1)for d in range(4)]for s in range(32)]
PM=[6,9,9,6,8,12,12,8,10,15,15,10,13,20,20,13,17,26,26,17,24,34,34,24,34,46,46,34,0,0,0,0]
PK=[0,4,4,0,4,8,8,4,4,10,10,4,6,12,12,6,6,12,12,6,4,10,10,4,4,8,8,4,0,4,4,0]
INF=1e9
def G(bm,bk,wm,wk,sd):
 if sd:om,ok,em,ek,md,last=wm,wk,bm,bk,(2,3),0
 else:om,ok,em,ek,md,last=bm,bk,wm,wk,(0,1),7
 occ=om|ok|em|ek;out=[]
 def em_(h,p,m2,k2,e1,e2,cp):
  out.append((h,p,e1,e2,m2,k2,cp)if sd else(h,p,m2,k2,e1,e2,cp))
 def dfs(m,k,e1,e2,sq,kg,p,cv):
  got=False;oo=m|k|e1|e2
  for d in((0,1,2,3)if kg else md):
   mid,land=JM[sq][d]
   if land<0 or oo>>land&1:continue
   bit=1<<mid
   if e1&bit:n1,n2,v=e1&~bit,e2,100
   elif e2&bit:n1,n2,v=e1,e2&~bit,300
   else:continue
   got=True;src,dst=1<<sq,1<<land
   if kg:m2,k2=m,k&~src|dst
   else:m2,k2=m&~src|dst,k
   cr=not kg and land>>2==last
   if cr:m2,k2=m2&~dst,k2|dst
   if cr or not dfs(m2,k2,n1,n2,land,kg,p+(land,),cv+v):em_(10000+cv+v,p+(land,),m2,k2,n1,n2,1)
  return got
 for x,kg in((om,0),(ok,1)):
  while x:
   l=x&-x;sq=l.bit_length()-1;x^=l;dfs(om,ok,em,ek,sq,kg,(sq,),0)
 if out:return out
 for x,kg,ds in((om,0,md),(ok,1,(0,1,2,3))):
  tb=PK if kg else PM
  while x:
   l=x&-x;sq=l.bit_length()-1;x^=l
   for d in ds:
    t=ST[sq][d]
    if t>=0 and not occ>>t&1:
     h=tb[t]if sd==0 else tb[28-t+2*(t&3)]
     if kg:m2,k2,h2=om,ok&~(1<<sq)|(1<<t),h
     elif t>>2==last:m2,k2,h2=om&~(1<<sq),ok|(1<<t),h+250
     else:m2,k2,h2=om&~(1<<sq)|(1<<t),ok,h
     em_(h2,(sq,t),m2,k2,em,ek,0)
 return out
def E(bm,bk,wm,wk):
 s=0;x=bm
 while x:l=x&-x;q=l.bit_length()-1;s+=100+PM[q];x^=l
 x=bk
 while x:l=x&-x;q=l.bit_length()-1;s+=300+PK[q];x^=l
 x=wm
 while x:l=x&-x;q=l.bit_length()-1;s-=100+PM[28-q+2*(q&3)];x^=l
 x=wk
 while x:l=x&-x;q=l.bit_length()-1;s-=300+PK[28-q+2*(q&3)];x^=l
 return s+s*(24-(bm|bk|wm|wk).bit_count())//96
TT={};ND=[0];CAP=[0];K1={}
TO=Exception
def S(bm,bk,wm,wk,sd,dep,al,be,ply,nc):
 ND[0]+=1
 if ND[0]==CAP[0]:raise TO
 if nc>=40:return 0
 tt=None
 if dep>0:
  key=(bm,bk,wm,wk,sd)
  e=TT.get(key)
  if e:
   tt=e[3]
   if e[0]>=dep:
    v=e[1]
    if e[2]==0:return v
    if e[2]==1:al=max(al,v)
    else:be=min(be,v)
    if al>=be:return v
 mv=G(bm,bk,wm,wk,sd)
 if not mv:return -99999+ply
 if dep<=0 and not mv[0][6]:
  v=E(bm,bk,wm,wk)
  return v if sd==0 else -v
 bo={K1.get(ply):4000,tt:1e7}
 for i,m in enumerate(mv):
  if m[1]in bo:mv[i]=(m[0]+bo[m[1]],)+m[1:]
 mv.sort(reverse=True)
 best=-INF;bp=None;a0=al
 for m in mv:
  v=-S(*m[2:6],sd^1,dep-1 if dep>0 else 0,-be,-al,ply+1,0 if m[6]else nc+1)
  if v>best:best,bp=v,m[1]
  if v>al:al=v
  if al>=be:
   if not m[6]:K1[ply]=m[1]
   break
 if dep>0:TT[key]=(dep,best,(best>=be)+(best<=a0)*2,bp)
 return best
def GO(bm,bk,wm,wk,sd,nc):
 mv=G(bm,bk,wm,wk,sd)
 if len(mv)==1:return mv[0][1]
 pc=(bm|bk|wm|wk).bit_count()
 CAP[0]=10000 if pc>10 else 16000 if pc>6 else 26000
 if len(TT)>4e5:TT.clear()
 ND[0]=0;mv.sort(reverse=True);best=mv[0][1];dep=2
 while dep<32:
  try:
   al=-INF;cur=None
   for m in mv:
    v=-S(*m[2:6],sd^1,dep-1,-INF,-al,1,0 if m[6]else nc+1)
    if v>al:al,cur=v,m[1]
   best=cur;mv.sort(key=lambda m:m[1]!=best);dep+=1
  except TO:break
 return best
def post(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.loads(R.urlopen(q).read())
def parse(pos):
 f=pos.split();z=[0]*4
 for i,c in enumerate(f[0]):
  j="bBwW".find(c)
  if j>=0:z[j]|=1<<i
 return *z,f[1]=="w",int(f[2])
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   s="".join(NM[x]for x in GO(*parse(g["position"])))
   g=post("/move",{"game":g["game"],"move":s if s in g["legal_moves"]else g["legal_moves"][0]})
