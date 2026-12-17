"""Write maps/<pack>/<zone>.txt line maps (EverQuest map format, Brewall-style colours and layers)."""
import os
from paths import EQL_MAPS,BUILD
import math,os,sys,shutil,zipfile,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from draw import fay,od,ku,R,coast,wrap,Z,TRAVEL
SRC=EQL_MAPS; ROOT=BUILD; shutil.rmtree(ROOT,ignore_errors=True)
# single-stroke capitals on a 4 x 6 grid, y down; strokes split by space
G={k:[[(int(p[i]),int(p[i+1])) for i in range(0,len(p),2)] for p in v.split()] for k,v in {
'A':'06204 '.strip()[:0]+'062046 1434','B':'0600304142330333 33444536 3606'.replace('0333 33','0333 33'),'C':'4130100105163645','D':'06002042442606','E':'40000646 0333','F':'400006 0333','G':'41301001051636454323',
'H':'0006 4046 0343','I':'2026','J':'4045361605','K':'0006 4003 1346','L':'000646','M':'0600234046','N':'06004640','O':'103041453616050110','P':'06003041423303','Q':'103041453616050110 2446','R':'06003041423303 2346',
'S':'4130100102134344453616 1605','T':'0040 2026','U':'000516364540','V':'002640','W':'0016233640','X':'0046 4006','Y':'002340 2326','Z':'00400646','-':'1333',"'":'2021','(':'30211526 2636'.replace('1526 2636','2536'),')':'10212516',
'.':'2526',',':'2516',':':'2122 2425','0':'103041453616050110','1':'112026 1636','2':'01103041420646','>':'113315','/':'0640'}.items()}
G['S']=[[(4,1),(3,0),(1,0),(0,1),(0,2),(1,3),(3,3),(4,4),(4,5),(3,6),(1,6),(0,5)]]
G['B']=[[(0,6),(0,0),(3,0),(4,1),(4,2),(3,3),(4,4),(4,5),(3,6),(0,6)],[(0,3),(3,3)]]
G['A']=[[(0,6),(2,0),(4,6)],[(1,4),(3,4)]]
BLK=(0,0,0);ZL=(199,21,133);BLUE=(0,0,255);RED=(255,0,0);COAST=(127,127,0)
KIND={'c':(200,130,0),'o':(0,127,0),'d':(127,64,0),'p':(128,0,128)}
SQ=dict(G,**{k:[[(int(p[i]),int(p[i+1])) for i in range(0,len(p),2)] for p in v.split()] for k,v in {
'O':'0040460600','C':'40000646','G':'400006464323','U':'00064640','S':'400003434606','D':'000636443200'.replace('3200','42301000'[:0]+'423000'),'J':'404606','Q':'0040460600 2446','P':'0600404303','R':'0600404303 2346','B':'0600304142334445360 033'.replace('360 033','3606 0333')}.items()})
def slim(L,tol):
    '''Join touching strokes of one colour and weight and drop points that bend by less than tol.'''
    out=[]; i=0
    def dp(P):
        if len(P)<3: return P
        (a,b),(c,d)=P[0],P[-1]; n=math.hypot(c-a,d-b)
        D=[abs((c-a)*(b-y)-(a-x)*(d-b))/n if n>1e-6 else math.hypot(x-a,y-b) for x,y in P[1:-1]]; m=max(D)
        if m<=tol: return [P[0],P[-1]]
        k=D.index(m)+1; return dp(P[:k+1])[:-1]+dp(P[k:])
    while i<len(L):
        x,y,u,v,c,w=L[i]; P=[(x,y),(u,v)]; i+=1
        while i<len(L) and L[i][4:]==(c,w) and abs(L[i][0]-P[-1][0])+abs(L[i][1]-P[-1][1])<1e-6 and len(P)<400: P.append((L[i][2],L[i][3])); i+=1
        P=dp(P)
        for p,q in zip(P,P[1:]):
            if math.hypot(q[0]-p[0],q[1]-p[1])>.15: out.append((*p,*q,c,w))
    return out
