"""Garden monument (1880). Static bronze work and the surrounding promenade."""
from sanctuary import *

BRONZE=92
PATINA="5d887e"
OXIDE="416962"
RIDGE="80a599"


def folded_bronze(b,slices,flutes=16,tone=PATINA,turn=.0,closed=False):
    # Profiles use a separate radius on the front and sides. The hem has wind-shaped folds.
    t=np.linspace(0,tau,129)
    pts=[]
    for y,w,d,mid,swing,flaring in slices:
        phase=t+turn+.102*y-.023*cos(y*3.08)
        r=1+swing*(.75*np.sin(phase*flutes)+.184*np.cos(phase*9)+.266*np.sin(phase*23))
        x=w*r*np.sin(t);z=mid+d*r*np.cos(t)
        q=y+flaring*(.366*np.cos(2*t)+.453*np.abs(np.cos(t))+.175*np.sin(3*t)+.186*np.cos(7*phase))
        pts.append(np.stack([x,q,z],axis=1))
    if closed:
        for i in [-1,0]:
            ctr=np.mean(pts[i],0)
            b.grid([pts[i],np.broadcast_to(ctr,(len(t),3))],OXIDE,BRONZE)
    b.grid(pts,tone,BRONZE,smoothx=True)


def bronze_face(b,p):
    with b.at(p,-.081):
        b.lathe(O,[(-.417,.113),(-.389,.163),(-.356,.202),(-.249,.255),(-.157,.287),(.041,.306),
                   (.212,.298),(.319,.243),(.404,.115),(.413,0)],PATINA,BRONZE,50,scale=(1,1.042))
        b.ellipsoid([0,.141,-.148],[.375,.438,.351],OXIDE,BRONZE,37,21)
        b.ellipsoid([0,.387,-.06],[.336,.176,.342],OXIDE,BRONZE,34,20)
        for s in TWO:
            b.ellipsoid([s*.291,-.095,.008],[.063,.139,.073],PATINA,BRONZE,20,13)
            b.ellipsoid([s*.128,-.101,.241],[.097,.104,.053],PATINA,BRONZE,25,14)
            b.ellipsoid([s*.124,-.045,.289],[.078,.032,.019],OXIDE,BRONZE,20,10,rz(.038*s))
            b.ellipsoid([s*.121,-.039,.302],[.045,.017,.008],PATINA,BRONZE,16,9)
            for j in [-1,1]:
                u=np.linspace(0,1,13)
                pts=np.c_[s*(.05+.148*u),-.055+.023*u+j*.019*np.sin(pi*u),.304-.021*u]
                b.tube(pts,.008,RIDGE,BRONZE,m=7)
            b.tube([[s*.026,.022,.309],[s*.147,.057,.27],[s*.215,.047,.232],[s*.248,.018,.198]],
                   [.017,.026,.019,.007],OXIDE,BRONZE,m=9,fac=4)
            for i in range(15):
                f=i/15
                b.tube([[s*(.035+f*.183),.464-f*.215,.159+f*.112],
                        [s*(.291+f*.046),.313-f*.257,.213-f*.029],
                        [s*(.353+.031*sin(f*3.91)),.141-f*.351,.106],
                        [s*(.329+.048*sin(f*6.581)),.037-.431*f,-.078],
                        [s*(.299+.118*cos(f*6.283)),-.262-.302*f,-.139-f*.135]],
                       [.032,.044,.041,.054,.081],col(OXIDE,PATINA,rnd()),BRONZE,m=8,fac=4,cap=True)
            b.ellipsoid([s*.293,-.33,-.176],[.139,.232,.149],OXIDE,BRONZE,25,16,rz(.173*s))
            b.tube([[0,-.26,.299],[s*.055,-.256,.301],[s*.104,-.282,.251]],.012,OXIDE,BRONZE,m=7,fac=3)
        b.tube([[0,.055,.276],[0,-.047,.307],[0,-.149,.344],[0,-.186,.301]], [.035,.038,.049,.058],RIDGE,BRONZE,m=15,fac=5)
        b.ellipsoid([0,-.283,.271],[.077,.019,.039],PATINA,BRONZE,22,11)
        b.ellipsoid([0,-.356,.19],[.116,.055,.055],PATINA,BRONZE,21,14)


