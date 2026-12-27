"""The first travel segment. Omicho seafood and fruit, Hanton rice, and shaved ice."""
from kitchen import *
from confections import cream_ridge,herb
from ichiba import arcade


def handbill(b,p,w,h,title,c="9f4b41",a=0):
    with b.at(p,a):
        b.box(O,[w,h,.033],DARK,WOOD)
        b.box([0,0,.021],[w-.025,h-.028,.013],"f7e4c6",PAPER)
        with b.at([w*.063,h*.016,.032],rx(pi*.5)):
            medallion(b,O,min(w,h)*.351,c,13)
        b.label([-w*.321,.006,.042],w*.229,h*.86,title,"413128",ts="brush",vertical=True)
        for i in range(5):b.box([w*.369,(i*.041-.352)*h,.04],[w*.103,h*.012,.001],WINE,PAPER)


def seafood_sample(b,p,index):
    """Life-size resin samples on tilted display mounts, with visible rice under the fish."""
    palette=("dc845f","ca5545","edb998","e89367","f7d49a","c85754","e1ad90","a93538")
    with b.at(p):
        b.box([0,.039,-.029],[.183,.079,.139],"42332d",WOOD,bevel=.009)
        b.box([0,.055,.002],[.211,.019,.153],"654932",WOOD,rx(.499),bevel=.004)
        with b.at([0,.091,0],rx(.55)):
            don(b,O,.137,.082,("352931","512329","763329","302723")[index%4],False)
            b.ellipsoid([0,.064,0],[.122,.032,.123],"eadfc9",PASTE,32,12,irreg=.016)
            for j in range(9):
                angle=j*tau/9+index*.814
                with b.at(O,angle):
                    tint=palette[(j+index*3)%len(palette)] if index%7!=1 else palette[(1,5,7)[j%3]]
                    if index%7==3:
                        b.ellipsoid([0,.089,.078],[.028,.018,.049],"f7c990",PASTE,14,7,rx(.139),irreg=.12)
                        continue
                    u,t=np.meshgrid(np.linspace(-1,1,9),np.linspace(-1,1,9))
                    grain=.5+.5*np.cos(13*t+2.4*u+.55*np.sin(4*t-u))
                    r=.037*u*(1+.171*t-.126*u**4)
                    v=.081+.051*t+.002*np.cos(9*u)
                    y=.097-.013*t+.006*u+.0023*np.cos(4*u+1.97*t+j)
                    fish=np.stack([r,y,v],2)
                    b.grid(fish,col(tint,"fce6bf",.32*grain[...,None]**4),FOOD)
                    for edge in (fish[0],fish[-1],fish[:,0],fish[:,-1]):
                        b.grid([edge,edge-[0,.009,0]],C(tint)*.802,PASTE)
            for j in range(4):
                b.ellipsoid([.018*sin(j*1.31),.104,.022*cos(j*1.31)],[.022,.009,.048],
                            "51803c",PASTE,10,6,rot(j*1.31)@rx(.37))
            if index%7 in (0,4,5,6):
                for i in TWO:
                    with b.at([.011*i,.119,.024],rot(i*.49)@rx(.41)):
                        b.ellipsoid([0,0,-.04],[.014,.016,.062],"da8256",FRUIT,17,7)
                        for j in range(4):
                            b.ellipsoid([0,0,j*.014-.001],[.013,.012,.009],"f5c49d",FOOD,9,5)
                        for s in TWO:
                            b.tube([[s*.008,.007,-.082],[s*.023,.018,-.122],[s*.047,.014,-.139]],
                                   .001,"f7b98b",PASTE,5,4)
            elif index%7==2:
                for j in range(71):
                    r=.058*sqrt((j+.5)/71)
                    b.ellipsoid([r*sin(j*2.4),.116+.004*cos(j*1.1),r*cos(j*2.4)],[.006,.006,.006],
                                ("df6229","ff8127")[j%2],GLAZE,7,4)
            for j in range(3):
                b.ellipsoid([-.032+.014*j,.125,.028],[.019,.004,.019],"aad767",GLAZE,18,6,rx(.754))
            b.ellipsoid([.064,.112,.016],[.016,.013,.015],"93ac53",PASTE,14,8,irreg=.136)


def hirai_entrance(b,w,d):
    """The left recess contains the sample bowls. The paper lantern hangs to the right."""
    z=d*.5
    with b.at([0,0,z]):
        for s in TWO:
            b.barrier(s*2.753,.163,3.718,1.372)
            b.box([s*2.76,1.286,-.117],[3.141,2.584,.191],"5e422f",WOOD,bevel=.012)
            for x in (1.142,4.252):
                b.box([x*s,1.349,.21],[.163,2.726,.643],"402d20",WOOD,bevel=.012)
            # Frames and paper lining are also visible from the dining room.
            with b.at([s*2.722,0,-.232],pi):
                b.box([0,.534,.018],[2.939,1.059,.069],"513528",WOOD,bevel=.009)
                screen(b,[0,1.828,.048],2.879,1.444,"65452d","edd3a7",.154,.242)
                for i in range(3):
                    x=(i-1)*.75
                    b.box([x,1.874,.119],[.484,.812,.044],"976741",WOOD,bevel=.006)
                    b.box([x,1.874,.145],[.452,.776,.016],"f4e8c8",WASHI)
                    b.label([x,1.87,.156],.229,.693,("地魚","海鮮丼","大漁")[i],SOY,ts="brush",vertical=True)
            b.box([s*1.086,1.182,-.179],[.055,2.364,.08],"2f2b28",METAL,bevel=.004)
            b.rod([s*1.03,.932,-.094],[s*1.03,1.253,-.094],.014,"b5a28e",BRASS,m=24,cap=True)
            for y in (.955,1.236):
                b.rod([s*1.091,y,-.167],[s*1.03,y,-.094],.011,"a59578",BRASS,m=16)
        b.box([0,2.702,.196],[w,.586,.719],"3b2b25",WOOD,bevel=.009)
        b.label([0,2.627,.563],2.996,.258,"近江町海鮮丼家　ひら井","f0d597",ts="brush")
        for i in range(29):
            b.box([.287*(i-14),2.856,.46],[.057,.066,1.06],"533c2b",WOOD,rx(.15),bevel=.005)
        kawara(b,0,3.008,.291,w,.749,.129,near=True)
        b.box([0,.012,.173],[2.217,.026,1.64],"716965",GRANITE,bevel=.007)
        b.box([0,.029,.201],[1.492,.013,1.478],"a72e29",CLOTH,bevel=.004)
        for s in TWO:b.box([s*.774,.024,.166],[.025,.002,.956],"cdb391",BRASS)
        b.box([0,.024,.956],[2.176,.008,.021],"c3b5a5",METAL)
        for j in range(2):
            b.box([0,.0365,-.072+.036*j],[1.481,.002,.018],"572d22",CLOTH)
        # A high central passage with longer printed panels on the jambs.
        noren(b,[-.925,2.422,.43],.893,.931,"d8992e",None,1,breeze=.095)
        noren(b,[.007,2.422,.43],.952,.384,"d8992e",None,1,breeze=.084)
        noren(b,[.948,2.422,.43],.892,.925,"e3aa3f",None,1,breeze=.116)
        b.label([-.895,1.952,.517],.283,.612,"ひら井","402b23",ts="brush",vertical=True)
        b.label([-1.125,1.991,.517],.099,.591,"近江町海鮮丼家","402b23",ts="serif",vertical=True)
        for s in TWO:b.barrier(.936*s,.45,1.068,.401)
        with b.at([-2.703,0,0]):
            b.box([0,.253,.238],[2.972,.47,.513],"483126",WOOD,bevel=.01)
            b.box([0,.233,.507],[2.878,.226,.036],"f7e9c3",MILK,bevel=.007)
            b.label([0,.23,.528],2.333,.156,"金沢　近江町の海の幸","67482b",ts="brush")
            b.box([0,1.396,.032],[2.946,1.911,.145],"e9c785",WASHI,bevel=.007)
            for s in TWO:
                b.box([s*1.459,1.392,.352],[.051,1.817,.54],"c48b59",WOOD,bevel=.005)
            for i in range(4):
                y=.516+.437*i
                b.box([0,y,.36],[2.843,.037,.465],"452e27",WOOD,bevel=.005)
                b.box([0,y+.218,.126],[2.832,.401,.036],"48322a",WOOD,bevel=.005)
                litbar(b,0,y+.39,.528,2.746,.068,h=.023)
                for j in range(5):
                    x=(j-2)*.563
                    n=i*5+j
                    seafood_sample(b,[x-.042,y+.019,.344],n)
                    b.box([x+.161,y+.151,.478],[.113,.252,.027],"282628",WOOD,bevel=.003)
                    b.label([x+.161,y+.151,.495],.074,.208,
                            ("海鮮丼","まぐろ丼","いくら丼","天丼","甘えび","近江町丼","特選丼")[n%7],
                            IVORY,ts="brush",vertical=True)
            for y in (.488,2.289):
                b.box([0,y,.625],[2.975,.048,.062],"3b2e20",WOOD,bevel=.006)
            for s in TWO:
                facing(b,[s*.728,1.393,.618],1.45,1.777,"d5e6ea")
            b.box([0,1.403,.622],[.013,1.799,.016],"a79677",BRASS)
        with b.at([2.723,0,0]):
            screen(b,[.348,1.371,.048],2.163,1.982,"41302b","d9c7a7",.18,.401)
            b.box([.355,.219,.119],[2.174,.431,.181],"4c372c",WOOD,bevel=.007)
            b.box([-.785,1.44,.173],[.081,1.84,.131],"453328",WOOD,bevel=.006)
            b.box([-.841,2.393,.454],[.115,.088,.948],"4b372e",WOOD,bevel=.008)
            b.rod([-.853,2.36,.771],[-.853,1.962,.771],.012,"645440",METAL,m=16)
            with b.at([-.853,1.226,.771]):
                lamp(b,O,.393,1.667,"f6ead1","")
                for side in TWO:
                    with b.at(O,0 if side>0 else pi):
                        b.label([0,.036,.406],.396,.876,"丼家","392620",ts="brush",vertical=True)
                        b.label([0,.501,.397],.511,.12,"近江町 海鮮","392620",ts="brush")
                        b.label([0,-.515,.396],.406,.145,"ひら井","392620",ts="brush")
                b.barrier(0,-.176,.997,1.433)
            with b.at([.41,0,.617],-.1):
                for s in TWO:
                    b.rod([s*.391,.009,.096],[s*.391,1.431,-.139],.023,"977759",METAL,m=24)
                    b.rod([s*.391,.009,-.164],[s*.391,.775,-.04],.021,"977759",METAL,m=24)
                for j in range(3):
                    with b.at([0,.403+.372*j,.06-.064*j],rx(-.161)):
                        b.box(O,[.761,.353,.032],"885c3c",WOOD,bevel=.006)
                        b.box([0,0,.019],[.726,.323,.015],"efe4c9",WASHI)
                        b.label([0,.051,.031],.626,.116,("海鮮丼","まぐろ丼","旬の刺身")[j],
                                "6f3127",ts="brush")
                        for i in range(4):
                            b.box([.055*sin(i),-.052-i*.023,.031],[.466+.12*cos(i+j),.008,.005],SOY,PAPER)
                b.barrier(0,-.011,.985,.511)


