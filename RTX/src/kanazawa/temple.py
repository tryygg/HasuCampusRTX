"""Myoryuji. The photographed entrance, ema, hall, hatch and red stair are linked
as an explorable vignette. The private floor plan is intentionally not inferred.
"""
from memorial import *

T_BEAM="51342a"
T_RAIL="6f482f"
T_TILES="41474f"
T_WALL="ede1c7"
T_FLOOR=1.512
RUG="a72724"
T_UP=T_FLOOR+14*.179


def ema(b,p,shape,w=.213):
    """Small engraved plaques with relief flowers, paw prints or handwritten wishes."""
    with b.at(p,rz(U(-.14,.14))):
        c=choose(["d79f61","dba967","e1b57a","d2a276","eaba72"])
        with b.at(O,rx(pi*.5)):
            if shape==0:
                a=np.linspace(0,tau,61)[:-1];r=(.447+.047*np.cos(5*a))*w
                poly=Polygon(np.stack((r*np.sin(a),-r*np.cos(a)),1))
                c=choose(["c55c4e","db8886","4285a0","6a893e","e5aa36"])
            elif shape==1:
                poly=floorplan([(-.5,-.471),(-.218,-.314),(.187,-.313),(.484,-.475),(.5,.164),
                    (.394,.311),(.162,.395),(-.16,.395),(-.38,.306),(-.492,.183)])
                poly=affinity.scale(poly,xfact=w,yfact=w,origin=(0,0)).buffer(.008)
            else:
                poly=floorplan([(-.5,-.23),(0,-.45),(.5,-.23),(.5,.363),(-.5,.363)])
                poly=affinity.scale(poly,xfact=w,yfact=w,origin=(0,0))
            b.slab(poly,-.008,.008,c,WOOD)
        if shape==0:
            with b.at([0,0,.009],rx(pi*.5)):medallion(b,O,w*.41,"f4db96",5)
        elif shape==1:
            ink=choose(["723f34","58382b","f6e6cf"])
            for s in TWO:
                disc(b,[s*w*.167,-w*.013,.01],w*.053,.003,ink,URUSHI,12)
                b.tube([[s*w*.278,w*.248,.011],[s*w*.42,w*.353,.011],[s*w*.41,w*.164,.011]],w*.015,ink,WOOD,m=6)
                for j in range(3):b.rod([s*.213*w,-.024-.006*j,.012],[s*.414*w,-.013-.016*j,.012],.0016,ink,URUSHI,m=5)
            b.ellipsoid([0,-w*.103,.013],[.017,.008,.003],ink,URUSHI,11,5)
            b.tube([[-.029,-.035,.013],[-.014,-.04,.013],[0,-.032,.013],[.014,-.04,.013],[.026,-.034,.013]],.002,ink,WOOD,m=5,fac=2)
        else:
            b.label([0,-w*.063,.011],w*.772,w*.252,choose(["福寿","合格祈願","平安","幸せ","良縁","心願成就"]),T_BEAM,ts="brush")
        disc(b,[0,w*.253,.012],.009,.006,"482b28",WOOD,10)
        cord=choose(["b73325","e0b876","77221d"])
        b.tube([[0,w*.248,.016],[.019,.147,.013],[.012,.193,-.015],[0,.186,-.032],[-.009,.141,-.024],[0,w*.248,-.011]],
               .0039,cord,ROPE,7,fac=3)
        b.rod([-.013,w*.27,.016],[.012,w*.31,.018],.0052,cord,ROPE,m=7)


def votives(b,p,a,rows=5):
    with b.at(p,a):
        for s in TWO:
            for z in [-.13,.13]:
                b.box([s*1.589,1.241,z],[.156,2.477,.144],T_RAIL,WOOD,bevel=.008)
            b.box([s*1.589,.083,0],[.394,.178,.713],"9d9081",GRANITE,bevel=.032)
            b.box([s*1.589,2.223,0],[.197,.172,1.163],T_BEAM,WOOD)
        for i in range(rows):
            y=2.096-i*.328
            b.box([0,y,0],[3.247,.099,.112],"926345",WOOD)
            for j in range(11):
                x=(j-5)*.264
                b.rod([x,y,.048],[x,y+.011,.123],.007,"928274",METAL,m=7,cap=True)
                if rnd()>.164:ema(b,[x,y-.173,.104],choose([0,1,1,1,2,2]))
        tile_roof(b,[0,2.346,0],3.891,1.255,.401,.078,T_TILES,wood=T_RAIL,lift=.111,finials=False)
        b.barrier(0,0,3.784,1.114)


