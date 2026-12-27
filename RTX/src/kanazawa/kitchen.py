"""Tableware, cuisine and front-of-house joinery for the Kanazawa stops."""
from fitout import *
from workshops import medallion,earthenware

WINE = "723d3c"
SOY = "58332a"
PALE = "e1c098"
WHITE = "fbf4e9"
MARINE = "24495e"


def table_vapour(b, p, radius, height):
    """Two fine, curved wisps anchored to a hot liquid, at dining scale."""
    # The oden pot and the smaller dishes share the translucent steam pass.
    # No random draws here. Moving a bowl cannot re-seed furniture or food.
    x,y,z=b.xyz(p)
    phase=(x*.397+z*.731+y*.13)%1.
    u,v=np.meshgrid(np.linspace(-.5,.5,5),np.linspace(0.,1.,13))
    with b.at(p):
        for i in range(2):
            a=phase*tau+i*1.694
            with b.at([.28*radius*cos(a),0,.28*radius*sin(a)],a):
                width=radius*(.44+.69*v)
                wave=radius*.125*v*np.sin(5.7*v+a)
                coords=np.stack([u*width+wave,v*height*(.88+i*.166),
                                 radius*(.195*v*v+.097*np.sin(8*v+a)*v)],axis=-1)
                b.grid(coords,"fff4dc",65,extra=(phase+i*.417)%1.,group="mist")


def bench(b,p,w,h=.436,c="784439",back=.947):
    with b.at(p):
        rectall(b,0,0,w,.482,.014,h-.099,"583732",WOOD)
        b.box([0,h-.064,0],[w,.132,.487],c,SILK,bevel=.032)
        piping(b,w-.002,.485,h-.036,.036,.004,col(c,"422a25",.383))
        b.box([0,back*.5,-.273],[w,back,.084],"53322a",WOOD,bevel=.009)
        n=max(2,round((w-.064)/.345))
        span=(w-.064)/n
        for i in range(n):
            with b.at([(i+.5-n/2)*span,(h+back)*.5,-.217],rx(-.074)):
                b.box(O,[span-.003,back-h,.108],C(c)*(.984+.016*cos(i*3.74)),SILK,bevel=.023)
                for s in TWO:
                    b.rod([s*(span/2-.024),-(back-h)/2+.025,.054],
                          [s*(span/2-.024),(back-h)/2-.025,.054],.0016,C(c)*.714,SILK,m=6)
        for s in TWO:
            b.box([s*(w/2-.016),back*.5,-.24],[.032,back+.003,.163],"57342a",WOOD,bevel=.009)
        b.barrier(0,-.273,w+.114,.141)


def pedestal(b,p,w,d,c=OAK,h=.748,cloth=None,leg="241f20"):
    with b.at(p):
        rectseat(b,0,0,w,d,h,.046,c,WOOD)
        for x in ([-w*.263,w*.263] if w>=1.15 else [0]):
            with b.at([x,0,0]):
                b.lathe(O,[(.014,.078),(.026,.081),(.042,.066),(.078,.047),(.083,.04),(h-.106,.04),
                           (h-.072,.065),(h-.058,.084),(h-.045,.084)],leg,METAL,m=28)
                for j in range(4):
                    with b.at(O,pi/4+j*pi/2):
                        b.beam([0,.046,.037],[0,.023,.298],.062,.027,leg,METAL,up=Y,bevel=.008)
                        b.beam([0,.072,.039],[0,.036,.176],.012,.023,C(leg)*1.13,METAL,up=Y,bevel=.004)
                        b.rod([0,.001,.274],[0,.02,.274],.021,"29211f",PLAIN,m=16,cap=True)
                        b.box([0,h-.058,.119],[.046,.024,.226],leg,METAL,bevel=.005)
        if cloth:
            b.box([0,h,0],[w+.017,.012,d+.017],cloth,SILK,bevel=.005)
            for j in range(4):
                span,depth=(w,d) if j%2==0 else (d,w)
                with b.at(O,j*pi/2):
                    u,v=np.meshgrid(np.linspace(-.5,.5,max(32,int(span/.026))),np.linspace(0,1,11))
                    hem=(2*np.abs(u))**6
                    wave=np.sin(23*u+v+j*.51)+.56*np.cos(44*u+v*3)+hem*np.sin(u*91-v)
                    wave[:,[0,-1]]=0
                    y=h+.006-v*(.175+.081*hem+.008*wave)
                    fall=.009+v*(.023+.037*hem)
                    z=depth*.5+fall+v*.014*wave
                    x=u*(span+2*fall)
                    b.grid(np.stack([x,y,z],2),cloth,SILK,shade=.944+.067*wave)
                    b.tube(np.stack([x[-1],y[-1]+.003,z[-1]],1),.0022,C(cloth)*.868,SILK,5)