def hirai(*,venue=location,front=arcade):
    b=venue("hirai","近江町海鮮丼家ひら井　いちば館店",[-.12,3.893,-.146,-.12,0],fov=59)
    w=8.754;d=12.36;h=3.055
    interior(b,w,d,h,wall="e6d9bb",wood="513d2f",floor='tile',modern=True,lights="spot",ceiling="eee2cf",planks="ac9e89",front=False)
    backwall(b,w,d,h,["のど黒","海鮮丼","加能蟹","能登極み丼","大トロ丼","白海老","甘えび","刺身","焼き魚","あら汁"])
    # The display prep area behind the pass is not a free-standing walk polygon.
    b.barrier(0,-5.031,w,2.438)
    b.box([0,1.924,-4.368],[7.789,.042,.259],"9a724d",WOOD,bevel=.005)
    b.box([0,1.895,-4.32],[7.563,.018,.066],"ffe9ac",MILK,bevel=.004)
    for i in range(8):
        x=(-.38+.76*i/7)*w
        b.box([x,1.491,-4.799],[.943,.739,.016],"e4ece4",GLASS)
        for s in TWO:
            b.box([x+.466*s,1.496,-4.8],[.012,.749,.031],"9b8969",BRASS)
        b.box([x,.418,-5.544],[.979,.768,.041],"837d70",METAL,bevel=.009)
        b.rod([x-.086,.734,-5.491],[x+.086,.734,-5.491],.012,"c5b699",METAL,m=16,cap=True)
        b.barrier(x,-3.598,.625,.639)
    for s in TWO:
        b.barrier(s*4.135,.835,.561,10.241)
        # Close the inaccessible slot between table ends and wainscot.
        b.barrier(s*3.754,1.172,1.082,7.299)
        b.barrier(s*2.895,1.236,1.102,8.075)
        with b.at([s*(w*.5-.161),0,1.516],-s*pi*.5):
            b.box([0,.543,0],[8.826,1.098,.251],"4f3228",WOOD)
            for j in range(46):
                b.box([4.295-j*.189,.523,.124],[.184,1.009,.044],C("513324")*U(.847,1.091),WOOD)
            b.box([0,1.083,.176],[8.722,.061,.166],DARK,WOOD,bevel=.007)
            for j in range(6):
                handbill(b,[(j-2.5)*1.27,1.765,.077],1.039,1.226,["能登","真鯛","香箱蟹","寒鰤","大漁","近江町"][j],choose(["ecb650","bc4d32","569188","6599a9"]))
        eatrow(b,s*2.618,1.236,n=4,step=1.934,w=1.983,d=.843,c="d7b381",seat="5f382c",angle=0 if s<0 else pi,seat_inset=.053)
        for j in range(4):
            z=1.236+(j-1.5)*1.934
            with b.at([s*2.618,0,z],0 if s<0 else pi):
                if j%2==0:
                    eatset(b,[.402,.749,.046],j%3==2)
                    eatset(b,[-.364,.749,.054],j%3!=2)
                else:
                    plate(b,[.334,.749,0],.095,.024,"d5d7cc")
                    glass(b,[.487,.749,-.107],"96573d",.099,.133)
    front(b,d*.5,w,2.357,"近江町海鮮丼家　ひら井")
    hirai_entrance(b,w,d)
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
            b.ellipsoid(O,[r,r*.881,r],"b5bb70",FOOD,32 if top else 20,17 if top else 11)
            # Netted melon skin follows the spheroid, with intersecting broken diagonals.
            if top:
                v=np.linspace(-1.27,1.255,23)
                for s in TWO:
                    for n in range(9):
                        a=n*tau/9+s*v*1.11+.052*np.sin(17*v+4*n+s)
                        rad=(r+.0003)*np.cos(v)
                        b.tube(np.stack([rad*np.sin(a),r*.881*np.sin(v),rad*np.cos(a)],1),
                               .00066,"ddd798",PASTE,m=4)
            else:
                for t in (-.41,.1,.49):
                    hoop(b,r*sqrt(1-t*t),r*t*.881,.00092,"cec587",PASTE,19)
            b.tube([[-r*.338,r*1.074,.01],[0,r*1.03,.0],[r*.351,r*1.117,0]],.0041,"7e813e",WOOD,m=10,fac=4,cap=True)
            b.rod([0,r*.812,0],[0,r*1.037,0],.0055,"70804e",WOOD,m=7)
        else:
            c={2:"ea9e3c",4:"d74f30",5:"ed9382",6:"ebc056",7:"d8b976"}[j]
            b.ellipsoid(O,[r,r*U(.89,1.108),r],C(c)*U(.916,1.106),FRUIT,24 if top else 13,12 if top else 9)
            b.rod([0,.911*r,0],[0,1.145*r,.004],.0028,"62432a",WOOD,m=6)
            b.ellipsoid([.019,1.061*r,.002],[.02,.0026,.011],"547436",FOOD,9,4,rx(.213))


def marketbin(b,p,w,d,name,i,rich=False):
    with b.at(p,rx(.124)):
        tray(b,O,w,d,PINE,WOOD)
        for s in TWO:
            b.box([0,.054,s*(d-.014)/2],[w,.112,.013],PINE,WOOD,bevel=.0035)
            b.box([s*(w-.014)/2,.054,0],[.014,.112,d-.002],"c6a372",WOOD,bevel=.0035)
        r={0:.044,1:.076,2:.055,3:.047,4:.061,5:.048,6:.035,7:.057}[i]
        nx=max(2,int(w/(r*2.065)));nz=max(2,int(d/(r*2.083)))
        for x in np.linspace(-w/2+r*1.22,w/2-r*1.22,nx):
            for z in np.linspace(-d/2+r*1.224,d/2-r*1.224,nz):
                fresh(b,[x+U(-.008,.008),r+.036+U(-.011,.013),z+U(-.011,.009)],r,i,rich)
        b.box([.0,.092,d*.5+.012],[.18,.083,.014],"f8e6ac",WASHI,bevel=.0035)
        b.label([0,.092,d*.5+.021],.167,.058,name,"762d24",ts='brush')


def banana_hand(b,p,turn):
    with b.at(p,turn):
        for j in range(5):
            s=(j-2)*.023
            path=np.array([[0,.064,-.098],[s*.665,.046,-.059],[s,.03,.006],
                           [s*1.183,.042,.071],[s*1.208,.072,.1]])
            tint=("e4be4a","edd256","e3b73e","dcb944","ecd366")[j]
            b.tube(path,[.006,.014,.016,.013,.004],tint,FRUIT,m=12,fac=4,cap=True)
            b.ellipsoid(path[-1],[.005,.006,.005],"705132",PASTE,7,4)
        b.rod([0,.059,-.09],[0,.077,-.118],.013,"8b8b38",WOOD,m=12,cap=True)


def berry_pack(b,p,i):
    """Clear punnet with a simple snap lid and a folded paper insert."""
    with b.at(p,.02*sin(i*11)):
        b.box([0,.024,0],[.186,.048,.128],"e4ecef",GLASS,bevel=.01)
        b.box([0,.006,0],[.171,.009,.119],"ece0c7",PAPER,bevel=.004)
        for j in range(3):
            for k in TWO:
                t=i*7+3*j+k
                strawberry(b,[(j-1)*.054,.037,.027*k],.023+.002*sin(t),
                           rot(t*1.24)@rx(.83+.441*cos(t)),("a72024","d6372b","cd4029")[t%3],False)
        b.box([0,.069,0],[.188,.029,.13],"f2f4ef",GLASS,bevel=.01)
        piping(b,.192,.135,.054,.005,.0021,"bbcfcc",GLAZE)
        b.box([.071,.084,.0],[.031,.004,.108],"fff3db",WASHI,bevel=.0018)
        b.label([.071,.087,0],.021,.093,"いちご","ac3b30",rx(-pi/2),ts="brush",vertical=True)


