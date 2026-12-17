"""Zone connections read from the stock maps/*_1.txt labels; positions laid out by hand."""
import os
from paths import EQL_MAPS,BUILD
import glob,os,re
# key: (label, kind)   kinds: city outdoor dungeon plane
Z={
'halas':("Halas",'c'),'everfrost':("Everfrost Peaks",'o'),'permafrost':("Permafrost Keep",'d'),'blackburrow':("Blackburrow",'d'),
'qeytoqrg':("Qeynos Hills",'o'),'qrg':("Surefall Glade",'c'),'qeynos2':("North Qeynos",'c'),'qeynos':("South Qeynos",'c'),'qcat':("Qeynos Aqueducts",'d'),
'qey2hh1':("West Karana",'o'),'northkarana':("North Karana",'o'),'eastkarana':("East Karana",'o'),'southkarana':("South Karana",'o'),'paw':("Splitpaw",'d'),
'lakerathe':("Lake Rathetear",'o'),'arena':("The Arena",'o'),'rathemtn':("Rathe Mountains",'o'),'feerrott':("The Feerrott",'o'),'oggok':("Oggok",'c'),
'cazicthule':("Temple of Cazic-Thule",'d'),'fearplane':("Plane of Fear",'p'),'innothule':("Innothule Swamp",'o'),'grobb':("Grobb",'c'),
'guktop':("Upper Guk",'d'),'gukbottom':("Lower Guk",'d'),'sro':("South Ro",'o'),'oasis':("Oasis of Marr",'o'),'nro':("North Ro",'o'),
'hateplane':("Plane of Hate",'p'),'newsebexp':("New Sebilis Expedition",'c'),'freporte':("East Freeport",'c'),'freportw':("West Freeport",'c'),'freportn':("North Freeport",'c'),
'airplane':("Plane of Sky",'p'),'ecommons':("East Commonlands",'o'),'commons':("West Commonlands",'o'),'befallen':("Befallen",'d'),'kithicor':("Kithicor Forest",'o'),
'rivervale':("Rivervale",'c'),'misty':("Misty Thicket",'o'),'runnyeye':("Runnyeye",'d'),'beholder':("Gorge of King Xorbb",'o'),'highpass':("Highpass Hold",'c'),'highkeep':("High Keep",'c'),
'nektulos':("Nektulos Forest",'o'),'neriaka':("Neriak Foreign Qtr",'c'),'neriakb':("Neriak Commons",'c'),'neriakc':("Neriak Third Gate",'c'),
'lakenerius':("Lake Nerius",'o'),'nektropos':("Castle Nektropos",'d'),'nektrunder':("Nektropos (lower)",'d'),'lavastorm':("Lavastorm Mountains",'o'),'najena':("Najena",'d'),
'soldunga':("Solusek's Eye (Sol A)",'d'),'soldungb':("Nagafen's Lair (Sol B)",'d'),'soltemple':("Temple of Solusek Ro",'c'),
'gfaydark':("Greater Faydark",'o'),'butcher':("Butcherblock Mountains",'o'),'crushbone':("Crushbone",'d'),'lfaydark':("Lesser Faydark",'o'),'felwithea':("North Felwithe",'c'),'felwitheb':("South Felwithe",'c'),
'kaladima':("South Kaladim",'c'),'kaladimb':("North Kaladim",'c'),'cauldron':("Dagnor's Cauldron",'o'),'kedge':("Kedge Keep",'d'),'unrest':("Estate of Unrest",'d'),'mistmoore':("Castle Mistmoore",'d'),
'steamfont':("Steamfont Mountains",'o'),'akanon':("Ak'Anon",'c'),'oot':("Ocean of Tears",'o'),
'erudsxing':("Erud's Crossing",'o'),'erudnext':("Erudin",'c'),'erudnint':("Erudin Palace",'c'),'tox':("Toxxulia Forest",'o'),'kerraridge':("Kerra Ridge",'o'),'paineel':("Paineel",'c'),
'hole':("The Hole (Old Paineel)",'d'),'warrens':("The Warrens",'d'),'stonebrunt':("Stonebrunt Mountains",'o'),
'timorous':("Timorous Deep",'o'),'overthere':("The Overthere",'o'),'charasis':("Howling Stones",'d'),'warslikswood':("Warsliks Woods",'o'),'dalnir':("Crypt of Dalnir",'d'),'cabeast':("Cabilis",'c'),
'fieldofbone':("Field of Bone",'o'),'kurn':("Kurn's Tower",'d'),'kaesora':("Kaesora",'d'),'emeraldjungle':("Emerald Jungle",'o'),'citymist':("City of Mist",'d'),'trakanon':("Trakanon's Teeth",'o'),
'sebilis':("Ruins of Sebilis",'d'),'swampofnohope':("Swamp of No Hope",'o'),'lakeofillomen':("Lake of Ill Omen",'o'),'veksar':("Veksar",'d'),'frontiermtns':("Frontier Mountains",'o'),
'nurga':("Mines of Nurga",'d'),'droga':("Temple of Droga",'d'),'burningwood':("Burning Woods",'o'),'chardok':("Chardok",'d'),'skyfire':("Skyfire Mountains",'o'),'veeshan':("Veeshan's Peak",'d'),
'dreadlands':("The Dreadlands",'o'),'karnor':("Karnor's Castle",'d'),'firiona':("Tomar's Terrorfields",'o'),
}
# spellings used by the labels -> zone key
A={"plane of sky":'airplane',"steamfont mountains":'steamfont',"lake rathetear":'lakerathe',"west commonlands":'commons',"eastern plains of karana":'eastkarana',"east karana":'eastkarana',
"liberated citadel of runnyeye":'runnyeye',"everfrost peaks":'everfrost',"qeynos hills":'qeytoqrg',"frontier mountains":'frontiermtns',"dreadlands":'dreadlands',"skyfire mountains":'skyfire',
"greater faydark":'gfaydark',"dagnor's cauldron":'cauldron',"south kaladim":'kaladima',"north kaladim":'kaladimb',"ocean of tears":'oot',"timorous deep":'timorous',"lake of ill omen":'lakeofillomen',
"warsliks woods":'warslikswood',"swamp of no hope":'swampofnohope',"field of bone":'fieldofbone',"butcherblock mountains":'butcher',"butcherblock":'butcher',"estate of unrest":'unrest',"burning woods":'burningwood',
"emerald jungle":'emeraldjungle',"east commonlands":'ecommons',"kithicor forest":'kithicor',"tomar's terrorfields":'firiona',"karnor's castle":'karnor',"mines of nurga":'nurga',"northern plains of karana":'northkarana',
"western plains of karana":'qey2hh1',"southern plains of karana":'southkarana',"gorge of king xorbb":'beholder',"highpass hold":'highpass',"west freeport":'freportw',"north freeport":'freportn',"east freeport":'freporte',
"nektulos forest":'nektulos',"northern desert of ro":'nro',"southern desert of ro":'sro',"city of mist":'citymist',"trakanon's teeth":'trakanon',"toxxulia forest":'tox',"toxullia forest":'tox',"erudin palace":'erudnint',
"permafrost keep":'permafrost',"feerott":'feerrott',"temple of cazic-thule":'cazicthule',"innothule swamp":'innothule',"southern felwithe":'felwitheb',"northern felwithe":'felwithea',"cabilis":'cabeast',"kurn's tower":'kurn',
"qeynos":'qeynos',"overthere":'overthere',"temple of droga":'droga',"clan crushbone":'crushbone',"lesser faydark":'lfaydark',"city of guk":'guktop',"ruins of old guk":'gukbottom',"neriak - third gate":'neriakc',"neriak - commons":'neriakb',
"neriak commons":'neriakb',"neriak - foreign quarter":'neriaka',"castle nektropos":'nektropos',"solusek's eye":'soldunga',"nagafen's lair":'soldungb',"temple of solusek ro":'soltemple',"castle of mistmoore":'mistmoore',
"lavastorm mountains":'lavastorm',"new sebilis expedition":'newsebexp',"oasis of marr":'oasis',"plane of hate":'hateplane',"plane of fear":'fearplane',"howling stones":'charasis',"ruins of old paineel":'hole',"rathe mountains":'rathemtn',
"south qeynos":'qeynos',"north qeynos":'qeynos2',"qeynos aqueduct system":'qcat',"qeynos aquaduct system":'qcat',"erud's crossing":'erudsxing',"freeport":'freporte',"misty thicket":'misty',"ruins of sebilis":'sebilis',
"veeshan's peak":'veeshan',"lair of the splitpaw":'paw',"stonebrunt mountains":'stonebrunt',"crypt of dalnir":'dalnir'}
for k,(l,_) in Z.items(): A.setdefault(l.lower(),k); A.setdefault(re.sub('^the ','',l.lower()),k)
IGN=re.compile(r'zone.?in|in_zone|_guild$|entrance|_tower$|yard|^portal_[abc]$|island|quest_room|^from_|erudin_docks',re.I)
def edges(d):
    E={}; un=[]
    for f in sorted(glob.glob(d+'/*_1.txt')):
        z=os.path.basename(f)[:-6]
        if z not in Z: un.append((z,'ZONE')); continue
        for l in open(f,errors='replace'):
            if not l.startswith('P'): continue
            t=l.split(',')[-1].strip()
            if IGN.search(t): continue
            sp=bool(re.search(r'portal|click|translocator|boat|ferry|Qeynos$',t)) and z not in('qeynos2','qcat','qrg','qeytoqrg') or z=='timorous' or '/' in t
            s=re.sub(r'\(.*?\)','',re.sub('^(portal_)?to_','',t)).replace('_One-Way','').replace('_',' ').strip()
            for p in re.split(r'/| or ',s):
                p=re.sub('^the ','',p.strip().lower())
                k=A.get(p)
                if not k: un.append((z,t)); continue
                if k==z: continue
                E.setdefault((z,k),set()).add(sp)
    R={}
    for (a,b),s in E.items():
        R.setdefault(tuple(sorted((a,b))),set()).update(s)
    return {k:('s' if v=={True} else 'w') for k,v in R.items()},E,un
if __name__=='__main__':
    R,E,un=edges(EQL_MAPS)
    print(len(R),'links; unparsed:',un); print('no links:',[z for z in Z if not any(z in e for e in R)])
    print('special:',[e for e,k in R.items() if k=='s'])
    print('one-sided:',[e for e in R if not((e in E) and (e[::-1] in E))])
