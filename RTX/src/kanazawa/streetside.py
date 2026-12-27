"""Street walks and the two large shops. Neighbourhood coordinates are local metres."""
from food import *
from urban import backdrop,geography,streetlight,curb,zebra
from machiya import facade,ashlar

LOAM="c8a266"


def service_lane(b,start,end,w=4.561,col="948e87"):
    length=math.dist(start,end)
    az=atan2(end[0]-start[0],end[1]-start[1])
    with b.at([(start[0]+end[0])/2,0,(start[1]+end[1])/2],az):
        bed(b,0,0,w,length,col,SLATE,-.033)
        for s in TWO:
            b.box([s*(w*.5-.131),-.04,0],[.248,.064,length],"a8a098",GRANITE)


def western_shell(b,z,w,d,name,mode):
    # Both storefronts face east on the west side, along the same road axis.
    x0=-3.043;y=2.91
    b.walk(rect(x0-d+.181,z-w/2+.217,x0-.239,z+w/2-.217))
    b.walk(rect(x0-.528,z-.747,x0+.655,z+.747))
    shelter(b,x0-d/2,z,d+.162,w,y+.047)
    b.roof(x0+.334,z,.742,w)
    with b.at([x0,0,z],pi/2):
        paneled(b,0,-d/2,w,d,c="996641" if mode else "d0aa73")
        b.box([0,3.012,-d/2],[w,.214,d],"a27c52",WOOD)
        for s in TWO:
            with b.at([s*w/2,0,-d/2],-s*pi*.5):
                alcove(b,O,d,y,DARK,"e6d8bc")
            span=w*.5-.891
            x=s*(.898+span*.5)
            b.box([x,.241,0],[span,.489,.142],"644032",WOOD)
            screen(b,[x,1.375,0],span,1.781,DARK,"c5d1ce",.48,.539,True)
            if mode==0:lattice(b,[x,1.326,.081],span,1.817,"382723",.079,.053,.031,3)
            b.box([x,.461,.107],[span,.068,.221],"58382e",WOOD)
            b.box([s*.889,1.419,0],[.107,2.838,.184],DARK,WOOD)
        alcove(b,[0,0,-d],w,y,DARK,"d2b689")
        for x in np.linspace(-w/2,w/2,1+round(w/1.756)):
            b.box([x,1.385,.026],[.106,2.829,.166],"583627",WOOD) if abs(x)>.923 else None
        b.box([0,2.544,.011],[w,.726,.23],DARK,WOOD)
        b.box([0,4.187,-d/2-.157],[w,2.251,d-.205],"855641",WOOD)
        for j in range(round(w/.857)):
            num=round(w/.857)
            xx=(j-(num-1)/2)*w/num
            screen(b,[xx,4.136,-.161],w/num,1.691,DARK,"adada9",.231,.517,True)
            lattice(b,[xx,4.126,-.063],w/num,1.783,"805541",.071,.082,.029,3)
        b.box([0,3.174,.024],[w,.171,.213],DARK,WOOD)
        kawara(b,0,2.982,.029,w,.773,.266)
        gable(b,[0,5.29,-d/2],w,d,1.468,detail=True)
        if mode==1:
            noren(b,[0,2.277,.309],w*.867,.529,"333956","忍者武器ミュージアム",10)
            b.box([0,2.567,.143],[w*.833,.487,.068],DARK,WOOD)
            b.label([0,2.592,.201],w*.738,.399,name,IVORY,ts="brush")
        else:
            b.box([0,2.537,.144],[2.994,.571,.062],"392c24",WOOD)
            b.label([0,2.537,.187],2.29,.302,name,IVORY,ts="serif")
            bamboo_shade(b,[2.091,1.333,.223],2.022,1.793)
            b.box([2.0,.444,.68],[1.873,.054,.538],"cf222b",SILK,bevel=.018)
            for s in TWO:b.box([2+s*.738,.21,.669],[.084,.429,.488],SUMI,WOOD)
            b.barrier(2,.71,2.119,.805)
        for j in TWO:
            for zz in np.linspace(-1.741,-d+1.33,4):
                lightslot(b,[j*w*.241,y-.107,zz],.748,.489,"fff2dd")
        rainchain(b,w*.5-.091,2.682,.579)
        lamp(b,[-1.215,1.888,.395],.171,.647,"ffd38f","忍" if mode else "菓")


def blades(b,p,w):
    with b.at(p):
        b.box([0,1.214,-.102],[w,2.324,.163],"4b3424",WOOD)
        b.box([0,1.337,.001],[w-.158,1.903,.066],"ebdfbf",WASHI)
        for s in TWO:
            b.box([s*w*.462,1.212,.144],[.056,2.296,.22],WALNUT,WOOD)
            b.box([0,1.331+s*.966,.138],[w,.068,.31],DARK,WOOD)
        facing(b,[0,1.331,.29],w-.06,1.911,"cddce4")
        for i in range(6):
            y=.621+i*.294
            length=U(.672,1.13)
            for s in TWO:
                b.box([s*.364,y-.034,.084],[.023,.084,.189],"3e2d23",WOOD)
            b.rod([-length*.384,y,.137],[-length*.742,y,.137],.022,"292425",CLOTH,m=9,cap=True)
            for x in np.linspace(-length*.735,-length*.391,13):
                b.ring([x,y,.137],.023,.0026,"c4a971",ROPE,14,4,rz(pi/2))
            b.rod([-length*.424,y,.137],[-length*.407,y,.137],.06,"ad8545",BRASS,m=24,cap=True)
            q=[[x,y+.047*(x+.016)**2,.137]for x in np.linspace(-length*.412,length*.752,31)]
            b.tube(q,[.013]*29+[.012,.0007],"aaa39d",METAL,m=7)
            b.box([.001,y-.089,.126],[.192,.051,.009],IVORY,PAPER)
        litbar(b,0,2.232,.363,w-.086,.121)
        b.barrier(0,.111,w+.126,.741)


def ninjahall(b,z):
    western_shell(b,z,7.746,14.035,"忍者武器ミュージアム",1)
    with b.at([-3.043,0,z],pi/2):
        for s in TWO:
            with b.at([s*3.699,0,-5.052],-s*pi/2):
                for i in range(4):blades(b,[(i-1.5)*2.13,0,0],2.073)
            for j in range(2):
                x=s*1.711;zz=-2.431-j*3.346
                rectall(b,x,zz,1.765,1.347,0,.721,DARK,WOOD)
                b.box([x,.736,zz],[1.778,.034,1.356],"b59974",TATAMI)
                b.box([x,.946,zz],[1.769,.4,1.356],"dceaec",GLASS)
                for side in TWO:
                    for t in TWO:
                        b.box([x+side*.864,.94,zz+t*.648],[.027,.43,.027],"a48b57",BRASS)
                for i in range(4):
                    for l in range(3):
                        with b.at([x+(i-1.5)*.376,.76,zz+(l-1)*.362],U(0,tau)):
                            n=4+i;t=np.linspace(0,tau,2*n,endpoint=False)
                            r=np.tile([.138,.056],n)
                            poly=Polygon(np.stack([np.cos(t)*r,np.sin(t)*r],1))
                            b.slab(poly.difference(Point(0,0).buffer(.018)),.0,.009,"474441",METAL)
                            hoop(b,.018,.01,.0015,"d1cdc7",METAL,14)
        # Exhibition motif, straw targets visible from a public viewing rail.
        for i in [-1,0,1]:
            x=i*2.386
            b.box([x,1.214,-13.819],[2.227,2.467,.182],"787450",TATAMI)
            for j in range(17):
                b.box([x,1.192,-13.694+j*.061],[2.144,2.259 if j==0 else .083,.051],
                      C("a0966c")*U(.89,1.123),TATAMI)
            b.box([x,1.092,-12.713],[1.047,2.21,.21],"b5946e",TATAMI,rx(-.085))
            for j,r in enumerate([.396,.341,.29,.237,.182,.132,.073]):
                b.rod([x,1.445,-12.651+j*.003],[x,1.445,-12.616+j*.003],
                      r,IVORY if j%2 else "2b2824",PAPER,m=39,cap=True)
            b.box([x-1.171,1.352,-11.961],[.157,2.815,3.873],WALNUT,WOOD)
        b.barrier(0,-11.705,7.617,4.383)
        rail(b,[-3.631,0,-9.781],[3.641,0,-9.781],.897,1.298,"83613a","916646",True)
        b.box([0,2.564,-9.781],[2.216,.521,.066],"5e3a2c",WOOD)
        b.label([0,2.577,-9.741],1.761,.296,"手裏剣体験",IVORY,ts="brush")
        b.box([-2.458,1.37,-.426],[1.732,2.598,.139],"dfcd9f",WASHI)
        b.label([-2.44,1.311,-.514],1.266,1.456,"忍",SUMI,pi,ts="brush")
        b.barrier(-2.45,-.442,1.833,.278)


def monaka(b,p,green=True):
    with b.at(p):
        plate(b,O,.112,.026,"f0e1b9")
        for j in [0,1]:
            with b.at([0,.023+j*.061,.04-j*.077],rx(-1.006*j)):
                b.rod([0,-.006,0],[0,.009,0],.069,"d8ab6f",PASTE,m=24,cap=True)
                for i in range(21):
                    with b.at(O,i*tau/21):
                        b.ellipsoid([0,.01,.051],[.009,.006,.019],"f3cf95",PASTE,7,4)
        for i in TWO:
            b.ellipsoid([i*.031,.058,.018],[.037,.042,.04],"738a3a" if i<0 and green else "f1dcb1" if i<0 else "723938",
                        PASTE,15,9,irreg=.083)
        for j in range(38):
            b.ellipsoid([U(.013,.054),U(.083,.094),U(.003,.043)],[.0058,.005,.0041],
                        C("643135")*U(.792,1.156),FOOD,7,4,U(0,tau))


def kawamura(b,z):
    western_shell(b,z,6.583,12.436,"甘納豆かわむら",0)
    with b.at([-3.043,0,z],pi/2):
        for s in TWO:
            giftwall(b,[s*2.721,.114,-4.051],-s*pi/2,6.388,6,"gift","694734")
            bamboo_shade(b,[s*1.444,1.411,-12.232],2.677,2.284)
            x=s*1.766
            diner(b,[x,0,-9.611],1.559,1.211,"ac7751")
            for i in TWO:
                monaka(b,[x+i*.361,.748,-9.546],i==1)
                matcha(b,[x+i*.363,.751,-9.907],"6a4032")
            ceiling_lamp(b,[x,2.818,-9.77],.222,.743,"ffd184")
        rectall(b,0,-4.934,1.984,3.317,0,.708,"865039",WOOD)
        for j in range(9):
            for i in range(4):
                x=(i-1.5)*.478;u=-4.943+(j-4)*.357
                with b.at([x,.715,u]):
                    tray(b,O,.417,.316,"70412e",WOOD)
                    for n in range(3):
                        b.box([(n-1)*.123,.042,0],[.117,.042,.267],
                              choose(["b28667","bd634c","a18e4f","708a55","a34e50"]),PAPER,bevel=.017)
                        b.box([(n-1)*.123,.064,.0],[.055,.001,.186],IVORY,WASHI)
                    b.box([0,.09,.155],[.185,.069,.012],"ebd7ad",PAPER)
                    b.label([0,.087,.166],.143,.049,["丹波黒","ひよこ豆","大納言","金時豆"][i])
        for i in TWO:
            menu(b,[.257*i,.722,-3.502],words="甘納豆")


