"""Faydwer. Coordinates are reading positions from the illustrated map (4x), scaled to the sheet."""
S=lambda x,y:(66+(x-150)*.595,85+(y-30)*.76)
COASTS=[[(970,36),(1030,85),(1100,88),(1170,105),(1240,125),(1262,200),(1272,270),(1300,345),(1390,385),(1410,460),(1440,520),(1470,610),(1475,700),(1468,790),(1482,890),(1440,925),(1370,885),(1310,800),(1270,720),(1225,640),(1195,580),(1130,565),(1085,610),(1010,640),(930,610),(880,560),(780,570),(700,568),(590,575),(470,600),(380,605),(345,650),(320,705),(270,742),(190,735),(158,690),(165,600),(200,530),(245,470),(272,420),(285,370),(250,300),(215,225),(172,175),(260,170),(360,185),(480,178),(560,185),(680,205),(780,165),(860,105),(920,50)],
 [(1150,760),(1185,750),(1225,765),(1215,792),(1180,785)],[(1142,848),(1165,832),(1188,845),(1180,864),(1152,866)]]
LAND={'butcher':(335,295,100,100,'mt'),'gfaydark':(800,208,164,86,'tree'),'lfaydark':(860,375,146,52,'tree'),'steamfont':(1235,485,122,92,'mt'),'cauldron':(272,568,76,116,'hill')}
CITIES={'Kaladim':(365,226,104,50,[('kaladima','South',0,.5),('kaladimb','North',.5,1)]),'Felwithe':(1165,215,108,50,[('felwithea','North',0,.5),('felwitheb','South',.5,1)]),
 "Ak'Anon":(1362,690,86,30,[('akanon','',0,1)]),'Kelethin':(905,262,88,28,[(None,'',0,1)])}
SITES=[('Crushbone','d',900,122,'crushbone'),('Mistmoore','d',640,425,'mistmoore'),('Unrest','d',225,698,'unrest'),('Kedge Keep','d',283,553,'kedge')]
RIVERS=[]
NAMES=[]   # only places that are zones in the game get a label
TITLE='Faydwer'; STACK=set(); SEED=31; LABOFF={'butcher':-18,'gfaydark':20,'steamfont':-42,'cauldron':83}; LABX={'gfaydark':61,'butcher':24,'cauldron':34}
WATERS=[(800,500,54,25,3),(1235,413,48,30,4),(283,575,47,40,6)]; CRATERS=[]; ALIAS={}
GATES={'Kaladim':'s','Felwithe':'w',"Ak'Anon":'n'}; _k=S(283,581); LABPOS={'kedge':(_k[0]-37,_k[1])}
NOTES=[('Ocean of Tears',18,160,(0,0,255),'oot')]
_d=S(252,315)
BOATS=[((_d[0],_d[1]-3),(16,196),[('To Freeport',18,176)]),((_d[0],_d[1]+4),(16,352),[('To Timorous',18,372)])]
def WILD(x,y):
    X,Y=(x-66)/.595+150,(y-85)/.76+30
    return 'mt' if X>1180 and Y>380 or (400<X<600 and 250<Y<430) else 'hill' if 600<X<1000 and 300<Y<600 or X<400 else 'grass'
EXTRA=[]
FLY=None