def fruit_taster(b,p,i,j):
    with b.at(p,(i-4.5)*.037):
        kind=(i+j*6)%5
        h=.128 if kind==3 else .11+.006*cos(i+j)
        r=.075+.0024*cos(i*1.841+j)
        b.lathe(O,[(0,0),(0,.051),(.004,.054),(.01,.054),(h-.008,r-.001),(h-.005,r+.001),
                   (h,r+.002),(h,r-.001),(.012,.051),(.005,.049),(.005,0)],"dcecf1",GLASS,m=36)
        hoop(b,r+.001,h-.002,.00147,"eff7f2",GLAZE,36)
        hoop(b,.053,.005,.0011,"d5e0df",GLASS,32)
        rng=detail_rng(b,"fruit")
        if kind!=3:
            # Stagger each layer. A single loose top fruit breaks the rim silhouette.
            palette=(("b4c959","a4be48","bdcf74"),("9b5064","803856","674260"),
                     ("a9c34c","9cba55","a8c550"),(),("aece64","904159","eeb153"))[kind]
            for layer,count in enumerate((4,6,7,2)):
                y=.027+.037*layer
                for k in range(count):
                    a=k*tau/count+layer*.597+i*.257
                    d=(.028,.04,.046,.022)[layer]
                    r0=.019+.002*rng.random()
                    x,z=d*cos(a),d*sin(a)
                    b.ellipsoid([x,y,z],[r0,r0*1.081,r0*.996],
                                C(rng.choice(palette))*rng.uniform(.933,1.074),FRUIT,24 if not j and 2<=i<=7 else 14,12 if not j and 2<=i<=7 else 8,rot(a)@rx(.332))
                    if layer>1:
                        b.ellipsoid([x+.002,y+r0*1.06,z-.006],
                                    [.0025,.00092,.0021],"857e34",PASTE,7,4,rx(.27))
            b.ellipsoid([0,.084,0],[.023,.024,.023],palette[1],FRUIT,18,10)
        else:
            for k in range(5):
                a=k*2.4
                strawberry(b,[.034*cos(a),.044+k*.02,.034*sin(a)],.028,
                           rot(a)@rx(.8+.281*sin(i*3+k)),"c42e2b",k==4)
        b.rod([-.009,.032,-.019],[.051,h+.069,-.013],.0021,"d5aa63",WOOD,m=12,cap=True)
        b.box([.046,h+.052,-.013],[.038,.024,.002],"f6e7c4",PAPER,bevel=.0008)
        b.label([.046,h+.052,-.0114],.032,.016,"牧",WINE,ts="brush")


def taped_carton(b,p,w,d,h,c,caption,i):
    with b.at(p,.019*sin(i*7)):
        b.box([0,h*.5,0],[w,h,d],c,WASHI,bevel=.005)
        b.box([0,h-.021,0],[w+.006,.039,d+.006],C(c)*.919,WASHI,bevel=.004)
        b.box([0,h*.5,d*.5+.004],[w*.461,h*.421,.009],"f5ecd4",PAPER,bevel=.003)
        b.label([0,h*.49,d*.5+.01],w*.379,h*.283,caption,("405741","9e3f37","455b72")[i%3],ts="brush")
        for s in TWO:
            b.box([w*.318*s,h*.5,0],[.017,h+.004,d+.009],"e4cf98",WASHI)
            b.box([w*.5*s,h*.586,.0],[.004,h*.138,d*.302],"5c422c",PAPER)
        b.box([0,h+.001,0],[w-.025,.001,.022],"bc9a64",WASHI)


def produce_crate(b,p,c,caption):
    with b.at(p):
        b.box([0,.021,0],[.598,.037,.488],c,PLAIN,bevel=.005)
        for y in (.056,.166,.239):
            b.box([0,y,0],[.608,.034,.494],C(c)*.843,PLAIN,bevel=.004)
        b.box([0,.114,0],[.594,.212,.451],"514837",PLAIN)
        for s in TWO:
            for j in range(12):
                b.box([.052*(j-5.5),.132,s*.233],[.018,.213,.021],c,PLAIN)
            for j in range(8):
                b.box([s*.294,.128,.061*(j-3.5)],[.019,.228,.02],c,PLAIN)
        b.box([0,.117,.244],[.262,.096,.012],"e7debf",WASHI)
        b.label([0,.115,.253],.212,.061,caption,"385943",ts="serif")


def produce_stand(b,s,names):
    x=s*1.937
    with b.at([x,0,2.901]):
        table(b,O,2.75,1.484,.711,"6a4f35")
        if s<0:
            # Horizontal pine boards and the white strip of produce names.
            for i in range(5):
                b.box([0,.071+i*.111,.732],[2.683,.106,.043],C("c38844")*(.946+.094*cos(i*4)),WOOD,bevel=.005)
                for xx in (-1.297,-.403,.437,1.286):
                    b.rod([xx,.072+i*.111,.748],[xx,.072+i*.111,.758],.006,"80603b",BRASS,m=12,cap=True)
            b.box([0,.61,.741],[2.671,.174,.04],"eee6d5",WASHI,bevel=.007)
            for t in range(6):
                with b.at([.437*(t-2.5),.611,.766]):
                    b.box(O,[.416,.138,.014],("73a862","efb9a2","7b9d7d","9faecd","e3b476","9da677")[t],WASHI)
                    b.label([0,.001,.01],.361,.088,names[t],IVORY,ts="brush")
            for i in range(3):
                taped_carton(b,[(i-1)*.819,.004,-.394],.72,.482,.52,"c5995b",names[i+2],i)
        else:
            for t in range(4):
                u=.621*(t-1.5)
                for j in range(2):
                    produce_crate(b,[u,.015+j*.266,.353],("4f8451","e5b637","8b5735","526c83")[(t+j)%4],
                                  ("果物","石川","金沢","青果")[t])
                taped_carton(b,[u,.004,-.345],.577,.575,.49,"c08b55",names[7-t],t)
        for i in range(5):
            with b.at([.538*(i-2),0,0]):
                for j in range(3):
                    idx=(i+3*j+(s>0)*3)%8
                    y=.746+.092*j;z=.48-.472*j
                    if j>0:b.box([0,.707+.046*j,z],[.517,.091*j,.451],"b59662",WOOD,bevel=.004)
                    b.box([0,y-.015,z],[.517,.026,.447],"ab8557",WOOD,rx(.124),bevel=.004)
                    if s<0 and j==0 and i in (2,3):
                        with b.at([0,y,z],rx(.124)):
                            tray(b,O,.519,.443,"f2eae2",GLAZE)
                            for u in TWO:
                                for t in range(3):
                                    berry_pack(b,[u*.113,.015,(t-1)*.139],i+2*t+u)
                            b.box([0,.057,.231],[.224,.097,.022],"f1e2b8",WASHI,bevel=.003)
                            b.label([0,.06,.245],.165,.066,"いちご","c94538",ts="brush")
                    elif s>0 and j==0 and i==0:
                        with b.at([0,y,z],rx(.124)):
                            tray(b,O,.517,.441,"f1e9da",GLAZE)
                            for q in TWO:
                                banana_hand(b,[q*.128,.016,.029],q*.081)
                                banana_hand(b,[q*.126,.075,-.074],q*.114)
                            b.box([0,.055,.223],[.234,.09,.016],"f4dba3",WASHI,bevel=.003)
                            b.label([0,.055,.234],.2,.064,"バナナ","633922",ts="brush")
                    else:
                        marketbin(b,[0,y,z],.529,.458,names[idx],idx,rich=(j==0))
                # Paper ticket and a clothespin seen from both the aisle and the street.
                if i in (0,2,4):
                    with b.at([-.137,1.006,-.498],-.089*cos(i+s)):
                        b.rod([0,0,0],[0,.235,0],.006,"754b32",WOOD,m=12)
                        b.box([0,.249,0],[.246,.167,.014],"f6e9bf",WASHI,bevel=.004)
                        b.label([0,.273,.01],.189,.066,names[(i+6+(s>0)*3)%8],"963f2d",ts="brush")
                        b.box([0,.217,.008],[.157,.006,.006],"984728",PAPER)
                        b.box([0,.177,.007],[.035,.061,.036],"5e4431",WOOD,bevel=.004)
    with b.at([s*3.028,0,-.697],-s*pi*.5):
        rectall(b,0,-.054,4.068,.988,0,.75,"99603e",WOOD)
        b.barrier(0,.013,4.248,1.264)
        for j in range(2):
            for i in range(7):
                idx=(j*2+i)%8
                z=.362-.352*j;y=.803+j*.216
                u=(i-3)*.564
                b.box([u,.755+j*.106,z],[.556,.046+j*.212,.349],"955933",WOOD,bevel=.004)
                b.box([u,y-.013,z],[.553,.022,.346],"ad7746",WOOD,rx(.124))
                marketbin(b,[u,y,z],.558,.344,names[idx],idx)
        b.box([0,.953,-.346],[4.085,.591,.329],"80552d",WOOD,bevel=.007)
        for i in range(6):
            x=(i-2.5)*.657
            for t in range(2+i%3):
                with b.at([x,1.249+.149*t,-.323],.017*sin(t+i)):
                    taped_carton(b,O,.619,.328,.149,("c39968","d3ab6e","d6c089","e2ce80")[(i+t)%4],
                                 names[(i+3)%8],i+3)
        for y in (1.986,2.433):
            b.box([0,y,-.298],[4.114,.033,.447],"987451",WOOD,bevel=.007)
            for j in range(6):
                x=(j-2.5)*.653
                b.box([x,y+.177,-.284],[.601,.317,.364],"c8ac7f" if j%2 else "a9764e",WASHI,bevel=.005)
                b.box([x,y+.169,-.098],[.235,.124,.016],"ebe7d1",PAPER)
                b.label([x,y+.173,-.086],.196,.064,names[j],("477152","8a3931")[j%2],ts="serif")
        for x in (-1.991,0,1.991):
            b.box([x,1.592,-.51],[.044,2.971,.039],"5c615d",METAL)
    for i in range(5):
        u=x+(i-2)*.615
        litbar(b,u,2.283,3.561,.2,.402,h=.084)
        for z in (3.425,3.696):
            b.rod([u,2.35,z],[u,2.69,z],.007,"70614c",METAL,m=10)