def nishi():
    b=location("nishi","にし茶屋街",[1.422,14.44,.16,-.014,0],fov=54,shadow=[0,0,81],far=343)
    b.metadata.update(sounds={'wild':.221,'shop':[[-5,1.4,40.13],[-5,1,-38.43]],'transit':[[0,0,-61]]})
    b.walk(rect(-2.754,-54.327,2.801,51.19))
    bed(b,0,0,555,565,"8d897f",GRAVEL,-.162)
    paver(b,0,-2.687,6.358,123.443,step=.731,c="bdafa1")
    for s in TWO:
        for z in np.arange(-61,54,.553):
            b.box([s*2.476,-.002,z],[.284,.039,.544],"a19588",GRANITE)
            b.box([s*2.476,.019,z],[.027,.006,.088],"63544f",METAL)
        for z in [-44.44,-35.344,-1.618,18.441,39.846]:
            if s<0 and z>39:continue
            for x in range(18):b.box([s*2.477,.029,z+x*.02],[.24,.016,.009],"514d45",METAL)
    # Measured frontage intervals from the west row.
    west=[(-48.334,-42.441),(-34.695,-28.138),(-28.138,-22.979),(-22.979,-14.559),
          (-11.084,-2.012),(-2.012,3.768),(3.768,11.49),(11.49,16.823),(16.823,24.44),(24.44,29.599),(29.599,37.17)]
    east=[(-42.601,-35.714),(-35.714,-27.108),(-27.108,-17.142),(-17.142,-11.192),
          (-11.192,-5.486),(-5.486,-.438),(-.438,3.886),(3.886,9.251),(9.251,15.604),
          (15.604,22.907),(22.907,27.841),(27.841,38.751),(38.751,46.732)]
    for s,row in [(-1,west),(1,east)]:
        for i,(l,r) in enumerate(row):
            x=(l+r)*.5
            with b.at([s*U(3.077,3.318),-.006,x],-s*pi/2):
                kind=choose(["sumi","tea","choco","ginger","amber","faded","stone"])
                title="西茶屋資料館" if s==1 and i==11 else "にし" if s==1 and i==3 else ""
                house(b,O,r-l,U(10.364,14.833),2,kind,0,i%6,title,flowers=1)
                if i%4==0:
                    b.box([0,.34,.568],[2.358,.091,.552],"ae2d29" if i%8==0 else WALNUT,WOOD)
                    for j in TWO:b.box([j*.977,.148,.583],[.094,.325,.496],DARK,WOOD)
                    b.barrier(0,.607,2.576,.841)
                if i%4==2:
                    signlamp(b,[.217*(r-l),1.596,.334],"茶屋")
            b.roof(s*2.676,x,.819,r-l)
            if i%3==1:
                b.barrier(s*2.72,x+.36*(r-l),.754,.756)
        service_lane(b,[s*3.171,-60.446],[s*62.662,-60.457],10.996)
        service_lane(b,[s*3.171,47.551],[s*69.448,51.291],4.34)
        for z in [-49.851,1.681,27.917,48.074]:
            with b.at([s*2.316,0,z],-s*pi*.5):
                streetlight(b,O,0,4.217)
                b.barrier(0,0,.583,.531)
        for j in range(6):
            bush_tree(b,[s*U(4.062,19.271),-.126,U(-53.928,-49.118)],U(4.329,8.374),kind=MAPLE,quality=.7)
    ninjahall(b,-38.568)
    kawamura(b,40.472)
    service_lane(b,[-3.194,-12.839],[-31.483,-12.922],3.491)
    b.walk(rect(-15.311,-14.346,-2.403,-11.234),-.033)
    for j in range(5):
        x=-11.316+j*5.667
        house(b,[x,-.059,-66.971],5.615,9.469,2,"honey" if j%2 else "choco",1,j,flowers=1)
        with b.at([x,-.042,56.913],pi):house(b,O,5.623,9.132,2,"sumi" if j%2 else "amber",1,j)
    zebra(b,0,-60.425,n=11)
    backdrop(b,"area_nishi",rect(-17.669,-73.141,18.923,64.115),199,True)
    points(b,museum=[1.381,-35.583,1.033,.033,0],hall=[-6.19,-38.611,pi/2,-.083,0],
           target=[-11.522,-38.679,pi/2,-.077,0],shop=[1.212,41.634,1.313,.023,0],
           matcha=[-11.452,38.354,1.566,-.653,0],street=[-.443,-26.261,3.053,.019,0])
    b.metadata["followShadow"]=True
    b.metadata["routes"]=[[0,[[-10.418,-38.568],[0,-38.568],[0,40.472],[-5.343,40.472]],0]]
    return b


def mudwall(b,p,q,h=2.015,c="cca666",mats=True,tile=True,face=1):
    """A plaster wall between end points with winter-only woven komo."""
    length=math.dist(p,q)
    yaw=atan2(p[1]-q[1],q[0]-p[0])+(pi if face<0 else 0)
    with b.at([(p[0]+q[0])/2,0,(p[1]+q[1])/2],yaw):
        b.box([0,h*.47,0],[length+.063,h,.344],c,60)
        ashlar(b,0,0,.007,length+.011,.314,"877d70",GRANITE,w=.53,depth=.423)
        b.box([0,h-.04,0],[length+.063,.117,.416],"815138",WOOD)
        if tile:
            for a in [0,pi]:
                with b.at(O,a):kawara(b,0,h+.226,0,length+.057,.361,.147,near=False)
            b.rod([-length/2-.057,h+.221,0],[length/2+.057,h+.221,0],.095,"4c4a4a",GLAZE,m=14,cap=True)
        if not mats:return
        with b.at(group="winter"):
            count=max(1,round(length/.978))
            for i in range(count):
                x=length*((i+.5)/count-.5)
                w=length/count
                b.box([x,.929,.202],[w-.009,1.351,.048],C("bb975f")*U(.89,1.137),TATAMI)
                for j in np.arange(-w/2+.013,w/2,.023):
                    a=x+j
                    b.rod([a+U(-.009,.009),U(.216,.313),.239],[a,U(1.569,1.651),.239],.0115,
                          C("c2a269")*U(.865,1.131),ROPE,m=4)
            for y in [.411,.867,1.443]:
                b.rod([-length*.5,y,.27],[length*.5,y,.27],.016,"946536",WOOD,m=6)
                for x in np.linspace(-length*.489,length*.489,max(2,int(length/.626))):
                    for s in TWO:
                        b.rod([x+s*.022,y-.037,.239],[x-s*.022,y+.038,.281],.0041,"684128",ROPE,m=5)


def rubble(b,p,q,low,high,c="908983",size=.489,detail=1.):
    """Course stones with trapezoidal faces and broken arrises. Exterior on the local +Z side."""
    mid=(np.array(p)+q)*.5
    length=max(.101,math.dist(p,q))
    angle=atan2(p[1]-q[1],q[0]-p[0])
    with b.at([mid[0],low,mid[1]],angle):
        h=high-low;parts=max(1,round(h/size));r=h/parts
        b.box([0,h*.5,-.127],[length+.049,h,.246],"514e46",STONE)
        for j in range(parts):
            n=max(1,round(length/r/U(1.442,1.963)))
            x0=-length/2;size1=length/n
            for i in range(n):
                x1=length/2 if i==n-1 else x0+size1*U(.921,1.089)
                w=x1-x0;a=(x1+x0)*.5
                depth=U(.033,.122)
                u=np.array([[-.477,-.221],[-.316,-.473],[.247,-.493],[.49,-.327],[.484,.226],[.299,.427],[-.316,.486],[-.478,.261],[-.477,-.221]])
                u+=np.random.uniform(-.042,.042,size=u.shape);u[-1]=u[0]
                v=np.stack([w*u[:,0],r*u[:,1],u[:,0]*0],1)
                base=V(a,(j+.501)*r,0)
                b.grid([base+v+[0,0,-.131],base+v+[0,0,.012],base+v*.919+[0,0,depth],
                        base+v*.723+[0,0,depth+.012],base+v*0+[0,0,depth+.038]],
                       col(C(c)*U(.688,1.113),"6c763a",U(0,.333)*(1-j/parts)),GRANITE,
                       shade=np.repeat([.61,.878,.986,1.028,1.037],len(v)))
                x0=x1


