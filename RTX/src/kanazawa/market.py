"""The first travel segment. Omicho seafood and fruit, Hanton rice, and shaved ice."""
from kitchen import *


def handbill(b,p,w,h,title,c="9f4b41",a=0):
    with b.at(p,a):
        b.box(O,[w,h,.033],DARK,WOOD)
        b.box([0,0,.021],[w-.025,h-.028,.013],"f7e4c6",PAPER)
        with b.at([w*.063,h*.016,.032],rx(pi*.5)):
            medallion(b,O,min(w,h)*.351,c,13)
        b.label([-w*.321,.006,.042],w*.229,h*.86,title,"413128",ts="brush",vertical=True)
        for i in range(5):b.box([w*.369,(i*.041-.352)*h,.04],[w*.103,h*.012,.001],WINE,PAPER)


def arcade(b,z,width,opening,store,fruit=False):
    # Sheltered barrel-vault market corridor with full width cross-beams.
    d=5.332;a=z+d/2
    paver(b,0,a,25,d,0,.396,"bfafa0")
    shelter(b,0,a,25,d,5.621,wood=False)
    b.walk(rect(-10.793,z+.241,10.797,z+d-.878))
    b.walk(rect(-opening*.5+.126,z-.354,opening*.5-.126,z+.489))
    b.box([0,3.359,z-.321],[28,1.482,.692],"c1bbad",60)
    b.box([0,3.311,z+d+.28],[28,1.593,.699],"d2ccbf",60)
    with b.at([0,3.915,a],rz(pi*.5)):
        arc(b,d*.499,-13,13,0,pi,"deeadf",SHOJI,32)
        for t in range(-12,13):
            hoop(b,d*.497,t,.064,"9a9289",METAL,23,0,pi)
            b.rod([0,t,-d*.5],[0,t,d*.5],.037,"797374",METAL,m=7)
    # Shopfront band, sconces and neighbours.
    for s in TWO:
        b.box([s*12.461,3.08,a],[.201,6.731,d+.14],"8d8b86",SLATE)
        for j in range(33):
            b.box([s*12.323,.099+j*.107,a],[.141,.092,d],"b8b2a5",METAL)
        b.box([s*12.273,4.396,a],[.144,2.471,d-.118],"8e999b",WINDOW)
        for j in range(3):
            x=s*(width*.5+1.556+j*3.108)
            b.box([x,1.52,z-.143],[3.106,3.044,.263],"b4aea3",60)
            for i in range(27):b.box([x,.048+.105*i,z+.077],[3.053,.091,.181],"868281",METAL)
            b.box([x,2.678,z+.296],[3.113,.316,.678],choose([MINT,WINE,"56758e"]),CLOTH)
    for j,name in enumerate(["干物","加賀野菜","青果","能登の塩","鮮魚","お土産"]):
        with b.at([(j-2.5)*4.127,0,z+d],pi):
            b.box([0,1.577,-.16],[4.141,3.176,.36],"9d7252",WOOD)
            b.box([0,1.392,.052],[4.018,2.652,.061],"6f4b38",WOOD)
            b.box([0,2.698,.326],[4.143,.412,1.214],choose(["a9443b","49665e","c07b4b"]),CLOTH)
            b.label([0,2.684,.943],2.261,.326,name,IVORY,ts="brush")
            for x in [-1.354,0,1.354]:
                b.box([x,1.414,.251],[1.287,1.829,.409],PINE,WOOD)
                for y in range(3):
                    b.box([x,.92+y*.46,.497],[1.257,.428,.091],WALNUT,WOOD)
                    for i in range(8):
                        hue=choose(["417258","8e4935","9c783a","bd6557","ad9a77"])
                        jar(b,[x+(i-3.5)*.146,.729+y*.46,.594],U(.2,.371),hue,r=.061)
                b.box([x,.993,.612],[1.288,.078,.253],"d1aa85",WOOD)
                litbar(b,x,2.409,.657,1.18,.137)
            b.box([0,.394,.372],[3.955,.765,.894],OAK,WOOD)
    for x in range(-10,11,2):
        litbar(b,x,3.817,a,1.78,.157)
        b.light([x,3.038,a],4.673,"fff4db",.649)
    b.box([0,2.663,z+.398],[width,.421,.996],"a83231" if fruit else "3b2821",CLOTH)
    b.label([0,2.673,z+.907],width*.701,.36,store,IVORY,ts="brush")
    for s in TWO:
        b.box([s*(width*.5-.054),1.264,z],[.161,2.557,.416],"483835",METAL)
    b.metadata['sounds'].update(shop=[[-4,1.6,a],[3,1.6,a],[0,1,-1]],wild=.018)