def maki(*,venue=location,front=arcade):
    b=venue("maki","牧果実店",[-1.768,6.217,-.415,-.151,0],fov=57)
    w,d,h=7.226,6.972,3.372
    interior(b,w,d,h,wall="e7e2d4",wood=DARK,modern=True,front=False,lights="white",floor="tile",
             planks="b1a798",ceiling="eee7dc")
    front(b,d*.5,w,5.984,"牧 果 実 店",True)
    names=["シャイン","メロン","みかん","ぶどう","りんご","もも","レモン","梨"]
    for s in TWO:
        with detail_scope(b,"stall"+str(s)):
            produce_stand(b,s,names)
        with b.at([s*3.459,0,3.496]):
            b.box([0,1.474,0],[.173,2.942,.178],"dbd2bc",METAL,bevel=.008)
            for j in range(18):
                b.box([0,.081+j*.148,.104],[.151,.071,.035],"c3b6ac",METAL)
            b.rod([0,2.643,.016],[0,2.46,.472],.024,"786950",METAL,m=16,cap=True)
            b.barrier(0,.071,.406,.761)
    table(b,[0,0,.739],2.779,.857,.816,"ae7741")
    for side in TWO:
        b.box([0,.712,.739+.415*side],[2.691,.093,.022],"884e2d",WOOD,bevel=.006)
        for i in range(4):
            x=(i-1.5)*.634
            with b.at([x,.707,.739+side*.433],0 if side>0 else pi):
                b.box(O,[.526,.089,.021],"e1c9a2",WASHI,bevel=.004)
                b.label([0,0,.014],.419,.059,("旬の果物","いちご","シャインマスカット","フルーツカップ")[i],
                        "77332a",ts="brush")
    for j in range(2):
        z=.523+.461*j
        tray(b,[0,.816,z],2.536,.32,"b2b6ad",METAL)
        for i in range(10):
            fruit_taster(b,[(i-4.5)*.243,.83,z+.017*cos(i*2+j)],i,j)
    # Storage, packing shelves and the staffed side of the counter.
    b.barrier(0,-2.961,w,1.326)
    for s in TWO:
        b.box([2.111*s,.353,-2.891],[2.435,.706,.987],"947343",WOOD,bevel=.009)
        for i in range(3):
            x=s*(1.317+i*.802)
            for j in range(3+(i==1)):
                taped_carton(b,[x,.71+j*.193,-2.928],.758,.701,.193,
                             ("e0c594","b38d54","c6aa63","dccc9b")[j],names[(i+s)%8],i)
            handbill(b,[x,2.128,-3.354],.721,.909,names[(i+2*s)%8],"8aac56" if i%2 else "b75936")
    cash_counter(b,[0,0,-2.883],1.74,.829,.937)
    b.box([0,1.95,-3.329],[1.735,1.155,.055],"674b38",WOOD,bevel=.011)
    b.box([0,1.951,-3.296],[1.689,1.106,.023],"426055",SLATE)
    b.label([0,2.349,-3.28],1.107,.177,"旬のくだもの","f5e6c5",ts="brush")
    for i in range(3):
        for s in TWO:
            b.label([s*.392,2.074-.196*i,-3.279],.537,.123,names[i+3*int(s>0)],"ebd9b6",ts="brush")
    points(b,grapes=[-.151,1.609,-.043,-.895,0],counter=[.173,3.689,.047,-.265,0],
           fruit=[-1.601,4.218,.368,-.727,0],market=[-8.512,5.848,-1.265,-.011,0])
    return b


def hanton(b,p,variant="hanton",cutlery=True):
    """Oval metal plate, loose egg, breaded seafood and two sauces following the same surface."""
    with b.at(p):
        b.lathe(O,[(.004,0),(.0,.084),(.001,.096),(.004,.107),(.016,.126),(.022,.142),
                   (.024,.149),(.027,.151),(.028,.148),(.026,.137),(.024,.128),(.023,.126),
                   (.018,.124),(.009,.111),(.007,.092),(.007,0)],
                "bdbcb5",METAL,56,scale=(1.307,.911))
        a=np.linspace(0,tau,65)
        b.tube(np.stack([.196*np.sin(a),a*0+.026,.137*np.cos(a)],1),.0019,"d6d6cf",METAL,8)
        b.ellipsoid([0,.029,0],[.123,.029,.086],"d18a33",FOOD,34,14,irreg=.057)
        def edge(t):
            return 1+.036*np.sin(11*t+1.04)+.023*np.cos(17*t+.31)+.011*np.sin(33*t)
        def egg(x,z):
            phase=np.arctan2(x/.142,z/.097)
            normr=np.sqrt((x/.142)**2+(z/.097)**2)/edge(phase)
            height=np.sqrt(np.maximum(0,1-np.minimum(normr,1)**2.58))
            fold=np.sin(9*phase+4*normr)+.48*np.cos(17*phase-9*normr)+.27*np.sin(31*phase)
            return .012+.057*height+(.0051*fold*normr+.002*np.sin(104*x+52*z))*height**.51
        a,t=np.meshgrid(np.linspace(.0,tau,97),np.linspace(.0001,1,28))
        x=.142*np.sin(a)*t*edge(a)
        z=.097*np.cos(a)*t*edge(a)
        omelette=np.stack([x,egg(x,z),z],2)
        gold=.963+.042*np.sin(9*a+4*t)*t+.046*np.cos(t*24+3*a)*t
        b.grid(omelette,"f6c346",FOOD,shade=gold,smoothx=True)
        b.grid([omelette[-1],omelette[-1]*[.964,.629,.964]],"d99329",FOOD,smoothx=True)
        b.tube(omelette[-2],.00179,"fad664",FOOD,7)
        # The existing room uses three portions. Each cluster has its own silhouette.
        rng=detail_rng(b,"breaded")
        seafood=[]
        portions=[]
        for i in range(0 if variant=="rice" else 3):
            shrimp=i==1 or variant=="shrimp"
            center=(i-1)*.064
            z0=cos(i*2.729)*.008
            angle=(i-1)*-.213+.126
            rx0,rz0=(.023,.063) if shrimp else (.031,.046)
            ry=.019 if shrimp else .02
            cy=float(egg(center,z0))+.009
            seafood.append((center,z0,angle,rx0,ry,rz0,cy))
            with b.at([center,cy,z0],angle):
                b.ellipsoid(O,[rx0,ry,rz0],"bb6024",FOOD,28,13,irreg=.078)
                for j in range(41):
                    a0=U(-pi,pi)
                    t0=U(-.94,.94)
                    w0=U(.0026,.0064)
                    tone=C("db9138")*U(.734,1.132)
                    ring=sqrt(1-t0*t0)
                    b.ellipsoid([rx0*ring*cos(a0),ry*ring*abs(sin(a0)),rz0*t0],
                                [.006,.004,w0],tone,PASTE,7,4,irreg=.224)
                portions.append(U(.88,1.092))
                for j in range(52):
                    a0=rng.random()*pi;t0=rng.uniform(-.96,.95)
                    ring=sqrt(1-t0*t0)
                    b.ellipsoid([(rx0+.0014)*ring*cos(a0),(ry+.0006)*ring*sin(a0),rz0*t0],
                                [.0028,.0026,.0048],rng.choice(["b16321","edac40","a4501b"]),
                                PASTE,7,4,a=a0*2.78)
                if shrimp:
                    b.tube([[0,0,-.047],[-.003,.006,-.061],[-.005,.019,-.074]],
                           [.01,.008,.005],"c45726",FOOD,12,5)
                    for s in TWO:
                        with b.at([-.004,.019,-.072],s*.329):
                            b.ellipsoid([0,.006,-.011],[.0068,.0034,.0187],"cc6429",GLAZE,12,6,a=rx(.542))
        def upper(x,z):
            # A slightly extended envelope bridges the gaps between individual bread crumbs.
            y=egg(x,z)
            for cx,cz,a0,u,v,w,cy in seafood:
                X=(x-cx)*cos(a0)-(z-cz)*sin(a0)
                Z=(x-cx)*sin(a0)+(z-cz)*cos(a0)
                q=(X/(u+.003))**2+(Z/(w+.003))**2
                over=cy+(v+.0025)*np.sqrt(np.maximum(0,1-q))-.063*np.maximum(0,q-1)
                y=np.maximum(over,y)
            return y
        sauces=[(-.055,"ad301f",.014,-.061,.062),(.035,"bc331e",.018,-.036,.081)]
        if seafood:
            sauces+= [(-.022,"ffedc9",.020,-.076,.057),(.072,"ffefcd",.017,-.064,.049)]
        for i,(x0,colour,width,base,end) in enumerate(sauces):
            width*=portions[i%3] if portions else 1
            u,v=np.meshgrid(np.linspace(-1,1,14),np.linspace(0,1,52))
            phase=3*i+v*10
            w=width*(1+.191*np.sin(phase)+.122*np.sin(32*v+i))*np.maximum(0,np.sin(v*pi))**.283
            x=x0+.0173*np.sin(4.13*v+i)-.012*v+.0034*np.sin(phase)+u*w
            z=base+(end-base)*v+.002*np.sin(u*3.9+i)
            y=upper(x,z)+np.sqrt(np.maximum(0,1-u*u))*w*.365-.0014
            # Terminate in the food, never in mid-air.
            ribbon=np.stack([x,y,z],2)
            b.grid(ribbon,colour,GLAZE,smoothx=False)
            for s in (0,-1):
                b.grid([ribbon[:,s],ribbon[:,s]-[0,.004,0]],colour,GLAZE)
            if i>=2:
                for j in range(23):
                    ix=rng.randint(5,46);jx=rng.randint(2,11)
                    pt=ribbon[ix,jx]
                    b.ellipsoid(pt,[.0021,.0011,.00173],rng.choice(["f9edca","f7e3ac","ffeccd"]),PASTE,7,4)
                for j in range(14):
                    ix=rng.randint(9,39);jx=rng.randint(4,10)
                    b.ellipsoid(ribbon[ix,jx]+[0,.00068,0],[.001,.0006,.0018],"546335",FOOD,6,4,a=j*.743)
        if cutlery:
            spoon(b,[.07,.0,.169],a=.149)