def tray(b,p,w,d,c="52292a",k=URUSHI):
    with b.at(p):
        b.box([0,.007,0],[w,.014,d],c,k,bevel=.0047)
        for s in TWO:
            b.box([s*(w*.5-.004),.014,0],[.008,.028,d],C(c)*1.18,k,bevel=.0025)
            b.box([0,.014,s*(d*.5-.004)],[w-.007,.028,.008],C(c)*1.18,k,bevel=.0025)
        if k==URUSHI:piping(b,w-.008,d-.008,.028,.005,.0011,col(c,GILT,.62),BRASS)


def chop(b,p,c=PINE,a=0):
    with b.at(p,a):
        b.box([-.064,.006,0],[.019,.012,.049],"8da49a",GLAZE,bevel=.0031)
        for s in TWO:
            b.rod([-.116,.016,s*.006],[.116,.005,.008*s],.0016,c,WOOD,s=.0039,m=12,cap=True)
            for x in [.088,.094]:
                b.rod([x,.00627,s*.0078],[x+.002,.00618,s*.0078],.00394,GILT,BRASS,m=12)


def spoon(b,p,c="b1b2ab",a=0):
    with b.at(p,a):
        t,u=np.meshgrid(np.linspace(0,tau,33),np.linspace(0,1,7))
        x=u*np.cos(t)
        bowl=np.stack([-.061+.034*x,.0015+.011*u**2.38,.0215*u*np.sin(t)*(1-.219*x)],2)
        b.grid(bowl[:,::-1],c,METAL)
        b.grid(bowl-[0,.0011,0],C(c)*.89,METAL)
        b.tube(bowl[-1],.00096,c,METAL,6)
        t,v=np.meshgrid(np.linspace(0,tau,15),np.linspace(0,1,23))
        width=.0045+.003*np.cos(v*6.28+.567)+.003*np.sin(v*3.31)
        grip=np.stack([-.031+.124*v,.012-.009*v+.005*np.sin(5*v)+.0019*np.cos(t)+.008*v**4,
                       width*np.sin(t)],2)
        b.grid(grip,c,METAL,smoothx=True)
        b.ellipsoid([.093,.0065,0],[.0051,.002,.0065],c,METAL,12,5)


def jar(b,p,h,c,tag="",r=.034,top="37252a"):
    with b.at(p):
        m=32 if tag else 24
        b.lathe(O,[(.001,0),(.001,r*.797),(.006,r*.965),(.013,r),(h*.655,r),(h*.717,r*.967),
                   (h*.77,r*.854),(h*.812,r*.563),(h*.857,r*.477),(h*.921,r*.477)],c,GLAZE,m=m)
        b.rod([0,h*.89,0],[0,h,0],r*.559,top,METAL,m=m,cap=True)
        if tag:
            b.ring([0,h*.897,0],r*.556,.00136,"c19d67",BRASS,m,5)
            arc(b,r*1.012,h*.192,h*.619,-.879,.879,IVORY,WASHI,12)
            b.label([0,h*.4,r*1.012+.001],r*.731,h*.362,tag,"41261c",ts="serif",vertical=True)


def condiments(b,p):
    with b.at(p):
        tray(b,O,.277,.124,"6b4131",WOOD)
        with b.at([-.086,.016,0],-.06):
            b.lathe(O,[(0,.027),(.004,.034),(.017,.037),(.054,.036),(.089,.029),(.11,.019),
                       (.127,.019)],"522e21",GLAZE,m=32)
            b.lathe(O,[(.112,.024),(.116,.027),(.14,.025),(.149,.018),(.151,0)],"b43124",URUSHI,32)
            b.tube([[.019,.13,0],[.029,.132,0],[.043,.141,0],[.048,.145,0]],
                   [.009,.007,.0055,.0056],"b53727",URUSHI,12,3)
            b.rod([.047,.144,0],[.0487,.1458,0],.0036,"301f19",PLAIN,m=12,cap=True)
            b.label([0,.056,.0365],.024,.057,"醤油","f2cd98",ts="serif",vertical=True)
        with b.at([.007,.016,0]):
            b.lathe(O,[(0,.021),(.005,.026),(.071,.026),(.089,.021),(.104,.021)],"eae1c9",GLAZE,28)
            b.lathe(O,[(.097,.023),(.104,.024),(.119,.023),(.126,.019),(.129,.012),(.13,0)],
                    "bfb5a3",METAL,28)
            for i in range(8):
                a=tau*i/8
                b.rod([.012*cos(a),.128,.012*sin(a)],[.012*cos(a),.1295,.012*sin(a)],.00156,"494039",METAL,m=8,cap=True)
        with b.at([.084,.016,0]):
            b.lathe(O,[(0,.019),(.004,.022),(.072,.022),(.075,.024),(.086,.024),(.086,0)],"cd9453",WOOD,28)
            b.rod([0,.086,0],[0,.101,0],.009,"73402c",WOOD,s=.011,m=20,cap=True)
            for y in [.012,.06]:b.ring([0,y,0],.022,.0015,"956934",WOOD,24,5)
            b.label([0,.036,.023],.014,.035,"七味","70291d",ts="serif",vertical=True)