def hirai():
    b=location("hirai","近江町海鮮丼家ひら井　いちば館店",[-.12,3.893,-.146,-.12,0],fov=59)
    w=8.754;d=12.36;h=3.055
    interior(b,w,d,h,wall="e6d9bb",wood="513d2f",floor='tile',modern=True,lights="spot",ceiling="eee2cf",planks="ac9e89",front=False)
    backwall(b,w,d,h,["のど黒","海鮮丼","加能蟹","能登極み丼","大トロ丼","白海老","甘えび","刺身","焼き魚","あら汁"])
    for s in TWO:
        with b.at([s*(w*.5-.161),0,1.516],-s*pi*.5):
            b.box([0,.543,0],[8.826,1.098,.251],"4f3228",WOOD)
            for j in range(46):
                b.box([4.295-j*.189,.523,.124],[.184,1.009,.044],C("513324")*U(.847,1.091),WOOD)
            b.box([0,1.083,.176],[8.722,.061,.166],DARK,WOOD)
            for j in range(6):
                handbill(b,[(j-2.5)*1.27,1.765,.077],1.039,1.226,["能登","真鯛","香箱蟹","寒鰤","大漁","近江町"][j],choose(["ecb650","bc4d32","569188","6599a9"]))
        eatrow(b,s*2.618,1.236,n=4,step=1.934,w=1.983,d=.843,c="d7b381",seat="5f382c",angle=0 if s<0 else pi)
        for j in range(4):
            z=1.236+(j-1.5)*1.934
            with b.at([s*2.618,0,z],0 if s<0 else pi):
                if j%2==0:
                    eatset(b,[.402,.754,.046],j%3==2)
                    eatset(b,[-.364,.754,.054],j%3!=2)
                else:
                    plate(b,[.334,.753,0],.095,.024,"d5d7cc")
                    glass(b,[.487,.753,-.107],"96573d",.099,.133)
    arcade(b,d*.5,w,2.357,"近江町海鮮丼家　ひら井")
    with b.at([0,0,d/2]):
        for s in TWO:
            b.box([s*2.777,1.149,0],[3.164,2.351,.169],"6b5343",WOOD)
            b.box([s*2.777,1.292,.087],[2.792,1.637,.206],"36272a",WOOD)
            for i in range(4):
                b.box([s*2.777,.544+.41*i,.292],[2.919,.044,.442],"8e643e",WOOD)
                litbar(b,s*2.777,.875+.41*i,.364,2.681,.101,h=.035)
                for j in range(6):
                    x=s*2.777+(j-2.5)*.443
                    with b.at([x,.657+.41*i,.281],rx(.603)):
                        don(b,O,.132,.082,"422a2b")
                        for a in np.arange(0,tau,tau/8):
                            b.ellipsoid([.066*sin(a),.094,.066*cos(a)],[.024,.016,.056],
                                        choose(["ec9976","e9c485","b93f3a","dd796d","f7cea9"]),FOOD,9,4,a)
                    b.box([x,.554+.41*i,.533],[.176,.078,.016],IVORY,WASHI)
            facing(b,[s*2.777,1.353,.563],2.88,1.793,"d9e4e8")
        noren(b,[.372,2.352,.377],1.52,.632,"dca84b","丼家ひら井",3,"482717",breeze=.149)
        lamp(b,[-.955,1.784,.662],.224,.93,"f7dfae","海鮮丼")
        b.barrier(-.932,.442,.476,.759)
    points(b,door=[-.182,9.917,-.041,.016,0],bowl=[-1.813,3.017,.489,-.713,0],
           hall=[.81,-2.691,2.884,-.146,0],display=[-2.159,7.891,.305,-.184,0])
    return b


