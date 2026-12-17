import os,random,math,cv2,numpy as np,zipfile
from scipy.spatial import Voronoi
from lib import *; from lib import SQ
GREY=(110,110,110); ROCK=(139,69,19); INKG=(0,55,0); CITY=(130,60,0); DUN=(120,0,0); DUNE=(170,120,40); SEA=(70,130,180)
VW,VC,VZ='EQL 1 World','EQL 2 Continent','EQL 3 Zone Connections'
def icon(c,ly,k,x,y,s):
    P=lambda *q,col:c.poly(ly,[(x+a*s,y+b*s) for a,b in q],col)
    if k in('mt','lava'): P((-1,.8),(0,-1),(1,.8),col=ROCK if k=='mt' else (200,0,0)); P((0,-1),(.15,0),(.45,.5),col=ROCK)
    if k=='lava': P((-.2,-1.2),(.1,-1.6),(-.1,-2),col=(200,0,0))
    if k=='hill': P((-1,.4),(-.5,-.3),(.1,-.3),(.8,.4),col=ROCK)
    if k=='grass': P((-.5,.4),(-.3,-.3),col=KIND['o']); P((0,.4),(0,-.5),col=KIND['o']); P((.5,.4),(.3,-.3),col=KIND['o'])
    if k=='tree': P((0,-1.1),(.65,.5),(-.65,.5),(0,-1.1),col=KIND['o']); P((0,.5),(0,1),col=ROCK)
    if k=='jungle': P((0,1),(0,-.2),col=ROCK); P((-.9,-.1),(-.4,-.8),(.4,-.8),(.9,-.1),(-.9,-.1),col=KIND['o'])
    if k=='swamp': P((-.9,.5),(.9,.5),col=SEA); P((-.4,.5),(-.5,-.5),col=KIND['o']); P((.1,.5),(.1,-.8),col=KIND['o']); P((.5,.5),(.7,-.3),col=KIND['o'])
    if k=='dune': P((-1,.3),(-.4,-.3),(.2,.3),col=DUNE); P((0,.1),(.5,-.3),(1,.3),col=DUNE)
    if k=='wave': P((-1,0),(-.5,-.4),(0,0),(.5,-.4),(1,0),col=SEA)
    if k=='c': P((-1,1),(-1,-.6),(-.4,-.6),(-.4,-.1),(.4,-.1),(.4,-.6),(1,-.6),(1,1),(-1,1),col=CITY); P((-.3,1),(-.3,.4),(.3,.4),(.3,1),col=CITY)
    if k=='d': P((-1,1),(-1,0),(-.5,-.8),(.5,-.8),(1,0),(1,1),(-1,1),col=DUN); P((-.4,1),(-.4,.2),(.4,.2),(.4,1),col=DUN)
    if k=='l': P((0,-1),(.9,.8),(-.9,.8),(0,-1),col=(0,0,0)); P((0,-.2),(0,.4),col=(0,0,0))
    if k=='p': P((0,-1.1),(.9,0),(0,1.1),(-.9,0),(0,-1.1),col=KIND['p']); P((-.35,0),(.35,0),col=KIND['p'])
def lake(c,x,y,rx,ry,sd): q=pts(coast([(x+rx*math.cos(a*math.pi/4),y+ry*math.sin(a*math.pi/4)) for a in range(8)],sd,ry*.35))[::8]; c.poly(0,q+q[:1],(0,0,255))
def pts(d): return [tuple(map(float,p.split())) for p in d.strip('MZ').split('L')]
tw=lambda t,h:(len(t)*5.6-1.6)*h/6
hit=lambda a,b:max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
def place(res,x,y,t,h,r,size=896):
    '''Pick the label side with the least overlap.'''
    w=tw(t,h*.82); best=None
    for i,(ax,ay) in enumerate([(x+r+3,y),(x-r-3-w,y),(x-w/2,y+r+h*.5+3),(x-w/2,y-r-h*.5-3),(x+r,y+r),(x+r,y-r),(x-w-r,y+r),(x-w-r,y-r)]):
        b=(ax-1.5,ay-h/2-1.5,ax+w+1.5,ay+h/2+1.5); o=sum(hit(b,q) for q in res)+(9e9 if b[0]<8 or b[2]>size-8 or b[1]<8 or b[3]>size-8 else 0)+i*.4
        if best is None or o<best[0]: best=(o,ax,ay,b)
    if best[0]>25: print('   tight label',t,round(best[0]))
    res.append(best[3]); return best[1],best[2]