def food_display(b,p):
    """The front and both return panes are clear. Each menu sample is a separate plate."""
    with b.at(p),detail_scope(b,"food-window"):
        w,d=1.584,.492
        rectall(b,0,0,w,d,0,.486,"574438",WOOD,.013,.274)
        b.barrier(0,.039,w+.219,d+.328)
        b.box([0,.046,0],[w+.021,.083,d+.035],"735442",WOOD,bevel=.007)
        b.box([0,.167,.246],[w-.157,.104,.031],"45322b",WOOD,bevel=.006)
        for i in range(31):
            b.box([.044*(i-15),.167,.264],[.011,.083,.007],"827269",METAL,bevel=.003)
        for x in (-w/2+.015,w/2-.015):
            for z in (-.229,.229):
                b.box([x,.947,z],[.031,.963,.034],"a29179",METAL,bevel=.006)
            b.box([x,.937,0],[.006,.903,.438],"c5d8d7",GLASS)
        b.box([0,.923,-.236],[w-.047,.962,.018],"372d2b",WOOD)
        b.box([0,.959,.23],[w-.047,.912,.006],"cde4ea",GLASS)
        b.box([0,1.402,0],[w+.047,.087,d+.041],"79604b",WOOD,bevel=.01)
        b.box([0,1.402,.27],[w-.023,.052,.008],"d6b67d",BRASS,bevel=.003)
        for j in range(2):
            y=.491+j*.428
            b.box([0,y-.014,0],[w,.033,d],"633426",WOOD,bevel=.006)
            b.box([0,y+.009,0],[w-.034,.013,d-.044],"b07454",VARNISH,bevel=.005)
            b.box([0,y+.392,.166],[w-.078,.024,.063],"fff0a7",MILK,bevel=.007)
            for i in range(3):
                with b.at([(i-1)*.497,y+.016,-.019]):
                    b.rod(O,[0,.065,0],.066,"9d7045",WOOD,m=28,cap=True)
                    with b.at([0,.066,0],rx(.304)):
                        b.box([0,-.007,0],[.196,.014,.148],"bb9364",WOOD,bevel=.006)
                        if j==0:
                            hanton(b,O,("rice","hanton","shrimp")[i],False)
                        else:
                            plate(b,O,.159,.035,"e9e3d6")
                            if i==1:
                                b.ellipsoid([-.024,.038,.003],[.101,.033,.064],"82401f",PASTE,32,12,irreg=.109)
                                b.ellipsoid([-.035,.06,.007],[.077,.017,.057],"823118",GLAZE,32,12,irreg=.131)
                                b.ellipsoid([-.047,.073,.01],[.065,.007,.047],WHITE,PASTE,28,8,irreg=.12)
                                b.ellipsoid([-.052,.079,.005],[.028,.014,.027],"ec932a",GLAZE,32,9)
                            elif i==0:
                                for k in range(3):
                                    with b.at([-.038+.048*k,.03,-.027+.024*k],.364):
                                        b.ellipsoid(O,[.024,.021,.089],"cc7824",PASTE,24,12,irreg=.099)
                                        b.tube([[0,0,-.068],[.001,.016,-.091],[0,.034,-.103]],
                                               [.011,.007,.003],"bf4921",FOOD,12,4)
                            else:
                                for k in range(9):
                                    with b.at([-.083+.02*k,.037,.022],-.317):
                                        ribbon(b,O,.021,.128,"bc6041",tilt=-.035,sear=True)
                            for k in range(10):
                                b.ellipsoid([.066+.033*cos(k*1.6),.026+.008*sin(k),-.062+.033*sin(k*1.6)],
                                            [.018,.014,.023],choose(["638044","9baa45","e09c38"]),FOOD,10,5)
                    with b.at([0,.027,.202],rx(-.306)):
                        b.box(O,[.343,.061,.012],"76522b",WOOD,bevel=.004)
                        b.box([0,0,.007],[.328,.054,.003],"efe2bf",PAPER)
                        word=(("オムライス","ハントンライス","エビハントン"),("海老フライ","ハンバーグ","ポークソテー"))[j][i]
                        b.label([0,0,.01],.273,.039,word,"633323",ts="brush")
        b.light([0,1.252,.14],1.215,"ffdfac",.777)


def grill_hatch(b,p):
    """Recessed stainless pass with open sides, lamps, serving trays and sliding glass."""
    with b.at(p),detail_scope(b,"grill-counter"):
        wood="6a432a"
        rectall(b,0,.242,1.817,.441,0,.941,"8d5732",WOOD,.008,.279)
        over(b,[0,.985,.249],1.86,.528,wood,WOOD,.062,.011)
        b.box([0,1.573,.052],[1.773,1.173,.083],"716759",METAL,bevel=.005)
        for j in range(2):
            b.box([0,1.337+.416*j,.134],[1.73,.029,.182],"b7ab95",METAL,bevel=.004)
        for i in range(6):
            for j in range(2):
                x=(i-2.5)*.266
                with b.at([x,1.3515+.416*j,.145]):
                    if (i+j)%3==0:
                        for k in range(i%4+3):plate(b,[0,.019*k,0],.09,.025,WHITE)
                    else:
                        jar(b,O,U(.136,.254),choose(["b69852","88442e","d59a3a","6d3a2c"]),
                            ("塩","胡椒","ソース","粉","酢","油")[i],.045)
        for s in TWO:
            b.box([s*.88,1.5,.284],[.053,1.165,.426],wood,WOOD,bevel=.006)
            b.box([s*.741,1.591,.427],[.051,.813,.039],"ae9b80",METAL,bevel=.006)
            b.box([s*.582,1.588,.419],[.295,.847,.008],"bbd3d3",GLASS)
            b.box([s*.437,1.588,.421],[.018,.847,.013],"938271",METAL)
        b.box([0,2.074,.265],[1.869,.167,.522],wood,WOOD,bevel=.008)
        b.box([0,1.977,.321],[1.631,.036,.128],"ffeeaf",MILK,bevel=.004)
        b.box([0,1.024,.426],[1.744,.078,.037],"583527",WOOD,bevel=.004)
        for i,t in enumerate(["本日の定食","ハンバーグ","エビフライ","ハントン"]):
            with b.at([(i-1.5)*.431,2.271,.069],rz(.031*cos(i))):
                b.box(O,[.377,.24,.021],"e7d6b4",WASHI,bevel=.004)
                b.label([0,.014,.014],.327,.09,t,DARK,ts="brush")
                b.box([0,-.078,.013],[.277,.008,.004],CINNABAR,PAPER)
        for j in range(4):
            plate(b,[-.531,.985+.027*j,.257],.133,.031,IVORY)
        for i in range(2):
            tray(b,[-.076+i*.503,.985,.246],.451,.289,"553426")
            for k in (-1,1):
                cup(b,[-.076+i*.503+.104*k,1.001,.271],"b69368","582c22",.043,.077)
        b.barrier(0,.245,2.023,.756)