def fresh(b,p,r,j,top=False):
    with b.at(p,U(0,tau)):
        if j==0 or j==3:
            for i in range(19 if top else 12):
                a=i*2.401;q=r*(1-i*.023)
                b.ellipsoid([.764*q*sin(a),r*(1.18-i*.096),.764*q*cos(a)],[r*.425,r*.533,r*.425],
                            C("a2bf53" if j==0 else "7f385b")*U(.918,1.118),FRUIT,10 if top else 7,5)
        elif j==1:
            b.ellipsoid(O,[r,r*.881,r],"97ac52",FOOD,21,13)
            for t in np.arange(-.659,.72,.323):
                hoop(b,r*sqrt(1-t*t),r*t*.881,.0015,"e9dca9",CLOTH,22)
            b.rod([-r*.336,r*1.051,0],[r*.351,r*1.091,0],.006,"80904a",WOOD,m=8)
            b.rod([0,r*.812,0],[0,r*1.037,0],.0055,"70804e",WOOD,m=7)
        else:
            c={2:"ea9e3c",4:"d74f30",5:"ed9382",6:"ebc056",7:"d8b976"}[j]
            b.ellipsoid(O,[r,r*U(.89,1.108),r],C(c)*U(.916,1.106),FRUIT,13,9)
            b.rod([0,.911*r,0],[0,1.145*r,.004],.0028,"62432a",WOOD,m=6)
            b.ellipsoid([.019,1.061*r,.002],[.02,.0026,.011],"547436",FOOD,9,4,rx(.213))


def marketbin(b,p,w,d,name,i,rich=False):
    with b.at(p,rx(.124)):
        tray(b,O,w,d,PINE,WOOD)
        for s in TWO:
            b.box([0,.054,s*(d-.014)/2],[w,.112,.013],PINE,WOOD)
            b.box([s*(w-.014)/2,.054,0],[.014,.112,d-.002],"c6a372",WOOD)
        r={0:.044,1:.076,2:.055,3:.047,4:.061,5:.048,6:.035,7:.057}[i]
        nx=max(2,int(w/(r*2.065)));nz=max(2,int(d/(r*2.083)))
        for x in np.linspace(-w/2+r*1.22,w/2-r*1.22,nx):
            for z in np.linspace(-d/2+r*1.224,d/2-r*1.224,nz):
                fresh(b,[x+U(-.008,.008),r+.036+U(-.011,.013),z+U(-.011,.009)],r,i,rich)
        b.box([.0,.092,d*.5+.012],[.18,.083,.014],"f8e6ac",WASHI)
        b.label([0,.092,d*.5+.021],.167,.058,name,"762d24",ts='brush')