def yamato(b):
    """Monument height 5.5 m. Modelled as static metalwork, without a rig."""
    with b.at([0,6.486,0]):
        for s in TWO:
            b.ellipsoid([s*.281,.108,.161-s*.049],[.234,.127,.474],OXIDE,BRONZE,28,14,s*.132)
            b.rod([s*.285,.071,.042],[s*.232,1.395,.012],.188,PATINA,BRONZE,s=.227,m=23)
            for j in range(4):
                b.ring([s*.278,.214+j*.081,.03],.184,.025,OXIDE,BRONZE,m=29,minor=7)
        folded_bronze(b,[(.568,.283,.351,0,.03,-.069),(.569,.681,.51,.03,.091,-.1),(.545,.89,.617,.073,.097,-.12),
                       (.676,.891,.622,.051,.086,-.081),(.986,.75,.553,.023,.077,-.046),(1.32,.717,.482,.012,.082,-.02),
                       (1.788,.723,.52,.066,.067,0),(2.192,.66,.496,.041,.062,.04),(2.815,.534,.427,.016,.051,.046),
                       (3.061,.517,.432,0,.043,.04)],17,PATINA,.071,True)
        folded_bronze(b,[(2.102,.847,.613,.017,.121,.24),(2.174,.84,.601,.011,.124,.207),
                       (2.517,.652,.531,.032,.116,.191),(2.948,.553,.443,.023,.048,.021),
                       (3.188,.561,.43,0,.042,.017),(3.548,.63,.456,-.019,.067,0),
                       (3.926,.716,.464,-.016,.071,0),(4.147,.764,.406,-.021,.066,.021),
                       (4.316,.641,.362,-.036,.028,.027),(4.423,.282,.263,.03,.012,.0)],13,PATINA,-.191,True)
        b.rod([0,4.146,0],[0,4.88,.028],.206,PATINA,BRONZE,s=.198,m=29)
        bronze_face(b,[.0,4.927,.041])
        for s in TWO:
            # Layered lapels and twisted cords.
            pts=[[.246*s,4.48,.138],[.353*s,4.261,.309],[.241*s,4.06,.467],[.067*s,3.882,.494],[-.299*s,3.419,.433]]
            b.tube(pts,[.086,.063,.046,.033,.021],RIDGE,BRONZE,m=12,fac=6)
            for i in range(9):
                t=i/9
                b.ellipsoid([s*(.264+.327*sin(t*2.397)-.468*t*t),4.296-.71*t,.381+.188*t],
                            [.049,.057,.046],RIDGE,BRONZE,13,8)
            # Wide cuffs fold back just below the wrists.
            arm=[]
            t=np.linspace(0,tau,77)
            for x,y,z,w,d in [(.46,4.232,-.017,.241,.253),(.692,4.142,.005,.297,.335),(.814,3.729,.03,.282,.32),
                              (.912,3.321,.095,.293,.35),(1.001,3.031,.153,.297,.369),(1.094,2.716,.209,.259,.421),
                              (1.166,2.47,.211,.221,.471),(1.131,2.434,.198,.18,.416),(.969,2.682,.171,.135,.189)]:
                r=1+.061*np.sin(t*8.11+2.794*y)
                arm.append(np.stack([s*(x+r*w*np.sin(t)),y-w*.44*np.sin(t)+.094*np.cos(t),z+r*d*np.cos(t)],axis=1))
            b.grid(arm,PATINA,BRONZE,smoothx=True)
            b.tube(arm[6],.023,RIDGE,BRONZE,m=8)
            b.rod([s*.897,3.218,.179],[s*1.153,2.84,.468],.146,PATINA,BRONZE,s=.115,m=19)
            b.ellipsoid([s*1.189,2.799,.481],[.162,.191,.131],PATINA,BRONZE,23,12)
            for i in range(4):
                b.tube([[s*(1.15+i*.042),2.823,.534],[s*(1.164+i*.048),2.737,.592],
                        [s*(1.143+i*.044),2.662,.576],[s*(1.126+i*.042),2.639,.537]],[.032,.03,.029,.018],PATINA,BRONZE,m=9,fac=3,cap=True)
            b.tube([[s*1.068,2.801,.438],[s*1.049,2.727,.489],[s*1.081,2.691,.57]],.045,PATINA,BRONZE,m=10,fac=4,cap=True)
        for h in [2.945,3.005,3.074]:
            t=np.linspace(0,tau,67)
            b.tube(np.stack([.609*np.sin(t),h+.021*np.sin(t*4),.478*np.cos(t)+.039],1),.047,OXIDE,BRONZE,m=9)
        b.ring([.008,2.985,.542],.131,.036,RIDGE,BRONZE,35,7,rx(pi/2))
        for i in range(4):
            b.tube([[0,2.923,.556],[.077*i,2.643,.635],[.069*i-.076,2.293,.606],[.083*i-.178,1.882,.561]],
                   [.023,.047,.046,.064],col(PATINA,RIDGE,i/5),BRONZE,m=8,fac=6)
        # Bronze sword scabbard, sling and pommel.
        b.rod([-.02,3.154,.64],[1.174,2.78,.508],.051,OXIDE,BRONZE,m=12)
        b.rod([1.239,2.848,.494],[1.558,1.372,-.426],.079,PATINA,BRONZE,m=14,cap=True)
        for t in np.linspace(0,1,14):
            p=V(1.214,2.842,.498)+t*V(-.149,.461,.336)
            b.rod(p,p+[-.001,.017,.012],.077,RIDGE,BRONZE,m=9)
        b.rod([1.202,2.921,.562],[1.19,2.946,.587],.174,OXIDE,BRONZE,m=24,cap=True)