def outer_gate(b):
    with b.at([0,0,32.631]):
        for s in TWO:
            x=1.844*s
            b.box([x,1.934,0],[.464,3.897,.461],"544038",WOOD,bevel=.023)
            b.box([x,.27,0],[.543,.561,.533],"8d8376",GRANITE,bevel=.012)
            b.box([x,3.904,0],[.507,.135,.541],"645141",METAL)
            for h in [.608,2.186,3.236]:b.box([x,h,0],[.483,.123,.481],"403636",METAL,bevel=.006)
            for j in range(17):
                b.box([s*(2.124+j*.407),1.039,0],[.404,2.108,.121],C("62402e")*U(.764,1.08),WOOD)
            b.box([s*5.351,.268,0],[6.739,.571,.337],"826957",BRICK)
            b.box([s*5.351,2.054,0],[6.936,.18,.37],T_BEAM,WOOD)
            for y in [.685,1.562]:b.box([s*5.355,y,.084],[6.744,.088,.086],"52331f",WOOD)
            for x1 in [2.298,4.828,8.44]:
                b.box([s*x1,1.089,.062],[.188,2.273,.251],T_BEAM,WOOD)
            tile_roof(b,[s*5.312,2.137,0],6.893,.984,.29,.23,T_TILES,lift=.066,finials=False)
            # Large opened gate leaves, hinges and forged nails.
            with b.at([s*1.676,0,-.163],s*.124):
                for i in range(7):b.box([0,1.462,-.142-i*.216],[.114,2.767,.214],C("655044")*U(.92,1.09),WOOD)
                for y in [.445,1.383,2.554]:
                    b.box([0,y,-.738],[.181,.163,1.615],T_BEAM,WOOD,bevel=.011)
                    for i in range(5):
                        b.rod([-.103,y,-.114-i*.304],[.103,y,-.114-i*.304],.026,"3c3b39",METAL,m=10,cap=True)
            with b.at([s*2.694,1.361,.253]):
                b.box(O,[.493,.988,.064],"d3ae74",WOOD)
                b.label([0,0,.039],.206,.843,"正久山妙立寺" if s==1 else "日蓮宗","382017",vertical=True,ts="brush")
        b.box([0,3.183,0],[4.971,.387,.308],"4d392f",WOOD,bevel=.013)
        b.box([0,3.422,0],[5.032,.091,.371],"554536",METAL)
    for s in TWO:
        mudwall(b,[s*9.611,32.665],[s*10.28,14.832],1.828,"b09b7a",False,True,face=-s)
    # Craftsman's wing beside the path.
    with b.at([-10.287,0,17.776],1.354):
        house(b,O,11.93,6.866,2,"tea",1,2)
    with b.at([-18.444,0,3.116],1.531):
        house(b,O,16.348,9.486,2,"sumi",2,4)
    b.roof(-10.21,17.776,6.54,11.926,0)
    for x in [-6.012,5.713]:
        for z in [24.582,30.35]:
            with b.at([x,-.082,z],.15):
                b.box([0,.162,0],[1.793,.346,1.36],"877864",GRANITE,bevel=.046)
                for h,w in [(.416,1.259),(.623,1.065),(1.391,.744),(1.963,1.102)]:
                    b.box([0,h,0],[w,1.562 if h==1.391 else .291,w*.937],"928878",STONE,bevel=.031)
                b.lathe([0,2.213,0],[(0,.64),(.17,.65),(.276,.274),(.42,.187),(.521,.211),(.681,.021)],"79715f",STONE,8)
                b.label([0,1.314,.361],.152,1.037,"南無妙法蓮華經","513f36",vertical=True,ts="brush")