def menu(b,p,w=.172,h=.223,words=None,c="f6edda",frame="57372f"):
    with b.at(p):
        fold=.326
        mid=.5*h*cos(fold)+.003
        for s in TWO:
            with b.at([0,mid,.009+(s-1)*h*.5*sin(fold)],rx(-s*fold)):
                b.box(O,[w,h,.008],frame,WOOD,bevel=.003)
                b.box([0,0,s*.005],[w-.013,h-.016,.0026],c,WASHI,bevel=.001)
                for side in TWO:
                    b.box([side*(w*.5-.011),0,s*.0068],[.0014,h-.022,.001],GILT,BRASS)
                    b.box([0,side*(h*.5-.011),s*.0068],[w-.021,.0014,.001],GILT,BRASS)
                if s<0:continue
                if words:
                    b.label([0,.022*h,.0074],w*.839,h*.522,words,frame,ts="serif")
                else:
                    for j in range(6):
                        b.box([-.014,(j-2.77)*h*.123,.007],[w*U(.34,.58),h*.025,.001],frame,PAPER)
                        b.box([w*.327,(j-2.77)*h*.123,.007],[w*.124,h*.019,.001],WINE,PAPER)
        for s in TWO:
            x=s*w*.317
            b.rod([x-.014,2*mid-.003,.009-h*.5*sin(fold)],[x+.014,2*mid-.003,.009-h*.5*sin(fold)],
                  .0051,"b39862",BRASS,m=16,cap=True)


def beverage(b,y,r,c,k=GLAZE,m=36):
    # Concave meniscus with a darker centre. Use continuous vertex colour across rings.
    profile=[(y-.002,0),(y-.002,r*.968),(y+.0018,r),(y+.001,r*.977),
             (y,r*.906),(y-.00025,r*.714),(y-.0003,r*.48),(y-.0003,0)]
    tones=[C(c)*.82,C(c)*.84,col(c,IVORY,.368),col(c,IVORY,.316),col(c,IVORY,.111),C(c),C(c)*.921,C(c)*.794]
    b.lathe(O,profile,np.repeat(tones,m+1,axis=0),k,m=m)


def cup(b,p,c="65a298",drink="80593a",r=.044,h=.091,handle=True,pattern=True):
    with b.at(p):
        profile=[(.002,0),(0,r*.585),(.001,r*.657),(.005,r*.685),(.008,r*.629),
                 (h*.164,r*.811),(h*.255,r*.922),(h*.401,r*.981),(h*.734,r),
                 (h*.936,r*1.019),(h-.0012,r*1.03),(h,r*1.002),(h-.0007,r*.961),
                 (h*.926,r*.954),(h*.57,r*.936),(h*.284,r*.842),(.013,r*.626),(.011,.0)]
        b.lathe(O,profile,c,PORCELAIN,m=38)
        b.ring([0,h-.003,0],r*1.02,.0011,col(c,"d2b376",.539),GLAZE,38,6)
        if pattern:b.ring([0,h*.324,0],r*.957,.00156,"b59252",BRASS,36,6)
        if handle:
            pts=np.array([[.954,.805,0],[1.403,.857,0],[1.69,.798,0],[1.788,.614,0],
                          [1.598,.439,0],[1.27,.336,0],[.911,.322,0]])*[r,h,r]
            b.tube(pts,r*np.array([.153,.125,.115,.119,.11,.112,.137]),c,PORCELAIN,14,4)
        if drink:
            beverage(b,h*.854,r*.954,drink)
            for j in range(16):
                a=U(-2.27,-.681);s=r*U(.716,.904)
                b.ellipsoid([s*cos(a),h*.857,s*sin(a)],[U(.0004,.0028),.00084,.0013],
                            col(drink,IVORY,.396),GLAZE,7,3)


def crystal(b,p,size,a,tint="bedaeb"):
    """Clear, clipped corners. Thin, broken glints leave the drink visible behind them."""
    with b.at(p,a):
        s=size
        b.box(O,[s,s*.967,s*1.032],tint,GLASS,bevel=s*.216)
        b.box([0,-.077*s,.041*s],[.69*s,.634*s,.628*s],col(tint,"eafcff",.428),GLASS,rot(.173),bevel=s*.179)
        for x,z in ((-.127,.294),(.238,-.073)):
            b.ellipsoid([x*s,s*.252,z*s],[.041*s,.061*s,.042*s],"e7f1e8",GLAZE,7,4)
        b.rod([-.267*s,.47*s,.299*s],[.171*s,.473*s,.299*s],s*.019,"e2f5f4",GLAZE,m=6)