def nagamachi():
    b=location("nagamachi","長町武家屋敷跡",[-1.658,9.892,-.366,.028,0],fov=52,shadow=[0,0,84],far=344)
    b.metadata.update(water=-1.191,waterTint=[.132,.277,.233],sounds={'wild':.331,'tree':[[6,2,-7],[-3,2,12]],'water':[[1,-1,0],[10,-1,20]]})
    data=geography("area_nagamachi")
    canal=max([floorplan(r) for r in data['water']],key=lambda s:s.area)
    def bounds(z):
        t=canal.intersection(LineString([[-96,z],[83,z]]))
        return t.bounds[0],t.bounds[2]
    def at(z,side,off=0):return bounds(z)[int(side>0)]+side*off
    def way(zs,side,off):return [(at(z,side,off),z) for z in zs]
    back=rect(-258,-235,277,241).difference(canal)
    b.polygon(back,-.104,"89816d",GRAVEL)
    b.polygon(canal,-1.191,"537476",STREAM)
    b.polygon(canal,-1.676,"47443c",GRAVEL)
    zs=list(np.arange(-77,84,2))
    west=Polygon(way(zs,-1,.035)+way(zs,-1,5.237)[::-1]).buffer(.0)
    walk=Polygon(way(zs[6:-5],-1,.395)+way(zs[6:-5],-1,4.73)[::-1]).buffer(.0)
    b.walk(walk)
    b.polygon(west,-.008,"82786e",SLATE)
    # Paving slabs clipped at each bend along the left bank.
    for i,(a,d) in enumerate(zip(zs,zs[1:])):
        for s in TWO:
            p=(at(a,s),a);q=(at(d,s),d)
            if s>0:p,q=q,p
            rubble(b,p,q,-1.556,.054,"81807b",.391)
            b.beam([p[0],.032,p[1]],[q[0],.032,q[1]],.297,.118,"afa596",GRANITE,Y)
        for _ in range(32):rnd()
    # Join the bend vertices, with the same continuous course coordinates along the bank.
    bank=np.asarray([at(z,-1) for z in zs])
    v,u=np.meshgrid(np.arange(4*len(bank)-3)*.25,np.arange(9),indexing='ij')
    dx=np.interp(v,np.arange(len(bank)),bank)
    b.grid(np.stack([dx-5.216+.65*u,0*u,zs[0]+2*v],-1),"aca090",FLAGSTONE,
           uv=np.stack((u,4*v),-1),n=Y)
    bridges=[-69.96,.097,59.871]
    for i,z in enumerate(bridges):
        l,r=bounds(z);x=(l+r)*.5;w=r-l+3.586
        bed(b,x,z,w,5.378,"a59586",GRANITE,.009,.37)
        b.walk(rect(l-1.721,z-2.259,r+1.621,z+2.259))
        for s in TWO:
            with b.at([x,.0,z+s*2.552]):
                for t in TWO:
                    x1=t*(w*.5-.182)
                    b.box([x1,.427,0],[.315,.917,.333],"6b5347",WOOD,bevel=.019)
                    b.box([x1,.934,0],[.284,.105,.301],"83715d",WOOD,bevel=.015)
                    b.rod([x1,.984,0],[x1,1.02,0],.127,"8f7b59",BRASS,m=14,cap=True)
                for y in [.184,.481,.821]:
                    b.box([0,y,0],[w-.063,.101,.093],"5c463c",WOOD,bevel=.012)
                for xx in np.linspace(-w*.425,w*.425,max(4,int(w/.842))):
                    b.box([xx,.467,0],[.071,.796,.078],"785541",WOOD)
        for t in TWO:
            length=34.391 if i==1 else 17.261
            x1=(l-3.479 if t<0 else r+1.449)
            x2=x1+t*length
            paver(b,(x1+x2)*.5,z,length+.12,5.241,-.013,.631,"b4a997")
            b.walk(rect(min(x1,x2),z-2.201,max(x1,x2),z+2.206))
            for j in TWO:
                p=(x1,z+2.813*j);q=(x2,z+2.813*j)
                if t<0:p=(x1-2.11,z+2.813*j)
                mudwall(b,p,q,face=-t*j)
                for k in range(3):
                    px=x1+t*U(6.302,length+2.51)
                    pine(b,[px,-.071,z+6.368*j],U(4.865,8.242),detail=.779)
            b.walk(rect(min(x1,x2)-.046,z-1.923,max(x1,x2)+.091,z+1.923))
            with b.at([x2+t*1.733,-.05,z],-t*pi/2):
                house(b,O,10.472,10.267,2,"choco",0,2,flowers=1)
    for s in TWO:
        off=.393 if s>0 else 5.23
        for a,d in [(-77.22,-73.149),(-66.738,-2.732),(3.062,56.855),(62.874,82.222)]:
            cuts=np.linspace(a,d,max(2,round((d-a)/5.887)+1))
            for i in range(len(cuts)-1):
                z0=cuts[i];z1=cuts[i+1]
                p=(at(z0,s,off),z0);q=(at(z1,s,off),z1)
                # Boundary wall, garden gates and small projecting rooflines.
                if s==-1 and (i%5==3):
                    x=(p[0]+q[0])/2;z=(z0+z1)*.5
                    with b.at([x,0,z],atan2(q[1]-p[1],p[0]-q[0])):
                        u=math.dist(p,q)
                        b.box([0,1.114,0],[u+.372,2.228,.292],DARK,WOOD)
                        for j in TWO:
                            b.box([j*1.448,1.192,.011],[.239,2.374,.415],"673c2b",WOOD)
                            b.box([j*.669,1.028,.174],[1.311,2.056,.042],"845239",WOOD)
                            b.box([j*.134,1.073,.237],[.164,.443,.046],"3c3735",METAL)
                            b.ring([j*.134,1.046,.281],.056,.011,"96784e",BRASS,21,6,rx(pi/2))
                        lattice(b,[0,2.194,0],u,.361,DARK,.057,.063,.024,2)
                        gable(b,[0,2.176,0],u+.283,1.522,.493)
                        sconce(b,[1.621,1.661,.267],.391)
                else:mudwall(b,p,q,h=1.863 if s==1 else 2.037,face=s)
                x=(p[0]+q[0])/2;z=(p[1]+q[1])/2
                if i%2==0:
                    with b.at([x+s*6.186,-.028,z],-s*pi/2):
                        house(b,O,9.114,9.951,1 if i%6 else 2,"sumi",1,i%5)
                if i%3:pine(b,[x+2.912*s,-.082,z],U(5.384,8.724),detail=.871)
                else:bush_tree(b,[x+1.962*s,-.12,z],U(4.732,6.557),kind=MAPLE,quality=1.186)
    for z in [-52.133,-31.418,-7.395,9.134,23.138,38.463,66.741]:
        x=at(z,-1,.647)
        bed(b,x,z,1.041,1.014,"776b5d",GRAVEL,.024)
        bush_tree(b,[x,-.081,z],U(4.869,7.791),w=1.672,kind=LEAF,quality=1.187,bend=.331)
        b.barrier(x,z,1.143,1.122)
    for j in range(5):
        z=-51.116+j*23.772
        x=at(z,-1,4.38)
        pathlamp(b,[x,0,z],.932)
        b.barrier(x,z,.563,.541)
    for z in [-12,4,26]:
        for j in range(22):
            x=U(*bounds(z))
            rock(b,[x,-1.259,z+U(-.617,.609)],[U(.113,.329),U(.147,.398),.264],c="707268",moss=.311)
    for i in range(23):
        z=U(-74.965,75.282)
        x=at(z,1,18.491)
        bush_tree(b,[x,-.012,z],U(6.31,11.21),quality=.738)
    hide=west.union(canal).buffer(13).union(rect(-40,-7,43,7))
    backdrop(b,"area_nagamachi",hide,199,True)
    points(b,bridge=[3.445,.973,.024,-.116,0],south=[1.651,1.234,-2.764,-.21,0],winter=[-4.737,-8.591,.211,.021,0],
           corner=[12.215,40.306,.397,-.051,0],gate=[-.31,12.458,.936,.025,0],alley=[-13.564,-.484,-1.459,.039,0])
    b.metadata["followShadow"]=True
    b.metadata["routes"]=[[0,[[at(i,-1,2.845),i] for i in range(-61,65)],0],[0,[[-32,0],[37,0]],0]]
    return b


def disc(b,p,r,d,c,k=METAL,m=36):
    """Front-facing circular inset or dial."""
    p=A(p)
    b.rod(p-Z*d,p,r,c,k,m=m,cap=True)


def _tate_wire(b,a,d):
    """Closed rectangular wire in local XY. Use matching miter sections on
    the first and last ring, so no edge turns into a spike at the seam."""
    corners=A([[-1,-1,0],[1,-1,0],[1,1,0],[-1,1,0],[-1,-1,0]],dtype=float)
    path=corners*V(a,d,0)
    phase=np.linspace(0,tau,6)[None,:,None]
    side=corners[:,None]*np.cos(phase)
    axial=Z*np.sin(phase)
    p=path[:,None]+.004*(side+axial)
    n=norm(side/math.sqrt(2)+axial)
    distance=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
    uv=np.stack(np.meshgrid(phase.ravel()*.004,distance),axis=-1)
    b.grid(p,"726d67",METAL,uv=uv,n=n)


def bicycle(b,p,a=0,frame="535356",basket=True):
    """Small city bicycle, with a separate front basket and rear rack."""
    with b.at(p,a):
        for x in [-.535,.535]:
            ctr=V(x,.331,0)
            for r,t,c in [(.315,.017,"2d272a"),(.294,.009,"aaa9a3"),(.281,.006,"858589")]:
                b.ring(ctr,r,t,c,METAL,40,6,rx(.5*pi))
            b.rod(ctr-.059*Z,ctr+.059*Z,.032,"b6b5b2",m=14,cap=True)
            for t in np.linspace(0,tau,34,endpoint=False):
                b.rod(ctr+Z*.033*cos(t*17),ctr+V(.294*cos(t+.101),.294*sin(t+.101),0),.0023,"bab7b2",m=4)
            b.tube([[x+.342*cos(t),.331+.342*sin(t),0] for t in np.linspace(.361,2.714,32)],
                   .017,"998e89",METAL,m=7)
        for s in TWO:
            f=Z*.045*s
            for u,v in [([-.535,.335,0],[-.182,.729,0]),([-.535,.333,0],[-.047,.281,0]),
                        ([.535,.333,0],[.366,.811,0]),([-.534,.334,0],[-.724,.749,0])]:
                b.rod(u+f,v+f,.011,frame,m=8)
        for u,v,r in [([-.214,.858,0],[-.047,.281,0],.021),([.495,.426,0],[.309,.971,0],.02),
                       ([-.138,.613,0],[.387,.745,0],.018),([-.047,.281,0],[.401,.671,0],.026)]:
            b.rod(u,v,r,frame,m=10)
        b.ellipsoid([-.195,.854,0],[.14,.036,.093],"3c3230",URUSHI,m=18,n=8)
        b.rod([.31,.972,0],[.375,1.027,0],.019,"bebbbc",m=9)
        b.tube([[.234,1.027,-.265],[.338,1.012,-.205],[.375,1.027,0],[.338,1.012,.205],[.234,1.027,.265]],
               .017,"bcb9b5",METAL,m=9)
        for s in TWO:
            b.rod([.207,1.027,.275*s],[.322,1.016,.226*s],.023,"312726",m=9,cap=True)
            b.rod([-.047,.281,.062*s],[-.047+s*.12,.281-s*.12,.073*s],.012,"aba8a4",m=8)
            b.box([-.047+s*.12,.281-s*.12,.119*s],[.071,.027,.14],"393438",METAL)
        disc(b,[-.047,.281,.064],.087,.045,"7e7773")
        b.box([-.584,.746,0],[.364,.026,.166],"8c8886",METAL)
        b.rod([-.213,.271,0],[-.378,.013,.121],.008,"655e57")
        if basket:
            for j in range(5):
                f=j/4
                with b.at([.598,.731+.246*f,0],rx(.5*pi)):
                    a=.119+.042*f;d=.137+.031*f
                    if b.key=="tatemachi":_tate_wire(b,a,d)
                    else:b.tube([[-a,-d,0],[a,-d,0],[a,d,0],[-a,d,0],[-a,-d,0]],.004,"726d67",METAL,m=5)
            for s in TWO:
                for i in np.linspace(-1,1,7):
                    for j in range(2):
                        b.rod([.598+.119*(s if j else i),.731,.137*(i if j else s)],
                              [.598+.161*(s if j else i),.977,.168*(i if j else s)],.0034,"645f5d",m=4)
        b.barrier(0,0,1.89,.813)


def watch(b,p,r,navy="28252a",trim="beb7a4",detailed=False):
    with b.at(p):
        disc(b,[0,0,0],r,.092*r,"25252a",m=64)
        b.ring([0,0,.025*r],.943*r,.048*r,trim,METAL,72,10,rx(pi/2))
        disc(b,[0,0,.023*r],.875*r,.051*r,navy,URUSHI,64)
        for i in range(60 if detailed else 12):
            h=i%5==0 or not detailed
            a=i*pi/(30 if detailed else 6)
            with b.at(O,rz(a)):b.box([0,(.772 if h else .805)*r,.031*r],[r*(.04 if h else .01),(.117 if h else .044)*r,.018*r],IVORY,METAL)
        if detailed:
            for i in range(3):
                with b.at([.461*r*cos(-i*pi/2),.461*r*sin(-i*pi/2),.031*r]):
                    b.ring(O,.172*r,.009*r,trim,METAL,34,6,rx(pi/2))
                    for j in range(12):
                        with b.at(O,rz(j*pi/6)):
                            b.box([0,r*.153,r*.004],[r*.008,r*.022,.012],IVORY,METAL)
                    b.rod(O,[.071*r,.096*r,.013*r],.009*r,IVORY,m=6)
        for a,l,w,c in [(pi/3,.51,.072,trim),(-1.048,.728,.043,IVORY),(-2.648,.779,.012,"c95038")]:
            with b.at(O,rz(a)):b.box([0,r*l*.461,.063*r],[w*r,l*r,.018*r],c,METAL)
        disc(b,[0,0,.087*r],r*.062,.053*r,GILT,m=18)