def hidden_well(b,x,z):
    # The trapdoor is modelled through the flooring. Real stone blocks
    # continue below floor level and can be seen from the visitor side.
    y=T_FLOOR
    with b.at([x,y,z]):
        b.barrier(0,0,1.96,2.12)
        b.box([0,-4.07,0],[1.73,.143,1.731],"202229",SLATE)
        for s in TWO:
            b.box([s*.805,-.193,0],[.122,.304,1.799],"503224",WOOD,bevel=.017)
            b.box([0,-.137,s*.769],[1.599,.246,.132],"412b20",WOOD,bevel=.015)
            for t in TWO:
                b.box([s*.751,-.07,t*.691],[.107,.129,.052],"3e3837",METAL)
                for q in TWO:b.rod([s*.721,-.071+.032*q,t*.652],[s*.72,-.069+.032*q,t*.691],.011,"756647",BRASS,m=7)
        for i in range(18):
            for j in range(14):
                yaw=(j+i*.5)*tau/14
                with b.at([0,-.386-i*.207,0],yaw):
                    b.box([0,0,.75],[.333,.205,.233],C(choose(["868782","76716a","817a73","857569"]))*
                          U(.87,1.04)*(.26+.74*np.exp(-i*.174)),STONE,bevel=.036)
        b.ring([0,-.287,0],.678,.075,"66615c",GRANITE,42,9)
        # One heavy lid is propped open. It exposes the cross-braced underside.
        with b.at([0,.016,-.829],rx(-1.238)):
            for i in range(8):
                b.box([0,.001,.106+.206*i],[1.57,.064,.205],C("79553d")*U(.834,1.033),WOOD,bevel=.004)
            for s in TWO:
                b.box([.563*s,-.063,.805],[.101,.072,1.527],"4e351f",WOOD,bevel=.007)
                for t in range(4):
                    b.rod([.563*s,-.092,.133+t*.436],[.563*s,-.103,.133+t*.435],.015,"937651",BRASS,m=9)
                b.box([.467*s,.057,.127],[.117,.028,.346],"493f37",METAL)
                b.rod([.467*s-.093,.064,0],[.467*s+.093,.064,0],.027,"887461",METAL,m=14,cap=True)
            b.beam([-.47,-.066,.06],[.47,-.066,1.554],.084,.067,T_BEAM,WOOD,Y)
        for j,t in enumerate(["家内安全","福徳円満","開運招福","身体健全","諸願成就","交通安全","無病息災","学業成就"]):
            with b.at([-.624+j*.179,.952,-.665],rz(U(-.139,.139))):
                b.box(O,[.145,.604,.019],C("c58d51")*U(.867,1.233),WOOD,bevel=.004)
                b.label([0,-.035,.014],.091,.462,t,"33231d",ts="brush",vertical=True)
                b.rod([0,.258,0],[0,.258,.048],.008,"a38857",BRASS,m=7,cap=True)
    b.light([x,y-.28,z],2.05,"cbac82",1.214)


def standing_lamp(b,p,h=1.361):
    with b.at(p):
        b.lathe(O,[(0,.191),(.053,.196),(.115,.087),(.147,.038),(h-.426,.023),(h-.416,.121)],"8b6743",BRASS,15)
        with b.at([0,h-.439,0],pi/4):
            b.lathe(O,[(0,.133),(.353,.264),(.393,.233)],"ffeab1",MILK,4)
            for a in range(4):
                with b.at(O,a*pi/2):b.rod([0,-.005,.134],[0,.398,.262],.011,T_RAIL,WOOD,m=6)
            for y,r in [(0,.148),(.388,.269)]:b.ring([0,y,0],r,.014,T_RAIL,WOOD,4,6)
    b.light(A(p)+[0,h-.203,0],3.134,"ffc26c",1.622)