def glass(b,p,c="bd8659",level=.123,tall=.157,straw=False,ice=True,r=.041,coaster=False):
    with b.at(p):
        if coaster:
            b.lathe(O,[(0,0),(0,r*1.334),(.002,r*1.378),(.004,r*1.332),(.004,0)],"b98e64",WOOD,36)
        with b.at([0,.004 if coaster else 0,0]):
            b.lathe(O,[(.002,0),(.001,r*.601),(0,r*.748),(.0015,r*.804),(.007,r*.835),
                       (tall-.004,r),(tall-.001,r*1.018),(tall,r*.998),(tall,r*.965),
                       (tall-.002,r*.953),(.017,r*.796),(.013,r*.707),(.012,0)],"b2cfda",GLASS,36)
            b.ring([0,tall-.0009,0],r*.996,.00086,"d5e7e5",GLAZE,36,6)
            b.ring([0,.005,0],r*.793,.0011,"a2b9bb",GLASS,32,6)
            water=r*(.765+.177*level/tall)
            tea=col(c,"b9e4ef",.42 if min(C(c))>.59 else .116)
            b.lathe(O,[(.014,0),(.015,r*.743),(.023,r*.79),(level,water)],tea,GLASS,36)
            b.lathe(O,[(.016,0),(.017,r*.692),(level-.006,water*.877),(level-.004,0)],
                    C(c)*.784,GLASS,32)
            beverage(b,level,water,tea,GLASS)
            b.ring([0,level+.00083,0],water*.991,.00062,col(tea,"fcf3de",.444),GLAZE,32,5)
            if ice:
                rng=detail_rng(b,"cubes")
                for i in range(6):
                    a=i*tau/5+.216+rng.uniform(-.099,.099)
                    rho=r*(.554 if i<5 else .069)
                    y=level+(-.012,-.0021,-.0071,.0002,-.005,-.0025)[i]
                    # One colour draw per cube maintains the surrounding shop's random stream.
                    tint=col(tea,"d4f1ff",U(.473,.819))
                    crystal(b,[rho*cos(a),y,rho*sin(a)],r*rng.uniform(.414,.511),
                            rot(a+.433)@rx(rng.uniform(-.57,.57))@rz(.247*sin(i+1)),tint)
            if straw:
                b.rod([-.023,.027,-.012],[.038,tall+.087,-.016],.0032,"39302b",GLAZE,m=16)
                b.rod([.037,tall+.084,-.016],[.038,tall+.0871,-.016],.0023,"211d1a",PLAIN,m=16,cap=True)


def water_pitcher(b,p,h=.22):
    with b.at(p):
        r=h*.309
        b.lathe(O,[(.003,0),(.001,r*.853),(.007,r*.981),(h*.716,r),
                   (h*.83,r*.915),(h*.93,r*.896),(h*.93,r*.842),(.011,r*.93),(.009,0)],
                "adcbd0",GLASS,36)
        b.lathe(O,[(.011,0),(.012,r*.908),(h*.667,r*.944)],"83b1c1",GLASS,32)
        beverage(b,h*.667,r*.943,"aad1d8",GLASS)
        b.lathe(O,[(h*.9,.0),(h*.9,r*.964),(h*.946,r*.971),(h*.967,r*.851),
                   (h*.972,r*.364),(h*.995,r*.315),(h,.0)],"4f4a42",GLAZE,36)
        b.tube(np.array([[.871,.848,0],[1.364,.827,0],[1.505,.737,0],[1.505,.361,0],
                         [1.371,.282,0],[.94,.23,0]])*[r,h,r],.0087,"47443f",GLAZE,12,4)
        a,v=np.meshgrid(np.linspace(-1,1,15),np.linspace(0,1,6))
        b.grid(np.stack([-r*(.888+v*.469-.157*a*a),h*(.792+.134*v+.047*a*a),r*a*(.534-.282*v)],2),
               "a9c1c6",GLASS)
        for i in range(5):
            crystal(b,[.035*cos(i*1.25),h*.65,.035*sin(i*1.25)],.027,rot(i)@rx(i*.651))


def table_caddy(b,p,style="diner"):
    with b.at(p):
        rng=detail_rng(b,style)
        wood="593526" if style=="diner" else "92714b"
        tray(b,O,.312,.173,wood,WOOD)
        # Folded napkins and the two retaining cheeks.
        for s in TWO:
            b.box([-.076,.066,-.036+s*.031],[.132,.106,.009],wood,WOOD,bevel=.004)
        for i in range(10):
            b.box([-.076,.088,-.059+.005*i],[.119,.141+.005*cos(i),.0042],
                  col("fbf8ea","eddfcd",i*.071),WASHI,rx(.013*i-.084),bevel=.0016)
        b.box([-.076,.024,.043],[.133,.017,.052],"6b422c",WOOD,bevel=.007)
        for x,z,h,r,n in [( .027,-.013,.059,.028,13),(.097,-.007,.127,.041,16)]:
            with b.at([x,.014,z]):
                b.lathe(O,[(.001,r*.81),(.004,r),(h-.004,r),(h,r*.972),(h,r*.876),
                           (h-.012,r*.85),(.01,r*.851)],wood,URUSHI,28)
                b.ring([0,h-.008,0],r,.0013,"bd9350",BRASS,26,5)
                for i in range(n):
                    a=i*2.399;off=r*.727*sqrt((i+1)/n)
                    dx,dz=off*cos(a),off*sin(a)
                    b.rod([dx*.747,.024,dz*.747],[dx*1.103,h*rng.uniform(1.42,1.77),dz*1.103],
                          .0015 if n==13 else .0022,PINE,WOOD,s=.0003 if n==13 else .0037,m=8,cap=True)
        b.rod([-.133,.043,.041],[-.019,.043,.041],.013,IVORY,CLOTH,m=24,cap=True)
        for x in [-.112,-.042]:b.rod([x,.043,.041],[x+.004,.043,.041],.0135,"cbdfd9",PAPER,m=24)


