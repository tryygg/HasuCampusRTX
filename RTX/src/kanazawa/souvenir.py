"""Owaricho crafts, the Forus shop floor and the mystery cafe in Morinosato."""
from streetside import *
from workshops import stitch,LINENS


def folding_fan(b,p,r,j):
    # Fan ribs and pleated paper, decorated with small camellias.
    with b.at(p,rx(pi/2)):
        a=np.linspace(-1.021,1.021,39)
        wave=np.arange(len(a))%2
        x=np.sin(a);z=-np.cos(a)
        ray=np.stack([x,wave*.047,z],1)
        base=choose(["d5a24f","deb669","f6ddb1","e2b860"])
        color=choose(["366559","3d475d","883c31","e8cb82","d7d2bd","53638e"])
        b.grid([ray*.415*r,ray*.984*r],base,WASHI)
        b.grid([ray*.477*r+[0,.001,0],ray*.904*r+[0,.001,0]],color,SILK)
        for i in range(0,len(a),2):
            b.rod([0,0,0],ray[i]*r*(1 if i in [0,len(a)-1] else .489),r*.008,DARK,WOOD,m=5)
        for i in range(5):
            idx=(i*7+j*3)%31+3
            b.rod(ray[idx]*r*.633+[0,.01,0],ray[idx]*r*.633+[0,.011,0],r*.062,IVORY,SILK,m=8,cap=True)
        b.rod([0,0,0],[0,.012,0],.009,GILT,BRASS,m=10,cap=True)


def painted_gourd(b,p,r):
    """Lacquered papier-mache folk daruma with a hand-placed pine and floral pattern."""
    with b.at(p):
        h=[(0,.527),(.055,.634),(.123,.721),(.255,.849),(.429,.929),(.62,.966),(.813,.968),
           (.995,.919),(1.172,.831),(1.46,.713),(1.606,.668),(1.752,.584),(1.884,.478),
           (1.967,.317),(2.014,.171),(2.032,.04),(2.031,0)]
        b.lathe(O,[(r*y,r*w) for y,w in h],"e0a326",WASHI,88 if r>.3 else 38)
        with b.at([0,1.536*r,.62*r],rx(-.311)):
            b.ellipsoid(O,[r*.518,r*.397,.098*r],"fff2dc",WASHI,36,22)
            # Eyebrows, satin pupils and a tapered ink moustache.
            for s in TWO:
                with b.at([s*.194*r,.05*r,.087*r],rz(-.171*s)):
                    b.ellipsoid(O,[r*.063,r*.083,r*.024],"22252c",URUSHI,16,8)
                    b.ellipsoid([r*.023,r*.037,r*.018],[r*.015,r*.014,r*.008],IVORY,PAPER,12,6)
                    b.tube([[i*.098*r,(.135+.041*cos(i*1.33))*r,0]for i in np.linspace(-1,1,15)],
                           .023*r,"2d2424",URUSHI,m=6)
                tt=np.linspace(0,1,24)
                b.tube([[s*t*r*.338,(-.178+.034*sin(t*6.41)+.052*t*t)*r,(.113-.035*t*t)*r] for t in tt],
                       [r*(.01+.052*(1-t**3)+.031*sin(t*3.26)) for t in tt],"302623",WASHI,m=10,cap=True)
        for j in range(6 if r>.3 else 3):
            n=14 if j<3 else 11
            for a in np.arange(n)*tau/n+j*.401:
                y=.342+.265*j+U(-.055,.055)
                if abs((a+pi)%tau-pi)<(.65 if j>=3 else .408):continue
                w=np.interp(y,*np.array(h).T)
                with b.at(O,a):
                    with b.at([0,y*r,w*r],rx(.476 if j==0 else -.47 if j>2 else -.071)):
                        with b.at(O,rx(pi/2)):
                            hue=choose(["a32b3a","f7d666","a82e4a","e1645f","f2e2ad","4d7968"])
                            if r>.3:medallion(b,[0,0,0],r*U(.092,.161),hue,5)
                            else:b.rod(O,Y*.002,r*.104,hue,SILK,m=7,cap=True)
        with b.at([0,.674*r,.963*r]):
            b.tube([[0,-.442*r,-.125*r],[-.087*r,-.172*r,0],[.018*r,.175*r,0],[.02*r,.312*r,-.04*r]],.036*r,"785136",WOOD,m=8)
            for x,y in [(-.271,-.046),(.241,.05),(0,.235)]:
                for i in range(6):
                    b.ellipsoid([(x+.084*cos(i))*r,(y+.06*sin(i))*r,.017*r],
                                [.122*r,.078*r,.043*r],["315837","30745a","37664b"][i%3],URUSHI,m=10,n=6)


def giftpile(b,x,z,w,d):
    table(b,[x,0,z],w,d,h=.811,c="b48a59")
    with b.at([x,.811,z]):
        for t in TWO:
            for s in TWO:
                with b.at([t*w*.252,0,s*d*.247]):
                    tray(b,O,w*.486,d*.478,"ba8c57",WOOD)
                    for i in range(4):
                        for j in range(5):
                            tint=choose(LINENS)
                            x=(i-1.5)*w*.109;z=(j-2)*d*.084
                            b.box([x,.066,z],[w*.096,.081,d*.071],tint,WASHI,bevel=.017)
                            b.box([x,.109,z],[w*.066,.006,d*.022],IVORY,WASHI)
                            medallion(b,[x,.113,z],.027,choose(LINENS))
        for x in [-.815,.762]:
            b.box([x,.101,d*.487],[.222,.131,.011],"f4e6c9",WASHI,rx(-.319))
        painted_gourd(b,[0,.176,-.056],.195)