def scarlet_stair(b):
    x=3.38;z0=1.613;z1=-2.419;y=T_FLOOR;top=T_UP
    steps(b,[x,y,z0],0,1.467,14,.179,.288,T_RAIL,WOOD,edge=None,base=True)
    for j in range(14):
        z=z0-.288*j;level=y+(j+1)*.179
        b.box([x,level+.014,z-.143],[1.251,.029,.301],C(RUG)*U(.979,1.035),CLOTH,bevel=.007)
        b.box([x,level-.072,z+.002],[1.251,.173,.023],"96221f",CLOTH)
        b.rod([x-.635,level-.155,z+.035],[x+.635,level-.155,z+.035],.009,"ae855b",BRASS,m=9,cap=True)
        b.rod([x-.632,level+.005,z+.006],[x+.632,level+.005,z+.006],.021,"b62a25",CLOTH,m=9)
    for s in TWO:
        xx=x+.813*s
        b.barrier(xx,(z0+z1)/2,.338,4.06)
        b.box([xx,3.92,-.388],[.144,4.93,4.178],T_BEAM,WOOD)
        for k in range(4):
            z=1.546-1.272*k
            b.box([xx,3.836,z],[.207,5.171,.177],T_RAIL,WOOD)
        # Low coffered panels and narrow shoji windows.
        for i in range(3):
            z=.88-i*1.282
            with b.at([xx-.085*s,4.261,z],-s*pi/2):
                screen(b,O,1.127,1.531,"7c522e","e4c899",.201,.197)
        b.beam([xx-.122*s,y+.758,z0+.032],[xx-.122*s,top+.772,z1],.063,.081,"b18059",WOOD,Y,bevel=.009)
        b.box([xx,5.386,-.46],[.266,.146,4.411],T_BEAM,WOOD)
    b.box([x,6.326,-.432],[1.852,.162,4.369],"785030",WOOD)
    for z in np.arange(-2.418,1.716,.295):
        b.box([x,6.246,z],[1.804,.113,.117],T_BEAM,WOOD)
    b.walk(rect(.287,-6.624,6.722,-2.374),top)
    bed(b,3.489,-4.651,6.914,4.463,"69452b",WOOD,top-.03,.319)
    tatami(b,3.495,-4.664,6.79,4.44,y=top,c="d2b98b")
    b.box([x,top+.018,-4.341],[1.247,.035,3.861],RUG,CLOTH)
    alcove(b,[3.427,top,-6.911],6.814,2.718,T_RAIL,"efd8aa")
    for a in [1.045,5.714]:
        screen(b,[a,top+1.126,-6.684],2.15,2.191,T_BEAM,"e7cea1",.227,.28)
    for xx in [0.,6.913]:
        with b.at([xx,top,-4.729],pi/2 if xx<1 else -pi/2):
            alcove(b,O,4.651,2.65,T_RAIL,T_WALL)
            screen(b,[0,1.242,.091],4.334,2.231,"8d613d","fff0ce",.203,.26)
    hanging_art(b,[3.397,top+1.326,-6.78],.721,1.77,"f5e3bd","spring","937453")
    for s in TWO:
        b.box([x+1.193*s,top+1.201,-6.566],[.124,2.704,.317],T_BEAM,WOOD,bevel=.023)
    small_vase(b,[2.574,top+.016,-6.331],.119,"376569",heights=.551)
    b.barrier(3.389,-6.591,6.679,.868)
    for a,w in [(1.251,2.693),(5.553,2.897)]:
        screen(b,[a,top+1.224,z1-.096],w,2.372,T_RAIL,"d8b186",.17,.24)
        b.barrier(a,z1-.021,w,.319)
    standing_lamp(b,[4.563,top,-5.387])
    b.barrier(4.563,-5.387,.739,.751)
    b.box([3.499,top+2.696,-4.641],[7.019,.134,4.813],T_RAIL,WOOD)
    for x1 in np.arange(.113,6.93,.237):
        b.box([x1,top+2.618,-4.642],[.213,.055,4.589],"77513c",WOOD)
    b.light([3.437,5.916,-4.892],5.201,"ffdd98",.753)
    ceiling_lamp(b,[x,6.239,.716],.161,.991,"fdd393")
    b.light([x,4.815,-.212],3.301,"f7be81",2.455)