def cakeplate(b,p,w,d,h,c,k=PORCELAIN,m=4):
    with b.at(p):
        t=np.linspace(0,tau,m+1)+pi/m
        r=1/max(.714,cos(pi/m))
        q=np.stack([.5*w*r*np.cos(t),t*0,.5*d*r*np.sin(t)],1)
        b.grid([q*.64,q+[0,h-.0027,0],q+[0,h,0],q*.97+[0,h-.001,0],q*.8+[0,.008,0],q*0+[0,.008,0]],c,k)


def swirl(b,p,r=.045,h=.124,c="fff2d8",k=PASTE):
    with b.at(p):
        t=np.linspace(.0,1,154)
        a=t*tau*4.175;radii=(1-t**1.443)*.722*r
        b.ellipsoid([0,h*.276,0],[r*.699,h*.387,r*.699],c,k,18,12)
        b.tube(np.stack([radii*np.cos(a),h*t,radii*np.sin(a)],1),r*(.374-.047*t-.325*t**11),c,k,m=11,cap=True)


def ribbon(b,p,w,l,c,tilt=0,veins=True,sear=False,marbling=True,foil=False):
    """Flexible fish or beef slice with the same curved surface for edge, grain and fat."""
    with b.at(p,tilt):
        u,t=np.meshgrid(np.linspace(-.5,.5,15),np.linspace(-.5,.5,19))
        phase=detail_rng(b,"fat").uniform(0,tau)
        def q(x,z):
            y=.006*np.sin(x*6.8+z*3.11+phase)+.003*np.cos(z*9.13)+.002*np.cos(11*x-z)
            return np.stack([w*(x+.034*np.sin(z*9.313)),y,l*(z+.056*np.cos(7.64*x))],2)
        points=q(u,t)
        edge=np.maximum(np.abs(t),np.abs(u))
        burnt=np.clip((edge-.361)*6+.216*np.sin(t*27+u*31+phase),0,.944) if sear else np.zeros_like(u)
        tint=col(c,"75382a",burnt[...,None])
        b.grid(points,tint,FOOD,shade=.964+.093*np.sin(t*24+u*7.721+phase))
        b.grid(points[::-1]-[0,.005,0],C(c)*.84,FOOD)
        for s in [0,-1]:
            for edge in [points[s],points[:,s]]:
                b.grid([edge,edge-[0,.005,0]],"723927" if sear else C(c)*.891,FOOD)
        if (veins or sear) and marbling:
            for i,z in enumerate(np.linspace(-.36,.355,5)):
                x=np.broadcast_to(np.linspace(-.474,.471,17),(2,17))
                a=i*1.63+phase
                y=z+.163*x+.017*np.sin(11*x+a)+.008*np.cos(26*x-a)
                y=y+(.021+.012*np.cos(15*x+a))*np.array([[0],[1]])
                b.grid(q(x,y)+[0,.00069,0],col(c,"ffddab" if sear else "ffe9cf",.381 if sear else .592),FOOD)
        if foil:
            rng=detail_rng(b,"leaf")
            for _ in range(11):
                u0,v0=rng.uniform(-.316,.328),rng.uniform(-.286,.233)
                x,z=np.meshgrid(u0+np.linspace(-.06,.06,5),v0+np.linspace(-.033,.038,4))
                sheet=q(x,z)
                sheet[:,:,1]+=.00134+.00047*np.sin(84*x+117*z)
                b.grid(sheet,"ebbe55",BRASS)
        if sear:
            for j in range(3):
                x=np.broadcast_to(np.linspace(-.351,.395,13),(2,13))
                y=(j-1)*.224-.28*x+.018*cos(phase+j)+np.array([[0],[.017]])
                b.grid(q(x,y)+[0,.00074,0],col(c,"804129",.496),FOOD)


