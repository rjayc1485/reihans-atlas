"""Antonica laid out to the in-game atlas geography (facts only, all drawing original). u,v are fractions of the continent's extent."""
import math,random,collections,cv2,numpy as np
from lib import *; from lib import SQ,C
from build_parts import icon,pts,tw,hit,place,GREY,ROCK,INKG,CITY,DUN
import solve
N=896
def use(name):
    import importlib; globals().update({k:v for k,v in vars(importlib.import_module(name)).items() if not k.startswith('__')})
import travel
WORLD=False; TS=1
def draw(me=None):
    '''One continent. WORLD=True leaves out the frame, title, legend, boats and margin notes.'''
    T9=9.1*TS; c=C(); rs=np.random.RandomState(11); QS=[pts(coast([S(*p) for p in K],SEED+i,(9 if TITLE=='Antonica' else 17) if i==0 else 8))[::2 if len(K)>12 else 4] for i,K in enumerate(COASTS) if not(WORLD and TITLE=='Odus' and i==len(COASTS)-1)]
    for e in () if WORLD else (4,9): c.box(0,448,448,896-2*e,896-2*e,ROCK)
    c.w=3; [c.poly(0,q+q[:1],COAST) for q in QS]; c.w=1
    m=np.zeros((N,N),np.uint8)
    for q in QS: cv2.fillPoly(m,[np.array(q,np.int32)],1)
    for u,v,rx,ry,sd in WATERS: x,y=S(u,v); cv2.ellipse(m,(int(x),int(y)),(int(rx),int(ry)),0,0,360,0,-1) if rx*ry>2500 else None
    dm=cv2.distanceTransform(m,cv2.DIST_L2,5)
    nz=lambda s,a:cv2.resize(rs.uniform(-1,1,(s,s)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*a
    yy,xx=np.mgrid[0:N,0:N].astype(np.float32); xw,yw=xx+nz(16,7)+nz(50,3),yy+nz(16,7)+nz(50,3); names=list(LAND)
    D=np.array([((abs(xw-S(u,v)[0])/a)**2.6+(abs(yw-S(u,v)[1])/b)**2.6)**(1/2.6) for u,v,a,b,_ in LAND.values()]); lab=np.where((D.min(0)<1.13)&(m>0)&(dm>3),D.argmin(0),-1)
    cityb={}
    for n,(u,v,w,h,_) in CITIES.items():
        w*=TS; h*=TS
        x,y=S(u,v); cityb[n]=(x-w/2,y-h/2,x+w/2,y+h/2); lab[int(y-h/2-4):int(y+h/2+5),int(x-w/2-4):int(x+w/2+5)]=-2
    res=[tuple(b) for b in cityb.values()]
    # zone outlines: each shared edge once
    for i in range(len(names)):
        cs,_=cv2.findContours((lab==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for ct in cs:
            if cv2.contourArea(ct)<150: continue
            P=ct[:,0,:]; run=[]
            def flush():
                if len(run)>6:
                    a=cv2.approxPolyDP(np.array(run,np.int32).reshape(-1,1,2),1.5,False)[:,0,:]
                    for p,r in zip(a,a[1:]): c.dash(0,*map(float,p),*map(float,r),(90,90,90),*((12,7) if WORLD else (6,3.5)))
            for x,y in P:
                w=lab[max(0,y-2):y+3,max(0,x-2):x+3]; near=set(np.unique(w))-{i}
                if any(o>=0 and o<i for o in near) or -2 in near or dm[y,x]<9: flush(); run=[]
                else: run.append((x,y))
            flush()
    for R in RIVERS:
        a=[S(*p) for p in R]; s=[]
        for p,r in zip(a,a[1:]):
            L=math.hypot(r[0]-p[0],r[1]-p[1]); k=max(2,int(L/11))
            for j in range(k): t=j/k; s.append((p[0]+(r[0]-p[0])*t+rs.uniform(-2.4,2.4),p[1]+(r[1]-p[1])*t+rs.uniform(-2.4,2.4)))
        s.append(a[-1]); c.w=2; c.poly(0,s,(40,95,170)); c.w=1; res+=[(x-4,y-4,x+4,y+4) for x,y in s]
    def water(u,v,rx,ry,sd):
        x,y=S(u,v); p=pts(coast([(x+rx*math.cos(a*math.pi/4),y+ry*math.sin(a*math.pi/4)) for a in range(8)],sd,ry*.3))[::8]; c.w=2; c.poly(0,p+p[:1],(40,95,170)); c.w=1
        for dx in(() if any(abs(S(q_[2],q_[3])[0]-x)<rx and abs(S(q_[2],q_[3])[1]-y)<ry for q_ in SITES) else (-rx*.4,rx*.3)): icon(c,0,'wave',x+dx,y,6)
        res.append((x-rx,y-ry,x+rx,y+ry))
    for W_ in WATERS: water(*W_)
    for u,v,rx,ry in CRATERS:
        x,y=S(u,v); c.w=2
        for f_ in(1,.68,.36): c.poly(0,[(x+rx*f_*math.cos(t_*math.pi/9)+rs.uniform(-1.5,1.5),y+ry*f_*math.sin(t_*math.pi/9)+rs.uniform(-1.5,1.5)) for t_ in range(18)]+[(x+rx*f_,y)],ROCK)
        c.w=1; res.append((x-rx,y-ry,x+rx,y+ry))
    LX={}
    for z,(u,v,a,b,k) in LAND.items():
        x,y=S(u,v); y-=LABOFF.get(z,0); x+=LABX.get(z,0); T=wrap(Z[z][0].replace('The ',''),9); h=11.4*TS; LX[z]=(x,y)
        for i,t in enumerate(T): yy=y+(i-(len(T)-1)/2)*h*1.42; c.text(0,x,yy,t,h,INKG,wide=h*.8,f=SQ); w=tw(t,h*.8); res.append((x-w/2-3,yy-h/2-3,x+w/2+3,yy+h/2+3))
    # cities: walls, corner towers, a gate and their districts
    where={}
    for n,(u,v,w,h,ds) in CITIES.items():
        w*=TS; h*=TS
        x0,y0,x1,y1=cityb[n]; x,y=(x0+x1)/2,(y0+y1)/2; c.w=3; c.box(0,x,y,w,h,CITY); c.w=2
        for X in(x0,x1):
            for Y in(y0,y1): c.box(0,X,Y,8*TS,8*TS,CITY)
        T=wrap(n,9) if len(n)>10 else [n]; multi=len(ds)>1; hh=(12 if len(T)==1 else 10.5)*TS; top=y0+13.5*TS if multi else y
        for i,t in enumerate(T): c.w=1; wd=min(hh*.85,(w-14*TS)/(len(t)*5.6-1.6)*6); c.text(0,x,top+(i-(len(T)-1)/2)*hh*1.3,t,hh,BLK,wide=wd)
        if n in STACK:
            c.w=2; k=(h-26*TS)/2
            for i,(z,t,_,_) in enumerate(ds):
                Y=y0+26*TS+i*k; c.line(0,x0,Y,x1,Y,CITY); c.text(0,x,Y+k/2,t,9*TS,BLK,wide=7.4*TS,f=SQ); where[z]=(x,Y+k/2,w,k)
        elif multi:
            c.w=2; c.line(0,x0,y0+26*TS,x1,y0+26*TS,CITY)
            for z,t,a,b in ds:
                if a>0: c.line(0,x0+a*w,y0+26*TS,x0+a*w,y1,CITY)
                k=min(7.4*TS,(w*(b-a)-7*TS)/(len(t)*5.6-1.6)*6); c.text(0,x0+w*(a+b)/2,(y0+26*TS+y1)/2,t,8.6*TS,BLK,wide=k,f=SQ); where[z]=(x0+w*(a+b)/2,(y0+26*TS+y1)/2,w*(b-a),y1-y0-26*TS)
        else: where[ds[0][0]]=(x,y,w,h)
    c.w=1
    # zone lines: a marker where zones meet, or a road where wild country lies between
    P={z:('land',S(v[0],v[1])) for z,v in LAND.items()}
    for n,v in CITIES.items():
        for d in v[4]: P[d[0]]=('city',n)
    for s in SITES: P[s[4]]=('site',S(s[2],s[3]))
    ker=np.ones((9,9),np.uint8); mask=lambda z:(lab==names.index(z)).astype(np.uint8); roads=[]
    def edgept(n,t,z=None):
        b=cityb[n]; X,Y=(b[0]+b[2])/2,(b[1]+b[3])/2; W=[(b[0],Y),(b[2],Y),(X,b[1]),(X,b[3])]
        if (n,z) in GATES: f_,g_=GATES[n,z]; return (b[0]+f_*(b[2]-b[0]),b[1]+g_*(b[3]-b[1]))
        if n in GATES and (n!='x'): return W['wens'.index(GATES[n])]
        return min(W,key=lambda p:math.hypot(p[0]-t[0],p[1]-t[1]))
    def mk(x,y): c.w=2; c.box(0,x,y,7*TS,7*TS,ZL); c.w=1; res.append((x-5,y-5,x+5,y+5))
    log=[]
    for a,b in solve.links+solve.one+EXTRA:
        if a not in P or b not in P: continue
        A,B=P[a],P[b]
        if A[0]=='city' and B[0]=='city': continue
        if B[0]=='land' and A[0]!='land' or A[0]=='site' and B[0]=='city': A,B,a,b=B,A,b,a
        if A[0]=='site' and B[0]=='site':
            (x,y),(X,Y)=A[1],B[1]; d_=math.hypot(X-x,Y-y); e_=11/d_; c.w=2; c.dash(0,x+(X-x)*e_,y+(Y-y)*e_,X-(X-x)*e_,Y-(Y-y)*e_,ZL,5,3); c.w=1; res+=[(x+(X-x)*i_/8-4,y+(Y-y)*i_/8-4,x+(X-x)*i_/8+4,y+(Y-y)*i_/8+4) for i_ in range(1,8)]; continue
        if A[0]=='land' and B[0]=='land':
            e=cv2.dilate(mask(a),ker)&cv2.dilate(mask(b),ker); y,x=np.nonzero(e)
            if len(x)>5: t=((A[1][0]+B[1][0])/2,(A[1][1]+B[1][1])/2); k=np.hypot(x-t[0],y-t[1]).argmin(); mk(x[k],y[k]); continue
            log.append((a,b,'road')); roads.append((A[1],B[1],a,b)); continue
        if A[0]=='land' and B[0]=='city':
            b_=cityb[B[1]]; x,y=edgept(B[1],A[1],a); n=mask(a)[max(0,int(b_[1])-14):int(b_[3])+14,max(0,int(b_[0])-14):int(b_[2])+14].sum()
            if n>20: mk(x,y)
            else: log.append((a,B[1],'road')); roads.append((A[1],(x,y),a,None)); mk(x,y)
            continue
        if A[0]=='land' and B[0]=='site':
            x,y=map(int,B[1]); 
            if mask(a)[max(0,y-16):y+16,max(0,x-16):x+16].sum()==0: log.append((a,b,'road')); roads.append((A[1],B[1],a,None))
            continue
        if A[0]=='city' and B[0]=='site': print('city-site',A[1],b); x,y=min([(cityb[A[1]][0],(cityb[A[1]][1]+cityb[A[1]][3])/2),(cityb[A[1]][2],(cityb[A[1]][1]+cityb[A[1]][3])/2),((cityb[A[1]][0]+cityb[A[1]][2])/2,cityb[A[1]][1]),((cityb[A[1]][0]+cityb[A[1]][2])/2,cityb[A[1]][3])],key=lambda p:math.hypot(p[0]-B[1][0],p[1]-B[1][1])); c.w=2; c.dash(0,x,y,*B[1],ZL,5,3); c.w=1
    for p,r,a,b in roads:      # only the stretch outside the zones
        n=60; seg=[]
        for i in range(n+1):
            x,y=p[0]+(r[0]-p[0])*i/n,p[1]+(r[1]-p[1])*i/n; l=lab[int(y),int(x)]
            if l!=names.index(a) and (b is None or l!=names.index(b)) and not(l==-2 and math.hypot(x-r[0],y-r[1])>12): seg.append((x,y))
        if len(seg)>1: c.w=2; c.dash(0,*seg[0],*seg[-1],ZL,5,3); c.w=1; res+=[(x-4,y-4,x+4,y+4) for x,y in seg]
    print('roads',log)
    for t,k,u,v,z in SITES: x,y=S(u,v); res.append((x-8*TS,y-8*TS,x+8*TS,y+8*TS))
    LBL={}
    for t,k,u,v,z in SITES:
        x,y=S(u,v); c.w=2; icon(c,0,k,x,y,7.5*TS); c.w=1; a,b=(LABPOS[z] if z in LABPOS else place(res,x,y,t,10*TS,8*TS)); LBL[z]=(a,b); res.append((a-3,b-8*TS,a+tw(t,8.2*TS)+3,b+8*TS)); c.text(0,a,b,t,10*TS,DUN if k=='d' else BLK if k=='l' else KIND['p'],'l',wide=8.2*TS,f=SQ); where[z]=(x,y,20*TS,20*TS)
    [where.__setitem__(k_,where[v_]) for k_,v_ in ALIAS.items()]
    for t,u,v in NAMES: x,y=S(u,v); c.text(0,x,y,t,8.4,(40,95,170) if any(k_ in t for k_ in('Deep','Lake','Elizerain','Wayunder')) else (70,50,35) if 1 else (40,95,170),wide=7,f=SQ); res.append((x-tw(t,7)/2,y-6,x+tw(t,7)/2,y+6))
    for t,x,y,col,z in () if WORLD else NOTES:
        c.text(0,x,y,t,8.8,col,'l',wide=7,f=SQ); res.append((x-2,y-6,x+tw(t,7)+2,y+6))
        if z: where[z]=(x+tw(t,7)/2,y,tw(t,7)+10,18)
    # boats
    for (x,y),(X,Y),T_ in () if WORLD else BOATS:
        c.w=2; c.dash(0,x,y,X,Y,BLUE,8,5); c.w=1
        for t,a,b in T_: c.text(0,a,b,t,9.5,BLUE,'l',wide=7.4,f=SQ); res.append((a-2,b-6,a+tw(t,7.4)+2,b+6))
    MK={}
    if 1:      # teleport and loadout marks beside the names, wherever there is room; the world map has room for loadouts only
        ext={}
        for z in LAND: T=wrap(Z[z][0].replace('The ',''),9); w=max(tw(t,T9) for t in T); h=len(T)*16.2*TS; x,y=LX[z]; ext[z]=(x-w/2,y-h/2,x+w/2,y+h/2)
        for n,v in CITIES.items():
            for d in v[4]: ext[d[0]]=cityb[n]
        for t,k,u,v,z in SITES: x,y=S(u,v); a,b=LBL[z]; ext[z]=(min(x-8*TS,a),min(y-8*TS,b-6*TS),max(x+8*TS,a+tw(t,8.2*TS)),max(y+8*TS,b+6*TS))
        RB={z:(x-w/2,y-h/2,x+w/2,y+h/2) for z,(x,y,w,h) in where.items() if z}
        for z in LAND: T=wrap(Z[z][0].replace('The ',''),9); w=max(tw(t,T9) for t in T); h=(len(T)*16-4)*TS; x,y=LX[z]; RB[z]=(x-w/2,y-h/2,x+w/2,y+h/2)
        for t,k,u,v,z in SITES: RB[z]=ext[z]
        cells={d[0]:n for n,v in CITIES.items() for d in v[4] if len(v[4])>1}; todo=[([z],e_) for z,e_ in ext.items() if z not in cells]+[([d[0] for d in v[4]],cityb[n]) for n,v in CITIES.items() if len(v[4])>1]
        for zs,(x0,y0,x1,y1) in todo:      # a city with several zones gets one set of marks
            z=zs[0]; K_=[k for k in ('S' if WORLD else 'SWDP') if any(travel.at(q,k) for q in zs)]
            if not K_: continue
            n=len(K_); s=5.6*TS; st=14.5*TS; w=n*st; best=None
            own=next((q_ for q_ in res if abs(q_[0]-x0)<6*TS and abs(q_[2]-x1)<6*TS and abs(q_[1]-y0)<6*TS and abs(q_[3]-y1)<6*TS),None)
            P_=9 if WORLD else 6; oth=[(a-P_,b-P_,u+P_,v+P_) for q,(a,b,u,v) in RB.items() if (q not in zs or len(zs)>1) and RB[q]!=(RB.get(z) if len(zs)==1 else 0)]; om=[(a-P_+1,b-P_+1,u+P_-1,v+P_-1) for q,(a,b,u,v) in MK.items()]
            X,Y=(x0+x1)/2,(y0+y1)/2; q=w/2+3*TS; C_=[(X,y1+9*TS),(X,y0-9*TS),(x1+q,Y),(x0-q,Y)]+[(X+dx*TS,yy_) for yy_ in(y1+10*TS,y0-10*TS) for dx in(-22,22,-38,38)]+[(x1+q+3*TS,y0+14*TS),(x0-q-3*TS,y0+14*TS),(x1+q+3*TS,y1-14*TS),(x0-q-3*TS,y1-14*TS),(x1+q,y0+7*TS),(x1+q,y1-5*TS),(x0-q,y0+7*TS),(x0-q,y1-5*TS)]
            for j,(x,y) in enumerate(C_):
                bx=(x-w/2,y-7*TS,x+w/2,y+7*TS); un=(min(x0,bx[0]),min(y0,bx[1]),max(x1,bx[2]),max(y1,bx[3])); cost=sum(hit(bx,q_)>0 for q_ in res if q_[:2]!=(x0-3,y0-3) and q_!=own)*10+6*sum(hit(bx,q_)>0 for q_ in oth)+6*sum(hit(un,q_)>0 for q_ in om)+j*.1+(0 if z=='airplane' else 4 if dm[int(min(max(y,0),N-1)),int(min(max(x,0),N-1))]<12 or z in names and lab[int(min(max(y,0),N-1)),int(min(max(x,0),N-1))]!=names.index(z) else 0)
                if best is None or cost<best[0]: best=(cost,x,y,bx)
            _,x,y,bx=best; res.append(bx); MK[z if len(zs)==1 else 'city '+z]=bx
            if best[0]>=10: print('crowded',z,round(best[0],1))
            for i,k in enumerate(K_): travel.shield(c,x,y,s*.95,plain=True) if WORLD else travel.mark(c,k,x-w/2+st*(i+.5),y,s)
    # terrain, denser in the wild country between zones
    r=random.Random(9); out=[]; cnt=collections.Counter()
    for _ in range(14000):
        x,y=r.uniform(40,870),r.uniform(40,870); i,j=int(x),int(y)
        if dm[j,i]<14 or lab[j,i]==-2: continue
        l=lab[j,i]
        if l>=0: k=LAND[names[l]][4]; k='hill' if k=='lake' else k; key=names[l]; mx=4 if WORLD else 8; gap=30
        else:
            k=WILD(x,y); key='wild'; mx=34 if WORLD else 70; gap=25+12*WORLD
        s=8.5*TS; gap*=TS; mx=mx/TS**1.5; b=(x-s*1.1,y-s*(2.1 if k=='lava' else 1.2),x+s*1.1,y+s*1.1)
        if cnt[key]>=mx or any(hit(b,q_)>0 for q_ in res) or any((x-a)**2+(y-d)**2<gap*gap for a,d in out): continue
        out.append((x,y)); cnt[key]+=1; icon(c,0,k,x,y,s)
    c.boxes={z:(x,y,w+8,h+8) for z,(x,y,w,h) in where.items() if z}
    for z in LAND: T=wrap(Z[z][0].replace('The ',''),9); c.boxes[z]=(*LX[z],max(tw(t,T9) for t in T)+14,len(T)*16*TS+10)
    for z,(a,b,u,v) in RB.items():      # the red box takes in the name, the icon and the marks, and nothing else
        if z in MK: m=MK[z]; a,b,u,v=min(a,m[0]),min(b,m[1]),max(u,m[2]),max(v,m[3])
        c.boxes[z]=((a+u)/2,(b+v)/2,u-a+5*TS,v-b+5*TS)
    if WORLD: return c,set(c.boxes)
    c.text(0,24,32,TITLE,24,BLK,'l',wide=20)
    yl=842
    for i,(k,t) in enumerate([e_ for e_ in (('city','City'),('d','Dungeon'),('l','Landmark'),('p','Plane'),('z','Zone line'),('s','Translocator')) if e_[0] not in 'lp' or e_[0] in {q_[1] for q_ in SITES}]):
        x=34+(i%3)*128; y=yl+(i//3)*24; c.w=2
        if k=='city': c.box(0,x,y,18,12,CITY)
        elif k=='z': c.box(0,x,y,7,7,ZL)
        elif k=='s': c.dash(0,x-10,y,x+10,y,BLUE,8,4)
        else: icon(c,0,k,x,y,6.5)
        c.w=1; c.text(0,x+16,y,t,10,BLK,'l',wide=8.2,f=SQ)
    for i,k in enumerate([k for k in 'SWDP' if any(travel.at(z,k) for z in c.boxes)]): x=(432,552,662,772)[i+(0 if any(travel.at(z,'S') for z in c.boxes) else 1)]; travel.mark(c,k,x,866,6.5); c.text(0,x+14,866,travel.NAME[k]+(' port' if k!='S' else ''),10,BLK,'l',wide=8.2,f=SQ)
    if FLY: FLY(c)
    if me: c.w=3; c.box(1,*c.boxes[me],RED)
    return c,set(where)|set(LAND)
if __name__=='__main__':
    import sys; use(sys.argv[1]); c,have=draw(sys.argv[2]); miss=set(getattr(__import__('draw'),sys.argv[4]))-have; print('zones missing:',miss)
    W=1500; k=W/896; bg=150; I=np.full((W,W,3),bg,np.uint8)
    for ly in(0,1):
        for x,y,u,v,col,w in c.l[ly]: cv2.line(I,(int(x*k*16),int(y*k*16)),(int(u*k*16),int(v*k*16)),col[::-1],{1:2,2:3,3:4}[w],cv2.LINE_AA,4)
    cv2.imwrite(sys.argv[3],I); print(sum(map(len,c.l.values())),'lines')