def inner_halls(b):
    y=T_FLOOR;wx=-2.91;wz=3.773
    cut=rect(wx-.791,wz-.819,wx+.791,wz+.819)
    lower=rect(-8.36,-7.413,8.36,7.352)
    b.slab(lower.difference(cut),-.411,y-.055,"543523",WOOD)
    for x0,x1,z0,z1 in [(-8.36,wx-.791,-7.413,7.352),(wx+.791,8.36,-7.413,7.352),
                       (wx-.791,wx+.791,-7.413,wz-.819),(wx-.791,wx+.791,wz+.819,7.352)]:
        paneled(b,(x0+x1)/2,(z0+z1)/2,x1-x0,z1-z0,y,"805538",.192,3.451,joint=.002)
    hidden_well(b,wx,wz)
    b.walk(rect(-6.331,1.607,6.492,7.087),y)
    b.walk(rect(-1.929,6.783,1.912,8.104),y)
    b.walk(rect(-6.181,-1.17,1.816,1.715),y)
    # Soft pools of warm light are local to the timber galleries.
    shelter(b,0,0,16.911,14.89,7.139,base=.493)
    for s in TWO:
        with b.at([s*8.213,y,0],-s*pi/2):
            alcove(b,O,14.884,4.44,T_BEAM,"d7be8b")
            for z in np.arange(-5.881,6.481,1.98):
                screen(b,[z,1.386,.14],1.841,2.188,"805033","f2dfb1",.188,.191)
                b.box([z,.214,.058],[1.917,.396,.143],T_BEAM,WOOD)
        with b.at([s*5.316,y,7.037],pi):
            alcove(b,O,6.114,3.951,T_BEAM,"dec598")
            screen(b,[0,1.33,.085],6.028,2.081,T_BEAM,"e3cc94",.193,.184)
        for j in range(6):
            z=-6.646+2.663*j
            b.box([s*6.915,3.622,z],[.312,4.267,.302],T_RAIL,WOOD,bevel=.013)
            b.box([s*6.915,5.38,z],[.579,.213,.538],"37251f",WOOD)
        b.box([s*6.998,2.084,2.481],[.221,.146,8.791],T_RAIL,WOOD)
        for z in np.arange(-1.519,6.433,.337):b.box([s*6.996,1.826,z],[.052,.536,.061],"593c2a",WOOD)
    alcove(b,[0,y,-7.333],16.679,5.521,T_BEAM,"d6ba85")
    # Clerestory by the stairs. No artificial roof through the upper room.
    for cx,cz,w,d,h in [(-4.177,-.111,8.46,14.977,5.655),(4.217,4.573,8.246,5.634,5.655),
                         (4.217,-2.761,8.464,9.091,6.973)]:
        b.box([cx,h,cz],[w,.201,d],T_RAIL,WOOD)
        for x in np.arange(cx-w/2,cx+w/2,.276):b.box([x,h-.121,cz],[.258,.059,d],"634333",WOOD)
        for z in np.arange(cz-d/2,cz+d/2,.618):b.box([cx,h-.178,z],[w,.071,.061],T_BEAM,WOOD)
        for z in np.arange(cz-d/2,cz+d/2,2.414):b.box([cx,h-.357,z],[w,.281,.251],T_BEAM,WOOD,bevel=.015)
    scarlet_stair(b)
    # A shallow devotional alcove and the lattice screen beside the stair.
    tatami(b,-3.048,-3.879,7.792,5.261,y+.029)
    with b.at([-2.684,y,-2.191]):
        alcove(b,[0,0,-2.418],7.835,3.978,"623f28","907254")
        screen(b,[0,1.603,-2.239],7.566,2.968,T_BEAM,"ffce7c",.163,.283)
        for i in range(5):
            x=(i-2)*1.444
            b.box([x,1.784,-2.097],[.117,3.563,.187],T_BEAM,WOOD)
            b.box([x,3.253,-1.881],[.341,.197,.71],"714c31",WOOD)
        b.box([0,.324,-.978],[4.811,.585,1.145],"623c2b",WOOD,bevel=.034)
        for dy in [.617,.684,.749]:
            b.box([0,dy,-.988],[4.965,.055,1.219],LACQUER if dy!=.684 else GILT,URUSHI,bevel=.006)
        for s in TWO:
            small_vase(b,[s*1.647,.791,-.901],.161,"74715b",heights=.731)
            lamp(b,[s*1.421,2.288,-1.556],.242,.63,"ffe7a5","")
        b.box([0,1.253,-1.366],[1.35,.926,.233],"77402c",WOOD,bevel=.036)
        b.box([0,1.736,-1.37],[1.56,.13,.412],T_BEAM,WOOD,bevel=.054)
        with b.at([0,1.276,-1.22],rx(pi/2)):medallion(b,O,.339,GILT,5,BRASS)
        b.lathe([0,.8,-.672],[(0,.174),(.091,.145),(.133,.221),(.294,.246),(.315,.211),(.302,.176)],"73603e",BRASS,27)
        for i in range(-3,4):
            b.rod([i*.023,1.1,-.656],[i*.033,1.449+U(-.03,.04),-.689],.004,"966b33",WOOD,m=6)
    alcove(b,[1.187,y,-.592],2.86,3.999,T_BEAM,"d4ae75")
    screen(b,[1.185,1.295+y,-.427],2.721,2.116,T_RAIL,"ffe1a5",.178,.249)
    b.barrier(1.205,-.565,2.948,.62)
    for s in TWO:
        x=s*1.447
        b.box([x,y+.012,4.57],[.051,.031,5.735],"b39755",BRASS)
    for x,z in [(1.813,1.015),(5.837,3.426),(-5.264,1.016),(-5.397,5.341)]:
        standing_lamp(b,[x,y,z]);b.barrier(x,z,.661,.625)
    for x,z in [(0,4.136),(-3.525,.051),(4.735,4.466)]:
        ceiling_lamp(b,[x,5.624,z],.279,.694)
        b.light([x,4.483,z],6.111,"ffcc91",1.532)
    b.light([wx,3.363,wz],3.318,"ffd496",1.093)