def boutique(b,w):
    almond="d6b382";chassis="f3ede2"
    b.box([0,5.933,-6.784],[w,12.006,11.732],"b3aba4",PAVING)
    b.box([0,8.775,-.401],[w,4.545,1.115],"cdc8c3",SLATE)
    b.box([0,6.767,1.124],[w+.052,.416,3.844],IVORY,PAVING)
    span=(w-.36)/3
    for i in range(4):
        b.box([(i-1.5)*span,3.292,-.076],[.153,6.66,.296],chassis,METAL)
    for y in [4.54,5.936,6.555]:
        b.box([span*.5 if y==4.54 else 0,y,-.076],[w-span if y==4.54 else w,.107,.296],chassis,METAL)
    for j in range(3):
        x=span*(j-1)
        b.box([x,5.18,-.237],[span,2.859,.079],"829497",WINDOW)
        b.box([x,3.873,-.084],[span,1.185,.127],almond,METAL)
        b.box([x,2.994,-.554],[span,.215,1.14],"2f2624" if j else "e3d9ca",WOOD)
        for dx in [-.541,.541]:
            litbar(b,x+dx,6.537,1.341,.139,.142,h=.056)
        if j==1:
            b.label([0,4.034,-.005],1.773,.462,"W I N G","282326",ts="sans")
            b.label([0,3.564,-.005],1.623,.199,"K A N A Z A W A","272327",ts="sans")
            for s in TWO:
                with b.at([s*span*.257,0,-.363]):
                    for a in range(11):
                        b.box([(span*.497)*(a/11-.453),1.461,0],[span*.043,2.923,.096],C("93583e")*U(.84,1.03),WOOD)
                    b.tube([[-s*span*.231,1.788,0],[-s*span*.196,1.693,.111],[-s*span*.17,1.479,.147],[-s*span*.175,1.038,.107],[-s*span*.205,.834,.046]],.02,"bea275",BRASS,m=10)
            continue
        b.box([x,1.467,-.859],[span-.11,2.934,.09],("f8d897" if j==0 else "4e4640"),SHOJI)
        b.box([x,.249,-.415],[span-.16,.482,.893],"323136" if j else "e4d9cc",STONE)
        for i in range(3):
            wx=x+(i-1)*.584
            h=1.081 if i!=1 else 1.435
            b.box([wx,h*.5,-.473],[.45,h,.427],"f2debf",WASHI,bevel=.017)
            _tate_casing(b,wx,h,"eed9b5" if j else "957963")
            watch(b,[wx,h+.135,-.236],.098,"213841" if i%2 else "631d21")
            litbar(b,wx,2.887,-.375,.157,.237,h=.059)
        facing(b,[x,1.628,-.078],span-.14,2.57,"cbdce2")
        if j==0:
            b.box([x,4.477,-.009],[span-.175,3.045,.039],"26282d",SLATE)
            for s in TWO:b.box([x+s*.145,4.633,.021],[.382,2.725,.034],"202122",WOOD)
            watch(b,[x,4.621,.066],min(span*.397,1.076),"24252e","686768",True)
    b.light([-span,1.526,.516],3.733,"ffd984",1.61)
    for i in range(2):
        x=-4.277+(i-1)*.916
        w1=.913
        b.box([x,.773,1.079],[w1,1.536,.672],"bdaaa4",METAL,bevel=.021)
        for j in range(13):
            b.box([x,.852+j*.04,1.425],[.737,.017,.053],"99887e",METAL,rx(.2))
        b.barrier(x,1.079,w1+.162,.903)
    b.rod([-1.94,0,1.869],[-1.94,3.739,1.869],.043,"c2bdb6",m=12)
    for i,y in enumerate([2.61,3.239]):
        with b.at([-1.94,y,1.869],-.48):
            disc(b,[0,0,.073],.289,.083,"c13e39")
            disc(b,[0,0,.08],.237,.013,"304c8b" if not i else "f1ebdf")
            b.box([0,0,.09],[.477,.047,.017],"c6323a",METAL,rz(-.63))
            if i:b.label([0,.037,.092],.253,.112,"10","254169",ts="sans")
    b.barrier(-1.94,1.869,.475,.448)
    bicycle(b,[-5.965,0,1.915],-.09,"353235")
    _tate_rack(b,[-5.965,0,1.915],-.09)


# The public street stays 430 m long. The visible retail depth is the recess
# between the glass and the structural wall, not a second walkable interior.
_CLOTHING=("洋服","SELECT","古着","日々","帽子")
_CAFE=("珈琲","茶房","珈琲と焼菓子","喫茶","CAFE","茶舗","DINER","PATISSERIE")
_BRONZE="bf965d"
_FELT="3e393d"
_DYE=("928782","456c76","63566a","b87e61","cead72","d3c9ac","3e4955","425e55")


def _draped(b,profile,c,phase=0,folds=5,m=14):
    # Horizontal sections describe half-width, depth, seam bias and fullness.
    t=np.linspace(0,tau,m+1)
    rows=[]
    for h,w,d,shift,amount in profile:
        pleats=1+amount*np.sin(folds*t+phase+h*.72)
        rows.append(np.stack([w*pleats*np.cos(t),h+amount*.043*np.sin(3*t+phase),
                              shift+d*pleats*np.sin(t)],axis=1))
    pts=A(rows)
    uv=np.stack(np.meshgrid(np.linspace(0,1,m+1),[row[0] for row in profile]),-1)
    b.grid(pts,c,CLOTH,uv=uv,smoothx=True)


def _shop_hat(b,p,c,broad=False):
    with b.at(p):
        brim=.213 if broad else .164
        b.lathe(O,[(0,.084),(.018,brim),(.026,brim),(.037,.113),
                   (.109,.108),(.146,.071),(.149,.001)],c,CLOTH,m=16,scale=(1,.923))
        b.lathe(O,[(.047,.115),(.074,.113)],"603e36",CLOTH,m=16,scale=(1,.923))


def _dress_form(b,accent,phase,skirt):
    # Lacquered display dummy, on a weighted base and a telescopic fitting.
    b.lathe(O,[(0,.204),(.024,.204),(.042,.126),(.046,.027),(.979,.022)],_BRONZE,BRASS,m=16)
    b.lathe([0,.943,0],[(0,.148),(.245,.117),(.366,.134),(.452,.049),(.577,.056),(.61,.012)],
            "e0cbb2",WASHI,m=14,scale=(1,.707))
    _draped(b,[(.267,.301,.193,.01,.148),(.309,.298,.191,.013,.141),
               (.662,.209,.142,.003,.107),(.932,.149,.105,0,.036),
               (.971,.166,.107,0,.038)],"444452" if skirt else "8c735f",phase,m=20)
    _draped(b,[(.849,.192,.143,.014,.079),(.971,.161,.124,.006,.051),
               (1.184,.192,.146,.026,.023),(1.314,.238,.117,0,.021),
               (1.379,.176,.099,-.004,.016),(1.41,.079,.074,0,.003)],accent,phase,m=16)
    for s in TWO:
        b.tube([[s*.179,1.322,0],[s*.237,1.23,.011],[s*.274,1.058,.047],
                [s*.284,.941,.064]],[.078,.073,.063,.053],C(accent)*.946,CLOTH,m=9,cap=True)
        b.rod([s*.284,.956,.064],[s*.285,.922,.074],.057,IVORY,CLOTH,m=10)
        b.add([[s*.028,1.422,.071],[s*.126,1.363,.097],[s*.067,1.228,.172]],
              [[0,1,2]],"f4e6d1",CLOTH,Z)
    b.lathe([0,.976,.006],[(0,.164),(.054,.17)],"715242",WOOD,m=16,scale=(1,.801))
    b.box([0,1.005,.148],[.069,.047,.018],_BRONZE,BRASS)
    b.tube([[0,1.207,.178],[0,1.092,.153],[0,.994,.14]],.006,"e5d6c1",CLOTH,m=5)
    _shop_hat(b,[0,1.499,0],C(accent)*.687,skirt)


def _garment_rail(b,width,tones,rng):
    b.rod([-width*.44,2.208,-.479],[width*.44,2.208,-.479],.022,_BRONZE,BRASS,m=10,cap=True)
    for s in TWO:
        b.rod([s*width*.401,2.197,-.479],[s*width*.401,2.699,-.479],.016,_BRONZE,BRASS,m=7)
    for j in range(4):
        p=V(width*.191*(j-1.5),2.208,-.479)
        with b.at(p,1.122+rng.uniform(-.067,.067)):
            c=tones[j]
            b.tube([[.026,-.013,0],[.024,.021,0],[-.016,.026,0],[-.029,-.012,0],
                    [0,-.045,0],[0,-.105,0]],.007,_BRONZE,BRASS,m=5)
            b.tube([[-.224,-.184,0],[0,-.105,0],[.224,-.184,0]],.015,"b88558",WOOD,m=6)
            lo=rng.uniform(-1.246,-.788)
            _draped(b,[(lo,.246,.074,.021,.114),(lo+.035,.244,.072,.021,.101),
                       (-.496,.217,.071,.004,.076),(-.218,.243,.083,0,.042),
                       (-.153,.171,.056,0,.016),(-.125,.065,.033,0,.01)],c,j,3,10)
            for s in TWO:
                b.rod([s*.213,-.204,0],[s*.278,lo*.62,.046],.071,C(c)*.928,CLOTH,s=.044,m=6,cap=True)
            b.rod([-.021,lo+.014,.087],[.024,-.17,.064],.008,C(c)*.765,CLOTH,m=5)
    b.box([0,.484,-.536],[width*.815,.082,.471],"a08063",WOOD)
    for s in TWO:b.box([s*width*.338,.402,-.536],[.049,.123,.339],_BRONZE,METAL)


def _leather_bag(b,p,c,scale,shape):
    # A folded gusset, front flap, leather straps and a brass clasp.
    with b.at(p):
        w,h,d=.161*scale,(.179 if shape else .242)*scale,.079*scale
        def loop(u,v,y):
            return A([[-.79*u,y,-v],[.79*u,y,-v],[u,y,-.57*v],[u,y,.57*v],[.79*u,y,v],
                      [-.79*u,y,v],[-u,y,.57*v],[-u,y,-.57*v],[-.79*u,y,-v]])
        b.grid([loop(w*.863,d*.938,0),loop(w,d,h*.267),loop(w*.849,d*.753,h),
                loop(.001,.001,h-.018)],c,URUSHI,smoothx=True)
        b.box([0,h*.747,d*.873],[w*1.364,h*.452,.023],C(c)*1.14,URUSHI,a=rx(-.09))
        b.box([0,h*.522,d+.013],[.042,.04,.012],_BRONZE,BRASS)
        for s in TWO:
            b.tube([[s*w*.545,h*.93,.015],[s*w*.458,h+.054,.015],[s*w*.247,h+.089,.028],
                    [0,h+.091,.028]],.013,C(c)*.741,URUSHI,m=6)
            b.box([s*w*.522,h*.805,d*.975],[.021,h*.278,.014],C(c)*.695,URUSHI)


def _pottery(b,p,c,h,w,type_):
    # Inward-turned rim, recessed foot, and a glaze band. The form is also
    # used for tea cannisters and narrow-necked ceramics in the craft windows.
    lip,shoulder,neck=((.43,.876,.386),(.726,1.,.681),(.899,.923,.89))[type_%3]
    profile=[(0,w*.627),(.076*h,w*.705),(.354*h,w),(.639*h,w*shoulder),
             (.819*h,w*neck),(.95*h,w*lip),(h,w*lip),(.996*h,max(.007,w*lip-.011)),
             (.781*h,max(.004,w*neck-.013))]
    b.lathe(p,profile,c,GLAZE,m=12)
    if type_==2:
        b.rod(A(p)+Y*(h*.941),A(p)+Y*(h*1.029),w*.927,_BRONZE,BRASS,m=12,cap=True)