def maki():
    b=location("maki","牧果実店",[-1.768,6.217,-.415,-.151,0],fov=57)
    w,d,h=7.226,6.972,3.372
    interior(b,w,d,h,wall="e7e2d4",wood=DARK,modern=True,front=False,lights="white",floor="tile",planks="b1a798",ceiling="eee7dc")
    arcade(b,d*.5,w,5.984,"牧　果　実　店",True)
    names=["シャイン","メロン","みかん","ぶどう","りんご","もも","レモン","梨"]
    for s in TWO:
        x=s*1.937
        table(b,[x,0,2.901],2.75,1.484,.711,"674739")
        for a in range(5):
            for j in range(3):
                i=(a+3*j+(s==1)*3)%8
                marketbin(b,[x+.538*(a-2),.746+.092*j,3.381-.472*j],.529,.458,names[i],i,rich=(j==0))
                if j>0:b.box([x+.538*(a-2),.725+.047*j,3.381-.472*j],[.527,.091*j,.451],"b59662",WOOD)
        for t in range(4):
            b.box([x+.648*(t-1.5),.348,3.54],[.623,.51,.273],"bb8a48",WASHI)
            b.label([x+.648*(t-1.5),.374,3.679],.491,.123,names[t],WINE)
        with b.at([s*3.028,0,-.697],-s*pi*.5):
            rectall(b,0,-.054,4.068,.988,0,.75,"99603e",WOOD)
            for j in range(3):
                for i in range(7):
                    idx=(j*2+i)%8
                    z=.37-.268*j;y=.815+j*.216
                    b.box([(i-3)*.563,.735+j*.103,z],[.567,j*.208+.08,.394],"955933",WOOD)
                    marketbin(b,[(i-3)*.564,y,z],.561,.355,names[idx],idx)
        for i in range(5):
            litbar(b,x+(i-2)*.615,2.314,3.817,.2,.402,h=.084)
    table(b,[0,0,.739],2.779,.857,.816,"ab7954")
    for j in range(2):
        for i in range(10):
            with b.at([(i-4.5)*.236,.819,.505+.358*j]):
                b.lathe(O,[(0,.044),(.009,.054),(.09,.077),(.095,.078),(.097,.074),(.02,.041)],"e7f1ef",GLASS,m=19)
                for k in range(15):
                    a=k*2.401;r=.042-k*.00028
                    b.ellipsoid([r*sin(a),.024+k*.007,r*cos(a)],[.024,.022,.023],
                                C(choose(["b7ca62","9eb854","b7ce62","905372","eaae51"]))*U(.904,1.116),FRUIT,10,6)
                b.ring([0,.096,0],.078,.002,IVORY,GLAZE,m=18,minor=4)
                b.rod([-.015,.031,0],[.044,.178,.013],.0021,PINE,WOOD,m=6)
    for i in range(6):
        x=(i-2.5)*.99
        rectall(b,x,-2.906,.978,.902,.012,.741,"c9ad80",WOOD)
        handbill(b,[x,1.944,-3.371],.905,1.386,names[i],choose(["96bd5c","ca9849","b55537"]))
        for j in range(4):
            b.box([x,.791+j*.154,-2.934],[.731,.147,.577],choose(["e6d7b1","c69656","94b369"]),WASHI)
            b.box([x,.811+j*.154,-2.631],[.229,.083,.028],IVORY,PAPER)
    points(b,grapes=[-.151,1.609,-.043,-.895,0],counter=[.173,3.689,.047,-.265,0],
           fruit=[-1.601,4.218,.368,-.727,0],market=[-8.512,5.848,-1.265,-.011,0])
    return b


