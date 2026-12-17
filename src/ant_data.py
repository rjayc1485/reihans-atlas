"""Antonica. u,v are fractions of the continent's extent."""
X0,Y0,SX,SY=26,52,822,796
S=lambda u,v:(X0+u*SX,Y0+v*SY)
# coast positions read from the illustrated continent map (4x), converted to fractions
_A=lambda P:[(.06+(x-75)*.000743,.015+(y-30)*.000588) for x,y in P]
COASTP=_A([(80,195),(130,145),(230,110),(400,102),(500,95),(640,85),(700,60),(770,36),(860,40),(910,78),(938,125),(946,180),(975,222),(1050,232),(1130,232),(1200,240),(1260,280),(1300,325),(1316,372),(1302,430),(1292,500),(1298,600),(1300,700),(1285,785),(1215,870),(1185,960),(1175,1050),(1162,1150),(1188,1230),(1200,1310),(1168,1370),(1175,1450),(1195,1540),(1192,1625),(1110,1676),(1025,1668),(998,1610),(960,1545),(860,1500),(790,1482),(740,1540),(640,1550),(550,1512),(430,1472),(330,1500),(240,1520),(170,1502),(112,1460),(125,1385),(118,1320),(170,1230),(230,1170),(285,1120),(270,1040),(232,950),(215,900),(180,840),(142,770),(168,700),(215,640),(245,560),(256,470),(248,415),(170,370),(120,300),(76,245)])
LAND={ # zone: u,v,half-width,half-height (sheet units), terrain
'everfrost':(.235,.165,108,60,'mt'),'qeytoqrg':(.262,.385,58,40,'hill'),'qey2hh1':(.275,.47,42,38,'grass'),'northkarana':(.378,.46,40,42,'grass'),'eastkarana':(.478,.45,40,46,'grass'),'southkarana':(.35,.57,112,38,'grass'),
'lakerathe':(.315,.67,92,40,'lake'),'rathemtn':(.475,.665,50,52,'mt'),'feerrott':(.43,.835,108,50,'jungle'),'innothule':(.71,.83,104,36,'swamp'),'sro':(.75,.74,96,34,'dune'),'oasis':(.77,.65,92,36,'dune'),'nro':(.80,.56,88,36,'dune'),
'commons':(.655,.485,54,30,'grass'),'ecommons':(.79,.475,54,38,'grass'),'kithicor':(.69,.395,54,38,'tree'),'beholder':(.415,.325,46,34,'mt'),'misty':(.512,.285,44,32,'tree'),'lakenerius':(.672,.262,46,40,'lake'),'nektulos':(.805,.335,56,48,'tree'),'lavastorm':(.80,.207,98,55,'lava')}
CITIES={ # name: u,v,width,height, districts [(zone,label,x0,x1)] as fractions of the width
'Halas':(.235,.082,66,30,[('halas','',0,1)]),'Surefall Glade':(.222,.322,62,34,[('qrg','',0,1)]),'Qeynos':(.162,.46,72,70,[('qeynos2','North',0,1),('qeynos','South',0,1)]),
'Rivervale':(.598,.328,78,28,[('rivervale','',0,1)]),'Highpass':(.574,.418,72,46,[('highpass','Hold',0,.5),('highkeep','Keep',.5,1)]),'Neriak':(.908,.308,96,50,[('neriaka','Foreign',0,.36),('neriakb','Comm.',.36,.68),('neriakc','Third',.68,1)]),
'Freeport':(.905,.44,96,50,[('freportw','West',0,.34),('freportn','North',.34,.67),('freporte','East',.67,1)]),'Oggok':(.515,.757,64,28,[('oggok','',0,1)]),'New Sebilis':(.858,.566,66,36,[('newsebexp','',0,1)]),'Grobb':(.83,.925,64,30,[('grobb','',0,1)])}
SITES=[('Permafrost','d',.366,.15,'permafrost'),('Blackburrow','d',.278,.285,'blackburrow'),('Aqueducts','d',.205,.555,'qcat'),('Splitpaw','d',.318,.598,'paw'),('The Arena','l',.265,.645,'arena'),('Cazic-Thule','d',.50,.872,'cazicthule'),('Plane of Fear','p',.345,.80,'fearplane'),
('Guk','d',.815,.80,'guktop'),('Plane of Hate','p',.70,.675,'hateplane'),('Plane of Sky','p',1.005,0.4925,'airplane'),('Befallen','d',.645,.545,'befallen'),('Runnyeye','d',.465,.25,'runnyeye'),
('Nektropos','d',.63,.222,'nektropos'),('Sol B','d',.785,.188,'soldungb'),('Sol A','d',.835,.188,'soldunga'),('Temple of Ro','l',.79,.146,'soltemple'),('Najena','d',.905,.228,'najena')]
RIVERS=[[(.335,.215),(.335,.30),(.345,.385),(.44,.40),(.438,.46),(.445,.515),(.53,.535)],[(.445,.515),(.34,.518),(.22,.525),(.168,.532)],[(.61,.445),(.585,.49),(.53,.535),(.555,.60),(.55,.68),(.575,.77),(.565,.885)],[(.214,.662),(.245,.70),(.30,.71)]]
NAMES=[]   # only places that are zones in the game get a label
COASTS=[COASTP]+[_A(p) for p in ([(975,95),(1010,85),(1060,110),(1065,138),(1030,145),(990,122)],[(980,172),(1005,170),(1012,192),(992,202),(978,190)],[(1115,180),(1150,140),(1205,132),(1215,150),(1170,172),(1130,192)],[(135,1582),(190,1572),(240,1600),(225,1622),(165,1620)],[(735,1600),(770,1580),(810,1590),(835,1620),(810,1662),(765,1650)])]
TITLE='Antonica'; STACK={'Qeynos'}; SEED=17
LABOFF={'lakenerius':14,'southkarana':5,'everfrost':8,'lakerathe':15,'lavastorm':-30,'nro':2}
WATERS=[(.545,.165,26,20,3),(.665,.292,28,13,5),(.335,.695,46,15,8)]
BOATS=[((S(.117,.455)),(16,S(0,.50)[1]),[('To Freeport /',16,S(0,.50)[1]+14),("Erud's Crossing",16,S(0,.50)[1]+27)]),(S(.965,.425),(882,S(0,.40)[1]),[('Qeynos /',826,398),('Ocean',826,410),('of Tears',826,422)]),(S(.86,.655),(882,S(0,.675)[1]),[('To Timorous',800,S(0,.70)[1])])]
def WILD(x,y):
    u,v=(x-X0)/SX,(y-Y0)/SY
    return 'mt' if v<.40 or (.36<u<.62 and v<.75) or (u<.45 and .60<v<.67) else 'hill' if u<.5 else 'dune'
CRATERS=[]; ALIAS={'gukbottom':'guktop','nektrunder':'nektropos'}
GATES={'New Sebilis':'w',('Freeport','nro'):(.12,1)}; LABPOS={'blackburrow':(S(.278,0)[0]-46,S(0,.285)[1]-15),'arena':(S(.265,0)[0]-46,S(0,.645)[1]-15),'airplane':(788,S(0,.508)[1]+12),'soldungb':(S(.785,0)[0]-52,S(0,.188)[1])}; NOTES=[]
LABX={'nro':-38}; EXTRA=[('nro','newsebexp')]
FLY=None