def _window_coffee(b,p,c,scale):
    with b.at(p):
        r=.088*scale
        b.lathe(O,[(0,r*.54),(.021,r*.674),(.075,r*.937),(.114,r),(.117,r*.919),(.083,r*.841)],
                c,PORCELAIN,m=14)
        b.rod([0,.093,0],[0,.098,0],r*.899,"65412d",GLAZE,m=14,cap=True)
        b.tube([(r*.91,.036,0),(r*1.36,.046,0),(r*1.46,.085,0),(r*1.28,.108,0),(r*.92,.097,0)],
               .011,c,PORCELAIN,m=6)


def _window_print(b,p,w,h,c,phase):
    # Small framed landscape assembled from curved paper cutouts.
    with b.at(p,rx(-.097)):
        b.box(O,[w,h,.044],"785b45",WOOD)
        b.box([0,0,.025],[w*.899,h*.93,.016],"f1e8d4",PAPER)
        b.box([0,0,.038],[w*.791,h*.788,.014],c,PAPER)
        for j in range(3):
            x=np.linspace(-.396*w,.396*w,11)
            y=h*(-.17+.078*j+.058*np.sin(x*9+phase)+.06*np.sin(x*17+phase*j))
            z=x*0+.056-.003*j
            b.grid([np.stack([x,y*0-.384*h,z],1),np.stack([x,y,z],1)],
                   ("506c66","75938a","b3b6a5")[j],PAPER,n=Z)
        disc(b,[w*.154,h*.17,.058],min(w,h)*.092,.008,"f9d493",PAPER,m=20)


def _tate_boot(b,c,short):
    # A shaped heel, stitched welt, rolled topline, and laced upper.
    foot=A([[-.138,0],[-.126,-.046],[-.061,-.054],[.012,-.051],[.081,-.06],
            [.138,-.049],[.163,-.021],[.167,.021],[.131,.053],[.061,.062],
            [-.016,.046],[-.087,.051],[-.129,.039],[-.138,0]])
    def ring(h,s,shift=0):
        return np.stack([foot[:,0]*s+shift,np.zeros(len(foot))+h,foot[:,1]*s],1)
    b.grid([ring(0,.966),ring(.021,1.021),ring(.032,.992)],"423c36",URUSHI,smoothx=True)
    b.grid([ring(.024,1.025),ring(.031,1.027)],"c89d6c",WOOD,smoothx=True)
    lift=.141 if short else .229
    q=ring(.061,.939)
    q[:,1]+=.049/(1+np.exp(32*foot[:,0]))
    collar=ring(lift,.403,-.062)
    collar[:,2]*=1.719
    collar[:,1]-=np.maximum(0,collar[:,0]+.059)*.326
    b.grid([ring(.029,.965),q,collar],c,CLOTH,smoothx=True)
    throat=collar.copy()
    throat[:,2]*=.762
    throat[:,0]=-.062+(throat[:,0]+.062)*.81
    b.grid([collar,throat,throat-Y*.071],C(c)*.749,CLOTH,smoothx=True)
    b.ellipsoid([-.064,lift-.042,0],[.054,.016,.028],"2d2927",URUSHI,9,4)
    for i in range(4):
        t=.189+i*.16
        edge=((1-t)*q+t*collar)[[5,6,7,8]]
        edge[1:3]+=V(.004,.005,0)
        b.tube(edge,.0044,"ecdfc7",CLOTH,m=5)
    b.tube(collar,.004,C(c)*.774,URUSHI,m=5)


def _tate_pastry(b,p,chocolate):
    with b.at(p):
        b.lathe(O,[(0,.076),(.014,.117),(.023,.136),(.03,.128),(.019,.084),(.018,.001)],
                "ece1cb",PORCELAIN,m=14)
        topping="744334" if chocolate else "e9c680"
        b.lathe([0,.017,0],[(0,.079),(.059,.083),(.081,.079),(.089,.07),(.09,.001)],
                topping,FOOD,m=14)
        b.lathe([0,.047,0],[(0,.084),(.014,.084)],IVORY,FOOD,m=14)
        for j in range(4):
            a=pi*j*.5
            b.ellipsoid([.026*sin(a),.119,.026*cos(a)],[.023,.026,.025],
                        "c04338" if j%2 else IVORY,FOOD,7,4)


