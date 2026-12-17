import os
from paths import EQL_MAPS,BUILD
import sys,os,math,random,subprocess,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import Z,edges
W,H=896,640
OUT=os.path.join(BUILD,'out')
R,E,_=edges(EQL_MAPS)
R[('freporte','veeshan')]='s'
TRAVEL={('freporte','qeynos')}  # cross-continent translocator: noted, not drawn through the land map
FILL={'c':('#f3dfa6','#8a5a12'),'o':('#d5e0b4','#55702f'),'d':('#dfc3b4','#8c3b2a'),'p':('#d6cbe8','#5f4593')}
INK='#33251a'; SEA='#1f5f86'
def grid(cols,rows,x0,y0,dx,dy): return lambda c,r:(x0+dx*c,y0+dy*r)
def wrap(s,n=12):
    if len(s)<=n: return [s]
    w=s.split(); best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]); m=max(len(a),len(b))
        if best is None or m<best[0]: best=(m,[a,b])
    return best[1] if best else [s]
def base(title,sub):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><filter id="p" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .32  0 0 0 0 .16  .55 0 0 0 -.17"/></filter>
<radialGradient id="v" r=".75"><stop offset=".6" stop-color="#5a3a17" stop-opacity="0"/><stop offset="1" stop-color="#5a3a17" stop-opacity=".38"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="#ecdfc0"/><rect width="{W}" height="{H}" filter="url(#p)"/><rect width="{W}" height="{H}" fill="url(#v)"/>
<rect x="5.5" y="5.5" width="{W-11}" height="{H-11}" fill="none" stroke="#6b4a24" stroke-width="1.5"/>
<text x="22" y="35" font-family="Cardo" font-weight="700" font-size="25" fill="{INK}">{title}</text>
<text x="{W-22}" y="33" text-anchor="end" font-family="Fira Sans" font-size="12" fill="#5b432a">{html.escape(sub)}</text>'''
def legend(y=H-24):
    s='';x=24
    for k,n in (('c','City'),('o','Outdoor'),('d','Dungeon'),('p','Plane')):
        s+=f'<rect x="{x}" y="{y-10}" width="18" height="12" rx="3" fill="{FILL[k][0]}" stroke="{FILL[k][1]}" stroke-width="1.3"/><text x="{x+24}" y="{y}" font-family="Fira Sans" font-size="12.5" fill="{INK}">{n}</text>'; x+=88
    s+=f'<path d="M{x+10} {y-4}h34" stroke="{INK}" stroke-width="2"/><text x="{x+50}" y="{y}" font-family="Fira Sans" font-size="12.5" fill="{INK}">Zone line</text>'; x+=122
    s+=f'<path d="M{x+10} {y-4}h34" stroke="{SEA}" stroke-width="2" stroke-dasharray="6 4"/><text x="{x+50}" y="{y}" font-family="Fira Sans" font-size="12.5" fill="{INK}">Boat, translocator, portal or click</text>'
    return s
def graph(name,title,sub,pos,bw,bh,fs,notes={},extra=''):
    s=base(title,sub); seen=0
    for (a,b),k in sorted(R.items(),key=lambda t:t[1]):
        if a in pos and b in pos and (a,b) not in TRAVEL:
            (x,y),(u,v)=pos[a],pos[b]; seen+=1
            st=f'stroke="{SEA}" stroke-width="2" stroke-dasharray="6 4"' if k=='s' else f'stroke="{INK}" stroke-width="2"'
            s+=f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" {st}/>'
            for q,(p,t) in pos.items():      # a line must never run behind an unrelated box
                if q in(a,b): continue
                for i in range(101):
                    X=x+(u-x)*i/100;Y=y+(v-y)*i/100
                    if abs(X-p)<bw/2+1 and abs(Y-t)<bh/2+1: print('  HIT',name,a,b,'over',q);break
    for k,(x,y) in pos.items():
        n,t=Z[k]; f,c=FILL[t]; L=wrap(n)
        s+=f'<rect x="{x-bw/2:.1f}" y="{y-bh/2:.1f}" width="{bw}" height="{bh}" rx="5" fill="{f}" stroke="{c}" stroke-width="1.5"/>'
        for i,l in enumerate(L):
            s+=f'<text x="{x:.1f}" y="{y+fs*.35+(i-(len(L)-1)/2)*(fs+1):.1f}" text-anchor="middle" font-family="Fira Sans" font-weight="600" font-size="{fs}" fill="{INK}">{html.escape(l)}</text>'
        if k in notes:
            s+=f'<text x="{x:.1f}" y="{y+bh/2+11:.1f}" text-anchor="middle" font-family="Fira Sans" font-weight="600" font-size="10.5" fill="{SEA}" stroke="#ecdfc0" stroke-width="3" paint-order="stroke">{html.escape(notes[k])}</text>'
    save(name,s+extra+legend()+'</svg>'); print(name,len(pos),'zones',seen,'links')
    return set(pos)
def save(n,s):
    pass   # early SVG sheets, no longer written
g=grid(10,10,50,72,88.4,54)
ant={k:g(*v) for k,v in {
'halas':(0,1),'everfrost':(1,1),'permafrost':(2,1),'blackburrow':(1,2),'qeytoqrg':(1,3),'qrg':(0,3),'qeynos2':(1,4),'qeynos':(1,5),'qcat':(0,4.5),
'qey2hh1':(2,3),'northkarana':(3,3),'eastkarana':(4,3),'southkarana':(3,4),'paw':(2,4),'lakerathe':(3,5),'arena':(2,5),'rathemtn':(3,6.5),
'feerrott':(4,8),'oggok':(3,8),'cazicthule':(4,9),'fearplane':(5,9),'innothule':(6,8),'grobb':(6,7),'guktop':(6,9),'gukbottom':(7,9),'sro':(8,8),'oasis':(8,7),'hateplane':(7,7),
'nro':(8,6),'newsebexp':(7,6),'freporte':(9,6),'airplane':(9,7),'freportw':(9,5),'freportn':(9,4),'ecommons':(8,5),'commons':(6,5),'befallen':(5,5),'kithicor':(6,4),'rivervale':(6,3),'misty':(6,2),
'runnyeye':(5,2),'beholder':(4,2),'highpass':(5,3),'highkeep':(5,4),'nektulos':(8,3),'neriaka':(9,3),'neriakb':(9,2.15),'neriakc':(9,1.28),'lakenerius':(7,3),'nektropos':(7,2.15),'nektrunder':(7,4),
'lavastorm':(8,2),'najena':(7,1.28),'soldunga':(7,0),'soldungb':(8,0),'soltemple':(9,0)}.items()}
A=graph('antonica','Antonica','Zone connections · not to scale',ant,80,32,11.5,
 {'qeynos':'to Odus, Freeport','freporte':'Faydwer, Qeynos','oasis':'to Timorous Deep','neriakc':'from The Hole'})
g=grid(0,0,100,100,172,84)
fay={k:g(*v) for k,v in {'oot':(0,2),'butcher':(1,2),'kaladima':(1,1),'kaladimb':(1,0),'cauldron':(1,3.4),'kedge':(0,4.6),'unrest':(1,4.8),'gfaydark':(2.4,2),'crushbone':(2.4,.7),
'felwithea':(3.5,1.3),'felwitheb':(4,.3),'lfaydark':(2.4,3.4),'mistmoore':(2.4,4.8),'steamfont':(3.6,3.4),'akanon':(3.6,4.8)}.items()}
A|=graph('faydwer','Faydwer','Zone connections · not to scale',fay,126,44,14.5,{'oot':'to Freeport','butcher':'to Timorous Deep'})
g=grid(0,0,22,100,164,84)
od={k:g(*v) for k,v in {'erudsxing':(4,.6),'erudnext':(2.6,.6),'erudnint':(1.2,.6),'tox':(2.6,2),'kerraridge':(4,2),'paineel':(2.6,3.4),'hole':(1.2,3.4),'warrens':(2.6,4.8),'stonebrunt':(4,4.8)}.items()}
A|=graph('odus','Odus','Zone connections · not to scale',od,132,46,15,{'erudsxing':'to South Qeynos','hole':'one-way portal to Neriak Third Gate'})
g=grid(0,0,66,82,109,73)
ku={k:g(*v) for k,v in {'veeshan':(0,0),'skyfire':(1,0),'overthere':(3,1),'charasis':(3,0),'burningwood':(1,3),'chardok':(0,3),'frontiermtns':(3,3),'lakeofillomen':(4,3),'veksar':(3.15,4.1),
'warslikswood':(5,2),'dalnir':(5,1),'droga':(2,1.4),'nurga':(1.75,2.25),'dreadlands':(2.2,5),'karnor':(1,5),'firiona':(4,5),'cabeast':(5,3.25),'fieldofbone':(6,2.65),'kurn':(7.06,3.2),'kaesora':(7.06,2.5),
'emeraldjungle':(6.9,5),'citymist':(7.06,3.92),'swampofnohope':(5.5,5),'trakanon':(6.5,6.3),'sebilis':(5.3,6.3),'timorous':(6.4,1.15)}.items()}
A|=graph('kunark','Kunark','Zone connections · not to scale',ku,94,38,12.5,{'timorous':'to Faydwer, Oasis','veeshan':'exit to Freeport'})
print('missing from all maps:',set(Z)-A)
shown=[p for p in R if any(p[0] in q and p[1] in q for q in(ant,fay,od,ku))]
print('links only on World/notes:',[p for p in R if p not in shown])
# ---- World tab: invented coastlines, schematic placement ----
def coast(pts,seed,amp=9):
    r=random.Random(seed); P=pts[:]
    for lv in range(5):
        N=[]
        for i,(x,y) in enumerate(P):
            u,v=P[(i+1)%len(P)]; d=math.hypot(u-x,v-y); o=r.uniform(-1,1)*min(amp,d*.2)
            N+=[(x,y),((x+u)/2-(v-y)/d*o,(y+v)/2+(u-x)/d*o)]
        P=N; amp*=.62
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z'
L=[('Antonica',[(215,110),(270,82),(345,92),(400,78),(470,84),(540,74),(590,104),(606,150),(586,205),(604,262),(592,330),(560,392),(498,418),(440,452),(380,440),(335,400),(300,350),(262,318),(222,290),(196,240),(212,180)],3),
('Faydwer',[(712,150),(770,128),(826,146),(856,196),(848,258),(820,312),(764,330),(716,300),(694,246),(700,192)],5),
('Odus',[(56,268),(104,250),(142,276),(150,330),(138,392),(108,440),(66,430),(42,376),(40,316)],8),
('Kunark',[(470,498),(530,482),(600,490),(668,480),(720,506),(730,548),(690,584),(610,592),(530,588),(478,566),(456,532)],13)]
s=base('Norrath','World overview · schematic, not to scale').replace('fill="#ecdfc0"/><rect','fill="#cfd8c8"/><rect',1)
for n,p,sd in L:
    d=coast(p,sd)
    for w,o in((22,.13),(13,.2),(5,.35)): s+=f'<path d="{d}" fill="none" stroke="{SEA}" stroke-opacity="{o}" stroke-width="{w}" stroke-linejoin="round"/>'
    s+=f'<path d="{d}" fill="#e6d6a8" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
def isl(x,y,r,sd): return f'<path d="{coast([(x+r*1.4*math.cos(a*math.pi/4),y+r*math.sin(a*math.pi/4)) for a in range(8)],sd,4)}" fill="#e6d6a8" stroke="{INK}" stroke-width="1.4"/>'
s+=isl(172,372,9,2)+isl(652,236,9,4)+isl(772,424,14,6)
def route(d): return f'<path d="{d}" fill="none" stroke="{SEA}" stroke-width="2.2" stroke-dasharray="7 5"/>'
s+=route('M222 262Q176 300 172 362')+route('M160 372Q146 350 132 300')+route('M590 232Q620 226 640 234')+route('M664 236Q690 236 706 234')
s+=route('M716 262Q716 370 758 418')+route('M776 440Q770 520 722 530')+route('M588 338Q660 420 752 426')
def dot(x,y,n,a='start',dx=7,dy=4,city=1):
    m=f'<circle cx="{x}" cy="{y}" r="4" fill="#b3261e" stroke="#fff4d8" stroke-width="1.2"/>' if city else ''
    return m+f'<text x="{x+dx}" y="{y+dy}" text-anchor="{a}" font-family="Fira Sans" font-weight="600" font-size="12.5" fill="{INK}" stroke="#e6d6a8" stroke-width="2.6" stroke-linejoin="round" paint-order="stroke">{html.escape(n)}</text>'
def nm(x,y,n,sz=30): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Cardo" font-weight="700" font-size="{sz}" letter-spacing="3" fill="#7a3b16" fill-opacity=".8">{n}</text>'
def area(x,y,n): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Cardo" font-style="italic" font-size="15.5" fill="#4d5b2a">{html.escape(n)}</text>'
def sea(x,y,n,a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Cardo" font-style="italic" font-weight="400" font-size="15" fill="{SEA}">{html.escape(n)}</text>'
s+=nm(398,236,'ANTONICA',32)+nm(776,246,'FAYDWER',20)+nm(94,352,'ODUS',20)+nm(586,566,'KUNARK',26)
dots=[(272,118,"Halas"),(228,262,"Qeynos"),(218,196,"Surefall Glade"),(548,150,"Neriak"),(452,186,"Rivervale"),(392,276,"Highpass"),(588,232,"Freeport"),(352,392,"Oggok"),(446,402,"Grobb"),
 (734,166,"Kaladim"),(832,206,"Felwithe"),(806,290,"Ak'Anon"),(124,296,"Erudin"),(92,404,"Paineel"),(652,538,"Cabilis")]
for a in dots:
    left=a[2] in('Freeport','Erudin','Ak\'Anon','Felwithe'); s+=dot(*a,*(('end',-8) if left else ()))
s+=area(296,158,'Everfrost')+area(326,300,'Plains of Karana')+area(498,116,'Lavastorm')+area(510,262,'Commonlands')+area(538,316,'Desert of Ro')+area(338,346,'Rathe')
s+=area(510,522,'Skyfire')+area(604,516,'Lake of Ill Omen')
s+=sea(184,392,"Erud's Crossing",'start')+sea(652,216,'Ocean of Tears')
s+=sea(800,430,'Timorous','start')+sea(800,447,'Deep','start')
s+=f'''<g font-family="Fira Sans" font-size="12" fill="{INK}"><text x="24" y="492" font-weight="600" font-size="13">Long-distance travel</text>
<text x="24" y="511">South Qeynos – Erud's Crossing – Erudin</text><text x="24" y="528">South Qeynos – East Freeport (translocator)</text><text x="24" y="545">East Freeport – Ocean of Tears – Butcherblock</text>
<text x="24" y="562">Butcherblock – Timorous Deep – Field of Bone</text><text x="24" y="579">Oasis of Marr – Timorous Deep</text><text x="24" y="596">Timorous Deep has exits to 12 home cities</text></g>'''
s+=f'<path d="M24 618h34" stroke="{SEA}" stroke-width="2.2" stroke-dasharray="7 5"/><text x="66" y="622" font-family="Fira Sans" font-size="12.5" fill="{INK}">Boat or translocator route</text>'
save('world',s+'</svg>')

def _bez(d):
    n=[float(v) for v in __import__('re').findall(r'-?\d+',d)]; P=list(zip(n[::2],n[1::2])); a,b,c=P[:3]
    return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [i/24 for i in range(25)]]
routes=[_bez(m) for m in __import__('re').findall(r'M\d+ \d+Q\d+ \d+ \d+ \d+',s)]
