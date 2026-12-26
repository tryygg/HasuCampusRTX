"""Ishikawa-mon. The local Z axis runs down the bridge, 50.54 degrees from north/south."""
from gardens import *

NAMAKO=90
INKROOF="555758"


def tile_roof(b,p,w,d,h,hip=.683,color=LEAD,wood="614239",a=0,lift=.32,rich=True,finials=True):
    """Cambered hipped roof with projecting ridge, rolled seams and a gable above the hips.
    hip=1 closes the ends completely. A square with this setting comes to a point.
    """
    if w<d-.001:
        return tile_roof(b,p,d,w,h,hip,color,wood,a+pi/2,lift,rich,finials)
    W=w*.5;D=d*.5
    ridge=max(.011,W-D*hip)
    def surface(s,t,short):
        x=s*((1-t)*D if short else W-D*np.minimum(t,hip))
        z=(W-t*D if short else (1-t)*D)
        y=h*(.712*t+.288*t*t)+lift*(1-t)**2.6*np.abs(s)**5
        return np.stack([x,y,z+np.zeros_like(s)],axis=-1)
    with b.at(p,a):
        for i in range(4):
            with b.at(O,i*pi*.5):
                short=bool(i%2)
                limit=hip if short else 1
                length=d if short else w
                count=max(3,round(length/(.229 if rich else .283)))
                s,t=np.meshgrid(np.linspace(-1,1,count+1),np.linspace(0,limit,17 if rich else 10))
                top=surface(s,t,short)
                b.grid(top,color,TILE,uv=np.stack([s*length/2,t*D],2))
                b.grid((top-[0,.136,0])[::-1],wood,WOOD,uv=np.stack([s*length/2,t*D],2)[::-1])
                b.grid([top[0]-[0,.198,0],top[0]],wood,WOOD)
                b.tube(top[0]+[0,-.09,.045],.071,color,GLAZE,9)
                b.tube(top[0]-[0,.189,0],.063,wood,WOOD,8)
                # Seams are parallel in plan. Each ends where it meets a hip.
                for x in np.linspace(-.5*length,.5*length,count+1):
                    clearance=.5*length-abs(x)
                    unit=clearance/D
                    tf=limit if unit>=hip else unit
                    if tf<.032:continue
                    u=np.linspace(0,tf-.002,10 if rich else 6)
                    v=D*(1-u) if short else W-D*np.minimum(hip,u)
                    track=surface(x/np.maximum(v,.001),u,short)
                    b.tube(track,.046,C(color)*U(.89,1.126),GLAZE,m=7 if rich else 5)
                    rp=track[0]
                    b.rod(rp-[0,.026,.011],rp+[0,-.026,.113],.086,color,GLAZE,m=11 if rich else 6,cap=True)
                    if rich:
                        b.rod(rp+[0,-.026,.106],rp+[0,-.026,.122],.047,"d9d9d2",METAL,m=9,cap=True)
                        end=rp-[0,.274,.097]
                        b.beam(end, end+[0,.348,-.976],.083,.097,wood,WOOD,Y)
                if not short:
                    for t0 in TWO:
                        t=np.linspace(0,hip,24)
                        edge=surface(t0*np.ones_like(t),t,False)
                        for u in [0,.121]:
                            b.tube(edge+u*Y,.094,color,GLAZE,m=10)
                        if hip<.999:
                            t=np.linspace(hip,1,21)
                            corner=surface(t0*np.ones_like(t),t,False)
                            b.tube(corner+[t0*.024,.009,0],.122,wood,WOOD,m=10)
                            b.tube(corner+[t0*.056,.117,0],.054,"e4e1d2",METAL,m=9)
                elif hip<.999:
                    yy=h*(.712*hip+.288*hip*hip)-.147
                    b.grid([[[-D*(1-hip),yy,ridge],[D*(1-hip),yy,ridge]],[[0,h,ridge],[0,h,ridge]]],
                           "e5dcca",60)
                    b.box([0,yy,.5*ridge],[D*(1-hip)*2,.167,ridge*1.13],wood,WOOD)
                    for x in np.arange(-D*(1-hip)+.185,D*(1-hip),.182):
                        dy=(1-abs(x)/(D*(1-hip)))*(h-yy)
                        b.box([x,yy+dy*.416,ridge+.036],[.059,dy*.82,.071],wood,WOOD)
        if ridge>.061:
            for j in range(3):
                b.box([0,h+.048+j*.101,0],[2*ridge+.236+j*.169,.118,.369-.023*j],color,GLAZE,bevel=.029)
            b.rod([-ridge-.414,h+.337,0],[ridge+.414,h+.337,0],.124,color,GLAZE,m=15,cap=True)
            if finials:
                for s in TWO:
                    with b.at([s*(ridge+.232),h+.197,0],pi*.5 if s==1 else -pi*.5):
                        b.box([0,0,0],[.661,.359,.306],color,GLAZE,bevel=.047)
                        disc(b,[0,.132,.19],.226,.108,color,GLAZE,19)
                        b.ring([0,.132,.19],.193,.032,"abaeae",METAL,25,6,rx(pi/2))
                        for t in TWO:
                            b.tube([[t*.101,.097,.066],[t*.237,.239,.023],[t*.315,.354,-.12],[t*.33,.495,-.164]],
                                   [.113,.095,.061,.013],color,GLAZE,m=10,fac=3)
        else:
            b.lathe([0,h-.132,0],[(0,.352),(.118,.272),(.267,.253),(.356,.107),(.459,.131),(.613,.022)],color,METAL,30)


