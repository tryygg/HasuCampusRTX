"""The textile, gold leaf, incense, mizuhiki, ceramics and wind chime visits."""
from fitout import *


DYESTUFFS = ["ad2d4d","284793","9673ae","cc8d37","677c39"]
BLOOMS = ["e79095","d7abc5","a0cce5","ccd6bd","ecb048","b94d62","6c82bb"]
LINENS = ["f6debe","a63838","406073","c59866","696d48","d9999e","775577"]


def medallion(b,p,r,c,n=6,k=SILK):
    # Inlaid scallops and gold stamens, all on the surface of the silk.
    with b.at(p,U(0,tau)):
        t=np.linspace(0,tau,n*7+1)
        u=np.cos(t*n)*.185+.806
        q=np.stack([np.sin(t)*u,np.zeros_like(t),np.cos(t)*u],1)
        b.grid([q*0,q*r*.64,q*r],c,k,n=np.broadcast_to(Y,(3,len(t),3)),
               shade=np.repeat([.699,1.057,.885],len(t)))
        b.grid([q*(r*.926)+[0,.00036,0],q*r+[0,.00036,0]],IVORY,SILK)
        b.rod([0,0,0],[0,.0012,0],r*.2,"eab859",BRASS,m=n*2,cap=True)
        for i in range(n):
            with b.at(O,i*tau/n):
                b.box([0,.00085,r*.304],[r*.037,.0006,r*.274],"ffdd92",BRASS)


def dye_flower(b,p,r,outline=False):
    with b.at(p):
        for j in range(3):
            for i in range(7):
                size=r*(1-.207*j);a=i*tau/7+.38*j
                with b.at([0,.0011*j,0],a):
                    t=np.linspace(0,1,20)
                    x=np.sin(t*pi)**.734*.284*size
                    z=(.114+.85*t)*size
                    q=np.stack([x,t*0,z],1)
                    if not outline:
                        b.grid([q,q*[-1,1,1]],"df5789" if j!=1 else "f99fbb",SILK,shade=np.tile(.62+.44*t,2))
                    b.tube(np.concatenate((q,q[-2::-1]*[-1,1,1])),.00062,"543438" if outline else "933253",CLOTH,m=5)
        b.rod(O,[0,.0034,0],r*.219,"eeae37" if not outline else "efe2c4",GLAZE,m=19,cap=True)
        if not outline:
            for j in range(4):
                b.ellipsoid([r*.573*(-1)**j,-.0009,r*(.561+j*.054)],[r*.523,.001,r*.192],"498054",CLOTH,14,6,.556*(-1)**j)


def stitch(b,p,w,h,base,cset,clusters=8,fold=.006):
    """A slightly waved sheet, with a continuous dyed sprig over individual colour panels."""
    u,t=np.meshgrid(np.linspace(-.5,.5,39),np.linspace(-.5,.5,21))
    x=u*w;z=t*h
    y=fold*(np.sin(27*u+1.74*t)+.43*np.cos(53*u-3.17*t))*(.67+t*.531)
    b.grid(np.stack([x,y,z],2)+A(p),base,SILK,uv=np.stack([x,z],2),shade=(.96+.061*np.cos(27*u+1.74*t)))
    b.box(V(*p)+[0,-.0035,0],[w,.008,h],C(base)*.95,SILK)
    with b.at(p):
        for s in TWO:
            b.box([s*(w*.5-.007),.008,0],[.013,.004,h],col(base,IVORY,.331),SILK)
        for j in range(clusters):
            x=U(-w*.43,w*.43);z=(.38-rnd()**2*.767)*h
            if j<3:z=h*U(.233,.452)
            line=smooth([[x,.009,z],[x*.782,.009,z-.034],[x*.68,.009,z-.097],[x*.37,.009,z-.135]],4)
            b.tube(line,.00167,choose(["d2a555","526d48","739363"]),CLOTH,m=5)
            for i in [3,7,12,14]:
                q=line[i]+[U(-.041,.041),.002,U(.001,.024)]
                if i in (7,14):
                    b.ellipsoid(q,[.028,.001,.008],"809977",SILK,m=7,n=4,a=U(-1.26,1.12))
                else:medallion(b,q,U(.023,.058),choose(cset),choose([5,6,9]))


def robe(b,p,base,flowers=BLOOMS,a=0):
    with b.at(p,a):
        for s in TWO:
            b.box([s*.913,1.075,0],[.052,2.123,.051],LACQUER,URUSHI)
            b.box([s*.913,.044,.004],[.105,.088,.587],LACQUER,URUSHI,bevel=.011)
            for y in [.269,1.678,2.026]:
                b.box([s*.913,y,0],[.053,.018,.055],GILT,BRASS)
            b.rod([s*.953,1.938,0],[s*.993,1.938,0],.032,GILT,BRASS,m=14,cap=True)
        b.rod([-.968,1.938,0],[.968,1.938,0],.022,LACQUER,URUSHI,m=14)
        b.box([0,.216,0],[1.899,.073,.061],LACQUER,WOOD)
        with b.at([0,1.936,.014],rx(pi*.5)):
            for s in TWO:
                stitch(b,[s*.562,0,.345],.41,.69,col(base,IVORY,.13),flowers,4)
                stitch(b,[s*.18,.004,.853],.36,1.704,base,flowers,9)
                b.tube([[s*.03,.023,-.022],[s*.11,.022,.0],[s*.2,.02,.279],[s*.179,.022,.512]],
                        .015,col(base,IVORY,.243),SILK,8,3)
                # Flare at the trailing hem.
                t=np.linspace(0,1,18)
                x=.352+.265*t**1.92
                for i in range(2):
                    y=.004+np.sin(t*8)*.012-i*.007
                    b.grid([np.stack([s*x*.5,y,.713+t*.982],1),np.stack([s*x,y,.713+t*.982],1)],
                           col(base,IVORY,.094),SILK)
                for i in range(5):
                    medallion(b,[s*(.374+U(0,.163)),.024,U(1.579,1.665)],U(.025,.05),choose(flowers),7)
                b.tube([[s*.002,.026,1.703],[s*.35,.026,1.704],[s*.602,.026,1.686]],.005,GILT,BRASS,m=6)
        b.barrier(0,0,2.022,.781)


