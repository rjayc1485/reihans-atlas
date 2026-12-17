"""World map: the four finished continents placed on one sheet."""
import math
from lib import *; from lib import SQ
import lore,travel
from build_parts import icon,ROCK,CITY,GREY,tw
CONT=[('Antonica','ant_data'),('Faydwer','fay_data'),('Kunark','kun_data'),('Odus','odus_data')]
WMOD={'Antonica':'world_ant','Faydwer':'world_fay','Kunark':'world_kun','Odus':'world_odus'}   # same maps with names enlarged to stay readable
# True relative size: land extents measured on the in-game world atlas (pixels) against ours (sheet units)
ATLAS={'Antonica':(185,210,761,772),'Faydwer':(138,101,793,679),'Kunark':(200,131,835,662),'Odus':(78,103,730,780)}
U=1.98; K={n:U*math.sqrt(a*b/(c*d)) for n,(a,b,c,d) in ATLAS.items()}
LEFT={'Antonica':(200,44,75,64),'Faydwer':(620,300,72,88),'Kunark':(500,560,35,128),'Odus':(16,254,60,60)}   # sheet position of each land's corner, and that corner in its own map
PLACE={n:(K[n],x-u*K[n],y-v*K[n]) for n,(x,y,u,v) in LEFT.items()}
def F(n,x,y): k,a,b=PLACE[n]; return a+k*x,b+k*y
def world():
    w=C(); B={}
    for e in(4,9): w.box(0,448,448,896-2*e,896-2*e,ROCK)
    lore.WORLD=True
    for n,mod in CONT:
        lore.use(WMOD[n]); c,_=lore.draw(); k=PLACE[n][0]
        for ly,L in c.l.items():
            for x,y,u,v,col,wd in L: w.w={1:1,2:1,3:2}[wd]; w.line(ly,*F(n,x,y),*F(n,u,v),col)
        for z,(x,y,a,b) in c.boxes.items(): B[z]=(n,*F(n,x,y),a*k,b*k)
    lore.WORLD=False; lore.TS=1
    isle=lambda x,y,s:w.poly(0,[(x+s*(1.3+.25*math.sin(a*2.1))*math.cos(a*math.pi/5),y+s*(1+.2*math.cos(a*1.7))*math.sin(a*math.pi/5)) for a in range(10)]+[(x+s*1.3,y+s*.0+s*.0)],COAST)
    def lab(t,x,y): w.w=1; w.text(0,x,y,t,6.2,BLUE,wide=5,f=SQ)
    w.w=2; e1,e2=(180,243),(640,284); isle(*e1,6); isle(*e2,6)
    lab("Erud's Crossing",166,226); lab('Ocean of Tears',688,272); tm=F('Kunark',630,76); lab('Timorous Deep',tm[0]+74,tm[1]+2)
    B['erudsxing']=(None,166,226,tw("Erud's Crossing",5)+8,12); B['oot']=(None,688,272,tw('Ocean of Tears',5)+8,12); B['timorous']=(None,tm[0]+74,tm[1]+2,tw('Timorous Deep',5)+8,12)
    def sea(*P):
        Q=[]   # smooth curve through the points
        P=[P[0]]+list(P)+[P[-1]]
        for a,b,c_,d in zip(P,P[1:],P[2:],P[3:]):
            for i in range(24):
                t=i/24; Q.append(tuple(.5*(2*b[j]+(c_[j]-a[j])*t+(2*a[j]-5*b[j]+4*c_[j]-d[j])*t*t+(3*b[j]-a[j]-3*c_[j]+d[j])*t**3) for j in(0,1)))
        w.w=2; on=True; acc=0
        for p,q in zip(Q,Q[1:]):
            if on: w.line(0,*p,*q,BLUE)
            acc+=math.dist(p,q)
            if acc>6: on=not on; acc=0
    A=lambda u,v:F('Antonica',26+u*822,52+v*796); bd=F('Faydwer',125,301)
    sea(A(.117,.455),(204,232),(188,240)); sea((172,246),(152,262),F('Odus',560,157))
    sea(A(.965,.425),(612,212),(634,240),(640,275)); sea((633,290),(613,312),(611,350),bd)
    sea((bd[0],bd[1]+4),(604,410),(610,478),(660,525),(tm[0]-30,tm[1]-6)); sea(A(.86,.655),(566,380),(634,512),(tm[0]-30,tm[1]+2)); sea((tm[0]+4,tm[1]+10),F('Kunark',640,156))
    w.w=1; w.text(0,24,32,'World map',22,BLK,'l',wide=19)
    for t,x,y in(('Antonica',330,36),('Faydwer',812,290),('Kunark',556,582),('Odus',58,244)): w.text(0,x,y,t,15,ROCK,wide=13)
    for i,(k,t) in enumerate((('city','City'),('d','Dungeon'),('l','Landmark'),('p','Plane'),('z','Zone line'),('s','Translocator'))):
        X=36+(i%3)*96; y=838+(i//3)*22; w.w=1
        if k=='city': w.box(0,X,y,16,11,CITY)
        elif k=='z': w.box(0,X,y,6,6,ZL)
        elif k=='s': w.w=2; w.dash(0,X-9,y,X+9,y,BLUE,6,4); w.w=1
        else: icon(w,0,k,X,y,6)
        w.text(0,X+15,y,t,8.6,BLK,'l',wide=7.2,f=SQ)
    travel.shield(w,346,860,5.5); w.text(0,359,860,'Loadout swap',8.6,BLK,'l',wide=7.2,f=SQ)
    w.text(0,24,748,'Other links',9.5,BLK,'l',wide=7.8,f=SQ)
    for i,t in enumerate(("South Qeynos to East Freeport","The Hole to Neriak Third Gate (one way)","The Hole to Erudin Palace (one way)","Veeshan's Peak to East Freeport")): w.text(0,24,765+i*14,t,7.4,(60,60,60) if i else BLUE,'l',wide=6,f=SQ)
    return w,B
if __name__=='__main__':
    import cv2,numpy as np,sys
    w,B=world(); print('missing',set(Z)-set(B),sum(map(len,w.l.values())),'segments')
    w.w=2; w.box(1,*B[sys.argv[1]][1:],RED)
    W=2200; k=W/896; I=np.full((W,W,3),150,np.uint8)
    for ly in(0,1):
        for x,y,u,v,col,wd in w.l[ly]: cv2.line(I,(int(x*k*16),int(y*k*16)),(int(u*k*16),int(v*k*16)),col[::-1],{1:2,2:4,3:6}[wd],cv2.LINE_AA,4)
    cv2.imwrite('/tmp/world.png',I)