def roof_crest(b,p,w,rise,depth,wood=DARK,color=INKROOF):
    """Curved karahafu canopy over a portal."""
    with b.at(p):
        t=np.linspace(-1,1,83)
        line=rise*(.926*np.exp(-(t*2.39)**2)+.151*t**6)
        front=np.stack([t*w*.5,line,t*0+depth],1)
        back=front*V(1,.64,0)+[0,.312,0]
        b.grid([front,back],color,TILE)
        b.grid([front-[0,.341,0],front],wood,WOOD)
        for dy,dz,r,c in [(-.33,.042,.046,IVORY),(-.147,.057,.084,wood),(-.016,.042,.069,color)]:
            b.tube(front+[0,dy,dz],r,c,GLAZE if c==color else WOOD,m=9)
        for f,g in zip(front[::3],back[::3]):
            b.rod(f,g,.044,color,GLAZE,m=8)
            b.rod(f+[0,-.015,0],f+[0,-.015,.082],.057,color,GLAZE,m=9,cap=True)
        for s in TWO:
            for i in range(4):
                x=w*(.36-.044*i)*s
                b.beam([x,-.286,depth-.115],[x,.202,0],.118,.131,wood,WOOD,Y)
        b.box([0,.092,.46*depth],[w*.356,.373,.194],wood,WOOD)
        b.label([0,.136,.526*depth],w*.18,.175,"梅","d3af5e",ts="brush")


def diamond_panel(b,p,w,h):
    with b.at(p):
        b.grid([[[-w*.5,0,0],[w*.5,0,0]],[[-w*.5,h,0],[w*.5,h,0]]],
               "55555a",NAMAKO,uv=[[[0,0],[w,0]],[[0,h],[w,h]]],n=np.broadcast_to(Z,(2,2,3)))
        b.box([0,h+.031,.004],[w+.013,.076,.096],"f2efe6",60)


