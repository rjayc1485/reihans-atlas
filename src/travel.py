"""Teleport destinations and the marks that show them."""
import math,os
from lib import BLK,SQ
STYLE=os.environ.get('TELE_STYLE','symbols')      # symbols or letters
W=('northkarana tox gfaydark commons stonebrunt nektulos nro cazicthule qey2hh1 dreadlands sro skyfire emeraldjungle airplane hateplane').split()
D=('northkarana eastkarana qrg butcher commons tox sro stonebrunt steamfont lavastorm feerrott dreadlands misty skyfire emeraldjungle').split()
P=('everfrost innothule fieldofbone').split()
M=('cabeast freporte halas felwithea gfaydark neriakb erudnext oggok grobb rivervale akanon kaladima').split()   # Miragul's Highway
SAFE=('qeynos qeynos2 qrg freportw freportn freporte halas neriaka neriakb neriakc grobb oggok rivervale erudnext erudnint paineel kaladima kaladimb felwithea felwitheb gfaydark akanon cabeast newsebexp arena fieldofbone swampofnohope warslikswood qeytoqrg everfrost nektulos innothule feerrott misty ecommons nro tox kerraridge butcher steamfont').split()   # loadout swapping
COL={'W':(0,95,200),'D':(0,135,60),'P':(210,100,0),'M':(150,0,190)}
NAME={'W':'Wizard','D':'Druid','P':'Potion','M':"Miragul's Highway"}
def shield(c,x,y,s,plain=False):
    col=(0,120,135); P=lambda r:[(x+a*s*r,y+b*s*r) for a,b in((0,-1.1),(.45,-.85),(.95,-.8),(.9,.1),(.5,.75),(0,1.15),(-.5,.75),(-.9,.1),(-.95,-.8),(-.45,-.85),(0,-1.1))]
    c.w=2; c.poly(0,P(1),col)
    if plain: return
    c.w=1; c.poly(0,[(x,y-s*.7),(x,y+s*.75)],col); c.poly(0,[(x-s*.6,y-s*.15),(x+s*.6,y-s*.15)],col)
    c.w=1
S=SAFE; COL['S']=(0,120,135); NAME['S']='Loadout swap'
def at(z,kinds='WDP'): return [k for k in kinds if z in globals()[k]]
def mark(c,k,x,y,s):
    if k=='S': return shield(c,x,y,s)
    L=lambda *q:c.poly(0,[(x+a*s,y+b*s) for a,b in q],COL[k]); R=lambda r,ry=None,n=10:L(*[(r*math.cos(i*2*math.pi/n),(ry or r)*math.sin(i*2*math.pi/n)) for i in range(n+1)])
    c.w=2
    if k=='M': R(.62,1); c.w=1; R(.25,.5,8)
    elif STYLE=='letters': c.w=1; R(1.12); c.w=2; c.text(0,x,y,k,s*1.15,COL[k],wide=s*.95,f=SQ)
    elif k=='W': L(*[((1.15 if i%2==0 else .36)*math.sin(i*math.pi/4),-(1.15 if i%2==0 else .36)*math.cos(i*math.pi/4)) for i in range(9)])
    elif k=='D': R(.9); c.w=1; R(.3,n=6)
    elif k=='P': L((-.32,-1),(.32,-1)); L((-.2,-1),(-.2,-.3),(-.85,.9),(.85,.9),(.2,-.3),(.2,-1)); c.w=1; L((-.5,.3),(.5,.3))
    c.w=1
