"""Kunark. Coast positions read from the in-game atlas (K converts them); everything else is in sheet units."""
K=lambda x,y:(38+(x-380)*1.7,130+(y-320)*1.85)
S=lambda x,y:(x,y)
COASTS=[[K(*p) for p in [(395,440),(430,428),(455,408),(480,390),(500,372),(525,360),(555,350),(585,335),(620,322),(650,328),(690,322),(720,335),(755,335),(785,328),(820,338),(840,355),(850,380),(862,420),(863,470),(860,520),(845,570),(835,610),(838,645),(825,672),(800,675),(770,665),(735,660),(700,648),(665,632),(645,612),(625,600),(600,585),(560,582),(520,590),(490,597),(460,585),(425,575),(400,555),(385,520),(382,480),(385,455)]],
 [(610,70),(650,62),(700,60),(690,78),(668,92),(640,96),(615,88)],[(588,38),(612,44),(625,40),(628,56),(606,60),(598,50)],[(560,72),(578,68),(584,80),(566,86)],[(470,785),(492,772),(520,774),(536,787),(515,802),(485,800)]]
LAND={'skyfire':(200,335,68,56,'lava'),'burningwood':(114,463,74,78,'tree'),'overthere':(335,262,84,66,'dune'),'warslikswood':(482,240,68,86,'tree'),'frontiermtns':(267,428,80,78,'mt'),
 'lakeofillomen':(446,415,102,118,'grass'),'dreadlands':(286,583,182,66,'hill'),'fieldofbone':(641,250,96,100,'dune'),'swampofnohope':(625,465,80,105,'swamp'),'emeraldjungle':(786,333,72,90,'jungle'),'trakanon':(778,574,70,130,'jungle'),'firiona':(572,648,122,100,'grass')}
CITIES={'Cabilis':(566,355,92,30,[('cabeast','',0,1)])}
SITES=[("Veeshan's Peak",'d',155,314,'veeshan'),('Howling Stones','d',292,270,'charasis'),('Chardok','d',112,404,'chardok'),('Droga','d',212,386,'droga'),('Nurga','d',212,470,'nurga'),("Karnor's Castle",'d',322,586,'karnor'),('Dalnir','d',446,196,'dalnir'),
 ("Kurn's Tower",'d',628,192,'kurn'),('Kaesora','d',662,290,'kaesora'),('City of Mist','d',738,362,'citymist'),('Sebilis','d',757,655,'sebilis'),('Veksar','d',404,372,'veksar')]
RIVERS=[[(499,432)]+[K(*p) for p in [(672,525),(688,548),(672,570),(652,582),(646,616)]]]
NAMES=[]   # only places that are zones in the game get a label
TITLE='Kunark'; STACK=set(); SEED=41; ALIAS={}; CRATERS=[]
LABOFF={'skyfire':-22,'overthere':37,'warslikswood':-12,'fieldofbone':10,'emeraldjungle':20,'lakeofillomen':0,'frontiermtns':0,'burningwood':-8,'trakanon':20,'dreadlands':4,'firiona':-10}
LABX={'frontiermtns':18,'dreadlands':-70,'trakanon':13,'firiona':20,'skyfire':-12}
WATERS=[(446,405,74,56,6),(722,575,15,58,4),(770,262,14,20,3)]
GATES={('Cabilis','warslikswood'):(.2,0),('Cabilis','fieldofbone'):(.75,0),('Cabilis','lakeofillomen'):(0,.5),('Cabilis','swampofnohope'):(.75,1)}; LABPOS={'veksar':(417,372)}
NOTES=[('Timorous Deep',712,92,(0,0,255),'timorous'),("Veeshan's Peak also",24,128,(130,0,130),None),('exits to East Freeport',24,143,(130,0,130),None)]
BOATS=[((702,60),(882,44),[('To Butcherblock',765,32)]),((586,42),(420,24),[('To Oasis',420,44)]),((642,98),(640,158),[])]
def WILD(x,y): return 'mt' if x<300 or x>700 else 'hill'
EXTRA=[]
