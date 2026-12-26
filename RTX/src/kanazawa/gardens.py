"""Castle park and the gardens. Local coordinates are metres, Y is elevation.
GSI and Ishikawa park plan references for dimensions are documented in the place index.
"""
from souvenir import *

CASCADE=89
SAGE="809d43"
BANK="7b8246"
PATH="c7b18d"
CASTLE="f5f1e4"
LEAD="8b969d"


def loop(pts):
    return Polygon(smooth(pts,5,True)).buffer(0)


def arcpath(b,way,w,c=PATH,k=GRAVEL,y=.015,height=0,soft=True,aspect=1):
    pts=smooth(way,6) if soft else way
    patch=path(pts,w)
    b.polygon(patch,y,c,k,s=aspect)
    b.walk(patch.buffer(-.139),height)
    return patch


def fort_wall(b,start,end,low,high,slope=.204,scale=.868,large=False,shade=1,texture=GRANITE):
    """Face +Z along a horizontal segment. Curved batter with fitted corner blocks."""
    L=math.dist(start,end);h=high-low
    a=atan2(start[1]-end[1],end[0]-start[0])
    near=math.hypot(start[0],start[1])<97
    def offset(y):return -slope*y*(1.482-.482*y/h)
    with b.at([.5*(start[0]+end[0]),low,.5*(start[1]+end[1])],a):
        levels=np.linspace(0,h,max(2,1+round(h/scale)))
        row=[]
        for y in levels:
            row.append([[-L/2-.012,y,offset(y)-.072],[L/2+.012,y,offset(y)-.072]])
        b.grid(row,"696259",STONE)
        b.box([0,h*.5,offset(h)-.921],[L+.181,h-.073,1.741],"5c5b50",STONE)
        b.box([0,h-.088,offset(h)-.866],[L+.361,.168,2.026],"777750",MOSS)
        for j,(y0,y1) in enumerate(zip(levels,levels[1:])):
            dh=y1-y0
            cols=max(1,round(L/dh/U(1.272,1.783)))
            xx=np.linspace(-L*.5,L*.5,cols+1)
            for i in range(1,cols):
                xx[i]+=dh*U(-.278,.278)
            for i,(l,r) in enumerate(zip(xx,xx[1:])):
                x=(l+r)/2;y=(y0+y1)/2
                c=C(choose(["89837b","746e65","867773","a5a09a","ad9990","978f83","7d7672","86786e"]))*U(.914,1.103)*shade
                corner=(i in (0,cols-1))
                if not near:
                    b.box([x,y,offset(y)-.023],[r-l-.009,dh-.009,.396],c,texture,rx(-slope),bevel=.024)
                    continue
                # Notches and chisel cuts leave a thin, darker bed in the joins.
                n=U(.031,.104) if corner or large else U(.087,.245)
                edge=np.array([[0,n],[n*.716,0],[1-n*.648,.0],[1.,n*.78],[1.,1-n],[1-n*.65,1],[n*.851,1],[0,1-n],[0,n]])
                if not corner:
                    edge+=np.random.uniform(-.028,.027,(9,2))
                edge[-1]=edge[0]
                edge=(edge-.5)*[r-l-.017,dh-.013]
                face=U(.076,.18)*scale
                slices=[]
                for shrink,d in [(1,-.144),(.998,face*.55),(.953,face),(.699,face+.025),(.0,face+.051)]:
                    u=edge[:,0]*shrink+x;v=edge[:,1]*shrink+y
                    dep=offset(v)+d
                    if shrink>.91:dep+=np.sin((u+v*.649)*24.648)*.009
                    slices.append(np.stack([u,v,dep],1))
                b.grid(slices,c,texture,shade=np.repeat([.533,.839,.938,1.064,1.018],len(edge)))
                if corner and j%2==0:
                    b.box([x,y,offset(y)-.401],[r-l+.112,dh-.027,.693],c,texture,rx(-slope),bevel=.041)