def don(b,p,r=.151,h=.102,c="4d2925",rice=True):
    with b.at(p):
        b.lathe(O,[(.003,0),(0,r*.382),(.009,r*.429),(.015,r*.411),(.019,r*.389),
                   (h*.32,r*.644),(h*.521,r*.788),(h*.69,r*.896),(h*.936,r),
                   (h,r*1.015),(h+.0013,r*.991),(h,r*.964),(h*.689,r*.854),(.028,r*.427),(.027,0)],
                c,URUSHI,m=48)
        b.ring([0,h,0],r*1.005,.0026,"b3462a" if c!="f8f2ec" else MARINE,GLAZE,48,7)
        b.ring([0,h*.271,0],r*.556,.0017,"c09756",BRASS,44,5)
        if rice:
            b.ellipsoid([0,h*.793,0],[r*.923,h*.306,r*.921],"e6ddc8",PASTE,36,17,irreg=.023)
            rng=detail_rng(b,"rice")
            for i in range(244):
                if i<132:a,l,turn=U(0,tau),U(.61,.877),U(0,tau)
                else:a,l,turn=rng.random()*tau,rng.uniform(.42,.908),rng.random()*tau
                y=h*(.81+.307*sqrt(max(.0,1-(l/.928)**2)))
                sauce=max(0,.466*cos(a*5+l*13)+.299*cos(a*9-l*4)-.177)
                b.ellipsoid([cos(a)*r*l,y,sin(a)*r*l],[.0042,.0022,.0021],
                            col(IVORY,"bb7043",sauce),GLAZE if sauce>.249 else PASTE,7,3,turn)


def gyoza(b,p,count=6,wings=True):
    with b.at(p):
        rng=detail_rng(b,"gyoza")
        for i in range(count):
            with b.at([(i-(count-1)/2)*.039,0,rng.uniform(-.003,.003)],-.116+rng.uniform(-.033,.033)):
                a,t=np.meshgrid(np.linspace(0,tau,17),np.linspace(-1,1,28))
                span=np.maximum(.0,1-t*t)**.563
                x=.009*t*t+.017*span*np.cos(a)
                y=.015+.015*span*np.sin(a)
                b.grid(np.stack((x,y,.046*t),2)[:,::-1],"f2d8ab",PASTE,smoothx=True,shade=.973+.046*np.cos(5*a+t))
                u,v=np.meshgrid(np.linspace(-1,1,45),np.linspace(0,1,6))
                f=rng.randint(5,7)
                fold=np.cos((u-.039*v)*pi*f)
                shape=(1-u*u)**.54
                edge=np.stack([.011*u*u-shape*(.012*v+.0029*fold*v),
                               .014+shape*(.012+.011*v+.0017*fold*v),.0465*u],2)
                b.grid(edge,"e7c495",PASTE,shade=.937+.097*fold*v)
                b.tube(edge[-1],.00159,"f7dfaf",PASTE,m=6)
                for j in range(f):
                    a=(j+.5)/f*2-1
                    s=sqrt(max(.0,1-a*a))
                    b.tube([[.01*a*a-.016*s,.016,.044*a-.002],
                            [.01*a*a-.017*s,.014+.01*s,.044*a],
                            [.011*a*a-.013*s,.014+.018*s,.044*a+.002],
                            [.012*a*a-.008*s,.014+.022*s,.044*a+.005]],
                           [.001,.0032,.0034,.0019],"f6e4b9",PASTE,7,3)
                for j in range(5):
                    a=-.68+.34*j
                    span=1-a*a
                    b.ellipsoid([.009*a*a-.014*span,.011,.043*a],[.0042,.005,.008],
                                "bc7535" if j%2 else "d79a4d",FOOD,9,5,rx(.137*j))
                # Toasted strip follows the outside curve of the wrapping.
                u,v=np.meshgrid(np.linspace(-.93,.93,21),np.linspace(-.95,.95,7))
                arch=np.sqrt(1-u*u)
                px=.009*u*u+.0169*arch*np.cos(v)
                py=.0143+.015*arch*np.sin(v)
                b.grid(np.stack([px,py,.046*u],2)[:,::-1],"bc6531",FOOD,shade=.988+.145*np.cos(18*u+v))
                if wings:
                    for side in TWO:
                        t=np.linspace(-.042,.042,17)
                        rim=.018+.003*np.sin(514*t+i)
                        b.grid([np.stack((side*rim*factor,.002+np.sin(172*t)*.0006,t),1)
                                for factor in (.22,.877,1.123)],"d99d51",FOOD)
                        for j in range(6):
                            b.ring([side*.018,.0027,.012*(j-2.5)],rng.uniform(.003,.007),.00085,"dfb471",FOOD,10,4)


def noodle_nest(b,p,r,h,c="e8d49b"):
    with b.at(p):
        rng=detail_rng(b,"noodles")
        for j in range(24):
            t=np.linspace(-1,1,43)
            phase=rng.uniform(0,tau)
            x=r*t*(.712+.054*cos(j))
            z=r*(.387*sin(j*1.623)+.135*np.sin(t*4+phase)+.042*np.sin(26*t+phase))
            y=h*(.514-.673*t*t+.305*np.sin(t*11+phase))+.0032*np.cos(31*t+phase)
            with b.at(O,j*2.398):
                b.tube(np.stack((x,y,z),1),.00265,C(c)*rng.uniform(.931,1.062),PASTE,7,cap=True)