def yaoyorozu():
    w=9.68;d=13.04;h=2.874;y=3.052
    b=location("yaoyorozu","八百萬本舗",[.629,4.803,.146,-.135,0],shadow=22,fov=54)
    b.metadata.update(layered=True,sounds={"wild":.023,"shop":[[0,1.51,2.066]]})
    shelter(b,0,0,w,d,y+h)
    dx=-3.733;start=1.936;end=start-17*.282
    cut=rect(dx-.798,end,dx+.798,start+.009)
    walk=rect(-w/2+.268,-d/2+.236,w/2-.268,d/2-.252)
    b.walk(walk.difference(cut.buffer(.116)).union(rect(dx-.486,start-.147,dx+.486,start+.473)))
    paneled(b,0,0,w,d,c="77503a")
    for side in TWO:
        for i in range(2):
            with b.at([side*w/2,y*i,0],-side*pi/2):
                alcove(b,O,d,h,DARK,"284155" if not i else "d3b576",True)
                if i:
                    for z in np.arange(-5.069,5.11,1.017):screen(b,[z,1.21,.116],1.017,2.31,DARK,"f6ebdb",.262,.228)
    with b.at([0,0,-d*.5]):
        alcove(b,O,w,h,DARK,"334959")
        for i in range(4):
            screen(b,[i*1.011-1.513,1.136,.166],1.011,2.196,DARK,"e7dfcb",.241,.448)
    for t in TWO:
        with b.at([0,y,t*d*.5],pi if t==1 else 0):
            alcove(b,O,w,h,DARK,"eedab2")
            for i in range(7):
                screen(b,[(i-3)*1.198,1.253,.136],1.198,2.405,DARK,"fff3d5",.244,.282)
    # Stairwell is open through the second storey. No painted or teleporting stair.
    for x,z,sx,sz in [((dx+.798+w/2)*.5,0,w*.5-dx-.798,d),((dx-.798-w/2)*.5,0,w*.5+dx-.798,d),
                      (dx,(end-d/2)/2,1.602,end+d*.5),(dx,(start+d/2)/2,1.602,d*.5-start)]:
        b.box([x,h+.078,z],[sx,.166,sz],"724533",WOOD)
        if sx<3:paneled(b,x,z,sx,sz,y,c="9a663c")
        else:tatami(b,x,z,sx,sz,y,c="eddaaa",trim="383038")
    b.box([0,y+h+.114,0],[w,.223,d],"76452d",WOOD)
    for z in np.linspace(-6.324,6.33,10):
        b.box([.929,h-.02,z],[7.682,.121,.115],DARK,WOOD)
        b.box([0,y+h-.01,z],[w,.141,.23],DARK,WOOD)
    gable(b,[0,y+h+.207,0],w+.572,d+.646,1.924,wood=DARK)
    shopfront(b,w,d,h,"八百萬本舗",wood="402d2a",fabric=None,opening=1.714,glass=2,lantern=False,sign=False)
    with b.at([0,0,d*.5+.252]):
        for i in range(13):
            x=(i-6)*.731
            b.box([x,2.448,.124],[.713,.399,.031],C("647698")*U(.839,1.059),CLOTH,rx(.04))
        b.box([0,4.553,0],[w+.186,3.022,.144],"e8e4d7",PAVING)
        for z in [3.19,3.672,5.266,5.93]:b.box([0,z,.121],[w+.31,.134,.201],SUMI,WOOD)
        for x in np.arange(-w*.471,w*.491,1.48):b.box([x,4.467,.118],[.113,2.411,.213],SUMI,WOOD)
        b.box([0,4.552,.262],[7.328,1.923,.15],"302521",WOOD)
        b.box([0,4.551,.346],[7.168,1.784,.034],"3c5454",SLATE)
        b.label([0,4.557,.375],5.817,1.177,"八百萬本舗","edcf8d",ts="brush")
    lane(b,w,d,h,length=36,depth=9.832,city=True)
    steps(b,[dx,0,start],0,1.48,17,y/17,.282,c="935c39",k=WOOD,rails=True,base=True)
    b.box([dx+.817,1.424,(start+end)*.5],[.092,2.859,start-end],"314855",60)
    rail(b,[dx+.827,y,end],[dx+.827,y,start],c=DARK,top=OAK)
    rail(b,[dx-.758,y,start],[dx+.827,y,start],c=DARK,top=OAK)
    giftpile(b,.225,.206,2.343,3.214)
    giftwall(b,[4.284,0,3.727],-pi/2,4.017,6,'fabric',OAK)
    giftwall(b,[-4.27,0,4.346],pi/2,3.058,6,'craft',OAK)
    giftwall(b,[.391,0,-5.916],0,3.792,4,'craft',WALNUT)
    with b.at([3.974,0,-1.67],-pi*.5):
        b.barrier(0,-.36,5.469,.914)
        b.box([0,.274,-.347],[5.147,.55,.714],"c6a06c",WOOD)
        for i in range(5):
            lev=.563+.396*i
            b.box([0,lev-.019,-.32],[5.219,.044,.643],"d2a577",WOOD)
            for j in range(15):
                x=(j-7)*.333
                if i==3 and j%3==1:
                    painted_gourd(b,[x,lev,-.21],.13)
                else:
                    tint=choose(["5f8e99","e5d8be","e5bc71","d4917e","968063","546e8b"])
                    if i%2==0:
                        with b.at([x,lev+.132,-.309],rx(1.268)):
                            plate(b,O,.138,.031,IVORY,k=PORCELAIN,m=23)
                            medallion(b,[0,.029,0],.078,tint)
                    else:earthenware(b,[x,lev,-.229],.085,.14,tint,j%4,17)
                b.box([x,lev+.023,-.032],[.101,.056,.009],IVORY,WASHI,rx(-.271))
        b.label([0,2.494,-.334],1.774,.201,"加賀のうつわ",IVORY,ts="serif")
    b.rod([-.98,h,-2.749],[-.98,2.321,-2.749],.012,"c7b889")
    b.rod([-1.855,2.321,-2.748],[1.732,2.321,-2.748],.022,DARK,WOOD)
    for x in [-1.103,1.244]:
        b.tube([[x-.134,1.929,-2.749],[x-.098,2.333,-2.749],[x+.119,2.333,-2.749],[x+.145,1.929,-2.749]],.019,"ceb987",CLOTH,m=8)
        b.box([x,1.823,-2.743],[.47,.522,.13],"f7e5c8",CLOTH,bevel=.034)
        for i in range(6):
            with b.at([x+.173*cos(i),1.827+.172*sin(i),-2.677],rx(pi/2)):
                medallion(b,O,.057,SUMI,5)
        b.barrier(x,-2.744,.582,.371)
    b.metadata["lowBlocks"]=[[ *c, 2.27 ] for c in b.metadata["collision"]]
    b.metadata["collision"]=[]
    # The upstairs display sits on a mat in front of a gold fan screen.
    upper=walk.difference(cut.buffer(.231)).union(rect(dx-.579,end-.532,dx+.579,end+.168))
    upper=upper.difference(rect(-2.187,-4.982,3.267,-3.881)).difference(Point(.472,-2.661).buffer(1.347))
    b.walk(upper,y)
    for i in range(6):
        x=.47+(i-2.5)*.831
        with b.at([x,y,-4.481],.395*(-1)**i):
            b.box([0,.981,0],[.917,1.955,.055],DARK,WOOD)
            b.box([0,.983,.038],[.883,1.886,.031],"e0b560",WASHI)
            for a in range(4):folding_fan(b,[0,.21+.431*a,.061],.324,i+a)
    b.box([.472,y+.021,-2.657],[2.18,.046,2.215],"edc278",TATAMI)
    painted_gourd(b,[.472,y+.041,-2.657],.791)
    for i in range(2):
        x=-.812+i*2.417
        for j in range(2):
            b.box([x,y+.059,1.657+1.137*j],[.696,.093,.698],choose(LINENS),SILK,bevel=.041)
    for side in TWO:
        with b.at([dx+.877,0,side*.921-.477],pi*.5):
            b.box([0,1.481,0],[.841,1.619,.059],"593e31",WOOD)
            b.box([0,1.487,.04],[.78,1.555,.028],"f5e2b6",WASHI)
            for i in range(9):
                x=.21*sin(i*1.31)
                with b.at([x,.995+i*.134,.056],rx(.5*pi)):
                    medallion(b,O,.057+(i%3)*.031,choose(LINENS))
            b.label([0,1.974,.061],.32,.11,"加賀","583a26",ts="brush")
    for x in [-1.701,1.947]:
        for z in [-4.736,-1.889,1.132,4.221]:
            b.rod([x,h-.09,z],[x,h-.024,z],.124,"3f322f",m=12,cap=True)
            disc(b,[x,h-.06,z],.02,.02,"776257")
            b.rod([x,h-.102,z],[x,h-.09,z],.096,"fff1cf",MILK,m=14,cap=True)
            b.light([x,h-.149,z],4.71,"ffdeac",.713)
    for z in [-2.927,1.674]:
        lightslot(b,[.671,h+y-.316,z],1.275,1.179)
    points(b,front=[-1.41,13.458,-.209,.219,-.044],wares=[2.614,-2.711,-1.598,-.156,0],
           gifts=[.072,2.805,-.071,-.419,0],room=[.351,.612,-.052,-.197,y],daruma=[.774,-.506,.168,-.32,y])
    route=[[.063,8.921],[0,5.111],[-2.196,3.249],[dx,2.669],[dx,-5.329],[-2.491,-5.369],[-2.49,.364],[.631,.441]]
    b.metadata["routes"]=[[0,route,y],[y,route[::-1],-.044]]
    return b