def dye_kit(b,p,stage,a=0):
    with b.at(p,a):
        b.box([0,.002,0],[.772,.004,.562],"f4f2ec",WASHI)
        if stage==2:
            b.box([0,.011,0],[.424,.021,.366],"fcf9f1",GLAZE,bevel=.009)
            for s in TWO:
                for t in [0,pi/2]:
                    with b.at(O,t):b.box([0,.054,s*(.175+.028*(t>0))],[.406-.055*(t>0),.079,.012],"f4ede5",GLAZE,bevel=.0044)
            b.box([0,.063,0],[.397,.001,.34],"e0eceb",GLASS)
            b.box([0,.027,0],[.315,.01,.321],"f7f3ec",SILK)
            dye_flower(b,[0,.035,.012],.094)
        else:
            b.box([-.051,.009,.016],[.319,.01,.381],"f5e6c6",SILK,bevel=.0037)
            b.tube([[-.126,.009,-.174],[-.148,.009,-.247],[-.011,.009,-.257],[.014,.009,-.174]],
                   .008,"ddcda8",SILK,8,5)
            b.rod([-.047,.015,.033],[-.047,.034,.033],.127,IVORY,SILK,m=60,cap=True)
            b.ring([-.047,.034,.033],.131,.0059,PINE,WOOD,m=66)
            b.box([-.047,.034,-.104],[.036,.013,.016],"b99156",BRASS)
            dye_flower(b,[-.047,.036,.033],.087,stage==0)
        palette=["b62474","efbf36","159746","9f233e","e75e29","145351","532e75","202973","417292","752f5e","244581","1d2639"]
        for i in range(2):
            with b.at([-.29,.006,i*.166-.079],U(-.064,.026)):
                b.box([0,.009,0],[.157,.017,.12],"b1b4b0",METAL,bevel=.007)
                for j in range(6):
                    v=[(j%3-1)*.046,.019,(j//3-.5)*.053]
                    b.ring(v,.02,.0035,"ece6dd",GLAZE,m=22,minor=5)
                    b.rod(V(*v)-[0,.003,0],v,.019,palette[6*i+j],GLAZE,m=18,cap=True)
        brush(b,[.249,.011,.077],-.138,1.18);brush(b,[.288,.011,.078],-.075,1.06)
        matcha(b,[.288,.004,-.151],"b8a08c",.046,"999ca1")


def yuzen():
    b=location("yuzen","加賀友禅会館",[-.684,2.541,-.229,-.147,0],fov=56)
    interior(b,13.6,15.8,3.27,wall="d7c09f",wood="845632",floor='tile',planks="c4b7a5",
             modern=True,lights=None,ceiling="ded1bb")
    # Sunken ceiling with rows of spots and shop fluorescents.
    for x in [-6.024,-3.77,0,3.77,6.024]:
        b.box([x,3.176,0],[.09,.128,15.779],DARK,METAL)
        for z in np.arange(-7.299,7.792,1.202):
            if z<.561:
                b.rod([x,2.994,z],[x,3.12,z],.073,"5a4939",METAL,m=18,cap=True)
                b.rod([x,2.979,z],[x,2.996,z],.057,"fff9db",MILK,m=15,cap=True)
            else:litbar(b,x,3.061,z,.102,1.079)
    for z in [-5.96,-2.15,2.05,6.111]:
        for x in [-4,0,4]:b.light([x,2.766,z],5.73,"ffead1",.66)
    for s in TWO:
        b.box([s*3.925,1.611,.466],[.669,3.211,.661],"9d7653",WOOD)
        b.barrier(s*3.925,.466,.88,.871)
        b.box([s*3.925,1.608,.825],[.44,.998,.076],"714431",WOOD)
        b.label([s*3.925,1.641,.87],.314,.858,"加賀友禅",IVORY,vertical=True,ts="brush")
        for i in range(5):
            c=DYESTUFFS[i]
            with b.at([s*3.925+(i-2)*.075,1.041,.874]):
                b.box([0,0,0],[.073,.083,.027],c,SILK)
    # Exhibition platform, central garnet runner and individually dyed pieces.
    rectall(b,0,-7.114,13.44,1.34,0,.147,"663629",WOOD)
    bed(b,0,-7.114,13.35,1.34,"b52331",TATAMI,.155,.008)
    for i,c in enumerate(["662841","d7b178","f4e4db","32485d","b84335"]):
        robe(b,[(i-2)*2.414,.157,-7.022],c,BLOOMS if i!=2 else ["3488af","5966ac","accde8","96be75","cfa4cd"])
    for s in TWO:
        for j in range(3):
            robe(b,[s*6.024,.01,-4.981+j*2.21],choose(LINENS),BLOOMS,-s*pi*.5)
        for z in [-3.824,-1.924]:
            table(b,[s*2.47,0,z],1.588,1.603,.759,PINE)
            for t in TWO:stool(b,[s*3.598,0,z+t*.401],c=OAK)
        table(b,[s*1.618,0,-.581],3.162,.962,.759,PINE)
        # White-coated work tables.
        for x,z,w,d in [(s*2.47,-3.824,1.588,1.603),(s*2.47,-1.924,1.588,1.603),(s*1.618,-.581,3.162,.962)]:
            b.box([x,.765,z],[w+.009,.023,d+.018],"eee9e6",CLOTH)
        for i in range(3):
            for j in TWO:dye_kit(b,[s*(2.48+.362*j),.779,-4.226+i*1.116],(j+i+3)%3,s*pi*.5)
            stool(b,[s*(.913+i*.904),0,.325],c=OAK)
        for i in range(3):dye_kit(b,[s*(.464+i*1.038),.779,-.455],(1+i+(s<0))%3)
        giftwall(b,[s*6.314,.112,4.182],-s*pi*.5,6.44,5,'fabric',OAK)
        for z in [2.931,5.578]:
            table(b,[s*2.97,0,z],3.054,1.191,.823,OAK)
            for i in range(8):
                for j in TWO:
                    foldedcloth(b,[s*2.97+(i-3.5)*.353,.826,z+j*.27],.315,.368,choose(LINENS),U(-.07,.07))
            small_vase(b,[s*2.972,.825,z],.08)
    b.box([0,1.914,7.815],[13.71,2.802,.079],"77533f",WOOD)
    for j in range(5):
        with b.at([(j-2)*2.494,1.61,7.727],pi):
            hanging_art(b,O,1.957,1.882,["e4dfcc","cbd2c3","c7c4da","d5bca8","ced1c2"][j])
    points(b,loom=[.296,-4.85,.125,-.133,0],lotus=[.144,.545,-.327,-.712,0],
           wash=[-.22,.579,.206,-.7,0],shop=[.12,1.923,2.652,-.188,0])
    return b


def incense_bag(b,p,c,w=.048):
    with b.at(p,U(-.512,.653)):
        a,t=np.meshgrid(np.linspace(0,tau,48),np.linspace(0,1,21))
        r=w*np.interp(t,[0,.03,.16,.44,.56,.71,1],[.74,.961,1,.873,.411,.273,.795])
        r*=1+.113*np.cos(a*9+t*2.01)+.052*np.sin(a*17-t*.713)
        y=w*t*2.54
        b.grid(np.stack([r*np.sin(a),y,r*np.cos(a)*.807],2),c,SILK,smoothx=True,shade=(.862+.124*np.cos(a*9+t*2.01)))
        for j in range(3):
            b.ring([0,w*(1.71+.066*j),0],w*.33,.0027,GILT,ROPE,m=24,minor=5)
        for s in TWO:
            v=[[0,.088,.013],[s*.032,.103,.018],[s*.04,.094,.019],[0,.089,.016],
               [s*.023,.058,.031],[s*.039,.047,.044]]
            b.tube(A(v)*(w/.048),.00144,"e3b360",ROPE,6,6)
        for i in range(5):
            with b.at(O,i*tau/5):
                with b.at([0,.034,w*.996],rx(pi*.5)):
                    medallion(b,O,.013,choose(["fcf5e5","b23d3b","cc7843","8d9849"]),5)


def spice(b,p,j):
    with b.at(p):
        tint=choose(["6a3425","a0723b","b49574","61533b","493022","b08a56"])
        b.lathe(O,[(0,.023),(.004,.039),(.097,.039),(.113,.029),(.126,.031),(.127,.028),(.114,.025)],"d1e0ea",GLASS,m=22)
        h=U(.038,.096)
        b.rod([0,.008,0],[0,h,0],.0351,tint,BARK,m=18,cap=True)
        for i in range(52):
            a=U(0,tau);t=U(.017,.035)
            b.rod([sin(a)*t,h-U(.01,h-.008),cos(a)*t],[sin(a+.12)*t,h+U(-.02,.006),cos(a+.12)*t],
                  U(.0017,.0029),C(tint)*U(.659,1.581),WOOD,m=4)
        b.lathe([0,.126,0],[(0,.035),(.01,.036),(.014,.014),(.027,.018),(.036,.009),(.038,0)],"d6be97",GLAZE,m=16)
        b.box([0,.057,.039],[.054,.031,.003],"f9ebce",PAPER)
        b.label([0,.057,.041],.042,.02,["白檀","丁子","桂皮","安息香","山奈","龍脳"][j%6])


def fragrance(b,p):
    with b.at(p):
        b.lathe(O,[(0,.035),(.012,.042),(.034,.06),(.089,.071),(.095,.074),(.099,.069),(.098,.061),
                    (.077,.061),(.048,.034),(.046,0)],"f3e5ce",PORCELAIN,m=36)
        for h,r in [(.014,.046),(.035,.06),(.078,.069),(.092,.073)]:hoop(b,r,h,.003,CINNABAR,PORCELAIN,38)
        for i in range(18):
            with b.at(O,i*tau/18):
                b.box([0,.057,.064],[.009,.044,.004],"a33b32",GLAZE,rx(.206))
        b.rod([0,.049,0],[0,.089,0],.061,"ebe0d3",PASTE,m=30,cap=True)
        for i in range(4):
            hoop(b,.017+i*.01,.089,.001,"d3c6b3",STONE,22)
        b.box([0,.09,0],[.027,.003,.027],WALNUT,WOOD)
        b.box([0,.092,0],[.014,.001,.012],"dac38d",BARK)


def koya():
    b=location("koya","香屋",[-.773,-.075,-.282,-.318,0],fov=55)
    interior(b,7.84,12.24,2.927,wall="e1cbaa",wood="896045",garden=4.428,planks="b18465",front=False)
    # The rear workshop and front shop are separated by sliding panels.
    tatami(b,0,-2.655,7.65,6.8,.033)
    for s in TWO:
        rectall(b,s*2.709,.557,2.411,.166,0,2.94,"e2ca9e",60)
        for i in range(3):
            screen(b,[s*(1.92+i*.772),1.208,.671],.779,2.391,frame="956b47")
        giftwall(b,[s*3.441,0,3.141],-s*pi*.5,3.867,5,'paper')
        ceiling_lamp(b,[s*1.412,2.904,3.279],.204,.699,"ffdd99")
        with b.at([s*3.509,.071,-1.872],-s*pi/2):
            for i in range(5):
                with b.at([(i-2)*.734,.924,.036],.186*(-1)**i):
                    hanging_art(b,O,.746,1.819,"d7ac66","maple","815236")
                    b.box([0,.0,-.051],[.043,1.833,.062],"64422b",WOOD)
            b.barrier(0,0,3.887,.391)
    b.box([0,2.62,.523],[3.073,.592,.193],"6a4235",WOOD)
    b.label([0,2.614,.63],1.411,.3,"香屋",IVORY,ts='brush')
    # Incense wood, hand ground spices, kimono fabrics, ceramic cup, tray.
    for x in [-1.488,1.393]:
        table(b,[x,.035,-2.665],2.026,1.203,.526,"9e603f")
        for s in TWO:
            for j in TWO:
                b.box([x+.476*s,.081,-2.665+.959*j],[.597,.088,.545],"7d3941",SILK,bevel=.042)
        b.box([x,.564,-2.743],[2.02,.014,.471],"824064",CLOTH)
        for i in range(7):spice(b,[x+(i-3)*.216,.573,-2.864],i)
        for j in TWO:
            b.box([x+j*.451,.571,-2.284],[.648,.022,.326],"502c29",URUSHI,bevel=.01)
            if x<0:
                fragrance(b,[x+j*.451,.583,-2.256])
                for i in range(4):
                    b.rod([x+j*.451-.177+.017*i,.593,-2.399],[x+j*.451-.18+.017*i,.593,-2.136],.0032,
                          GILT if i%2==0 else "724135",METAL,m=8,cap=True)
                b.rod([x+j*.451+.187,.588,-2.244],[x+j*.451+.187,.669,-2.244],.067,"d1ad76",WOOD,m=24,cap=True)
            else:
                for i in range(3):incense_bag(b,[x+j*.451+.14*(i-1),.583,-2.229],choose(["b7534d","efe2ab","7673ac","d8894f"]))
                for i in range(4):foldedcloth(b,[x+j*.451+.147*(i-1.5),.585,-2.381],.122,.091,choose(LINENS))
    table(b,[0,0,3.382],1.477,2.092,.769,"795338")
    b.box([0,.773,3.382],[1.331,.008,1.982],"9c2c2b",SILK)
    for j in range(5):
        for i in range(4):
            x,z=(i-1.5)*.301,2.72+j*.316
            if j<=1:
                foldedcloth(b,[x,.781,z],.245,.206,choose(LINENS));incense_bag(b,[x,.822,z],choose(LINENS),.066)
            else:
                plate(b,[x,.781,z],.115,.021,"4d2a24",URUSHI)
                incense_bag(b,[x,.798,z],choose(LINENS),.061)
    table(b,[0,.041,-5.426],1.987,.634,.381,"49302d",URUSHI)
    b.rod([-.871,.539,-5.408],[.881,.566,-5.423],.132,"ba895e",WOOD,s=.111,m=15,cap=True)
    b.tube([[-.841,.472,-5.262],[-.32,.507,-5.236],[.12,.499,-5.193],[.684,.471,-5.26]],
           [.063,.073,.055,.024],"5a3524",BARK,9,4,cap=True)
    shopfront(b,7.84,12.24,2.927,"香　屋","653e2d","e3d2b0",1.723,glass=1,lantern=False)
    lane(b,7.84,12.24,2.927,23.132,5.053,'shirahata')
    points(b,door=[-1.97,10.047,-.31,.066,-.044],bags=[1.042,-1.581,.137,-.964,0],incense=[-1.091,-1.58,.007,-.94,0],shop=[-2.459,5.407,-.635,-.199,0])
    return b


def gild(b,p,a=0,started=False):
    with b.at(p,a):
        b.box([0,.008,.118],[.039,.014,.144],"211c22",URUSHI,bevel=.0067)
        b.rod(O,[0,.016,0],.098,"211c22",URUSHI,m=48,cap=True)
        hoop(b,.091,.016,.0032,"3b2b29",URUSHI,52)
        if not started:
            b.box([0,.018,0],[.139,.001,.119],IVORY,PAPER)
        for j in range(5):
            x,z=cos(j*tau/5)*.052,sin(j*tau/5)*.052
            medallion(b,[x,.019,z],.021 if j%2 else .017,"d6a33e" if started else "322424",5,BRASS if started else PAPER)
        medallion(b,[0,.02,0],.031,"f5c968" if started else "372623",8,BRASS if started else PAPER)
        if started:hoop(b,.081,.0177,.00115,"ce963e",BRASS,48)
        brush(b,[.16,.01,.078],-.118)
        for i in range(3):
            b.box([-.173,.002+.002*i,.011],[.124,.0017,.127],"f6e9ce" if i<2 else "dbae4e",PAPER if i<2 else BRASS,U(-.07,.149))
        b.rod([.151,.004,-.09],[.151,.051,-.09],.026,"aea394",GLAZE,m=14,cap=True)
        b.rod([.151,.052,-.09],[.151,.063,-.09],.027,"66403a",METAL,m=14,cap=True)


def gold_frame(b,p,w,h,style=0):
    with b.at(p):
        b.box([0,0,0],[w,h,.031],"68402e",WOOD,bevel=.006)
        b.box([0,0,.018],[w-.042,h-.043,.019],"cea037",BRASS)
        with b.at([0,0,.03],rx(pi*.5)):
            if style==0:
                for i in range(8):
                    b.box([(i-3.5)*(w-.032)/8,0,0],[.004,.002,h-.036],"efcd77",BRASS)
                    b.box([0,0,(i-3.5)*(h-.032)/8],[w-.045,.002,.003],"a4731e",BRASS)
            for i in range(14):
                medallion(b,[U(-.346,.34)*w,.003,U(-.31,.324)*h],U(.035,.085)*w,"f6db92",choose([5,7,11]),BRASS)


def katani():
    b=location("katani","かなざわカタニ",[-.655,.096,-.204,-.197,0],fov=54)
    interior(b,9.011,13.732,3.155,wall="e9d6bc",wood="845536",ceiling="cfab76",
             planks="d8b57d",front=False,garden=4.631)
    for s in TWO:
        with b.at([s*4.391,0,-3.407],-s*pi*.5):
            b.box([0,1.422,.017],[6.687,2.806,.092],"ae2b22",60)
            for x in [-2.61,-1.709,-.832,.022,.882,1.713,2.559]:
                screen(b,[x,1.367,.104],.886,2.59,"8e5835","eddabc",.218,.217)
            b.box([0,2.77,.039],[6.731,.172,.218],"734934",WOOD)
        rectall(b,s*2.706,.56,3.591,.162,0,3.142,"d2b983",60)
        for i in range(3):screen(b,[s*(1.557+i*1.156),1.35,.68],1.142,2.653,frame="9d6b3d")
        giftwall(b,[s*4.045,0,3.661],-s*pi*.5,5.15,4,"craft","a2754b")
        gold_frame(b,[s*2.335,1.555,.875],1.728,1.275,1)
        for x in np.arange(0,3):
            ceiling_lamp(b,[s*3.072,3.128,1.895+x*1.797],.163,.567,"fff2c4",True)
    b.box([0,1.531,-5.748],[6.436,3.044,.139],"b22b22",60)
    b.barrier(0,-5.756,6.754,.365)
    b.box([0,2.769,-5.642],[6.528,.156,.091],"73452d",WOOD)
    gold_frame(b,[0,1.83,-5.65],1.21,1.207)
    for s in TWO:
        hanging_art(b,[s*2.31,1.637,-5.617],.921,1.445,"e1b058","maple")
    table(b,[0,0,-5.019],5.275,.563,.693,"82472b")
    for x in [-1.499,1.499]:
        with b.at([x,.707,-4.994],rx(-pi*.5)):
            band(b,.038,.346,.0,-1.003,1.003,"ebc569",BRASS,m=40)
            for i in range(29):
                a=U(-.893,.916) if i==28 else -1+i/13.5
                if i<28:b.rod(O,[.34*sin(a),.002,.34*cos(a)],.0026,WALNUT,WOOD,m=5)
                if i%3==0:medallion(b,[.269*sin(a),.006,.269*cos(a)],.027,"b34a26",5,GLAZE)
    # The two matching tables, stencil rack and a gallery at the front of the shop.
    for s in TWO:
        table(b,[s*1.523,0,-2.712],2.21,1.42,.741,"e2bc87")
        for i in [-1,0,1]:
            x=s*1.523+i*.676
            for j in TWO:
                z=-2.702+j*.338
                gild(b,[x,.742,z],0 if j>0 else pi,i!=0 or j<1)
                with b.at([x,0,-2.71+1.077*j],0 if j==1 else pi):
                    stool(b,O,.446,.435,c="b6804a",seat="d8bf95")
        table(b,[s*3.816,0,-2.379],.691,4.195,.836,"bc8955")
        for i in range(21):
            for j in [-1,0,1]:
                x=s*3.816+j*.163;z=-4.21+.183*i
                b.box([x,.847,z],[.158,.014,.172],"815636",WOOD)
                b.box([x,.86,z],[.14,.012,.142],IVORY,PAPER)
                medallion(b,[x,.867,z],.039,choose(["5b4c49","8b604b","302637"]),4+i%6)
    table(b,[0,0,3.172],4.39,1.336,.798,"9c6a3d")
    b.box([0,.808,3.172],[3.613,.022,1.35],"b6332f",SILK)
    for j in range(6):
        x=(j-2.5)*.576
        with b.at([x,1.046,3.112],rx(-.143)):
            gold_frame(b,O,.416,.422,j%2)
        plate(b,[x,.819,3.567],.172,.034,"ce9835",BRASS)
        medallion(b,[x,.839,3.56],.096,"844129",6)
    shopfront(b,9.011,13.732,3.155,"かなざわ　カタニ","65432e","aa4f54",2.176,glass=2,lantern=False)
    with b.at([0,0,6.87]):
        for s in TWO:
            for i in range(16):
                for j in range(3):
                    b.box([s*(3.302+j*.41+.11*(i%2)),.107+.19*i,.178],[.405,.183,.218],C("d9b17d")*U(.882,1.117),BRICK)
    lane(b,9.011,13.732,3.155,25.161,5.822,"amber",True)
    points(b,gold=[1.498,-.052,.017,-.288,0],mirror=[1.164,-1.357,.259,-.789,0],shop=[-.951,5.971,-.262,-.181,0],
           gate=[1.566,11.616,.214,.031,-.044])
    return b


def plumknot(b,p,r,colors,a=0):
    # Three separate cords trace the five loops, passing in front and behind each other.
    with b.at(p,a):
        for j,c in enumerate(colors):
            t=np.linspace(0,tau,231)
            s=(j-(len(colors)-1)/2)*.149
            u=(.665+s*.82)*np.sin(2*t)+(.303+s*.296)*np.sin(7*t)
            v=(.665+s*.82)*np.cos(2*t)+(.303+s*.296)*np.cos(7*t)
            b.tube(np.stack([u,.177+.11*np.sin(5*t)+.006*j+t*0,v],1)*r,.074*r,c,ROPE,m=7)
        b.ellipsoid([0,.153*r,0],[.202*r,.129*r,.202*r],GILT,BRASS,10,6)


def temari(b,p,r,c,angle):
    with b.at(p,rot(angle)@rx(.231)):
        b.ellipsoid(O,[r,r,r],c,SILK,m=32,n=23)
        for j in range(8):
            a=j*pi/8
            for t in [-1,0,1]:
                b.ring(O,r*1.004,.012*r,[IVORY,GILT,CINNABAR][t],ROPE,m=28,minor=5,ori=rot(a+.031*t)@rx(pi/2))
        for t in [-.411,-.371,.0,.371,.411]:
            b.ring([0,r*t,0],r*sqrt(1.011-t*t),r*.0134,GILT,ROPE,m=34,minor=6)


def kurumi():
    b=location("kurumi","水引アクセサリー工房　金澤くるみ",[-.873,.784,-.256,-.331,0],fov=55)
    interior(b,7.258,10.869,h=2.985,wall="b79b79",wood="805039",floor="plank",
             planks="c29964",front=False,garden=False)
    robe(b,[.139,.015,-4.871],"c33e22",["ee977a","e5ae83","f6eee2","608962"])
    for s in TWO:
        b.box([s*2.457,1.337,-5.321],[1.758,2.743,.091],"cebfa3",TATAMI)
        hanging_art(b,[s*2.221,1.453,-5.24],1.106,1.301,"cbbc9c","maple")
        giftwall(b,[s*3.181,.017,2.451],-s*pi*.5,4.511,5,"fabric","926343")
        b.box([s*3.547,1.738,-2.671],[.073,1.294,4.473],"644339",WOOD)
        for j in range(3):
            for i in range(7):
                color=choose(["a43435","982342","d8bd6b","3e887b","7798aa","8a4275","e0a984"])
                with b.at([s*3.48,1.281+j*.438,-4.473+.604*i],-s*pi*.5):
                    b.box(O,[.551,.389,.051],"f2e0c0",WASHI)
                    with b.at([0,0,.027],rx(pi*.5)):
                        plumknot(b,O,.114,[color,GILT,color])
        table(b,[s*2.778,0,-2.77],.832,4.268,.776,"ab7859")
        for i in range(13):
            for j in TWO:
                x=s*2.796+.173*j;z=-4.545+.295*i
                b.box([x,.822,z],[.29,.076,.26],choose(LINENS),WASHI)
                temari(b,[x,.95,z],.088,choose(LINENS),i)
    table(b,[0,0,-2.133],3.116,1.534,.737,"724235")
    b.box([0,.749,-2.133],[3.116,.021,1.533],"e7dece",WASHI)
    for s in TWO:
        for i in range(4):
            x=(i-1.5)*.732
            with b.at([x,0,-2.133+s*1.097],0 if s>0 else pi):
                stool(b,O,c=PINE,seat="bc9772")
            with b.at([x,.76,-2.133+.391*s],0 if s>0 else pi):
                b.box([0,.004,0],[.643,.008,.489],"ebe4d7",SILK)
                for j in range(4):
                    colors=[choose(BLOOMS),GILT,choose(DYESTUFFS)]
                    if i==1 and s>0 and j==0:colors=["3f5994","f1be3c","b3262d"]
                    plumknot(b,[(j%2-.5)*.137,.012,.136*(j//2-.5)],.044,colors,j*.162)
                for j in range(10):
                    z=-.199+j*.0058
                    b.tube([[-.225,.012,z],[0,.015,z+.016],[.215,.013,z],[.286,.012,z+.011]],
                           .0024,choose(LINENS),ROPE,6,4,cap=True)
                for j in TWO:
                    b.ring([.219+j*.023,.015,.087],.021,.0042,"a74643",GLAZE,m=16,minor=4)
                    b.rod([.219+j*.015,.014,.073],[.217-j*.016,.0155,-.046],.0042,"a5a5a5",METAL,s=.0016,m=6)
                b.box([-.217,.011,.022],[.132,.006,.182],"ead6b9",PAPER)
                plumknot(b,[-.217,.019,.012],.031,[IVORY,"b45130",GILT])
    table(b,[0,0,2.364],2.372,1.173,.829,"97634a")
    for i in range(8):
        x=(i-3.5)*.279
        for j in TWO:
            z=2.364+j*.26
            b.box([x,.848,z],[.236,.036,.447],"eed9bf",WASHI)
            temari(b,[x,.965,z-.061],.098,choose(LINENS),j)
            plumknot(b,[x,.87,z+.11],.064,[choose(BLOOMS),GILT,CINNABAR])
    shopfront(b,7.258,10.869,2.985,"金澤くるみ","764437","dda59d",opening=1.77,glass=1)
    lane(b,7.258,10.869,2.985,21.743,4.143)
    points(b,knot=[-.066,-1.043,.38,-.87,0],ornaments=[.991,3.628,.51,-.569,0],gate=[-2.941,8.312,-.596,.077,-.044])
    return b


def dried_ceiling(b,w,d,h):
    """Preserved flowers, seed heads and eucalyptus hung upside down in dense bunches."""
    for x in np.arange(-w/2+.272,w/2,.51):
        b.box([x,h-.153,0],[.027,.023,d],"554840",METAL)
    # Deliberately group colours along long diagonal bands.
    palettes=[("a1a053","73814b","767849","c1b45d"),("925374","c892a2","be737e","a84742"),
              ("f1d0a5","ccb198","d5a270","eed5ac"),("ac8854","d09e57","ce8329","c88042"),
              ("716194","8a6894","965779","956680"),("869879","668559","61764e","a29672")]
    for x in np.arange(-w/2+.272,w/2,.51):
        for z in np.arange(-d/2+.193,d/2,.316):
            scale=U(.403,.817)*(.793 if abs(x)<.91 else 1)
            root=V(x,h-.128,z)
            tint=choose(palettes[int(1.185*x+.991*z+sin(z*1.83)+U(-.703,.734))%6])
            b.rod(root,root-[0,.171,0],.023,"75613d",ROPE,s=.047,m=5)
            for i in range(11):
                end=root+[U(-.214,.212),-scale*U(.72,1.13),U(-.237,.236)]
                b.rod(root,end,.0045,"7d7d45",WOOD,s=.0023,m=4)
                for j in range(6):
                    mid=end+(root-end)*U(.03,.69)
                    with b.at(mid,U(0,tau)):
                        l=U(.064,.181);r=l*U(.142,.441)
                        pts=[[[0,0,0],[0,.002,0],[0,0,0]],
                             [[-r,-l*.283,l*.462],[0,-l*.233,l*.432],[r,-l*.283,l*.462]],
                             [[0,-l*.695,l],[0,-l*.71,l],[0,-l*.695,l]]]
                        b.grid(pts,choose(["9b985a","6b7547","788058","a19767",tint,tint]),CLOTH,shade=[.7]*3+[.94]*3+[1.18]*3)
                if i%3:
                    for j in range(6):
                        v=end+[U(-.038,.038),U(-.057,.057),U(-.042,.043)]
                        r=U(.013,.038)
                        b.ellipsoid(v,[r,r*1.119,r],C(tint)*U(.817,1.346),CLOTH,5,3,irreg=.21)
                else:
                    for j in range(9):
                        v=end+[.026*sin(j*1.6),j*.012,.026*cos(j*1.6)]
                        b.ellipsoid(v,[.017,.031,.015],C(tint)*U(.913,1.315),CLOTH,5,3,irreg=.16)


def earthenware(b,p,r,h,c,style,quality=23):
    with b.at(p):
        profiles=[
            [(0,.38),(.076,.483),(.13,.468),(.22,.642),(.356,.796),(.572,.892),(.841,.96),(.948,1)],
            [(0,.343),(.137,.409),(.162,.389),(.193,.53),(.415,.782),(.81,.965),(.946,1.055)],
            [(0,.733),(.073,.79),(.156,.844),(.56,.932),(.96,.98)],
            [(0,.703),(.114,.681),(.246,.874),(.58,1.026),(.737,.945),(.883,.677),(.958,.68)]]
        profile=profiles[style%len(profiles)]
        outline=[(h*i,r*t) for i,t in profile]
        edge=profile[-1][1]
        outline.extend([(h,r*edge*.99),(h*.998,r*(edge-.051)),(h*.956,r*(edge-.083))])
        outline.extend([(h*(i+.041),r*(t-.095)) for i,t in profile[:1:-1][1:]])
        outline.extend([(h*.202,r*.184),(h*.182,0)])
        b.lathe(O,outline,c,PORCELAIN,m=quality)
        b.ring([0,h*.983,0],r*(edge-.01),.0014,col(c,"d8bb8e",.334),GLAZE,m=quality,minor=4)
        if style%3!=2:
            j,t=profile[-3]
            b.ring([0,h*j,0],r*t,.0018,col(c,"eee1b7",.414),GLAZE,m=quality,minor=4)


def potter(b,p,n):
    with b.at(p):
        b.box([0,.249,0],[.576,.49,.539],"8a8781",METAL,bevel=.026)
        for s in TWO:
            b.box([s*.24,.044,.241],[.062,.051,.065],"393433",PLAIN)
            b.box([s*.174,.379,.265],[.103,.064,.026],"4c443d",SLATE)
            b.rod([s*.174,.373,.27],[s*.174,.373,.31],.021,"e1d1b0" if s<0 else CINNABAR,GLAZE,m=12,cap=True)
        b.lathe([0,.49,0],[(0,.206),(.036,.289),(.161,.319),(.17,.308),(.165,.287),(.052,.276),(.04,.189),(.042,0)],
                "edc991",GLAZE,m=48)
        b.rod([0,.548,0],[0,.63,0],.186,"77756e",METAL,m=49,cap=True)
        for r in [.069,.091,.118,.15,.164,.174,.184]:hoop(b,r,.63,.001,"b1aea7",METAL,52)
        if n%3:
            earthenware(b,[0,.633,0],.091,.102,"c7b798",n,38)
        else:b.ellipsoid([0,.667,0],[.087,.051,.086],"bfaf94",PASTE,m=27,n=15,irreg=.131)
        b.box([-.329,.038,.427],[.147,.068,.249],"55514e",METAL,rx(.15),bevel=.013)
        b.tube([[-.319,.023,.386],[-.369,.025,.24],[-.394,.024,-.034],[-.277,.139,0]],.008,"463732",ROPE,7,5)
        b.barrier(0,0,.819,.813)
        stool(b,[0,0,.731],.423,.443,.431,OAK,"c19568",False)


def toan():
    b=location("toan","to-an　九谷焼体験",[-1.954,2.286,-.427,-.105,0],fov=61)
    interior(b,8.066,9.215,3.528,wall="eee3d5",wood="976a4d",planks="e4d3bc",modern=True,
             ceiling="754835",lights=None,garden=5.352,front=False)
    # Tall glazing, metal racks with samples in different stages of firing.
    dried_ceiling(b,7.979,8.92,3.542)
    for x in [-2.54,-.267,2.636]:
        for z in [-3.166,-.295,2.622]:
            with b.at([x,3.49,z]):
                d=U(.703,1.132)
                b.rod(O,[0,-d,0],.0058,"5e4736",ROPE,6/1000)
                b.rod([0,-d-.047,0],[0,-d,0],.043,"673b23",BRASS,m=14,cap=True)
                b.ellipsoid([0,-d-.127,0],[.081,.104,.081],"ffedc3",MILK,20,16)
                b.light([0,-d-.164,0],3.162,"ffe9be",.73)
    for j in range(6):
        t=(j-2.5)*1.284
        with b.at([3.565,.066,t],-pi*.5):
            for s in TWO:
                for z in [-.41,0]:
                    b.box([s*.635,1.174,z],[.024,2.357,.027],"d3cbc0",METAL)
            for i in range(7):
                y=.31*i+.25
                b.box([0,y,-.216],[1.284,.029,.441],"d8d2cb",METAL)
                b.box([0,y+.046,-.009],[1.244,.008,.008],"71655d",METAL)
                for ii in range(5):
                    x=(ii-2)*.246
                    c=choose(["f6ebd8","e7d6c2","c9d3c3","8ea4ac","ccba9e","ceb89f","f5e1c6","eee7d2"])
                    earthenware(b,[x,y+.016,-.219],U(.066,.101),U(.083,.147),c,(j+i)%5,15)
        b.barrier(3.697,t,.674,1.277)
    for i,(x,z,ang) in enumerate([(-1.87,-2.635,.573),(.086,-2.768,0),(1.967,-2.519,-.605),
                                  (-2.56,-.333,1.561),(2.307,-.087,-1.49),(.901,1.367,-1.97)]):
        with b.at([x,0,z],ang):potter(b,O,i)
    with b.at([-3.935,0,.315],pi*.5):
        for x in np.arange(-2.739,3,1.332):screen(b,[x,1.829,0],1.33,1.897,"915731","c5d2ca",.921,.457,True)
        for x in np.arange(-3.247,3.391,.069):
            b.box([x,1.866,-.033],[.049,2.164,.03],"967262",WOOD)
        for x in [-2.642,1.684]:
            table(b,[x,0,.36],1.989,.548,.723,"c39159")
            for i in range(7):
                r=.091
                earthenware(b,[x+(i-3)*.271,.728,.341],r,.111,choose(["457876","c56d4c","b6b799","6478a3"]),i,24)
    for x,z in [(-3.183,-3.715),(2.32,3.727),(-3.163,3.827)]:
        sprig(b,[x,0,z],1.539);b.barrier(x,z,.578,.578)
    shopfront(b,8.066,9.215,3.528,"to-an","72472e",None,opening=1.867,modern=True,lantern=False,glass=2)
    lane(b,8.066,9.215,3.528,24.11,5.894,"stone",True)
    points(b,wheel=[-.05,-1.586,-.16,-.709,0],gallery=[1.136,.513,-1.186,-.084,0],flowers=[-.28,-.382,-.395,.37,0],
           door=[-1.236,8.216,-.253,.096,-.044])
    return b


def akaneya():
    b=location("akaneya","加賀友禅工房　茜や",[-.837,5.865,-.206,-.04,0],fov=57)
    w,d,h=6.338,14.412,2.773
    interior(b,w,d,h,wood="613829",wall="d6bfa2",floor="plank",planks="8f5436",
             lights=None,ceiling="ba8556",garden=3.573,front=False)
    # The entrance course, each of the ten demonstration stations and the rear classroom.
    for z in [-5.367,-2.952,-.639,1.868,4.147,6.458]:
        ceiling_lamp(b,[0,h-.148,z],.262,.385,"ffdfab")
    for s in TWO:
        b.box([s*2.711,1.247,2.191],[.088,2.451,8.855],"604332",WOOD)
        for i in range(5):
            step=i if s<0 else 9-i
            z=5.602-i*1.765
            with b.at([s*2.65,0,z],-s*pi*.5):
                b.box([0,.413,.126],[1.739,.826,.446],"78503d",WOOD)
                b.box([0,.817,.121],[1.75,.034,.543],"bc9569",WOOD)
                b.box([.701,1.249,.093],[.254,2.331,.063],"a02832",SILK)
                b.label([.695,2.133,.131],.196,.194,str(step+1),IVORY,ts="serif")
                b.label([.693,1.483,.131],.126,.773,
                        ["図案","下絵","糸目糊","彩色","下蒸し","中埋め","地染め","本蒸し","水洗い","仕上げ"][step],
                        IVORY,vertical=True)
                b.box([-.103,1.652,0],[1.261,1.326,.079],"e6dabc",PAPER)
                b.box([-.112,1.691,.05],[1.183,.97,.041],"f2ebd7",SILK)
                with b.at([-.11,1.718,.077],rx(pi*.5)):
                    stitch(b,O,1.141,.918,IVORY if step<6 else "537284",
                           BLOOMS if step>=3 else ["ced3d9","b2babe"],13)
                b.box([-.251,.844,.265],[.65,.015,.176],IVORY,PAPER)
                for j in range(4):
                    brush(b,[.144+j*.031,.853,.12],.156)
                matcha(b,[.411,.835,.173],PINE,.045,choose(DYESTUFFS),.072)
                b.barrier(0,.108,1.77,.751)
        for i in range(5):
            x=s*(1.954+i*.217)
            c=choose(LINENS)
            b.rod([x,.02,-6.402],[x,1.543,-6.402],.093,c,SILK,m=23,cap=True)
            b.rod([x,1.538,-6.402],[x,1.564,-6.402],.039,"d9ac77",WOOD,m=14,cap=True)
            for y in [.222,.917,1.324]:hoop(b,.094,y,.0034,PINE,ROPE,m=21)
        b.barrier(s*2.467,-6.412,1.329,.746)
    table(b,[0,0,-4.481],3.476,1.373,.738,"80412e")
    for k in range(4):
        x=(k-1.5)*.833
        for s in TWO:
            with b.at([x,0,-4.481+s*.967],0 if s>0 else pi):
                stool(b,O,c="613f26",seat="b0885e")
            with b.at([x,.744,-4.481+s*.334],0 if s>0 else pi):
                b.box(O,[.442,.007,.449],IVORY,SILK)
                b.tube([[-.143,.003,-.184],[-.129,.002,-.292],[.129,.002,-.292],[.143,.004,-.184]],.012,IVORY,SILK,8,5)
                b.box([.016,.008,-.017],[.366,.008,.219],"b78833",WASHI)
                for i in range(4):
                    medallion(b,[(i-1.5)*.084+.019,.013,-.033],.037,choose(DYESTUFFS),i+5)
                brush(b,[.254,.012,.046],-.34)
                for i in range(3):
                    b.rod([-.291,.012,.136*(i-1)],[-.291,.029,.136*(i-1)],.055,DYESTUFFS[i],GLAZE,m=18,cap=True)
    shopfront(b,w,d,h,"茜や",DARK,None,2.593,lantern=False,sign=False)
    for s in TWO:
        noren(b,[s*1.257,2.288,7.422],1.358,1.438,"9e3742","茜や",2,breeze=.22)
        b.barrier(s*1.208,7.414,1.389,.248)
    lane(b,w,d,h,22.692,4.821,"choco",True)
    points(b,door=[-.166,10.627,-.038,.014,-.044],dye=[-.781,2.654,1.234,-.093,0],
           tote=[-.06,-3.588,.159,-.762,0],room=[1.071,-2.234,.414,-.139,0])
    return b


def furin(b,p,i,tall=1):
    with b.at(p,U(-.68,.68)):
        size=U(.036,.062)*tall;drop=U(.071,.257)*tall
        tint=choose(["4b9693","855783","c45456","7186a0","bba373","548897","bf8b89","9dc3bf"])
        b.rod(O,[0,-drop,0],.00154,"796850",ROPE,m=6)
        b.ring([0,-drop,0],.0125,.0024,GILT,BRASS,m=14,minor=5,ori=rx(pi/2))
        with b.at([0,-drop-.092*tall,0]):
            if i%8==4:temari(b,[0,size*.93,0],size,"52847a",i)
            else:
                if i%4==0:
                    profile=[(0,size*1.116),(.01,size),(size*.831,size*.884),(size*1.117,size*.719),
                             (size*1.211,size*.272),(size*1.232,.003)]
                else:profile=[(0,size*.659),(.016,size*.913),(.033,size),(.062,size*.831),(.077,size*.518),(.084,.002)]
                b.lathe(O,profile,tint,BRASS if i%4==0 else PORCELAIN,m=16)
                b.ring(O,profile[0][1],.0028,GILT,BRASS,m=19,minor=4)
                for a in np.arange(0,tau,pi/3):
                    b.ellipsoid([size*.911*sin(a),.033,size*.911*cos(a)],[.007,.009,.006],"ece1b8",GLAZE,6,4)
            # Shared phase and displacement weights keep the ribbon attached to the clapper.
            phase=rnd()
            def strip(x0,x1,d0,d1,c,extra=.0):
                z=-.004+extra
                t=np.linspace(d0,d1,7)
                p=np.stack([np.column_stack([t*0+x,t*-tall,t*t*.139+z]) for x in [x0,x1]])
                b.grid(p,c,87,uv=np.broadcast_to([phase,0],(2,7,2)),extra=np.tile(t/.311,2))
            strip(-.0014,.0014,0,.129,"695337")
            strip(-.022,.022,.114,.31,choose([IVORY,tint,"efce95","efadb0","8cb6c2"]))
            for y in [.142,.171,.194,.208,.24,.257]:
                strip(-.008,.008,y,y+.0076,tint,.0025)


def fushin():
    b=location("fushin","てらまちや　風心庵",[-.668,1.742,-.615,.079,0],fov=61)
    w,d,h=6.633,9.876,3.045
    interior(b,w,d,h,wall="e8decd",wood="654334",floor="mat",lights=None,planks="ab805b",
             ceiling="825b41",front=False)
    # A sunken seating area, a small second parlour and the chime wall.
    for z in [-3.735,-1.717,.08,2.244,4.117]:
        b.box([0,h-.216,z],[w,.257,.142],"4c3024",WOOD)
        for x in [-2.443,1.629]:
            b.light([x,2.535,z],4.261,"ffe1b0",.571)
            b.rod([x,h-.461,z],[x,h-.227,z],.043,"694329",METAL,m=14,cap=True)
            b.ellipsoid([x,h-.466,z],[.047,.071,.047],"fff1c4",MILK,12,9)
    for s in TWO:
        rectall(b,s*2.137,-2.434,2.294,.108,0,h,"ad3d35",60)
        for j in range(2):
            screen(b,[s*(1.596+j*1.101),1.114,-2.349],1.09,2.219,frame="674532",dx=1.312,dy=1.017)
            b.box([s*(1.596+j*1.101),1.096,-2.299],[1.025,2.123,.099],"dbd2ba",WASHI)
            b.rod([s*(1.202+j*1.134),.923,-2.251],[s*(1.202+j*1.134),.923,-2.21],.036,DARK,METAL,m=14,cap=True)
    for x in [-2.881,-2.422,-1.691,-.851,.019,.957,1.794,2.662]:
        b.rod([x,2.723,-2.234],[x,2.723,4.138],.013,"887355",METAL,m=8)
        for i in range(12):
            if rnd()<.72:furin(b,[x,2.724,-1.927+i*.531],i,1.257)
    with b.at([3.172,.035,.909],-pi/2):
        b.box([0,1.494,-.113],[5.871,2.806,.168],"e6ded2",60)
        for i in range(4):
            h1=.958+i*.539
            b.rod([-2.872,h1,.19],[2.871,h1,.19],.014,"d3ab6f",METAL,m=10)
            for j in range(21):
                furin(b,[-2.719+j*.272,h1,.19],i*21+j,.873)
        rectall(b,0,.282,5.657,.548,.002,.427,"ddba88",WOOD)
    table(b,[.519,0,.655],2.49,1.051,.716,"d29851")
    for s in TWO:
        for j in [-1,0,1]:
            stool(b,[.515+j*.733,0,.658+s*.803],.416,.392,.43,OAK,"cabd9e",False)
    with b.at([-2.523,0,.424],pi*.5):
        table(b,O,2.5,.776,.359,"744936")
        for j in range(3):
            b.box([.774*(j-1),.046,.71],[.573,.092,.541],"3d6579",SILK,bevel=.039)
            matcha(b,[.747*(j-1),.365,.129])
    hanging_art(b,[-.141,1.441,-4.777],1.071,1.635,"e0d8bd","maple")
    for i in range(8):
        b.box([-2.975+i*.18,.166+i*.288,-4.168],[.201,.11,.839],"77482d",WOOD)
    b.beam([-3.087,.059,-3.682],[-1.5,2.684,-3.682],.123,.127,DARK,WOOD)
    b.barrier(-2.33,-4.161,1.929,1.246)
    shopfront(b,w,d,h,"風心庵","4e3730",None,1.323,shift=1.973,glass=1,lantern=False,sign=False)
    with b.at([0,h,.5*d]):
        b.box([0,1.101,-1.651],[w,2.263,3.29],"d6c4a9",60)
        for i in range(6):screen(b,[(i-2.5)*1.072,1.228,0],1.062,1.579,"453127","b2b293",.353,.258,True)
        b.box([0,.431,0],[w,.11,.306],DARK,WOOD)
        kawara(b,0,2.364,0,w+.212,.85,.253)
    with b.at([1.073,1.33,5.024]):
        b.box(O,[.314,1.657,.154],"41342a",WOOD)
        b.label([0,0,.088],.192,1.144,"風心庵",GILT,ts="brush",vertical=True)
    lane(b,w,d,h,22.773,5.306,"sumi",True)
    points(b,wall=[1.693,-.696,-1.875,.045,0],chimes=[-.262,-.984,-.797,.438,0],
           entry=[.321,8.928,-.051,.17,-.044],rear=[0,-3.782,2.909,-.073,0])
    return b
