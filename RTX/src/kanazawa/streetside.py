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
                    b.tube([[-a,-d,0],[a,-d,0],[a,d,0],[-a,d,0],[-a,-d,0]],.004,"726d67",METAL,m=5)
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
            b.box([wx,h*.5,-.473],[.45,h,.427],"f2debf",WASHI)
            watch(b,[wx,h+.093,-.268],.098,"213841" if i%2 else "631d21")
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


def shopwindow(b,w,j):
    wall=choose(["dbd0bc","c1b4ac","dacdb9","b2a79c","ab9991","b99873","aaa49d","e8e2da","f3efdf"])
    trim=choose(["4b3b38","5e5151","2f292c","e9e5da","aaa49b"])
    color=choose(["613334","443644","545e68","604139","33292b","1e353a","595262"])
    n=choose([2,2,2,3,3,3,4,5])
    if w>14:n=choose([4,6,7])
    h=4.257+3.163*(n-1);th=.209
    depth=U(8.34,13.89)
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
        with b.at([x,4.843,1.436],pi/2):
            b.box([0,0,0],[w2,2.482,.218],color,WOOD)
            for s in TWO:
                b.label([0,0,s*.123],.291,1.873,name,IVORY,s*pi/2-pi/2,vertical=True,glow=True)
    if j%4==2:
        roofc=choose(["674339","725241","772e32","315457","464453","8d5d58"])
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
        b.box([x,.171,-.413],[step,.371,.899],trim,WOOD)
        if i==cells//2:
            for a in [-1,1]:
                b.box([x+a*.12,1.137,.038],[.021,.474,.078],"a5a39e",METAL)
            b.box([x,1.431,-.06],[.042,2.835,.09],trim,METAL)
        else:
            if j%3==1:
                b.rod([x-step*.462,2.059,-.516],[x+step*.462,2.059,-.516],.023,trim)
                for k in range(4):
                    x0=x+(k-1.5)*step*.213
                    col1=choose(["e8e0d5","936558","6c9290","6b5c70","888785","c29a61"])
                    b.rod([x0,2.08,-.51],[x0,1.892,-.51],.01,"493a2c")
                    b.box([x0,1.507,-.503],[.084,.811,.506],col1,CLOTH,.343)
                    b.box([x0+.065,1.612,-.472],[.076,.527,.592],col1,CLOTH,.343)
            else:
                for y in [.783,1.31,1.831]:
                    b.box([x,y,-.574],[step,.049,.538],trim,WOOD)
                    for a in [-.274,0,.311]:
                        t=U(.101,.356)
                        c1=choose(["583d32","423233","7b3a3d","ffd9a2","456674","b46d35","7c816d"])
                        b.box([x+a*step,y+t*.5,-.555],[step*.211,t,.216],c1,WOOD)
                        b.box([x+a*step,y+t*.581,-.445],[step*.159,.034,.014],IVORY,PAPER)
        b.box([x,2.707,-.451],[.19,.071,.186],"ffe5ad",MILK)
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
                with b.at([x,0,z],-side*pi/2):
                    if k==0 and side>0 and j==1:
                        shopwindow(b,w,"shutter")
                    elif k==0 and side>0 and j==2:boutique(b,w)
                    else:shopwindow(b,w,777 if w>21 else int(U(1,361)))
                b.roof(x-side*.823,z,1.942,w)
        for x0 in [2.941,3.104,3.338]:
            b.box([x0*side,.003,-50],[.054,.007,429.829],"ad9180",SLATE)
        zs=[-260.715+i*12.741+side*2.344 for i in range(34)]
        for i,z in enumerate(zs):
            if min(abs(z-v) for v,w in cuts)<4.347 or (-259<z<-240 and side>0):continue
            x=side*3.116
            bed(b,x,z,1.222,1.473,"58594b",METAL,.014)
            for j in np.arange(-.524,.56,.078):
                b.box([x+j,.014,z],[.039,.029,1.397],"746f64",METAL)
            b.barrier(x,z,.887,1.331)
            bush_tree(b,[x,-.072,z],U(5.728,7.969),w=U(1.261,1.881),kind=LEAF,quality=.836,bend=.153)
            if i%4==2:
                for a in TWO:
                    b.box([x,.265,z+a*1.098],[.581,.527,.594],"9d9b94",GRANITE,bevel=.027)
                    b.barrier(x,z+a*1.098,.794,.799)
            if i%5==0:bicycle(b,[x,0,z-3.424],side*pi*.477,choose(["7c4833","414456","99836b","b6c1b8"]),i%2==0)
            if i%3==0:
                y=4.211
                b.rod([x,.017,z+1.946],[x,y,z+1.946],.061,"615b55",m=12)
                b.rod([x,y-.211,z+1.946],[x,y+.041,z+1.946],.187,"483e3e",s=.111,m=12)
                b.ellipsoid([x,y+.204,z+1.946],[.264,.276,.264],"ffe2aa",LIT,14,8)
                b.barrier(x,z+1.946,.526,.532)
                b.light([x,y-.177,z+1.946],6.927,"ffe8ad",1.251)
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
    backdrop(b,"area_tatemachi",rect(-15.089,-266.696,14.818,165.844),301)
    points(b,wing=[-2.096,-251.237,-2.013,.196,0],watch=[1.57,-250.753,-1.599,.705,0],
           avenue=[.465,-256.491,-3.097,.051,0],belsel=[-2.367,6.411,-2.129,.461,0],
           south=[.578,150.784,.025,.037,0],shopping=[.803,29.722,.104,.021,0])
    b.metadata['routes']=[[0,[[0,-265],[0,164.955]],0]]
    return b