# No character silhouettes or artwork. The shop uses original colour swatches and botanical emblems.
PALETTE=["e7a199","a65065","e6b361","a09dc9","6084b2","80bdd3","acc787","d593c3","cfa496","8a6f99","dd6a86","76b9a6"]


def flower_pin(b,p,r,j,quality=0):
    color=PALETTE[j%len(PALETTE)]
    with b.at(p):
        m=17+quality*14
        disc(b,O,r,.011,"c5b6a2",METAL,m)
        disc(b,[0,0,.002],r*.963,.007,IVORY,PAPER,m)
        disc(b,[0,0,.004],r*.914,.005,color,SILK,m)
        if quality:
            with b.at([0,0,.006],rx(pi/2)):
                medallion(b,O,.828*r,col(color,"fffaf1",.609),j%3+5)
            b.ring([0,0,.006],r*.961,.0016,"ddd6cd",METAL,32,5,rx(pi/2))
        else:
            disc(b,[0,0,.005],r*.49,.002,col(color,IVORY,.592),PAPER,m=7)


def hanging_goods(b,p,width,kind=0,full=False):
    with b.at(p):
        # A perforated wall with hooks, top header and two depths of packaged goods.
        b.box([0,1.011,-.049],[width,2.027,.09],"dcd9d2",METAL)
        for j in range(8):
            b.box([0,.281+j*.219,.012],[width-.012,.019,.036],"918a8c",METAL)
        b.box([0,1.937,.042],[width-.051,.264,.069],PALETTE[(kind*2+3)%12],WASHI)
        title=["ACCESSORIES","TRADING CARDS","缶バッジ","ACRYLIC","新着グッズ","ご当地限定","MUSIC"][kind%7]
        b.label([0,1.934,.093],min(width*.718,len(title)*.132),.122,title,"fff4ed",ts="sans")
        n=round(width/(.152 if full else .273))
        m=6 if full else 5
        for i in range(n):
            x=width*((i+.5)/n-.5)
            for j in range(m):
                y=(1.431/m)*(j+.5)+.294
                k=(i+j*3+kind)%12;c=PALETTE[k]
                w=min(width/n*.91,.195);h=min(.293,1.386/m*.895)
                b.rod([x,y+h*.431,-.006],[x,y+h*.431,.151],.0061,"b7b7b2",m=5)
                b.box([x,y,.064],[w*.924,h,.087],col(c,"faf5f0",.718),WASHI)
                b.box([x,y,.119],[w,h,.016],col(c,"faf5f0",.602),PAPER)
                b.box([x,y+h*.316,.131],[w-.011,h*.092,.009],c,SILK)
                b.box([x,y-h*.377,.131],[w*.643,.008,.011],"ffffed",PAPER)
                if full:
                    b.box([x,y,.134],[w*.959,h-.007,.019],"f2ffff",GLASS)
                    b.box([x-.009,y-.009,.133],[w*1.002,h+.011,.009],"ebf6ff",GLASS)
                if kind%3==1:
                    b.box([x,y-.004,.141],[w*.674,w*.789,.012],c,SILK)
                    if full:
                        with b.at([x,y-.004,.149],rx(pi/2)):medallion(b,O,.04,IVORY,7)
                else:flower_pin(b,[x,y-.004,.142],w*.373,k,1 if full else 0)
                if full:disc(b,[x,y+h*.43,.148],.007,.006,"45484e",m=8)
        b.box([0,.139,.13],[width,.25,.384],"d7d3cf",METAL)
        b.box([0,.063,.134],[width,.082,.397],"847c77",METAL)