def hanton(b,p):
    with b.at(p):
        b.lathe(O,[(0,.093),(.005,.113),(.014,.127),(.021,.151),(.022,.144),(.019,.129),(.008,.11),(.006,0)],
                "b6b6b3",METAL,54,scale=(1.263,.857))
        b.ellipsoid([0,.033,0],[.113,.039,.074],"d79b42",FOOD,29,16,irreg=.078)
        a,t=np.meshgrid(np.linspace(.0,tau,72),np.linspace(.001,1,21))
        r=1+.061*np.sin(a*11+.61*t)*t+.029*np.sin(23*a)*t
        y=.015+.061*np.sqrt(1-t**2)+.006*np.sin(9*a+5*t)*t
        b.grid(np.stack([.132*np.sin(a)*t*r,y,.098*np.cos(a)*t*r],2),"f4c854",FOOD,
               shade=.959+.079*np.sin(t*17.03+a*4),smoothx=True)
        for i in range(3):
            with b.at([(i-1)*.058,.079,-.002],-.298+i*.267):
                b.ellipsoid(O,[.026,.023,.065],"d89344",FOOD,20,11,irreg=.182)
                for j in range(41):
                    b.ellipsoid([U(-.02,.018),U(.008,.02),U(-.055,.056)],[.007,.005,.007],
                                C("e7a349")*U(.793,1.12),PASTE,6,4,irreg=.245)
                b.ellipsoid([0,.024,-.018],[.026,.013,.056],"f7e6b1",PASTE,20,9,irreg=.133)
        for i in range(3):
            t=np.linspace(0,tau,49)
            a=np.sin(t)*.073;x=np.cos(t)*(.026+.016*i)
            b.tube(np.stack([x,.117-(a/.072)**4*.056,a],1),.0053,"b72c1d",GLAZE,10)
        spoon(b,[.116,0,.168],a=.149)


def cafe_fixture(b,p,w,c=WALNUT,title="",dark=DARK):
    with b.at(p):
        rectall(b,0,0,w,.639,0,.913,c,WOOD)
        over(b,[0,.974,0],w+.069,.784,dark,WOOD,.074)
        b.box([0,.834,.335],[w,.074,.063],dark,WOOD)
        if title:
            b.box([0,.502,.351],[w*.676,.42,.093],dark,WOOD)
            b.label([0,.523,.407],w*.604,.244,title,IVORY,ts="brush")
        for i in range(2):
            with b.at([(i-.5)*w*.582,.979,.013]):
                if i==0:
                    b.box(O+[0,.069,0],[.336,.128,.296],"b7b0a3",METAL,bevel=.013)
                    b.box([0,.174,0],[.232,.158,.06],"504d46",METAL,rx(-.25),bevel=.007)
                    b.box([0,.18,.037],[.194,.104,.019],"53786b",GLAZE,rx(-.25))
                    for j in range(6):b.box([.013+.025*j-.062,.156,.148],[.019,.031,.032],"534042",METAL)
                else:small_vase(b,O,.064,"93635c",.29)