def _shop_display(b,step,i,j,name,trim,variant):
    """Contents face +Z, behind the glass at local z=-.046. Reuse the
    original fixture's random draws for its palette, and keep all additional
    variation local to this bay. No later tree, doorway or sign is re-seeded."""
    rng=random.Random(14077*j+379*i+int(abs(b.origin[2])*1000))
    if j%3==1:
        tones=[choose(["e8e0d5","936558","6c9290","6b5c70","888785","c29a61"]) for _ in range(4)]
        sizes=[rng.uniform(.101,.356) for _ in range(6)]
    else:
        sizes=[];tones=[]
        for _ in range(9):
            sizes.append(U(.101,.356))
            tones.append(choose(["583d32","423233","7b3a3d","ffd9a2","456674","b46d35","7c816d"]))
    if name=="BELSEL":name=("SELECT","本","GALLERY","和雑貨","古着","革小物")[i%6]
    if j%6==0 and j%5!=1:name=("洋服","古着","SELECT","帽子")[(j//6)%4]
    amber=rng.choice(("ccb490","ae987d","ae7960","e4cfb5"))
    if name in _CLOTHING:
        if variant%2==0 and name!="帽子":_garment_rail(b,step,tones,rng)
        elif name=="帽子" and i%2==0:
            for row in range(2):
                y=.692+.694*row
                b.box([0,y,-.532],[step*.92,.043,.566],trim,WOOD)
                for s in TWO:
                    p=V(s*step*.191,y+.022,-.472)
                    tall=rng.uniform(.106,.236)
                    b.lathe(p,[(0,.094),(.017,.094),(.035,.028),(tall,.026),(tall+.031,.092)],
                            amber,WOOD,m=10)
                    _shop_hat(b,p+Y*(tall+.031),rng.choice(_DYE),s<0)
        else:
            height=rng.uniform(.092,.291)
            b.box([0,.354+height*.5,-.493],[.612,height,.474],amber,WOOD,bevel=.011)
            with b.at([.036,.354+height,-.481],rng.uniform(-.362,.32)):
                _dress_form(b,rng.choice(_DYE),rng.random()*tau,variant%3!=1)
        return
    if name in ("本","GALLERY","金澤","手仕事"):
        _window_print(b,[.036,1.689,-.714],step*.686,.941,rng.choice(("a8c7c9","cf9e85","94a3b6")),j)
        for k in range(2):
            x=step*(k-.5)*.384
            h=rng.uniform(.161,.319)
            b.box([x,.352+h*.5,-.492],[step*.329,h,.516],amber,WOOD)
            if k:
                _window_print(b,[x,.349+h+.229,-.489],step*.291,.458,"c3bca9",i)
            else:
                for a in range(4):
                    with b.at([x,.372+h+a*.054,-.486],rng.uniform(-.214,.188)):
                        b.box(O,[.329,.052,.244],rng.choice(_DYE),PAPER)
                        b.box([.009,0,.006],[.318,.037,.243],IVORY,PAPER)
        return
    if name in ("美容室","髪結"):
        b.box([0,1.688,-.843],[step*.753,1.503,.063],_BRONZE,BRASS,bevel=.023)
        b.box([0,1.684,-.807],[step*.702,1.439,.021],"b1b5ae",MIRROR)
        b.box([0,.851,-.491],[step*.869,.104,.565],amber,WOOD)
        for t in TWO:b.box([t*.388*step,.594,-.491],[.051,.483,.405],trim,WOOD)
        for t in [-.263,0,.245]:
            p=V(t*step,.904,-.457)
            h=rng.uniform(.156,.356)
            _pottery(b,p,rng.choice(_DYE),h,.061,0)
            b.rod(p+Y*h,p+Y*(h+.049),.027,_BRONZE,BRASS,m=9,cap=True)
        return
    if name=="青果":
        for row in range(2):
            y=.532+.477*row
            b.box([0,y,-.435],[step*.85,.169,.41],"b48450",WOOD)
            for t in TWO:b.box([t*step*.413,y-.127,-.467],[.041,.263,.364],trim,WOOD)
            co=("d5974a","b9483d","98aa58")[(row+variant)%3]
            for k in range(6):
                r=rng.uniform(.062,.086)
                b.ellipsoid([(k-2.5)*.121*step,y+.111+r*.532,-.443+rng.uniform(-.048,.068)],
                            [r,r*.937,r],C(co)*rng.uniform(.913,1.031),FRUIT,8,5)
        return
    # Staggered floating shelves with metal brackets and shallow price stands.
    for k,y in enumerate((.809,1.431)):
        b.box([0,y,-.577],[step*.962,.048,.527],trim,WOOD)
        for s in TWO:
            x=s*step*.357
            b.box([x,y-.092,-.768],[.032,.153,.223],_BRONZE,METAL)
        if name in ("革小物","靴"):
            for s in TWO:
                with b.at([s*step*.207,y+.024,-.492],s*rng.uniform(.051,.246)):
                    leather=rng.choice(_DYE)
                    if name=="靴":
                        with b.at(O,-.661):_tate_boot(b,leather,(k+i)%2==0)
                    else:_leather_bag(b,O,leather,rng.uniform(.804,1.146),(i+k+int(s>0))%2)
        elif name in ("時計","眼鏡"):
            for s in TWO:
                x=s*.213*step
                b.box([x,y+.102,-.499],[.201,.148,.196],amber,WOOD)
                if name=="時計":
                    b.box([x,y+.306,-.502],[.083,.315,.048],_FELT,URUSHI,rx(-.112))
                    disc(b,[x,y+.312,-.466],.097,.049,_BRONZE,BRASS,m=20)
                    disc(b,[x,y+.312,-.454],.087,.016,rng.choice(_DYE),GLAZE,m=20)
                    for t in [-.735,1.111]:
                        b.rod([x,y+.312,-.451],[x+.056*sin(t),y+.312+.056*cos(t),-.451],.004,IVORY,m=5)
                else:
                    for d in TWO:
                        b.ring([x+d*.064,y+.23,-.414],.051,.006,_FELT,METAL,15,5,rx(pi/2))
                        b.rod([x+d*.111,y+.231,-.415],[x+d*.111,y+.18,-.592],.005,_FELT,m=5)
                    b.rod([x-.019,y+.23,-.414],[x+.019,y+.23,-.414],.006,_BRONZE,m=5)
        elif name in _CAFE:
            h=.198+sizes[k]*.567
            x=(-1)**k*step*.19
            b.box([x,y+.025+h*.5,-.583],[.258,h,.111],rng.choice(_DYE),PAPER,rx(-.114))
            b.box([x,y+.072,-.496],[.259,.084,.086],amber,WOOD)
            if k==1 and name in ("PATISSERIE","珈琲と焼菓子"):
                _tate_pastry(b,[-x,y+.025,-.512],i%2)
            else:_window_coffee(b,[-x,y+.025,-.512],rng.choice((IVORY,"acc7c1","754b3d")),1.29)
            _pottery(b,[0,y+.025,-.674],tones[k],h,.093,2)
        else:
            for s in TWO:
                p=V(s*.195*step,y+.024,-.485+rng.uniform(-.097,.045))
                h=.145+sizes[k+int(s>0)]*.573
                rr=rng.uniform(.091,.145)
                _pottery(b,p,tones[(k*2+int(s>0))%len(tones)],h,rr,(k+int(s>0))%2)
                if name in ("生花","花と器"):
                    for u in [-.071,0,.079]:
                        tip=p+V(u,h+.157+rng.uniform(-.034,.022),u*.432)
                        b.rod(p+Y*h*.784,tip,.005,"677a45",STEM,m=5)
                        b.ellipsoid(tip,[.04,.033,.036],rng.choice(("eadbb3","ba6558","ddb6a0")),CLOTH,7,4)
        b.box([-.031,y+.062,-.316],[.108,.077,.009],IVORY,PAPER,rx(-.071))


def _tate_hardware(b,w,trim):
    # Two scissor arms fold laterally under the sloped fabric. The head
    # roller is forward of the sign box, the front bar behind the valance.
    metal="adaba4"
    span=w*.5-.335
    b.rod([-span,2.829,.318],[span,2.829,.318],.068,trim,METAL,m=12,cap=True)
    b.rod([-span,2.497,1.119],[span,2.497,1.119],.032,metal,METAL,m=9)
    for c in np.linspace(-span+.061,span-.061,max(2,1+math.ceil((w-.61)/4.364))):
        hand=1 if c<0 else -1
        nodes=([c,2.768,.346],[c+hand*.509,2.567,.714],[c,2.46,1.11])
        b.box([c,2.789,.261],[.141,.231,.192],trim,METAL)
        for a,d in zip(nodes,nodes[1:]):
            b.rod(a,d,.029,metal,METAL,m=7)
        for x,y,z in nodes:
            b.rod([x,y-.046,z],[x,y+.046,z],.043,trim,METAL,m=8,cap=True)
        b.rod([c,2.401,1.12],[c,2.513,1.12],.018,metal,METAL,m=7)
    b.box([0,2.301,1.202],[w-.311,.018,.007],"e2cdac",CANOPY)


def _tate_portal(b,step,trim,bg):
    # The threshold is flush with paving. The second frame and recessed
    # tinted glazing make the sliding door read separately from display bays.
    b.box([0,.018,-.381],[step,.044,.858],trim,GRANITE)
    b.box([0,2.355,-.147],[step,.063,.169],trim,METAL)
    b.box([0,.162,-.046],[step-.073,.22,.031],trim,METAL)
    b.box([0,2.486,-.708],[step,.124,.415],bg,WOOD)
    b.box([0,2.413,-.589],[step*.555,.032,.05],"ffe3ab",MILK)
    for s in TWO:
        x=s*step*.247
        b.box([x,1.362,-.833],[step*.474,2.119,.071],"494347",WINDOW)
        b.box([x,.274,-.809],[step*.474,.47,.077],bg,WOOD)
        b.box([x,1.372,-.785],[step*.474,.056,.051],bg,WOOD)
        b.rod([s*.117,.906,.081],[s*.117,1.369,.081],.017,"b8b0a4",METAL,m=8,cap=True)
        for y in (.949,1.327):
            b.box([s*.117,y,.023],[.039,.04,.117],trim,METAL)


def _tate_return(b,w,hand,tall,trim):
    # Short side streets expose the building returns. Fit timber-framed
    # service doors, eaves, sash windows, downpipes and shuttered vents.
    with b.at([hand*w*.5,0,-4.916],hand*pi/2):
        board="80736b"
        b.box([0,.173,-.01],[7.892,.56,.145],"968c82",PAVING)
        b.box([0,3.773,.063],[7.893,.174,.226],trim,METAL)
        b.box([0,tall,.011],[7.88,.172,.246],trim,METAL)
        x0=hand*2.923
        b.rod([x0,-.06,.128],[x0,tall,.128],.064,"b5aaa3",METAL,m=10,cap=True)
        for y in np.arange(.39,tall,2.639):
            b.box([x0,y,.076],[.163,.051,.243],trim,METAL)
        door=-1.271*hand
        b.box([door,1.133,.067],[1.191,2.404,.138],trim,METAL)
        b.box([door,1.139,.139],[1.029,2.248,.035],board,METAL)
        b.box([door,1.691,.161],[.699,.777,.021],"596063",WINDOW)
        b.box([door+.314,.997,.197],[.185,.044,.082],IVORY,METAL)
        b.box([door,2.622,.317],[1.784,.103,.677],trim,METAL,rx(.068))
        b.box([door,2.524,.297],[.481,.089,.141],"ffe1b1",MILK)
        b.box([hand*.391,1.547,.144],[.508,.717,.292],"b4aca2",METAL)
        for y in [1.421,1.677]:
            b.box([hand*.391,y,.301],[.337,.106,.037],"544e49",METAL)
        x=1.491*hand
        b.box([x,1.903,.093],[1.015,.741,.201],"5a554e",METAL)
        for i in range(9):
            b.box([x,1.61+i*.073,.184],[.937,.051,.108],"a09892",METAL,rx(.443))
        for y in np.arange(5.739,tall-.848,3.163):
            for x in (-2.041,.172,1.857):
                b.box([x,y,.013],[1.274,1.503,.083],trim,METAL)
                b.box([x,y,.061],[1.16,1.38,.018],"707983",WINDOW)
                b.box([x,y,.082],[.038,1.389,.043],trim,METAL)
                b.box([x,y-.735,.108],[1.367,.112,.216],board,PAVING)


def _tate_rack(b,p,a):
    # Front-wheel hoops within the original bicycle collision envelope.
    with b.at(p,a):
        zinc="929493"
        for x in [.261,.805]:
            b.box([x,.036,0],[.128,.057,.568],"676561",METAL)
            for s in TWO:
                b.rod([x,.061,s*.235],[x,.079,s*.235],.02,zinc,METAL,m=6,cap=True)
        for s in TWO:
            z=.077*s
            b.tube([[.251,.063,z],[.293,.146,z],[.546,.308,z],[.683,.367,z],
                    [.781,.372,z],[.815,.341,z],[.815,.06,z]],.018,zinc,METAL,m=8)
        b.tube([[.806,.235,-.073],[.862,.235,-.058],[.879,.235,0],
                [.862,.235,.058],[.806,.235,.073]],.014,zinc,METAL,m=8)
        b.rod([.261,.061,-.214],[.261,.181,-.214],.019,zinc,METAL,m=8)
        b.box([.261,.199,-.214],[.161,.128,.041],"485b61",METAL)
        b.box([.261,.205,-.236],[.11,.042,.01],"e7d9bd",PLAIN)


def _tate_casing(b,x,h,color):
    # Leather pad, wound strap and crown aligned to the WING window dial.
    with b.at([x,h,-.473]):
        b.box([0,-.034,0],[.432,.076,.398],color,WASHI,bevel=.021)
        b.box([0,.009,0],[.411,.027,.367],_BRONZE,BRASS)
        b.tube([[0,.018,.109],[0,.039,.167],[0,.147,.167],[0,.223,.129],
                [0,.227,.039],[0,.179,-.021],[0,.035,-.021]],.053,"6b5041",URUSHI,m=10)
        b.box([0,.123,.171],[.092,.234,.042],"745448",CLOTH)
        b.rod([.093,.107,.199],[.116,.107,.199],.014,_BRONZE,BRASS,m=10,cap=True)
        for s in TWO:
            for y in [.035,.157]:
                b.box([s*.041,y,.191],[.009,.034,.026],_BRONZE,BRASS)
        b.box([.142,.039,.129],[.089,.041,.008],IVORY,PAPER,rx(-.332))


def shopwindow(b,w,j,returns=()):
    wall=choose(["dbd0bc","c1b4ac","dacdb9","b2a79c","ab9991","b99873","aaa49d","e8e2da","f3efdf"])
    trim=choose(["4b3b38","5e5151","2f292c","e9e5da","aaa49b"])
    color=choose(["613334","443644","545e68","604139","33292b","1e353a","595262"])
    n=choose([2,2,2,3,3,3,4,5])
    if w>14:n=choose([4,6,7])
    h=4.257+3.163*(n-1);th=.209
    depth=U(8.34,13.89)
    for hand in returns:_tate_return(b,w,hand,h,trim)
    b.box([0,h*.5-.01,-.941-depth*.5],[w,h+.22,depth],wall,choose([SLATE,SLATE,PAVING,BRICK]))
    b.box([0,h/2+2.005,-.545],[w,h-3.732,.883],wall,SLATE)
    b.box([0,h,-.072],[w,.179,.412],trim,METAL)
    if j!="shutter":
        if n>3:b.box([.21,h+1.101,-5.732],[w*.622,2.736,4.475],trim,SLATE)
        for k in range(1,n):
            y=4.319+(k-.5)*3.163
            cnt=max(2,round(w/1.741))
            for i in range(cnt):
                x=w*((i+.5)/cnt-.5)
                b.box([x,y,-.113],[w/cnt-.212,2.015,.096],choose(["79858a","697c82","6a7479"]),WINDOW)
                b.box([x,y-.946,.012],[w/cnt-.149,.119,.256],trim,METAL)
                if j%3==0:
                    b.box([x,y+.581,-.043],[w/cnt-.211,.067,.067],trim,METAL)
                    b.box([x,y,-.046],[.042,1.945,.082],trim,METAL)
                if j%6==0:
                    b.box([x,y+.078,.131],[.065,3.147,.481],trim,METAL)
            if j%4==0:b.box([0,y+1.423,.167],[w+.141,.26,.747],trim,METAL)
    for s in TWO:
        b.box([s*(w/2-.115),2.067,-.344],[.228,4.18,1.267],wall,PAVING)
    d=U(1.174,2.316)
    # Keep the lamp heads clear of the eaves at the actual pole stations.
    side=1 if b.origin[0]>0 else -1
    stations=[-260.715+i*12.741+side*2.344+1.946 for i in range(0,34,3)]
    if min(abs(z-b.origin[2]) for z in stations)<w*.5+.337:d=min(1.412,d)
    if j=="shutter":
        b.box([0,1.577,-.052],[w-.526,3.154,.097],"d4cdc6",METAL)
        for y in np.arange(.083,3.152,.061):
            b.box([0,y,.011],[w-.531,.014,.031],"aaa4a3",METAL)
        b.box([0,3.891,1.118],[w,1.486,3.656],IVORY,SLATE)
        return
    b.box([0,3.816,d*.341],[w,.324,d*1.311],wall if j%3 else trim,METAL)
    b.box([0,3.211,-.253],[w-.199,.843,1.145],color if j%4 else "e6dfd0",WOOD if j%3 else METAL)
    name=choose(["珈琲","花と器","髪結","和雑貨","本","手仕事","珈琲と焼菓子","茶房","香","喫茶","眼鏡","革小物","金澤","生花","陶芸","帽子","日々","時計","CAFE","SELECT","茶舗","古着","PATISSERIE","美容室","青果","靴","DINER","雑貨","洋服","GALLERY"])
    if j==777:name="BELSEL"
    if j%6!=0:
        b.label([0,3.216,.337],min(w*.633,len(name)*.467),.446,name,IVORY if j%4 else SUMI,ts="serif" if j%2 else "sans",glow=bool(j%4))
    if j%5==1:
        w2=.577
        x=w*.354
        for y0 in (4.162,5.719):
            b.box([x,y0,.527],[.097,.078,1.321],trim,METAL)
            b.rod([x,y0,.938],[x,y0+.293,-.089],.022,trim,METAL,m=7)
        with b.at([x,4.843,1.436],pi/2):
            b.box([0,0,0],[w2,2.482,.218],color,WOOD)
            for s in TWO:
                b.label([0,0,s*.123],.291,1.873,name,IVORY,s*pi/2-pi/2,vertical=True,glow=True)
    if j%4==2:
        roofc=choose(["674339","725241","772e32","315457","464453","8d5d58"])
        _tate_hardware(b,w,trim)
        b.box([0,2.731,.607],[w-.311,.069,1.177],roofc,CANOPY,rx(.347))
        b.box([0,2.417,1.173],[w-.297,.259,.054],roofc,CANOPY)
        for a in np.arange(-w*.5+.395,w*.5-.293,.485):
            b.box([a,2.758,.607],[.083,.067,1.191],"e5d7bb",CANOPY,rx(.347))
    b.light([0,2.546,1.049],4.541,"ffd186",1.25)
    cells=max(2,round((w-.472)/1.427));step=(w-.48)/cells
    for i in range(cells):
        x=(i-(cells-1)*.5)*step
        b.box([x-step*.5,1.364,-.119],[.079,2.754,.179],trim,METAL)
        bg=choose(["ab8368","79654f","605247","653e33","c4986a"])
        b.box([x,1.389,-.931],[step,2.755,.056],bg,WOOD)
        with b.at([x,0,0]):
            if i==cells//2:
                _tate_portal(b,step,trim,bg)
                b.box([0,1.431,-.06],[.042,2.835,.09],trim,METAL)
            else:
                b.box([0,.171,-.413],[step,.371,.899],trim,WOOD)
                _shop_display(b,step,i,j,name,trim,i+j)
        b.box([x,2.742,-.494],[step,.101,.881],trim,METAL)
        b.box([x,2.69,-.451],[.19,.071,.186],"ffe5ad",MILK)
        facing(b,[x,1.414,-.046],step-.024,2.74,"bad7dd")
        if not i:b.box([x,3.632,d*.744],[.176,.061,.182],"ffe4bd",MILK)
    if j==777:
        b.box([0,6.875,.158],[w,5.91,1.133],"302d2c",METAL)
        b.box([0,8.571,.732],[w-.131,2.29,.068],"eae6db",SLATE)
        b.label([0,8.571,.801],9.773,1.648,"B E L S E L",SUMI,ts="sans")
        for i in range(8):
            x=(i-3.5)*w/8
            b.box([x,5.781,.855],[w/8-.243,2.313,.082],choose([SUMI,"50768b","9b586a","d79a82","efe2b9"]),METAL)
            b.label([x,5.763,.916],w/8-.457,.453,["ART","HOBBY","CRAFT","BOOK","MUSIC","FASHION","GOODS","CAFE"][i],IVORY,ts="sans")
    if w>5 and j%6 in (1,4):
        x=-w*.387
        with b.at([x,0,.987],.428):
            b.box([0,.639,0],[.651,1.215,.052],DARK,WOOD,rx(-.199))
            b.box([0,.627,.033],[.579,1.146,.046],"293632",SLATE,rx(-.199))
            b.label([0,.869,.041],.45,.174,name,IVORY,ts="brush")
            b.label([0,.47,.125],.354,.104,"O P E N",IVORY)
            b.box([0,.627,-.218],[.633,1.211,.041],DARK,WOOD,rx(.191))
            b.barrier(0,0,.893,.713)
    if j%8==0:
        sprig(b,[w*.349,0,.613],1.12)
        b.barrier(w*.349,.613,.651,.631)


def _tate_posy(b,p,seed):
    """Layered, folded evergreen foliage with small azalea-like flower heads.
    Use solid petals here. The foliage atlas is reserved for broad canopies."""
    rng=random.Random(3307+seed)
    petals=rng.choice((("ce605c","efd2ba"),("ab4d64","efb496"),("ec9956","fff1c2"),
                       ("a97ca5","f2e1d3"),("cd6465","e4b796")))
    with b.at(p):
        for i in range(56):
            az=i*2.39996+rng.uniform(-.17,.17)
            d=V(sin(az),0,cos(az))
            n=np.cross(Y,d)
            rise=rng.uniform(.139,.287) if i>33 else rng.uniform(-.134,.146)
            radius=rng.uniform(.12,.194) if i>33 else rng.uniform(.224,.329)
            width=rng.uniform(.032,.081)
            rows=[]
            for t,f in ((0,.032),(.473,.851),(.726,1.),(1,.042)):
                mid=d*(.055+t*(radius-.055))+Y*(t*rise+sin(t*pi)*(.157-.317*rise))
                v=n*width*f
                rows.append([mid-v,mid-Y*.019*f,mid+v])
            b.grid(rows,C(rng.choice(("536541","617737","93a34f","416344","707d38")))*rng.uniform(.87,1.07),
                   STEM,extra=.023)
        for i in range(9):
            angle=i*2.39996+rng.uniform(-.236,.248)
            d=V(sin(angle),0,cos(angle))
            radius=rng.uniform(.039,.068)
            span=rng.uniform(.076,.236)
            c=rng.choice(petals)
            head=d*span+Y*rng.uniform(.224,.301)
            b.rod(d*.036,head,.004,"597442",STEM,m=5,extra=.019)
            with b.at(head,rot(angle)@rx(.236+4.13*span)):
                for j in range(5):
                    v=V(sin(tau*j/5),0,cos(tau*j/5))*radius
                    u=np.cross(Y,v)*.477
                    b.grid([[v*f-.56*u*w+Y*h,v*f+Y*(h-.009*w),v*f+.56*u*w+Y*h]
                            for f,w,h in ((.018,.11,0),(.618,1,.009),(.897,1.337,.024),(1.071,.598,.018))],
                           C(c)*rng.uniform(.916,1.052),FRUIT)
                b.ellipsoid([0,.008,0],[.016,.011,.016],"ebb749",FRUIT,6,3)


def _tate_planter(b,x,z,seed):
    with b.at([x,0,z]):
        b.box([0,.265,0],[.581,.527,.594],"ada99e",GRANITE,bevel=.027)
        b.box([0,.535,0],[.54,.035,.543],"473830",GRAVEL)
        for s in TWO:
            b.box([s*.266,.548,0],[.049,.073,.592],"d8d1bf",PAVING)
            b.box([0,.548,s*.269],[.486,.073,.054],"d8d1bf",PAVING)
        _tate_posy(b,[0,.552,0],seed)


def _tate_lamp(b,x,z,seed):
    ink="5a504b";gold="a37c50"
    with b.at([x,0,z],pi if x>0 else 0):
        b.lathe(O,[(0,.178),(.053,.181),(.078,.127),(.343,.102),(.396,.067)],ink,METAL,m=16)
        b.lathe(O,[(3.47,.069),(3.505,.087),(3.561,.087),(3.583,.069)],gold,BRASS,m=12)
        b.lathe(O,[(4.422,.211),(4.459,.209),(4.523,.075),(4.603,.023),(4.619,.004)],ink,METAL,m=14)
        for k in range(4):
            d=V(sin(k*pi/2),0,cos(k*pi/2))
            b.tube([d*r+Y*y for y,r in ((4.193,.121),(4.311,.257),(4.434,.271),(4.491,.141))],
                   .011,gold,BRASS,m=6)
        b.tube([[.046,3.52,0],[.221,3.691,0],[.43,3.721,0],[.533,3.651,0],
                [.529,3.558,0],[.486,3.521,0]],.023,ink,METAL,m=9)
        b.rod([.057,3.339,0],[.37,3.689,0],.014,gold,METAL,m=7)
        with b.at([.507,2.816,0]):
            b.lathe(O,[(-.231,.001),(-.218,.109),(-.129,.186),(-.011,.231),(.013,.235),(.031,.224)],
                    "9b6345",GLAZE,m=18)
            b.rod([0,.013,0],[0,.027,0],.226,"544238",GRAVEL,m=16,cap=True)
            b.ring([0,-.017,0],.232,.011,ink,METAL,18,6)
            for i in range(3):
                d=V(cos(i*tau/3),0,sin(i*tau/3))
                b.rod(d*.234-Y*.01,[0,.719,0],.006,ink,METAL,m=6)
            _tate_posy(b,[0,.027,0],seed)
        if seed%2:
            # Warm fabric pennants on the side away from the flower basket.
            for y in (2.293,3.337):
                b.rod([-.045,y,0],[-.491,y,0],.014,ink,METAL,m=7,cap=True)
            x=np.linspace(-.471,-.093,9)
            y=np.linspace(2.293,3.337,9)
            tx,ty=np.meshgrid(x,y)
            tz=np.sin((ty-2.293)*pi/1.044)*(.036*np.sin(27*tx+3*ty)+.017)
            b.grid(np.stack([tx,ty,tz],2),"ba532f",CLOTH)
            for h in (2.395,2.431,3.205,3.241):
                row=np.sin((h-2.293)*pi/1.044)*(.036*np.sin(27*x+3*h)+.017)
                for s in TWO:
                    b.tube(np.stack([x,x*0+h,row+.002*s],1),.006,"edc078",CLOTH,m=5)


def _tate_drain(b,x,z):
    with b.at([x,0,z]):
        b.box([0,.001,0],[.275,.013,.947],"615f5a",GRANITE)
        b.box([0,.009,0],[.226,.006,.871],"393936",METAL)
        for s in TWO:
            b.box([s*.112,.013,0],[.015,.011,.898],"85807a",METAL)
        for v in np.linspace(-.426,.426,21):
            b.box([0,.013,v],[.219,.011,.018],"78746f",METAL)


def _tate_manhole(b,x,z):
    with b.at([x,0,z]):
        b.rod([0,-.011,0],[0,.002,0],.344,"625d57",METAL,m=36,cap=True)
        b.rod([0,.001,0],[0,.006,0],.301,"534f4b",METAL,m=36,cap=True)
        for r in (.093,.291,.32):
            b.ring([0,.008,0],r,.005,"837e74",METAL,32,5)
        for i in range(20):
            with b.at(O,i*pi/10):
                b.box([0,.009,.189],[.012,.007,.177],"79736e",METAL)
                if i%2:b.box([.013,.009,.145],[.011,.007,.047],"79736e",METAL,rot(.593))
        for s in TWO:b.box([s*.162,.014,0],[.051,.004,.028],"312f2d",METAL)


def _tate_ends(b):
    """Views beyond the walk limits. The bend, cross streets and footprint
    come from area_tatemachi. Heights and cladding are visual estimates from
    the Katamachi approach and the Shintatemachi crossing, not surveyed."""
    for z in (-269.712,169.56):
        bed(b,0,z,9.754,7.367,"898480",SLATE,-.028)
    roads=[((-2.096,-266.907),(-17.49,-275.45),6.216),
           ((-17.49,-275.45),(-43.44,-301.17),7.537),
           ((-17.49,-275.45),(5.15,-301.88),8.146),
           ((1.2,164.83),(.13,175.55),6.44),((.13,175.55),(-4.57,196.48),6.144)]
    surface=unary_union([LineString([a,d]).buffer(w*.5,cap_style=2,join_style=2)
                         for a,d,w in roads])
    b.polygon(surface,-.038,"878483",SLATE)
    # Recover the northern footprint that intersects the street cutout.
    # Its southern tip already belongs to the walkable shop row.
    lot=next((Polygon(v) for _,v in geography("area_tatemachi")["buildings"]
              if Polygon(v).distance(Point(-4.38,-273.27))<.023),None)
    if lot is not None:
        p=lot.intersection(rect(-24,-310,26.98,-273.816)).buffer(-3.274).buffer(3.274,quad_segs=8)
        b.slab(p,-.194,12.418,"d3c9bc",BRICK)
        edge=list(p.exterior.coords)
        if p.exterior.is_ccw:edge.reverse()
        for a,d in zip(edge,edge[1:]):
            center=(A(a)+A(d))*.5
            if center[1]<-284 or center[0]>19:continue
            dx,dz=A(d)-A(a)
            length=math.hypot(dx,dz)
            if length<.051:continue
            with b.at([center[0],0,center[1]],-atan2(dz,dx)):
                for y,h,offset,c,k in ((.205,.503,.121,"514943",STONE),
                                        (3.668,.241,.196,"554943",METAL),
                                        (7.226,.336,.311,"996e58",METAL),
                                        (7.238,.129,.341,"447572",METAL),
                                        (12.273,.352,.139,"605b56",METAL)):
                    b.box([0,y,offset*.5],[length+.043,h,offset],c,k)
                for y,h in ((5.36,3.163),(9.817,4.526)):
                    b.box([0,y,.039],[length+.02,h,.089],"697d83" if y<7 else "708793",WINDOW)
                    n=max(1,round(length/1.593))
                    for k in range(n):
                        b.box([length*(k/n-.5),y,.094],[.053,h,.084],"c7c4b8",METAL)
                    b.box([0,y+h*.281,.091],[length+.041,.043,.075],"b7b2a8",METAL)
                n=max(1,round(length/3.572))
                if length<1.4:
                    b.box([0,1.843,.052],[length+.024,2.942,.11],"e0d5c0",BRICK)
                    continue
                step=length/n
                for i in range(n):
                    x=((i+.5)/n-.5)*length
                    b.box([x,1.736,.027],[step*.734,2.958,.138],"383737",METAL)
                    b.box([x,1.706,.109],[step*.681,2.769,.036],"657377",WINDOW)
                    b.box([x,.647,.136],[step*.698,.123,.071],"50504f",METAL)
                    b.box([x,1.651,.133],[.058,2.917,.099],"4c4b47",METAL)
                    b.box([x,3.051,.384],[step*.789,.125,.828],"434247",CANOPY,rx(.423))
                    b.box([x,2.801,.72],[step*.784,.211,.093],"36353b",CANOPY)
                    for s in TWO:
                        b.rod([x+s*step*.347,2.44,.079],[x+s*step*.347,2.873,.69],
                              .024,"414141",METAL,m=6)
                    b.box([x-step*.446,2.574,.177],[.144,.376,.181],"50493d",METAL)
                    b.box([x-step*.446,2.582,.266],[.106,.294,.078],"ffe6b6",MILK)
    # North-facing wooden shopfront on the far side of the southern junction.
    # Keep the existing GSI volume and model the visible wall only.
    a,d=A([28.64,185.29]),A([4.96,180.27])
    mid=(a+d)*.5
    w=math.dist(a,d)
    with b.at([mid[0],0,mid[1]],-atan2(d[1]-a[1],d[0]-a[0])):
        b.box([0,2.531,.329],[w,5.314,1.103],"d9d3bf",PAVING)
        for y in (2.792,5.322):
            b.box([0,y,1.304],[w+.142,.159,1.611],"514d49",ROOF,rx(.227))
            b.rod([-w*.501,y-.18,2.066],[w*.501,y-.18,2.066],.094,"4b4646",METAL,m=9)
            for x in np.arange(-w*.49,w*.491,.438):
                b.rod([x,y+.232,.627],[x,y-.098,2.042],.049,"5e5a54",ROOF,m=6)
                b.box([x,y-.355,1.373],[.069,.193,1.037],"654834",WOOD)
        for i in range(9):
            x=(((i+.5)/9)-.5)*w
            b.box([x-w/18,2.611,.909],[.146,5.308,.185],"664a36",WOOD)
            b.box([x,1.32,.916],[w/9-.147,1.977,.113],"514b41",WINDOW)
            b.box([x,3.976,.915],[w/9-.706,1.332,.113],"5a554f",WINDOW)
            for j in range(9):
                b.box([x+(j-4)*.19,3.992,.993],[.037,1.406,.094],"7a593f",WOOD)
            for j in range(4):
                b.box([x+(j-1.5)*.552,1.309,.996],[.046,2.121,.074],"826449",WOOD)
    # Sidewalk poles and the gutter outlets in the oblique approaches.
    for sign,x,z in ((-1,-5.784,-271.977),(1,4.119,175.221),(-1,-7.45,176.36)):
        with b.at([x,0,z]):
            b.rod([0,-.14,0],[0,5.831,0],.099,"696661",METAL,s=.057,m=12,cap=True)
            b.rod([0,5.659,0],[-sign*1.76,5.719,0],.056,"635f5c",METAL,m=9)
            b.box([-sign*1.683,5.681,0],[.628,.136,.386],"554f4a",METAL)
            b.box([-sign*1.683,5.61,0],[.546,.086,.331],"fff3cc",MILK)
            for y in (.632,.714,5.061):b.rod([0,y,0],[0,y+.041,0],.104,"ddd3bd",METAL,m=10)


def tatemachi():
    """430m shopping street. Intersections and close facades use projected GSI frontage intervals."""
    b=location("tatemachi","竪町ストリート",[-1.964,-236.581,-2.981,.106,0],fov=56,
               shadow=[0,-228,43],mist=.00261,far=405)
    b.metadata.update(followShadow=True,interiors=[[-14.87,.09,-266,-4.721,3.691,165],[4.721,.09,-266,14.88,3.691,165],[4.333,3.115,-252.319,5.5,4.584,-242.383]])
    bed(b,0,0,879,1084,"948a7f",GRAVEL,-.126)
    paver(b,0,-50,13.261,433.5,-.011,.629,"bdb2a2")
    b.walk(rect(-4.139,-265.04,4.165,164.964))
    cuts=[(-268,8),(-169.23,5.756),(-101.38,5.49),(-60.82,4.318),(-22.738,4.166),(43.057,4.2),(93.357,5.774),(146.521,4.226),(167.451,5.17)]
    for i,(z,w) in enumerate(cuts):
        for s in TWO:
            service_lane(b,(s*4.857,z),(s*72,z),w)
    blocks=[
        ([-266,-259,-250,-243,-235,-229,-224,-208,-193,-185.6,-178.1,-172.3],
         [-266,-260.68,-252.319,-242.383,-238.948,-230.366,-223.58,-216.887,-210.311,-198.105,-188.526,-179.103,-172.3]),
        ([-165.9,-157,-152,-148.3,-141.7,-136,-130.4,-121.3,-116.2,-110.6,-104.4],
         [-165.9,-152.8,-142.6,-133.9,-125,-119.3,-115.27,-109.3,-104.4]),
        ([-98.3,-92.9,-86.3,-80.7,-69.48,-57.42,-44.272,-38.6,-32.4,-25.3],
         [-98.3,-90.8,-82.9,-77.1,-69.3,-63.89]),
        ([],[-58.562,-53.7,-47.1,-39.06,-28.14,-22.5,-14.9,-7.3,-1.4,23.9,30.81,40.8]),
        ([-20.28,-14.45,-9.78,-4.92,-.43,5.633,11.63,19.12,27.46,34.721,40.838],[]),
        ([45.361,53.24,59.411,68.22,75.64,83.21,89.314],[45.34,50.861,56.3,65.9,73.75,80.12,89.62]),
        ([96.76,101.96,109.907,115.42,126.576,134.9,144.278],[96.716,105.467,114.407,126.816,139.956,149.864,156.97,164.585]),
        ([148.752,155.262,160.433,164.86],[])]
    for side in TWO:
        for k,spans in enumerate(blocks):
            row=spans[int(side>0)]
            for j,(z1,z2) in enumerate(zip(row,row[1:])):
                z=(z1+z2)*.5
                x=(4.812+U(.011,.153))*side
                w=z2-z1-.018
                returns=([-side] if j==0 else [])+([side] if j==len(row)-2 else [])
                with b.at([x,0,z],-side*pi/2):
                    if k==0 and side>0 and j==1:
                        shopwindow(b,w,"shutter")
                    elif k==0 and side>0 and j==2:boutique(b,w)
                    else:shopwindow(b,w,777 if w>21 else int(U(1,361)),returns)
                b.roof(x-side*.823,z,1.942,w)
        for x0 in [2.941,3.104,3.338]:
            b.box([x0*side,.003,-50],[.054,.007,429.829],"ad9180",SLATE)
        zs=[-260.715+i*12.741+side*2.344 for i in range(34)]
        for i,z in enumerate(zs):
            if min(abs(z-v) for v,w in cuts)<4.347 or (-259<z<-240 and side>0):continue
            x=side*3.116
            _tate_drain(b,side*2.589,z+3.073)
            bed(b,x,z,1.222,1.473,"58594b",METAL,.014)
            for j in np.arange(-.524,.56,.078):
                b.box([x+j,.014,z],[.039,.029,1.397],"746f64",METAL)
            b.barrier(x,z,.887,1.331)
            bush_tree(b,[x,-.072,z],U(5.728,7.969),w=U(1.261,1.881),kind=LEAF,quality=.836,bend=.153)
            if i%4==2:
                for a in TWO:
                    _tate_planter(b,x,z+a*1.098,300+13*i+int(a+side*4))
                    b.barrier(x,z+a*1.098,.794,.799)
            if i%5==0:
                p=[x,0,z-3.424]
                bicycle(b,p,side*pi*.477,choose(["7c4833","414456","99836b","b6c1b8"]),i%2==0)
                _tate_rack(b,p,side*pi*.477)
            if i%3==0:
                y=4.211
                _tate_lamp(b,x,z+1.946,i+int(side*6))
                b.rod([x,.017,z+1.946],[x,y,z+1.946],.061,"615b55",m=12)
                b.rod([x,y-.211,z+1.946],[x,y+.041,z+1.946],.187,"483e3e",s=.111,m=12)
                b.ellipsoid([x,y+.204,z+1.946],[.264,.276,.264],"ffe2aa",LIT,14,8)
                b.barrier(x,z+1.946,.526,.532)
                b.light([x,y-.177,z+1.946],6.927,"ffe8ad",1.251)
    for i,z in enumerate(np.arange(-244.466,157,25.481)):
        _tate_manhole(b,.973 if i%2 else -1.142,z)
    for s in TWO:
        z=-261.126 if s==-1 else 160.232
        for i in [-4.157,-2.645,-1.293,1.336,2.755,4.158]:
            b.box([i,.356,z],[.265,.711,.291],"a3a4a0",GRANITE,bevel=.021)
            b.box([i,.663,z],[.266,.034,.301],IVORY,METAL)
            b.barrier(i,z,.537,.561)
        zebra(b,0,z+6.176*s,n=14)
    for i in range(2):
        with b.at([2.972 if i else -2.979,0,-262.303 if i else 161.74],(1-i)*pi):
            b.box([0,2.671,0],[.129,5.342,.113],"74655c",METAL)
            b.box([0,3.885,0],[.839,2.732,.192],"4a3a35",SLATE)
            b.label([0,3.885,.104],.541,2.212,"竪町通り",IVORY,vertical=True,glow=True)
            b.barrier(0,0,.747,.694)
    _tate_ends(b)
    backdrop(b,"area_tatemachi",rect(-15.089,-266.696,14.818,165.844),301)
    points(b,wing=[-2.096,-251.237,-2.013,.196,0],watch=[1.57,-250.753,-1.599,.705,0],
           avenue=[.465,-256.491,-3.097,.051,0],belsel=[-2.367,6.411,-2.129,.461,0],
           south=[.578,150.784,.025,.037,0],shopping=[.803,29.722,.104,.021,0])
    b.metadata['routes']=[[0,[[0,-265],[0,164.955]],0]]
    return b