def castle_facade(b,p,w,h,half=1.44,windows=4,slots=True):
    with b.at(p):
        b.box([0,h/2,-.164],[w,h,.319],"f3eee2",60)
        if half>0:diamond_panel(b,[0,0,.017],w,half)
        if windows:
            for x in np.linspace(-w*.397,w*.397,windows) if windows>1 else [0]:
                y=half+(h-half)*.464
                ww=min(1.057,w/windows*.55);hh=min(.968,(h-half)*.647)
                b.box([x,y,.047],[ww+.234,hh+.223,.128],"fbf9ed",60,bevel=.013)
                b.box([x,y,.117],[ww,hh,.024],"28282b",WOOD)
                for t in np.linspace(-ww*.451,ww*.451,max(3,round(ww/.171))):
                    b.box([x+t,y,.162],[.062,hh+.024,.109],CASTLE,60)
                b.box([x,y-.512*hh,.089],[ww+.26,.068,.259],"e4e1d5",60)
        if slots:
            for x in np.arange(-w/2+.047,w/2,.328):
                b.box([x,h-.116,.16],[.14,.201,.61],"644738",WOOD)


def wing(b,p,w,d,h,floor_h=1.71,roof_h=2.336,angle=0):
    with b.at(p,angle):
        b.box([0,h*.49,0],[w-.021,h-.038,d-.032],CASTLE,60)
        for s in TWO:
            with b.at([0,0,d*.5*s],pi if s==-1 else 0):castle_facade(b,O,w,h,floor_h,max(2,round(w/4.217)))
            with b.at([w*.5*s,0,0],pi*.5*s):castle_facade(b,O,d,h,floor_h,max(1,round(d/4.619)))
        tile_roof(b,[0,h-.271,0],w+2.127,d+2.052,roof_h,.581)


def koraimon(b):
    # Ichinomon: 4.24m between posts, 2.76m to the rear braces, roof ridge 7.26m.
    keyaki="754733";black="2c2928";nail="55483a"
    with b.at([0,0,1.464]):
        for s in TWO:
            x=s*2.12
            for z,r,h in [(0,.526,5.643),(-2.76,.454,4.284)]:
                b.box([x,.167,z],[r+.192,.352,r+.193],"918979",GRANITE,bevel=.042)
                b.box([x,h*.5+.16,z],[r,h,r],keyaki,WOOD,bevel=.023)
                b.box([x,.619,z],[r+.028,.739,r+.033],black,METAL,bevel=.024)
                for y in [.39,.686,.911,3.723,4.174]:
                    for u in [-1,1]:
                        disc(b,[x+u*r*.261,y,z+r*.531+.019],.033,.021,nail,BRASS,m=10)
            for y in [.886,2.517,3.883]:
                b.box([x,y,-1.48],[.231,.253,3.632],keyaki,WOOD)
            b.box([x,4.135,-1.537],[.331,.382,4.111],keyaki,WOOD)
            gable(b,[x,4.261,-1.957],4.317,2.016,.723,"697075",pi/2,wood=keyaki)
            b.beam([x,1.712,-2.711],[x,3.821,-.236],.255,.293,keyaki,WOOD,X)
            # The iron-studded doors stand open against the inside of the gate.
            with b.at([s*1.834,.061,-1.403],-pi*.5*s):
                for j in range(11):
                    b.box([(j-5)*.193,1.943,0],[.191,3.87,.111],C("704337")*U(.84,1.118),WOOD,bevel=.006)
                for i,y in enumerate([.142,.637,1.211,1.863,2.517,3.14,3.73]):
                    b.box([0,y,.071],[2.112,.129,.052],black,METAL,bevel=.008)
                    for k in range(7):disc(b,[(k-3)*.31,y,.123],.034,.032,nail,m=8)
                for u in TWO:b.box([u*.969,1.941,.113],[.142,3.874,.031],black,METAL)
                b.ring([.648*s,1.536,.179],.12,.024,nail,BRASS,28,6,rx(pi/2))
            for j in range(4):
                b.box([s*(2.883+.115*j),4.476+j*.23,.061],[.628,.218,.771],DARK,WOOD,bevel=.012)
        for y,w,d,h in [(4.222,5.932,.645,.437),(4.908,5.841,.479,.279),(5.214,6.624,.617,.368),(5.671,7.414,.61,.179)]:
            b.box([0,y,0],[w,h,d],keyaki,WOOD,bevel=.031)
        b.box([0,4.821,-.093],[4.663,.773,.132],"4d382c",WOOD)
        for x in np.arange(-2.829,2.831,.261):b.box([x,4.694,.203],[.126,.602,.379],"966347",WOOD)
        gable(b,[0,5.627,.039],7.766,3.963,1.334,"656d73",wood=keyaki)
        b.box([0,4.747,.557],[1.426,.583,.102],"412c22",WOOD,bevel=.033)
        b.label([0,4.766,.633],1.138,.373,"石川門","e3c480",ts="brush")
    b.roof(0,0,6.881,5.341)