def ootsuka():
    b=location("ootsuka","グリルオーツカ",[.219,3.763,.118,-.122,0],fov=61)
    w,d,h=6.725,11.223,2.795
    interior(b,w,d,h,wall="f0e7d5",wood="896158",modern=True,planks="ccc5b4",floor="tile",
             lights="white",ceiling="dfddd6",front=False)
    for s in TWO:
        with b.at([s*(w*.5-.036),0,0],-s*pi*.5):
            b.box([0,.46,0],[d,.92,.042],"8d5850",60)
            b.box([0,.931,.018],[d,.087,.077],"a27858",WOOD)
            for x in [-4.168,-1.724,.783,3.161]:
                b.box([x,2.063,.068],[.148,.146,.083],"443335",METAL,bevel=.022)
                b.tube([[x,2.066,.023],[x,2.126,.202],[x,1.983,.296]],.014,"6c594b",METAL,8,5)
                b.lathe([x,1.918,.296],[(0,.122),(.025,.112),(.046,.068),(.066,.03)],"8e6f5a",BRASS,17)
                b.rod([x,1.886,.295],[x,1.932,.295],.089,"ffe9b8",MILK,m=18,cap=True)
                b.light([x,1.81,.307],1.387,"ffcf91",.631)
            if s<0:
                b.box([.132,1.594,.108],[3.489,.917,.158],PINE,WOOD)
                b.box([.132,1.594,.193],[3.299,.758,.02],"d6c9ae",60)
                for i in range(4):handbill(b,[.141+(i-1.5)*.713,1.474,.218],.422,.534,
                    ["金沢","洋食","オーツカ","片町"][i],["848c54","7faead","bc6d56","7f845a"][i])
            else:
                for i in range(3):
                    handbill(b,[i*2.328-3.471,1.443,.045],.496,.727,["洋食","ランチ","金沢"][i],"c68e43")
        eatrow(b,s*2.005,-.667,4,2.051,1.512,.866,c="74432b",cloth="f1efe8",seat="5e3734",frame="41251d",angle=0 if s<0 else pi)
        for j in [1,2]:
            z=-.667+(j-1.5)*2.051
            with b.at([s*2.005,0,z],0 if s<0 else pi):
                hanton(b,[.283,.758,.033]);glass(b,[.582,.758,-.149],"e8e0c5",.098,.118,False,True)
                plate(b,[-.303,.76,.147],.108,.026)
                for i in range(6):
                    b.ellipsoid([U(-.33,-.23),.802,U(.112,.192)],[.028,.016,.027],choose(["95ae55","cd6a37","e0cd9c"]),FOOD,13,6)
    # Lace curtains and wall air conditioning.
    for s in TWO:
        x=s*1.353
        b.box([x,1.482,-5.552],[2.068,2.066,.101],"d3e5ed",SHOJI)
        b.box([x,2.516,-5.443],[2.306,.126,.084],"937963",WOOD)
        u,t=np.meshgrid(np.linspace(-1.09,1.09,153),np.linspace(.0,1.93,14))
        b.grid(np.stack([x+u,2.469-t,-5.453+.072*np.sin(u*26+t*.37)],2),"f6f4ef",SILK,shade=.904+.116*np.cos(u*26+t*.37))
    b.box([0,2.361,-5.242],[1.146,.355,.36],"d8d5c7",METAL,bevel=.031)
    for i in range(5):b.box([0,2.227+i*.019,-5.049],[1.012,.012,.011],"6f695e",METAL)
    cafe_fixture(b,[-2.255,0,4.387],1.92,"845342","オーツカ")
    sprig(b,[2.868,0,4.647],1.269)
    b.barrier(2.868,4.647,.561,.49)
    shopfront(b,w,d,h,"グリル　オーツカ",DARK,None,1.356,shift=-.143,glass=2,lantern=False,modern=True,sign=False)
    with b.at([0,0,d/2]):
        b.box([0,2.782,.413],[w+.139,.776,1.134],"805047",60)
        b.box([0,2.641,.991],[3.735,.48,.055],"f4e8d0",WASHI)
        b.label([0,2.653,1.028],2.884,.341,"グリルオーツカ","432e25",ts="sans")
        for s in TWO:
            for x in [1.113,2.593,2.977]:
                sprig(b,[s*x,-.038,.491],U(.497,.981));b.barrier(s*x,.491,.387,.454)
    lane(b,w,d,h,24.154,4.63,"faded",True)
    points(b,rice=[-1.232,1.118,.582,-.678,0],street=[1.027,8.942,.273,.037,-.044],
           left=[.84,-3.576,2.825,-.171,0],portrait=[-.595,1.474,.974,-.201,0])
    return b


def kakigori(b,p,c="df3538"):
    with b.at(p):
        tray(b,O,.382,.37,"c8ab83",WOOD)
        b.lathe([0,.017,0],[(0,.051),(.006,.056),(.009,.025),(.053,.017),(.073,.07),(.117,.122),
                (.127,.126),(.126,.118),(.075,.065),(.069,0)],"c8d9df",GLASS,m=44)
        hoop(b,.125,.143,.0024,"edeadd",GLAZE,44)
        b.ellipsoid([0,.164,0],[.117,.111,.118],"f7ebde",PASTE,36,24,irreg=.073)
        for j in range(765):
            a=U(0,tau);t=U(-.69,.535);r=sqrt(1-t*t)*.117
            b.ellipsoid([sin(a)*r,.164+t*.11,cos(a)*r],[.007,.008,.009],
                        C(choose(["f8e9ce","ebd9c3","faf6f3"]))*U(.869,1.07),PASTE,6,3,irreg=.216)
        a,t=np.meshgrid(np.linspace(0,tau,67),np.linspace(0,1,22))
        r=np.sin(t*pi*.511)*.127
        y=.174+.123*np.cos(t*pi*.49)+.004*np.sin(t*9+a*5)*t-.023*(np.sin(13*a+1)*.321+.5+.266*np.cos(a*7))*t**7
        b.grid(np.stack([np.sin(a)*r,y,np.cos(a)*r],2),c,GLAZE,shade=.809+.117*np.sin(t*2.2)+.029*np.cos(a*5),smoothx=True)
        for j in range(11):
            a=j*tau/11+.22
            b.ellipsoid([.12*sin(a),.174,.12*cos(a)],[.008,U(.014,.024),.009],c,GLAZE,10,7)
        spoon(b,[.152,.017,.007],"c4c5bd",pi*.5)