def scalloped_curtain(b,x,z):
    """Long draped folds with sewn hems, rings, valance and a scalloped bottom edge."""
    with b.at([x,0,z]):
        b.box([0,1.472,-.074],[2.074,2.057,.087],"c2d6d9",SHOJI)
        b.box([0,2.499,.048],[2.307,.123,.114],"906445",WOOD,bevel=.01)
        b.rod([-1.105,2.383,.068],[1.105,2.383,.068],.014,"987b4d",BRASS,m=24,cap=True)
        for s in TWO:
            for j in range(7):
                b.ring([s*(j+.58)*.156,2.359,.068],.041,.0042,"a38754",BRASS,24,6,rz(pi/2))
            with b.at(O):
                u,v=np.meshgrid(np.linspace(0,1,103),np.linspace(0,1,23))
                a=u*tau*7+.28*v+.29*np.sin(pi*v)
                edge=(.02+.009*np.sin(a*.5)+.011*np.cos(a))*v
                p=np.stack([s*(.006+.028*v+u*(1.068+.012*v)),2.322-v*1.876+edge,
                            .069+.058*np.sin(a)+.022*np.sin(pi*v)],2)
                if s<0:p=p[:,::-1]
                b.grid(p,"f7f2eb",SILK,shade=.924+.068*np.cos(a if s>0 else a[:,::-1]))
                for i in (-1,-2,1):
                    b.tube(p[i]+[0,0,.0019],.0041,"decdb7",SILK,6)
                for i in (0,-1):
                    b.tube(p[:,i]+[0,0,.0019],.0041,"dccfbb",SILK,6)
                for j in range(25):
                    q=p[-1,j*4+3]
                    b.ring(q+[0,-.016,0],.021,.0036,"decdb3",SILK,16,5,rx(pi/2))
        b.barrier(0,.057,2.378,.412)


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
            for x in [-4.446,-1.724,.783,3.161]:
                b.box([x,2.063,.068],[.148,.146,.083],"443335",METAL,bevel=.022)
                b.tube([[x,2.066,.023],[x,2.126,.202],[x,1.983,.296]],.014,"6c594b",METAL,8,5)
                b.lathe([x,1.913,.296],[(.004,.114),(.031,.099),(.055,.066),(.067,.026),(.071,.036),
                        (.058,.075),(.029,.113),(.006,.125),(0,.122),(.004,.114)],"917051",BRASS,32)
                b.ring([x,1.918,.296],.121,.0047,"d9b16e",BRASS,32,8)
                b.ellipsoid([x,1.917,.296],[.092,.036,.092],"ffe9b8",MILK,32,10)
                b.light([x,1.81,.307],1.387,"ffcf91",.631)
            if s<0:
                b.box([.132,1.594,.108],[3.489,.917,.158],PINE,WOOD)
                b.box([.132,1.594,.193],[3.299,.758,.02],"d6c9ae",60)
                for i in range(4):handbill(b,[.141+(i-1.5)*.713,1.474,.218],.422,.534,
                    ["金沢","洋食","オーツカ","片町"][i],["848c54","7faead","bc6d56","7f845a"][i])
            else:
                for i in range(3):
                    handbill(b,[i*2.328-3.471,1.443,.045],.496,.727,["洋食","ランチ","金沢"][i],"c68e43")
        eatrow(b,s*2.005,-.667,4,2.051,1.512,.866,c="74432b",cloth="f1efe8",seat="5e3734",frame="41251d",angle=0 if s<0 else pi,seat_inset=.053)
        for j in [1,2]:
            z=-.667+(j-1.5)*2.051
            with b.at([s*2.005,0,z],0 if s<0 else pi):
                hanton(b,[.283,.754,.033])
                glass(b,[.582,.754,-.149],"bdb29c",.098,.118,False,True)
                plate(b,[-.303,.76,.147],.108,.026)
                for i in range(6):
                    b.ellipsoid([U(-.33,-.23),.802,U(.112,.192)],[.028,.016,.027],choose(["95ae55","cd6a37","e0cd9c"]),FOOD,13,6)
    # Lace curtains and return wall. Both halves have their own hems and hardware.
    for s in TWO:
        scalloped_curtain(b,s*1.353,-5.49)
    b.box([0,2.361,-5.262],[1.146,.355,.33],"d8d5c7",METAL,bevel=.031)
    for i in range(5):b.box([0,2.227+i*.019,-5.092],[1.012,.012,.016],"6f695e",METAL)
    b.box([0,2.454,-5.088],[.367,.03,.011],"a69887",METAL)
    b.tube([[-.488,2.324,-5.292],[-.584,2.563,-5.38],[-.591,2.674,-5.442],
            [-.911,2.67,-5.527]],.021,"dfceaf",PLAIN,12,4)
    with b.at([-2.196,0,4.667],-.024):
        cash_counter(b,O,1.964,.684,.972)
        b.barrier(0,-.087,2.191,1.055)
        b.box([0,.491,.356],[1.059,.413,.03],"4a3023",WOOD,bevel=.006)
        b.label([0,.509,.374],.82,.167,"グリル オーツカ","f4d893",ts="brush")
        small_vase(b,[-.723,.972,.063],.064,"93635c",.29)
    with b.at([-w/2+.045,0,3.19],pi/2):
        grill_hatch(b,O)
    sprig(b,[2.863,0,4.643],1.269)
    b.barrier(2.782,4.574,1.763,1.811)
    shopfront(b,w,d,h,"グリル　オーツカ","605447",None,1.356,shift=-.143,glass=2,
              lantern=False,modern=True,sign=False)
    with b.at([0,0,d/2]):
        # Warm stucco, a slim continuous light box, and a projecting green street sign.
        b.box([0,2.782,.413],[w+.139,.776,1.134],"87544b",60)
        b.box([0,2.679,1.021],[5.992,.45,.127],"7f6c5a",METAL,bevel=.014)
        b.box([0,2.678,1.089],[5.908,.393,.028],"f4e8d0",GLOW,bevel=.006)
        b.label([1.78,2.669,1.11],1.408,.261,"オーツカ","3a302a",ts="sans")
        b.label([-1.317,2.68,1.11],2.388,.268,"G R I L L   Otsuka","386347",ts="serif")
        for x in (-2.814,-1.496,0,1.496,2.814):
            b.box([x,2.412,.507],[.024,.034,.969],"6b5242",METAL)
        for s in TWO:
            b.box([s*3.222,1.173,.144],[.251,2.346,.186],"80534b",60)
            b.box([s*3.222,.487,.23],[.249,.966,.068],"79584e",GRANITE)
        with b.at([-3.043,2.017,.642],pi/2):
            b.box(O,[.594,.765,.135],"493d36",METAL,bevel=.018)
            for s in TWO:
                with b.at([0,0,s*.078],0 if s>0 else pi):
                    b.box(O,[.542,.731,.031],"3d8651",GLAZE,bevel=.005)
                    b.label([0,.0,.018],.156,.655,"オーツカ",WHITE,vertical=True)
            b.rod([0,.377,0],[0,.424,0],.034,"534539",METAL,m=24,cap=True)
        for j,side in enumerate(TWO):
            for i in range(3):
                x=-2.017-.541*i-.217*j
                sprig(b,[x,-.041,.332+.481*j],U(.497,.981))
        b.barrier(-2.774,.628,2.479,1.781)
        shop_props(b,[-.143,-.042,.681],"modern","本日の洋食",board_x=.997)
        food_display(b,[1.992,-.043,.463])
    lane(b,w,d,h,24.154,4.63,"faded",True,planters=(-4.442,4.65))
    for x in (-4.442,4.65):b.barrier(x,d/2+.617,1.812,1.697)
    storefront_clearance(b,w,d,24.154,1.356,-.143,1.21,.998)
    for x in (-8.688,3.552):b.barrier(x,d/2+.661,.767,.764)
    with detail_scope(b,"diner"):
        for s in TWO:
            # The dining-chair backs lean out slightly beyond the seats.
            with b.at([s*2.005,0,-.667],0 if s<0 else pi):
                for j in range(4):
                    z=(j-1.5)*2.051
                    b.barrier(-.461,z,2.613,1.046)
                    for q in TWO:
                        b.barrier(-.772,z+q*.724,2.069,.617)
                    if j in (0,3):
                        with b.at([.041,.755,z],.024*j):
                            table_caddy(b,O)
                            glass(b,[.282,0,-.163],"adb4a9",.103,.131,False,False)
            with b.at([s*w/2,0,0],-s*pi/2):
                b.barrier(0,.124,d,.752)
                if s<0:b.barrier(.132,.153,3.736,.431)
                for j in range(5):
                    z=(-4.778+j*1.65)
                    with b.at([s*z,2.397,.082],rz(.023*cos(j))):
                        b.box(O,[.922,.357,.053],"754735",WOOD,bevel=.008)
                        b.box([0,0,.031],[.892,.324,.013],"e8cd99",WASHI)
                        b.label([0,0,.039],.738,.143,
                                ("金沢の洋食","オムライス","ハントンライス","エビフライ","ポタージュ")[j],
                                "5a3022",ts="brush")
                if s>0:
                    for i in range(5):
                        with b.at([3.264+.417*i,1.591+.015*cos(i),.076],rz(.032*sin(i))):
                            b.box(O,[.397,.406,.042],"745038",WOOD,bevel=.007)
                            b.box([0,0,.024],[.368,.379,.011],"eddabe",WASHI)
                            with b.at([0,.017,.036],rx(pi/2)):
                                medallion(b,O,.123,["7f6742","8e4933","427b69"][i%3],7+i)
                            b.label([0,-.144,.037],.25,.039,"金沢　片町",SOY)
                else:
                    for j in range(2):
                        with b.at([-4.785,1.352+.482*j,.045]):
                            handbill(b,O,.822,.459,("お会計","洋食")[j])


    points(b,rice=[-1.232,1.118,.582,-.678,0],street=[1.027,8.942,.273,.037,-.044],
           left=[.84,-3.576,2.825,-.171,0],portrait=[-.595,1.474,.974,-.201,0])
    return b


def strawberry(b,p,r=.026,a=0,c="c23937",detail=True):
    """Rounded ripe shoulder, achenes let into the surface and a folded calyx."""
    with b.at(p,a):
        def width(t):
            return r*np.sqrt(np.maximum(0,1-t*t))*(.884+.28*t+.063*np.cos(3*t-.7))
        u,t=np.meshgrid(np.linspace(0,tau,33 if detail else 17),np.linspace(-pi/2,pi/2,21 if detail else 11))
        t=np.sin(t)
        w=width(t)*(1+.022*np.sin(5*u+2*t))
        b.grid(np.stack([w*np.sin(u),r*t*1.279,w*np.cos(u)],2),
               c,FRUIT,shade=.908+.074*t+.032*np.cos(4*u+5*t),smoothx=True)
        for j in range(7 if detail else 4):
            t=-.83+(.265 if detail else .477)*j
            count=(6,8,11,12,13,12,10)[j] if detail else [5,7,8,6][j]
            for i in range(count):
                a=i*tau/count+j*2.404
                with b.at(O,a):
                    w=width(t)*(1+.022*sin(5*a+2*t))
                    b.ellipsoid([0,r*t*1.279,w],np.array([.024,.052,.025])*r,
                                "f8c78c",PASTE,6 if detail else 4,3,rx(.195-t*.885))
        for j in range(7):
            with b.at([0,1.241*r,0],j*tau/7.):
                u,v=np.meshgrid(np.linspace(-1,1,4),np.linspace(0,1,6))
                y=r*(v*(.151*cos(j*4)-.278)+.13*np.sin(pi*v)+.019*u*u)
                b.grid(np.stack([r*u*.221*(1-v**1.6),y,.76*r*v],2),"59823f",PASTE)
        b.rod([0,r*1.21,0],[r*.117,r*1.494,r*.07],r*.067,"628443",FOOD,m=10,cap=True)