def garnish(b,p,rich=True):
    """Cucumber, shiso and a cut radish in a translucent fan."""
    with b.at(p):
        for i in range(3):
            with b.at([-.031+.013*i,.013+.004*i,.018-.007*i],rot(-.32)@rx(1.029)):
                b.rod([0,-.004,0],[0,.004,0],.028,"4a793c",FOOD,m=32,cap=True)
                b.rod([0,.0038,0],[0,.0048,0],.025,"bcce88",PASTE,m=32,cap=True)
                for j in range(3):
                    with b.at(O,j*tau/3):
                        b.ellipsoid([0,.0049,.009],[.0031,.00063,.007],"ebe3ac",FOOD,8,4)
        for j in range(2):
            with b.at([.029,.012,-.016],rot(-.409-.986*j)@rx(-.627)):
                u,v=np.meshgrid(np.linspace(-1,1,9),np.linspace(0,1,17))
                x=u*.034*np.sin(pi*v)**.743*(1+.117*np.cos(43*v))
                y=.006*np.sin(v*6+u*u)+.012*u*u*v
                leaf=np.stack([x,y,.082*v],2)
                b.grid(leaf,"548b48",PASTE,shade=.983+.11*np.sin(v*27-5*np.abs(u)))
                b.tube(leaf[:,4]+[0,.00074,0],.00083,"b3b965",PASTE,6)
        if rich:
            with b.at([.037,.024,.038],rot(-.44)@rx(1.183)):
                for i in range(6):
                    with b.at(O,i*tau/6):
                        b.ellipsoid([0,0,.017],[.011,.005,.012],"da87a0",PASTE,12,6)
                        b.ellipsoid([0,.003,.016],[.009,.004,.011],"f4e2d3",PASTE,12,6)
                b.ellipsoid([0,.004,0],[.012,.004,.012],"f5d4ce",PASTE,16,8)
                b.ellipsoid([0,.008,0],[.004,.002,.004],"bc7744",FOOD,10,5)


def tuna(b,p,variant=0):
    with b.at(p):
        don(b,O)
        for j in range(12):
            a=j*tau/12+.046*sin(j*2.903)
            c=(["ac3134","c83d3c","d3655e","c14743","bb302d","b64140"][j%6] if variant else
               ["ea8d6c","e89177","f6d4b4","ebdac5","b43b3f","d47174","eba26a","ebccb8",
                "ecd2ae","e99879","c36557","a6454f"][j])
            with b.at(O,a):
                ribbon(b,[0,.122+.003*cos(j*7),.086],.069,.104,c,rx(.227)@rz(.172),j%3!=1,foil=j==11)
        # Under the fish, shredded radish and small pickled ginger folds.
        rng=detail_rng(b,"tsuma")
        for j in range(19):
            a=j*2.4
            with b.at([.047*sin(a),.122,.047*cos(a)],a):
                b.tube([[-.017,0,0],[-.012,.009,.017],[.006,.013,.023],[.021,.003,.039]],
                       .001,rng.choice(("ede0c0","f4e7d5","ffe7d4")),PASTE,5,3)
        if not variant:
            for i in TWO:
                with b.at([.024*i,.155,-.012],rot(-i*.317)@rx(.558)):
                    b.ellipsoid([0,.0,-.064],[.016,.02,.044],"dc764e",FOOD,24,10)
                    for j in range(7):
                        b.ellipsoid([0,0,j*.011-.02],[.018-.001*j,.022-.0015*j,.012],
                                    "eea297" if j%2 else "f2c39c",FOOD,15,7)
                    for s in TWO:
                        b.ellipsoid([s*.011,.009,-.092],[.0033,.0045,.005],SUMI,URUSHI,10,5)
                        b.tube([[s*.01,.015,-.087],[s*.023,.065,-.132],[s*.06,.073,-.123]],
                               .00096,"df9672",ROPE,6,5)
        for i in range(32):
            a=i*2.402
            r=.032*sqrt((i+.5)/32)
            b.ellipsoid([r*sin(a)-.032,.143+.005*cos(i*4),r*cos(a)-.029],
                        [.0061,.005,.0056],rng.choice(("ed6721","d35523","f4882f")),GLAZE,9,5)
        garnish(b,[.003,.136,.007],not variant)
        b.ellipsoid([.083,.134,.043],[.017,.013,.017],"94b553",PASTE,20,9,irreg=.226)
        for j in range(5):
            b.ellipsoid([.083,.14+.0016*j,.043],[.016-.001*j,.003,.013],C("9bb752")*(.964+.04*j),PASTE,16,5)