def watari_gate(b):
    # Ninomon. The long white yagura stands over the entrance on two separate stone bases.
    with b.at([11.642,0,-13.61],-pi/2):
        for s in TWO:
            x0=4.531*s;x1=12.453*s
            b.box([s*8.534,2.233,0],[7.714,4.683,6.811],"968f83",STONE)
            for a in [0,pi]:
                with b.at(O,a):
                    fort_wall(b,(min(x0,x1),4.471),(max(x0,x1),4.471),-.107,4.569,.154,.728,large=(a==0))
            with b.at([x0,0,0],-pi/2*s):
                fort_wall(b,(-4.389,0),(4.393,0),-.091,4.673,.066,.784,True)
        for s in TWO:
            for j in range(4):
                z=(j-1.5)*1.94
                for x,t in [(2.384,.498),(4.243,.413)]:
                    b.box([s*x,2.417,z],[t,4.839,t],"643d2c",WOOD,bevel=.019)
                    b.box([s*x,.359,z],[t+.023,.703,t+.029],"3c3530",METAL,bevel=.019)
                for y in [1.079,3.141,4.286]:
                    b.box([s*3.341,y,z],[2.219,.294,.292],"6b3d2e",WOOD)
                b.box([0,4.471,z],[9.57,.346,.371],"603c2f",WOOD)
            b.box([s*2.379,4.701,0],[.365,.412,7.741],DARK,WOOD)
            b.box([s*3.802,2.274,0],[.082,4.527,5.932],"614031",WOOD)
            for j in range(14):
                b.box([s*3.715,2.283,(j-6.5)*.421],[.144,4.237,.398],C("76482e")*U(.749,1.018),WOOD)
            with b.at(O,0 if s==1 else pi):
                b.box([0,4.258,3.82],[9.227,.647,.681],"6b4430",WOOD)
                b.box([0,4.611,4.043],[9.474,.261,.955],DARK,WOOD)
                kawara(b,0,5.628,3.588,10.817,1.764,.69,color=LEAD)
                for x in np.arange(-4.998,5.037,.266):b.box([x,5.028,4.378],[.126,.196,1.861],"58382a",WOOD,rx(.337))
                for x in [-2.391,2.391]:
                    for j in range(3):b.box([x,3.784+j*.075,3.494],[.411+j*.23,.133,1.113],"62412e",WOOD)
        wing(b,[0,4.776,0],24.9,7.25,4.831,2.253,2.291)
        with b.at([-1.362,5.911,3.81]):
            b.box([0,1.057,.36],[4.07,2.182,1.11],CASTLE,60)
            diamond_panel(b,[0,-.014,.921],4.095,1.074)
            lattice(b,[0,1.403,.939],2.257,.501,CASTLE,.191,.138,.081,1)
            roof_crest(b,[0,2.111,.008],5.765,1.131,1.655,"4f453d",LEAD)
    b.roof(11.642,-13.61,7.282,11.64)


