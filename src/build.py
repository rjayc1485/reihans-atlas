"""Zone connection chart layouts. pack.py runs the part between g= and PREV=."""
g=lambda x0,y0,dx,dy:lambda c,r:(x0+dx*c,y0+dy*r)
a=g(50,58,99.5,50)
ANT={k:a(*v) for k,v in {'halas':(0,1),'everfrost':(1,1),'permafrost':(2,1),'blackburrow':(1,2),'qeytoqrg':(1,3),'qrg':(0,3),'qeynos2':(1,4.2),'qeynos':(1,5.4),'qcat':(0,4.8),'qey2hh1':(2,3),'northkarana':(3,3),'eastkarana':(4,3),
'southkarana':(3,4.3),'paw':(2,4.3),'lakerathe':(3,5.7),'arena':(2,5.7),'rathemtn':(3,7.3),'feerrott':(3,9),'oggok':(2,9),'cazicthule':(3,10),'fearplane':(4,9.62),'beholder':(4,2),'runnyeye':(4,1),'misty':(5,1.25),'highpass':(5,3),'highkeep':(4,4.1),
'kithicor':(5,4.2),'rivervale':(5.95,2.05),'commons':(5,6),'befallen':(4,6),'ecommons':(7,6),'lakenerius':(6,4),'nektropos':(6,5),'nektrunder':(6.1,3.12),'nektulos':(7,3),'neriaka':(8,3),'neriakb':(8,2.05),'neriakc':(8,1.1),
'lavastorm':(7,2),'najena':(6,1.03),'soldungb':(6,0),'soldunga':(6.93,0),'soltemple':(7.77,0),'freportw':(8,6),'freportn':(8,5),'freporte':(8,7),'airplane':(8,8.1),'nro':(7,7),'newsebexp':(6,7),'oasis':(7,8),'hateplane':(6,8),'sro':(7,9),
'innothule':(5,9),'grobb':(5,8),'guktop':(5,10),'gukbottom':(6,10)}.items()}
CH=[('Antonica',ANT,80,29,{'qeynos':"EAST FREEPORT|ERUD'S CROSSING",'freporte':'QEYNOS|OCEAN OF TEARS','oasis':'TIMOROUS DEEP','neriakc':'FROM THE HOLE'}),
('Faydwer',fay,126,44,{'oot':'TO FREEPORT','butcher':'TWO TRANSLOCATORS:|NORTH NPC: OCEAN OF TEARS|SOUTH NPC: TIMOROUS DEEP'}),('Odus',od,132,46,{'erudsxing':'TO SOUTH QEYNOS','hole':'ONE-WAY TO NERIAK THIRD GATE'}),
('Kunark',ku,90,36,{'timorous':'ELVES: BUTCHERBLOCK|OGRES: OASIS','fieldofbone':'TIMOROUS: ELVES OR OGRES','veeshan':'EXIT TO EAST FREEPORT'})]
PREV=[]
