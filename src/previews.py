"""Draw the README preview images: python src/previews.py <output folder>. Uses the same drawings as the map files."""
import os,sys,cv2,numpy as np
here=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
PAPER=(246,238,220); RED=(255,0,0); SHEETS={}
def emit(view,base,boxes,hh,top,extra=None): SHEETS[view]=({k:list(v) for k,v in base.l.items()},dict(boxes),hh,extra)
s=open(os.path.join(here,'pack.py')).read(); s=s[:s.index('NOTE=')].replace('def emit(','def _emit(')
exec(compile(s,'pack.py','exec'),dict(globals(),__file__=os.path.join(here,'pack.py'),__name__='previews'))
def draw(view,W,me=None,crop=None):
    L,boxes,hh,extra=SHEETS[view]; x0,y0,x1,y1=crop or (0,0,896,hh); k=W/(x1-x0); H=round(k*(y1-y0))
    I=np.full((H,W,3),PAPER[::-1],np.uint8); T=sum((L[i] for i in sorted(L)),[])
    if me:
        x,y,a,b=boxes[me]; a+=1.8; b+=1.8; P=[(x-a/2,y-b/2),(x+a/2,y-b/2),(x+a/2,y+b/2),(x-a/2,y+b/2)]
        T=T+[(*p,*q,RED,3) for p,q in zip(P,P[1:]+P[:1])]
    for x,y,u,v,c,w in T:
        cv2.line(I,*[(int(((a-x0)*k)*16),int(((b-y0)*k)*16)) for a,b in((x,y),(u,v))],tuple(int(t) for t in c[::-1]),max(1,round(k*(.55+.45*w))),cv2.LINE_AA,4)
    return I
save=lambda n,I: cv2.imwrite(os.path.join(OUT,n+'.png'),I)
save('world-map',draw('World Map',2000))
for n in('Antonica','Faydwer','Kunark','Odus'):
    save(n.lower(),draw('World Map - '+n,1600)); save(n.lower()+'-connections',draw('Zone Connections - '+n,1600))
# the red box following a walk from West Freeport to New Sebilis
A='World Map - Antonica'; C=(560,330,880,590); gap=np.full((round(620*260/320),16,3),255,np.uint8); row=[]
for z in('freportw','ecommons','nro','newsebexp'): row+=[draw(A,620,z,C)[:gap.shape[0]],gap]
save('red-box',np.hstack(row[:-1]))
