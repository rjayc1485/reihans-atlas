"""Lay zones out by matching exit coordinates: centre_a + exit(a->b) should equal centre_b + exit(b->a)."""
import os
from paths import EQL_MAPS,BUILD
import sys,re,collections,numpy as np,cv2
sys.path.insert(0,'src')
from data import Z,A,IGN
D=os.path.join(EQL_MAPS,'')
bb={};ex=collections.defaultdict(list)
for z in Z:
    q=np.array([[float(v) for v in l[1:].split(',')[:6]] for l in open(D+z+'.txt',errors='replace') if l[0]=='L']); X=q[:,[0,3]];Y=q[:,[1,4]]
    bb[z]=(X.min(),Y.min(),X.max(),Y.max())
    try: f=open(D+z+'_1.txt')
    except: continue
    for l in f:
        if l[0]!='P': continue
        p=l[1:].split(','); t=p[-1].strip()
        if IGN.search(t) or re.search(r'portal|click|translocator|boat|ferry|jump|One-Way',t) or z=='timorous': continue
        s=re.sub('^the ','',re.sub(r'\(.*?\)','',re.sub('^to_','',t)).replace('_',' ').strip().lower()); k=A.get(s)
        if k and k!=z: ex[z,k].append((float(p[0]),float(p[1])))
ex={k:np.mean(v,0) for k,v in ex.items()}
links=[(a,b) for a,b in ex if a<b and (b,a) in ex]; one=[(a,b) for a,b in ex if (b,a) not in ex]
if __name__=='__main__':
    print(len(links),'two-sided; one-sided',one)
    adj=collections.defaultdict(set)
    for a,b in links+one: adj[a].add(b);adj[b].add(a)
    seen=set()
    for root in('commons','gfaydark','tox','fieldofbone'):
        C=[root]; 
        for z in C: C+=[b for b in adj[z] if b not in C]
        ix={z:i for i,z in enumerate(C)}; M=[];V=[]
        for a,b in links+one:
            if a in ix:
                r=np.zeros(len(C)); r[ix[a]]=1;r[ix[b]]-=1; eb=ex[b,a] if (b,a) in ex else np.array([(bb[b][0]+bb[b][2])/2,(bb[b][1]+bb[b][3])/2]); M.append(r);V.append(eb-ex[a,b])
        r=np.zeros(len(C));r[0]=1;M.append(r);V.append([0,0]); P=np.linalg.lstsq(np.array(M),np.array(V),rcond=None)[0]
        res=sorted(((np.hypot(*(np.array(M[i])@P-V[i])),a,b) for i,(a,b) in enumerate([l for l in links+one if l[0] in ix])),reverse=True)
        print(root,len(C),'worst mismatches',[(round(d),a,b) for d,a,b in res[:8]])
        B={z:(P[i][0]+bb[z][0],P[i][1]+bb[z][1],P[i][0]+bb[z][2],P[i][1]+bb[z][3]) for z,i in ix.items()}
        x0=min(b[0] for b in B.values());y0=min(b[1] for b in B.values());k=1000/max(max(b[2] for b in B.values())-x0,max(b[3] for b in B.values())-y0)
        I=np.full((1000,1000,3),255,np.uint8); q=lambda x,y:(int((x-x0)*k),int((y-y0)*k))
        for z,b in B.items():
            g=np.array([[float(v) for v in l[1:].split(',')[:6]] for l in open(D+z+'.txt',errors='replace') if l[0]=='L'])+np.tile([*P[ix[z]],0],2)
            for a in g: cv2.line(I,q(a[0],a[1]),q(a[3],a[4]),{'o':(120,180,120),'c':(0,140,230),'d':(60,60,200),'p':(200,0,200)}[Z[z][1]],1)
        for z,b in B.items(): x,y=q((b[0]+b[2])/2,(b[1]+b[3])/2); cv2.putText(I,z,(max(0,x-25),y),0,.42,(0,0,0),1,cv2.LINE_AA)
        cv2.imwrite(f'/tmp/sol_{root}.png',I)
