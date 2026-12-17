"""Build the full pack: one world view, four continent views and four zone-connection views, each a drop-down entry."""
import os,sys,zipfile
from lib import *; import lib
import lore,world,version,travel
GATE=(60,60,60); SHIPS={('butcher','oot'),('erudnext','erudsxing'),('fieldofbone','timorous')}      # translocator routes, from the game's own exit labels
VW='World Map'; VC=lambda n:'World Map - '+n; VZ=lambda n:'Zone Connections - '+n
w,B=world.world(); copy=lambda c:{k:list(v) for k,v in c.l.items()}
def emit(view,base,boxes,hh,top,extra=None):
    """Every zone gets a file in every view, so any continent can be looked up from anywhere. Away from home: no red box, fewer copies."""
    lib.TOL={VW:.3}.get(view,.35); base.l={k:lib.slim(v,lib.TOL) for k,v in base.l.items()}; n=sum(x[5] for v in base.l.values() for x in v); print(view,n,'strokes')
    for me in Z:
        c=C(); c.l.update(copy(base)); c.w=2
        if me in boxes:
            for e in(0,1.8) if view!=VW else (0,1.2): x,y,a,b=boxes[me]; c.box(1,x,y,a+2*e,b+2*e,RED)
            if extra: extra(c,me)
            lib.BUDGET=24000
        else: lib.BUDGET=1; c.w=1; c.line(1,440,hh+top-10,456,hh+top-10,(139,69,19))   # an empty layer 1 could let the game's own labels back in
        c.write(view,me,hh,top)