def ice_topping(b,kind):
    if kind==0:
        # Karakurenai: separate wafer leaves, berries and compote on custard.
        for i in range(4):
            with b.at([0,.285,0],i*pi*.5+.16):
                u,v=np.meshgrid(np.linspace(-1,1,13),np.linspace(0,1,11))
                y=.009*v+.017*v**3+.002*(1+v)*np.sin(5*u+9*v)+.004*v*u
                panel=np.stack([u*(.029+v*.016),y,v*.073],2)
                for j in range(3):
                    b.grid(panel+[0,.00248*j,0],("bc7330","ffe9bc","d89b50")[j],
                           FOOD,shade=.91+.117*np.sin(u*53-24*v))
                for j in range(19):
                    pt=panel[R.randrange(5,11),R.randrange(1,12)]
                    b.ellipsoid(pt+[0,.0051,0],[.0016,.0014,.0014],"fcf5e3",PASTE,5,3)
                for edge in [panel[-1],panel[:,0],panel[:,-1]]:
                    b.tube(edge+[0,.003,0],.00283,"f6cf82",PASTE,m=6)
        strawberry(b,[.009,.331,-.009],.032,rz(-.156)@rx(.142))
        for i in range(5):
            with b.at(O,i*tau/5+.335):
                b.ellipsoid([0,.305,.043],[.02,.014,.017],
                            ("c64239","ae232d","e1624b")[i%3],FRUIT,m=22,n=12,irreg=.146)

    elif kind==2:
        # Melon crescent, with a lighter flesh and thin green skin.
        with b.at([0,.373,0],.69):
            t,v=np.meshgrid(np.linspace(-.839,.839,31),np.linspace(0,1,7))
            for s in TWO:
                r=.063+.036*v
                b.grid(np.stack([r*np.sin(t),-r*np.cos(t),.018*s+v*0],2),"c6df87",FRUIT)
            u,v=np.meshgrid(np.linspace(-.839,.839,31),np.linspace(-.018,.018,4))
            for r,c in ((.063,"c6df87"),(.099,"78944a")):
                b.grid(np.stack([r*np.sin(u),-r*np.cos(u),v],2),c,FRUIT)
            for s in TWO:
                b.grid([[[r*sin(.839*s),-r*cos(.839*s),t] for t in (-.018,.018)]
                        for r in (.063,.099)],"c4d584",FRUIT)
        cream_ridge(b,[0,.279,.011],.051,.047,"eae9ac",2.1,18)
    elif kind==3:
        cream_ridge(b,[0,.279,0],.04,.048,"fff2cf",2.4,16)
        herb(b,[0,.312,.019],.033)


def kakigori(b,p,kind=0):
    """Frost under glass, granular ice, uneven fruit foam and separate glossy drips."""
    with b.at(p):
        plate(b,O,.176,.029,"edece5",m=56)
        b.lathe([0,.01,0],[(0,0),(0,.057),(.006,.065),(.012,.065),(.021,.084),(.029,.096),
                (.051,.112),(.078,.119),(.099,.122),(.103,.123),(.105,.122),(.104,.119),
                (.08,.116),(.053,.109),(.032,.092),(.018,.071),(.011,.047),(.012,0)],
                "bfdce8",GLASS,m=56)
        hoop(b,.122,.114,.00172,"f4f6ef",GLAZE,56)
        for j in range(24):
            with b.at(O,j*tau/24):
                b.tube([[0,.024,.07],[0,.041,.096],[0,.063,.112],[0,.093,.121],[0,.108,.122]],
                       [.0007,.0022,.0016,.0007,.0006],"cde7ea",GLASS,5,3)
        b.ellipsoid([0,.157,0],[.121,.13,.121],"f7f5e9" if kind!=2 else "afc77b",PASTE,
                    42,27,irreg=.065)
        palette=(["faf6ed","ece9de","fffdfa"] if kind!=2 else ["b5cf79","9cb95a","d9dc90"])
        rng=detail_rng(b,"frost")
        for j in range(765):
            a=U(0,tau)
            t=U(-.705,.192 if kind==1 else .783)
            r=sqrt(1-t*t)*.121
            sz=rng.uniform(.0048,.0101)
            if kind==1:r-=.003*max(0,t+.13)
            b.ellipsoid([sin(a)*r,.157+t*.129,cos(a)*r],[sz*1.21,sz*.661,sz*.934],
                        C(choose(palette))*U(.884,1.074),PASTE,7,3,a=rot(a)@rx(t*.93),irreg=.226)
        # The angular undulations are continuous at the seam. The cover breaks up differently
        # on the custard, strawberry mousse, matcha and milk portions.
        a,t=np.meshgrid(np.linspace(0,tau,97),np.linspace(0,1,34))
        drips=.5+.27*np.cos(4*a)+.165*np.sin(9*a+1.2)+.097*np.cos(14*a+.57)
        span=(.744,1.027,1.231,.937)[kind]
        angle=t*span+t**5*(.783*drips+.062*np.cos(23*a))
        irregular=np.sin(13*a+angle*11)*np.cos(8*a-17*angle)
        r=np.sin(angle)*(.132+.0033*irregular+.0011*np.cos(6*a+3*angle))
        y=.157+.136*np.cos(angle)+.002*np.sin(7*angle+6*a)*t
        foam=np.stack([r*np.sin(a),y,r*np.cos(a)],2)
        cream=("f7dca4","eb887a","acc162","fbf3df")[kind]
        b.grid(foam,cream,PASTE,shade=.961+.043*irregular*t,smoothx=True)
        rim=foam[-1]
        b.tube(rim,.0037,cream,GLAZE,8)
        b.grid([rim,rim*[.943,1,.943]-[0,.004,0]],cream,PASTE)
        for i in range(11):
            angle=i*tau/11+.22
            length=U(.014,.024)
            if kind==1:continue
            v=np.linspace(.242,1.322+length*26,30)
            a=angle+.034*np.sin(v*7+angle*3)+.022*np.cos(14*v+angle*6)
            r=(.131+.0017*np.cos(v*15+angle*11))*np.sin(v)
            y=.157+.138*np.cos(v)
            pts=np.stack([r*np.sin(a),y,r*np.cos(a)],1)
            syrup=(("ae5c25" if i%3==0 else "fff1d0"),"f7b8a9","73953b","e2bd83")[kind]
            width=.0025+.0039*np.sin(pi*v/v[-1])**2+.0025*np.sin(16*v+angle)**2
            b.tube(pts,width,syrup,GLAZE,m=12)
            b.ellipsoid(pts[-1],[.0049,.007,.0056],syrup,GLAZE,m=12,n=8)
        with detail_scope(b,"garnish"):
            ice_topping(b,kind)
            # A small spoon rests on a folded napkin alongside the plate.
            with b.at([.183,0,.047],-.195):
                b.box([.009,.003,0],[.078,.005,.211],"e5dccd",WASHI,bevel=.002)
                b.box([.017,.006,0],[.064,.002,.197],"f4ebdb",WASHI)
                spoon(b,[.013,.007,0],"c4c5bd",pi*.5)

def floor_cushion(b,p,j):
    with b.at(p,j*.769):
        r=.237+.006*sin(j*3)
        c=("e6d3a6","dbcca4","e2c797","e4cba2")[j%4]
        b.lathe(O,[(0,0),(.002,r*.8),(.007,r*.948),(.021,r),(.035,r*.992),(.043,r*.946),
                (.049,r*.763),(.052,r*.46),(.047,r*.27),(.042,r*.083),(.037,0)],c,TATAMI,48)
        hoop(b,r,.023,.0034,"685545",SILK,48)
        for i in range(5):
            hoop(b,r*(.35+.13*i),(.051,.053,.053,.051,.049)[i],.00113,
                 col(c,"ab854d",.317),SILK,48)
        b.ellipsoid([0,.038,0],[.014,.004,.014],"b79c72",SILK,24,8)
        b.barrier(0,0,.501,.501)


def low_table(b,p,w,d,finish="dadfdc"):
    """Folding trestles visible through the gap between the rush cushions."""
    with b.at(p):
        rectseat(b,0,0,w,d,.409,.034,finish,PLAIN,.008)
        b.box([0,.357,0],[w-.121,.037,d-.095],"c1bcb4",WOOD,bevel=.006)
        for s in TWO:
            x=(w*.5-.116)*s
            for u in TWO:
                b.beam([x+.017*u,.017,u*d*.426],[x+.017*u,.369,-u*d*.43],.033,.041,
                       finish,GLAZE,up=X,bevel=.006)
                b.box([x+.017*u,.015,u*d*.426],[.047,.028,.08],"b3b4ae",PLAIN,bevel=.006)
            b.rod([x-.041,.197,0],[x+.041,.197,0],.015,"a29077",BRASS,m=24,cap=True)
            b.box([0,.073,s*d*.288],[w-.19,.036,.038],finish,GLAZE,bevel=.006)