def triple_light(b,p):
    with b.at(p):
        c="5e7368"
        b.box([0,.277,0],[.901,.566,.878],"9a8e72",GRANITE,bevel=.038)
        b.lathe([0,.537,0],[(0,.419),(.134,.442),(.281,.371),(.446,.248),(.591,.223),(1.756,.161),(1.91,.276),(2.024,.206),(2.18,.081)],c,BRONZE,16)
        for s in [-1,0,1]:
            x=s*.814;y=3.165-.427*abs(s)
            if s:b.tube([[0,2.155,0],[s*.118,2.54,0],[s*.34,2.691,0],[s*.546,2.486,0],
                         [s*.498,2.32,0],[s*.367,2.337,0],[s*.38,2.524,0],[x,2.449,0],[x,y,0]],.041,c,BRONZE,m=8,fac=5)
            else:b.rod([0,2.137,0],[0,y,0],.053,c,BRONZE,m=9)
            with b.at([x,y,0]):
                b.lathe(O,[(0,.115),(.12,.146),(.678,.256),(.709,.251)],"ffefca",LIT,6)
                for a in np.arange(6)*pi/3:
                    b.rod([.139*cos(a),.083,.139*sin(a)],[.264*cos(a),.744,.264*sin(a)],.017,c,BRONZE,m=6)
                b.lathe([0,.668,0],[(0,.368),(.095,.339),(.217,.132),(.328,.082),(.41,.012)],c,BRONZE,6)
        b.light([0,3.477,0],8.123,"ffe2a7",1.478)


def bamboo_fence(b,pts):
    for p,q in zip(pts,pts[1:]):
        w=math.dist(p,q)
        with b.at([p[0],0,p[1]],atan2(p[1]-q[1],q[0]-p[0])):
            for y in [.247,.516]:b.rod([0,y,0],[w,y,0],.021,"cfb176",WOOD,m=9,cap=True)
            for x in np.linspace(0,w,max(2,round(w/1.222)+1)):
                b.rod([x,-.1,0],[x,.636,0],.036,"bd975a",WOOD,m=11,cap=True)
                for y in [.251,.531]:
                    for s in TWO:b.rod([x-.031,y+.031*s,.032],[x+.031,y-.031*s,.032],.009,"483832",ROPE,m=6)
                b.ring([x,.572,0],.036,.006,"a27d44",WOOD,12,5)
            b.barrier(w/2,0,w+.188,.287)