def ishi_tower(b):
    # The south turret has a very slightly oblique footprint.
    x=-14.143;z=-3.994
    with b.at([x,0,z],-.016):
        b.box([0,1.434,0],[12.561,3.514,11.231],"786f61",STONE)
        for i in range(4):
            with b.at(O,i*pi*.5):
                w=7.116 if i%2==0 else 6.338
                z0=6.289 if i%2==0 else 7.129
                fort_wall(b,(-w,z0),(w,z0),-.348,3.465,.189,.831,True)
        wing(b,[0,3.298,0],11.839,10.591,4.13,1.337,2.112)
        with b.at([0,8.417,0],.018):
            wing(b,O,8.921,7.699,3.431,.973,1.678,pi/2)
            for s in TWO:
                b.box([s*4.495,1.626,0],[.151,3.249,7.832],"ebe6d9",60)
        for a in [0,pi]:
            with b.at([0,8.387,0],a):
                xs=np.linspace(-3.575,3.575,37)
                y=np.maximum(0,1-np.abs(xs)/3.575)*1.937
                b.grid([np.stack([xs,xs*0,xs*0+4.002],1),np.stack([xs,y,xs*0+4.008],1)],CASTLE,60)
                for s in TWO:
                    b.beam([s*3.71,-.126,4.134],[0,1.989,4.163],.168,.263,"655b4e",WOOD)
                    b.beam([s*3.816,-.085,4.196],[0,2.12,4.174],.091,.199,"e6e4da",60)
    with b.at([-11.43,0,-15.79],pi*.5):
        fort_wall(b,(-8.753,4.356),(9.765,4.356),-.105,3.591,.12,.778)
        b.box([0,1.57,0],[18.474,3.57,7.431],"817871",STONE)
        wing(b,[0,3.433,0],16.316,6.292,3.728,1.656,1.798)
    with b.at([.613,0,-23.866]):
        fort_wall(b,(-15.821,4.296),(16.164,4.296),-.193,4.601,.107,.823)
        b.box([0,2.166,0],[30.392,4.678,7.74],"837264",STONE)
        wing(b,[0,4.499,0],29.262,6.475,3.759,1.281,1.955)


def taiko_wall(b,p,w,a,apron=True):
    with b.at(p,a):
        if apron:
            fort_wall(b,(-.5*w,.628),(.5*w,.628),-.417,1.884,.16,.637)
            b.box([0,.789,-.219],[w,2.01,1.096],"97867a",STONE)
        b.box([0,3.548,0],[w,3.552,.538],CASTLE,60)
        for j in [0,pi]:
            with b.at(O,j):
                diamond_panel(b,[0,1.777,.274],w,1.078)
                for x in np.linspace(-w/2+.862,w/2-.862,max(1,round(w/2.311))):
                    b.box([x,3.893,.279],[.294,.282,.027],"554842",WOOD)
                    b.box([x,3.865,.296],[.116,.187,.025],"282329",WOOD)
        gable(b,[0,5.288,0],w+.39,1.653,.432,LEAD,detail=False,wood="614333")


def ishi_lantern(b,p):
    green="789d94";pale="a4c4b5"
    with b.at(p):
        b.box([0,.31,0],[.769,.652,.768],"989183",GRANITE,bevel=.049)
        b.lathe([0,.611,0],[(0,.257),(.107,.279),(.183,.197),(.354,.17),(.412,.128),(2.951,.079),(3.071,.111),(3.211,.212)],green,METAL,24)
        for i in range(12):
            with b.at(O,i*pi/6):b.beam([0,1.042,.129],[0,3.57,.081],.023,.041,pale,METAL)
        for i in range(5):b.ring([0,3.557+.068*i,0],.125+i*.03,.032,pale,METAL,27,6)
        for a in [0,pi*.5,pi,pi*1.5]:
            with b.at(O,a):
                b.tube([[.07,3.334,0],[.347,3.417,0],[.383,3.615,0],[.275,3.664,0],[.232,3.59,0]],
                       .031,green,METAL,m=8,fac=4)
                b.beam([.164,3.989,.166],[.229,4.532,.232],.037,.037,green,METAL)
        b.box([0,3.966,0],[.54,.111,.54],green,METAL,bevel=.022)
        b.box([0,4.252,0],[.35,.486,.35],"ffefcc",LIT)
        b.box([0,4.551,0],[.646,.124,.642],green,METAL,bevel=.022)
        b.lathe([0,4.567,0],[(0,.426),(.129,.21),(.247,.068),(.334,.039),(.5,.007)],green,METAL,4,a=pi*.25)
        b.light([0,4.293,0],9.327,"ffe0ae",1.596)