def rush_salon(b,w,d,h):
    """Bengara plaster, slatted transoms, folded screens and the bars on both sides."""
    with detail_scope(b,"rush"):
        tatami(b,0,-1.168,w-.097,7.936,.009,"d7bd8d","3c3641")
        b.box([0,.012,2.806],[w,.027,.081],"684434",WOOD,bevel=.006)
        for s in TWO:
            b.barrier(s*(w/2-.107),0,.434,d)
            with b.at([s*(w/2-.13),0,-.907],-s*pi/2):
                b.box([0,1.389,-.051],[8.136,2.674,.083],"aa4032",60,bevel=.008)
                for j in range(5):
                    x=(j-2)*1.592
                    b.box([x-.796,1.369,.026],[.074,2.722,.103],"4f2e25",WOOD,bevel=.005)
                    if (j in (1,3) and s==1) or (j==3 and s<0):
                        screen(b,[x,1.575,.061],1.49,1.234,"4c2c22","f9e9c8",.16,.264)
                        b.box([x,.962,.088],[1.565,.058,.155],"513528",WOOD,bevel=.006)
                    else:
                        b.box([x,2.317,.034],[1.502,.249,.069],"6e4031",WOOD,bevel=.005)
                        for i in range(19):
                            b.box([x+(i-9)*.077,2.317,.073],[.021,.232,.041],"513026",WOOD)
                for y in (.13,2.145,2.487):
                    b.box([0,y,.037],[8.195,.074,.119],"532f23",WOOD,bevel=.006)
                b.box([0,2.637,.023],[8.234,.128,.19],"493028",WOOD,bevel=.009)
            with b.at([s*2.57,0,3.947],-s*pi/2):
                for j in TWO:
                    screen(b,[j*.499,1.371,-.649],.966,2.15,"613a27","f1e1bd",.183,.267)
        with b.at([0,0,-4.996]):
            b.barrier(0,.116,w,.626)
            b.box([0,1.411,-.027],[w,2.814,.183],"a2372d",60,bevel=.008)
            for x in (-2.981,-1.492,.552,2.974):
                b.box([x,1.42,.133],[.098,2.803,.186],"512e28",WOOD,bevel=.005)
            b.box([0,2.188,.161],[w,.095,.135],"513028",WOOD,bevel=.006)
            for i in range(4):
                x=(i-1.5)*1.49
                screen(b,[x,2.472,.163],1.488,.411,"533429","e4d9b9",.085,.19)
            for x,sw in ((-2.304,1.344),(-1.159,.729),(.166,.681)):
                screen(b,[x,1.116,.239],sw,2.071,"51302a","f2dfc2",.29,.225)
                for j in TWO:
                    b.rod([x+j*(sw*.5-.088),.947,.267],[x+j*(sw*.5-.088),1.04,.267],
                          .012,"a88050",BRASS,m=12,cap=True)
            b.box([1.797,.188,.449],[2.493,.324,.753],"592e26",WOOD,bevel=.008)
            b.box([1.797,.358,.453],[2.584,.044,.801],"cfa770",WOOD,bevel=.009)
            b.barrier(1.797,.443,2.791,1.048)
            for x in (-.688,-.044):
                b.box([x,.309,.547],[.145,.566,.148],"82604a",WOOD,bevel=.007)
            b.box([-.366,.601,.563],[.898,.033,.484],"eed4aa",WOOD,bevel=.007)
            b.barrier(-.367,.57,1.044,.665)
            menu(b,[-.381,.619,.517],.136,.183,"氷菓子",frame="795340")
        # One-piece matte tops. Close the inaccessible slot between the wall and the bench.
        for s,cx,z,l in [(-1,-2.879,.439,3.694),(1,2.874,-.787,6.037)]:
            with b.at([cx,.01,z],-s*pi/2):
                b.box([0,.164,-.124],[l-.04,.322,.529],"5c3629",WOOD,bevel=.009)
                b.box([0,.346,0],[l,.052,.791],"eadfc7",GLAZE,bevel=.009)
                b.box([0,.309,.234],[l,.027,.191],"764d32",WOOD,bevel=.006)
                b.barrier(0,-.089,l+.183,1.141)
                n=6 if s>0 else 4
                for j in range(n):
                    x=(j-.5*(n-1))*l/n
                    floor_cushion(b,[x,0,.651],j+s)
                    if j%2==0:
                        menu(b,[x+.17,.373,-.181],.137,.147,"氷菓子","ebe1c8","7c5b43")
                    if s==1 and j in (0,3) or s<0 and j==1:
                        kakigori(b,[x-.093,.373,.081],(2 if j==0 else 3 if j==3 else 1))
                    elif j%3==2:
                        glass(b,[x-.126,.373,.133],"d9c295",.086,.109,False,True,coaster=True)
        low_table(b,[-2.04,.01,-2.874],1.438,.913)
        for s in TWO:
            for j in TWO:floor_cushion(b,[-2.028+.373*j,.01,-2.874+.691*s],j+s)
        low_table(b,[.831,.01,.587],1.298,.902)
        b.barrier(.831,.587,.439,1.811)
        for s in TWO:
            for j in TWO:floor_cushion(b,[.83+j*.322,.01,.587+s*.677],j*3+s)
        menu(b,[.294,.419,.467],.114,.153,"唐紅",frame="8a6243")


def ice_lintel(b,w,d):
    """Offset white curtain at the open lattice door. The walk path passes under the short leaves."""
    z=d/2
    with b.at([0,0,z]):
        b.box([-.412,2.522,.163],[4.429,.286,.297],"805736",WOOD,bevel=.008)
        b.box([0,3.356,-.089],[w,.907,.259],"4f3226",WOOD)
        for j in range(5):
            screen(b,[(j-2)*1.295,3.386,.054],1.282,.64,"493329","8c9291",.331,.266)
        b.box([0,3.839,.099],[w,.141,.567],"433027",WOOD,bevel=.006)
        with detail_scope(b,"upper-eaves"):
            kawara(b,0,3.982,0,w+.031,.529,.11,near=True)
        for s in TWO:
            for j in range(13):
                x=s*(1.282+j*.157)
                b.box([x,1.37,.129],[.041,1.814,.106],"543826",WOOD,bevel=.003)
            b.box([s*2.204,.419,.15],[2.023,.099,.223],"503526",WOOD,bevel=.005)
            b.box([s*2.214,.172,.098],[2.008,.404,.096],"b6936b",60,bevel=.004)
        b.rod([-2.273,2.365,.353],[2.113,2.365,.353],.024,"be9361",WOOD,m=24,cap=True)
        for j in range(4):
            x=-1.592+j*1.017; drop=.799 if j in (0,3) else .355
            c=C("f8f2e5")*U(.976,1.021)
            u,v=np.meshgrid(np.linspace(0,1,23),np.linspace(0,1,17))
            y=2.367-drop*v+.033*v**3*np.sin(6*u+3*j)
            a=.385+.051*v*v+.018*np.cos(14*u+1.6*j)*v+.014*np.sin(u*7+v*6)
            panel=np.stack([x+(u-.5)*1.011+.019*np.sin(u*6+1)*v*v,y,a],2)
            b.grid(panel,c,FLAG,extra=.102*v.ravel())
            b.tube(panel[-1],.0034,"e1d3bb",SILK,5)
            if j==3:
                b.label([x,1.954,.493],.247,.627,"りつか","3f3532",ts="brush",vertical=True)
                b.label([x+.208,2.053,.487],.092,.334,"氷菓子",DARK,ts="brush",vertical=True)
        b.box([2.181,2.098,.264],[.162,.398,.17],"6e4932",WOOD,bevel=.006)
        b.box([2.181,2.098,.359],[.136,.352,.075],C("f6da9f")*U(.96,1.0),MILK,bevel=.006)
    storefront_clearance(b,w,d,24.104,2.384,0,1.628,1.056)
    b.barrier(-4.104,z+.64,.493,.547)
    b.barrier(-1.692,z+.393,1.236,.615)
    b.barrier(1.663,z+.393,1.436,.615)
    with detail_scope(b,"ice-entrance"):
        with b.at([-1.674,-.043,z+.701]):
            b.lathe(O,[(0,.133),(.021,.141),(.453,.198),(.468,.198),(.472,.179),(.449,.175),
                    (.022,.112),(.023,0)],"d2bc96",PORCELAIN,m=40)
            for i in range(18):
                with b.at(O,i*tau/18):b.rod([0,.008,.138],[0,.454,.195],.0053,"a68b61",WOOD,m=9)
            hoop(b,.198,.455,.009,"4d3f38",URUSHI,40)
            b.barrier(0,0,.572,.631)


def ritsuka():
    b=location("ritsuka","氷菓子りつか",[-.286,3.767,.148,-.133,0],fov=57)
    w,d,h=6.851,10.324,2.93
    interior(b,w,d,h,wall="ae4536",wood="563429",floor="plank",planks="98684b",lights=None,
             ceiling="66472f",front=False)
    with b.at([0,0,-5.012]):
        b.lathe([1.813,.38,.611],[(0,0),(0,.076),(.019,.084),(.141,.118),(.304,.124),(.436,.059),
                (.542,.071),(.552,.068),(.551,.057),(.494,.055)],"514039",PORCELAIN,m=40)
        for i in range(14):
            x,y=U(1.096,2.783),U(1.269,2.402)
            points1=smooth([[1.813,.752,.611],[1.819,.958,.619],[x*.67+.556,y*.863,.619],[x,y,U(.353,.826)]],6)
            b.tube(points1,np.linspace(.012,.0018,len(points1)),"513629",WOOD,m=9)
            for j in range(12,23,3):
                q=points1[j]
                floret(b,q,.043,choose(["f6e3c5","f5c8b2","d55f55"]),5,.34)
    rush_salon(b,w,d,h)
    for x in [-2.001,1.799]:
        for z in [-2.488,.604,3.311]:
            ceiling_lamp(b,[x,2.855,z],.217,.562,"ffeaaf",True)
    kakigori(b,[-1.782,.419,-2.937],0)
    kakigori(b,[-2.379,.419,-2.77],1)
    kakigori(b,[.942,.381,-4.562],2)
    kakigori(b,[2.528,.381,-4.562],3)
    kakigori(b,[1.129,.419,.475],2)
    kakigori(b,[.601,.419,.71],3)
    with detail_scope(b,"ice-register"):
        cash_counter(b,[-2.036,0,3.421],2.146,.763,.942)
        b.barrier(-2.036,3.411,2.456,1.245)
        b.box([-2.056,.466,3.806],[1.466,.383,.069],"68402e",WOOD,bevel=.011)
        b.label([-2.056,.471,3.844],1.256,.237,"氷菓子りつか","f6e1b8",ts="brush")
        with b.at([2.353,0,4.196],pi):
            b.barrier(0,.0,1.729,1.222)
            b.box([0,.193,0],[1.463,.342,.926],"683d29",WOOD,bevel=.012)
            b.box([0,.384,0],[1.535,.068,1.017],"92633c",WOOD,bevel=.009)
            for j in range(5):
                b.box([.278*(j-2),.186,.458],[.255,.272,.037],"7e4e34",WOOD,bevel=.006)
                b.rod([.278*(j-2),.187,.478],[.278*(j-2),.187,.497],.015,"bf9655",BRASS,m=16,cap=True)
            small_vase(b,[-.471,.419,0],.073,"807045",.337)
            menu(b,[.228,.421,.061],.224,.283,"お品書き")
    shopfront(b,w,d,h,"氷菓子りつか","493628",None,2.384,sign=False,lantern=False)
    ice_lintel(b,w,d)
    lane(b,w,d,h,24.104,4.768,"choco")
    points(b,ice=[-.956,-1.657,.712,-.582,0],door=[.095,8.214,.04,-.006,-.044],
           sweets=[-.76,-.345,.543,-.361,0],vase=[.713,-2.804,-.444,-.061,0])
    return b
