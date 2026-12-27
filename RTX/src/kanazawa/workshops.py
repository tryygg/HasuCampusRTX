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


def _kimono_fold(b,base):
    """Layered lapels and a shaped obi. The bow is visible behind the hanging rail."""
    rng=detail_rng(b,"obi")
    obi=col(base,rng.choice(["e6be6f","d4a378","9e5b56","526b73"]),.78)
    edge=col(obi,IVORY,.486)
    for s in TWO:
        # The two layers cross left over right and disappear below the sash.
        t=np.linspace(0,1,10)
        x=s*(.135-.037*t-.218*t*t)
        y=1.958-.611*t
        z=.046+.012*t+.011*(s<0)+.013*np.sin(pi*t)
        for j,(w,c) in enumerate([(.043,"ede3d2"),(.036,col(base,IVORY,.32)),(.024,base)]):
            rows=[]
            for side in [-1,0,1]:
                rows.append(np.stack([x+side*w+s*.012*j,y+.023*side*s*t,
                                      z+.005*j+.004*(1-abs(side))],-1))
            b.grid(rows,c,SILK,n=Z)
        b.rod([s*.758,1.941,.046],[s*.76,1.26,.039],.0048,edge,SILK,m=6)
        b.rod([s*.363,1.249,.031],[s*.755,1.253,.039],.0048,edge,SILK,m=6)
        b.box([s*.913,.034,0],[.136,.048,.601],"512e26",WOOD,bevel=.005)
    x=np.linspace(-.368,.368,18)
    rise=.019*np.cos(x*5.457)
    rows=[np.stack([x,rise+h,z+.006*np.sin(x*17)],1) for h,z in [
          (1.151,-.038),(1.137,.038),(1.146,.071),(1.173,.08),
          (1.328,.078),(1.367,.086),(1.391,.069),(1.385,-.037),(1.151,-.038)]]
    b.grid(rows[::-1],obi,SILK)
    for s in [0,-1]:
        b.add(A(rows)[:-1,s],[[0,i,i+1]for i in range(1,7)],C(obi,.811),CLOTH,-X if s==0 else X)
    for y in [1.168,1.343]:
        b.grid([np.stack([x,rise+h,.087+.006*np.sin(x*17)],1)for h in [y+.013,y]],edge,SILK,n=Z)
    b.tube(np.stack([x,rise+1.262,.085+.006*np.sin(x*17)],1),.008,"ae7840",ROPE,m=8)
    with b.at([.006,1.277,.098],rx(pi/2)):
        b.ring(O,.027,.006,"dbb775",ROPE,24,4)
        b.rod([0,0,0],[0,.013,0],.017,"a45843",GLAZE,m=24,cap=True)
    for s in TWO:
        rows=[]
        a=np.linspace(0,tau,15)
        for t in np.linspace(0,1,7):
            h=.042+t*.088
            rows.append(np.stack([s*(.008+.196*t+.018*t*np.cos(a)),1.263+h*np.sin(a),
                                  -.077-.031*t+(.027+.035*t)*np.cos(a)],1))
        b.grid(rows,obi,SILK,smoothx=True)
        b.grid(A(rows[-2:])+[0,.001,-.001],edge,SILK,smoothx=True)
        b.grid([[[s*.033,1.259,-.071],[s*.106,1.259,-.075]],
                [[s*.082,1.066,-.097],[s*.199,1.034,-.099]]],C(obi,.92),SILK,n=-Z)
    b.box([0,1.272,-.081],[.097,.139,.134],C(obi,.875),SILK,bevel=.018)


def _dye_tools(b,stage):
    """Folded wiping cloth, paper instruction slip and a slotted two-brush rest."""
    for i in range(3):
        b.box([-.289,.006+i*.003,.21],[.153,.003,.082],C("d9d8c4",1+i*.032),CLOTH,a=.008*i)
        b.box([-.289,.008+i*.002,.249],[.148,.002,.004],"ada98d",SILK)
    b.box([-.294,.006,-.214],[.155,.003,.075],"ece3c5",PAPER)
    b.label([-.294,.009,-.214],.126,.029,["糊　置","彩　色","水　洗"][stage],"65402d",rx(-pi/2),ts="sans")
    # Tabs carry small colour references at the edge of each mixing tray.
    for i in range(5):
        b.box([-.352+.029*i,.013,.195],[.021,.003,.019],DYESTUFFS[i],SILK)
    if stage!=2:
        # The inner ring remains below the dyed textile. Box stitching marks
        # the attachment of the handle where the blank extends beyond the hoop.
        for q in TWO:
            x=-.057+q*.064
            b.box([x,.015,-.149],[.026,.002,.033],"dec69f",SILK)
            for s in TWO:
                b.box([x+s*.009,.017,-.15],[.002,.002,.026],"b4926a",CLOTH)
    b.box([.305,.009,.089],[.048,.009,.026],"789699",PORCELAIN,bevel=.003)
    for q in TWO:
        b.box([.305+.017*q,.013,.089],[.009,.012,.026],"6f9092",PORCELAIN,bevel=.003)


def _yuzen_exhibit(b):
    # The bureau and the swatch rails are built along the old print wall.
    # The display/glass cabinets are based on the hall's permanent gallery.
    b.barrier(0,7.697,13.594,.684)
    for i,t in enumerate(["図　案","糊　置","彩　色","地　染","水　洗"]):
        x=(i-2)*2.494
        with b.at([x,0,7.644],pi):
            b.box([0,.236,0],[2.294,.463,.241],"80543b",WOOD,bevel=.008)
            b.box([0,.463,.029],[2.34,.045,.311],"b48356",WOOD,bevel=.005)
            _sample_card(b,[0,.617,.132],1.429,.247,t,i)
            for s in TWO:
                b.box([s*1.044,1.667,-.082],[.034,2.291,.038],"ceaf78",BRASS)
    for s in TWO:
        for z in [2.931,5.578]:
            # Glass hoods on the two outer display islands. Retain access
            # to the central flower vase with a split along the short edge.
            with b.at([s*2.97,.824,z]):
                for u in TWO:
                    for t in TWO:
                        b.rod([u*1.463,.006,t*.542],[u*1.463,.244,t*.542],.012,
                              "aa8e60",BRASS,m=24)
                    b.box([0,.231,u*.542],[2.951,.018,.023],"95754a",BRASS,bevel=.004)
                    facing(b,[0,.112,u*.542],2.911,.224,"c7dcdf")
                    b.box([u*.814,.238,0],[1.334,.009,1.074],"cde3e1",GLASS)
                    for k in range(4):
                        x=u*.356+(k-1.5)*.661
                        b.box([x,-.042,u*.608],[.22,.077,.014],"e3d4b2",WASHI)
                        b.label([x,-.04,u*.617],.172,.043,
                                ["友禅染","手ぬぐい","手染め","小　物"][k],SUMI,0 if u>0 else pi,ts="serif")
        b.box([s*6.498,.064,4.182],[.421,.108,6.476],"77503a",WOOD)
        b.box([s*6.481,1.89,4.182],[.485,.058,6.511],"8d673f",WOOD,bevel=.007)
        for z in [1.071,4.185,7.211]:
            for q in TWO:
                b.rod([s*6.413,1.893,z+q*.342],[s*6.423,2.232,z+q*.342],.018,"906539",BRASS,m=16)
            b.box([s*6.389,2.189,z],[.085,.46,1.111],"845639",WOOD,bevel=.007)
            b.label([s*6.342,2.189,z],.959,.182,
                    "加賀五彩" if z<2 else "加賀友禅","ffedd8",-s*pi/2,ts="brush")


    for i,text in enumerate(["臙脂","黄土","加賀友禅","藍","五彩"]):
        x=(i-2)*2.414
        with b.at([x,0,-7.851]):
            b.box([0,2.574,.008],[2.297,.448,.127],"976f4f",WOOD,bevel=.009)
            b.box([0,2.574,.076],[2.203,.391,.026],"e8d9b5",WASHI)
            b.label([0,2.574,.094],1.339,.206,text,"68503a",ts="brush")
            b.box([0,.172,1.327],[1.974,.041,.017],"be9155",BRASS,bevel=.004)
    for s in TWO:
        b.box([s*5.691,2.82,-2.824],[.144,.128,6.735],"8e6749",WOOD,bevel=.008)
        b.box([s*5.69,2.761,-2.824],[.088,.022,6.628],"ffe5b5",MILK)
        for z in [-5.96,-2.82,.31]:
            b.rod([s*5.69,2.841,z],[s*5.69,3.263,z],.016,"7f705a",BRASS,m=16)


def robe(b,p,base,flowers=BLOOMS,a=0):
    with b.at(p,a):
        radial=24 if b.key in ("yuzen","akaneya","kurumi") else 14
        for s in TWO:
            b.box([s*.913,1.075,0],[.052,2.123,.051],LACQUER,URUSHI)
            b.box([s*.913,.044,.004],[.105,.088,.587],LACQUER,URUSHI,bevel=.011)
            for y in [.269,1.678,2.026]:
                b.box([s*.913,y,0],[.053,.018,.055],GILT,BRASS)
            b.rod([s*.953,1.938,0],[s*.993,1.938,0],.032,GILT,BRASS,m=radial,cap=True)
        b.rod([-.968,1.938,0],[.968,1.938,0],.022,LACQUER,URUSHI,m=radial)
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
                           col(base,IVORY,.094),SILK,n=(Y if i==0 else -Y) if b.key in ("yuzen","akaneya","kurumi") else None)
                for i in range(5):
                    medallion(b,[s*(.374+U(0,.163)),.024,U(1.579,1.665)],U(.025,.05),choose(flowers),7)
                b.tube([[s*.002,.026,1.703],[s*.35,.026,1.704],[s*.602,.026,1.686]],.005,GILT,BRASS,m=6)
        if b.key in ("yuzen","akaneya","kurumi"):
            _kimono_fold(b,base)
        b.barrier(0,0,2.022,.781)


def hoop_clamp(b,p):
    with b.at(p):
        for s in TWO:
            b.box([s*.012,0,0],[.008,.016,.021],"b48847",BRASS,bevel=.002)
            b.rod([s*.012,.003,-.013],[s*.012,.003,.002],.0057,"bc9858",BRASS,m=16,cap=True)
            b.ellipsoid([.025,.004+s*.006,-.008],[.004,.006,.003],"ccaa69",BRASS,12,6,rz(-s*.619))
        b.rod([-.023,.003,-.009],[.029,.003,-.009],.0025,"caa674",BRASS,m=16,cap=True)
        for x in np.linspace(-.01,.009,6):
            b.ring([x,.003,-.009],.0025,.00054,"825833",BRASS,12,4,rz(pi/2))


def tweezers(b,p,angle=.094):
    with b.at(p,angle):
        for s in TWO:
            b.beam([s*.002,.003,-.081],[s*.011,.004,.054],.004,.006,"ce9e59",WOOD,bevel=.001)
            b.beam([s*.011,.004,.053],[s*.008,.002,.089],.003,.005,"e2bf82",WOOD,bevel=.001)
        b.box([0,.004,-.071],[.011,.009,.016],"75482b",WOOD,bevel=.002)


def pigment_dish(b,p,c):
    with b.at(p):
        b.lathe(O,[(-.004,.017),(.003,.022),(.006,.021),(.006,.018),(.004,.017),(-.002,.014),
                   (-.002,0)],"ece6dd",PORCELAIN,24)
        b.lathe(O,[(.004,.0173),(.0032,.0156),(.0025,.012),(.0024,0)],c,GLAZE,24)
        hoop(b,.015,.0034,.00056,col(c,IVORY,.52),GLAZE,11,.169,1.616)