def ishi_bridge(b):
    # A public roadway runs below the bridge today.
    x=-1.561;z=55.78
    with b.at([x,0,z]):
        for dx in [-2.716,-.933,.933,2.716]:
            b.box([dx,-.692,0],[.691,1.117,27.643],"827b74",STONE)
        b.box([0,-.222,0],[10.994,.397,27.817],"a5a095",STONE)
        for u in TWO:
            xx=u*5.178
            with b.at([xx,0,0],pi*.5):
                for y,w,c in [(.126,.134,"547f78"),(.242,.063,"81afa2"),(.844,.068,"8fb3a9"),(.972,.108,"a0bdb4")]:
                    b.box([0,y,0],[27.447,w,w*1.339],c,METAL,bevel=.014)
                for k in range(15):
                    t=(k-7)*1.919
                    b.box([t,.531,0],[.112,1.062,.138],"739387",METAL,bevel=.013)
                    b.box([t,.135,0],[.204,.267,.209],"88a79e",METAL)
                    if k==14:continue
                    for j in range(4):
                        q=t+.239+j*.48
                        b.box([q,.528,0],[.034,.593,.056],"668c82",METAL)
                        for v in TWO:
                            b.beam([q-.22,.553,0],[q,.553+.29*v,0],.036,.058,"a1c9bc",METAL)
                            b.beam([q+.22,.553,0],[q,.553+.29*v,0],.036,.058,"a1c9bc",METAL)
                        disc(b,[q,.553,.047],.056,.101,"77968e",METAL,10)
                for t in TWO:
                    ishi_lantern(b,[13.584*t,0,0])
        paver(b,0,0,10.913,27.73,-.004,.891,"c6bfb2")
    bed(b,0,56.711,417.631,18.229,"767573",SLATE,-10.164)
    for zz in [49.6,53.129,56.681,60.142,63.253]:
        for a in np.arange(-121,121,6.13):
            bed(b,a,zz,3.031 if zz not in (49.6,63.253) else 6.131,.132,IVORY,PAVING,-10.133)
    for zz in [48.364,64.537]:
        bed(b,0,zz,359,.744,"999388",GRANITE,-9.984,.283)
        for x in np.arange(-71,72,21):
            streetlight(b,[x,-10.11,zz],pi if zz<50 else 0,6.846,False)