heights0=lib.heights
def heights(zone,n,budget=None): 
    if lib.BUDGET==1:   # one flat copy plus the tall one
        return [round(ZS[zone][len(ZS[zone])//2])],25
    return heights0(zone,n,lib.BUDGET)
lib.heights=heights
emit(VW,w,{z:b[1:] for z,b in B.items()},896,0)
for n,mod in world.CONT:
    lore.use(mod); c,_=lore.draw(); emit(VC(n),c,c.boxes,896,0)
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build.py')).read(); a=src.index("g=lambda x0,y0,dx,dy"); b=src.index("PREV=[]"); exec(src[a:b])
for name,pos,bw,bh,notes in CH:
    c=C(); c.text(0,24,24,name+' zone connections',15,BLK,'l'); x=30; LY=608; b=c
    for k,n in (('c','City'),('o','Outdoor'),('d','Dungeon'),('p','Plane')): b.box(0,x,LY,16,11,KIND[k]); b.text(0,x+14,LY,n,7,BLK,'l'); x+=92
    b.line(0,x,LY,x+30,LY,ZL); b.text(0,x+38,LY,'Zone line',7,BLK,'l'); x+=115; b.dash(0,x,LY,x+34,LY,BLUE); b.text(0,x+42,LY,'Translocator',7,BLK,'l'); x+=140; b.dash(0,x,LY,x+34,LY,GATE); b.text(0,x+42,LY,'Portal or click',7,BLK,'l')
    E=[(p,k) for p,k in R.items() if p[0] in pos and p[1] in pos and p not in TRAVEL and p!=('cabeast','timorous')]; b.w=3      # Cabilis is only reached by Miragul's Highway
    NH,NW,NP=(7,5.2,10) if bw>=90 else (5.5,4.3,7.5)      # note height, width, line pitch: larger where the chart has room
    def under(l,z,first):   # start below the blue note when a link leaves through the bottom of a box
        x,y,u,v=l if first else (l[2],l[3],l[0],l[1])
        if z in notes and abs(y-(pos[z][1]+bh/2))<.5 and v>y+20: d=12+NP*notes[z].count('|')+(NH>6); t=d/(v-y); x,y=x+(u-x)*t,y+d
        return (x,y,u,v) if first else (u,v,x,y)
    for (p,q),k in E: l=under(under(clip(*pos[p],*pos[q],bw,bh),p,True),q,False); (b.dash if k=='s' else b.line)(0,*l,(BLUE if (p,q) in SHIPS else GATE) if k=='s' else ZL)
    b.w=1; x=30; b.text(0,x-8,590,'Teleports',7,BLK,'l'); x+=70
    for k in 'WDPM': travel.mark(b,k,x,590,5); b.text(0,x+10,590,travel.NAME[k],7,BLK,'l'); x+=(150 if k=='M' else 76)
    travel.shield(b,x,590,5); b.text(0,x+10,590,'Loadout swap',7,BLK,'l')
    for z,(x,y) in pos.items():
        if z in travel.SAFE: travel.shield(b,x-bw/2+6,y-bh/2-8.8,4.8)
        for i,k in enumerate(travel.at(z,'WDPM')+(['M'] if z=='timorous' else [])): travel.mark(b,k,x+bw/2-6-i*12.5,y-bh/2-8.8,4.8)
    if name=='Kunark':
        import kun_data; kun_data.highway(b,512,-48); X,Y=pos['timorous']; b.dash(0,X+bw/2-6,115,X+bw/2-6,Y-bh/2-15,travel.COL['M'],4,3)   # room plan beside Timorous Deep
    b.w=2
    for z,(x,y) in pos.items():
        nm,t=Z[z]; b.box(0,x,y,bw,bh,KIND[t]); T=wrap(nm,12); h=bh*.34; wd=min(bw*.93/(max(map(len,T))*5.6-1.6)*6,h*.95)
        for i,l in enumerate(T): b.text(0,x,y+(i-(len(T)-1)/2)*h*1.36,l,h,BLK,wide=wd)
        for i,t in enumerate(notes.get(z,'').split('|') if z in notes else ()): b.text(2,x-bw/2+(15 if z=='neriakc' else 1),y+bh/2+7+i*NP,t,NH,GATE if z in('veeshan','neriakc','hole') else BLUE,'l',wide=min(NW,(bw-2)*6/(len(t)*5.6-1.6)))      # left, clear of marks on the box below
    def extra(c,me):
        for (p,q),_ in E:
            if me in(p,q): c.box(1,*pos[q if me==p else p],bw,bh,RED)
    emit(VZ(name),b,{z:(x,y,bw,bh) for z,(x,y) in pos.items()},620,6,extra)
NOTE="""World and zone connection maps for EverQuest Legends, version """+version.VERSION+"""
From the Reihan's Atlas project

INSTALL
  Extract this zip into the "maps" folder inside your EverQuest Legends folder.
  You should end up with the nine folders listed below.
  In game, open the map (M) and pick one from the drop-down at the upper left.

MAPS
  World Map                   all four continents
  World Map - Antonica        (also Faydwer, Kunark, Odus)
  Zone Connections - Antonica (also Faydwer, Kunark, Odus)

The red box marks the zone you are in. Ignore the game's own arrow on these
maps: it follows your position inside the zone, not on the chart.

MARKS (teleports are on the continent and zone connection maps)
  Blue star      wizard spell, including evacuations
  Green ring     druid spell, including evacuations
  Orange flask   alchemy potion
  Purple portal  Miragul's Highway, the one-way portal room in Timorous Deep
  Blue dashes    translocators at the docks, which replaced the ships
  Teal shield    you can swap loadouts here (all maps)

REMOVE
  Delete those nine folders. The game's own map files are never changed.

Free to use, change and share under the MIT License (see World Map LICENSE.txt).
Unofficial fan project, not affiliated with or endorsed by Daybreak Game Company.
EverQuest is a trademark of Daybreak Game Company LLC.
"""
OUT=os.environ.get('ATLAS_OUT','.'); O=os.path.join(OUT,f'Reihans-Atlas-{version.VERSION}.zip'); M=ROOT+'/maps'; tot=0
with zipfile.ZipFile(O,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as zf:
    zf.writestr('World Map README.txt',NOTE.replace('\n','\r\n'))
    zf.write(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','LICENSE'),'World Map LICENSE.txt')
    for v in sorted(os.listdir(M)):
        F=sorted(os.listdir(f'{M}/{v}')); assert len(F)==2*len(Z)
        for f in F: zf.write(f'{M}/{v}/{f}',f'{v}/{f}'); tot+=os.path.getsize(f'{M}/{v}/{f}')
        print(v,len(F))
print('total',tot>>20,'MB; zip',os.path.getsize(O)>>20,'MB; most lines',max(v[2] for v in lib.WIN.values()))