def eatset(b,p,mode=0):
    with b.at(p):
        tuna(b,[0,0,.006],mode)
        with b.at([.251,0,.098]):
            don(b,O,.076,.068,"3c2828",False)
            beverage(b,.053,.065,"bd914d",GLAZE)
            for i in range(11):
                with b.at(O,i*2.4):
                    z=.012+.037*i/11
                    if i%2:
                        b.ring([0,.053,z],.006,.00194,"7e9149",PASTE,14,5)
                    else:
                        a,t=np.meshgrid(np.linspace(-1,1,6),np.linspace(-1,1,7))
                        b.grid(np.stack([a*.009,.054+.0021*np.sin(3*a+5*t),z+.008*t],2),"545230",FOOD)
        chop(b,[0,0,.218],DARK)
        cup(b,[.25,.001,-.118],"937650","948950",handle=False)
        with b.at([-.204,0,.072]):
            plate(b,O,.058,.021,"a6b4ad")
            beverage(b,.009,.039,"562d24",GLAZE)

def backwall(b,w,d,h,titles,wood="694733",paper="f6ead2",kitchen=True):
    """Open pass, kitchen cupboards, sinks, bottles and handwritten menu slats."""
    n=len(titles)
    with b.at([0,0,-d/2]):
        for s in TWO:
            b.box([s*w*.459,1.41,1.539],[w*.082,2.821,.164],wood,WOOD)
        rectall(b,0,1.629,w,.646,0,1.017,wood,WOOD)
        over(b,[0,1.089,1.873],w,.751,PINE,WOOD,.076)
        for x in np.linspace(-w*.443,w*.442,round(w/.133)):
            b.box([x,.46,1.967],[.061,.904,.032],C(wood)*1.241,WOOD)
        b.box([0,(1.964+h)*.5,1.526],[w,h-1.964,.348],"e5d8bd",60)
        for s in TWO:
            b.box([0,1.982+.662*(s>0),1.719],[w,.079,.127],wood,WOOD)
        for i,t in enumerate(titles):
            with b.at([(i-(n-1)/2)*min(.582,(w-1.454)/n),2.323,1.767]):
                b.box(O,[.272,.533,.057],paper,WASHI,bevel=.006)
                b.label([0,.0,.031],.209,.497,t,SOY,ts='brush',vertical=True)
        if kitchen:
            b.box([0,.419,.324],[w,.839,.652],"958f88",METAL,bevel=.009)
            b.box([0,.871,.326],[w,.081,.682],"bfb8ae",METAL,bevel=.008)
            for i,x in enumerate(np.linspace(-w*.5+.337,w*.5-.337,max(4,int(w/.727)))):
                b.box([x,1.559,.209],[.724,.039,.412],PINE,WOOD,bevel=.006)
                if i%3==1:
                    for j in range(7):plate(b,[x,.934+j*.021,.353],.149,.021)
                else:
                    b.box([x,.921,.309],[.425,.031,.391],"5a504e",METAL,bevel=.009)
                    b.tube([[x,.934,.143],[x,1.233,.166],[x,1.203,.364]],.011,"a9aaa6",METAL,m=9,fac=4)
                for j in range(6):jar(b,[x+(j-2.5)*.109,1.581,.237],U(.136,.257),choose([SOY,MINT,IVORY,CINNABAR]),r=.044)
        for x in np.linspace(-w*.38,w*.38,8):
            with b.at([x,0,2.574],0):stool(b,O,.427,.383,.716,wood,"785948",False)
            b.box([x,1.093,1.891],[.538,.005,.359],IVORY,WASHI)
            chop(b,[x,1.098,2.013],WALNUT)
        for x in np.arange(-w*.5+.863,w*.5,.982):condiments(b,[x,1.091,1.609])


def eatrow(b,x,z,n=3,step=1.693,w=1.627,d=.818,c="bc8759",cloth=None,seat="8a6b5b",frame=DARK,service=True,angle=0,seat_inset=0):
    with b.at([x,0,z],angle):
        for j in range(n):
            z0=(j-(n-1)*.5)*step
            pedestal(b,[0,0,z0],w,d,c,cloth=cloth)
            for s in TWO:
                for x1 in ([-.361,.361] if w>1.21 else [0]):
                    with b.at([x1,0,z0+(d*.5+.25)*s],0 if s==1 else pi):
                        if seat_inset:
                            # Slide the raked back under its own place. The aisle edge
                            # stays aligned with the neighbouring table's chairs.
                            stool(b,[0,0,-seat_inset],.406,.423,.432,frame,seat,hit=False)
                            b.barrier(0,0,.489,.516)
                        else:
                            stool(b,O,.406,.423,.432,frame,seat)
            if service:
                condiments(b,[-w/2+.184,.756,z0])
                menu(b,[-w/2+.189,.756,z0-.152])
            if j==1 and n>2:small_vase(b,[w/2-.144,.755,z0],.047,"a18862",.158)


def diner(b,p,w,d,c="a97558",h=.746,seat="aa704a",cloth=None):
    with b.at(p):
        pedestal(b,O,w,d,c,h,cloth=cloth)
        for s in TWO:
            for j in range(max(1,int(w/.644))):
                with b.at([(j-(int(w/.644)-1)*.5)*.65,0,s*(d/2+.238)],0 if s>0 else pi):
                    stool(b,O,c=DARK,seat=seat)