class C:
    def __init__(s): s.l=collections.defaultdict(list); s.w=1
    def line(s,ly,x,y,u,v,c): s.l[ly].append((x,y,u,v,c,s.w))
    def poly(s,ly,P,c):
        for a,b in zip(P,P[1:]): s.line(ly,*a,*b,c)
    def box(s,ly,x,y,w,h,c): s.poly(ly,[(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2),(x-w/2,y-h/2)],c)
    def text(s,ly,x,y,t,h,c,a='m',wide=None,f=None):
        keep=s.w; s.w=2 if h>=12 else 1
        k=(wide or h)/6; kv=h/6; adv=5.6*k; w=len(t)*adv-1.6*k; x0=x-w/2 if a=='m' else x
        for i,ch in enumerate(t.upper()):
            if ch==' ': continue
            for st in (f or G)[ch]: s.poly(ly,[(x0+i*adv+p*k,y-h/2+q*kv) for p,q in st],c)
        s.w=keep
    def dash(s,ly,x,y,u,v,c,d=6,g=5):
        n=((u-x)**2+(v-y)**2)**.5; t=0
        while t<n: e=min(n,t+d); s.line(ly,x+(u-x)*t/n,y+(v-y)*t/n,x+(u-x)*e/n,y+(v-y)*e/n,c); t+=d+g
    def write(s,fold,zone,HH=620,top=6):
        # The client limits zoom-out (measured: about 8000 units across in Toxxulia, 1.5x the zone), so the whole
        # chart must fit inside a square no larger than the zone itself. The map area is close to square: stretch to fill it.
        x0,y0,x1,y1=bb[zone]; V=min(max(x1-x0,y1-y0)*1.38,7400); kx,ky=V/896,V/HH; cx,cy=(x0+x1)/2,(y0+y1)/2
        d=f'{ROOT}/maps/{fold}'; os.makedirs(d,exist_ok=True); f2=lambda x,y:(cx+(x-448)*kx,cy+(y-top-HH/2)*ky)
        pen=V*.0014      # the game draws hairlines only: weight comes from parallel strokes about a pixel apart
        out={0:[],1:[]}; SL={k:slim(v,TOL) for k,v in s.l.items()}
        for ly,LL in SL.items():
            for x,y,u,v,c,w in LL:
                assert 0<=min(x,u) and max(x,u)<=896 and top<=min(y,v) and max(y,v)<=top+HH,(fold,zone,ly,x,y)
                X,Y=f2(x,y);U,W=f2(u,v); n=math.hypot(U-X,W-Y) or 1; px,py=-(W-Y)/n*pen,(U-X)/n*pen
                for t in {1:(0,),2:(-.5,.5),3:(-1,0,1)}[w]: out[1 if ly==1 else 0].append((X+px*t,Y+py*t,U+px*t,W+py*t,c))
        Q,w=heights(zone,len(out[0]),BUDGET); WIN[fold,zone]=(w,len(Q),len(out[0])*(len(Q)+1)); lo,hi=ZS[zone][0]-1000,ZS[zone][-1]+1000; dp=0 if V>6000 else 1 if V>700 else 2
        # layer 1 must always exist: without it the game shows its own exit labels on top of ours
        for ly in(0,1):
            with open(f'{d}/{zone}{"_1" if ly else ""}.txt','w',newline='\r\n') as f:
                for a,b in [(q,q) for q in Q]+[(lo,hi)]:
                    for X,Y,U,W,c in out[ly]: f.write(f'L {X:.{dp}f}, {Y:.{dp}f}, {a:.0f}, {U:.{dp}f}, {W:.{dp}f}, {b:.0f}, {c[0]}, {c[1]}, {c[2]}\n')
        return V
TOL=.35; MINC=2
BUDGET=24000   # lines per map, flat copies plus the tall one; stock maps run to about 25000
def heights(zone,n,budget=BUDGET):
    '''Fewest even-window heights covering every height band where the zone has real geometry.'''
    H=ZS[zone]; cnt=collections.Counter(int(h//10) for h in H); B=sorted(b*10+5 for b,c in cnt.items() if c>=max(2,len(H)*.002))
    K=max(MINC,budget//max(n,1)-1); w=25
    while True:
        out=[];i=0
        while i<len(B):
            j=i
            while j+1<len(B) and B[j+1]-B[i]<=2*w: j+=1
            out.append(round((B[i]+B[j])/2)); i=j+1
        if len(out)<=K: return out,w
        w+=5
WIN={}
def clip(x,y,u,v,bw,bh):   # trim a link to the edges of both boxes
    dx,dy=u-x,v-y; t=min(bw/2/abs(dx) if dx else 9,bh/2/abs(dy) if dy else 9); return x+dx*t,y+dy*t,u-dx*t,v-dy*t
bb={};bb_z={};ZS={}
for z in Z:
    X=[];Y=[];H=[]
    for l in open(f'{SRC}/{z}.txt',errors='replace'):
        if l[:1]=='L':
            p=[float(q) for q in l[1:].split(',')[:6]]; X+=[p[0],p[3]];Y+=[p[1],p[4]];H+=[p[2],p[5]]
    bb[z]=(min(X),min(Y),max(X),max(Y)); H.sort(); bb_z[z]=H[len(H)//2]; ZS[z]=H