def surprise_box(b,p,a,i):
    with b.at(p,a):
        b.box([0,.843,0],[.575,1.686,.669],"eceae6",METAL,bevel=.021)
        for n in range(2):
            with b.at([0,n*.785,0]):
                hue=PALETTE[(n+i)%12]
                b.box([0,.586,.353],[.519,.448,.096],"39383d",METAL,bevel=.019)
                b.box([0,.586,.405],[.491,.408,.014],hue,SILK)
                for j in range(5):flower_pin(b,[(j%3-1)*.144,.518+(j//3)*.137,.419],.061,j+i,0)
                b.box([0,.586,.42],[.51,.419,.036],"e6f8ff",GLASS,bevel=.016)
                b.box([0,.254,.353],[.522,.206,.112],hue,METAL,bevel=.021)
                disc(b,[-.108,.253,.422],.079,.054,"504e4a")
                disc(b,[-.108,.253,.449],.061,.048,IVORY)
                b.box([-.108,.253,.451],[.021,.132,.04],"eee8db",METAL,rz(-.821),bevel=.009)
                b.box([.118,.256,.417],[.141,.068,.017],"241f26",METAL,bevel=.005)
        b.barrier(0,0,.578,1.133)


def retail_island(b,p,w,d):
    with b.at(p):
        rectall(b,0,0,w,d,.0,.776,"69544f",METAL)
        b.box([0,.769,0],[w+.041,.073,d+.042],"f0e4d7",SLATE)
        for j in range(3):
            z=d*(.273-.231*j)
            b.box([0,.796+j*.072,z],[w-.086,.043+j*.072,d*.212],"cfbcac",WASHI)
            n=round((w-.062)/.158)
            for i in range(n):
                x=(w-.106)*((i+.5)/n-.5)
                col1=PALETTE[(i+j)%12]
                with b.at([x,.879+j*.109,z],rx(-.292)):
                    b.box([0,0,0],[.135,.141,.049],col1,WASHI)
                    b.box([0,.016,.027],[.119,.052,.005],"f9e7d7",WASHI)
                    b.box([0,-.036,.026],[.112,.012,.007],"6e4a47",PAPER)
        for s in TWO:
            b.box([0,.864,s*d*.472],[w-.077,.151,.012],"dff2f6",GLASS)


def escalator(b,p,tr):
    with b.at(p,tr):
        # Escalator down to 4F, outside the playable deck.
        for i in range(24):
            x=-3.842+.353*i
            y=-.041-.179*max(0,i-3)
            b.box([x,y-.153,0],[.357,.306,1.128],"77767b",METAL)
            b.box([x+.163,y+.001,0],[.029,.015,1.1],"cfb054",BRASS)
            for j in range(25):b.box([x,y,(j-12)*.042],[.342,.017,.016],"565556",METAL)
        for s in TWO:
            q=[[-4.77,.011,s*.609],[-4.735,.595,s*.609],[-4.318,.929,s*.609],
               [-3.042,.952,s*.609],[-2.392,.816,s*.609],[4.439,-2.564,s*.609]]
            b.tube(q,.047,"383139",URUSHI,m=12,fac=4)
            b.grid([q[1:],A(q[1:])-[0,1,0]],"bcd4d3",GLASS)
            b.beam([-4.861,-.012,s*.606],[-2.542,-.012,s*.606],.248,.164,"7b7a75",METAL,up=Y)


def gamers():
    # FORUS 5F unit 13 is an island between unit 14 and the escalators.
    b=location("gamers","金沢ゲーマーズ",[3.937,7.771,.719,-.059,0],fov=61,shadow=26,ambient=[1.103,1.062,1.019])
    b.metadata["sounds"]={"shop":[[0,2.11,.941]],"wild":0}
    w,d,h=9.74,10.24,3.473
    hall=rect(-21,-9.442,19.5,9.588)
    cut=rect(-17.647,-3.647,-8.27,-.977)
    shelter(b,-1.053,0,41.183,19.44,h+.06,wood=False)
    b.polygon(hall.difference(cut),-.029,"ccc9bf",SLATE)
    for j in range(-13,13):
        z=(j+.5)*.728
        for i in range(-29,27):
            x=(i+.5)*.728
            if not cut.intersects(rect(x-.361,z-.361,x+.361,z+.361)):rnd()
            tile=rect(i*.728,j*.728,(i+1)*.728,(j+1)*.728)
            b.polygon(tile.difference(cut),-.007,"e4e0d8",FLAGSTONE,s=1/.728)
    paneled(b,0,0,w,d,c="d8b991",angle=pi/2,k=WOOD)
    b.walk(rect(-7.996,-8.734,5.959,8.797))
    b.walk(rect(-18.731,-8.116,-7.22,-3.961))
    b.walk(rect(-18.731,-.57,-7.712,8.154))
    b.box([-1.0,h+.121,0],[41.94,.246,19.449],"f6f0e7",60)
    for x in np.arange(-20.,19.111,1.62):
        b.box([x,h-.006,0],[.017,.008,19.48],"e2d8cb",60)
    for z in np.arange(-9,9.21,1.906):
        b.box([-1.03,h-.007,z],[41.619,.009,.019],"dbd3ca",60)
    for z in np.arange(-8.11,8.77,1.63):
        for x in np.arange(-19,19.762,1.919):
            b.rod([x,h-.021,z],[x,h+.017,z],.094,"c0b8ad",METAL,m=14,cap=True)
            b.rod([x,h-.031,z],[x,h-.02,z],.074,"fff4de",MILK,m=14,cap=True)
    for x in [-12,-4,0,4]:
        for z in [-6.311,-2.106,2.179,6.431]:
            b.light([x,h-.387,z],5.134,"fff9ef",.514)
    for i in range(2):
        escalator(b,[-13.012,-.016,-1.626-i*1.33],pi)
    rail(b,[-17.847,0,-.899],[-8.65,0,-.899],glass=True)
    rail(b,[-17.846,0,-3.756],[-8.651,0,-3.756],glass=True)
    for s in TWO:
        with b.at([0,0,s*9.335],pi if s==1 else 0):
            b.box([0,1.806,-.178],[42.181,3.654,.344],"d0c7bf",60)
            for i in range(-5,5):
                x=(i+.5)*4.094
                b.box([x,1.459,.03],[4.002,2.871,.116],choose(["efe6cf","8a7861","9a906e","927d73","76747e"]),60)
                b.box([x,3.104,.101],[4.091,.444,.122],"635755" if i%3 else "e8b449",METAL)
                for j in range(5):
                    y=.121+.402*j
                    b.box([x,y,.312],[3.974,.082,.551],"e8dfd2",WOOD)
                    for k in range(15):
                        c0=choose(PALETTE) if i%2 else choose(["eedcca","cfbca8","77665b","afa296"])
                        b.box([x+(k-7)*.251,y+.202,U(.277,.374)],[.232,U(.182,.331),.223],c0,WASHI)
    for x in [-20.717,19.08]:
        b.box([x,1.831,0],[.361,3.7,19.523],"d3c4bd",60)
    b.box([11.612,1.592,0],[8.543,3.201,d],"e4dccd",PAVING)
    b.box([-12.561,1.377,3.427],[8.462,2.757,3.147],"e6d6b9",WOOD)
    for i in range(9):
        surprise_box(b,[7.113,0,(i-4)*.621],-pi/2,i)
    # Central shop. One open corner faces the mall, the hanging sign is visible from both approaches.
    for x in [-4.48,4.48]:
        for z in [-4.713,4.713]:
            if z>0 and x<0:continue
            rectall(b,x,z,.606,.688,0,h,"ad8660",WOOD)
            for y in np.arange(.288,3.39,.441):b.box([x,y,z],[.614,.013,.695],"987150",WOOD)
    for j in [0,1]:
        with b.at([4.393 if j else -1.686,0,1.231 if j else 4.591],pi/2 if j else 0):
            b.box([0,2.862,0],[3.778,.521,.102],"f8f1e6",METAL,bevel=.022)
            b.label([0,2.874,.057],3.082,.282,"金沢ゲーマーズ","734838",ts="sans")
            for s in TWO:b.rod([1.518*s,3.119,0],[1.518*s,h,0],.009,"75736e",m=7)
    b.box([2.01,1.196,4.757],[4.384,2.397,.142],"ad9772",WOOD)
    b.box([2.01,1.123,4.832],[4.262,2.045,.021],"d9bb79",SILK)
    for i in range(12):
        x=.044+i*.353
        b.rod([x,.13,4.877],[x,1.071+.328*sin(i*.6),4.878],.009,"85733b",BRASS,m=6)
        with b.at([x,.914+.325*sin(i*.6),4.89],rx(pi/2)):
            medallion(b,O,.211+U(0,.043),PALETTE[i],5+i%3)
    b.label([2.007,1.857,4.875],3.557,.211,"金沢  ・  花のたより",IVORY,ts="serif")
    b.barrier(2.01,4.753,4.639,.474)
    for side in TWO:
        z=4.42 if side>0 else -4.742
        for i in [0,1]:
            with b.at([1.039+2.025*i if side>0 else -2.041+4.083*i,0,z],pi if side>0 else 0):
                width=1.966 if side>0 else 4.018
                hanging_goods(b,O,width,i+int(side<0)*2,i==1 and side<0)
                b.barrier(0,.173,width+.183,.698)
    for s in TWO:
        with b.at([4.489,0,-1.787],s*pi*.5):
            hanging_goods(b,O,4.819,3 if s==1 else 5)
        b.barrier(4.462,-1.783,.935,4.973)
    with b.at([-4.456,0,-.712],pi*.5):
        hanging_goods(b,O,3.979,2,True)
        b.barrier(0,.132,4.198,.803)
    for j in [-1,1]:
        with b.at([j*1.672,0,-.523]):
            for i in range(2):
                with b.at([0,0,(i-.5)*.119],(1-i)*pi):
                    hanging_goods(b,O,2.957,6 if i==1 else 1)
            b.barrier(0,0,3.078,1.144)
            retail_island(b,[0,0,1.992],2.917,.86)
    retail_island(b,[-1.711,0,3.938],3.637,1.211)
    cafe_fixture(b,[-3.4,0,2.464],1.664,c="997756",title="お会計",dark="64483a")
    b.box([-4.376,1.394,3.877],[.135,2.788,.654],"cea373",WOOD)
    b.barrier(-4.376,3.877,.397,.862)
    for z in np.arange(2.284,4.517,.416):
        for x in [-3.497,-2.931]:
            w0=U(.256,1.094)
            b.rod([x,h,z],[x,h-w0,z],.006,"bab9b4",m=6)
            b.rod([x,h-w0,z],[x,h-w0-.269,z],.044,"fff2d3",MILK,m=12,cap=True)
    points(b,shop=[-3.927,6.971,-.572,-.077,0],aisle=[-.421,-3.346,-2.289,-.104,0],
           badges=[-3.591,-.562,1.571,-.313,0],counter=[-1.309,2.875,.197,-.193,0],
           capsules=[5.74,1.025,-1.129,-.187,0],hall=[-6.127,-6.94,.907,-.053,0])
    return b


def clue_kit(b,p):
    """An original paper puzzle, a locked case, key and magnifying glass."""
    with b.at(p):
        with b.at([-.088,.0,.078],-.199):
            b.box(O,[.228,.005,.291],"a17645",WOOD,bevel=.002)
            b.box([0,.004,0],[.213,.003,.278],"f6f0dc",WASHI)
            with b.at([0,.008,0],rx(-pi/2)):
                b.label([0,.096,0],.175,.026,"小さな挑戦",SUMI,ts="serif")
                for j in range(3):
                    for i in range(3):
                        n=3*j+i
                        text=["1","4","9","4","9","16","9","16","？"][n]
                        b.box([.061*(i-1),.041-j*.057,.002],[.054,.046,.002],["e9d3a1","c1cfbc","bee1e0"][(i+j)%3],PAPER)
                        b.label([.061*(i-1),.041-j*.057,.004],.028 if len(text)==2 else .021,.028,text,"442c29",ts="serif")
            b.box([0,.012,-.142],[.066,.016,.036],"b9b2a8",METAL,bevel=.004)
        with b.at([-.159,0,-.181],-.093):
            b.box([0,.072,0],[.261,.141,.169],"23483e",URUSHI,bevel=.007)
            b.box([0,.154,0],[.268,.033,.176],"305340",URUSHI,bevel=.003)
            b.box([0,.093,.086],[.036,.104,.004],"9d9b8b",METAL)
            b.box([0,.123,.093],[.041,.056,.009],"bcb9ae",METAL,bevel=.004)
            b.tube([[-.016,.071,.101],[-.016,.098,.101],[-.012,.119,.101],[0,.123,.103],[.013,.116,.103],[.016,.071,.1]],.0043,"a3a4a4",METAL,m=9,fac=4)
            b.box([0,.06,.103],[.047,.045,.03],"877455",BRASS,bevel=.004)
            for x in [-.013,0,.013]:
                disc(b,[x,.063,.123],.007,.007,"3c3736",m=12)
            for x in [-.091,.091]:
                b.box([x,.156,0],[.013,.034,.181],"544339",WOOD)
            for s in TWO:
                for u in TWO:
                    b.ellipsoid([s*.125,.152,u*.083],[.01,.016,.011],GILT,BRASS,m=10,n=5)
        with b.at([.078,.016,.045],-1.076):
            b.ring(O,.068,.004,"d5b480",BRASS,40,8)
            b.lathe(O,[(-.002,.068),(.003,.063),(.01,.03),(.01,.001)],"def7fe",GLASS,44)
            b.rod([0,0,.066],[0,0,.119],.007,"ceab75",BRASS,m=11)
            b.rod([0,0,.086],[0,0,.217],.014,"342b26",URUSHI,m=18,cap=True)
            for z in [.094,.101,.194,.213]:
                b.rod([0,0,z],[0,0,z+.003],.015,"b08e56",BRASS,m=13,cap=True)
        with b.at([-.283,.006,.198],.285):
            b.rod(O,[0,0,-.109],.005,GILT,BRASS,m=9)
            b.ring(O,.018,.0037,GILT,BRASS,22,6)
            for i in range(3):b.box([.008,0,-.107+.009*i],[.016,.007,.006],GILT,BRASS)
        with b.at([.272,0,-.087]):
            plate(b,O,.106,.017,"f1e5d9")
            cup(b,[0,.009,0],"fff8ec","35221e",.057,.09)
            spoon(b,[.011,.018,.093],a=.134)
        with b.at([.012,.009,-.167],.202):
            b.rod(O,[.155,0,.029],.009,"282628",URUSHI,m=11,cap=True)
            b.rod([.155,0,.029],[.165,0,.032],.008,GILT,BRASS,s=.002,m=10)


def bistro_seat(b,p,a=0):
    with b.at(p,a):
        stool(b,O,.397,.399,.442,c="482a26",seat="7b5340",back=False)
        for s in TWO:
            b.rod([.181*s,.066,.164],[.214*s,.926,.263],.018,"4a2c29",WOOD,m=8)
        for j in range(6):
            x=(j-2.5)*.059
            b.rod([x,.447,.205],[x,.903,.261],.01,"3c2825",WOOD,m=6)
        b.box([0,.912,.259],[.457,.081,.035],"3e2725",WOOD,rx(.121),bevel=.016)


def detective(b,p):
    with b.at(p):
        b.rod(O,[0,1.791,0],.025,DARK,WOOD,m=14)
        b.rod([0,.004,0],[0,.061,0],.237,DARK,WOOD,s=.213,m=21,cap=True)
        for i in range(5):
            with b.at(O,tau*i/5):
                b.tube([[0,1.412,0],[0,1.521,.107],[0,1.624,.164]],.012,"7f7048",BRASS,m=8,fac=2)
        with b.at([0,1.793,0],rx(.144)@rz(.124)):
            b.lathe(O,[(.014,.013),(.012,.149),(.023,.185),(.018,.195),(.009,.192),(.011,.117),
                       (.08,.102),(.122,.098),(.135,.086),(.126,.046),(.13,0)],"5c4132",TATAMI,54,scale=(.97,1.182))
            b.lathe([0,.037,0],[(0,.112),(.028,.108)],"342f2c",CLOTH,44,scale=(.977,1.181))
        for s in TWO:
            b.box([s*.093,1.188,.137],[.184,.861,.123],"886b55",CLOTH,rz(.067*s),bevel=.033)
            b.box([s*.085,1.448,.207],[.124,.316,.022],"a89374",CLOTH,rz(s*-.451))
        b.barrier(0,.071,.734,.683)


def nazoya():
    w=9.634;d=15.698;h=3.08
    b=location("nazoya","謎屋珈琲店　金沢杜の里店",[-.034,5.795,.044,-.133,0],fov=56,shadow=23)
    interior(b,w,d,h,wall="f4eada",wood="674532",planks="a5764c",modern=True,lights=None,ceiling="f9f3e8",front=False)
    # Three four-place tables and four pairs of spindle-back chairs.
    for i in range(3):
        z=2.992-i*2.731
        x=-3.213
        pedestal(b,[x,0,z],1.531,.794,c="734132",h=.745)
        for s in TWO:
            for k in TWO:
                if i==0 and s>0 and k>0:continue
                with b.at([x+k*.401,0,z+s*.589],0 if s>0 else pi):
                    bistro_seat(b,O)
        if i==0:
            bistro_seat(b,[x+1.256,0,z-.668],-.712)
            clue_kit(b,[x+.19,.748,z])
        else:
            coffee(b,[x-.192,.745,z+.081],i%2)
            menu(b,[x+.531,.745,z-.058],words="珈琲")
        b.box([x-.682,.82,z],[.141,.141,.143],"f0ecdf",GLAZE,bevel=.009)
        with b.at([-w/2+.271,1.742,z],pi*.5):
            handbill(b,O,.532,.627,["名探偵","珈琲","秘密"][i],["744535","8b744d","505953"][i])
    for i in range(4):
        z=-2.791+i*2.573
        x=3.677
        pedestal(b,[x,0,z],.881,.723,c="72432f")
        for s in TWO:
            bistro_seat(b,[x,0,z+s*.569],0 if s>0 else pi)
        if i in (0,2):coffee(b,[x+.116,.748,z-.035],i==2)
        else:
            menu(b,[x-.061,.748,z-.115],words="ブレンド")
            glass(b,[x+.234,.75,z+.127],"cfc7ae",.081,.123)
    # Two small booths, the bookshelf and the stand for the detective hat by the entrance.
    for i in range(2):
        x=1.742;z=-1.787+i*2.957
        with b.at([x,0,z]):
            pedestal(b,O,1.361,.654,c="945737")
            for s in TWO:
                with b.at([0,0,s*.669],0 if s==-1 else pi):
                    bench(b,O,1.62,c="7c8b77",back=1.074)
            if i==1:coffee(b,[.298,.748,.07])
            else:menu(b,[-.27,.748,.03],words="挑戦")
    b.box([2.695,.657,-.298],[.077,1.314,6.086],"dcc39f",WOOD)
    b.barrier(2.695,-.299,.277,6.311)
    b.box([2.695,1.337,-.298],[.128,.067,6.177],"895b39",WOOD)
    with b.at([-4.361,0,5.533],pi/2):
        cubbies(b,O,3,4,.585,.331,.262,"9d6b46")
        b.barrier(0,-.133,1.918,.597)
        for i in range(3):
            for j in range(4):
                for k in range(13):
                    x=(i-1)*.585+(k-6)*.039
                    ht=U(.181,.267)
                    y=.331*j+.026
                    b.box([x,y+ht*.5,-.119],[.036,ht,.184],choose(PALETTE+LINENS),83)
                    b.box([x,y+.056,-.023],[.032,.021,.009],IVORY,PAPER)
        b.label([0,1.667,-.231],1.05,.244,"ミステリー文庫",DARK,ts="serif")
    detective(b,[-2.455,0,7.254])
    sprig(b,[-3.758,0,6.848],1.685)
    b.barrier(-3.758,6.848,1.143,.873)
    # Six counter seats with jars, grinders and the copper filters.
    z=-5.465
    rectall(b,.529,z,6.631,.762,0,.774,"98653e",WOOD)
    over(b,[.529,.841,z],6.913,.97,"c38b55",WOOD,.077)
    for i in range(6):
        x=-2.006+.986*i
        bistro_seat(b,[x,0,z+.732],0)
        if i==2:clue_kit(b,[x,.841,z-.052])
        elif i in (0,5):coffee(b,[x+.171,.842,z+.141],i)
        else:menu(b,[x,.841,z-.242],.229,.31,"名探偵")
    b.box([.144,.727,-7.592],[8.622,1.456,.691],"866046",WOOD)
    b.box([.144,2.137,-7.751],[8.622,1.322,.106],"a78465",WOOD)
    b.box([.144,1.568,-7.526],[8.622,.058,.688],"bd8956",WOOD)
    b.box([.144,2.219,-7.526],[8.622,.058,.688],"bd8956",WOOD)
    for i in range(23):
        x=-3.84+i*.364
        jar(b,[x,1.6,-7.446],.316,choose(["503128","402923","48312a"]),str(i+1),.119,"342d28")
        if i%3==0:dripper(b,[x,2.248,-7.432])
        else:cup(b,[x,2.248,-7.432],IVORY,None,.084,.118)
    b.label([0,2.773,-7.644],2.457,.245,"自家焙煎　謎屋珈琲店","efe2c3",ts="serif")
    with b.at([-2.436,2.419,-7.622]):watch(b,O,.31,"313840","b08355",True)
    for x in [-3.371,.407,3.357]:
        for z in [-6.286,-3.48,-.429,2.682,5.694]:
            b.rod([x,h-.039,z],[x,h,z],.113,"ddd7cd",m=12,cap=True)
            b.rod([x,h-.048,z],[x,h-.033,z],.088,"fff1df",MILK,m=12,cap=True)
            b.light([x,h-.181,z],4.084,"ffeac5",.531)
    # The recessed blue doorway and parking forecourt.
    z=d/2
    for s in TWO:
        x=s*(w*.25+.387)
        b.box([x,1.568,z],[w*.5-.734,3.146,.212],"c1baba",BRICK)
        b.box([x,2.941,z+1.114],[w*.5-.431,.247,2.279],"b6afa8",PAVING)
        for r in range(2):
            xx=s*(.704+r*3.958)
            b.box([xx,1.403,z+.042],[.103,2.816,.314],"1f457a",METAL)
        b.box([s*3.932,2.782,z+1.149],[.497,5.588,2.274],"aaa399",BRICK)
        b.barrier(s*3.932,z+1.149,.812,2.674)
    b.box([0,2.905,z+.693],[w+.091,.334,2.94],"848383",PAVING)
    b.box([0,5.359,z-3.622],[w,4.726,7.396],"a9a098",BRICK)
    for x in [-3.24,0,3.24]:
        screen(b,[x,4.568,z+.177],2.876,2.379,"686467","7798b0",.917,1.131)
    b.box([0,3.366,z+2.175],[4.98,.531,.137],"635744",METAL)
    b.label([0,3.341,z+2.259],4.471,.309,"謎屋珈琲店　　MYSTERY CAFE","efe2cc",glow=True)
    with b.at([.734,0,z],1.397):
        for y in [.379,2.481,1.029]:
            b.box([-.685,y,0],[1.376,.136,.107],"1f4988",WOOD)
        b.box([-.692,.478,0],[1.36,.913,.09],"123777",WOOD)
        screen(b,[-.695,1.733,0],1.355,1.484,"184484","bacdd6",1.431,1.57,True)
        b.rod([-1.251,1.035,.103],[-1.251,1.351,.103],.023,GILT,BRASS,m=12)
    b.barrier(.799,z+.637,.508,1.516)
    b.box([0,2.583,z],[1.629,.117,.233],"1c4676",WOOD)
    b.box([0,2.789,z],[1.579,.351,.157],"c6c3bb",BRICK)
    menu(b,[-1.748,.598,z+.527],.777,.929,"珈琲")
    b.box([-1.748,.289,z+.511],[.052,.637,.054],SUMI,METAL)
    b.barrier(-1.748,z+.539,1.046,.831)
    b.box([-.961,.523,z+.171],[.349,1.052,.097],"68362d",WOOD,rx(-.179))
    b.label([-.961,.532,z+.238],.279,.828,"OPEN",IVORY,a=rx(-.179),ts="sans",vertical=True)
    lane(b,w,d,h,length=25,depth=10.562,city=True)
    for i in [-2,-1,1,2]:
        x=i*2.41
        b.box([x,-.041,z+6.411],[.093,.014,5.78],IVORY,PAVING)
        for dx in [-.478,.43]:
            b.box([x-1.197+dx,.044,z+3.411],[.508,.157,.237],"8e8a86",GRANITE,bevel=.037)
            b.barrier(x-1.197+dx,z+3.411,.761,.493)
    b.walk(rect(-.483,z-.292,.458,z+.481))
    points(b,door=[-2.136,14.942,-.299,.103,-.044],case=[-2.894,3.845,.117,-.803,0],
           counter=[-.871,-3.484,.014,-.113,0],jar=[3.546,-4.743,.295,.053,0],
           study=[-2.457,5.591,1.577,-.256,0])
    return b