def ritsuka():
    b=location("ritsuka","氷菓子りつか",[-.286,3.767,.148,-.133,0],fov=57)
    w,d,h=6.851,10.324,2.93
    interior(b,w,d,h,wall="ecdfc5",wood="6d4637",floor="plank",planks="b78c67",lights=None,
             ceiling="85563d",front=False)
    with b.at([0,0,-5.012]):
        b.box([0,1.439,0],[6.706,2.814,.132],"b6222b",60)
        b.box([0,.176,.428],[w,.347,.819],"65352c",WOOD)
        b.box([0,.364,.422],[w,.039,.839],"c49151",WOOD)
        b.lathe([1.813,.391,.611],[(0,.076),(.141,.118),(.304,.124),(.436,.059),(.542,.071)],"514039",PORCELAIN,m=24)
        for i in range(14):
            x,y=U(1.096,2.783),U(1.269,2.402)
            points1=smooth([[1.813,.752,.611],[1.819,.958,.619],[x*.67+.556,y*.863,.619],[x,y,U(.353,.826)]],6)
            b.tube(points1,np.linspace(.012,.0018,len(points1)),"513629",WOOD,m=7)
            for j in range(12,23,3):
                q=points1[j]
                floret(b,q,.043,choose(["f6e3c5","f5c8b2","d55f55"]),5,.34)
        b.barrier(0,.381,w,1.037)
    for x in [-2.001,1.799]:
        for z in [-2.488,.604,3.311]:
            ceiling_lamp(b,[x,2.855,z],.217,.562,"ffeaaf",True)
            if z>2 and x<0:continue
            diner(b,[x,0,z],1.689,.998,"b88e68",seat="786357")
            if z<0 or z==.604 and x>0:
                kakigori(b,[x+.317,.748,z],"da353c" if x<0 else "a6bd53")
                kakigori(b,[x-.311,.748,z],"f6e0bf" if x>0 else "d42c41")
            menu(b,[x-.701,.75,z-.211],words="氷菓子")
        with b.at([3.288*np.sign(x),0,0],-math.copysign(pi*.5,x)):
            for i in range(6):
                screen(b,[(i-2.5)*1.49,1.499,0],1.47,2.282,"63422e","f5e1bc",.24,.324)
    cafe_fixture(b,[-2.036,0,3.421],2.146,"77533a","氷菓子りつか")
    shopfront(b,w,d,h,"氷菓子りつか","493628","f4eddf",2.384,sign=False,lantern=False)
    with b.at([0,2.061,d/2+.298]):
        b.ring(O,.203,.0134,"4d4140",WOOD,m=43,ori=rx(pi*.5))
        b.label([0,.0,.013],.256,.279,"氷","41312e",ts='brush')
    lane(b,w,d,h,24.104,4.768,"choco")
    points(b,ice=[-.956,-1.657,.712,-.582,0],door=[.095,8.214,.04,-.006,-.044],
           sweets=[-.76,-.345,.543,-.361,0],vase=[.713,-2.804,-.444,-.061,0])
    return b