def moya(b):
    y=T_FLOOR
    # The tile ridges, overhanging gable and front grille share a single threshold.
    temple_front(b,[0,0,7.346],16.94,y,4.12,temple=True)
    tile_roof(b,[0,5.659,-.12],21.33,19.47,6.32,.85,T_TILES,wood=T_BEAM,lift=.47)
    with b.at([0,11.262,-.273]):
        b.box([0,.522,0],[3.164,2.174,2.051],"625147",WOOD)
        for a in [0,pi]:
            with b.at(O,a):
                b.box([0,1.169,1.03],[3.011,.817,.047],"231a1a",SLATE)
                lattice(b,[0,1.163,1.078],3.087,.82,T_RAIL,.083,.049,.044,3)
        for s in TWO:
            for t in TWO:
                b.box([s*1.543,1.159,t*1.05],[.132,1.262,.152],T_BEAM,WOOD)
        tile_roof(b,[0,1.651,0],4.235,3.211,1.121,.253,T_TILES,wood=T_BEAM,lift=.188)
    b.box([0,.64,8.788],[17.432,1.412,2.893],"706761",GRANITE)
    paneled(b,0,8.791,17.326,2.887,y,"876044",.223,4.271,joint=.002)
    b.box([0,y-.111,10.182],[17.361,.216,.137],T_BEAM,WOOD)
    steps(b,[0,0,13.326],0,4.346,9,.168,.344,"805638",WOOD,rails=True,edge=None,base=True)
    b.walk(rect(-1.936,7.29,1.944,10.267),y)
    b.metadata["wood"].append([0,10.105,5.14,6.576,0])
    b.roof(0,9.291,5.814,5.55)
    for s in TWO:
        # Rain hoppers and copper gutter chains on either side of the entry.
        b.box([5.41*s,5.449,9.491],[6.536,.152,.156],"63523d",METAL)
        b.lathe([s*6.366,5.157,9.578],[(0,.045),(.232,.172),(.337,.177),(.344,.123)],"496452",METAL,14)
        for j in range(32):
            with b.at([s*6.366,1.687+j*.11,9.578],rx(pi*.5)@rz(pi*.5*(j%2))):
                hoop(b,.066,0,.0075,"75593b",BRASS,12)
        b.rod([s*6.366,1.547,9.578],[s*6.366,5.244,9.578],.007,"695234",BRASS,m=6)
        for x in np.arange(2.607,8.065,.206):
            b.box([x*s,1.993,10.135],[.079,.837,.078],T_RAIL,WOOD)
        b.box([5.467*s,2.396,10.131],[5.743,.163,.158],T_BEAM,WOOD,bevel=.014)
        b.box([5.467*s,1.831,10.14],[5.831,.126,.111],T_BEAM,WOOD)
        for x in [2.636,5.56,8.317]:
            b.box([s*x,1.998,10.122],[.151,1.043,.16],T_RAIL,WOOD)
            b.lathe([s*x,2.492,10.119],[(0,.125),(.085,.086),(.136,.124),(.224,.098),(.273,.01)],"514535",BRASS,12)
        lamp(b,[s*1.753,4.229,8.649],.23,.491,"fff2ce","")
        b.light([s*1.753,3.797,8.651],6.21,"ffca8f",1.342)
        # Slatted sandal lockers at the foot of the steps.
        with b.at([s*3.164,0,11.811],-.061*s):
            b.box([0,.386,0],[1.527,.782,.842],"cc994a",WOOD,bevel=.024)
            cubbies(b,[-.01,.774,.258],4,4,.332,.187,.516,"856040","503521")
            for col in range(4):
                for row in range(4):
                    if rnd()<.388:continue
                    x=(col-1.5)*.332
                    for j in TWO:
                        with b.at([x+j*.056,.811+row*.187,.033],U(-.11,.11)):
                            b.ellipsoid([0,.014,0],[.049,.014,.149],"d6b17e",WOOD,12,6)
                            b.tube([[-.042,.029,-.014],[0,.086,.04],[.042,.029,-.014]],.014,"373138",CLOTH,m=7)
            b.barrier(0,0,1.874,1.362)
    with b.at([3.317,0,13.522],-.385):
        b.box([0,.942,0],[.167,1.83,.173],T_RAIL,WOOD)
        b.box([0,1.436,.08],[.704,1.117,.099],"d39d56",WOOD,bevel=.017)
        b.label([0,1.424,.138],.201,.874,"妙立寺参拝","382419",vertical=True,ts="brush")
        tile_roof(b,[0,2.005,.027],1.14,.638,.218,.054,T_TILES,lift=.048,finials=False)
        b.barrier(0,0,1.119,.613)
    inner_halls(b)