def rise(b,x,z,rx0,rz0,h,y=-.08,c=SAGE,n=24,density=.0,trees=0):
    """Low, asymmetrical hummock with attached undergrowth, not a clipped sphere."""
    phase=U(-4.3,5.61)
    def level(dx,dz):
        d=(dx*dx+dz*dz)
        return y+h*np.maximum(.0,1.-d)**1.616*(1+.175*dx+.096*np.sin(phase+3*dz+2*dx))
    a,t=np.meshgrid(np.linspace(0,tau,n+1),np.linspace(1.042,0,1+n//2))
    dx=t*np.cos(a);dz=t*np.sin(a)
    yy=level(dx,dz)
    xx=x+dx*rx0;zz=z+dz*rz0
    b.grid(np.stack([xx,yy,zz],2),c,MOSS,uv=np.stack([xx,zz],2),smoothx=True)
    for j in range(int(density*rx0*rz0)):
        f=sqrt(rnd())*.877;a=U(0,tau)
        dx=f*cos(a);dz=f*sin(a)
        p=[x+dx*rx0,level(dx,dz)-.026,z+dz*rz0]
        if j%5:grass(b,p,(.34,.271),19,h=U(.117,.313))
        else:
            r=U(.491,1.152)
            hedge(b,p,[r,r*U(.48,.96),r*U(.68,1.313)],choose(["658842","60883d","839930","588143"]),.823)
    for j in range(trees):
        dx=U(-.481,.481);dz=U(-.43,.43)
        pine(b,[x+dx*rx0,level(dx,dz)-.091,z+dz*rz0],U(2.554,4.813),detail=.936,bend=U(.023,.168))
    return level


def shore(b,poly,reserved,quality=1,span=1):
    """Individual water-worn stones, with gaps at each bridgehead."""
    for part in components(poly):
        for ring in [part.exterior,*part.interiors]:
            d=0
            while d<ring.length:
                p=ring.interpolate(d)
                size=U(.232,.687)*span
                d+=size*U(1.441,2.913)
                if reserved.distance(p)<.916:continue
                x,z=p.coords[0]
                rock(b,[x,U(-.477,-.16),z],[size,U(.346,.817)*span,size*U(.755,1.392)],
                     choose(["988d75","898179","6e6c62","a39984","7e7769"]),detail=quality,moss=U(.244,.691))
                if rnd()<.489:grass(b,[x,-.077,z],(.272,.227),21,h=U(.17,.399))


def arched_span(b,start,end,w,h,style,y=.022):
    """Arches are sampled with exactly the same quadratic as walkSurface in streets.js."""
    L=math.dist(start,end);x,z=(A(start)+A(end))*.5
    a=atan2(start[1]-end[1],end[0]-start[0])
    b.metadata["curves"].append(["arch",x,z,L*.5,w*.5-.117,y,h,a])
    def top(u):return y+h*(1-(u*2/L)**2)
    timber=style=="wood";soil=style=="earth"
    c="886149" if timber else "b6a58e" if soil else "aba39a"
    kind=WOOD if timber else GRAVEL if soil else GRANITE
    with b.at([x,0,z],a):
        for s in TWO:
            b.box([s*(L*.5-.185),y-.533,0],[.744,.911,w+.264],"857863",GRANITE,bevel=.041)
            for j in [-1,0,1]:
                a0=j*w*.392
                b.box([s*(L*.5-.09),y-.353,a0],[.349,.683,.41],"827661",STONE,bevel=.034)
            for t in np.linspace(-.401,.401,4):
                u=s*L*.226
                b.rod([u,-1.101,t*w],[u,top(u)-.123,t*w],.103 if timber else .087,"614631" if timber else "7e7261",kind,m=13)
            b.box([u,top(u)-.315,0],[.257,.149,w+.104],"54392b" if timber else "877c6b",kind)
        for t in [-.456,0,.456]:
            sec=np.linspace(-L*.499,L*.499,41)
            for u,v in zip(sec,sec[1:]):
                b.beam([u,top(u)-.179,t*w],[v,top(v)-.179,t*w],.118,.213,"614333" if timber else "887f76",kind,up=Y)
        count=round(L/.226) if timber else 5 if not soil else 18
        for j in range(count):
            u0=L*(j/count-.5);u1=L*((j+1)/count-.5)
            center=(u0+u1)*.5;theta=atan2(top(u1)-top(u0),u1-u0)
            with b.at([center,top(center),0],rz(theta)):
                gap=.0045 if timber else .002
                dep=.117 if timber else .186
                b.box([0,-dep*.5,0],[(u1-u0)/cos(theta)-gap,dep,w],C(c)*U(.926,1.062),kind,bevel=.007)
                if timber:
                    for s in TWO:
                        b.rod([0,-.004,s*w*.433],[0,.001,s*w*.433],.016,"605755",METAL,m=8,cap=True)
                if soil:
                    for s in TWO:b.box([0,-.041,s*(w*.5-.031)],[u1-u0+.001,.087,.089],"89603d",WOOD)
        if timber:
            for s in TWO:
                t=s*w*.526
                for u in np.linspace(-L*.47,L*.47,8):
                    b.rod([u,top(u)-.289,t],[u,top(u)+.313,t],.051,"87603e",WOOD,m=10,cap=True)
                b.tube([[u,top(u)+.184,t] for u in np.linspace(-L*.48,L*.48,64)],.036,"a0754c",WOOD,m=9)
    return LineString([start,end]).buffer(w*.579)


def dragon_parasol(b,p):
    with b.at(p):
        b.rod(O,[0,2.412,0],.056,"745034",WOOD,m=18,cap=True)
        n=34
        for a in np.arange(n)*tau/n:
            with b.at(O,a):
                phi=np.linspace(0,tau/n,7)
                widths=np.linspace(0,1,14)
                pts=[]
                for s in widths:
                    r=s*1.351*(.994+.006*np.cos(phi*n))
                    y=2.367-.091*s-.461*s*s-.014*np.sin(phi*n*.5)*s
                    pts.append(np.stack([r*np.sin(phi),y,r*np.cos(phi)],1))
                b.grid(pts,C("85664b")*U(.864,1.039),CEDAR)
                b.tube(A(pts)[:,0,:],.021,"563b30",WOOD,m=6)
                b.rod([0,1.36,0],[0,2.073,.971],.021,"5c3928",WOOD,m=6)
        b.lathe([0,2.321,0],[(0,.297),(.034,.188),(.051,.125),(.105,.054),(.166,.011)],"4a5247",METAL,24)
        for s in TWO:
            rectseat(b,s*.54,0,.421,1.631,.399,.061,"895f42")
            for j in TWO:b.box([s*.54,.174,j*.691],[.306,.354,.112],"654934",WOOD)


def falling_water(b,levels,x):
    """Short runs between natural stone weirs, animated by time in the street shader."""
    for j,(z,y) in enumerate(levels[:-1]):
        zz,yy=levels[j+1];w=1.017+U(-.141,.312)
        for k in TWO:
            rock(b,[x+k*(w*.5+.567),y-.536,z],[.852,U(.651,.892),1.162],c="656154",moss=.227)
        t=np.linspace(0,1,52)
        u=np.linspace(-.5,.5,18)
        a,s=np.meshgrid(u,t)
        fall=y+(yy-y)*s**1.713+.043*np.cos(15*s+a*39)
        pts=np.stack([x+w*a*(1-.338*s+.243*s*s),fall,z+(zz-z)*s+.034*np.sin(17*a+7*s)],2)
        b.grid(pts,"a9d2e2",CASCADE,uv=np.stack([a+.5,s],2),group="glass")
        for i in range(14):
            dx=U(-.449,.483)
            b.ellipsoid([x+dx,yy+.039,zz+U(-.277,.263)],[U(.048,.201),U(.042,.144),U(.079,.269)],"d4e7df",FOAM,8,5)


def tea_belvedere(b,deck):
    # An open viewing deck wraps the plastered, single-storey rest house.
    with b.at([-23.861,deck,-6.331],1.426):
        w=24.111
        b.box([0,-1.482,-4.942],[w,2.943,10.236],"817668",STONE)
        b.box([0,1.366,-4.962],[w,2.731,9.646],"d9d1bc",60)
        for i in range(22):
            x=(i-10.5)*1.078
            b.box([x,.427,.016],[1.079,.871,.276],"8b5f44",WOOD)
            screen(b,[x,1.677,.137],1.078,1.719,"553b2a","87a4ab",.421,.644)
            b.box([x,1.382,.204],[.057,2.832,.12],"51372a",WOOD)
        for x in np.linspace(-11.731,11.731,8):
            b.box([x,1.374,1.136],[.179,2.805,.181],"624431",WOOD)
            b.box([x,.211,1.136],[.297,.433,.277],"888274",STONE)
            b.barrier(x,1.136,.531,.541)
        b.box([0,2.671,1.193],[w+.443,.19,.199],"634731",WOOD)
        for x in np.arange(-12,12,.346):
            b.box([x,2.883,1.043],[.087,.123,2.461],"775237",WOOD,rx(.168))
        gable(b,[0,2.66,-4.2],w+1.401,12.43,2.763,"594841",wood="694731")
        b.box([7.398,2.149,1.229],[2.289,.51,.163],DARK,WOOD,bevel=.021)
        b.label([7.398,2.149,1.329],1.69,.387,"玉泉庵",IVORY,ts="brush")
    b.roof(-21.676,-6.021,3.73,20.626)
    rail(b,[-19.659,deck,-18.271],[-16.797,deck,5.648],.804,1.931,"625040","6f4838")


def shikishi(b):
    """The tall inscribed blocks and dark V-shaped outlet on the eastern wall."""
    for s in TWO:
        with b.at([42.643,7.91,-33.38],-pi/2):
            x=.271*s
            for i in range(5):
                w=[1.51,1.244,.693,1.56,.739][i]
                t=[10.431,11.709,9.028,10.44,8.877][i]-(.64 if s==-1 and i>1 else 0)
                n=[5,4,3,6,3][i];h=t/n
                for j in range(n):
                    cc=choose(["8c7469","a48879","ad9a85","b7a293","aa978c"])
                    b.box([x+s*w*.5,h*(.5+j),-h*(.5+j)*.104],[w-.031,h-.023,2.426],cc,GRANITE,rx(-.103),bevel=.046)
                x+=s*w
            b.box([s*.264,11.274,.004],[.789,.226,2.981],"464145",SLATE,rz(.431*s),bevel=.039)
    with b.at([42.138,0,-33.38],-pi/2):
        falling_water(b,[(0,19.116),(1.76,8.427),(4.282,7.961),(6.352,5.274),(7.95,5.111),
                         (9.38,3.115),(11.683,2.871),(13.795,1.681),(17.056,.943),(22.629,.541),(25.441,-.458)],0)
    for i in range(62):
        x=U(18,40.746);s=choose(TWO)
        z=-33.38+s*U(.891,4.391)
        y=np.interp(x,[18,26,30,36,40.8],[.142,.934,2.731,5.771,7.814])
        rock(b,[x,y-.527,z],[U(.549,1.579),U(.529,1.264),U(.647,1.698)],c="78756b",moss=.417)
    b.light([32.426,7.46,-31.722],16.12,"9acfff",3.572)


def pond_edge(b,pond,walk):
    # Soften the waterline with an eroded, sloping bank. Keep the paving intact.
    for poly in components(pond):
        for ring in [poly.exterior,*poly.interiors]:
            n=max(12,round(ring.length/.238))
            uv=np.linspace(0,ring.length,n+1)
            pts=np.asarray([ring.interpolate(u).coords[0] for u in uv[:-1]])
            delta=np.roll(pts,1,0)-np.roll(pts,-1,0)
            nrm=np.stack([delta[:,1],-delta[:,0]],1)
            nrm/=np.maximum(np.linalg.norm(nrm,axis=1)[:,None],.01)
            if not poly.contains(Point(pts[1]+nrm[1]*.063)):nrm*=-1
            a=np.sin(np.arange(n)*.484)*.125+np.cos(np.arange(n)*.164)*.138
            allp=[];tex=[]
            for y,off in [(-.121,-.299),(-.071,-.106),(-.093,.055),(-.194,.353),(-.342,.612),(-.683,.831),(-.822,.887)]:
                t=pts+nrm*(off*(1+a[:,None]))
                row=np.c_[t[:,0],y+a*.093,t[:,1]]
                allp.append(np.vstack([row,row[0]]))
                tex.append(np.stack([uv,uv*0+off],1))
            b.grid(allp,"8e9e55",MOSS,uv=tex,shade=np.repeat([.75,.87,1.,.936,.757,.43,.391],n+1))
            for i,p in enumerate(pts):
                x,z=p+nrm[i]*.455
                if walk.distance(Point(x,z))<.349:continue
                if rnd()<.31:
                    r=U(.083,.33)
                    rock(b,[x,-.39,z],[r,r*.963,r*1.18],"91846c",detail=.67,moss=.51)
                if rnd()<.47:
                    grass(b,[x,-.364,z],(.255,.213),16,h=U(.246,.471),c="729345")
    # Gravel and moss share a narrow beveled boundary instead of a gap under the path.
    for poly in components(walk):
        for ring in [poly.exterior,*poly.interiors]:
            pts=np.asarray(ring.coords)
            row=np.stack([pts[:,0],pts[:,0]*0+.003,pts[:,1]],1)
            b.grid([row-[0,.1,0],row],"907651",GRAVEL)


def rim_planting(b):
    # Maples and clipped pines above the waterworks and in front of the visible skyline.
    for j in range(68):
        x=U(53.72,63.402)
        z=U(-68,51.83)
        y=15.71
        if j<19:
            x=U(-17.61,47.393);z=U(-74.74,-70.609);y=9.798
        if j%3:bush_tree(b,[x,y,z],U(7.41,12.482),kind=MAPLE if j%4==1 else LEAF,quality=.718)
        else:pine(b,[x,y,z],U(8.211,13.781),detail=.66)
        if j%2:
            hedge(b,[x,y+1.583,z],[3.687,2.726,3.621],"548139",.75)
    for i in range(29):
        z=U(-21.084,14.851);x=U(39.482,44.124)
        y=U(3.648,5.964)
        if i%3==0:pine(b,[x,y,z],U(5.52,10.362),detail=.875,bend=.126)
        else:bush_tree(b,[x,y,z],U(7.722,12.998),w=U(2.748,4.711),kind=MAPLE if i%4==1 else LEAF,quality=.771)
    for x,z in [(-31.461,-33.706),(-5.282,-64.368),(38.963,31.468),(-26.547,17.43),(-41.396,6.15),(-42.118,22.824),(-47.236,-7.431)]:
        for i in range(7):
            bush_tree(b,[x+U(-6.87,6.154),-.182,z+U(-5.728,5.726)],U(5.408,11.916),w=U(2.152,4.679),quality=.696)



def yukitsuri(b,p,h,r):
    """A winter-only umbrella of hemp lines supporting the spread of lateral pine limbs."""
    with b.at(p,group="winter"):
        b.rod(O,[0,h+.416,0],.067,"886241",WOOD,s=.043,m=9,cap=True)
        for i in range(34):
            a=tau*(i/34)
            y=U(.792,1.636);rx0=r*(1.-.491*y/h)*U(.861,1.136)
            q=V(rx0*sin(a),y,rx0*cos(a))
            b.rod([0,h,0],q,.009,"bc9967",ROPE,m=5)
            b.rod(q,q*.965+[.027,.212,.038],.017,"9d7446",ROPE,m=6)
        for j in range(5):
            b.ring([0,h-j*.037,0],.104,.023,"bf9054",ROPE,18,5)
        b.lathe([0,h,0],[(0,.139),(.117,.175),(.216,.122),(.349,.022)],"af8646",ROPE,18)


def teahouse_bank(b,deck):
    pts=[(-24.213,-24.154,1.276),(-21.314,-21.167,1.338),(-19.538,-18.611,1.036),
         (-18.618,-10.813,1.35),(-17.765,-2.954,1.453),(-16.651,6.335,2.054),(-16.423,11.286,2.691),
         (-13.009,17.872,1.939),(-11.348,20.672,.854),(-10.821,22.531,.364)]
    cc=np.array(pts);v=cc[:,1];z=np.linspace(v[0],v[-1],119)
    edge=np.interp(z,v,cc[:,0])
    spans=np.interp(z,v,cc[:,2])
    rows=[];uv=[]
    for t in np.linspace(-.074,1.012,22):
        x=edge+t*spans
        y=deck-(deck+.131)*(.5-.5*np.cos(np.clip(t,0,1)*pi))-.009+.106*np.sin(z*1.261)*t*(1-t)
        rows.append(np.stack([x,y,z],1));uv.append(np.stack([t*spans,z],1))
    b.grid(rows,"889f4f",MOSS,uv=uv)
    for i in range(159):
        zz=U(-20.171,15.878)
        u=U(.174,.846)
        x=np.interp(zz,z,edge+spans*u)
        y=deck-(deck+.131)*(.5-.5*cos(u*pi))
        if i%7==0:hedge(b,[x,y-.166,zz],[.632,.781,.775],quality=.871)
        elif i%8==0:rock(b,[x,y-.162,zz],[.671,.744,.619],moss=.811)
        else:grass(b,[x,y-.073,zz],(.251,.273),18,h=U(.121,.272))


def gyokusen():
    deck=2.548
    b=location("gyokusen","金沢城公園　玉泉院丸庭園",[-19.925,-5.312,-1.303,-.159,deck],shadow=[1,-9,55],fov=54,
               mist=.00198,far=315)
    b.metadata.update(water=-.543,waterTint=[.127,.286,.208],followShadow=True,
                      sounds={"wild":.258,"tree":[[16,2,-9],[3,1,-33],[-6,2,19]],"water":[[16,1,-32]]})
    raw=geography("area_gyokusen")
    basin=min((Polygon(pts) for pts in raw["water"]),key=lambda a:a.distance(Point(0,0)))
    # Smaller islands disappear in the z16 area layer. Shapes picked from ortho and park plan.
    one=loop([(-8.401,2.041),(-5.68,-1.726),(-3.625,-6.215),(.742,-9.38),(2.717,-12.721),(5.395,-9.293),
              (7.667,-5.774),(10.441,-2.581),(11.127,.198),(11.873,1.372),(7.942,4.841),(1.973,5.698),(-4.152,4.446)])
    two=loop([(15.781,1.611),(17.621,-.86),(19.541,-1.479),(23.687,.073),(23.553,4.318),(21.626,6.978),
              (18.627,5.319),(16.814,4.158)])
    three=loop([(14,-12.322),(15.483,-13.994),(18.927,-14.533),(20.751,-11.264),(18.089,-5.618),
                (15.347,-6.424),(14.781,-9.617)])
    # Widths and lengths from the garden guide. The paths continue to dry land at both ends.
    spans=[((2.641,-12.406),(1.621,-21.65),2.4,.687,"wood"),
           ((11.503,.608),(16.351,1.833),1.15,.114,"stone"),((21.89,6.741),(22.445,11.711),1.15,.184,"stone"),
           ((19.604,-1.07),(17.521,-5.618),1.2,.112,"earth"),
           ((15.31,-13.456),(12.422,-18.137),1.2,.114,"earth"),
           ((-12.839,4.233),(-8.249,2.259),1.11,.143,"stone")]
    paths=[]
    def route(way,w=1.238,soft=True):
        pts=smooth(way,5) if soft else way
        paths.append(path(pts,w))
    route([[-13.07,4.36],[-15.561,-10.101],[-16.901,-15.772],[-21.177,-22.024],[-23.413,-29.884],[-17.211,-45.664],[-7.284,-58.153],[-6.115,-57.593]],1.772)
    route([[-7.84,-57.932],[.621,-55.17],[10.381,-47.973],[24.837,-40.371],[32.974,-27.181],
           [35.714,-4.321],[33.121,16.615],[28.64,26.8],[21.13,18.63],[10.213,18.77],[-.624,21.704],[-8.145,17.395],[-13.06,4.35]],1.845)
    route([[-8.421,2.311],[-4.193,.676],[.472,.381],[6.257,-.473],[11.52,.68]],1.433)
    route([[2.622,-12.48],[3.325,-7.438],[6.11,-3.624],[6.743,-.32],[4.723,2.481],[.647,2.817],[-.514,.063]],1.326)
    route([[16.311,1.775],[19.656,2.318],[21.86,6.829]],1.421)
    route([[19.574,-1.137],[19.383,2.293]],1.4)
    route([[17.474,-5.523],[16.627,-9.139],[15.319,-13.461]],1.363)
    route([[22.412,11.737],[21.907,15.445],[21.119,18.593]],1.253)
    route([[1.612,-21.583],[-3.719,-22.793],[-5.776,-31.789],[-2.649,-41.804],[.482,-46.731],[6.817,-49.332]],1.208)
    route([[1.494,-21.658],[11.91,-23.466],[14.491,-33.112],[16.367,-37.623],[22.388,-41.826]],1.322)
    route([[12.328,-18.077],[11.924,-23.499]],1.351)
    route([[14.421,-33.012],[10.375,-36.259],[.475,-46.801]],1.313)
    route([[29.11,26.661],[12.649,29.677],[-.146,26.719],[-.641,21.714]],1.419)
    path_area=unary_union(paths).buffer(.032).buffer(-.031)
    dry=unary_union([one,two,three,path_area.buffer(.251)])
    basin=basin.difference(dry).buffer(.192).buffer(-.192)
    water=basin.buffer(.073)
    b.polygon(water,-.543,"508272",WATER)
    b.polygon(water,-1.324,"373e39",SLATE)
    b.polygon(rect(-163,-184,167,172).difference(basin),-.061,"8c9e52",MOSS)
    b.polygon(path_area,.005,PATH,GRAVEL)
    b.walk(path_area.buffer(-.085))
    safe=path_area.buffer(.228)
    for start,end,w,h,k in spans:
        safe=safe.union(arched_span(b,start,end,w,h,k))
    shore(b,basin,safe,quality=1.064)
    for p in [(1.4,-3.812),(9.023,-.167),(0.077,-6.453),(10.439,-2.096),(-4.22,2.515),
              (17.955,4.122),(19.216,-9.906),(1.631,-26.557),(-3.21,-42.321),(27.298,-32.842),(-12.036,5.331)]:
        x,z=p
        if safe.distance(Point(x,z))<.172:continue
        pine(b,[x,-.099,z],U(2.784,5.161),U(1.199,1.871),1.22,U(.07,.18),axis=U(0,6.28))
    for p in [one,two,three,rect(-10.239,-43.313,27.387,-23.216),rect(-7.354,13.171,22,18.531)]:
        x0,z0,x1,z1=p.bounds
        for j in range(281):
            x=U(x0,x1);z=U(z0,z1)
            if not p.contains(Point(x,z)) or safe.distance(Point(x,z))<.231 or water.intersects(Point(x,z)):continue
            if j%17==0 and safe.distance(Point(x,z))>.64:
                r=U(.344,.882)
                hedge(b,[x,.113,z],[r,U(.327,.702),r*.829],quality=.938)
            else:grass(b,[x,-.082,z],(.324,.339),23,h=U(.119,.259))
    for x,z in [(1.43,-3.419),(9.84,2.561),(-4.9,-3.141),(6.315,-30.645),(-2.166,-38.072),(-9.174,-29.534),
                (13.121,15.511),(30.138,6.249),(26.15,-25.583),(30.481,-13.857)]:
        r=U(1.025,2.266)
        if safe.distance(Point(x,z))>r*.68:rise(b,x,z,r,r*.822,.211*r,n=21,density=1.819)
    # West terrace: the same stairs take the player both down to the pond and up to Gyokusean.
    shelf=Polygon([(-39,-26),(-23.09,-21.159),(-19.538,-18.611),(-16.651,6.335),(-16.423,11.286),
                   (-11.348,20.672),(-10.821,22.531),(-6.258,22.531),(-5.433,26.271),(-14.774,30.721),
                   (-32.652,29.621),(-42.223,13.641)])
    b.slab(shelf,-.113,deck-.021,"9ba449",MOSS)
    b.polygon(shelf.buffer(-.033),deck,"c2ad91",GRAVEL)
    b.walk(Polygon([(-22.731,-17.661),(-20.017,-17.76),(-17.031,5.688),(-17.125,11.66),
                    (-11.266,22.731),(-6.717,22.467),(-6.522,25.921),(-13.719,29.481),(-26.842,25.573),(-25.126,9.931),(-20.556,9.253)]).buffer(.019),deck)
    b.walk(rect(-10.47,22.345,-7.087,26.102),deck)
    steps(b,[-8.689,0,17.218],pi,3.618,14,deck/14,.38,c="bdaa88",k=GRAVEL,base=True,edge="785332")
    b.walk(rect(-10.35,15.93,-6.778,17.331))
    b.polygon(rect(-10.657,16.22,-6.632,17.481),.018,PATH,GRAVEL)
    teahouse_bank(b,deck)
    pond_edge(b,basin,path_area)
    tea_belvedere(b,deck)
    dragon_parasol(b,[6.526,.0,27.423])
    # The east side is much steeper than the tiny islands. Four drops descend from the black outlet.
    for i in range(7):
        x=34.186+1.119*sin(i)
        rise(b,46.653,-41.231+i*12.642,15.137,11.853,8.431,n=38,c="8b9c48",density=.164)
    for i in range(4):
        rise(b,-5.01+i*14.247,-61.564,12.449,11.761,5.603,n=35,density=.184)
    for p,q,lo,hi in [((42.146,-47.591),(42.166,-23.127),2.279,16.87),
                      ((48.263,-72.384),(42.148,-47.591),1.964,14.881),
                      ((49.21,-25.45),(49.219,16.233),3.661,18.773),
                      ((42.131,14.421),(41.145,46.298),1.283,17.92),
                      ((-6.053,-66.128),(47.713,-68.516),2.224,13.399)]:
        fort_wall(b,p,q,lo,hi,.168,1.081)
    shikishi(b)
    b.box([88.476,8.391,-22.04],[65.43,17.763,166.835],"65743e",MOSS)
    fort_wall(b,(52.89,-77.183),(52.61,56.208),-.361,17.768,.147,1.479)
    b.box([17.713,5.78,-92.41],[78.75,11.785,39.369],"62773b",MOSS)
    fort_wall(b,(-25.13,-70.88),(43.58,-70.86),-.414,11.793,.17,1.39)
    with b.at([77.416,17.342,21.578],1.501):
        b.box([0,3.534,0],[48.811,7.126,6.079],"eeeee4",60)
        gable(b,[0,6.674,0],51.20,8.552,2.564,LEAD)
        for i in range(17):
            b.box([(i-8)*2.746,5.006,-3.064],[1.513,1.234,.134],"535351",WOOD)
    for i in range(113):
        a=tau*(i+.415)/113
        x=U(51.8,88.211)*cos(a);z=U(66.319,95.48)*sin(a)-7.653
        y=16.433 if x>52 and z<50 else 11.209 if z<-71 and x>-20 else -.293
        if z<-68 and x>55:y=17.111
        if i%5==0:pine(b,[x,y,z],U(7.144,13.264),detail=.658)
        else:bush_tree(b,[x,y,z],U(6.272,14.405),kind=CHERRY if i%11==1 else MAPLE if i%3 else LEAF,quality=.598)
    for j,(x,z,kind) in enumerate([(-23.41,-34.51,CHERRY),(-21.21,-46.12,MAPLE),(10.451,-52.941,LEAF),(30.137,-25.563,LEAF),
                                  (38.145,-21.421,LEAF),(38.653,-15.997,MAPLE),(36.338,-7.692,LEAF),(36.571,8.034,MAPLE),
                                  (32.389,14.073,LEAF),(29.04,19.538,CHERRY),(11.245,22.993,CHERRY),(-.432,16.997,CHERRY),
                                  (-19.413,17.163,LEAF),(-23.155,28.634,CHERRY),(-35.691,17.482,MAPLE),(-28.747,-33.727,MAPLE)]):
        if safe.distance(Point(x,z))>.482:
            bush_tree(b,[x,deck-.148 if shelf.contains(Point(x,z)) else -.117,z],U(4.634,8.821),kind=kind,quality=1.007)
    for i in range(26):
        x=U(30.718,38.214);z=U(-24.036,13.891)
        if water.distance(Point(x,z))<.734 or safe.distance(Point(x,z))<1.151:continue
        if i%3:hedge(b,[x,.47,z],[1.4,.952,1.251],quality=.814)
        else:pine(b,[x,.312,z],U(4.446,6.498),detail=.926)
    rim_planting(b)
    for x,z in [(2.1,-5.51),(9.927,-1.65),(-3.762,3.73),(17.71,3.86),(-3.39,-36.601),(4.76,-29.143),
                (-15.941,8.501),(35.16,-6.164),(31.641,12.418),(10.11,23.917),(-23.471,-30.517),(27.418,-36.642)]:
        b.light([x,2.252,z],U(11.633,16.176),choose(["ffe098","ffe1a7","eae39e","ffd197"]),U(1.726,2.54))
    for p in [(2,1.93,-16),(-12,2.011,4),(19,2,1),(10,3,-33),(-17.6,3,-8),(4,4,-3)]:b.light(p,10.163,"ffda95",.942)
    for x,z,h,r in [(1.53,-3.809,6.34,2.44),(-4.107,2.461,5.737,2.311),(9.721,-2.031,6.692,2.936),
                    (18.029,4.036,5.672,1.99),(18.907,-9.906,5.723,2.342),(1.675,-26.541,5.715,2.817),
                    (-3.325,-42.314,5.251,2.248),(27.327,-32.876,6.113,2.56)]:
        yukitsuri(b,[x,0,z],h,r)
    points(b,bridge=[2.717,-10.761,.085,-.035,0],pond=[-11.138,3.51,-1.026,.069,.152],
           maple=[2.145,-17.028,2.738,-.104,.709],cascade=[14.37,-33.067,-1.667,.337,0],
           parasol=[12.657,29.647,.787,.011,0],teahouse=[4.629,2.501,1.256,.129,0],
           terrace=[-17.678,4.317,-1.146,-.216,deck])
    p1,q1=spans[0][:2]
    b.metadata["routes"]=[[deck,[[-8.69,24.542],[-8.69,16.822]],0],
                          [0,[[2.617,-11.787],p1,q1,[1.573,-21.797]],0]]
    b.metadata["routes"].extend([[0,[s,t],0]for s,t,w,h,k in spans])
    return b