def dye_kit(b,p,stage,a=0):
    with b.at(p,a):
        b.box([0,.002,0],[.772,.004,.562],"f4f2ec",WASHI)
        if stage==2:
            b.box([0,.011,0],[.424,.021,.366],"fcf9f1",GLAZE,bevel=.009)
            for s in TWO:
                for t in [0,pi/2]:
                    with b.at(O,t):b.box([0,.054,s*(.175+.028*(t>0))],[.406-.055*(t>0),.079,.012],"f4ede5",GLAZE,bevel=.0044)
            b.box([0,.063,0],[.397,.001,.34],"b5dddf",GLASS)
            b.box([0,.027,0],[.315,.01,.321],"f7f3ec",SILK)
            dye_flower(b,[0,.035,.012],.094)
            for i in range(4):
                hoop(b,.079+.018*i,.064,.00069,"c6dddf",GLASS,17,.614*i,1.283+.473*i)
        else:
            b.box([-.051,.009,.016],[.319,.01,.381],"f5e6c6",SILK,bevel=.0037)
            b.tube([[-.126,.009,-.174],[-.148,.009,-.247],[-.011,.009,-.257],[.014,.009,-.174]],
                   .008,"ddcda8",SILK,8,5)
            b.rod([-.047,.015,.033],[-.047,.034,.033],.127,IVORY,SILK,m=60,cap=True)
            b.ring([-.047,.034,.033],.131,.0059,PINE,WOOD,m=66)
            b.ring([-.047,.023,.033],.131,.0052,OAK,WOOD,m=56,minor=5)
            hoop_clamp(b,[-.047,.034,-.104])
            dye_flower(b,[-.047,.036,.033],.087,stage==0)
            tweezers(b,[.162,.005,.051])
        palette=["b62474","efbf36","159746","9f233e","e75e29","145351","532e75","202973","417292","752f5e","244581","1d2639"]
        for i in range(2):
            with b.at([-.29,.006,i*.166-.079],U(-.064,.026)):
                b.box([0,.009,0],[.157,.017,.12],"b1b4b0",METAL,bevel=.007)
                for j in range(6):
                    pigment_dish(b,[(j%3-1)*.046,.019,(j//3-.5)*.053],palette[6*i+j])
        for i in range(2):
            with b.at([.251+.049*i,.004,.089],-.111+.047*i):
                brush_tool(b,[0,.009*i,0],.231-.032*i,palette[(stage+i*3)%12],i==0)
        _dye_tools(b,stage)
        # Preserve legacy random draws from the discarded opaque foam surface.
        for _ in range(18*3):rnd()
        with b.at([.288,.004,-.153]):
            matcha(b,O,"b8a08c",.051,None)
            b.lathe(O,[(.023,.028),(.051,.046),(.053,.046),(.052,.04),(.0518,0)],"8cb0bd",GLASS,32)
            for i in range(3):
                hoop(b,.019+i*.008,.052,.00072,"bbd6d8",GLAZE,13,.724+i*.7,2.241+i*.93)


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
        b.barrier(s*3.925,.509,.88,.972)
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
            for t in TWO:
                with b.at([s*3.642,0,z+t*.401],s*pi/2):
                    stool(b,O,c=OAK,hit=False)
                    b.barrier(0,.022,.588,.649)
        b.box([s*2.47,.731,-2.874],[1.588,.066,.297],PINE,WOOD,bevel=.009)
        b.box([s*2.47,.765,-2.874],[1.591,.021,.286],"eee9e6",CLOTH)
        b.barrier(s*2.487,-2.948,1.771,3.623)
        table(b,[s*1.618,0,-.581],3.162,.962,.759,PINE)
        # White-coated work tables.
        for x,z,w,d in [(s*2.47,-3.824,1.588,1.603),(s*2.47,-1.924,1.588,1.603),(s*1.618,-.581,3.162,.962)]:
            b.box([x,.765,z],[w+.009,.023,d+.018],"eee9e6",CLOTH)
        for i in range(3):
            for j in TWO:dye_kit(b,[s*(2.48+.362*j),.779,-4.226+i*1.116],(j+i+3)%3,s*pi*.5)
            with b.at([s*(1.039+i*.851),0,.325]):
                stool(b,O,c=OAK,hit=False)
                b.barrier(0,.029,.572,.654)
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
    _yuzen_exhibit(b)
    b.metadata["routes"]=[[0,[[.12,1.923],[4.692,1.873],[4.705,-5.292],[.296,-4.85],[3.881,-5.373],[4.572,-4.819],
                              [4.72,1.691],[5.163,6.703],[0,6.863],[0,1.92]],0],
                          [0,[[.144,.545],[-.22,.579],[0,1.799],[-4.714,1.824],[-4.664,-5.414],
                              [-4.719,.091],[-5.283,3.648],[-4.953,6.697],[0,6.702]],0]]
    points(b,loom=[.296,-4.85,.125,-.133,0],lotus=[.144,.545,-.327,-.712,0],
           wash=[-.22,.579,.206,-.7,0],shop=[.12,1.923,2.652,-.188,0])
    return b


# Koya's two experiences: ko-ya.net/taiken.html and
# hot-ishikawa.jp/blog/detail_206.html (the five ingredients used in the visit).
def incense_bag(b,p,c,w=.048):
    with b.at(p,U(-.512,.653)):
        rng=detail_rng(b,"chirimen")
        cord=rng.choice(["b24435","e3b360","945378","587a72","c9ae74"])
        a,t=np.meshgrid(np.linspace(tau,0,49),np.linspace(0,1,23))
        r=w*np.interp(t,[0,.03,.16,.44,.56,.663,.736,.982,1],[.68,.956,1,.886,.466,.249,.276,.776,.741])
        r*=1+.096*np.cos(a*9+t*2.01)+.039*np.sin(a*17-t*.713)
        y=w*(t*2.54+np.maximum(0,t-.79)*.418*np.sin(7*a+t))
        pts=np.stack([r*np.sin(a),y,r*np.cos(a)*.836],2)
        b.grid(pts,c,SILK,smoothx=True,shade=.929+.089*np.cos(a*9+t*2.01))
        lip=pts[-1]
        inner=lip*[.904,.994,.904]
        b.grid([lip,inner,pts[-4]*[.866,1,.866],pts[-6]*[.614,1,.614]],
               col(c,IVORY,.254),SILK,smoothx=True)
        b.grid([pts[5]*[1.01,1,1.01],pts[6]*[1.01,1,1.01]],col(c,IVORY,.279),SILK,smoothx=True)
        b.rod([0,w*1.686,0],[0,w*1.839,0],w*.244,C(c,.644),CLOTH,m=24,cap=True)
        for j in range(3):
            b.ring([0,w*(1.661+.066*j),0],w*.301,.0022,cord,ROPE,m=24,minor=5)
        for s in TWO:
            v=[[0,1.763,.26],[s*.625,2.1,.37],[s*.844,1.897,.413],[0,1.753,.3],
               [s*.517,1.251,.647],[s*.831,.973,.791]]
            b.tube(A(v)*w,w*.037,cord,ROPE,8,5,cap=True)
            end=A(v[-1])*w
            with b.at(end,rz(s*.443)):
                b.lathe(O,[(-.009,.003),(-.008,.005),(.003,.005),(.005,.003)],"d8b66d",BRASS,24)
                for k in range(9):
                    angle=tau*k/9
                    b.rod([.003*sin(angle),-.006,.003*cos(angle)],
                          [.008*sin(angle),-w*(.508+.041*sin(k*2.26)),.009*cos(angle)],
                          .00156,col(cord,"e6c18c",.11*(k%3)),ROPE,s=.00112,m=6,cap=True)
        b.ellipsoid([0,w*1.756,w*.334],[.006,.006,.005],cord,ROPE,16,8)
        for i in range(5):
            angle=i*tau/5
            radius=w*(.97+.096*cos(angle*9+.552)+.039*sin(angle*17-.196))
            with b.at([radius*sin(angle),w*.727,radius*.836*cos(angle)],rot(angle)@rx(pi*.505)):
                medallion(b,O,w*.245,choose(["fcf5e5","b23d3b","cc7843","8d9849"]),5)


def _scent_chip(b,p,r,c,k,seed):
    """Anise pods, cinnamon bark, clove buds and pale camphor grains."""
    with b.at(p,seed):
        if k==3:
            for i in range(7):
                a=i*tau/7
                b.ellipsoid([.43*r*sin(a),0,.43*r*cos(a)],[r*.217,r*.192,r*.486],c,BARK,m=7,n=4,a=a)
        elif k==2:
            b.rod([0,0,-r*.82],[0,0,r*.51],r*.114,c,BARK,s=r*.207,m=7)
            b.ellipsoid([0,0,r*.491],[r*.35,r*.312,r*.377],C(c,.816),BARK,m=8,n=4)
        elif k==4:
            b.ellipsoid(O,[r*.53,r*.415,r*.62],c,STONE,m=8,n=4,a=rx(.634))
        else:
            b.box(O,[r*.419,.003,r*1.54],c,WOOD,a=rx(seed*.11))


def spice(b,p,j):
    with b.at(p):
        # Preserve the former scatter sequence for all other tabletop props.
        tint=choose(["6a3425","a0723b","b49574","61533b","493022","b08a56"])
        k=j%5
        material=["cca866","9a6041","674130","874027","eee8dc"][k]
        h=U(.043,.084)
        b.lathe(O,[(0,.026),(.004,.043),(.011,.046),(.092,.046),(.104,.041),(.11,.032),
                   (.119,.032),(.121,.036),(.129,.036),(.131,.033),(.131,.029),(.112,.029)],
                "d4e1e4",GLASS,m=36)
        hoop(b,.044,.007,.0025,"cddbd9",GLASS,32)
        b.rod([0,.008,0],[0,h-.005,0],.039,material,BARK if k!=4 else STONE,m=32,cap=True)
        for i in range(52):
            a=U(0,tau); t=U(.006,.039)
            y=h-U(.007,h-.007); cap=h+U(-.009,.005)
            rad=U(.0022,.0045)
            color=C(material)*U(.72,1.183)
            u=t*sin(a); v=t*cos(a)
            if i<14:
                _scent_chip(b,[u*.861,cap,v*.861],rad*2.173,color,k,a)
            elif k==4:
                b.ellipsoid([u,cap,v],[rad*.713,rad,rad],color,STONE,8,4)
            else:
                b.rod([u,y,v],[t*sin(a+.11),cap,t*cos(a+.11)],rad,col(color,tint,.142),BARK,m=6,cap=True)
        if j>=5 or k%2==0:
            b.lathe([0,.124,0],[(0,.027),(.007,.029),(.011,.039),(.019,.038),(.024,.013),(.031,.014),
                                (.035,.023),(.043,.024),(.05,.006)],"d2e6e2",GLASS,32)
            hoop(b,.036,.137,.0022,"dbe1d7",GLAZE,32)
            b.rod([0,.127,0],[0,.133,0],.032,"ad9764",METAL,m=24)
        else:
            with b.at([.001,h-.008,.009],rz(.197)):
                b.rod(O,[0,.154,0],.0029,"c5a26e",BRASS,m=24)
                b.rod([0,.116,0],[0,.167,0],.0041,["bc4e38","4f7a62"][k//2],URUSHI,m=24,cap=True)
            b.rod([.07,.001,0],[.07,.006,0],.03,"b7cfd0",GLASS,m=24,cap=True)
            b.rod([.07,.005,0],[.07,.023,0],.013,"a6c8c8",GLASS,m=24,cap=True)
        a=np.linspace(-.756,.756,16)
        b.grid([np.stack([.047*np.sin(a),a*0+y,.047*np.cos(a)],1) for y in [.073,.039]],"f5e9ce",PAPER)
        b.label([0,.056,.048],.049,.018,["白檀","桂皮","丁字","大茴香","基本香"][k],SUMI,ts="serif")


def fragrance(b,p):
    """Listening cup with a combed ash cone, silver-framed mica and a wood sliver."""
    with b.at(p):
        b.lathe(O,[(0,.031),(.006,.042),(.014,.043),(.017,.037),(.028,.054),(.046,.065),
                  (.079,.071),(.089,.07),(.093,.075),(.098,.074),(.101,.069),(.1,.063),
                  (.092,.061),(.073,.061),(.031,.044),(.027,0)],"f3e5ce",PORCELAIN,56)
        for y,r in [(.009,.043),(.031,.057),(.074,.071),(.092,.074)]:
            hoop(b,r,y,.0022,CINNABAR,PORCELAIN,44)
        hoop(b,.066,.101,.0017,"bf9351",BRASS,48)
        for i in range(16):
            with b.at(O,i*tau/16):
                for q in TWO:
                    b.beam([0,.034,.06],[q*.011,.069,.07],.0037,.003,"af3c36",GLAZE,up=Z)
                b.ellipsoid([0,.056,.068],[.005,.01,.002],"538478",GLAZE,m=12,n=5)
        b.lathe(O,[(.058,.06),(.08,.06),(.086,.054),(.097,.03),(.103,.017),(.103,.002)],
                "dcd4c8",PASTE,m=56)
        for j in range(36):
            with b.at(O,tau*j/36):
                b.rod([0,.102,.019],[0,.085,.056],.00083,"bcb5a6",PASTE,m=6)
        b.rod([0,.096,0],[0,.104,0],.0037,"625347",STONE,m=24,cap=True)
        with b.at([0,.104,0],.197):
            b.box(O,[.027,.0018,.027],"c3c8c5",METAL)
            b.box([0,.0014,0],[.023,.0012,.023],"e0ddcd",GLASS)
            for t in TWO:
                for q in [0,pi/2]:
                    with b.at(O,q):
                        b.box([t*.013,.001,0],[.0017,.0016,.027],"9aa79f",METAL)
            b.box([.004,.001,.014],[.009,.002,.005],"b5aba0",BRASS)
            b.box([0,.003,0],[.007,.002,.012],"895333",BARK,a=.218)
            b.box([.001,.004,-.002],[.003,.001,.006],"603422",WOOD,a=.218)


def _wood_case(b):
    # Three traditional aromatics on a fitted velvet lining with a hinged lid.
    w=.237;d=.207
    b.box([0,.009,0],[w,.018,d],"b7844f",WOOD,bevel=.004)
    b.box([0,.019,0],[w-.009,.004,d-.011],"704138",SILK)
    for q in TWO:
        b.box([q*.112,.029,0],[.012,.049,d],"c19262",WOOD,bevel=.003)
        b.box([0,.029,q*.098],[w,.049,.011],"d3a477",WOOD,bevel=.003)
        b.box([q*.036,.034,0],[.006,.031,d-.022],"b2865c",WOOD,bevel=.002)
        b.rod([.074*q-.021,.052,-.1],[.074*q+.021,.052,-.1],.0047,"a77d37",BRASS,m=16,cap=True)
    with b.at([0,.053,-.103],rx(.182)):
        b.box([0,.099,.013],[w,.194,.017],"b98857",WOOD,bevel=.004)
        b.box([0,.099,.023],[.22,.174,.008],"e0bd8b",WOOD)
        b.label([0,.124,.029],.147,.039,"香　木","674333",ts="serif")
        b.label([0,.064,.029],.161,.017,"加賀の薫香","754f32",ts="serif")
    rng=detail_rng(b,"incense grains")
    for k in range(3):
        for j in range(27):
            x=(k-1)*.071+rng.uniform(-.024,.024)
            z=rng.uniform(-.074,.074)
            tint=C(["69412d","9c6243","d6ae6d"][k],rng.uniform(.829,1.061))
            _scent_chip(b,[x,.027+.004*(j%3),z],rng.uniform(.009,.02),tint,k,rng.uniform(-3,3))


def _scent_tools(b):
    for i in range(4):
        x=-.244+i*.032
        tint=["b99666","8b7459","807464","82613c"][i]
        b.rod([x,.012,-.106],[x,.012,.107],.0027,tint,BRASS,m=24,cap=True)
        b.rod([x,.012,-.108],[x,.012,-.051],.0043,"563328",URUSHI,m=24,cap=True)
        if i==3:
            b.box([x,.012,.116],[.024,.003,.031],"b5a48c",BRASS,bevel=.001)
        elif i==2:
            b.ellipsoid([x,.011,.116],[.009,.004,.016],"b7a686",METAL,24,9,a=rx(.119))
        else:
            b.rod([x,.012,.103],[x,.012,.13],.0025,"968041",BRASS,s=.0009,m=24)
    for z in [-.051,.063]:
        b.box([-.196,.005,z],[.143,.009,.016],"ccaa6e",WOOD,bevel=.003)


def _scent_trays(b):
    """Lacquered fabric case and loose silk cords, behind the work in progress."""
    rng=detail_rng(b,"fabric and cords")
    for k in TWO:
        with b.at([.46*k,.001,0]):
            b.box([0,.009,0],[.759,.02,.22],"4f2a25",URUSHI,bevel=.007)
            b.box([0,.021,0],[.727,.012,.195],"9c4235",URUSHI,bevel=.004)
            for q in TWO:
                b.box([0,.037,.102*q],[.764,.069,.016],"6d302a",URUSHI,bevel=.005)
                b.box([.375*q,.037,0],[.016,.069,.203],"562a26",URUSHI,bevel=.005)
            if k==1:
                for i in range(7):
                    for j in range(2):
                        c=rng.choice(LINENS)
                        x=(i-3)*.099;z=(j-.5)*.092
                        foldedcloth(b,[x,.028,z],.089,.078,c,rng.uniform(-.081,.081))
                        for a in [-.027,.027]:
                            b.box([x+a,.058,z],[.024,.002,.024],col(c,GILT,.633),SILK,a=.78)
            else:
                for j,c in enumerate(["84436e","947b58","ee9c59","ab3945","87ab5c","6e7061"]):
                    for q in range(9):
                        x=np.linspace(-.317,.317,13)
                        a=.946*q+1.712*j
                        b.tube(np.stack([x,.048+.008*np.sin(x*17+a),
                                        (j-2.5)*.029+.009*np.cos(23*x+a)+.0016*(q-4)],1),
                               .00145,C(c,.946+.063*cos(a)),ROPE,6)
                    for s in TWO:
                        b.box([s*.177,.052,(j-2.5)*.029],[.016,.015,.022],"e5d3a4",WASHI,bevel=.003)


def _koya_cases(b):
    """Reserve bottles beneath the garden windows and colour samples on the dividers."""
    with b.at([2.65,.036,-5.445]):
        rectall(b,0,0,1.424,.447,.008,.564,"905939",WOOD,.009)
        for s in TWO:
            b.box([s*.647,.326,0],[.077,.6,.51],"674335",WOOD,bevel=.006)
            for j in range(3):
                x=s*.312
                y=.139+j*.163
                b.box([x,y,.221],[.601,.156,.037],"b98451",WOOD,bevel=.005)
                b.box([x,y,.243],[.551,.112,.014],"9f6c44",WOOD,bevel=.005)
                _clasp(b,x,y+.012,.251)
        b.box([0,.578,0],[1.466,.042,.532],"603b2e",WOOD,bevel=.007)
        b.box([0,.601,.042],[1.32,.004,.283],"b14b45",SILK)
        _label_stand(b,[0,.599,.205],"香原料",.237,.088)
        b.barrier(0,.038,1.66,.778)
    with b.at([-2.603,.033,-5.33]):
        # Folding screen at the end of the workshop, with a low paper lamp.
        table(b,[0,0,0],1.646,.56,.349,"6c4334")
        for j in range(4):
            with b.at([.37*(j-1.5),.93,-.043],(-1)**j*.313):
                hanging_art(b,O,.397,1.157,"d9b669","maple","664437")
                b.box([0,0,-.044],[.029,1.143,.049],"805437",WOOD)
        for q in TWO:
            x=q*.522
            b.rod([x,.349,.16],[x,.372,.16],.089,"563029",URUSHI,m=32,cap=True)
            b.lathe([x,.372,.16],[(0,.067),(.018,.086),(.169,.072),(.18,.068),(.182,.056)],
                    "ffe5b6",MILK,36)
            for y in [.374,.426,.498,.552]:
                with b.at([x,0,.16]):
                    hoop(b,.086-.013*((y-.374)/.178),y,.0034,"78543c",WOOD,32)
        _label_stand(b,[0,.349,.151],"香　屋",.312,.12)
    for s in TWO:
        # Both faces can be seen as the visitor circles between rooms.
        with b.at([s*2.708,0,.557]):
            b.barrier(0,.013,2.652,.682)
            for direction in TWO:
                with b.at([0,0,.166*direction],pi if direction<0 else 0):
                    for x in [-1.172,1.172]:
                        b.box([x,1.186,0],[.061,2.411,.062],"7d4c34",WOOD,bevel=.006)
                        b.rod([x,.965,.037],[x,1.096,.037],.013,"ab885a",BRASS,m=16,cap=True)
                        for y in [.965,1.096]:
                            b.rod([x,y,.028],[x,y,.046],.018,"997249",BRASS,m=16,cap=True)
                    for y in [.19,2.316]:
                        b.box([0,y,-.014],[2.421,.164,.068],"875334",WOOD,bevel=.007)
                    if direction<0:
                        b.box([0,1.292,-.052],[2.361,1.9,.089],"d7bd9e",WASHI)
                        for j,name in enumerate(["生地選び","香りの調合","袋詰め"] if s>0 else ["香を聞く","香木","香道具"]):
                            with b.at([.715*(j-1),1.492,.015]):
                                b.box(O,[.613,.968,.043],"724739",WOOD,bevel=.006)
                                b.box([0,.017,.027],[.544,.884,.016],"f1e3c7",WASHI)
                                b.label([0,.317,.037],.471,.107,name,SUMI,ts="serif")
                                b.label([0,-.341,.037],.114,.092,"0"+str(j+1),CINNABAR,ts="serif")
                                with b.at([0,.007,.051],rx(pi/2)):
                                    medallion(b,O,.148,LINENS[(j+2*s)%7],6+j)
                    else:
                        _sample_card(b,[0,1.526,.043],.799,.455,
                                     "ちりめん" if s>0 else "匂い袋",0 if s>0 else 2,True)
                        for x in [-.29,.29]:
                            b.rod([x,1.744,.044],[x,2.311,.022],.004,"744a36",ROPE,m=6)
            b.box([0,2.597,-.05],[2.415,.423,.261],"805335",WOOD,bevel=.007)
            for j in range(11):
                x=(j-5)*.201
                b.box([x,2.603,.092],[.064,.382,.065],"a77b50",WOOD,bevel=.004)
        _rail_spots(b,[s*2.595,2.761,2.618],1.425,3,-.323)
    cash_counter(b,[2.209,0,1.827],1.5,.664,.908)
    b.barrier(2.209,1.727,1.806,1.151)
    # Cross supports and carved ridges make the display read as an incense branch.
    for j in range(7):
        a=.81+(j*.371)
        p=np.linspace(-.84,.858,26)
        r=.133-(p+.84)*.012+.002*np.sin(p*14+j)
        angle=a+.344*np.sin(p*5+j)
        b.tube(np.stack([p,.551+p*.014+r*np.sin(angle),-5.416-.009*p+r*np.cos(angle)],1),
               .0024,C("8e5d3c",1+.147*sin(j)),BARK,6)
    for q in TWO:
        for side in TWO:
            x=q*.563
            b.beam([x,.423,-5.413+side*.111],[x,.51,-5.413-side*.092],.064,.028,"72422e",WOOD,up=X,bevel=.004)
    b.barrier(0,-5.611,2.228,.79)
    b.box([0,.458,-5.104],[.3,.067,.021],"f2e5c7",WASHI,bevel=.003)
    b.label([0,.458,-5.091],.242,.042,"香　木",SUMI,ts="serif")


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
        with b.at([0,0,-.122]):
            table(b,[x,.035,-2.665],2.026,1.203,.526,"9e603f")
            for s in TWO:
                for j in TWO:
                    b.box([x+.476*s,.081,-2.665+.959*j],[.597,.088,.545],"7d3941",SILK,bevel=.042)
            b.box([x,.564,-2.743],[2.02,.014,.471],"824064",CLOTH)
            if x>0:
                with b.at([x,.562,-3.123]),detail_scope(b,"Koya silk selection"):
                    _scent_trays(b)
            else:
                for side in TWO:
                    with b.at([x+side*.466,.562,-3.132]):
                        b.box([0,.007,0],[.75,.014,.202],"a47652",WOOD,bevel=.005)
                        for j,name in enumerate(["白檀","桂皮","丁字","大茴香","基本香"]):
                            u=(j-2)*.144
                            _label_stand(b,[u,.014,-.063],name,.112,.052)
                            plate(b,[u,.014,.036],.056,.016,"a34834",URUSHI)
                            for k in range(5):
                                _scent_chip(b,[u+.03*sin(k*1.257),.025,.036+.026*cos(k*1.257)],.013,
                                            ["b07c45","9c6949","765033","824928","e1d3b1"][j],j,k*.86)
            for i in range(5):
                spice(b,[x+(i-2)*.19,.573,-2.829],i)
            for j in [5,6]:
                spice(b,[2.65+(.295 if x>0 else -.295)+(j-5.5)*.23,.64,-5.323],j)
            for j in TWO:
                u=x+j*.451
                b.box([u,.571,-2.284],[.648,.022,.326],"502c29",URUSHI,bevel=.01)
                for side in TWO:
                    for y,c in [(.581,"aa4e45"),(.586,"bc9551")]:
                        b.box([u+.32*side,y,-2.284],[.009,.005,.324],c,URUSHI)
                        b.box([u,y,-2.284+.159*side],[.643,.005,.009],c,URUSHI)
                if x<0:
                    fragrance(b,[u,.583,-2.256])
                    with b.at([u,.583,-2.284]):
                        _scent_tools(b)
                        with b.at([.193,0,0]):
                            _wood_case(b)
                else:
                    for i in range(3):
                        incense_bag(b,[u+.14*(i-1),.583,-2.229],choose(["b7534d","efe2ab","7673ac","d8894f"]))
                    for i in range(4):
                        foldedcloth(b,[u+.147*(i-1.5),.585,-2.381],.122,.091,choose(LINENS))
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
    with detail_scope(b,"香屋・庭"):
        _koya_cases(b)
    _front_linen(b,7.84,12.24,2.927,"香　屋","653e2d","ece2cd",1.723,1,"匂袋作り")
    _craft_lane(b,7.84,12.24,2.927,23.132,5.053,'shirahata')
    b.metadata["routes"]=[[-.044,[[-1.97,10.047],[0,8.19],[0,5.5],[-1.563,5.127],[-1.563,1.53],
                                    [0,1.358],[0,-4.62]],0],
                          [0,[[1.042,-1.581],[-1.091,-1.58],[0,-1.195],[0,-4.456],[1.87,-4.48],[3.012,-4.164]],0]]
    points(b,door=[-1.97,10.047,-.31,.066,-.044],bags=[1.042,-1.581,.137,-.964,0],incense=[-1.091,-1.58,.007,-.94,0],shop=[-2.459,5.407,-.635,-.199,0])
    return b


# The five shop scenes below keep their original camera poses, ceilings and
# random streams. Each new bench-top arrangement has its own placement seed.
def _craft_lane(b,w,d,h,length,depth,theme,city=False):
    lane(b,w,d,h,length,depth,theme,city)
    # The old aisle extended into the planted lantern bases and neighbouring
    # display ledges. Fit a low boundary rail to each side of the front garden.
    z=d*.5
    for s in TWO:
        u=s*(w*.5-.429)
        inner=w*.5-1.493
        if b.key=="fushin" and s==1:inner=2.109
        edge=w*.5+.481
        b.barrier(s*(edge+inner)*.5,z+.769,edge-inner,1.432)
        b.box([u,.021,z+.582],[.673,.097,.581],"857764",GRANITE,bevel=.019)
        for t in TWO:
            x=u+t*.424
            b.box([x,.104,z+.928],[.052,.295,.055],"654836",WOOD,bevel=.006)
            b.box([x,.246,z+.928],[.063,.033,.067],"887046",BRASS,bevel=.004)
        b.rod([u-.451,.189,z+.928],[u+.451,.189,z+.928],.019,"835132",WOOD,m=24,cap=True)
        width=length/2-w/2+.11
        x=s*(w/2+width/2-.01)
        # Additional return clearance is only needed along the adjacent facades.
        depth_adj={"katani":.806,"koya":.833,"akaneya":.704,"fushin":.661,"kurumi":.931,"toan":.84}[b.key]
        b.barrier(x,z+.511,width+.043,depth_adj)
        for i in range(3):
            u=s*(w*.5+(i+.592)*width/3)
            b.box([u,-.019,z+.61],[width*.319,.056,.206],"8e8a7e",GRANITE,bevel=.007)
        if b.key=='koya' and s<0:
            b.barrier(-8.264,z+.659,2.27,.762)
            b.barrier(-11.268,10.532,.562,.951)
            b.barrier(1.719,10.611,.767,.854)


def _front_linen(b,w,d,h,title,wood,color,opening,glass,caption):
    # Retain the dyed fabrics and leave the door high enough for the entire
    # player capsule. The hanging rod is carried by two brackets on the head.
    shopfront(b,w,d,h,title,wood,None,opening,glass=glass,lantern=False)
    with b.at([0,0,d*.5]):
        noren(b,[0,2.401,.229],opening+.096,.373,color,title.center(5, "　"),5,letter="433434" if b.key=="koya" else IVORY,breeze=.39)
        for s in TWO:
            x=s*(opening*.5+.076)
            b.beam([x,2.314,.066],[x,2.407,.235],.039,.041,wood,WOOD,up=X,bevel=.005)
            b.ring([x,2.412,.229],.026,.006,"ac8d4c",BRASS,24,5,rz(pi/2))
        with detail_scope(b,"welcome"):
            shop_props(b,[0,-.041,.588],text=caption)


def _label_stand(b,p,title,w=.18,h=.059,ink=SUMI):
    """Folded paper tent card readable on both approaches."""
    with b.at(p):
        b.box([0,.004,0],[w+.009,.008,h*.774],"7d5133",WOOD,bevel=.002)
        for side in TWO:
            with b.at([0,.007+h*.468,side*.178*h],rot(0 if side==1 else pi)@rx(-.354)):
                b.box(O,[w,h,.004],"ede3c4",WASHI)
                b.label([0,0,.0028],w*.856,h*.569,title,ink,ts='sans')


def _rail_spots(b,p,width,n,pitch=-.524):
    with b.at(p):
        b.box(O,[width,.046,.056],"584a43",METAL,bevel=.005)
        for x in np.linspace(-width*.429,width*.429,n):
            b.rod([x,-.117,0],[x,0,0],.013,"756863",METAL,m=16)
            with b.at([x,-.149,0],rx(pitch)):
                b.lathe(O,[(-.094,.059),(-.089,.066),(.032,.062),(.056,.043),(.056,.004)],
                        "554943",METAL,24)
                b.rod([0,-.097,0],[0,-.092,0],.051,"ffefd7",MILK,m=24,cap=True)
                b.ring([0,-.095,0],.055,.005,"9e8d75",METAL,24,4)


def _clasp(b,x,h,z):
    b.box([x,h,z],[.042,.043,.011],"ac874f",BRASS,bevel=.003)
    b.rod([x,h,z+.003],[x,h,z+.023],.009,"74563c",BRASS,m=16,cap=True)
    b.ring([x,h-.023,z+.023],.025,.0037,"a78a5b",BRASS,24,5,rx(pi/2))


def _sample_card(b,p,w,h,caption,idx,linen=False):
    """Five dyed swatches, layered like the sample strips in both workshops."""
    with b.at(p):
        b.box(O,[w,h,.026],"8b623c",WOOD,bevel=.005)
        b.box([0,0,.017],[w-.032,h-.031,.011],"ebdcbb",WASHI)
        b.label([0,.291*h,.026],w*.78,h*.177,caption,"514333",ts='serif')
        colors=LINENS if linen else DYESTUFFS
        for j in range(5):
            x=(j-2)*w*.17; shade=colors[(j+idx)%len(colors)]
            b.box([x,-h*.107,.027],[w*.146,h*.418,.007],shade,SILK,a=rz(.019*sin(j*4.591)))
            b.box([x,-h*.18,.032],[w*.136,h*.26,.005],col(shade,IVORY,.29),SILK)
            b.box([x,-h*.247,.035],[w*.134,h*.129,.003],col(shade,IVORY,.56),SILK)
            b.rod([x,.041*h,.031],[x,.041*h,.038],.0048,"947548",BRASS,m=10,cap=True)


def _foil_leaf(b,p,r,angle,c):
    """Thin tapered leaf with a creased midrib and a hammered foil highlight."""
    with b.at(p,angle):
        t=np.linspace(0,1,12)
        width=np.sin(t*pi)**.822*r*.44
        rows=[]
        for s in [-1,0,1]:
            rows.append(np.column_stack([r*.094*t+width*s,
                        (.0004+.0011*(1-abs(s)))*np.sin(pi*t),r*t]))
        b.grid(rows,c,BRASS,n=Y,shade=np.repeat([.816,1.158,.956],len(t)))
        b.rod([.0005,.0004,.04*r],[.093*r,.00055,.94*r],.00052,"efd579",BRASS,m=6)


def _gilding_station(b,started):
    local=detail_rng(b,"leaf tools")
    # Adhesive jar and a screw cap carrying a flat, amber-stained brush.
    with b.at([.147,.001,-.107]):
        b.lathe(O,[(0,.022),(.004,.028),(.043,.028),(.048,.024),(.051,.021),
                   (.062,.021),(.062,.017),(.048,.017)],"bbc3b8",GLAZE,32)
        hoop(b,.027,.005,.0014,"ced9cf",GLAZE,32)
        for h in [.055,.059]:
            hoop(b,.021,h,.0014,"afad94",METAL,32)
        b.rod([0,.043,0],[0,.052,0],.017,"dcb471",PASTE,m=32,cap=True)
        a=np.linspace(-1.091,1.091,26)
        b.grid([np.stack([.0288*np.sin(a),a*0+y,.0288*np.cos(a)],1) for y in [.035,.011]],
               "efdfbf",PAPER,smoothx=False)
        b.label([0,.023,.03],.035,.014,"接着剤","804538",ts="sans")
        with b.at([.069,0,-.003],rz(.023)):
            b.lathe(O,[(0,.025),(.004,.027),(.016,.027),(.02,.024),(.02,.006)],"79423a",URUSHI,32)
            for j in range(20):
                u=tau*j/20
                b.rod([.027*sin(u),.003,.027*cos(u)],[.027*sin(u),.016,.027*cos(u)],.001,
                      "a05d44",METAL,m=6)
            b.rod([0,.018,0],[0,.064,0],.0038,"d5c3a3",GLAZE,m=24)
            b.rod([0,.057,0],[0,.076,0],.0051,"bb925f",BRASS,m=24)
            b.lathe(O,[(.071,.004),(.08,.005),(.088,.006),(.09,.0055),(.091,.001)],
                    "bd9256",CLOTH,24,scale=(1.41,.677))
    # Cotton tampers set into a shallow porcelain saucer.
    with b.at([-.173,.001,.144],local.uniform(-.17,.17)):
        b.lathe(O,[(0,.028),(.004,.045),(.012,.054),(.014,.052),(.006,.034),(.006,.001)],"d4c7ae",PORCELAIN,36)
        for j in range(3):
            a=tau*j/3+.246
            b.ellipsoid([.019*sin(a),.022,.019*cos(a)],[.018,.017,.019],
                        C("f6efe0",.975+.016*j),CLOTH,24,10)
        hoop(b,.051,.013,.0013,"8a705a",PORCELAIN,32)
    # Slivers of leaf on the tissue, not a duplicate of the finished design.
    for i in range(7):
        px=-.186+local.uniform(-.073,.072); pz=local.uniform(-.128,-.076)
        b.box([px,.002,pz],[local.uniform(.004,.019),.0014,.005],"d5a445",BRASS,
              a=local.uniform(-.834,1.05))
    if started:
        for j in range(5):
            with b.at([0,.0197,0],j*tau/5+.23):
                _foil_leaf(b,[.028,0,.027],.022,.09,"dfac48")
                _foil_leaf(b,[.032,.0005,.038],.025,.456,"f0c75b")
                hoop(b,.075,.0001,.00084,"dead42",BRASS,18,-.138,.357)
        for j in range(2):
            _foil_leaf(b,[-.015,.0161,.13+j*.031],.025,1.122,"e0b14f")
    else:
        # Turn up the corner of the peel-off stencil.
        t=np.linspace(0,1,9)
        b.grid([np.stack([.04+.023*t,.019+.016*t*t,t*0+z],1)for z in [-.054,-.029]],
               "ede2c8",WASHI)


def _foil_cases(b):
    # The shop's gold demonstration rack has a clear upper shelf held on
    # four timber feet. Behind it, standing frames read from either aisle.
    for q in TWO:
        for s in TWO:
            b.rod([q*1.884,.798,3.034+s*.228],[q*1.884,1.377,3.034+s*.228],.023,"9d6838",WOOD,m=24)
            for y in [.821,1.328]:
                b.rod([q*1.884,y,3.034+s*.228],[q*1.884,y+.038,3.034+s*.228],.034,"cbb065",BRASS,m=24)
    b.box([0,1.36,3.034],[4.086,.016,.593],"d5e0e4",GLASS,bevel=.005)
    for i in range(7):
        x=(i-3)*.517; c=["342929","992b20","50312e","311f22"][i%4]
        with b.at([x,1.37,3.018],.065*sin(i*2.71)):
            if i%3==0:
                b.lathe(O,[(0,.041),(.013,.042),(.017,.038),(.058,.084),(.091,.088),
                           (.095,.085),(.084,.079),(.052,.073),(.028,.022),(.028,.0)],
                        c,URUSHI,m=36)
                hoop(b,.085,.094,.0022,GILT,BRASS,36)
                for j in range(7):
                    with b.at(O,j*tau/7):
                        _foil_leaf(b,[0,.06,.083],.013,j*.297,"d8a741")
            elif i%3==1:
                b.box([0,.053,0],[.244,.101,.174],c,URUSHI,bevel=.009)
                b.box([0,.104,0],[.248,.009,.177],"c69748",BRASS,bevel=.003)
                b.box([0,.124,0],[.245,.037,.175],c,URUSHI,bevel=.008)
                medallion(b,[0,.144,0],.057,"e9c75f",8,BRASS)
            else:
                for j in TWO:
                    with b.at([j*.068,.001,0]):
                        b.lathe(O,[(0,.034),(.006,.043),(.083,.054),(.091,.049),(.091,.045),
                                   (.013,.035),(.013,0)],"d6ac55" if j<0 else c,BRASS if j<0 else URUSHI,m=32)
                        hoop(b,.05,.09,.0016,GILT,BRASS,32)
            _label_stand(b,[0,0,.197],["金箔椀","小　箱","金箔盃"][i%3],.166,.055)
    for i in range(6):
        x=(i-2.5)*.576
        b.box([x,.826,3.113],[.242,.036,.213],"815336",WOOD,bevel=.006)
        b.box([x,.999,3.015],[.054,.347,.047],"754729",WOOD,a=rx(.396),bevel=.005)
    # A tiled gold-leaf panel and red track lights on the garden side.
    _rail_spots(b,[0,3.004,-4.677],6.047,5,.557)
    for s in TWO:
        with b.at([3.764*s,.001,-5.705]):
            b.box([0,1.514,0],[1.109,3.023,.132],"982a21",60)
            for y in [.757,1.122,1.487]:
                b.box([0,y,.146],[.982,.041,.255],"78452a",WOOD,bevel=.006)
                for j in range(4):
                    u=(j-1.5)*.221
                    c=["9d3530","c99942","5f352d","352e2c"][(j+int(y*5))%4]
                    b.lathe([u,y+.021,.159],[(0,.044),(.023,.059),(.086,.067),(.182,.046),
                            (.201,.023),(.226,.022),(.228,.014),(.187,.012)],c,URUSHI,24)
                    b.ring([u,y+.117,.159],.065,.0037,"dfb857",BRASS,24,5)
            b.label([0,2.109,.072],.778,.148,"金箔工芸",IVORY,ts="serif")
        b.barrier(s*4.296,-2.885,.315,5.682)
        with b.at([s*2.709,0,.765],pi):
            for t in TWO:
                b.box([1.685*t,1.481,.098],[.066,2.961,.036],"815339",WOOD,bevel=.005)
            for y in [.716,2.167]:
                b.box([0,y,.102],[3.406,.063,.036],"936247",WOOD,bevel=.007)
            for i,text in enumerate(["型を選ぶ","箔をのせる","仕上げ"]):
                x=(i-1)*1.013
                with b.at([x,1.451,.089]):
                    b.box(O,[.869,1.093,.038],"643a28",WOOD,bevel=.007)
                    b.box([0,.001,.029],[.819,1.041,.023],"f0e4c8",WASHI)
                    b.label([0,.358,.043],.687,.094,text,"824434",ts="serif")
                    b.rod([0,-.044,.039],[0,-.044,.055],.264,"3b2823",URUSHI,m=36,cap=True)
                    with b.at([0,-.047,.057],rx(pi*.5)):
                        medallion(b,O,.199,["e8d7ab","c59545","f1d16c"][i],7,BRASS if i else PAPER)
                    b.label([0,-.431,.043],.289,.086,"０"+str(i+1),"ab6b33",ts="sans")
        b.barrier(s*2.706,.884,3.686,.651)
        b.barrier(s*.951,.843,.288,.476)
        b.barrier(s*2.937,.804,2.846,.683)
        with b.at([s*4.086,2.923,3.633],-s*pi/2):
            _rail_spots(b,O,5.27,4,-.411)
    b.barrier(0,-6.134,8.846,1.668)
    for x in [-1.499,1.499]:
        b.box([x,.711,-4.996],[.51,.037,.231],"603b29",WOOD,bevel=.008)
        for s in TWO:
            b.rod([x+s*.132,.731,-4.972],[x+s*.132,.831,-4.977],.011,"9a7340",BRASS,m=24)
    with b.at([0,1.843,-5.585]):
        b.box([0,0,-.016],[1.129,1.126,.042],"5a3224",WOOD,bevel=.009)
        for i in range(5):
            for j in range(5):
                with b.at([.224*(i-2),.222*(j-2),.007]):
                    b.box(O,[.217,.215,.016],C("daa837",.95+.075*cos(4.302*i+j*.75)),BRASS,bevel=.003)
    for z in [1.162,5.77]:
        b.box([0,.014,z],[8.773,.031,.122],"b68659",WOOD,bevel=.007)


def _gold_cabinet(b,p,yaw):
    """Sake cups, lidded boxes, gilt necks and lacquer saucers along the shop wall."""
    with b.at(p,yaw):
        w=5.15; step=w/6
        cubbies(b,O,6,4,step,.347,.391,"a2754b","67462e")
        b.barrier(0,-.168,w+.161,.662)
        for j in range(5):
            b.box([0,j*.347,.012],[w+.048,.024,.026],"a87841",WOOD,bevel=.005)
            if j:
                b.box([0,j*.347-.018,-.018],[w-.029,.008,.025],"eed6a7",MILK)
        for i in range(6):
            for j in range(4):
                for k in [-1,0,1]:
                    color=choose(["9e362c","c9a055","99532d","3b4149","573435","657372","ac6c37","762028"])
                    typ=(i*3+j*2+k)%5
                    with b.at([(i-2.5)*step+k*step*.296,.347*j+.018,-.183],.077*cos(i*3+k*2.634)):
                        if typ==0:
                            b.box([0,.056,0],[.211,.11,.182],color,URUSHI,bevel=.012)
                            b.box([0,.111,0],[.217,.014,.188],"e4ba5e",BRASS,bevel=.005)
                            b.box([0,.138,0],[.214,.036,.184],color,URUSHI,bevel=.009)
                            b.box([0,.156,0],[.057,.004,.057],"c5a24b",BRASS,a=.741)
                        elif typ==1:
                            with b.at([0,.123,.019],rx(pi*.5-.19)):
                                b.lathe(O,[(-.026,.055),(-.012,.079),(0,.102),(.007,.099),
                                           (.004,.084),(-.016,.059),(-.019,.001)],color,URUSHI,32)
                                hoop(b,.097,.008,.003,"c99942",BRASS,24)
                                b.rod([0,-.022,0],[0,-.012,0],.044,"cc9644",BRASS,m=24,cap=True)
                            b.box([0,.027,.019],[.116,.054,.124],"4a3021",WOOD,bevel=.006)
                        else:
                            r=.078+.007*(typ-2)
                            h=.112+.053*(typ-2)
                            neck=.038 if typ!=2 else .074
                            b.lathe(O,[(0,.052),(.012,.056),(h*.417,r),(h*.649,r*.95),
                                      (h*.87,neck),(h,neck+.006),(h,neck-.004),(h*.786,neck-.008)],
                                    color,URUSHI if typ==2 else PORCELAIN,32)
                            for y,r0 in [(h*.403,r),(h,neck+.004)]:
                                b.ring([0,y,0],r0,.003,"d4aa58",BRASS,24,4)
                    if k==0:
                        b.box([(i-2.5)*step,j*.347+.032,.002],[.137,.052,.044],"dfcc97",PAPER,a=rx(-.244))
                        b.label([(i-2.5)*step,j*.347+.038,.029],.081,.023,
                                ["小箱","銘々皿","盃","香炉","花器"][typ],SUMI,rx(-.244),ts="serif")


def gild(b,p,a=0,started=False):
    with b.at(p,a):
        b.box([0,.001,.003],[.592,.004,.506],"ae784e",WOOD,bevel=.001)
        b.box([0,.004,.003],[.578,.003,.491],"f5e7ca",WASHI)
    with b.at(A(p)+Y*.005,a):
        local=detail_rng(b,"plum layout")
        pattern=local.randrange(4)
        ink=["211c22","282227","201e1b","502624"][pattern]
        b.box([0,.008,.118],[.039,.014,.144],ink,URUSHI,bevel=.0067)
        b.ellipsoid([0,.009,.184],[.021,.0074,.023],ink,URUSHI,24,8)
        for z in (.123,.171):b.box([0,.015,z],[.034,.0017,.0033],"b69153",BRASS)
        b.lathe(O,[(.002,0),(.002,.082),(0,.088),(.002,.096),(.006,.099),
                   (.014,.098),(.018,.094),(.018,.091),(.015,.087),(.016,.085),(.016,0)],ink,URUSHI,56)
        hoop(b,.091,.017,.0025,"48332e",URUSHI,52)
        hoop(b,.087,.017,.00092,"d6ad58",BRASS,48)
        if not started:
            b.box([0,.018,0],[.132,.001,.111],IVORY,PAPER)
        for j in range(5):
            theta=j*tau/5+pattern*.421+local.uniform(-.095,.095)
            size=(.021 if j%2 else .017)*local.uniform(.813,1.104)
            x,z=cos(theta)*.052,sin(theta)*.051
            medallion(b,[x,.019,z],size,"d6a33e" if started else "322424",5,BRASS if started else PAPER)
            if started:
                with b.at([x,.02,z],j*.997):
                    for k in range(5):
                        a=k*tau/5
                        b.ellipsoid([.009*sin(a),.0003,.009*cos(a)],[.0037,.0016,.0063],
                                    "e9bc58" if k%2 else "f0ce72",BRASS,9,4,a)
        medallion(b,[0,.02,0],.026+pattern*.001,"f5c968" if started else "372623",6+pattern,BRASS if started else PAPER)
        if started:hoop(b,.081,.0177,.00115,"ce963e",BRASS,48)
        with b.at([.159,0,.084],-.096):brush_tool(b,O,.206,"bd8e3a",True)
        tweezers(b,[.221,0,.016],-.085)
        # Interleaving tissue, a lifted corner and a thin irregular foil leaf.
        for i in range(3):
            b.box([-.173,.002+.002*i,.011],[.124,.0017,.127],"f6e9ce",WASHI,U(-.07,.149))
        with b.at([-.173,.007,.011]):
            u,v=np.meshgrid(np.linspace(-1,1,14),np.linspace(-1,1,15))
            curl=np.maximum(0,u-v-1.222)**2
            q=np.stack([.058*u-.008*curl,.002+.024*curl+.00057*np.sin(14*v+7*u),.058*v+.009*curl],2)
            b.grid(q,"e6b748",BRASS,shade=1+.091*np.cos(16*u+11*v))
            b.box([-.061,0,0],[.009,.014,.129],"c99451",WASHI,bevel=.002)
        _gilding_station(b,started)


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
        rectall(b,s*2.706,.76,3.591,.162,0,3.142,"d2b983",60,pad=None)
        for i in range(3):screen(b,[s*(1.557+i*1.156),1.35,.88],1.142,2.653,frame="9d6b3d")
        _gold_cabinet(b,[s*4.045,0,3.661],-s*pi*.5)
        gold_frame(b,[s*2.335,1.555,1.075],1.728,1.275,1)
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
                gild(b,[x,.742,z],(0 if j>0 else pi)+.045*sin(x*4.761+2.634*j),i!=0 or j<1)
                if j<0:
                    with b.at([x,0,-3.787],pi):
                        stool(b,O,.446,.435,c="b6804a",seat="d8bf95",hit=False)
                        b.barrier(0,.023,.615,.67)
                else:
                    # Tuck the short, black upholstered benches under the front edge.
                    with b.at([x,0,-2.163]):
                        b.box([0,.391,0],[.425,.043,.389],"b28b54",WOOD,bevel=.008)
                        b.box([0,.432,0],[.411,.047,.376],"363034",SILK,bevel=.016)
                        for q in TWO:
                            b.box([q*.176,.196,0],[.031,.391,.357],"b38a52",WOOD,bevel=.005)
                        b.box([0,.159,0],[.357,.063,.043],"a57a48",WOOD,bevel=.008)
                        b.barrier(0,0,.541,.531)
        table(b,[s*3.816,0,-2.379],.691,4.195,.836,"bc8955")
        b.barrier(s*3.994,-2.387,1.244,4.401)
        for j in range(5):
            with b.at([s*3.816,.838,-4.278+j*.913],-s*pi/2):
                b.box([0,.029,0],[.026,.055,.595],"755136",WOOD,bevel=.006)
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
    with detail_scope(b,"gold display"):
        _foil_cases(b)
    _front_linen(b,9.011,13.732,3.155,"かなざわ　カタニ","65432e","aa4f54",2.176,2,"金箔貼り体験")
    with b.at([0,0,6.87]):
        for s in TWO:
            for i in range(16):
                for j in range(3):
                    b.box([s*(3.302+j*.41+.11*(i%2)),.107+.19*i,.178],[.405,.183,.218],C("d9b17d")*U(.882,1.117),BRICK)
    _craft_lane(b,9.011,13.732,3.155,25.161,5.822,"amber",True)
    b.metadata["routes"]=[[-.044,[[1.566,11.616],[0,8.591],[0,5.534],[-2.972,4.549],[-2.972,1.58],
                                    [0,1.57],[0,-1.31],[1.164,-1.357]],0],
                          [0,[[0,1.513],[2.851,1.651],[2.876,5.584],[0,5.741]],0],
                          [0,[[0,-1.328],[0,-4.412],[-2.991,-4.426],[-2.991,-1.315],[0,-1.322]],0]]
    points(b,gold=[1.498,-.052,.017,-.288,0],mirror=[1.164,-1.357,.259,-.789,0],shop=[-.951,5.971,-.262,-.181,0],
           gate=[1.566,11.616,.214,.031,-.044])
    return b


# 水引アクセサリー工房 金澤くるみ, 安江町の新保屋.
# The 64-colour chart, pearl earrings, photo stand and sample envelopes
# are documented in the 28 February walk: hot-ishikawa.jp/blog/detail_496.html.
def plumknot(b,p,r,colors,a=0,segments=90):
    """Five lobes with alternating over-under crossings and parallel cords."""
    with b.at(p,a):
        t=np.linspace(0,tau,segments+1)
        d=.593+.242*np.cos(5*t)
        angle=2*t-.068*np.sin(5*t)
        radial=-1.21*np.sin(5*t)
        tangent=d*(2-.34*np.cos(5*t))
        x=np.sin(angle);z=np.cos(angle)
        center=np.stack([d*x,.221+.157*np.sin(5*t),d*z],1)
        # Offset along the normal at steep turns so adjacent strands keep
        # their clearance. Opposite passes alternate above/below the cloth.
        offset=norm(np.stack([tangent*x-.8*radial*z,0*t,tangent*z+.8*radial*x],1))
        for j,c in enumerate(colors):
            path=(center+(j-(len(colors)-1)/2)*.14*offset)*r
            b.tube(path,.061*r,c,ROPE,m=7 if segments>86 else 6)


def _awaji(b,p,r,colors):
    """The first practice knot, two loops crossing inside a third."""
    curve=np.array([[-1.36,.048,-.55],[-.72,.179,-.132],[.087,.114,.26],[.777,.208,.31],
                    [.947,.142,-.119],[.653,.089,-.564],[.062,.16,-.294],[-.479,.236,.28],
                    [-.42,.199,.616],[.004,.111,.887],[.417,.117,.613],[.47,.096,.359],
                    [-.055,.317,-.306],[-.682,.256,-.553],[-.943,.069,-.131],[-.688,.092,.333],
                    [-.142,.244,.341],[.618,.261,-.13],[1.352,.162,-.546]])
    with b.at(p):
        t=smooth(curve,5)
        up=norm(np.cross(np.gradient(t,axis=0),Y))
        for j,c in enumerate(colors):
            b.tube(r*(t+up*.102*(j-1)),r*.043,c,ROPE,6,cap=True)


def _pearl_hook(b,p,r=.0065):
    with b.at(p):
        b.ring(O,.006,.0013,"b49454",BRASS,20,5)
        b.rod([0,0,-.003],[0,0,-.023],.0011,"c8ac6c",BRASS,m=10)
        b.ellipsoid([0,.001,-.014],[r,r,r],"f9efdd",PORCELAIN,20,10)
        b.tube([[0,0,-.019],[0,.001,-.026],[-.005,.002,-.038],[-.011,.003,-.039],
                [-.017,.004,-.031],[-.017,.006,-.013]],.00113,"bd995e",BRASS,8,4,cap=True)


def _small_tools(b,p):
    """Jewel pliers, a split ring and steel blades with a riveted pivot."""
    with b.at(p):
        for q in TWO:
            with b.at([.003*q,.005,0],.109*q):
                b.ring([.01*q,0,.073],.016,.0041,"c4767b",GLAZE,24,6)
                b.beam([.006*q,0,.061],[0,0,.008],.008,.005,"bb666f",GLAZE,up=Y,bevel=.002)
                y=.0021*q
                b.beam([0,y,.018],[0,y,-.053],.009,.003,"b3aaaa",METAL,up=Y,bevel=.001)
                b.beam([0,y,-.048],[-.003*q,y,-.083],.005,.003,"bab8ad",METAL,up=Y)
                b.beam([.003*q,y+.002,-.047],[0,y+.002,-.083],.0015,.001,"ece5de",METAL,up=Y)
        b.rod([0,0,0],[0,.011,0],.005,"8b795b",BRASS,m=20,cap=True)
        b.box([0,.011,0],[.006,.001,.001],"66584c",METAL)
        with b.at([.068,.006,-.023],-.076):
            for q in TWO:
                b.tube([[.009*q,0,-.069],[.008*q,0,-.046],[0,.0014*q,-.031],
                        [.011*q,.001*q,-.011],[.019*q,0,.065]],.0031,"85817b",METAL,8,3,cap=True)
                b.tube([[.011*q,0,-.008],[.014*q,0,.016],[.018*q,0,.062]],.0053,
                       "84658a" if q>0 else "90688e",GLAZE,10,4,cap=True)
            b.rod([0,-.004,-.031],[0,.007,-.031],.007,"b1b3a9",METAL,m=16,cap=True)
            b.ring([.009,-.003,.104],.009,.0014,"bd985b",BRASS,16,4)


def _sample_knot(b,p,r,c):
    # A single fine sample on the ordering sheets; the jewellery itself
    # keeps all three independent cords.
    with b.at(p):
        t=np.linspace(0,tau,56)
        radius=r*(.711+.204*np.cos(5*t))
        b.tube(np.stack([radius*np.sin(2*t),r*(.284+.121*np.sin(5*t)),radius*np.cos(2*t)],1),
               r*.139,c,ROPE,6)
        b.ellipsoid([0,.224*r,0],[.298*r,.154*r,.298*r],col(c,IVORY,.31),SILK,m=9,n=4)


def _cord_chart(b,p):
    palette="""f6f1df e5dcd2 d3b268 cf9848 bf6533 b7423a 922230 613133
               f1d9c1 f0ae90 e68269 db6260 d34149 aa2944 632337 40182f
               f3d7db e9b8c6 e595b4 dd74a2 ba3570 8c275d 621d50 421635
               e5ceda c8b2cc b383bb 8a6e9c 764b88 623470 462752 3b203e
               b8dad9 91c2cc 6fabc6 6387b6 4066a0 355198 2a347c 202153
               b2d1b1 92c7ae 79aa95 4aa684 439371 287d67 1e5c53 284434
               e2e3a0 c1c481 9fa553 878946 8e7840 7a5232 593f31 463434
               b6bab8 878683 777376 5d5252 3e3d40 292833 191a22 121218""".split()
    with b.at(p,rx(pi/2-.165)):
        b.box(O,[.788,.021,.873],"87613f",WOOD,bevel=.007)
        b.box([0,.016,0],[.748,.014,.832],"ede3d0",WASHI,bevel=.004)
        b.label([0,.025,-.362],.449,.043,"水引の色見本","754937",rx(-pi/2),ts="serif")
        for j in range(8):
            for i in range(8):
                n=8*j+i
                x=(i-3.5)*.089;z=-.282+.089*j
                _sample_knot(b,[x,.024,z],.024,palette[n])
                b.label([x,.025,z+.035],.034,.014,str(n+1).zfill(2),"625348",rx(-pi/2),ts="sans")


def _kurumi_kit(b,x,z,i,s):
    with b.at([x,.76,z],0 if s>0 else pi):
        b.box([0,.004,0],[.643,.008,.489],"ebe4d7",SILK,bevel=.003)
        piping(b,.631,.48,.009,.011,.00135,"dfd3ba",CLOTH)
        for j in range(4):
            colors=[choose(BLOOMS),GILT,choose(DYESTUFFS)]
            if i==1 and s>0 and j in (0,1):
                colors=["35539a","b5222b","e9c54d"]
            p=[(j%2-.5)*.127,.01,.143*(j//2-.5)+.029]
            if j==3 and (s<0 or i%2==0):
                _awaji(b,p,.035,colors)
            else:
                plumknot(b,p,.047 if i==1 and s>0 else .04,colors,j*.162,120 if i==1 and s>0 else 75)
            if j<2:
                _pearl_hook(b,[p[0],.016,p[2]-.042])
                if i==1 and s>0:
                    for q in TWO:
                        b.ellipsoid([p[0]+.011*q,.016,p[2]-.052],[.0056]*3,"eee9dc",PORCELAIN,16,9)
        for j in range(10):
            y=-.202+j*.0058
            b.tube([[-.233,.011,y],[0,.015,y+.016],[.215,.013,y],[.278,.011,y+.011]],
                   .0024,choose(LINENS),ROPE,6,4,cap=True)
        for q in TWO:
            b.box([.194*q,.017,-.173],[.018,.004,.079],"dec79d",WASHI,a=.054)
        _small_tools(b,[.181,.009,.025])
        b.box([-.217,.011,.022],[.132,.006,.182],"f6eedb",PAPER)
        for t in range(3):
            b.rod([-.28,.015,-.003+.004*t],[-.152,.015,-.003+.004*t],.0017,
                  ["a93631",GILT,"a93631"][t],ROPE,m=6)
        _awaji(b,[-.217,.012,0],.025,[IVORY,"b45130",GILT])
        b.label([-.217,.0155,.074],.078,.029,"御　祝",SUMI,rx(-pi/2),ts="brush")
        # A paper cup for split rings, pearls and metal findings.
        b.lathe([-.24,.008,.17],[(0,.029),(.019,.039),(.022,.037),(.004,.026),(.004,0)],
                "f7e9d3",PORCELAIN,24)
        for j in range(8):
            a=tau*j/8
            pt=[-.24+.021*sin(a),.018,.17+.021*cos(a)]
            if j%2:
                b.ring(pt,.006,.0011,"cda565",BRASS,16,4)
            else:
                b.ellipsoid(pt,[.006]*3,"ede3ce",PORCELAIN,12,6)


def _jewel_case(b,p,c,base,kind):
    with b.at(p):
        b.box([0,.008,0],[.225,.016,.216],C(base,.866),WASHI,bevel=.005)
        b.box([0,.017,0],[.208,.009,.199],"f1e1c5",CLOTH,bevel=.004)
        for q in TWO:
            b.box([0,.018,q*.104],[.226,.019,.009],base,WASHI,bevel=.003)
            b.box([q*.108,.018,0],[.009,.019,.205],base,WASHI,bevel=.003)
        if kind%5==0:
            for q in TWO:
                plumknot(b,[q*.047,.022,.024],.026,[c,GILT,c],segments=55)
                _pearl_hook(b,[.047*q,.028,0],.0056)
        elif kind%5==1:
            b.box([0,.026,0],[.137,.009,.027],"796459",BRASS,bevel=.004)
            for q in TWO:
                plumknot(b,[q*.033,.032,0],.031,[c,IVORY,GILT],segments=55)
        elif kind%5==2:
            for q in TWO:
                b.rod([.011*q,.026,.063],[.011*q,.026,-.078],.0019,"655149",METAL,m=8,cap=True)
            _awaji(b,[0,.029,.037],.042,[c,IVORY,GILT])
        elif kind%5==3:
            t=np.linspace(0,tau,41)
            b.tube(np.stack([.061*np.sin(t),t*0+.023,.077*np.cos(t)-.008],1),.00147,"be9358",BRASS,6)
            plumknot(b,[0,.024,.047],.031,[GILT,c,c],segments=55)
        else:
            b.ring([0,.026,-.035],.032,.003,"c1a573",BRASS,24,5)
            b.ring([0,.027,.003],.009,.0017,"ab7641",BRASS,16,5,rx(.44))
            plumknot(b,[0,.022,.044],.036,[c,GILT,c],segments=55)


def temari(b,p,r,c,angle):
    with b.at(p,rot(angle)@rx(.231)):
        b.ellipsoid(O,[r,r,r],c,SILK,m=32,n=23)
        for j in range(8):
            a=j*pi/8
            for t in [-1,0,1]:
                b.ring(O,r*1.004,.012*r,[IVORY,GILT,CINNABAR][t],ROPE,m=28,minor=5,ori=rot(a+.031*t)@rx(pi/2))
        for t in [-.411,-.371,.0,.371,.411]:
            b.ring([0,r*t,0],r*sqrt(1.011-t*t),r*.0134,GILT,ROPE,m=34,minor=6)


def _heirloom_cloth(b):
    # The little photo area: orange shoulders, a pale landscape, plum blossom
    # and paired ivory wreaths. Silk is folded around the supporting bar.
    b.rod([-1.68,2.61,-.012],[1.68,2.61,-.012],.019,"755231",WOOD,m=24,cap=True)
    def surf(x,y):
        return .041*np.sin(10*x+.6*y)+.019*np.cos(18*x+.4*y)+.007*np.cos(25*x+y)
    x,y=np.meshgrid(np.linspace(-1.456,1.456,109),np.linspace(2.634,.529,49))
    z=surf(x,y)
    shade=.914+.068*np.sin(10*x+.6*y)+.037*np.sin(18*x+.4*y)
    edge=2.161+.052*np.cos(x*4)+.031*np.cos(x*16)
    tint=col("f8e1b2","c9391d",np.clip((y-edge+.083)/.132,0,1)[:,:,None])
    b.grid(np.stack([x,y,z],2),tint.reshape(-1,3),SILK,shade=shade)
    rng=detail_rng(b,"tokonoma")
    for j,c in enumerate(["c8b887","a7b572","e3d5a7"]):
        t=np.linspace(-1.444,1.444,104)
        top=1.312+.118*np.cos((j+1)*t*2.314)+.094*np.sin(t*5-j)-.132*j
        low=top-.071+.051*np.sin(t*3)
        b.grid([np.stack([t,h,surf(t,h)+.004+j*.005],1)for h in [top,low]],c,SILK,n=Z)
    for side in TWO:
        u=side*.661
        for q in TWO:
            t=np.linspace(0,pi*.873,11)
            for j,angle in enumerate(t):
                x=u+q*.16*sin(angle);y=2.394-.165*cos(angle)
                b.ellipsoid([x,y,surf(x,y)+.019],[.044,.016,.009],"f1e6c1",SILK,12,5,a=rz(q*(angle-.514)))
            x=u+q*.232
            b.rod([x,2.602,.064],[x,2.081,.071],.0045,CINNABAR,ROPE,m=8)
            b.lathe([x,1.986,.072],[(0,.021),(.084,.019),(.109,.011)],CINNABAR,ROPE,20)
            b.rod([x,2.037,.072],[x,2.071,.072],.022,"f4e4ce",SILK,m=20,cap=True)
        for j in range(2):
            t=np.linspace(0,1,46)
            xs=side*(1.409-1.156*t)
            ys=1.593+.319*t-.61*j+.128*np.sin(5*t+1.414*j)
            b.tube(np.stack([xs,ys,surf(xs,ys)+.019],1),.0045,"90633e" if j==0 else "4f7743",SILK,6)
            for k in range(2,len(t),3):
                x=xs[k];y=ys[k]+rng.uniform(-.047,.047)
                if j==0:
                    with b.at([x,y,surf(x,y)+.024],rx(pi/2)):
                        medallion(b,O,rng.uniform(.031,.059),rng.choice(["bd4227","e78655","e5a25d"]),5)
                else:
                    b.ellipsoid([x,y,surf(x,y)+.026],[.076,.019,.006],rng.choice(["718849","497646"]),
                                SILK,m=10,n=5,a=rz(.611*(-1)**k))
    b.barrier(0,0,3.046,.362)


def _kurumi_corner(b):
    with b.at([0,0,-5.185]):
        _heirloom_cloth(b)
    with b.at([0,0,-4.707]):
        table(b,O,2.156,.729,.821,"6a5140")
        b.box([0,.829,0],[2.197,.016,.762],"f4eedf",CLOTH,bevel=.007)
        u,v=np.meshgrid(np.linspace(-1.083,1.083,59),np.linspace(0,1,6))
        row=np.stack([u,.833-v*.186+.011*np.sin(u*13)*v,.38+.018*v*np.sin(u*24)],2)
        b.grid(row,"eee7d8",CLOTH,shade=.978+.037*np.sin(u*24))
        b.tube(row[-1],.004,"dfd0b8",SILK,6)
        for s in TWO:
            b.box([s*.411,.839,-.061],[.758,.004,.526],"e9b7b4" if s>0 else "e4cb86",WASHI,a=-.059*s)
        with b.at([-.143,.84,-.227],rx(-.123)):
            b.box([0,.147,0],[.472,.294,.015],"f7edda",WASHI,bevel=.004)
            b.label([0,.152,.009],.246,.228,"結",SUMI,ts="brush")
            b.box([.168,.044,.009],[.029,.03,.005],CINNABAR,URUSHI)
        for q in TWO:
            r=.112 if q<0 else .081
            x=.458*q
            temari(b,[x,.845+r,-.101],r,"ba6b4d" if q>0 else "f3d8a7",q)
        with b.at([.789,.851,0]):
            b.box(O,[.281,.022,.251],"faf4e3",PORCELAIN,bevel=.009)
            for j in range(9):
                with b.at([0,.04,0],j*.179-.67):
                    t=np.linspace(0,tau,32)
                    b.tube(np.stack([.063*np.sin(t),.017+.056*(1-np.cos(t)),-.072+.087*np.cos(t)],1),
                           .0032,IVORY,ROPE,7)
            _awaji(b,[0,.021,.061],.057,[GILT,"53704e","f4dbaf"])
        for q in TWO:
            _jewel_case(b,[q*.223,.844,.168],["3b5c86","be813c"][int(q>0)],"ce9d7c",1 if q>0 else 3)
        _label_stand(b,[-.717,.844,.117],"金澤くるみ",.3,.124)
        with b.at([.543,.844,.19]):
            b.box(O,[.192,.007,.266],"fbefdc",PAPER)
            _awaji(b,[0,.006,.006],.044,["4e6c8c",GILT,"5d9293"])
            b.label([0,.005,.088],.112,.027,"あわじ結び",SUMI,rx(-pi/2),ts="serif")
        _rail_spots(b,[0,2.83,.998],2.131,3,.423)
    for s in TWO:
        b.barrier(s*2.215,-5.24,1.431,.332)
        with b.at([s*2.534,0,.061]):
            # Sliding shoji at the classroom threshold. The walkway between
            # the two panels keeps the table in view from the reception.
            screen(b,[0,1.125,0],2.045,2.24,"65412b","f2e9d3",.304,.286)
            screen(b,[0,2.544,0],2.056,.479,"65412b","f0e8d4",.354,.229)
            b.box([0,2.244,.013],[2.126,.106,.185],"62412f",WOOD,bevel=.004)
            b.box([0,.153,0],[2.021,.267,.123],"8d5a36",WOOD,bevel=.006)
            b.barrier(0,0,2.252,.329)
            for face in TWO:
                t=-s*.981
                b.box([t,.95,.044*face],[.047,.138,.019],"936c4c",BRASS,bevel=.005)
                b.box([t,.95,.055*face],[.03,.115,.008],"554537",METAL,bevel=.003)
    b.box([0,2.244,.06],[3.198,.109,.171],"6e4a34",WOOD,bevel=.005)
    screen(b,[0,2.543,.068],3.008,.492,"674537","f0e9cd",.312,.24)
    b.box([0,2.874,.068],[7.113,.143,.116],"734d32",WOOD,bevel=.004)
    tatami(b,0,-2.666,7.117,5.33,.021,"c7b682","6b694d")
    b.box([0,.019,-.019],[3.021,.031,.139],"a5774e",WOOD,bevel=.005)
    for j in range(2):
        s=(-1,1)[j]
        with b.at([s*3.327,0,2.523],-s*pi/2):
            _rail_spots(b,[0,2.69,.643],3.695,3,.479)
            for i,title in enumerate(["水引細工","加賀の手仕事","飾り結び"]):
                with b.at([(i-1)*1.28,1.986,-.016]):
                    b.box(O,[1.064,.314,.047],"7e4f32",WOOD,bevel=.008)
                    b.label([0,0,.026],.857,.154,title,"ecd3b1",ts="serif")
                    for x in [-.451,.451]:
                        b.rod([x,.154,.002],[x,.777,.002],.005,"765132",ROPE,m=6)


def _kurumi_facade(b):
    w,d,h=7.258,10.869,2.985
    shopfront(b,w,d,h,"金澤くるみ","764437",None,opening=1.77,glass=2)
    with b.at([0,0,d/2]):
        # Upper white stucco, koyagumi brackets and recessed timber shutters.
        b.box([0,h+1.264,-1.642],[w,2.631,3.283],"ece3c8",60,bevel=.009)
        for s in TWO:
            b.box([s*1.814,h+.183,.027],[3.637,.147,.187],"543527",WOOD)
            b.box([s*1.814,h+2.353,.054],[3.638,.157,.179],"624330",WOOD)
            for j in range(2):
                x=s*(.837+1.738*j)
                b.box([x,h+1.269,.018],[1.456,1.144,.062],"574132",WOOD,bevel=.004)
                facing(b,[x,h+1.269,.063],1.424,1.082,"516065")
                for t in TWO:
                    b.box([x,h+1.269+t*.606,.062],[1.574,.123,.114],"634634",WOOD,bevel=.004)
                for i in range(15):
                    b.box([x+(i-7)*.097,h+1.269,.098],[.046,1.144,.089],"593c2c",WOOD,bevel=.004)
        for i in range(5):
            # The previous five fabric shades now come from these weathered timbers.
            x=(i-2)*1.747
            b.box([x,h+1.324,.087],[.137,2.607,.185],C("624130",U(.952,1.032)),WOOD,bevel=.006)
            b.beam([x,h+2.113,.124],[x,h+2.53,.647],.113,.113,"664531",WOOD,up=X,bevel=.004)
        with detail_scope(b,"新保屋・瓦"):
            kawara(b,0,h+2.708,0,w+.29,.896,.288)
        b.rod([.791,.005,.217],[.791,h+2.539,.217],.047,"91603f",METAL,m=24)
        for y in [.31,1.931,2.631,3.549,4.868]:
            hoop_x=[.791,y,.217]
            b.ring(hoop_x,.05,.008,"976c4a",BRASS,24,4)
            b.rod([.791,y,.082],[.791,y,.182],.012,"795a3a",METAL,m=12)
        for x in np.arange(-3.442,-1.541,.089):
            b.box([x,1.321,.121],[.039,1.891,.071],"664635",WOOD,bevel=.004)
        for z in [.038,.127]:
            b.box([2.244,1.937,z],[2.581,.073,.041],"694431",WOOD,bevel=.004)
        with detail_scope(b,"水引・表参道"):
            shop_props(b,[0,-.041,.753],text="水引教室",umbrellas=False)
        with b.at([1.997,0,.345]):
            b.rod([.243,0,0],[.243,2.282,0],.016,"66504a",METAL,m=16)
            b.rod([-.211,2.248,0],[.286,2.248,0],.015,"685748",METAL,m=16)
            b.box([.243,.022,0],[.294,.107,.29],"776e61",GRANITE,bevel=.016)
            b.box([0,1.288,.008],[.437,1.864,.026],"e3aec3",SILK,bevel=.004)
            b.box([0,1.287,.024],[.403,1.749,.014],"edc6d5",WASHI)
            b.label([0,1.305,.036],.154,1.372,"水引アクセサリー工房","a53c39",ts="serif",vertical=True)
            for i in range(7):
                b.box([.152*(-1)**i,1.821-i*.18,.032],[.044,.044,.009],BLOOMS[i],SILK,a=rz(pi/4))
        b.barrier(-1.268,.436,.661,.889)
        b.barrier(1.987,.393,.926,.719)
        b.barrier(.791,.214,.302,.422)
    _craft_lane(b,w,d,h,21.743,4.143,"tea")
    for s in TWO:
        b.barrier(10.683*s,6.423,.656,1.997)


def _craft_chair(b,p,a):
    with b.at(p,a):
        stool(b,O,.374,.364,.437,"92867b","ddd5bf",False,False)
        for s in TWO:
            b.rod([s*.156,.341,.156],[s*.156,.749,.217],.013,"89857c",METAL,m=20,cap=True)
            b.rod([s*.156,.533,.176],[s*.156,.671,.196],.015,"ece5cf",PLAIN,m=20)
        with b.at([0,.729,.217],rx(pi/2-.128)):
            panel=rect(-.173,-.081,.173,.083).buffer(.014,quad_segs=5)
            holes=[Point((i-4)*.037,(j-1.5)*.037).buffer(.005,quad_segs=3)
                   for i in range(9) for j in range(4)]
            panel=panel.difference(unary_union(holes))
            b.slab(panel,-.015,.011,"eae6d1",PLAIN)
            with b.at([0,-.015,0],rx(pi)):
                b.polygon(affinity.scale(panel,1,-1,origin=(0,0)),0,"eae6d1",PLAIN)
        b.barrier(0,.019,.517,.585)


def _kurumi_wall(b,s):
    # The left bay is shorter to leave the kimono stand and photo alcove clear.
    w=2.109 if s<0 else 3.423
    h=1.112 if s<0 else 1.198
    z0=-1.441 if s<0 else -3.186
    with b.at([s*3.456,0,z0],-s*pi*.5):
        b.box([0,1.721,-.037],[w,h,.064],"654432",WOOD,bevel=.008)
        for j in range(3):
            for i in range(7):
                c=choose(["a43435","982342","d8bd6b","3e887b","7798aa","8a4275","e0a984"])
                p=[(i-3)*w/7,1.721+(j-1)*h/3,.012]
                b.box(p,[w/7-.018,h/3-.02,.035],"efe0c2",WASHI,bevel=.004)
                with b.at([p[0],p[1],.037],rx(pi*.5)):
                    if (i+j)%3:
                        plumknot(b,O,.083 if s<0 else .103,[c,GILT,c],segments=55)
                    else:
                        _awaji(b,O,.081 if s<0 else .112,[c,IVORY,c])
                    b.rod([0,-.009,-.134],[0,.025,-.134],.008,"af834f",BRASS,m=16,cap=True)
                    b.tube([[0,.019,-.135],[-.022,.019,-.105],[.021,.019,-.088]],
                           .0029,"805733",ROPE,6,cap=True)
        b.barrier(0,.062,w+.263,.492)
        _rail_spots(b,[0,2.737,.587],w*.905,3,.54)
    depth=1.964 if s<0 else 4.268
    center=-1.471 if s<0 else -2.77
    table(b,[s*2.778,.023,center],.832,depth,.776,"ab7859")
    swatches=[]
    for i in range(13):
        colors=[(choose(LINENS),choose(LINENS)) for q in TWO]
        if s<0 and i>5:
            swatches.extend(colors)
            continue
        for j,(paper,shade) in enumerate(colors):
            x=s*2.778+(j-.5)*.366
            z=center+.293*(i-(2.5 if s<0 else 6))
            with b.at([x,.8,z],-s*pi/2):
                _jewel_case(b,O,shade,paper,i*2+j)
                if j==int(s>0):
                    _label_stand(b,[0,0,.127],["耳　飾","髪飾り","簪","首飾り","根　付"][(i*2+j)%5],.147,.049)
    if s<0:
        # Remnants are stacked in the low shelf beneath the cases.
        with b.at([s*2.778,.233,center],pi/2):
            b.box([0,-.018,0],[1.833,.036,.694],"8d5838",WOOD,bevel=.007)
            for j,(c,accent) in enumerate(swatches):
                x=(j%7-3)*.22;y=.03*(j//7)
                foldedcloth(b,[x,y,.087],.189,.39,c)
                b.box([x,y+.029,.091],[.038,.003,.396],accent,WASHI)
    else:
        with b.at([3.261,1.588,-.973],-pi/2):
            _cord_chart(b,O)
            for x in [-.308,.308]:
                b.rod([x,-.788,-.052],[x,.302,-.184],.014,"866544",WOOD,m=16,cap=True)
            b.barrier(0,-.022,.973,.507)


def kurumi():
    b=location("kurumi","水引アクセサリー工房　金澤くるみ",[-.873,.784,-.256,-.331,0],fov=55)
    interior(b,7.258,10.869,h=2.985,wall="938669",wood="795138",floor="plank",
             planks="c29964",front=False,garden=False)
    robe(b,[-3.053,.021,-3.767],"c33e22",["ee977a","e5ae83","f6eee2","608962"],pi/2)
    for s in TWO:
        b.box([s*2.457,1.337,-5.321],[1.758,2.743,.091],"cebfa3",TATAMI)
        hanging_art(b,[s*2.221,1.453,-5.24],1.106,1.301,"cbbc9c","maple")
        giftwall(b,[s*3.181,.017,2.451],-s*pi*.5,4.221,5,"fabric","926343")
        _kurumi_wall(b,s)
    b.barrier(2.994,-5.076,1.157,.662)
    b.barrier(-3.037,-5.078,1.162,.682)
    with detail_scope(b,"くるみ・記念撮影"):
        _kurumi_corner(b)
    table(b,[0,.022,-2.432],3.116,1.534,.715,"724235")
    b.box([0,.749,-2.432],[3.132,.021,1.549],"f4ede1",CLOTH,bevel=.009)
    for s in TWO:
        b.box([0,.719,-2.432+s*.771],[3.128,.068,.018],"eae2d2",CLOTH,bevel=.005)
        for i in range(4):
            x=(i-1.5)*.732
            u=([-1.413,-.873,.873,1.413] if s>0 else [-1.338,-.742,.742,1.338])[i]
            _craft_chair(b,[u,.021,-2.432+s*1.056],0 if s>0 else pi)
            _kurumi_kit(b,x,-2.432+.454*s,i,s)
    for q in TWO:
        with b.at([q*.691,.76,-2.432]):
            b.box([0,.012,0],[1.246,.024,.267],"b09a70",WOOD,bevel=.007)
            for s in TWO:
                b.box([s*.617,.05,0],[.024,.09,.267],"d1b996",WOOD,bevel=.004)
                b.box([0,.05,.126*s],[1.229,.089,.018],"ccaf86",WOOD,bevel=.004)
            for j in range(8):
                x=(j-3.5)*.151
                b.box([x,.026,0],[.146,.006,.238],"f5f0df",WASHI)
                for k in range(8):
                    t=np.linspace(-.11,.11,7)
                    b.tube(np.stack([x+(k-3.5)*.012+.003*np.sin(t*19+k),.031+t*t,t],1),
                           .0042,[*DYESTUFFS,*LINENS][(j+k//5)%12],ROPE,6,cap=True)
                b.box([x,.036,.022],[.108,.008,.047],"e6d4aa",WASHI)
    # Individual pendants and ear clips with a small selection of embroidered balls.
    table(b,[0,0,2.364],2.372,1.173,.829,"97634a")
    for i in range(8):
        x=(i-3.5)*.279
        for j in TWO:
            z=2.364+j*.26
            c=choose(LINENS);accent=choose(BLOOMS)
            with b.at([x,.83,z]):
                b.box([0,.017,0],[.245,.034,.47],"d6b988",WASHI,bevel=.006)
                b.box([0,.035,0],[.226,.007,.454],"f5e1c6",CLOTH,bevel=.003)
                if (i+j)%4==0:
                    temari(b,[0,.13,-.111],.089,c,j)
                else:
                    _jewel_case(b,[0,.04,-.111],c,col(c,IVORY,.46),i+(j+1))
                plumknot(b,[0,.04,.117],.063,[accent,GILT,CINNABAR],segments=90)
                _pearl_hook(b,[0,.051,.064],.008)
    _kurumi_facade(b)
    b.metadata["routes"]=[[-.044,[[-2.941,8.312],[0,7.283],[0,4.249],[-1.998,3.513],[-2.017,1.098],
                                    [-.873,.784],[0,.344],[-.066,-1.043]],0],
                          [0,[[.991,3.628],[1.869,3.55],[1.945,1.184],[.683,.452],[0,-.546],
                              [1.968,-.841],[1.961,-3.72],[1.428,-3.993],[0,-3.978],
                              [-1.922,-3.986],[-1.953,-.827],[-.512,-.602]],0]]
    points(b,knot=[-.066,-1.043,.38,-.87,0],ornaments=[.991,3.628,.51,-.569,0],gate=[-2.941,8.312,-.596,.077,-.044])
    return b


# to-an, 入江二丁目. The kiln, seven sample glazes and flower canopy
# follow the to-an visit in the Ishikawa tourism office's photo report.
def _flower_cluster(b,heads,colors):
    """Batch the tiny hanging buds, retaining the individual positions and tints."""
    # Each bud has a crimped collar and a twisted five-sided corolla.
    if not heads:
        return
    raw=np.array(heads)
    # Collapse buds whose centres sit inside a larger neighbour in this bunch.
    # Test overlap in the three radii of the two buds, not just a bounding cube.
    center,half=raw[:,:3],raw[:,3:6]
    separation=(center[None,:,:]-center[:,None,:])/(half[None,:,:]+half[:,None,:])
    overlaps=(separation*separation).sum(axis=2)<.433
    keep=~np.any(overlaps & (half[:,0,None]<half[None,:,0]),axis=1)
    raw=raw[keep]
    colors=np.asarray(colors)[keep]
    n=len(raw)
    x,y,z,r,h,d,phase=raw[:,:7].T
    t=np.arange(5)[None,:]*(tau/5)+phase[:,None]
    xyz=raw[:,:3,None]
    points=np.zeros((n,7,3))
    scale=1+.19*np.sin(3*t+phase[:,None])
    points[:,1:6,0]=r[:,None]*scale*np.cos(t)
    points[:,1:6,1]=h[:,None]*(-.175+.23*np.sin(2*t))
    points[:,1:6,2]=d[:,None]*scale*np.sin(t)
    points[:,0]=raw[:,7:10]-raw[:,:3]
    points[:,6,1]=-h
    points[:,6,2]=d*.16
    side=np.arange(5)+1
    next_side=side%5+1
    first=np.stack([side,side*0,next_side],1)
    last=np.stack([next_side,side*0+6,side],1)
    faces=np.concatenate([first,last])[None,:,:]+np.arange(n)[:,None,None]*7
    normal=norm(points/raw[:,None,3:6])
    tone=np.repeat(np.array(colors),7,axis=0)
    shade=np.tile([.729,1.021,.991,1.061,.954,1.075,.862],n)
    b.add(points+xyz.transpose(0,2,1),faces,tone,CLOTH,normal,shade=shade)


def _pendant_clear(x,y,z):
    """Draw back stray tendrils so they stop outside the glass pendants."""
    for u in [-2.54,-.267,2.636]:
        if abs(x-u)>.221:continue
        for v in [-3.166,-.295,2.622]:
            dx=x-u;dz=z-v
            if dx*dx+dz*dz<.221**2:
                k=.221/max(.00001,sqrt(dx*dx+dz*dz))
                x=u+k*dx;z=v+k*dz
    return V(x,y,z)


def dried_ceiling(b,w,d,h):
    """Preserved flowers, seed heads and eucalyptus hung upside down in dense bunches."""
    for x in np.arange(-w/2+.272,w/2,.51):
        b.box([x,h-.153,0],[.027,.023,d],"554840",METAL)
    # Deliberately group colours along long diagonal bands.
    leaves=[];variety=[]
    palettes=[("a1a053","73814b","767849","c1b45d"),("925374","c892a2","be737e","a84742"),
              ("f1d0a5","ccb198","d5a270","eed5ac"),("ac8854","d09e57","ce8329","c88042"),
              ("66539a","7754a4","985693","a571a0"),("869879","668559","61764e","a29672")]
    for x in np.arange(-w/2+.272,w/2,.51):
        for z in np.arange(-d/2+.193,d/2,.316):
            scale=U(.403,.817)*(.793 if abs(x)<.91 else 1)
            root=_pendant_clear(x,h-.128,z)
            heads=[];colors=[]
            tint=choose(palettes[int(1.185*x+.991*z+sin(z*1.83)+U(-.703,.734))%6])
            b.rod([x,h-.153,z],root-[0,.037,0],.007,"725741",ROPE,m=6)
            b.rod(root,root-[0,.171,0],.019,"846343",ROPE,s=.037,m=6)
            for i in range(11):
                end=root+[U(-.214,.212),-scale*U(.72,1.13),U(-.237,.236)]
                end=_pendant_clear(*end)
                for u in [-2.54,-.267,2.636]:
                    if abs(root[0]-u)>.601:continue
                    for v in [-3.166,-.295,2.622]:
                        delta=root-V(u,root[1],v)
                        if np.dot(delta,delta)<.6*.6:
                            normal=norm(delta)
                            reach=np.dot(end-V(u,end[1],v),normal)
                            if reach<.218:end+=normal*(.218-reach)
                b.rod(root,end,.0045,"7d7d45",WOOD,s=.0023,m=4)
                for j in range(6):
                    mid=end+(root-end)*U(.03,.69)
                    angle=U(0,tau)
                    l=U(.064,.181);r=l*U(.142,.441)
                    tip=mid+V(l*sin(angle),0,l*cos(angle))
                    if np.linalg.norm(tip-_pendant_clear(*tip))>.022:
                        angle+=pi
                    leaves.append([*mid,angle,l,r])
                    variety.append(choose(["94934a","6b7547","788058","ab9b6a",tint,tint]))
                if i%3:
                    for j in range(6):
                        v=end+[U(-.038,.038),U(-.057,.057),U(-.042,.043)]
                        r=U(.013,.038)
                        colors.append(C(tint)*U(.817,1.346))
                        joint=end+(root-end)*max(0,(v[1]+r*1.119-end[1])/(root[1]-end[1]))
                        heads.append([*v,r,r*1.119,r,U(-8,8),*joint])
                else:
                    for j in range(9):
                        v=end+[.026*sin(j*1.6),j*.012,.026*cos(j*1.6)]
                        colors.append(C(tint)*U(.913,1.315))
                        joint=end+(root-end)*((v[1]+.031-end[1])/(root[1]-end[1]))
                        heads.append([*v,.017,.031,.015,U(-8,8),*joint])
            _flower_cluster(b,heads,colors)
    # Each pressed leaf has a ridge with two swept-back wings.
    q=np.asarray(leaves)
    n=len(q)
    x,y,z,t,l,r=q.T
    f=np.stack([np.sin(t),-.654+0*t,np.cos(t)],1)*l[:,None]
    s=np.stack([np.cos(t),0*t,-np.sin(t)],1)*r[:,None]
    mid=f*.457
    ridge=mid+np.stack([0*l,l*.079,0*l],1)
    p=np.stack([f*0,mid-s,ridge,mid+s,f],1)+q[:,:3][:,None,:]
    faces=A([[0,1,2],[0,2,3],[1,4,2],[2,4,3]])[None,:,:]+np.arange(n)[:,None,None]*5
    b.add(p,faces,np.repeat([C(c)for c in variety],5,axis=0),CLOTH,
          shade=np.tile([.712,.893,1.097,.956,1.142],n))


def earthenware(b,p,r,h,c,style,quality=28):
    with b.at(p):
        shape=style%8
        profiles=[
            [(0,.38),(.076,.483),(.13,.468),(.22,.642),(.356,.796),(.572,.892),(.841,.96),(.948,1)],
            [(0,.343),(.137,.409),(.162,.389),(.193,.53),(.415,.782),(.81,.965),(.946,1.055)],
            [(0,.733),(.073,.79),(.156,.844),(.56,.932),(.96,.98)],
            [(0,.703),(.114,.681),(.246,.874),(.58,1.026),(.737,.945),(.883,.677),(.958,.68)],
            [(0,.461),(.07,.53),(.12,.579),(.284,.865),(.44,.946),(.58,.856),(.693,.531),(.809,.342),(.953,.382)],
            [(0,.551),(.062,.61),(.137,.64),(.274,.897),(.477,.991),(.72,.92),(.801,.728),(.884,.521),(.954,.586)],
            [(0,.493),(.088,.614),(.197,.771),(.553,.852),(.889,.82),(.954,.853)],
            [(0,.427),(.053,.461),(.109,.414),(.203,.503),(.586,.802),(.723,.899),(.901,.871),(.965,.929)]]
        profile=profiles[shape]
        outline=[(.002,0)]+[(h*i,r*t) for i,t in profile]
        edge=profile[-1][1]
        outline.extend([(h,r*edge*.99),(h*.998,r*(edge-.051)),(h*.956,r*(edge-.083))])
        outline.extend([(h*(i+.041),r*(t-.095)) for i,t in profile[-2:1:-1]])
        outline.extend([(h*.178,r*.184),(h*.165,0)])
        m=max(28,quality)
        b.lathe(O,outline,c,PORCELAIN,m=m)
        b.ring([0,h*.983,0],r*(edge-.01),.0014,col(c,"d8bb8e",.334),GLAZE,m=m,minor=5)
        if shape%3!=2:
            j,t=profile[-3]
            b.ring([0,h*j,0],r*t,.0018,col(c,"eee1b7",.414),GLAZE,m=m,minor=4)
        if shape in (5,6):
            for s in (TWO if shape==5 else (1,)):
                pts=np.array([[.744,.784,0],[1.055,.846,0],[1.218,.719,0],[1.184,.511,0],
                              [.966,.351,0],[.743,.339,0]])*[s*r,h,1]
                b.tube(pts,r*.061,c,PORCELAIN,10,3)
        if shape in (4,7):
            j,t=profile[-4]
            for dy in (-.013,.015):
                b.ring([0,h*(j+dy),0],r*t,.0023,col(c,"c8a065",.536),GLAZE,m,5)


def _throwing_dish(b,x,y,z,r,h,c):
    """Small plate in wet clay, with the foot and the throwing lines still visible."""
    with b.at([x,y,z]):
        profile=[(0,.381),(.067,.403),(.172,.432),(.217,.553),(.371,.688),(.672,.855),(.977,.972),
                 (1,.998),(.998,1.012),(.951,1.017),(.897,1.0),(.873,.956),(.61,.814),
                 (.435,.637),(.354,.547),(.33,.439),(.281,.218),(.262,.001)]
        # The inner wheel marks are shallow ridges rather than dark paint.
        b.lathe(O,[(h*a,r*d) for a,d in profile],c,GLAZE,m=52)
        hoop(b,.404*r,.067*h,.0022,C(c,.853),PASTE,44)
        for a,d in [(.354,.553),(.444,.643),(.617,.817),(.876,.957),(.987,.978)]:
            hoop(b,r*d,h*a,.00105,col(c,IVORY,.241),GLAZE,48)


def _wheel_pedal(b,x):
    """Foot lever, linkage, cable and rubber ridges."""
    with b.at([x,0,.452]):
        b.box([0,.015,0],[.158,.029,.264],"44413f",METAL,bevel=.006)
        for q in TWO:
            b.box([q*.065,.043,-.094],[.021,.059,.044],"756e65",METAL,bevel=.005)
        b.rod([-.079,.067,-.091],[.079,.067,-.091],.011,"9f927f",METAL,m=16,cap=True)
        with b.at([0,.058,.007],rx(.181)):
            b.box(O,[.121,.032,.227],"68625d",METAL,bevel=.008)
            for j in range(10):
                b.box([0,.018,(j-4.5)*.021],[.112,.006,.009],"393937",PLAIN,bevel=.002)
    side=1 if x>0 else -1
    b.tube([[x,.054,.341],[x+.018*side,.021,.268],[x+.012*side,.016,.055],
            [.323*side,.086,.014],[.274*side,.146,0]],.0072,"4a413a",ROPE,8,5,cap=True)
    b.barrier(x,.452,.286,.391)


def _casting_wheel(b,n):
    """Split yellow splash collector, ledges and centred concentric wheel head."""
    pan="dfb77d"
    b.lathe([0,.462,0],[(0,.182),(.018,.254),(.041,.266),(.137,.302),(.162,.312),(.17,.311),
             (.177,.304),(.171,.291),(.166,.286),(.055,.249),(.042,.217),(.036,.184),(.04,.01)],pan,GLAZE,56)
    hoop(b,.306,.633,.0032,"ead1a4",GLAZE,56)
    hoop(b,.263,.506,.0043,"d4a567",GLAZE,52)
    b.rod([0,.503,0],[0,.57,0],.157,"716e68",METAL,m=48,cap=True)
    b.lathe(O,[(.554,.122),(.565,.179),(.596,.183),(.606,.181),(.609,.176),(.609,.001)],
            "aca8a0",METAL,56)
    for i,r in enumerate([.064,.088,.116,.139,.156,.174,.178]):
        hoop(b,r,.609,.0011,"c7c2b5" if i%2 else "88867d",METAL,56)
    # A curved recess is cut into the working tray for the turning disc.
    q=rect(-.306,-.399,.306,-.097)
    q=q.difference(Point(0,0).buffer(.259,quad_segs=18))
    b.slab(q,.579,.596,"e9c183",GLAZE)
    b.box([0,.604,-.392],[.614,.043,.017],"dfb377",GLAZE,bevel=.005)
    for side in TWO:
        b.box([side*.3,.601,-.249],[.017,.047,.305],"e7be80",GLAZE,bevel=.005)
        b.box([side*.275,.606,-.102],[.058,.032,.015],"dfbf8b",GLAZE,bevel=.004)
        b.box([side*.299,.62,0],[.027,.048,.015],"ecc78d",GLAZE,bevel=.004)
        b.rod([side*.308,.621,-.012],[side*.308,.621,.012],.007,"c1a979",BRASS,m=12,cap=True)
    for j in [-1,0,1]:
        b.box([j*.163,.611,-.341],[.016,.031,.101],"dfb479",GLAZE,bevel=.005)
    with b.at([-.222,.596,-.291]):
        b.lathe(O,[(0,.038),(.014,.041),(.085,.061),(.093,.062),(.095,.057),
                   (.089,.053),(.019,.037),(.014,.001)],"a2b4b9",GLAZE,28)
        b.rod([0,.069,0],[0,.074,0],.049,"b9af94",GLAZE,m=28,cap=True)
        b.rod([-.006,.028,0],[.024,.199,-.019],.0051,"997245",WOOD,m=12,cap=True)
        b.rod([.024,.198,-.019],[.026,.214,-.02],.007,"70513a",BARK,s=.0027,m=12)
    b.ellipsoid([.222,.619,-.29],[.041,.031,.062],"daba79",PASTE,16,8,a=.162)
    b.box([.082,.602,-.348],[.107,.012,.036],"a47449",WOOD,bevel=.005)
    b.rod([.139,.605,-.348],[.163,.607,-.336],.0024,"d0b773",BRASS,m=10)
    for j in range(2):
        b.rod([-.143,.602,-.325-.034*j],[-.021,.602,-.325-.034*j],
              .0049,"b38453",WOOD,s=.0022,m=12,cap=True)
    # The featured wheel presents the same small-saucer exercise as the visit.
    if n==1:
        _throwing_dish(b,0,.611,0,.116,.077,"d7bd94")
    elif n in (0,3):
        b.ellipsoid([0,.638,0],[.087,.053,.088],"bfaf94",PASTE,m=32,n=16,irreg=.131)
    elif n in (2,4):
        b.lathe([0,.61,0],[(0,.083),(.018,.089),(.04,.061),(.071,.043),(.126,.032),(.136,.026),(.14,.001)],
                "c6af8b",PASTE,36)
    else:
        earthenware(b,[0,.61,0],.091,.1,"d3bd99",n%4,36)


def potter(b,p,n):
    with b.at(p):
        c="91908c" if n%3 else "81807f"
        if n==5:
            b.lathe(O,[(.008,.202),(.019,.213),(.039,.239),(.413,.239),(.451,.228),(.463,.208)],
                    c,METAL,48)
            for y in [.032,.413]:
                hoop(b,.24,y,.005,"696963",METAL,48)
        else:
            b.box([0,.247,0],[.547,.429,.511],c,METAL,bevel=.026)
            b.box([0,.456,0],[.537,.028,.503],"aaa59c",METAL,bevel=.008)
            for s in TWO:
                b.box([s*.27,.255,0],[.016,.303,.396],C(c,.935),METAL,bevel=.004)
                for j in range(5):
                    b.box([s*.279,.174+j*.023,-.042],[.006,.009,.183],"56534f",METAL,bevel=.001)
                for q in TWO:
                    for y in [.139,.373]:
                        b.rod([s*.276,y,.153*q],[s*.284,y,.153*q],.0048,"c3baaa",METAL,m=10,cap=True)
                    b.rod([s*.213,.005,.196*q],[s*.213,.056,.196*q],.024,"383735",PLAIN,m=16,cap=True)
                b.box([s*.172,.341,.256],[.103,.077,.021],"4c443d",SLATE,bevel=.005)
                b.rod([s*.172,.341,.263],[s*.172,.341,.278],.023,"a49779",METAL,m=24,cap=True)
                b.rod([s*.172,.341,.275],[s*.172,.341,.297],.018,
                      "e1d1b0" if s<0 else CINNABAR,GLAZE,m=24,cap=True)
            b.box([0,.244,.254],[.123,.057,.018],"454442",METAL,bevel=.007)
            b.rod([-.055,.25,.272],[.055,.25,.272],.01,"82796e",METAL,m=14,cap=True)
            b.box([0,.137,.258],[.14,.065,.006],"e6dec6",PAPER,bevel=.002)
            b.label([0,.138,.262],.114,.035,"№ "+str(n+1),"53453d",ts="sans")
        with b.at([0,.265,-.236],pi):
            b.box([0,.064,0],[.159,.063,.051],"605d5c",METAL,bevel=.015)
            b.box([0,.066,.017],[.13,.041,.025],"393634",PLAIN,bevel=.009)
            b.rod([-.069,.086,.021],[.069,.086,.021],.009,"aaa094",METAL,m=16,cap=True)
        _casting_wheel(b,n)
        b.barrier(0,-.045,.807,.906)
        _wheel_pedal(b,.353 if n in (1,3,6) else -.353)
        # The main stool is pulled to the left to leave the saucer in view.
        x,z=(-.651,.161) if n==1 else (0,.654)
        with b.at([x,0,z],-1.412 if n==1 else 0):
            table(b,O,.359,.322,.424,"a97956")
            for q in TWO:
                b.box([.094*q,.117,0],[.039,.042,.209],"916043",WOOD,bevel=.005)
                b.box([0,.117,.079*q],[.211,.043,.041],"83543a",WOOD,bevel=.005)


def _kiln_elements(b,p,w,n=11):
    with b.at(p):
        t=np.linspace(0,1,n*10+1)
        y=.111*np.sin(t*n*tau)
        x=(t-.5)*w
        b.tube(np.stack([x,y,x*0],1),.0044,"7e5036",METAL,6)
        for j in range(n):
            for s in TWO:
                px=(j+.25+.5*(s<0))*w/n-w*.5
                b.rod([px,s*.102,-.019],[px,s*.102,.007],.005,"70412d",BRASS,m=8,cap=True)


def _sample_kiln(b,wares):
    """A cold open kiln on a masonry plinth with a lined door and stacked setters."""
    ivory="f1dab1"
    b.box([0,.178,.292],[1.199,.251,.887],"776256",METAL,bevel=.017)
    b.box([0,1.051,-.116],[1.158,1.523,.106],ivory,STONE,bevel=.007)
    for s in TWO:
        b.box([.55*s,1.031,.296],[.127,1.494,.825],"54443c",METAL,bevel=.016)
        for j in range(9):
            b.box([.524*s,.39+.148*j,.329],[.141,.145,.794],C(ivory,.911+.026*cos(j+s)),STONE,bevel=.003)
        for v in [-.008,.596]:
            b.box([s*.493,.071,v],[.121,.104,.113],"463832",METAL,bevel=.007)
        with b.at([s*.444,1.106,.303],-s*pi/2):
            for t in TWO:
                _kiln_elements(b,[0,.223*t,0],.63,7)
    b.box([0,.322,.335],[1.129,.051,.766],"ead3a7",STONE,bevel=.003)
    b.box([0,1.882,.288],[1.186,.047,.818],"6a5644",METAL,bevel=.009)
    for j in range(13):
        # Shallow fan of firebricks above the entrance.
        a=(j-6)*.071
        with b.at([1.035*sin(a),.682+1.035*cos(a),.318],rz(-a)):
            b.box([0,.024,0],[.074,.122,.815],"e9cf9f",STONE,bevel=.003)
            b.box([0,.113,0],[.083,.064,.803],"66523e",METAL,bevel=.004)
    for j in range(4):
        _kiln_elements(b,[0,.515+j*.304,-.043],.834)
    for j in range(5):
        y=.373+j*.17
        b.box([0,y,.326],[.799,.026,.598],"c4b295",STONE,bevel=.004)
        if j<4:
            for s in TWO:
                for q in TWO:
                    b.box([.365*s,y+.084,.326+.217*q],[.056,.148,.062],"e6cdab",STONE,bevel=.004)
        for k in range(3):
            c,r,h=wares[j][k]
            for q in TWO:
                t=col(c,["eee1c6","995840","db7d53","54443c","bf7556"][(j+k+q)%5],.751)
                with b.at([(k-1)*.214,y+.014,.327+q*.151]):
                    b.lathe(O,[(0,r*.366),(.009,r*.4),(.048,r*.927),(.066,r),
                               (.066,r*.933),(.033,r*.606),(.019,.001)],t,GLAZE,24)
    # A tall door opens toward the front wall and leaves the central aisle open.
    with b.at([.624,.277,.704],-pi/2):
        b.box([.592,.78,-.012],[1.194,1.571,.127],"594d41",METAL,bevel=.013)
        for j in range(5):
            for k in range(3):
                b.box([.219+.374*k,.173+j*.303,.054],[.371,.299,.075],ivory,STONE,bevel=.003)
            _kiln_elements(b,[.591,.176+j*.303,.108],.982)
        for y in [.089,.744,1.45]:
            b.rod([0,y-.069,0],[0,y+.069,0],.041,"b28a53",BRASS,m=20,cap=True)
        for y in [.631,.94]:
            b.rod([1.128,y,-.138],[1.128,y,-.038],.015,"916b4a",BRASS,m=14)
        b.rod([1.128,.617,-.138],[1.128,.95,-.138],.022,"49372c",WOOD,m=18,cap=True)
        b.barrier(.574,.004,1.418,.453)
    b.box([0,.182,.738],[.617,.143,.023],"d3ad78",BRASS,bevel=.004)
    b.label([0,.183,.752],.497,.077,"九谷焼・窯","614029",ts="serif")
    b.barrier(0,.334,1.433,1.13)


def _toan_rack(b,j,wares):
    """Punched-angle racks, drying boards and finished ceramics."""
    steel="d6d5ca"
    for s in TWO:
        for z in [-.397,-.013]:
            x=.628*s
            b.box([x,1.157,z],[.029,2.268,.026],steel,METAL,bevel=.003)
            b.box([x-.016*s,1.157,z-.013],[.03,2.265,.006],"bdbab2",METAL)
            if z>-.1:
                for k in range(32):
                    b.box([x-.002*s,.151+k*.065,z+.014],[.008,.017,.003],"736a5d",METAL)
            b.rod([x,-.036,z],[x,.054,z],.019,"7d766e",METAL,m=16)
            b.rod([x,-.062,z],[x,-.028,z],.027,"514d49",PLAIN,m=16,cap=True)
    for i,row in enumerate(wares):
        y=.31*i+.25
        b.box([0,y,-.216],[1.253,.029,.441],"d8d2cb",METAL,bevel=.005)
        b.box([0,y-.016,.003],[1.271,.048,.023],steel,METAL,bevel=.003)
        for q in TWO:
            b.rod([q*.585,y-.019,.009],[q*.585,y-.019,.024],.0064,"968872",BRASS,m=12,cap=True)
        if i in (2,4):
            b.box([-.452,y-.017,.017],[.221,.044,.011],"e6dabc",WASHI,bevel=.002)
            b.label([-.452,y-.017,.024],.202,.027,["小　皿","湯　呑","鉢","花　器","茶　碗"][(i+j)%5],
                    "625043",ts="serif")
        if i==0:
            # Bagged clay and kiln boards on the bottom shelves.
            for q in [-1,0,1]:
                x=q*.396
                if j%2:
                    for k in range(5):
                        b.box([x,y+.034+.032*k,-.209],[.377,.031,.353],C("c3a275",.95+.044*cos(k+j)),
                              WOOD,a=.013*sin(j+k),bevel=.004)
                else:
                    b.box([x,y+.098,-.208],[.354,.157,.31],"a38a70",PASTE,bevel=.064)
                    b.box([x,y+.102,-.207],[.368,.173,.32],"dae1db",GLASS,bevel=.047)
                    b.box([x,y+.098,-.044],[.121,.056,.013],"e8decb",WASHI)
        elif i==6:
            for k in range(3):
                x=(k-1)*.38
                c,r,h=row[k]
                if j%2:
                    b.box([x,y+.079,-.216],[.26,.126,.269],"b49d7c",WOOD,bevel=.008)
                    b.box([x,y+.153,-.216],[.277,.031,.281],"caaf88",WOOD,bevel=.005)
                    b.box([x,y+.093,-.076],[.098,.046,.006],"e5be93",WASHI)
                else:
                    plate(b,[x,y+.016,-.216],.162,.042,c,PORCELAIN)
        else:
            for k,(c,r,h) in enumerate(row):
                typ=(k+3*i+j)%8
                x=(k-2)*.237
                with b.at([x,y+.016,-.214+.043*sin(4*k+j)]):
                    if (i+j+k)%4==0:
                        for q in range(3):
                            b.lathe([0,.042*q,0],[(0,.036),(.012,.042),(.039,.075),(.066,.092),(.07,.088),
                                    (.023,.046),(.021,.001)],col(c,"f7e2c4",.154*q),PORCELAIN,m=24)
                    else:
                        earthenware(b,O,min(.09,r),h,c,typ,28)
    _rail_spots(b,[0,2.337,.349],1.111,2,.48)
    b.barrier(0,-.184,1.326,.732)


def _glaze_bench(b):
    # Actual glaze samples, laid out on a low board next to the pouring pail.
    b.box([0,.012,0],[.823,.024,.442],"ad7750",WOOD,bevel=.009)
    for q in TWO:
        b.box([0,.032,q*.217],[.824,.043,.02],"b88b5c",WOOD,bevel=.003)
        b.box([q*.404,.032,0],[.018,.043,.428],"b98a5c",WOOD,bevel=.003)
    for i,c in enumerate(["ab9f94","efe3cb","e8b4b0","b9d48b","edce52","554645","91bdc4"]):
        x=(i-1)*.218 if i<3 else (i-4.5)*.182
        z=-.102 if i<3 else .096
        r=.08 if i<3 else .072
        b.lathe([x,.025,z],[(0,r*.438),(.012,r*.56),(.041,r*.828),(.069,r),(.071,r*.966),
                           (.068,r*.901),(.017,r*.45),(.013,.001)],c,GLAZE,32)
    with b.at([.683,0,.036]):
        b.lathe(O,[(0,.143),(.02,.144),(.204,.163),(.217,.17),(.226,.167),(.225,.147),
                   (.193,.147),(.021,.131)],"ebe6dc",PLAIN,36)
        b.rod([0,.146,0],[0,.154,0],.145,"c3af8e",PASTE,m=32,cap=True)
        for y in [.022,.174,.212]:
            hoop(b,.144+y*.101,y,.0041,"d5c8b2",PLAIN,m=28)
        with b.at([-.033,.163,.016],rz(.314)):
            b.rod([0,0,0],[0,.281,0],.007,"ab9f8b",METAL,m=16)
            b.rod([0,.23,0],[0,.312,0],.011,"996b46",WOOD,m=20,cap=True)
            b.ellipsoid(O,[.045,.021,.047],"bcc1bb",METAL,24,10)
    _label_stand(b,[-.667,.004,.128],"釉薬見本",.317,.098)
    for j in range(3):
        with b.at([-.808+j*.14,.004,-.081]):
            b.lathe(O,[(0,.041),(.024,.052),(.078,.054),(.088,.04),(.094,.033),(.094,0)],
                    ["758a7a","a58061","555277"][j],GLAZE,24)
            b.rod([0,.094,0],[0,.104,0],.043,"bf9b69",WOOD,m=24,cap=True)


def _log_stump(b,p,r=.204,h=.432):
    with b.at(p):
        b.lathe(O,[(.003,r*.973),(.012,r*1.02),(.238*h,r),(.766*h,r*.946),
                   (h-.004,r*.946),(h,r*.912),(h,.003)],"a06e4c",WOOD,32)
        b.rod([0,h-.003,0],[0,h+.001,0],r*.897,"caa275",WOOD,m=28,cap=True)
        for j in range(5):
            hoop(b,r*(.117+.15*j),h+.001,.0016,"a97a55",WOOD,m=28)
        for j in range(33):
            a=j*tau/33
            b.beam([r*cos(a),.014,r*sin(a)],[r*.948*cos(a+.047),h-.016,r*.948*sin(a+.047)],
                   .007+.004*sin(j),.004,C("825537",.91+.321*sin(j*2)),BARK)


def _toan_street(b):
    """Blue-grey plaster, the two storey workshop and its lower return bay."""
    shopfront(b,8.066,9.215,3.528,"to-an","764c34",None,opening=1.867,modern=True,
              lantern=False,glass=2,sign=False)
    blue="57616a"
    with b.at([0,0,4.6075]), detail_scope(b,"to-an street"):
        # Framed open bay flanked by the dark vertical screen and timber plaque.
        b.box([0,2.886,.104],[8.081,1.269,.212],blue,60,bevel=.009)
        b.box([0,2.881,-.117],[8.021,1.214,.112],"e6dfcd",60,bevel=.006)
        for s in TWO:
            x=2.496*s
            b.box([x,1.154,.113],[3.033,2.317,.197],blue,60,bevel=.009)
            b.box([x,.127,.138],[3.08,.226,.181],"988b79",STONE,bevel=.006)
            b.box([x,1.211,-.124],[3.035,2.345,.117],"e5dec9",60,bevel=.007)
            b.box([s*.943,1.12,.152],[.103,2.265,.167],"714630",WOOD,bevel=.005)
            b.box([s*.972,1.132,-.142],[.105,2.276,.162],"744a34",WOOD,bevel=.005)
            b.box([s*2.48,3.382,-.114],[3.077,.084,.101],"573e2b",WOOD,bevel=.005)
            b.barrier(s*2.475,.021,3.326,.817)
        b.box([0,2.261,.133],[2.227,.102,.163],"613b26",WOOD,bevel=.005)
        b.box([-2.525,1.433,.226],[2.241,1.824,.055],"3a3330",WOOD,bevel=.008)
        for i in range(18):
            x=-3.568+i*.123
            b.box([x,1.442,.271],[.065,1.867,.064],C("7a5036",.936+.168*cos(2*i)),WOOD,bevel=.004)
        with b.at([1.539,1.769,.224]):
            b.box(O,[.571,.484,.072],"ad7757",WOOD,bevel=.006)
            b.label([0,.072,.039],.431,.151,"to-an","f9eee2",ts="serif")
            b.label([0,-.081,.039],.426,.049,"九谷焼  陶芸体験","efdfcd",ts="sans")
        # The tall upper workshop opens above the entry; the annex eave is lower.
        b.box([-.922,4.282,-1.439],[6.277,2.012,3.312],blue,60,bevel=.009)
        b.box([-.922,5.304,-1.221],[6.531,.127,3.969],"433d39",WOOD,bevel=.007)
        for x in [-2.374,1.331]:
            b.box([x,4.184,.249],[1.47,1.186,.084],"594134",WOOD,bevel=.006)
            facing(b,[x,4.187,.293],1.31,1.082,"72878d")
            for q in range(12):
                u=x+(q-5.5)*.116
                b.box([u,4.165,.33],[.051,1.121,.052],"6b543d",WOOD,bevel=.003)
        b.box([3.112,3.542,-.831],[2.201,.148,2.681],"604433",WOOD,bevel=.007)
        for x in np.arange(-3.81,2.071,.373):
            b.box([x,5.198,.474],[.063,.117,.569],"463932",WOOD,bevel=.005)
        b.box([-.667,2.626,.602],[5.382,.157,1.15],"583d2c",WOOD,rx(.094),bevel=.006)
        b.box([-.667,2.741,.605],[5.534,.087,1.214],"433e39",METAL,rx(.094),bevel=.006)
        for x in [-2.721,1.781]:
            b.box([x,.061,.883],[.265,.211,.282],"928675",STONE,bevel=.012)
            b.rod([x,.065,.883],[x,2.599,.883],.054,"654632",WOOD,m=24)
            b.beam([x,2.164,.883],[x,2.609,.215],.073,.08,"744c35",WOOD,up=X,bevel=.003)
            b.barrier(x,.84,.493,.591)
        with b.at([1.994,-.044,.526]):
            _log_stump(b,O,.192,.54)
        b.barrier(2.037,.526,.612,.693)
        b.barrier(2.387,.542,.483,.442)
        with b.at([-1.104,-.044,.552]):
            b.lathe(O,[(0,.087),(.017,.107),(.171,.113),(.187,.102),(.191,.069),(.181,.065)],
                    "a9aaa1",METAL,28)
            b.tube([[-.084,.174,0],[-.082,.247,0],[0,.271,0],[.083,.244,0],[.087,.176,0]],
                   .008,"959999",METAL,10,4)
            b.rod([-.094,.063,0],[-.258,.197,0],.027,"a5a8a2",METAL,s=.013,m=16)
        for j in range(9):
            with b.at([-2.947+j*.241,-.044,.827]):
                rock(b,O,[.134,.087+.014*cos(j),.113],moss=.082)
        b.barrier(-1.913,.722,2.425,.771)
        # Original lettering on a round roadside sign.
        with b.at([2.696,0,.852]):
            b.rod([.205,-.043,0],[.205,1.319,0],.017,"b4aa97",METAL,m=16)
            b.tube([[.205,1.301,0],[.198,1.383,0],[.125,1.401,0],[-.259,1.398,0]],
                   .017,"b4aa97",METAL,12,4)
            b.rod([-.041,1.336,0],[-.041,1.404,0],.012,"aa9673",BRASS,m=16)
            b.rod([-.041,1.113,-.022],[-.041,1.113,.022],.227,"7d8280",METAL,m=40,cap=True)
            b.label([-.041,1.116,.025],.34,.137,"to-an","fff2df",ts="serif")
        b.barrier(2.687,.908,.728,.511)


def _toan_interior(b):
    # Light-coloured plaster floor in the renovated house, above the timber bed.
    bed(b,0,0,8.009,9.163,"d8cbb6",60,.011,.012)
    for x in [-3.915,-2.662,-.718,1.307,3.804]:
        b.box([x,1.779,-4.449],[.092,3.472,.107],"895c3e",WOOD,bevel=.005)
    # The garden greenery sits behind the solid sill, clear of the studio.
    b.box([0,.225,-4.43],[7.989,.434,.327],"d7c7ae",60,bevel=.008)
    b.box([0,.454,-4.402],[8.012,.042,.405],"86583e",WOOD,bevel=.005)
    b.box([0,.069,-4.259],[8.012,.118,.049],"875a3d",WOOD,bevel=.006)
    b.barrier(0,-4.436,7.987,.644)
    b.barrier(3.699,-4.173,.936,.734)
    b.barrier(3.24,4.133,1.878,.868)
    _log_stump(b,[-3.238,.011,-3.794],.238,.527)
    for x in [-3.194,2.53]:
        with b.at([x,.013,4.361],pi):
            b.box([0,1.514,.013],[1.093,.655,.043],"835637",WOOD,bevel=.006)
            b.box([0,1.514,.04],[1.041,.609,.019],"eae3ce",WASHI,bevel=.003)
            b.label([0,1.661,.052],.954,.112,"to-an" if x<0 else "九谷焼体験","644d42",ts="serif")
            for j in range(5):
                c=["cc9e89","dab055","7e9a7b","6392aa","4c4640"][j]
                b.rod([(j-2)*.172,1.398,.048],[(j-2)*.172,1.398,.077],.058,c,GLAZE,m=24,cap=True)
            b.barrier(0,.013,1.182,.365)
    # Vents, glaze colour labels and boards on the workbench.
    with b.at([-3.927,0,2.946],pi/2):
        b.box([0,1.183,.08],[1.489,.241,.053],"684936",WOOD,bevel=.007)
        b.label([0,1.187,.11],1.144,.102,"成形　・　乾燥　・　焼成","ecd8b5",ts="serif")
        with b.at([0,.727,.364]):
            _glaze_bench(b)
    for t in [-1.516,1.089]:
        b.box([-3.986,1.887,t],[.063,2.296,2.504],"e9ddc7",SHOJI)
    # An inspection ledge in front of the window next to the ware racks.
    for j in range(3):
        t=-3.235+j*1.689
        b.box([4.004,1.293,t],[.032,2.051,1.649],"bdcfd1",SHOJI)
        for q in TWO:
            b.box([3.996,1.293,t+q*.813],[.039,2.117,.051],"986243",WOOD)


def toan():
    b=location("toan","to-an　九谷焼体験",[-1.954,2.286,-.427,-.105,0],fov=61)
    interior(b,8.066,9.215,3.528,wall="eee3d5",wood="976a4d",planks="e4d3bc",modern=True,
             ceiling="754835",lights=None,garden=9.06,front=False)
    # Tall glazing, metal racks with samples in different stages of firing.
    dried_ceiling(b,7.979,8.92,3.542)
    for x in [-2.54,-.267,2.636]:
        for z in [-3.166,-.295,2.622]:
            with b.at([x,3.49,z]):
                d=U(.703,1.132)
                b.rod(O,[0,-d,0],.0058,"5e4736",ROPE,6/1000)
                b.rod([0,-d-.047,0],[0,-d,0],.043,"673b23",BRASS,m=14,cap=True)
                b.ellipsoid([0,-d-.127,0],[.043,.067,.043],"ffebc6",MILK,24,12)
                b.lathe([0,-d-.127,0],[(-.119,.003),(-.112,.044),(-.091,.076),(-.054,.092),
                        (.004,.091),(.043,.074),(.081,.044),(.111,.034)],"f8e6cf",GLASS,m=32)
                for y in [.084,.097,.107]:
                    hoop(b,.044,-d-.127+y,.0031,"836b44",BRASS,m=22)
                b.light([0,-d-.164,0],3.162,"ffe9be",.73)
    for j in range(6):
        # Draw the same colours and sizes even where the lower tier holds raw clay.
        ware=[]
        for i in range(7):
            row=[]
            for k in range(5):
                c=choose(["f6ebd8","e7d6c2","c9d3c3","8ea4ac","ccba9e","ceb89f","f5e1c6","eee7d2"])
                row.append((c,U(.066,.101),U(.083,.147)))
            ware.append(row)
        if j==5:
            with b.at([3.778,.013,3.242],-pi/2):
                _sample_kiln(b,ware)
        else:
            with b.at([3.565,.066,(j-2.5)*1.284],-pi*.5):
                _toan_rack(b,j,ware)
    # Arc of workstations surrounding a clear central demonstration space.
    wheels=[(-1.865,-2.766,-2.532),(.086,-2.768,0),(1.967,-2.766,2.584),
            (-2.188,-.688,-1.586),(2.162,-.677,1.512),(.018,1.899,.031),
            (-1.904,.861,-.812),(1.931,1.434,.664)]
    for i,(x,z,ang) in enumerate(wheels):
        with b.at([x,.013,z],ang):
            potter(b,O,i)
    with b.at([-3.935,0,.315],pi*.5):
        for x in np.arange(-2.739,3,1.332):screen(b,[x,1.829,0],1.33,1.897,"915731","c5d2ca",.921,.457,True)
        for x in np.arange(-3.247,3.391,.069):
            b.box([x,1.866,-.033],[.049,2.164,.03],"967262",WOOD)
        for x in [-2.642,1.684]:
            table(b,[x,0,.36],1.989,.548,.723,"c39159")
            for i in range(7):
                r=.091
                tint=choose(["457876","c56d4c","b6b799","6478a3"])
                if x>0:
                    earthenware(b,[x+(i-3)*.271,.728,.341],r,.111,tint,i,30)
    for x,y,z in [(-3.238,.539,-3.794),(1.251,-.044,5.066),(-1.521,-.046,5.143)]:
        sprig(b,[x,y,z],.641)
        b.barrier(x,z,1.093,1.112)
    with detail_scope(b,"to-an samples"):
        _toan_interior(b)
    _toan_street(b)
    _craft_lane(b,8.066,9.215,3.528,24.11,5.894,"stone",True)
    b.metadata["routes"]=[[-.044,[[-1.236,8.216],[0,6.207],[0,4.287],[-1.249,3.174],[-1.169,2.216],
                                    [-.909,.729],[-.28,-.382],[-.05,-1.586]],0],
                          [0,[[-1.954,2.286],[-1.161,2.18],[-.75,.679],[1.136,.513],[1.253,-1.392],
                              [0,-1.534],[-1.182,-1.46],[-1.08,-.235]],0]]
    points(b,wheel=[-.05,-1.586,-.16,-.709,0],gallery=[1.136,.513,-1.186,-.084,0],flowers=[-.28,-.382,-.395,.37,0],
           door=[-1.236,8.216,-.253,.096,-.044])
    return b


# 奥田染色「茜や」, aka the ten-step demonstration walk. The stencil workshop
# photographs at akaneya-web.com/taiken.html show ivory totes and five dyes.
def _akaneya_station(b,step,name):
    """A section of the continuous exhibit. The eye-level frames are double rebated."""
    for s in TWO:
        b.box([.846*s,1.198,.019],[.049,2.399,.169],"593728",WOOD,bevel=.004)
        b.box([-.111+s*.616,1.691,.067],[.023,1.036,.039],"996138",WOOD,bevel=.005)
        b.box([-.111,1.691+s*.51,.068],[1.251,.027,.042],"825739",WOOD,bevel=.004)
        b.box([-.111,1.691+s*.481,.073],[1.189,.008,.019],"c0955e",BRASS)
        b.rod([-.104+s*.546,2.216,.086],[-.104+s*.546,2.216,.097],.009,"a58c62",BRASS,m=14,cap=True)
        b.box([.702+s*.122,1.627,.131],[.006,1.562,.009],"e1a776",SILK)
        b.box([s*.433,.453,.362],[.829,.686,.036],"885436",WOOD,bevel=.005)
        for j in range(2):
            x=.433*s
            y=.287+.333*j
            b.box([x,y,.379],[.788,.305,.027],"674632",WOOD,bevel=.004)
            b.box([x,y,.395],[.745,.279,.022],"81583b",WOOD,bevel=.006)
            for dx in [-.081,.081]:
                b.rod([x+dx,y+.044,.403],[x+dx,y+.044,.438],.009,"947441",BRASS,m=14)
            b.rod([x-.088,y+.044,.438],[x+.088,y+.044,.438],.0085,"a97e4a",BRASS,m=16,cap=True)
    b.box([0,.041,.309],[1.737,.082,.093],"513427",WOOD,bevel=.006)
    b.box([0,.811,.389],[1.75,.048,.036],"875237",WOOD,bevel=.006)
    b.box([-.104,2.326,.156],[1.268,.094,.253],"805538",WOOD,bevel=.007)
    b.box([-.104,2.272,.182],[1.161,.026,.11],"ffebc7",MILK,bevel=.005)
    _sample_card(b,[-.432,1.052,.069],.521,.191,"加賀五彩",step)
    b.box([.198,1.052,.071],[.639,.185,.021],"eee2c4",WASHI,bevel=.004)
    b.label([.199,1.069,.085],.512,.063,name,"7d352b",ts="serif")
    b.box([.194,1.012,.087],[.491,.004,.003],"ae844d",BRASS)
    # A small process-specific object sits by the paper, not behind the sample.
    with b.at([-.244,.852,.261]):
        if step<2:
            for j in range(4):
                x=np.linspace(-.204,.214,18)
                b.tube(np.stack([x,.001+.0005*x,.034*np.sin(17*x+j*.51)-.01],1),.0014,
                       ["4d5b6d","a3907d"][j%2],CLOTH,6)
            b.box([.236,.004,0],[.022,.008,.129],"805233",WOOD,a=.129,bevel=.003)
            for i in range(6):
                b.box([.227+.0025*i,.008,.049-.019*i],[.009,.002,.002],"d4b579",WOOD)
        elif step in (2,5):
            for j in range(3):
                with b.at([-.138,.023,(j-1)*.043],rz(-pi/2)):
                    b.rod(O,[0,.206,0],.018,"ce985c",WASHI,s=.003,m=24,cap=True)
                    b.rod([0,.199,0],[0,.241,0],.0034,"84613c",BRASS,s=.001,m=20,cap=True)
                    b.ring([0,.047,0],.015,.002,"764733",ROPE,20,4)
        elif step in (3,6):
            for j,c in enumerate(DYESTUFFS):
                pigment_dish(b,[(j-2)*.109,.004,.014*cos(j*3)],c)
        elif step in (4,7):
            for j in [-1,0,1]:
                x=j*.154
                b.rod([x-.057,.034,0],[x+.057,.034,0],.033,LINENS[5+j],SILK,m=24,cap=True)
                b.rod([x-.066,.034,0],[x+.068,.034,0],.014,"d0a06d",WOOD,m=20,cap=True)
                for q in TWO:
                    b.ring([x+q*.047,.034,0],.033,.0023,"d5bd84",ROPE,24,5,rz(pi/2))
        elif step==8:
            b.box([0,.014,0],[.515,.03,.133],"586f7e",GLAZE,bevel=.012)
            x,z=np.meshgrid(np.linspace(-.238,.238,24),np.linspace(-.05,.05,7))
            b.grid(np.stack([x,.042+.01*np.cos(26*x+9*z),z],2),"a8b8b4",SILK)
            for s in TWO:
                b.box([0,.033,.058*s],[.508,.04,.012],"d0bf98",WOOD,bevel=.004)
        else:
            for j in range(3):
                foldedcloth(b,[.182*(j-1),0,0],.16,.129,LINENS[1+j],.021*j)
    b.box([.189,.84,.221],[.14,.011,.024],"819189",PORCELAIN,bevel=.003)
    b.box([.189,.84,.314],[.14,.011,.024],"819189",PORCELAIN,bevel=.003)
    b.barrier(0,-.013,1.777,1.085)


def _tote(b,k):
    """Woven edging and handles, stencil holes and a ring of flowers in the five colours."""
    b.box(O,[.442,.007,.449],IVORY,SILK,bevel=.003)
    b.box([0,.006,-.198],[.438,.005,.045],"e9d9bd",CLOTH,bevel=.002)
    for s in TWO:
        for u in [.207,.214]:
            b.rod([s*u,.004,-.215],[s*u,.004,.221],.0012,"d3bd9e",SILK,m=6)
        x=s*.124
        b.box([x,.009,-.199],[.033,.005,.05],"f7ecd8",CLOTH,bevel=.002)
        for q in TWO:
            b.rod([x+q*.013,.011,-.22],[x-q*.013,.011,-.177],.0008,"c5a988",ROPE,m=6)
    a=np.linspace(0,pi,19)
    rows=[]
    for f in [-1,0,1]:
        rows.append(np.stack([(.124+.015*f)*np.cos(a),.012+.0011*f+.006*np.sin(a),
                              -.207-(.094+.014*f)*np.sin(a)],1))
    b.grid(rows,IVORY,CLOTH,n=Y)
    for j in [0,2]:
        b.tube(rows[j],.00165,"ddcaac",SILK,6)
    # Alternate finished designs with a stencil left in place.
    centers=[(.102*sin(i*pi/2+k*.46),.014+.102*cos(i*pi/2+k*.46)) for i in range(4)]
    if k%2==0:
        stencil=rect(-.181,-.161,.181,.188)
        stencil=stencil.difference(Point(0,.014).buffer(.069,quad_segs=20))
        for i in range(8):
            a=i*pi/4+k*.46
            x=.102*sin(a); z=.014+.102*cos(a)
            stencil=stencil.difference(Point(x,z).buffer(.03 if i%2==0 else .02,quad_segs=10))
        b.slab(stencil,.0048,.0067,"b68e52",WASHI)
        for q in TWO:
            b.box([q*.177,.009,.129*q],[.043,.003,.024],"e1d0a6",WASHI,a=.063)
    for i,(x,z) in enumerate(centers):
        medallion(b,[x,.005,z],.028,choose(DYESTUFFS),i+5)
    with detail_scope(b,"wreath"):
        for j in range(4):
            a=j*pi/2+pi/4+k*.46
            with b.at([0,.005,.014],a):
                medallion(b,[0,0,.102],.017,DYESTUFFS[(j+3+k)%5],6+j)
                if k%2:
                    t=np.linspace(-.394,.394,10)
                    b.tube(np.stack([.104*np.sin(t),t*0,.104*np.cos(t)],1),.0013,"668048",CLOTH,5)
                    for q in TWO:
                        for ix in range(2):
                            b.ellipsoid([q*(.022+.016*ix),.001,.093+ix*.015],[.013,.0009,.005],
                                        ["739359","9db578"][ix],SILK,10,4,a=q*(.372-ix*.701))
                    medallion(b,[0,0,.055],.011,DYESTUFFS[(j+2)%5],5)
    b.box([-.291,.002,.002],[.106,.012,.422],"68412d",WOOD,bevel=.005)
    b.box([-.291,.009,0],[.095,.006,.407],"cfb489",WOOD,bevel=.003)
    for i,dye in enumerate(DYESTUFFS):
        pigment_dish(b,[-.291,.016,.078*(i-2)],dye)
        b.box([-.328,.014,.078*(i-2)],[.009,.005,.042],dye,SILK,bevel=.002)
    brush_tool(b,[.261,-.005,.023],.224,DYESTUFFS[(k+1)%5],True)
    brush_tool(b,[.31,-.005,.049],.164,DYESTUFFS[(k+3)%5])
    foldedcloth(b,[.285,-.005,-.156],.1,.092,"cfbfab",-.059)


def _akaneya_room(b):
    # The offset leaves the existing lanterns and their light coordinates intact.
    x=.534
    b.rod([x,2.451,-2.571],[x,2.451,6.757],.17,"e5dbbe",METAL,m=36,cap=True)
    for z in np.arange(-2.511,6.749,.689):
        b.ring([x,2.451,z],.168,.009,"bcac92",METAL,32,5,rx(pi/2))
        for s in TWO:
            b.rod([x+s*.16,2.444,z],[x+s*.16,2.694,z],.009,"6c5a4b",METAL,m=12)
    for z in [-2.582,6.776]:
        b.rod([x,2.451,z-.021],[x,2.451,z+.021],.18,"bfb399",METAL,m=32,cap=True)
        for j in range(7):
            b.box([x,2.451+j*.04-.12,z],[.191,.012,.066],"665a4f",METAL,bevel=.004)
    tatami(b,0,-4.787,6.133,4.601,.019,"decc9b","816f53")
    b.box([0,.013,-2.492],[6.201,.03,.056],"93613f",WOOD,bevel=.006)
    for s in TWO:
        x=2.783*s
        robe(b,[x,.019,-4.761],base="a82d3e" if s>0 else "273b58",flowers=["f8e5bb","dec6c4","afcfba"],
             a=-s*pi/2)
        b.barrier(x,-4.761,.829,2.17)
        with b.at([s*2.418,.019,-6.402]):
            b.box([0,.036,0],[1.116,.061,.389],"7f5534",WOOD,bevel=.009)
            for q in TWO:
                b.box([q*.55,.636,-.079],[.05,1.246,.047],"684532",WOOD,bevel=.005)
            for y in [.492,1.172]:
                for q in TWO:
                    b.box([0,y,q*.119],[1.178,.037,.031],"9c6b43",WOOD,bevel=.006)
                for q in TWO:
                    b.box([q*.547,y,0],[.022,.021,.227],"af8158",WOOD,bevel=.005)
            _sample_card(b,[0,.929,.182],.571,.277,"反　物",int(s>0),True)
            for q in TWO:
                b.rod([q*.216,1.063,.18],[q*.216,1.183,.122],.004,"9d7748",ROPE,m=8)
        # Continuous side returns close the space between the cabinet backs and wall.
        b.box([s*2.882,1.262,2.148],[.394,2.495,8.87],"60402f",WOOD,bevel=.007)
        b.barrier(s*2.933,2.141,.69,9.08)
        for z in [-2.298,6.59]:
            b.box([s*2.684,1.201,z],[.803,2.411,.061],"926044",WOOD,bevel=.006)
            for i in range(7):
                b.box([s*(2.371+i*.102),1.201,z],[.045,2.23,.094],"663924",WOOD,bevel=.005)
            b.barrier(s*2.692,z,.967,.279)
        for j in range(5):
            z=5.602-j*1.765
            with b.at([s*1.844,2.609,z],-s*pi/2):
                _rail_spots(b,O,1.055,2,-.704)
    for t in TWO:
        with b.at([0,.019,-4.884+t*.345]):
            w=3.476
            rectseat(b,0,0,w,.678,.738,.059,"76422d",WOOD,.01)
            for s in TWO:
                b.box([0,.635,s*.238],[w-.222,.066,.042],"53604e",METAL,bevel=.005)
                for q in TWO:
                    x=(w*.5-.164)*s
                    b.box([x,.338,q*.229],[.046,.674,.046],"6d7458",METAL,bevel=.006)
                    b.box([x,.021,q*.229],[.064,.042,.061],"3d3a36",PLAIN,bevel=.004)
                    b.beam([x,.606,.115*q],[.822*x,.662,.229*q],.026,.018,"6d7458",METAL,bevel=.004)
                b.box([(w*.5-.164)*s,.105,0],[.037,.044,.484],"727455",METAL,bevel=.005)


def akaneya():
    b=location("akaneya","加賀友禅工房　茜や",[-.837,5.865,-.206,-.04,0],fov=57)
    w,d,h=6.338,14.412,2.773
    interior(b,w,d,h,wood="613829",wall="d6bfa2",floor="plank",planks="8f5436",
             lights=None,ceiling="ba8556",garden=6.157,front=False)
    # The entrance course, each of the ten demonstration stations and the rear classroom.
    for z in [-5.367,-2.952,-.639,1.868,4.147,6.458]:
        ceiling_lamp(b,[0,h-.148,z],.262,.385,"ffdfab")
    names=["図案","下絵","糸目糊","彩色","下蒸し","中埋め","地染め","本蒸し","水洗い","仕上げ"]
    for s in TWO:
        b.box([s*2.711,1.247,2.191],[.088,2.451,8.855],"604332",WOOD)
        for i in range(5):
            step=i if s<0 else 9-i
            z=5.602-i*1.765
            with b.at([s*2.65,0,z],-s*pi*.5):
                b.box([0,.413,.126],[1.739,.826,.446],"78503d",WOOD,bevel=.004)
                b.box([0,.817,.121],[1.75,.034,.543],"d7bb8b",WOOD,bevel=.004)
                b.box([.701,1.249,.093],[.254,2.331,.063],"a02832",SILK)
                b.label([.695,2.133,.131],.196,.194,str(step+1),IVORY,ts="serif")
                b.label([.693,1.483,.131],.126,.773,
                        names[step],
                        IVORY,vertical=True)
                b.box([-.103,1.652,0],[1.261,1.326,.079],"e6dabc",PAPER)
                b.box([-.112,1.691,.05],[1.183,.97,.041],"f2ebd7",SILK)
                with b.at([-.11,1.718,.077],rx(pi*.5)):
                    stitch(b,O,1.141,.918,IVORY if step<6 else "537284",
                           BLOOMS if step>=3 else ["ced3d9","b2babe"],13)
                b.box([-.251,.844,.265],[.65,.015,.176],IVORY,PAPER)
                for j in range(4):
                    brush(b,[.144+j*.031,.852,.242],.019)
                matcha(b,[.411,.835,.173],PINE,.045,choose(DYESTUFFS),.072)
                with detail_scope(b,"exhibit"):
                    _akaneya_station(b,step,names[step])
        for i in range(5):
            x=s*(1.954+i*.217)
            c=choose(LINENS)
            b.rod([x,.083,-6.402],[x,1.543,-6.402],.093,c,SILK,m=32,cap=True)
            b.rod([x,1.538,-6.402],[x,1.564,-6.402],.039,"d9ac77",WOOD,m=24,cap=True)
            with b.at([x,0,-6.402]):
                for y in [.222,.917,1.324]:
                    hoop(b,.094,y,.0034,PINE,ROPE,m=32)
        b.barrier(s*2.481,-6.47,1.411,.73)
    with detail_scope(b,"茜や・座敷"):
        _akaneya_room(b)
    for k in range(4):
        x=(k-1.5)*.833
        for s in TWO:
            with b.at([[-1.221,-.814,.814,1.221][k],.019,-4.884+s*.964]):
                round_stool(b,O,.409,.181,"868680",pad="312e32")
            with b.at([x,.763,-4.884+s*.345],0 if s>0 else pi):
                _tote(b,k+int(s<0))
    shopfront(b,w,d,h,"茜や",DARK,None,2.593,lantern=False,sign=False)
    for s in TWO:
        noren(b,[s*1.257,2.288,7.422],1.358,1.438,"bb3742",None,2,breeze=.22)
        b.barrier(s*1.208,7.418,1.439,.332)
        b.rod([s*1.936,2.301,7.254],[s*1.936,2.301,7.453],.023,"7b4c35",WOOD,m=24,cap=True)
    b.label([1.744,1.941,7.491],.141,.509,"加賀友禅",IVORY,ts="brush",vertical=True)
    b.label([-1.689,1.216,7.493],.133,.228,"茜や",IVORY,ts="brush",vertical=True)
    b.rod([-.524,2.301,7.422],[.524,2.301,7.422],.019,"9c754a",WOOD,m=24)
    _craft_lane(b,w,d,h,22.692,4.821,"choco",True)
    # Keep the outer lip of the opposite planter outside the street path.
    b.barrier(-4.766,11.233,.512,.436)
    b.metadata["routes"]=[[-.044,[[-.166,10.627],[0,8.63],[0,6.728],[-.837,5.865],[-.781,2.654],
                                    [-.773,-1.562],[0,-2.536],[-.06,-3.588]],0],
                          [0,[[1.071,-2.234],[2.048,-3.05],[2.048,-5.872],[1.617,-5.887],[1.617,-6.678],
                              [0,-6.69],[-1.617,-6.673],[-1.617,-5.887],[-2.079,-5.872],[-2.079,-3.056],[0,-2.86]],0]]
    points(b,door=[-.166,10.627,-.038,.014,-.044],dye=[-.781,2.654,1.234,-.093,0],
           tote=[-.06,-3.588,.159,-.762,0],room=[1.071,-2.234,.414,-.139,0])
    return b


# てらまちや 風心庵. The two workshop products are the painted glass
# 加賀風鈴 and the folded, brass-centred かなざわ風鈴.
def _glass_bloom(b,profile,r,a,y,col1,n):
    """A painted patch follows the curvature of the glass, including the rim of the petals."""
    phase=np.linspace(0,tau,n*6+1)
    radius=(.215+.065*np.sin(phase*n))*r
    u=np.linspace(.026,1,4)[:,None]
    angle=a+u*radius*np.cos(phase)/r
    rise=y+u*radius*np.sin(phase)
    radius=np.interp(rise,profile[:,0],profile[:,1])+.00088
    p=np.stack([np.sin(angle)*radius,rise,np.cos(angle)*radius],2)
    b.grid(p,col1,GLAZE,n=np.stack([np.sin(angle),.06+0*angle,np.cos(angle)],2),
           shade=np.broadcast_to([[.797],[.932],[1.043],[.918]],rise.shape))
    d=np.interp(y,profile[:,0],profile[:,1])+.001
    b.ellipsoid([d*sin(a),y,d*cos(a)],[r*.079,r*.081,.0017],"ecb855",BRASS,8,4,a=a)


def _bell(b,r,h,tint,i):
    # A continuous cord threads a drilled cap and a glass bead at the mouth.
    b.rod([0,-.017,0],[0,h+.012,0],.00134,"82613a",ROPE,m=9)
    b.rod([0,h-.003,0],[0,h+.011,0],.0053,"c59c48",BRASS,s=.0037,m=16,cap=True)
    b.ring([0,h+.012,0],.0067,.0015,"c9a261",BRASS,16,4,rx(pi/2))
    if i%9==7:
        # Four folded paper panels, concave at their edges and open underneath.
        for j in range(4):
            with b.at(O,j*pi/2):
                t=np.linspace(-1,1,7)
                rows=[]
                for y,d in [(.044,.29),(.169,.679),(.538,.931),(.827,.634),(.959,.28)]:
                    s=.12*np.abs(t)**3
                    rows.append(np.stack([t*r*d,(y+s*(1-y*2))*h,(d-.224*(1-t*t))*r],1))
                b.grid(rows,col(tint,IVORY,.21+.16*(j%2)),WASHI,n=Z)
                b.tube(np.array(rows)[:,0],.0013,"ead6a1",WASHI,6)
                b.tube(np.array(rows)[0],.0012,col(tint,IVORY,.521),CLOTH,6)
        b.lathe(O,[(.004,.504*r),(.013,.422*r),(.547*h,.331*r),(.683*h,.144*r),(.718*h,.003)],
                "b78f4f",BRASS,m=28)
    elif i%6==2:
        b.lathe(O,[(0,r),(.074*h,r*1.014),(.105*h,r*.923),(.61*h,r*.842),
                   (.839*h,r*.714),(.952*h,r*.443),(h,.003)],col(tint,"cc9a51",.496),BRASS,32)
        for y,d in [(0,1),(.12,.925),(.538,.867),(.612,.861)]:
            hoop(b,r*d,h*y,.0018,"e3bf75",BRASS,28)
        for j in range(8):
            a=j*tau/8
            b.ellipsoid([r*.886*sin(a),h*.356,r*.886*cos(a)],[.004,.007,.0018],
                        col(tint,IVORY,.361),GLAZE,m=8,n=5,a=a)
    else:
        profile=np.array([(0,.631),(.026,.677),(.114,.821),(.212,.931),(.344,.984),(.48,1),
                          (.631,.964),(.761,.866),(.851,.714),(.928,.516),(.974,.328),
                          (.992,.153),(1,.056)])*[h,r]
        b.lathe(O,profile,tint,GLASS,m=36)
        b.ring([0,.001,0],.643*r,.0028,col(tint,IVORY,.354),GLASS,32,5)
        for y,d in [(.086,.776),(.931,.502)]:
            b.ring([0,y*h,0],d*r,.0014,col(tint,GILT,.434),GLAZE,28,4)
        for j in range(4):
            a=j*pi/2+.253*sin(i)
            y=h*(.469+.141*cos(3*j+.7*i))
            c=col(tint,[IVORY,"d85d55","97b3cf","dba242","e3adbc"][(j+i)%5],.824)
            _glass_bloom(b,profile,r,a,y,c,5+(i+j)%3)
        # The thin trailing stripe is painted directly on glass, not a floating ring.
        a=np.linspace(0,tau,48)
        y=h*(.221+.048*np.sin(a*4+i))
        d=np.interp(y,profile[:,0],profile[:,1])+.0009
        b.tube(np.stack([d*np.sin(a),y,d*np.cos(a)],1),.0011,col(tint,"eef8fc",.557),GLAZE,5)
    b.lathe(O,[(-.019,.003),(-.017,.006),(-.011,.009),(-.004,.01),(.004,.008),
               (.011,.009),(.018,.012),(.026,.011),(.032,.004)],"d4edee",GLASS,24)
    b.rod([0,-.018,0],[0,-.008,0],.0038,"bc8d4f",BRASS,m=16)
    b.ring([0,-.02,0],.0049,.00137,"c4ab62",BRASS,16,4,rx(pi/2))


def _tanzaku(b,phase,length,tint,ribbon,i,overhead):
    """Shader 87 moves the bottom cord, eyelet and every layer of paper together."""
    # Use literal FLAG only for a fixed paper crimp. The cloth pass applies
    # independent gusts, so every moving vertex below receives one common phase.
    b.box([0,-.023,0],[.004,.006,.004],tint,FLAG)
    top=.055 if not overhead else .071
    width=.043 if not overhead else .054
    reach=.689 if not overhead else .884
    def surface(x,d,z=0):
        bend=.117*d+.027*np.sin(d*10)
        twist=.187*np.sin(d*12+.45*i)
        return np.stack([x*np.cos(twist)+z*np.sin(twist),-d-.021,
                         d*bend-x*np.sin(twist)+z*np.cos(twist)],2)
    def swing(p,d,c,shade=1,n=None):
        uv=np.zeros((*d.shape,2))
        uv[:,:,0]=phase
        uv[:,:,1]=d
        b.grid(p,c,87,uv=uv,n=n,extra=reach*d/length,shade=shade)
    a,d=np.meshgrid(np.linspace(0,tau,9),np.linspace(0,top+.013,7))
    swing(surface(.00129*np.sin(a),d,.00129*np.cos(a)),d,"7c6541")
    x,d=np.meshgrid(np.linspace(-1,1,5),np.linspace(top,length,19))
    # Chamfer the corners and add a crease at the punched eye.
    x*=width*.5
    x[[0,-1]]*=.88
    swing(surface(x,d,.0016*(x/width)**2),d,ribbon,shade=.974+.044*np.cos(x*109))
    for side in TWO:
        x,d=np.meshgrid([side*width*.42,side*width*.464],np.linspace(top+.011,length-.012,11))
        swing(surface(x,d,.00086),d,col(tint,ribbon,.23))
    # Reinforcement washer and a flower-shaped vermilion seal.
    for rad0,rad1,loc,color,n in [(.0014,.0043,top+.007,"ad884e",0),
                                  (.0014,width*.233,length-.036,"b14b44",5),
                                  (.0003,width*.094,length-.036,"f6d472",0)]:
        t,r=np.meshgrid(np.linspace(0,tau,21),[rad0,rad1])
        r*=1+.144*np.sin(n*t)
        x=r*np.sin(t);d=loc+r*np.cos(t)
        swing(surface(x,d,.0014 if color=="f6d472" else .0009),d,color,n=Z)
    for j in range(3):
        x,d=np.meshgrid([-.006,.006],np.linspace(top+.021+.024*j,top+.035+.024*j,4))
        x[[0,-1]]*=.153
        swing(surface(x,d,.001),d,col(tint,"68363c",.465))


def furin(b,p,i,tall=1):
    roof=tall>1
    # Ring planes stay normal to their rail even when the paper is turned.
    with b.at(p):
        b.ring(O,.0186,.0021,"c7a771",BRASS,20,5,rx(pi/2) if roof else rz(pi/2))
    with b.at(p,U(-.68,.68)):
        # Preserve the original six draws per bell. Limit each complete strand
        # to its bay even when the following row also holds a hook.
        r=U(.039,.058)*(1.124 if roof else .942)
        drop=U(.087,.162) if roof else U(.052,.111)
        tint=choose(["31847c","8a588c","c44046","426aa9","c59432","317e98","c76a7b","84baae"])
        h=r*1.747
        b.rod([0,-.017,0],[0,-drop+.012,0],.00132,"896432",ROPE,m=8)
        with b.at([0,-drop-h,0]):
            _bell(b,r,h,tint,i)
            phase=rnd()
            ribbon=choose([IVORY,tint,"efce95","efadb0","8cb6c2"])
            _tanzaku(b,phase,.287+.031*sin(i+phase*8) if roof else .208+.022*cos(i+phase*9),
                     tint,ribbon,i,roof)


def _bell_stand(b,p,tint,i):
    """A bent brass display hook on a turned wooden base."""
    with b.at(p):
        b.lathe(O,[(.001,.076),(.009,.099),(.021,.096),(.026,.057),(.027,.001)],
                "a26d43",WOOD,32)
        b.ring([0,.022,0],.083,.0024,"ba8b43",BRASS,28,5)
        b.tube([[-.082,.023,0],[-.082,.403,0],[-.066,.475,0],[.022,.505,0],
                [.078,.464,0],[.073,.44,0],[.056,.433,0],[.053,.446,0]],
               .00395,"c99e63",BRASS,12,4,cap=True)
        b.rod([.061,.402,0],[.061,.434,0],.0017,"8e6734",ROPE,m=8)
        with b.at([.061,.296,0]):
            _bell(b,.056,.096,tint,i)
            _tanzaku(b,rnd(),.218,tint,"ecd7ae",i,False)


def _studio_cloth(b):
    """Indigo twill over both sides of the work table. Continuous hems at each fold."""
    x,z=np.meshgrid(np.linspace(-1.048,1.048,81),np.linspace(-.526,.526,39))
    y=.004+.0012*np.sin(x*11+z*4)
    grid=np.stack([x,y,z],2)
    shade=.941+.064*np.cos(82*(x+z))*np.cos(82*(x-z))
    b.grid(grid,"35517d",CLOTH,shade=shade)
    for t in TWO:
        x,d=np.meshgrid(np.linspace(-1.048,1.048,81),np.linspace(0,1,14))
        y=.004-.318*d+.013*d*np.cos(x*9)
        z=t*(.528+.011*d+.012*np.sin(x*24+d*1.152)*d)
        rows=np.stack([x,y,z],2)
        rows[0]=grid[0 if t<0 else -1]
        tone=.916-.121*d+.114*np.cos(x*24+d*1.152)+.072*np.cos(75*(x+y))*np.cos(75*(x-y))
        b.grid(rows if t>0 else rows[::-1],"35517d",CLOTH,shade=tone if t>0 else tone[::-1])
        b.tube(rows[-1],.0042,"243451",SILK,6)
        for j in range(17):
            for k in range(2):
                u=(j-8)*.121+.021*(-1)**k
                a=.313+.371*k+.069*(-1)**j
                dx=np.array([-.045,0,.045,0,-.045])
                dy=np.array([0,-.045,0,.045,0])
                d=a-dy/.318;x=u+dx
                y=.004-.318*d+.013*d*np.cos(x*9)
                z=t*(.531+.011*d+.012*np.sin(x*24+d*1.152)*d)
                b.tube(np.stack([x,y,z],1),.0023,["6581a5","8a6e87","809baf"][(j+2*k)%3],SILK,6)
        for j in range(9):
            x0=(j-4)*.23
            for k in range(2):
                z0=t*(.371-.219*k)
                b.box([x0,.006,z0],[.087,.002,.087],"4c6288",SILK,a=.785)
                b.box([x0,.0075,z0],[.072,.002,.072],"344b76",SILK,a=.785)


def _bell_desk(b):
    """Blue brocade work cloth, a tabletop bell, curved guards and coloured washi trays."""
    table(b,[.519,0,.655],2.49,1.051,.716,"d29851")
    with b.at([.519,.716,.655]):
        _studio_cloth(b)
        for s in TWO:
            with b.at([s*.563,.009,0]):
                b.box([0,.008,0],[.144,.016,.689],"d2e4ec",GLASS,bevel=.004)
                a=np.linspace(0,pi,24)
                b.grid([np.stack([a*0+.006,.016+.373*np.sin(a),.331*np.cos(a)],1),
                        np.stack([a*0+.006,.016+np.sin(a)*.001,.331*np.cos(a)],1)],
                       "dce9e4",GLASS,n=X)
                b.tube(np.stack([a*0+.006,.017+.373*np.sin(a),.331*np.cos(a)],1),.003,"c4d4da",GLASS,8)
                for q in TWO:
                    b.box([.006,.023,q*.235],[.025,.035,.096],"a3b2b4",METAL,bevel=.003)
        _bell_stand(b,[-.833,.009,-.103],"c7454d",1)
        _bell_stand(b,[.802,.009,-.146],"609ba8",7)
        for q in TWO:
            for k in range(3):
                c=LINENS[(k+int(q)+1)%7]
                x=.837*q+(k-1)*.091
                for j in range(3):
                    b.box([x,.012+j*.004,.255],[.069,.004,.23],col(c,IVORY,.16*j),WASHI,a=.032*(j-1))
                b.ring([x,.024,.159],.005,.0012,"c4985d",BRASS,16,4)
                medallion(b,[x,.024,.314],.019,col(c,IVORY,.47),6)
        with b.at([0,.009,.189]):
            b.box([0,.009,0],[.831,.018,.377],"b48758",WOOD,bevel=.005)
            for s in TWO:
                b.box([s*.409,.029,0],[.017,.058,.388],"a66b3a",WOOD,bevel=.003)
                b.box([0,.029,.183*s],[.808,.058,.016],"b8824f",WOOD,bevel=.003)
            for i in range(7):
                u=(i-3)*.111
                for j in range(7):
                    b.box([u,.02+j*.005,-.031],[.089,.005,.246],col(LINENS[i],IVORY,j*.054),
                          WASHI,a=.019*sin(i+j))
                b.ring([u,.056,-.133],.006,.0012,"b8955d",BRASS,16,4)
                pigment_dish(b,[u,.024,.134],LINENS[i])
        for q in TWO:
            with b.at([q*.322,.009,-.229]):
                b.box([0,.007,0],[.215,.014,.319],"6a4e35",WOOD,bevel=.004)
                for i in range(3):
                    brush_tool(b,[(i-1)*.065,.014,0],.201,BLOOMS[i],True)
            for j in range(3):
                x=q*.115
                y=.012+j*.005
                b.box([x,y,-.28],[.184,.005,.238],C("ede3ce",.95+.021*j),WASHI,a=.031*(j-2))
            b.label([x,.026,-.351],.149,.046,"風　鈴","704734",rx(-pi/2),ts="serif")
            for j in range(6):
                b.box([x,.026,-.294+.018*j],[.134-.027*(j%3),.002,.004],"9b8b77",WASHI)
        for q in TWO:
            _label_stand(b,[q*.838,.009,.445],"加賀風鈴" if q<0 else "かなざわ風鈴",.261,.078)
    for s in TWO:
        for j in range(3):
            with b.at([.194+.621*j if s>0 else -.055+.511*j,0,1.473 if s>0 else -.033]):
                b.box([0,.359,0],[.413,.042,.403],"d8ad78",WOOD,bevel=.009)
                for q in TWO:
                    b.box([q*.182,.171,0],[.037,.341,.378],"cf9963",WOOD,bevel=.008)
                b.box([0,.083,0],[.337,.034,.374],"be8758",WOOD,bevel=.006)
                b.box([0,.215,-s*.136],[.346,.057,.074],"c89a67",WOOD,bevel=.005)
                c=["96786c","a7ae6f","9c7561"][j]
                b.lathe([0,.38,0],[(0,.121),(.003,.166),(.018,.182),(.049,.184),
                        (.064,.159),(.071,.124),(.073,.002)],c,SILK,36)
                hoop(b,.184,.408,.0026,col(c,IVORY,.33),SILK,m=32)
                b.barrier(0,0,.558,.563)


def _bell_wall(b):
    """Wire hooks on brass rails, framed display and drawers."""
    for s in TWO:
        b.box([2.872*s,1.624,.042],[.053,2.384,.073],"ae8350",WOOD,bevel=.008)
        for y in [.468,2.794]:
            b.box([1.428*s,y,.049],[2.882,.064,.078],"c0975b",WOOD,bevel=.007)
    for z in [-2.873,-1.768,-.407,.953,2.311,2.871]:
        for i in range(4):
            y=.958+i*.539
            b.rod([z,y,.002],[z,y,.18],.008,"ac874f",BRASS,m=16)
            b.ring([z,y,.19],.0185,.0038,"b19860",BRASS,18,5,rz(pi/2))
            b.rod([z,y,-.03],[z,y,.022],.027,"c7a06a",BRASS,m=20,cap=True)
    rectall(b,0,.282,5.657,.548,.002,.427,"ddba88",WOOD)
    b.barrier(0,.335,5.868,.855)
    for j in range(8):
        u=(j-3.5)*.701
        b.box([u,.223,.556],[.687,.311,.032],"b6875e",WOOD,bevel=.009)
        b.box([u,.223,.571],[.596,.243,.021],"c79c69",WOOD,bevel=.007)
        _clasp(b,u,.266,.588)
    b.box([0,.046,.557],[5.62,.064,.06],"82603c",WOOD,bevel=.009)
    b.box([0,.427,.321],[5.716,.031,.637],"dcb285",WOOD,bevel=.009)
    for j,name in enumerate(["和　紙","加賀五彩","硝　子","真　鍮"]):
        _label_stand(b,[(j-1.5)*1.282,.443,.511],name,.271,.084)
    _rail_spots(b,[0,2.935,.473],5.423,6,.485)


def _chime_posts(b):
    for s in TWO:
        # There are two working faces of the sliding partition. The drawing
        # room sees the dark pine panels, the workshop sees the paper side.
        x=s*2.137
        b.barrier(x,-2.39,2.516,.608)
        with b.at([x,0,-2.434]):
            for i in range(2):
                u=s*((1.596+i*1.101)-2.137)
                b.box([u,1.122,-.091],[1.083,2.22,.068],"64483b",WOOD,bevel=.003)
                for q in TWO:
                    b.box([u+q*.507,1.123,-.135],[.039,2.15,.044],"4a3328",WOOD,bevel=.003)
                    b.box([u+q*.507,1.123,.199],[.039,2.15,.035],"825438",WOOD,bevel=.003)
                for y in [.16,2.081]:
                    b.box([u,y,-.135],[1.017,.069,.047],"56392c",WOOD,bevel=.004)
                    b.box([u,y,.194],[1.017,.063,.039],"986947",WOOD,bevel=.004)
                for j in range(6):
                    b.box([u+.153*(j-2.5),1.123,-.127],[.127,1.766,.013],C("674c3b",.957+.046*sin(j+i)),WOOD)
                for direction in TWO:
                    t=s*(1.202+i*1.134)-x
                    with b.at([t,.923,.227 if direction>0 else -.161],rx(pi/2)):
                        b.ring(O,.045,.0051,"a77f4e",BRASS,24,6)
                        b.rod([0,-.009,0],[0,.003,0],.039,"4a3429",METAL,m=24,cap=True)
            for q in TWO:
                b.box([q*1.116,1.445,.015],[.081,2.89,.374],"674133",WOOD,bevel=.006)
            for y in [.061,2.229,2.806]:
                b.box([0,y,.024],[2.291,.094,.363],"5e4132",WOOD,bevel=.007)
            for j in range(12):
                b.box([(j-5.5)*.176,2.53,-.052],[.039,.464,.131],"784d3a",WOOD,bevel=.004)
            b.box([0,2.503,.071],[2.121,.432,.027],"dfcfad",WASHI)
            for j in range(14):
                b.box([.151*(j-6.5),2.507,.098],[.027,.482,.029],"563928",WOOD)
        with b.at([s*1.247,2.541,-2.624],pi):
            b.box(O,[.327,.296,.044],"866149",WOOD,bevel=.008)
            b.label([0,0,.025],.262,.217,"風" if s<0 else "鈴","edd8b6",ts="brush")
    b.box([0,2.785,-2.428],[1.982,.076,.362],"5e392d",WOOD,bevel=.007)
    for y in [.013,.025]:
        b.box([0,y,-2.434],[1.984,.014,.029],"855630",WOOD,bevel=.002)


def _bell_parlour(b):
    """Cypress bench and writing paper at the street window, then the tea alcove."""
    with b.at([-1.84,0,4.347]):
        b.box([0,.781,0],[2.063,.057,.481],"d8b07c",WOOD,bevel=.008)
        for s in TWO:
            b.box([s*.982,.382,0],[.044,.763,.452],"c7986a",WOOD,bevel=.006)
            b.box([0,.701,.169*s],[1.942,.094,.039],"b48258",WOOD,bevel=.005)
        b.barrier(0,0,2.226,.661)
        for i in range(3):
            with b.at([(i-1)*.619,.81,0],pi):
                _bell_stand(b,O,["be443e","465d9e","639472"][i],i+4)
        for x in [-.58,.575]:
            with b.at([x,0,-.513]):
                b.box([0,.486,0],[.566,.048,.46],"d6a771",WOOD,bevel=.008)
                for side in TWO:
                    b.box([side*.26,.239,0],[.039,.472,.436],"be8c5a",WOOD,bevel=.006)
                    b.box([.167*side,.03,0],[.203,.054,.411],"94653e",WOOD,bevel=.006)
                b.box([0,.396,0],[.518,.137,.041],"bd9060",WOOD,bevel=.005)
                b.barrier(0,0,.714,.627)
    with b.at([-3.195,0,1.102],pi/2):
        for j in range(13):
            b.box([-1.696+.122*j,1.22,.008],[.044,2.424,.065],"624233",WOOD,bevel=.006)
        b.box([-.967,1.252,.04],[1.634,1.655,.043],"704b3a",WOOD,bevel=.006)
        hanging_art(b,[-.967,1.292,.085],1.357,1.327,"e8d2aa","maple","a5744b")
        for j in range(2):
            with b.at([.563+j*.874,1.463,.059]):
                b.box(O,[.658,1.289,.039],"643b30",WOOD,bevel=.006)
                b.box([0,0,.028],[.571,1.198,.02],"e9d9bb",WASHI)
                b.label([0,.072,.044],.316,.794,"風心庵" if j else "加賀風鈴","6c513c",ts="brush",vertical=True)
                b.box([.127,-.462,.044],[.065,.067,.009],CINNABAR,URUSHI)
        b.barrier(0,.044,3.934,.348)
    with b.at([-.141,0,-4.691]):
        b.box([0,.117,0],[1.476,.214,.306],"7e4e32",WOOD,bevel=.008)
        b.box([0,.242,.019],[1.536,.044,.347],"936443",WOOD,bevel=.009)
        b.barrier(0,0,1.733,.562)
        for s in TWO:
            with b.at([s*.61,.263,.033]):
                b.rod(O,[0,.033,0],.088,"5b372b",WOOD,m=32,cap=True)
                b.box([0,.19,0],[.128,.322,.131],"ffe1b6",MILK,bevel=.005)
                for q in TWO:
                    for z in TWO:
                        b.box([q*.064,.184,.065*z],[.012,.325,.011],"956741",WOOD)
                for y in [.035,.181,.356]:
                    b.box([0,y,0],[.143,.016,.142],"6f432e",WOOD,bevel=.003)
        _label_stand(b,[0,.263,.069],"風心庵",.232,.095)
    # Lacquer oval and floor cushions in the small second parlour.
    with b.at([2.149,0,-3.762]):
        b.lathe(O,[(.316,.45),(.317,.603),(.328,.651),(.348,.663),(.361,.651),
                   (.371,.603),(.374,.001)],"a64a24",URUSHI,48,scale=(1,.61))
        for s in TWO:
            for t in TWO:
                b.rod([s*.465,.007,.197*t],[s*.43,.332,.173*t],.038,"5f3324",WOOD,s=.048,m=20,cap=True)
            b.box([0,.034,.682*s],[.455,.066,.374],"738158",SILK,bevel=.031)
            matcha(b,[s*.324,.375,0],c="504337")
        b.barrier(0,0,1.513,.973)
        plate(b,[0,.376,0],.146,.025,"513329",URUSHI)
        for i in range(3):
            x=.054*sin(i*tau/3);z=.054*cos(i*tau/3)
            b.ellipsoid([x,.406,z],[.037,.019,.037],["ecaeb1","c4c892","f4d3a2"][i],PASTE,24,10)
            medallion(b,[x,.424,z],.012,"ac6458",6)
    # Compact box stair with risers, drawer fronts, stringers and a rail.
    for i in range(8):
        x=-2.975+i*.18;y=.166+i*.288
        b.box([x,y,-4.168],[.201,.11,.839],"915c37",WOOD,bevel=.007)
        b.box([x,.5*y-.022,-4.168],[.18,y-.047,.741],"714830",WOOD,bevel=.004)
        if i>0:
            b.box([x,y-.203,-3.795],[.155,.189,.033],"966439",WOOD,bevel=.005)
            _clasp(b,x,y-.186,-3.772)
        if i%2==0:
            b.rod([x,.039,-3.688],[x,y+.65,-3.688],.017,"524139",METAL,m=16)
    b.beam([-3.019,.751,-3.688],[-1.688,2.878,-3.688],.052,.054,"75472b",WOOD,bevel=.007)
    b.beam([-3.087,.059,-3.682],[-1.5,2.684,-3.682],.123,.127,DARK,WOOD,bevel=.008)
    b.barrier(-2.33,-4.161,1.929,1.246)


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
        rectall(b,s*2.137,-2.434,2.294,.108,0,h,"885039",60)
        for j in range(2):
            screen(b,[s*(1.596+j*1.101),1.114,-2.349],1.09,2.219,frame="674532",dx=1.312,dy=1.017)
            b.box([s*(1.596+j*1.101),1.096,-2.299],[1.025,2.123,.099],"dbd2ba",WASHI)
            b.rod([s*(1.202+j*1.134),.923,-2.251],[s*(1.202+j*1.134),.923,-2.21],.036,DARK,METAL,m=14,cap=True)
    _chime_posts(b)
    for x in [-2.881,-2.302,-1.691,-.851,.019,.957,1.825,2.662]:
        b.rod([x,2.723,-2.23],[x,2.723,4.138],.013,"96724f",WOOD,m=20,cap=True)
        for z in [-1.717,.08,2.244,4.117]:
            b.rod([x,2.733,z],[x,2.892,z],.0081,"906740",BRASS,m=12)
            b.ring([x,2.723,z],.018,.0039,"b48d61",BRASS,16,5,rx(pi/2))
        for i in range(12):
            if rnd()<.72:furin(b,[x,2.724,-1.927+i*.531],i,1.257)
    with b.at([3.172,.035,.909],-pi/2):
        b.box([0,1.494,-.113],[5.871,2.806,.168],"e6ded2",60)
        for i in range(4):
            h1=.958+i*.539
            b.rod([-2.872,h1,.19],[2.871,h1,.19],.014,"d3ab6f",METAL,m=20,cap=True)
            for j in range(21):
                furin(b,[-2.719+j*.272,h1,.19],i*21+j,.873)
        _bell_wall(b)
    with b.at([0,0,-.052]), detail_scope(b,"風鈴の色付け"):
        _bell_desk(b)
    with b.at([-2.523,0,.424],pi*.5):
        table(b,O,2.5,.776,.359,"744936")
        for j in range(3):
            b.box([.774*(j-1),.046,.71],[.573,.092,.541],"3d6579",SILK,bevel=.039)
            matcha(b,[.747*(j-1),.365,.129])
    hanging_art(b,[-.141,1.441,-4.777],1.071,1.635,"e0d8bd","maple")
    with detail_scope(b,"茶の間"):
        _bell_parlour(b)
    shopfront(b,w,d,h,"風心庵","4e3730",None,1.323,shift=1.973,glass=2,lantern=False,sign=False)
    with b.at([0,h,.5*d]):
        b.box([0,1.101,-1.651],[w,2.263,3.29],"d6c4a9",60)
        b.box([0,1.207,.007],[w-.137,1.654,.031],"4f433c",WOOD)
        for i in range(6):screen(b,[(i-2.5)*1.072,1.228,.054],1.062,1.579,"453127","b2b293",.353,.258,True)
        b.box([0,.431,0],[w,.11,.306],DARK,WOOD)
        kawara(b,0,2.364,0,w+.212,.85,.253)
    with b.at([1.073,1.33,5.024]):
        b.box(O,[.314,1.657,.154],"41342a",WOOD)
        b.label([0,0,.088],.192,1.144,"風心庵",GILT,ts="brush",vertical=True)
    _craft_lane(b,w,d,h,22.773,5.306,"sumi",True)
    b.metadata["routes"]=[[-.044,[[.321,8.928],[1.719,7.21],[1.764,5.912],[1.864,4.547],
                                    [.641,2.591],[-.668,1.742],[-1.036,.701],[-.857,-.875],
                                    [-.262,-.984],[0,-2.617],[0,-3.782]],0],
                          [0,[[1.693,-.696],[2.113,-.583],[2.107,1.677],[1.793,2.611],
                              [-1.522,2.61],[-1.362,1.783],[-.668,1.742]],0],
                          [0,[[0,-3.782],[.84,-3.782],[1.177,-3.786]],0]]
    points(b,wall=[1.693,-.696,-1.875,.045,0],chimes=[-.262,-.984,-.797,.438,0],
           entry=[.321,8.928,-.051,.17,-.044],rear=[0,-3.782,2.909,-.073,0])
    return b