def gate_garden(b):
    # A strip of fitted grey flagstone runs through the open timber doors.
    ground=rect(-186,-175,181,184)
    aperture=rect(-3.701,2.954,-2.119,4.592)
    b.polygon(ground.difference(aperture),-.042,"b8aa91",GRAVEL)
    b.polygon(rect(-9.398,9.111,9.415,33.745),-.017,"c6ba9d",GRAVEL)
    b.polygon(rect(-45.55,41.672,42.265,49.418),-.013,"7e7e7d",SLATE)
    for sx in TWO:
        b.box([0,-.005,45.539+sx*3.151],[72,.003,.091],"f5eeda",SLATE)
        for zz in [32.858,39.548]:
            b.box([sx*1.522,.055,zz],[.267,.153,.266],"81786a",GRANITE,bevel=.013)
    stone_field(b,0.,27.539,2.687,28.426,0.,4,39,"aea699")
    for s in TWO:
        stone_field(b,1.488*s,27.536,.289,28.433,.003,1,34,"837a6b")
    stone_field(b,0.,13.795,5.015,1.358,.009,7,2,"aca18e")
    for s in TWO:
        stone_field(b,3.715*s,17.793,4.062,1.291,.007,6,2,"a39981")
        with b.at([s*12.733,-.154,41.747],-.115):
            house(b,O,8.617,8.882,2,"tea" if s<0 else "sumi",2,3)
        with b.at([s*4.453,-.184,50.122],pi):
            house(b,O,8.872,8.34,2,"merchant" if s==1 else "tea",1,3)
        mudwall(b,[s*11.06,13.923],[s*12.854,-6.493],1.92,"b09b7a",False,True,face=-s)
        for j in range(8):
            x=s*U(5.688,8.615);z=U(16.984,28.549)
            hedge(b,[x,.252,z],[U(1.058,1.522),U(.58,1.129),U(.796,1.338)],quality=.98)
        for x,z,w,h in [(6.72,25.589,3.988,4.725),(7.496,17.922,4.261,6.774),
                         (6.642,30.806,4.652,2.731)]:
            q=Point(x*s,z).buffer(1.0)
            b.polygon(affinity.scale(q,xfact=w/2,yfact=h/2),.009,"8b9f4a",MOSS)
            for t in np.arange(0,tau,.298):
                rock(b,[s*x+sin(t)*w*.493,.035,z+cos(t)*h*.501],
                     [.394,.243,.268],"928576",a=t+U(-.1,.1),moss=.49,detail=.85)
        for i in range(107):
            x=s*U(4.931,8.894);z=U(15.263,32.239)
            grass(b,[x,-.019,z],(.224,.244),18,c=choose(["8baa52","99ae5f","888f38"]),h=U(.095,.203))
        for zz in [23.913,29.212]:
            pathlamp(b,[s*3.444,.016,zz],.827)
            b.barrier(s*3.444,zz,.511,.497)
        toro(b,[s*3.889,.019,20.348],1.861)
        b.walk(rect(1.161 if s>0 else -4.612,15.165,4.612 if s>0 else -1.161,25.961))
    for x,z,h,r in [(-6.541,18.256,8.367,4.517),(8.691,13.881,11.594,4.251),(-6.185,28.376,9.624,4.22),
                    (6.383,28.023,8.09,3.84),(13.051,7.557,10.91,4.051),(-13.421,10.671,9.116,4.121)]:
        if x<0:
            bush_tree(b,[x,.003,z],h,kind=CHERRY if z<20 else MAPLE,quality=1.289)
        else:
            pine(b,[x,.001,z],h,r,1.483,bend=.138)
    for i in range(41):
        x=U(16.331,31.122);z=U(-19.22,31.884)
        bush_tree(b,[x,-.287,z],U(6.388,14.819),kind=MAPLE if i%3 else LEAF,quality=.882)
    for i in range(30):
        x=U(-28.114,6.022);z=U(-28.612,-17.641)
        bush_tree(b,[x,-.071,z],U(8.054,13.237),kind=LEAF if i%3 else CHERRY,quality=.709)
    b.walk(rect(-4.55,33.333,4.521,41.438))
    b.walk(rect(-1.217,28.934,1.21,33.536))
    b.walk(rect(-2.771,13.297,2.773,29.103))
    b.walk(rect(-6.342,15.189,-1.489,17.193))
    backdrop(b,"area_myoryuji",rect(-26.341,-12.699,20.365,58.611),157,True,-.053)