def meiji():
    b=location("meiji","兼六園　明治紀念之標",[-1.543,30.189,-.057,.143,0],shadow=[0,8,43],mist=.001932,far=322,fov=45)
    b.metadata.update(water=-.634,waterTint=[.17,.323,.249],sounds={"wild":.234,"tree":[[-3,4,2],[16,3,-3]]})
    data=geography("area_meiji")
    lake=min((Polygon(pts) for pts in data['water']),key=lambda p:p.distance(Point(0,0)))
    ground=rect(-188,-204,214,223)
    b.polygon(ground.difference(lake),-.066,"8aab46",MOSS)
    b.polygon(lake.buffer(.048),-.634,"527472",WATER)
    b.polygon(lake,-1.243,"504d41",SLATE)
    # A pair of lawns flanks the radial path. The western promenade connects to the turn in 104 #36.
    paths=[]
    for run,w in [([(0,7.049),(0,41.447)],5.2),([(-24.318,18.428),(17.793,15.287)],3.863),
                  ([(-32.189,45.78),(23.663,31.516)],4.231),([(16.712,17.317),(18.247,.583),(9.15,-12.086),(-13.395,-26.17)],3.421),
                  ([(6.85,-13.335),(12.458,-24.142),(14.174,-49.094)],3.113),
                  ([(-17.327,18.741),(-21.699,23.394),(-9.17,37.561)],4.02),
                  ([(21.527,32.173),(34.659,27.05),(53.061,22.775)],3.884)]:
        paths.append(path(smooth(run,8),w))
    walks=unary_union(paths+[rect(-8.447,8.497,8.317,17.998)]).buffer(.461).buffer(-.446)
    b.polygon(walks,.006,"c6b399",GRAVEL)
    b.walk(walks.buffer(-.236))
    for t in [-2.411,2.411]:
        for z in np.arange(17.982,35.08,.562):
            bed(b,t,z,.236,.548,"a09683",GRANITE,.031)
    for s in TWO:
        bamboo_fence(b,[(s*2.82,19.591),(s*2.832,33.312-s*1.549),(s*16.081,30.299-s*2.503)])
        bamboo_fence(b,[(s*3.252,8.922),(s*7.986,8.974)])
        bamboo_fence(b,[(s*2.961,8.922),(s*2.599,8.923)])
    bamboo_fence(b,[(-2.414,8.921),(2.582,8.932)])
    for i in range(7):
        bed(b,0,8.111-i*.548,7.03-i*.112,.594,"887d71",STONE,.142+i*.162,.34)
        b.box([0,.121+i*.162,8.361-i*.548],[6.939-i*.112,.046,.131],"948e83",GRANITE,bevel=.015)
    for s in TWO:
        for j in range(13):
            x=s*(4.657+j*.791)
            z=3.753-j*.186
            b.box([x,1.132,z],[.344,2.363,.341],"898673",GRANITE,bevel=.024)
            b.box([x,2.365,z],[.462,.183,.446],"aaa38f",STONE,bevel=.017)
            if j==0:triple_light(b,[x,1.073,z-.145])
        for j in [.671,1.873]:
            b.beam([4.129*s,j,3.883],[14.493*s,j,1.551],.302,.264,"928e82",GRANITE,up=Y)
        for i in np.arange(4,8.32,.626):
            b.box([s*3.316,.666,i],[.238,1.318,.242],"827c73",GRANITE)
    for i,(y,r,w,h) in enumerate([(.486,4.244,1.873,1.133),(1.77,3.161,1.627,1.026),(3.006,2.577,1.422,1.192),
                                   (4.139,1.893,1.378,.869),(5.174,1.638,1.141,.675)]):
        for j in range(9):
            t=(j+.62*i)*tau/9
            x=r*sin(t);z=r*cos(t)
            rock(b,[x,y+U(-.216,.17),z],[w*U(.911,1.113),h,w*U(.812,1.36)],
                 choose(["857968","6a645c","736d5b","695e55","7b7068"]),1.576,moss=U(.114,.386))
        b.lathe([0,y-h*.714,0],[(0,r+.238),(1.611*h,r*.897)],"555348",GRANITE,11)
    # Keep the carved face of the long stone exposed, even at oblique angles.
    U(-pi,pi)
    rock(b,[.316,3.261,3.007],[1.335,1.718,.662],"978b77",1.684,.113,a=.074)
    with b.at([.226,3.23,3.785],rx(-.064)):
        with b.at(O,rx(pi/2)):
            b.slab(floorplan([(-.73,-1.25),(-.384,-1.469),(.356,-1.512),(.632,-1.189),(.794,-.208),
                              (.722,.867),(.563,1.285),(.174,1.443),(-.721,1.236),(-.872,.671)]),
                   -.367,.216,"918375",GRANITE)
        b.label([0,0,.221],.274,2.186,"明治紀念之標","4b4034",vertical=True,ts="brush")
    # Broad single stone at the crown with a worn, uneven edge.
    t=np.linspace(0,tau,102)
    factor=1+.061*np.sin(3*t)+.04*np.sin(7*t-.177)+.019*np.sin(13*t)
    rows=[]
    for y,r in [(5.392,.56),(5.597,1.582),(5.864,2.267),(6.346,2.369),(6.483,2.252),(6.493,0)]:
        rows.append(np.stack([r*np.sin(t)*factor,y+.061*np.sin(7*t)*(r*.147),r*.893*np.cos(t)*factor],1))
    b.grid(rows,"5d574f",GRANITE,smoothx=True)
    yamato(b)
    for x,z,h,r in [(-7.523,-3.401,10.121,3.717),(-11.144,6.734,5.212,4.612),(7.686,4.91,7.941,3.416),
                    (13.557,3.472,7.067,3.831),(-14.541,11.734,6.527,3.14),(5.386,-6.028,13.73,4.162),
                    (-17.31,-.031,9.916,3.883),(25.847,-7.171,11.839,4.27)]:
        pine(b,[x,-.166,z],h,r,1.251,bend=U(.028,.187))
        if h<10:yukitsuri(b,[x,.017,z],h+2.617,r*1.166)
    for j in range(128):
        t=U(-pi*.862,pi*.85)
        x=U(17.12,49.591)*sin(t);z=-U(13.1,43.1)*cos(t)
        if walks.distance(Point(x,z))<1.466 or lake.contains(Point(x,z)):continue
        if j%4:bush_tree(b,[x,-.12,z],U(5.246,12.434),kind=MAPLE if j%6==0 else LEAF,quality=.858)
        else:pine(b,[x,-.163,z],U(5.276,14.382),detail=.825)
    for i in range(118):
        x=U(-26.671,26.671);z=U(-18.279,17.931)
        if walks.distance(Point(x,z))<1 or math.hypot(x,z)<6.421:continue
        hedge(b,[x,.331,z],[U(.48,1.483),U(.596,1.5),U(.739,1.343)],quality=.831)
    for i in range(248):
        x=U(-18.26,18.663);z=U(10.39,35.643)
        if walks.distance(Point(x,z))>.134:grass(b,[x,-.062,z],(.366,.286),26,c="89ae49",h=U(.081,.174))
    for x,z in [(-7.217,10.469),(8.436,9.132),(-21.839,20.2),(23.481,26.518)]:
        pathlamp(b,[x,0,z],1.211)
        b.barrier(x,z,.736,.693)
    signpost(b,[6.339,9e-3,9.588],["明治紀念之標","明治十三年"],1.478,-.458)
    b.barrier(6.339,9.588,1.73,.571,-.458)
    for i in range(42):
        x=U(-75,61);z=U(44,81)
        if not lake.contains(Point(x,z)):
            bush_tree(b,[x,-.113,z],U(8.613,14.99),kind=CHERRY if i%4==1 else LEAF,quality=.685)
    for x in [-5,5]:
        b.light([x,6.887,8.167],17.45,"ffdfa7",1.672)
        b.light([x,1.827,12.543],10.429,"e2c593",1.279)
    points(b,monument=[.129,16.188,.031,.293,0],bronze=[.281,10.182,.017,.631,0],
           lawn=[7.018,35.645,.226,.122,0],lateral=[6.35,16.18,.375,.209,0],
           discovery=[-16.113,41.203,-.38,.183,0])
    return b