def ishikawa():
    b=location("ishikawa","金沢城　石川門",[-1.584,60.809,.102,.078,0],fov=43,shadow=[0,21,65],far=424,mist=.002061)
    b.metadata.update(followShadow=True,sounds={"wild":.187,"tree":[[-8,3,28],[8,4,18]]})
    b.metadata["suns"]={"morning":[.76,.32,.583],"day":[.471,.783,.492],"dusk":[.654,.248,-.685],"night":[.376,.594,.594]}
    bed(b,0,0,595,654,"878455",MOSS,-10.52)
    bed(b,0,-73.1,357.923,232.087,"83994a",MOSS,-.116,.672)
    bed(b,0,173.313,357.923,207.661,"718546",MOSS,-.113,.457)
    for s in TWO:
        z=42.134 if s==1 else 70.173
        p=(-19.18*s,z);q=(17.669*s,z)
        fort_wall(b,p,q,-10.413,-.156,.137,.869)
        for i in range(2):
            dx=31.181 if not i else -32.778
            rise(b,dx,z-7.291*s,24.151,10.934,10.161,-10.432,n=31,density=.016)
    ishi_bridge(b)
    # The bridge crosses the old moat to a tree-lined run and an L-shaped inner courtyard.
    b.polygon(rect(-6.602,69.557,3.838,121.487),-.014,"b4ad9f",PAVING)
    paver(b,-1.206,31.731,9.183,20.421,-.012,.785,"c5bfb4")
    b.polygon(Polygon([(-5.732,22.087),(3.402,22),(3.391,2.151),(-3.66,2.101)]),.003,"bda988",GRAVEL)
    b.walk(rect(-6.29,41.226,3.239,85.214))
    b.walk(rect(-5.421,21.929,3.043,42.178))
    b.walk(Polygon([(-5.542,22.123),(3.01,22.59),(2.901,3.141),(-3.469,2.931)]))
    bed(b,0,-.497,8.109,7.618,"938a79",STONE,-.019)
    paver(b,-.001,-.26,4.09,7.11,-.002,.782,"a19788")
    for _ in range(5):rnd()
    b.walk(rect(-1.418,-3.786,1.396,3.245))
    paver(b,-.272,-11.543,14.766,16.668,-.015,.986,"b3ab9d")
    b.walk(rect(-6.911,-18.654,6.213,-3.455))
    b.walk(rect(5.918,-15.687,21.206,-11.487))
    b.box([12.374,-.049,-13.61],[12.822,.076,9.196],"a49782",GRANITE)
    bed(b,31.517,-13.837,27.992,23.083,"c5b699",GRAVEL,-.026)
    b.walk(rect(18.12,-24.241,29.216,-3.016))
    b.walk(rect(21.391,-21.548,39.596,-17.146))
    b.polygon(path([[23.422,-20.72],[25.714,-37.3],[24.89,-71.916]],7.431),-.022,"b79d77",GRAVEL)
    b.polygon(path([[30.391,-20.053],[38.874,-20.169],[78.712,-44.391]],6.611),-.036,"c6b189",GRAVEL)
    koraimon(b)
    watari_gate(b)
    ishi_tower(b)
    taiko_wall(b,[-5.175,0,1.413],5.178,0)
    taiko_wall(b,[4.875,0,1.436],4.914,0)
    taiko_wall(b,[-46.383,0,1.313],51.357,.011)
    taiko_wall(b,[-92.916,0,8.964],42.527,.351)
    taiko_wall(b,[41.631,0,-.24],52.668,.014)
    for i in range(2):
        a=pi*.5 if i==0 else -pi*.5
        with b.at([-9.174 if not i else 8.684,0,22.161],a):
            fort_wall(b,(-19.096,-1.082),(16.87,-1.082),-.28,2.388,.213,.742)
            bed(b,-.063,-6.742,35.243,10.111,"839641",MOSS,2.27,2.432)
    for s in TWO:
        for j in range(9):
            z=6.142+j*3.977
            x=U(11.934,17.827)*s
            if s<0 and j<=2:continue
            loc=[x,2.119,z]
            if j%3==2:bush_tree(b,loc,U(5.17,8.144),w=3.211,kind=CHERRY,quality=.92)
            elif j%2:pine(b,loc,U(5.193,8.303),detail=.89,bend=.021)
            else:bush_tree(b,loc,U(4.84,8.839),w=3.715,kind=MAPLE if j%3 else LEAF,quality=.943)
        for j in range(45):
            z=U(3.871,38.3)
            x=10.672*s+U(-.588,.741)
            if j%3==0:
                hedge(b,[x,2.358,z],[U(.687,1.416),U(.597,1.243),U(.634,1.671)],quality=.93)
            else:grass(b,[x*.706,-.091,z],(.493,.412),31,h=.344)
        for i in range(26):
            z=U(-3.641,42.427)
            x=U(19.221,63.669)*s
            if i%6: bush_tree(b,[x,-.114,z],U(4.277,11.984),quality=.71,kind=CHERRY if i%5==0 else LEAF)
            else:pine(b,[x,-.103,z],U(8.338,13.523),detail=.66)
        for x in np.linspace(5.6,63.89,16):
            z=U(71.672,88.419)
            bush_tree(b,[x*s,-.173,z],U(6.097,12.611),quality=.73,kind=CHERRY if x<28.94 else MAPLE)
    for z in [5.218,17.911,29.184,38.128]:
        for x in [-5.821 if z>20 else -4.62,4.019]:
            with b.at([x,0,z]):
                b.box([0,.297,0],[.211,.595,.211],"969282",GRANITE,bevel=.027)
                b.box([0,.439,0],[.219,.153,.219],"ffdfa7",LIT)
                b.light([0,.71,0],4.89,"ffd491",.828)
    for x,z in [(-14.239,5.371),(-5.341,4.652),(3.983,3.934),(-9.411,-13.913),(3.441,-13.417),(18.776,-11)]:
        b.light([x,2.627,z],11.766,"ffdfa2",2.119)
    signpost(b,[-3.991,0,7.914],["重要文化財","石川門"],1.11,.438,1.455)
    b.barrier(-3.991,7.914,1.278,.655,.438)
    for p in [[36.872,0,-5.663],[66.472,0,-12.916],[-24.478,0,-26.467]]:
        with b.at(p,0 if p[2]>-8 else 1.571):
            b.box([0,1.378,0],[14.721,2.844,5.812],"ebe9e1",60)
            tile_roof(b,[0,2.714,0],16.516,7.23,2.847,.728,"696b68",rich=False)
    wing(b,[54.36,2.167,-73.416],46.721,6.203,4.013,1.716,2.066,-.174)
    for k in range(46):
        t=U(-1.161,1.411)
        x=67.481+49.971*sin(t);z=-56.164-39.492*cos(t)
        pine(b,[x,-.191,z],U(8.277,15.631),detail=.617,bend=.096)
    # Wrap the stonework around the corners of the grass banks. Larger
    # roots enter the abutments, low azaleas mask the change of grade.
    for x0,x1 in [(-21.12,-9.704),(9.148,20.436)]:
        end=40.316
        fort_wall(b,(x0,end),(x1,end),-.172,2.366,.201,.742)
        for j in range(14):
            x=x0+(j+.227)*(x1-x0)/14
            hedge(b,[x,2.467+U(-.126,.184),U(38.983,39.592)],
                  [U(.747,1.341),U(.48,1.051),U(.659,1.139)],quality=.947)
            if j%2==0:
                rock(b,[x,.137,40.27],[.879,.471,.571],"7b725f",1.049,moss=.431)
                hedge(b,[x,.25,40.483],[1.55,.683,.741],quality=.917)
            for i in range(4):
                grass(b,[x+U(-.387,.378),-.116,U(40.117,40.913)],(.484,.498),17,h=U(.149,.39))
        x=(x1+x0)*.5
        bush_tree(b,[x,2.096,37.211],8.836,w=4.476,kind=MAPLE,quality=1.146)
    for s in TWO:
        for x in np.arange(8.27,63.8,1.22):
            z=U(70.817,72.036)
            hedge(b,[s*x,.163,z],[U(.827,1.372),U(.503,1.123),U(.688,1.41)],quality=.726)
        for x in np.arange(9.16,56.7,3.761):
            bush_tree(b,[x*s,-.267,U(85.16,95.913)],U(7.858,15.188),w=U(3.615,5.883),
                      kind=MAPLE if x>29 else LEAF,quality=.83)
    # Only distant blocks are extruded. The gate, walls, moat and bridges above are authored.
    backdrop(b,"area_ishikawa",rect(-163.614,-143.755,134.332,106.863),219,True)
    points(b,photo=[-1.923,48.416,.238,.094,0],tower=[.836,25.316,.443,.184,0],
           entry=[1.221,14.19,.081,.131,0],court=[-4.126,-10.816,-1.336,.324,0],
           exit=[23.718,-9.967,1.246,.269,0],bridge=[.246,47.074,2.672,.028,0])
    b.metadata["routes"]=[[0,[[-1.518,84.844],[-1.47,43.99],[0,23.477],[0,3.14],[0,-13.616],[24.424,-13.625],[26.712,-19.16],[38.999,-19.32]],0]]
    return b