def myoryuji():
    b=location("myoryuji","正久山 妙立寺",[-1.636,25.531,-.088,.246,0],shadow=[0,11.12,32.487],
               fov=43,mist=.001865,far=215,ambient=(1.037,.953,.844))
    b.metadata.update(sounds={"wild":.116,"tree":[[-6.54,4,18.26],[8.69,5,13.88]]})
    outer_gate(b)
    gate_garden(b)
    moya(b)
    votives(b,[-5.397,0,14.257],.318)
    b.light([-4.581,2.026,15.177],4.176,"ffddaa",1.272)
    points(b,gate=[.248,39.271,.038,.124,0],courtyard=[-1.51,22.628,-.107,.272,0],
           ema=[-4.692,16.536,.297,-.098,0],door=[-.36,17.46,-.024,.23,0],
           hatch=[-2.343,5.427,.317,-.754,T_FLOOR],stairs=[3.427,4.483,.01,.123,T_FLOOR],
           hall=[-.364,6.802,.236,-.063,T_FLOOR],upper=[3.251,-2.871,-.034,-.158,T_UP],
           altar=[-2.632,-.565,.021,-.046,T_FLOOR],shoji=[5.73,-3.838,.678,-.094,T_UP])
    route=[[0,38],[0,15],[0,3.1],[3.38,3.1],[3.38,-5]]
    b.metadata["routes"]=[[0,route,T_UP],[T_UP,list(reversed(route)),0],
                          [0,[[0,26.1],[0,16.6],[-4.692,16.536]],0],
                          [T_FLOOR,[[0,4.63],[0,5.4],[-2.343,5.427],[-4.46,5.45],[-4.46,.055],[-2.632,-.565]],T_FLOOR]]
    return b
