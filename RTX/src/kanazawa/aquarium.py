"""Notojima, Nanao. Authorable, metre-scale walk with independently lit marine exhibits.

The official Notojima visitor plan, facilities 1, 2, 6, 17 and 23, the local
GSI footprint survey, the Ishikawa prefectural photo journal (707) and the
terrace, canopy and exhibit visits in 105 #36–38 inform the plan and details.
The internal connections are an interpretation, not a surveyed building plan.
All animals, seabed, coasts, acrylic, structures and furniture are geometry.
Coordinates are east / elevation / south. The bay is below visitor level.
"""
from fieldwork import *

SHOAL, WHALE, REEF, TUNNEL, SEAFLOOR, BLUE, DRIFT, ACRYLIC, PROJECTION = range(95,104)
AQUA="46bbca"
SEA_WHITE="eff7f2"
STEEL="a6b6bb"
FERRIC="758389"
ULTRA="162e59"
LIGHTBLUE="9cd7ec"
CHALK="e8e3d7"
SANDSTONE="cfc4a6"
MIDNIGHT="111b35"
INK_BLUE="0e1b37"
LAGOON="3781a5"
BAY=-7.18


def _loft(g, profile, colors, m=14, count=0):
    """Axial stations are (x, height, vertical radius, half beam). Nose toward +X."""
    stations=A(profile,float)
    curve=CubicSpline(stations[::-1,0],stations[::-1,1:],bc_type="natural")
    xx=np.linspace(stations[0,0],stations[-1,0],count) if count else stations[:,0]
    def at(x,t):
        h,v,w=np.moveaxis(curve(x),-1,0)
        return np.stack([x,h+np.maximum(.0001,v)*np.sin(t),np.maximum(.0001,w)*np.cos(t)],-1)
    x,a=np.meshgrid(xx,np.linspace(0,tau,m+1),indexing="ij")
    p=at(x,a)
    n=-normal_grid(p)
    n[:,0]=n[:,-1]=norm(n[:,0]+n[:,-1])
    y=np.sin(a)
    t=np.clip(.72+1.81*y,0,1)[...,None]
    light=C(colors[0])*(1-t)+C(colors[1])*t
    t2=np.clip(y*.96+.094,0,1)[...,None]
    light=light*(1-t2)+C(colors[2])*t2
    g.grid(p,light,n=n)
    return at


def _fin(g,leading,trailing,c,thick=.003,axis=Z,detail=1):
    """A tapered lens between curved rays, rather than a single flat triangle."""
    a,b=A(leading),A(trailing)
    if detail>1:
        a,b=smooth(a,detail),smooth(b,detail)
    v=np.linspace(0,1,5 if detail>=2 else 3)[None,:,None]
    s=np.linspace(1,.08,len(a))[:,None,None]
    mid=a[:,None]*(1-v)+b[:,None]*v
    offset=axis*thick*np.sin(v*pi)*s
    shade=(.783+.218*s+.129*v)[:,:,0]
    for side in TWO:
        g.grid(mid+side*offset,c,shade=shade)


def _eye(g,xyz,size,detail=False):
    for s in TWO:
        p=A(xyz)*[1,1,s]
        g.ellipsoid(p,[size,size,size*.43],"bea78a" if detail else "182532",m=14 if detail else 7,n=7 if detail else 4)
        if detail:
            g.ellipsoid(p+Z*s*size*.24,[size*.765,size*.76,size*.37],"04101c",m=12,n=6)
            g.ellipsoid(p+V(.275,.23,.571*s)*size,[size*.16,size*.16,size*.09],"e8ffff",m=7,n=4)


def _whale_shark(g):
    # Flattened shovel-shaped head, broad anterior mouth and offset upper tail lobe.
    profile=[
        (.466,.013,.001,.0001),(.465,.013,.006,.033),(.462,.013,.015,.058),
        (.452,.016,.027,.076),(.43,.018,.037,.088),(.37,.021,.055,.098),
        (.274,.022,.066,.096),(.191,.016,.077,.093),(.056,.011,.08,.087),
        (-.071,.006,.075,.067),(-.181,.002,.059,.047),(-.271,.0,.038,.029),
        (-.344,.007,.024,.021),(-.399,.012,.021,.017),(-.423,.017,.012,.01),(-.43,.019,.002,.002)]
    surf=_loft(g,profile,["d3ebed","648290","3a586e"],60,138)
    _eye(g,[.418,.029,.088],.0069,True)
    for s in TWO:
        # The mouth wraps into the cheeks. Use surface coordinates so it follows the broad snout.
        x=np.linspace(.465,.425,27)
        a=-.16-.32*np.linspace(0,1,len(x))**1.4
        mouth=surf(x,a)*[1,1,s]+V(.00055,-.0004,s*.00061)
        g.tube(mouth,np.linspace(.0027,.00065,len(x)),"172841",m=8)
        g.tube(mouth-[.001,.0029,0],.00161,"dbe1db",m=7)
        for j in range(5):
            a=np.linspace(-.58,.377+j*.027,16)
            x=.327-.015*j-.018*np.cos(a*2.1)
            p=surf(x,a)*[1,1,s]+Z*s*.0012
            g.tube(p,.0021*np.sin(np.linspace(.31,2.81,len(a))),"304258",m=6)
            g.tube(p-X*.0027,.00119,"a6c2c2",m=5)
        for j in range(3):
            x=np.linspace(.221-.011*j,-.384,52)
            a=.152+.263*j+.037*np.cos(x*13)
            g.tube(surf(x,a)*[1,1,s],.0024*np.sin(np.linspace(.1,3.08,len(a))),"819dae",m=6)
        # Pectorals originate immediately behind the last gill slit.
        _fin(g,[[.246,.003,s*.069],[.189,-.007,s*.134],[.111,-.028,s*.19],[.055,-.044,s*.222]],
             [[.124,-.025,s*.062],[.129,-.021,s*.122],[.083,-.037,s*.189],[.055,-.044,s*.222]],
             "617d91",.009,Y,4)
        _fin(g,[[-.1,-.032,s*.041],[-.145,-.041,s*.083],[-.188,-.049,s*.101]],
             [[-.173,-.037,s*.036],[-.17,-.047,s*.074],[-.188,-.049,s*.101]],
             "7994a1",.005,Y,3)
    _fin(g,[[.058,.076,0],[.016,.112,0],[-.041,.149,0],[-.103,.171,0]],
         [[-.103,.067,0],[-.069,.101,0],[-.077,.135,0],[-.103,.171,0]],"47667c",.011,Z,5)
    for s in TWO:
        y=.037 if s>0 else -.03
        _fin(g,[[-.227,y,0],[-.261,y+.025*s,0],[-.306,y+.044*s,0]],
             [[-.309,y*.67,0],[-.293,y+.018*s,0],[-.306,y+.044*s,0]],"5d7a8b",.006,Z,3)
    _fin(g,[[-.382,.02,0],[-.425,.087,0],[-.492,.167,0],[-.557,.219,0]],
         [[-.464,.011,0],[-.461,.065,0],[-.513,.143,0],[-.557,.219,0]],"5e788c",.013,Z,5)
    _fin(g,[[-.385,.012,0],[-.4,-.031,0],[-.444,-.079,0],[-.489,-.101,0]],
         [[-.462,.031,0],[-.448,-.019,0],[-.456,-.055,0],[-.489,-.101,0]],"668092",.011,Z,5)
    # Each pale marking conforms to the skin, including the rounded snout.
    marks=[]
    rng=random.Random(139)
    for i,x0 in enumerate(np.linspace(-.395,.448,34)):
        width=max(.017,np.mean(surf(A([x0]),A([.0]))[:,2]))
        count=max(4,round(width*3.81/.024))
        for j in range(count):
            angle=-.29+(j+.5+.309*(i%2))*3.76/count+rng.uniform(-.039,.039)
            x=x0+rng.uniform(-.004,.004)
            if x>.253 and x<.35 and min(abs(angle),abs(pi-angle))<.56:continue
            r=rng.uniform(.0025,.00467)*min(1.,.49+width*6.1)
            marks.append([x,angle,r,width])
    xx,tt,r,wd=A(marks).T[:,:,None]
    ang=np.linspace(0,tau,9)[None,:]
    x=xx+r*np.cos(ang);t=tt+r/(.97*wd)*np.sin(ang)
    n=np.stack([0*x,np.sin(t),np.cos(t)],-1)
    p=surf(x,t)+n*.00089
    f=(np.arange(len(xx))[:,None,None]*p.shape[1]+[[0,i,i+1] for i in range(1,7)]).reshape(-1,3)
    g.add(p,f,"c2d9dd",normals=n)
    for x in [-.248,-.102,.038,.148,.237]:
        a=np.linspace(-.153,pi+.153,40)
        p=surf(x+.009*np.sin(8*a),a)+.00066*np.stack([a*0,np.sin(a),np.cos(a)],-1)
        g.tube(p,.00106,"96b6c6",m=5)


def _dolphin(g):
    profile=[
        (.515,-.004,.001,.001),(.506,-.002,.009,.012),(.461,-.001,.013,.016),
        (.434,.002,.019,.021),(.414,.015,.036,.04),(.383,.025,.057,.054),
        (.322,.024,.074,.066),(.172,.019,.091,.078),(.054,.017,.094,.081),
        (-.062,.009,.077,.068),(-.208,-.005,.053,.036),(-.345,-.02,.026,.017),
        (-.407,-.02,.012,.015),(-.462,-.015,.001,.001)]
    _loft(g,profile,["f7f5e9","97afb6","426176"],36,72)
    _eye(g,[.361,.017,.059],.0062,True)
    for s in TWO:
        g.tube([[.515,-.005,0],[.471,-.006,s*.016],[.421,-.008,s*.033],[.392,-.002,s*.052]],.00192,"314659",fac=4,m=6)
        _fin(g,[[.272,-.009,s*.048],[.224,-.057,s*.094],[.156,-.103,s*.124],[.101,-.117,s*.134]],
             [[.175,-.031,s*.055],[.168,-.069,s*.091],[.141,-.104,s*.111],[.101,-.117,s*.134]],"446373",.007,Y,4)
        _fin(g,[[-.393,-.015,0],[-.401,-.015,s*.066],[-.457,-.018,s*.144],[-.527,-.013,s*.196]],
             [[-.49,-.015,0],[-.501,-.022,s*.06],[-.492,-.025,s*.126],[-.527,-.013,s*.196]],"5b7888",.009,Y,4)
    _fin(g,[[.094,.092,0],[.059,.135,0],[.004,.171,0],[-.059,.194,0]],
         [[-.061,.072,0],[-.036,.103,0],[-.023,.142,0],[-.059,.194,0]],"3d5870",.009,Z,5)


def _ray(g):
    # Eagle ray. Long tapered tail, wingtips raised and arched along the leading edge.
    x,z=np.meshgrid(np.linspace(0,1,29),np.linspace(-1,1,41))
    a=np.abs(z)
    xx=.32-.413*a-.035*a*a-x*(.59*(1-a**1.4)+.009)
    yy=.059*a**2+.031*np.sin(pi*x)*(1-a)
    thick=(.012+.073*(1-a)**3)*np.sin(x*pi)
    for s in TWO:
        g.grid(np.stack([xx,yy+s*thick,z*.535],-1),"4c6478" if s==1 else "e3ece5")
    g.ellipsoid([.293,.014,0],[.09,.046,.084],"859ca8",m=22,n=9)
    _eye(g,[.286,.037,.073],.0079,True)
    g.tube([[-.17,.021,0],[-.35,.016,.01],[-.57,.005,.012],[-.86,-.02,-.02]], [.021,.009,.004,.0017],"476172",fac=6,m=9)
    for side in TWO:
        _fin(g,[[-.166,.039,.034*side],[-.231,.089,side*.052],[-.246,.093,side*.054]],
             [[-.259,.015,.042*side],[-.246,.061,side*.05],[-.246,.093,side*.054]],"3e5b6a",.002,Z,3)


def _small(g,key):
    # Open-water silver fish, amberjack, striped coastal reef fish and sea bream.
    rich=key in ("bream","amber","stripe")
    h,w={"bream":(.178,.078),"amber":(.126,.078),"stripe":(.201,.084),
         "sardine":(.071,.043),"mackerel":(.084,.051),"tai":(.154,.076)}[key]
    light,mid,top,fin={
        "tai":("f5bea6","ef6151","ad3d46","e96642"),
        "sardine":("e4f1ee","a4c7cd","2c6386","839bac"),
        "mackerel":("d7efec","9ad6da","2b526f","6c94a7"),
        "amber":("f5f6e6","d7d4b2","3e7691","e4b56c"),
        "bream":("f1e0ce","da9586","90555e","c47f74"),
        "stripe":("f3e6c4","dbcd89","977a55","efb33f")}[key]
    sides=14 if rich else 8
    profile=[(.474,0,.002,.002),(.396,.008,.55*h,.588*w),(.285,.014,.84*h,.94*w),
             (.137,.009,h,w),(-.049,.002,h*.855,w*.748),(-.247,.004,h*.368,w*.42),
             (-.315,.008,h*.195,.013),(-.353,.009,.011,.009)]
    f=_loft(g,profile,[light,mid,top],sides,16 if rich else 0)
    if rich:_eye(g,[.345,h*.244,w*.762],.023,True)
    else:
        for s in TWO:
            x=.358;y=.025;z=s*w*.78
            g.add([[x-.019,y,z],[x,y+.018,z],[x+.019,y,z],[x,y-.018,z]],[[0,1,2],[2,3,0]],"102338",normals=Z*s)
    for side in TWO:
        a=.113 if key=="sardine" else .139
        _fin(g,[[ -.306,.012,0],[-.423,side*.8*a,0],[-.534,side*a,0]],
             [[ -.406,.008,0],[-.466,side*.56*a,0],[-.534,side*a,0]],fin,.003)
        if rich:
            _fin(g,[[.218,.02,w*side],[.11,-.028,w*1.21*side],[.009,-.044,w*1.31*side]],
                 [[.189,-.022,w*side],[.092,-.053,w*1.18*side],[.009,-.044,w*1.31*side]],fin,.0025,Z,2)
            if key=="stripe":
                for x0 in [.265,.144,.018,-.105,-.19]:
                    t=np.linspace(-.961,1.24,14)
                    v=np.stack([f(x0+.023*np.sin(t)-q,t) for q in (0,.04)])*[1,1,side]
                    g.grid(v+[0,0,.003*side],"3a4150")
            if key=="amber":
                x=np.linspace(.335,-.321,18)
                g.tube(f(x,0*x)*[1,1,side]+[0,0,side*.0014],.0085,"f1c656",m=5)
    _fin(g,[[.193,h*.94,0],[.071,h*1.38,0],[-.113,h*1.31,0]],
         [[-.207,h*.468,0],[-.158,h*.914,0],[-.113,h*1.31,0]],top,.003)


@lru_cache(None)
def _prototype(species):
    # Build a local unit-length mesh once per species without disturbing the scene's random streams.
    g=object.__new__(World)
    g.origin=O;g.rotation=np.eye(3);g.group=None;g.raw={};g.sections={}
    g.boxset={};g.rodset={};g.nfaces=0
    if species=="whale":_whale_shark(g)
    elif species=="dolphin":_dolphin(g)
    elif species=="ray":_ray(g)
    else:_small(g,species)
    g.rods()
    for group in g.raw:g.collect(group)
    p,n,uv,c,e,f=g.merge([item for chunk in g.sections.values() for item in chunk])
    return p,n,c[:,:3].astype("f")/255,f


def fish(b,k,species,r,a,height,length):
    """UVs encode a rigid rest frame. The shader supplies orbit, spine and fin motion."""
    offset=8 if species=="dolphin" else 16 if species=="ray" else 24 if species=="tai" else 0
    u,v=A([r,a%tau+offset],np.float16).astype(float)
    anchor={WHALE:(30,39),SHOAL:(30,39),REEF:(1,13),TUNNEL:(-8,-43)}[k]
    x=anchor[0]+abs(u)*sin(v-offset)
    z=anchor[1]+abs(u)*cos(v-offset)*(1.125 if k==TUNNEL else 1)
    if species=="tai":
        x=-8.748+abs(u)*.571*sin(v-offset)
        z=12.71+abs(u)*4.723*cos(v-offset)
    p,n,c,f=_prototype(species)
    pts=p*length+[x,height,z]
    b.add(pts,f,c,k,n,np.broadcast_to([u,v],(len(p),2)),np.clip(.43-p[:,0],0,1),group="glow",baked=True)


def shoal(b,k,species,N,r,phase,y,length,extent=(.42,.336,.399)):
    for i in range(N):
        da=U(-1.,1.)
        spread=sqrt(1-da*da)
        angle=U(0,tau)
        dr=spread*U(.24,1.)
        fish(b,k,species,r+dr*sin(angle)*extent[0],phase+da*extent[1],
             y+dr*cos(angle)*extent[2],length*U(.814,1.164))


def bubbles(b,p,h,n=37,r=.13):
    # Small clusters rise from the same porous stone, their diameter growing as they ascend.
    with b.at(p,group="glass"):
        a,t=np.meshgrid(np.linspace(0,tau,9),np.linspace(-pi/2,pi/2,6))
        q=np.stack([np.cos(a)*np.cos(t),np.sin(t),np.sin(a)*np.cos(t)],-1)
        for _ in range(n):
            v=round(U(.003,.996)*255)/255
            p=V(U(-r,r),v*h,U(-r,r))
            b.grid(p+U(.004,.018)*q*[1.,1.21,1.],"c2f7ff",DRIFT,
                   n=q,extra=v,uv=np.broadcast_to([0,h],(*a.shape,2)))


def kelp(b,p,h,amount=6):
    with b.at(p):
        for _ in range(amount):
            c=choose(["558770","609653","70924c","b49c49","6b977c"])
            a=U(0,tau); v=np.linspace(0,1,15)
            d=np.stack([np.sin(7*v+a)*.09+v*.19,v*U(.46,1.18),np.cos(a+v*6.8)*.056],1)*h
            s=np.stack([np.sin(v*5+a),v*0,np.cos(v*5+a)],1)
            width=np.sin(pi*(v*.933+.067))[:,None]*(.021+h*.026)
            with b.at([U(-.17,.17),0,U(-.17,.17)],a):
                b.grid(np.stack([d-s*width,d+Y*.016,d+s*width],1),c,SEAFLOOR,
                       shade=np.repeat(.66+.43*v,3))


def reef_rock(b,p,r,c="768b7c",fine=False,shallow=0):
    m,n=(21,14) if fine else (12,6)
    a,v=np.meshgrid(np.linspace(0,tau,m+1),np.linspace(-pi/2,pi/2,n+1))
    x,y,z=np.cos(a)*np.cos(v),np.sin(v),np.sin(a)*np.cos(v)
    seed=U(.1,40.)
    v=.093*np.sin(4*x+seed+1.43*y+z)+.085*np.sin(z*7.-x*1.44-y*4.12)+.049*np.cos(4.13*x-7*y+3*z)
    v+=.024*np.sin(z*12.7+x*7.1+seed)
    q=np.stack([x,y,z],-1)
    q=np.sign(q)*np.abs(q)**.781
    with b.at(p,U(-pi,pi)):
        b.grid(q*r*(1.+v[...,None]),c,SEAFLOOR,smoothx=True,shade=.883+v+.15*y,extra=shallow)


def shoal_bed(b,x0,z0,width,depth,y,amount=79):
    # Seabed has continuous low relief, then a porous apron and discrete outcrops.
    x,z=np.meshgrid(np.linspace(-width/2,width/2,72),np.linspace(-depth/2,depth/2,59))
    h=.057*np.sin(1.43*x+.36*z)+.047*np.cos(2.51*z-.413*x)+.029*np.sin(z*5.43+x)
    h+=.013*np.cos(x*12.+z*4.)+.083*(np.abs(z)/(depth*.5))**2
    b.grid(np.stack([x+x0,h+y,z+z0],-1),"bbc7ba",SEAFLOOR,shade=.93+h*.53)
    for _ in range(amount):
        x=x0+U(-.463,.463)*width;z=z0+U(-.469,.469)*depth
        r=U(.052,.36)
        reef_rock(b,[x,y,z],[r,r*U(.53,1.08),r*.858],choose(["526775","72929b","8d9998","787462"]))


def _faces(shape):
    # World poses for a panel whose +Z faces out of a counterclockwise footprint.
    ring=list(shape.exterior.coords)
    if not shape.exterior.is_ccw:ring=ring[::-1]
    for p,q in zip(ring,ring[1:]):
        x,z=(p[0]+q[0])*.5,(p[1]+q[1])*.5
        yield x,z,atan2(q[1]-p[1],p[0]-q[0]),math.dist(p,q)


def _panel(b,p,w,h,c="83c3db",up=0):
    with b.at(p):
        b.grid([[[-w/2,-h/2,0],[w/2,-h/2,0]],[[-w/2,h/2,0],[w/2,h/2,0]]],c,ACRYLIC,
               n=Z,group="glass",extra=up)


def _floor(b,shape,y,c,strength):
    for p in components(shape):
        pts,f=tria(p)
        b.add(np.column_stack((pts[:,0],np.full(len(pts),y),pts[:,1])),f,c,PROJECTION,Y,pts,extra=strength)


def _litline(b,p,q,r=.017,c="a8e7f4"):
    b.rod(p,q,r,c,MILK,m=8,cap=True)


def _entry(b,p,angle,width,height,title,subtitle,door=3.35,ink=ULTRA,skin=CHALK,dark=False):
    """Open automatic doors in a real gap. Both the outer and inner lintels are readable."""
    with b.at(p,angle):
        frame="374557" if dark else "899aa4"
        wall="233359" if dark else "d9d9d3"
        clear=2.63
        for s in TWO:
            x=s*(width+door)*.25
            b.box([x,height*.5,0],[(width-door)*.5+.021,height,.302],skin,PLAIN)
            b.box([x,height*.5,-.17],[(width-door)*.5+.023,height,.052],wall,PLAIN)
            b.box([door*.5*s,clear*.5,0],[.104,clear,.433],frame,METAL,bevel=.009)
            if width>1.85*door:
                x=s*door*.735
                b.box([x,1.265,-.226],[door*.434,2.429,.049],"394b58" if dark else "758794",WINDOW)
                for t in TWO:b.box([x+t*door*.218,1.267,-.265],[.048,2.44,.083],STEEL,METAL)
                for y in [.171,1.03,2.468]:
                    b.box([x,y,-.266],[door*.447,.066,.075],frame,METAL)
            b.rod([s*(door*.5+.072),.825,.249],[s*(door*.5+.072),1.46,.249],.022,STEEL,METAL,m=10,cap=True)
        b.box([0,(height+clear)*.5,0],[door+.022,height-clear,.331],skin,PLAIN)
        b.box([0,(height+clear)*.5,-.17],[door+.022,height-clear,.068],wall,PLAIN)
        b.box([0,clear+.061,0],[door+.16,.178,.512],frame,METAL,bevel=.012)
        b.box([0,clear+.119,0],[.236,.109,.591],MIDNIGHT,METAL,bevel=.018)
        for s in TWO:
            b.box([0,clear+.084,.301*s],[.064,.013,.008],"7bdb7d",MILK)
            with b.at([0,0,s*.221],pi if s<0 else 0):
                b.box([0,3.173,.012],[min(width-.13,door+1.119),.706,.093],ink,METAL,bevel=.02)
                b.label([0,3.266,.063],min(door,.331*len(title)),.353,title,"f6fff9",ts="sans")
                b.label([0,3.028,.063],min(door,.093*len(subtitle)),.129,subtitle,"bceeee",ts="sans",weight=500)
        for z in [-.114,-.022,.071,.162]:
            b.box([0,.003,z],[door,.011,.058],STEEL,METAL)
        b.light([0,2.59,-.67],3.78,"91dafa" if dark else "ffebcc",.43)


def _oculus(b,width,height,r,skin="102343"):
    # Ring-to-rectangle topology leaves a true hole for every viewing port.
    q=np.linspace(0,tau,97);rect_corners=[]
    for a in [atan2(height*s,width*t) for s in TWO for t in TWO]:rect_corners.append(a%tau)
    q=np.sort(np.r_[q,rect_corners])
    x,y=np.cos(q),np.sin(q)
    unit=np.stack([x,y,0*x],1)
    outer=unit/np.maximum(2*abs(x)/width,2*abs(y)/height)[:,None]
    for s in TWO:
        b.grid([outer+Z*s*.168,unit*r+Z*s*.168],skin if s==1 else "105080",PLAIN if s==1 else BLUE,n=s*Z)
    b.grid([unit*r-Z*.168,unit*r+Z*.168],"36596e",METAL,smoothx=True)
    b.ring([0,0,.177],r+.039,.056,"3c6083",METAL,96,8,rx(pi/2))
    b.ring([0,0,.18],r-.024,.009,"84acba",MILK,96,5,rx(pi/2))
    b.grid([unit*r,unit*.00001],"9beaff",ACRYLIC,n=Z,group="glass")


def _information(b,p,title,subtitle,color="344d73",width=1.348):
    with b.at(p):
        b.box([0,0,0],[width,.41,.033],color,METAL,bevel=.013)
        b.box([-.473*width,0,.019],[.014,.34,.013],"76dada",MILK)
        b.label([0,.063,.021],min(width*.881,.122*len(title)),.152,title,"eaf6fe",ts="sans")
        b.label([0,-.081,.021],min(width*.851,.053*len(subtitle)),.072,subtitle,"a0d5e9",ts="sans",weight=500)
        for t in TWO:
            for s in TWO:b.rod([s*width*.456,t*.162,.014],[s*width*.456,t*.162,.023],.0078,STEEL,METAL,m=7,cap=True)


def _big_light(b,x,z,angle,width,level,color):
    with b.at([x,level,z],angle):
        b.box([0,.045,0],[width,.127,.393],"152b47",METAL)
        for zz in [-.098,.098]:
            b.box([0,-.021,zz],[width*.96,.032,.042],color,MILK)
        b.light([0,-.156,0],7.37,color,.576)


def _blue_hall(b):
    # A 256 square metre footprint and 6.25 m water column give approximately 1,600 tonnes.
    octagon=Polygon([(30+x,39+z)for x,z in [(-6,-7.5),(6,-7.5),(9.4,-3.7),(9.4,3.7),(6,7.5),(-6,7.5),(-9.4,3.7),(-9.4,-3.7)]])
    outer=Polygon([(30+15.2*sin(t)/cos(pi/8),39+15.2*cos(t)/cos(pi/8)) for t in np.arange(8)*pi/4+pi/8])
    m=b.metadata
    shelter(b,30,39,30.39,30.39,7.32,base=-.59,wood=False)
    b.walk(outer.buffer(-.573).difference(octagon.buffer(.559)))
    b.walk(rect(28.612,23.265,31.388,24.733))
    b.slab(outer.difference(octagon),-.319,-.011,"293a55",SLATE)
    _floor(b,outer.difference(octagon),0,"243252",.18)
    # Flush guide bands and discreet dots. The unbroken exhibition floor has no tiled texture.
    for distance,width,tint in [(.6,.041,"648ba2"),(.581,.011,"aecacc"),(1.169,.021,"415d72")]:
        poly=octagon.buffer(distance,quad_segs=19).difference(octagon.buffer(distance-width,quad_segs=19))
        b.polygon(poly,.003,tint,METAL)
    for j,(x,z,a,L) in enumerate(_faces(outer)):
        north=abs(z-23.8)<.02
        if north:_entry(b,[x,-.017,z],a,L,7.52,"ジンベエザメ館　青の世界","WHALE SHARK  /  BLUE WORLD",3.417,ULTRA,CHALK,True)
        with b.at([x,0,z],a):
            if not north:
                b.box([0,3.625,0],[L+.132,7.791,.356],"e3e0d1",PLAIN)
                b.box([0,3.695,-.197],[L+.162,7.621,.077],"14233e",PLAIN)
                for i in range(9):
                    xx=(i-4)*L/9
                    b.box([xx,3.49,-.255],[.026,7.11,.036],"274261",METAL)
                    b.box([xx,.069,-.269],[L/9,.111,.07],"253856",METAL)
                    b.box([xx,.158,-.253],[L/9*.843,.011,.057],"4994bc",MILK)
                    b.box([xx,3.84,.193],[.029,7.31,.031],"c8c7bf",STONE)
                if j%2==0:
                    with b.at([0,0,-.34],pi):
                        _information(b,[0,1.471,0],"能登の海をめぐる","THE SEA OF NOTO",width=1.95)
            for v,c in [(7.52,"3386b5"),(7.104,"69b7cf"),(6.823,"2775a3")]:
                b.box([0,v,.224],[L+.53,.197,.398],c,METAL)
            b.box([L*.5,3.652,0],[.341,7.685,.433],"bec7c2",STONE)
            # Ceiling rafts with indigo and orchid wall washers as in the twilight room.
            for i in range(5):
                xx=(i-2)*L*.196
                b.box([xx,5.966,-2.128],[L*.192,.116,3.577],"2a3554" if i%2 else "232e50",METAL)
                if i%2:
                    for yy,r,c in [(5.863,.211,"708292"),(5.837,.183,"c8a1ea"),(5.815,.131,"dda6fa")]:
                        b.rod([xx,yy,-2.714],[xx,yy+.064,-2.714],r,c,METAL if r>.2 else MILK,m=19,cap=True)
                    b.light([xx,5.519,-2.714],7.944,"a974e3",.898)
            b.box([0,5.909,-.371],[L-.128,.032,.068],"7375de",MILK)
    # Hipped octagonal shell, folded seams and a real soffit.
    b.polygon(outer,7.254,"182944",PLAIN)
    with b.at([30,0,39]):
        for i in range(8):
            with b.at(O,i*pi/4):
                x=math.tan(pi/8)
                slope=[(15.91,7.397),(15.83,7.681),(14.371,7.887),(12.322,8.563),(7.934,9.734),(3.069,10.544),(.055,10.791)]
                b.grid([[[-r*x,y,r],[r*x,y,r]]for r,y in slope],"29699c",METAL)
                for j in range(23):
                    b.tube([[r*x*(2*j/23-1),y+.028,r]for r,y in slope],.023,"3783ab",METAL,m=5)
                b.beam([-15.93*x,7.392,15.912],[15.93*x,7.392,15.912],.18,.27,"2782ac",METAL,up=Y)
        b.lathe(O,[(10.41,.75),(10.808,.648),(10.862,.03)],"477e99",METAL,16)
    # Eight distinct viewpoints. Acrylic spans, steel reveals, apron lights and two low portholes.
    for j,(x,z,a,L) in enumerate(_faces(octagon)):
        big=z>45.
        side=abs(x-20.6)<.01
        h0,h1=(.208,5.51) if big else (1.101,5.337) if side else (.576,4.586)
        with b.at([x,0,z],a):
            b.grid([[[-L*.5,-.311,-.299],[L*.5,-.311,-.299]],[[-L*.5,5.962,-.299],[L*.5,5.962,-.299]]],
                   "1043a7",BLUE,n=Z,extra=1.)
            if j in [1,7]:
                with b.at([0,2.741,0]):_oculus(b,L+.14,5.976,1.559)
                b.box([0,5.974,0],[L+.158,.544,.34],MIDNIGHT,PLAIN)
            else:
                for a0,a1 in [(-.421,h0),(h1,6.521)]:
                    b.box([0,(a0+a1)*.5,0],[L+.143,a1-a0,.373],MIDNIGHT,PLAIN)
                    b.box([0,(a0+a1)*.5,-.193],[L+.139,a1-a0,.023],"0e628c",BLUE)
                    b.box([0,(a0+a1)*.5,.231],[L+.135,a1-a0,.111],"1e3255",METAL)
                for y in [h0,h1]:
                    b.box([0,y,.032],[L,.084,.437],"46638a",METAL)
                    b.box([0,y,.272],[L-.064,.016,.041],"5282a3",METAL)
                    b.box([0,y,-.189],[L,.024,.023],"5ca7cb",MILK)
                _panel(b,[0,(h1+h0)*.5,.083],L-.184,h1-h0,"92d4e8")
                for s in TWO:
                    xx=s*(L*.5-.134)
                    b.box([xx,2.949,0],[.279,6.695,.479],MIDNIGHT,METAL)
                    b.box([xx-s*.14,(h0+h1)*.5,.027],[.047,h1-h0,.431],"54748c",METAL)
                if not big:
                    _information(b,[0,h0-.269,.308],
                                 ["ジンベエザメ","トビエイ","ブリ","アジのなかま"][j%4],
                                 ["Rhincodon typus","Myliobatis tobijei","Seriola quinqueradiata","Carangidae"][j%4])
            b.box([0,.059,.258],[L+.176,.124,.289],"132437",METAL)
            b.box([0,.106,.416],[L-.113,.018,.033],"559ac9",MILK)
            for xx in np.linspace(-L*.46,L*.46,8 if big else 4):
                b.light([xx,1.119,.572],4.74,"188cca",.52)
            b.box([0,5.989,.998],[L+.736,.371,2.41],"21334e",METAL)
            b.box([0,5.8,1.792],[L+.62,.048,.057],"7995ce",MILK)
            if big:
                b.label([0,5.649,.296],3.419,.167,"青　の　世　界","93cde4",ts="sans")
                for xx in [-5.625,5.625]:
                    _information(b,[xx,1.021,.44],"ジンベエザメ","Rhincodon typus",width=1.051)
                    b.box([xx,.482,.393],[.074,.926,.081],"2b4760",METAL)
            elif not side:
                for t in np.linspace(-L*.414,L*.414,4):
                    b.rod([t,.021,.469],[t,.661,.469],.017,"708990",METAL,m=8)
                b.rod([-L*.42,.664,.469],[L*.42,.664,.469],.033,"849b9a",METAL,m=12,cap=True)
    # The lift in the western gallery is modelled with reversible physical stairs on both ends.
    b.box([17.751,.3825,39],[3.46,.765,5.8],"243553",SLATE,bevel=.025)
    b.walk(rect(16.158,36.084,19.327,41.916),.765)
    for s in TWO:
        x=17.751+1.649*s
        rail(b,[x,.765,36.111],[x,.765,41.889],.813,1.21,"81909c","364d61",True)
        b.barrier(x,39,.329,9.363)
        steps(b,[17.751,0,39+s*4.6],0 if s>0 else pi,3.457,5,.153,.34,"30405d",SLATE,True,.095,"7a9cad",True)
    # The interior volume is closed by a luminous water surface, not a still backdrop.
    b.polygon(octagon,5.952,"1353a2",BLUE)
    # Clip seabed to the true tank footprint.
    b.polygon(octagon,-.281,"9cb4b1",SEAFLOOR)
    for _ in range(135):
        x,z=U(21,39),U(31.8,46.2)
        if not octagon.contains(Point(x,z).buffer(.381)):continue
        r=U(.081,.342)
        reef_rock(b,[x,-.267,z],[r,r*.79,r*.914],choose(["838077","668579","546c78","7f888f"]))
    for x,z,w,h in [(23.156,35.67,1.26,1.337),(34.297,34.3,1.151,1.667),(35.416,43.43,1.14,1.514),
                    (26.278,43.191,1.163,.95),(30.177,37.551,1.876,1.82),(28.816,38.461,1.43,1.199)]:
        for _ in range(8):
            s=U(.32,.97)*w
            p=V(x+U(-.8,.8)*w,-.23,z+U(-.8,.8)*w)
            reef_rock(b,p,[s,s*U(.47,.921)*h,s*.74],choose(["627379","5b6471","4b695e","5f826b"]),True)
            if rnd()<.422:kelp(b,p,U(.412,.977)+s)
        bubbles(b,[x+.193,-.045,z+.27],5.895,n=43)
    # Distinct orbit bands. No animal is attached to the viewing pane.
    fish(b,WHALE,"whale",5.775,-.328,2.384,5.77)
    fish(b,SHOAL,"ray",-3.18,1.56,3.029,1.748)
    fish(b,SHOAL,"ray",-4.171,4.277,3.437,1.083)
    fish(b,SHOAL,"ray",6.22,1.313,1.57,1.237)
    for phase,y,count,r in [(-.861,3.987,61,6.279),(1.955,2.17,73,-3.423),
                            (-2.614,1.371,28,6.488),(.329,4.842,67,-5.264),(.349,1.198,35,6.465)]:
        shoal(b,SHOAL,"mackerel" if count%2 else "sardine",count,r,phase,y,.251,(.37,.427,.391))
    for i in range(15):
        fish(b,SHOAL,"amber",U(-5.061,-3.114),U(-pi,pi),U(3.66,4.66),U(.532,.978))
    for i in range(14):
        fish(b,SHOAL,"bream",U(6.011,6.887),U(-pi,pi),U(.686,1.171),U(.248,.527))
    b.msg("Blue World")


def _waterway(b,length,width,H,rise,radius,undersea=False):
    """An open arch from -length/2 to +length/2, surrounded by a single bent acrylic shell."""
    t=np.linspace(-pi/2,pi/2,95)
    xy=np.stack([np.sin(t),np.cos(t),0*t],1)
    curb=radius+.102
    length2=length*.5
    white="baddeb" if undersea else "a0c3d2"
    underside="235a95" if undersea else "142b53"
    path_color="438bb2" if undersea else "294778"
    wall=rect(-width*.5,-.441,width*.5,H+.04)
    opening=Polygon([(-radius,-.5),*[(radius*sin(q),rise+radius*cos(q)) for q in t],(radius,-.5)])
    panel=wall.difference(opening)
    outside=panel.difference(opening.buffer(.118))
    for side in TWO:
        # End-wall topology follows the arch. No hidden rectangular pane intersects the player.
        with b.at([0,0,side*length2],rx(-pi/2)):
            if undersea:
                b.polygon(panel,0,"126e9a",BLUE)
                b.polygon(panel,-side*.031,"e5e8db",PLAIN)
                b.polygon(panel.difference(opening.buffer(.331)),side*.044,"116493",BLUE)
            else:
                b.polygon(outside,0,"8dd9e1",ACRYLIC,group="glass")
                b.polygon(panel.difference(outside),-.011*side,"6995a4",METAL)
                b.polygon(panel.intersection(rect(-width/2,-.44,width/2,.393)),-.023*side,underside,METAL)
                b.polygon(panel.intersection(rect(-width/2,H-.293,width/2,H+.04)),-.021*side,underside,METAL)
        with b.at([0,0,side*(length2+.104)],0 if side>0 else pi):
            b.tube(xy*(radius+.068)+Y*rise,.099,"476775",METAL,m=10)
            b.tube(xy*(radius+.105)+Y*rise+Z*.086,.019,white,MILK,m=7)
            if undersea:
                b.box([0,3.167,.024],[4.391,.668,.244],"1c7998",METAL,bevel=.027)
                b.label([0,3.266,.151],2.631,.33,"トンネル水槽","fcffef",ts="sans")
                b.label([0,3.018,.151],1.66,.132,"DOLPHIN TUNNEL","c0edf3",ts="sans",weight=500)
            for s in TWO:
                b.box([s*(radius+.077),rise*.5,0],[.208,rise+.036,.181],"587889",METAL)
        if undersea:
            b.box([side*width*.5,H*.5-.089,0],[.13,H+.823,length+.011],"167897",BLUE)
        else:
            with b.at([side*width*.5,H*.5,0],side*pi/2):
                _panel(b,O,length,H,"a6dde3")
                for y in [-H*.5+.21,H*.5-.117]:
                    b.box([0,y,.021],[length,.462,.272],underside,METAL,bevel=.021)
                    b.box([0,y+.16,.171],[length,.014,.022],"69d6dc",MILK)
                for z in TWO:
                    b.box([length2*z,0,0],[.199,H,.21],underside,METAL)
                _information(b,[0,-H*.5+.751,.041],"日本海の魚たち","SEA OF JAPAN",width=1.334)
        # Low kick plates, continuous rails, translucent vertical viewing faces.
        b.box([side*curb,rise*.36,0],[.192,rise*.72,length],underside,METAL,bevel=.013)
        with b.at([side*radius,rise*.851,0],side*pi/2):
            _panel(b,O,length,rise*.325)
        for y,d,c in [(.068,.022,"346d8b"),(rise*.731,.027,"6b99bc"),(rise,.038,white)]:
            b.rod([side*radius,y,-length2],[side*radius,y,length2],d,c,METAL,m=9)
        _litline(b,[side*(radius-.033),rise*.557,-length2],[side*(radius-.033),rise*.557,length2],.009,"92dbea")
        for z in np.linspace(-length2,length2,10 if undersea else 5):
            b.rod([side*radius,.181,z],[side*radius,rise,z],.012,STEEL,METAL,m=7)
    curve=xy*radius+Y*rise
    b.grid([curve-Z*length2,curve+Z*length2],"86d4e4",ACRYLIC,n=np.stack([xy,xy]),group="glass")
    for z in np.linspace(-length2,length2,6 if undersea else 3):
        b.tube(curve+Z*z,.019,"87b5bd",METAL,m=7)
        b.tube(curve+Z*(z-.023),.006,"caeff4",MILK,m=5)
    b.box([0,-.061,0],[radius*2.05,.115,length],underside,METAL)
    _floor(b,rect(-radius,-length2,radius,length2),.001,path_color,1)
    for s in TWO:
        b.box([s*(radius-.214),.004,0],[.055,.006,length],"94bdc8",METAL)
        b.box([s*(radius-.266),.004,0],[.017,.006,length],"c9e3ed",MILK)
    for z in np.linspace(-length2+.711,length2-.711,8 if undersea else 5):
        b.light([0,rise+.819,z],5.022,"77d7f1",.41)
    b.box([0,H+.031,0],[width,.062,length],"2facc5" if undersea else "288eba",BLUE)
    for s in TWO:
        for z in np.linspace(-length2+.989,length2-.989,8):
            x=s*U(radius+1.091,width*.5-1.165)
            for j in range(5):
                px=x+U(-.361,.361);pz=z+U(-.358,.358)
                limit=min(length2-abs(pz),width*.5-abs(px),abs(px)-radius-.136)
                r=min(U(.371,.991),.744*limit)
                reef_rock(b,[px,-.211,pz],
                           [r,r*U(.743,1.689),r*.872],choose(["566e75","5c8181","77826b","635e4f"]),True)
            kelp(b,[x-.17,-.184,z+.251],U(1.55,2.284))
            if rnd()<.51:bubbles(b,[x+.33,-.118,z-.384],H-.03,29)
        for j in range(43):
            z=U(-length2+.187,length2-.187)
            x=s*U(radius+.291,width*.5-.291)
            r=min(U(.047,.296),.533*min(length2-abs(z),width*.5-abs(x),abs(x)-radius-.107))
            reef_rock(b,[x,-.171,z],[r,r*.81,r*1.48],"718589")
    b.box([0,-.323,0],[width,.218,length],"adbbb1",SEAFLOOR)


def _dolphin_tunnel(b):
    # The north-west octagonal pool. 22 m is the official passage length.
    shelter(b,-8,-43,23.99,22.19,5.84,base=-.527,wood=False)
    b.walk(rect(-8.99,-54.56,-7.01,-31.44))
    with b.at([-8,0,-43]):
        _waterway(b,22,23.977,5.756,.693,1.596,True)
        # External cladding and stainless top rails of the raised display.
        for s in TWO:
            b.box([12.123*s,2.925,0],[.142,5.99,22.493],"e2e5dd",PLAIN)
            for j in range(12):
                b.box([s*12.234,2.925,(j-5.5)*1.858],[.098,5.921,.093],"bcc4c2",PLAIN)
            for a0 in [0,pi/2]:
                with b.at(O,a0):
                    z=11.074 if a0==0 else 12.14
                    w=24.49 if a0==0 else 22.351
                    for y,d,c in [(5.88,.276,"479abe"),(5.692,.133,"89c6cb"),(.137,.147,"79979a")]:
                        if y<1 and a0==0:continue
                        b.box([0,y,z*s],[w,d,.268],c,METAL)
                    for x in np.linspace(-w*.5,w*.5,17):
                        b.rod([x,5.92,z*s],[x,6.681,z*s],.016,STEEL,METAL,m=7)
                    for h in [6.21,6.69]:
                        b.rod([-w*.5,h,z*s],[w*.5,h,z*s],.021,STEEL,METAL,m=8)
        for s in TWO:
            with b.at([0,0,s*11.12],0 if s>0 else pi):
                for side in TWO:
                    x=side*5.17
                    _information(b,[x,1.513,.014],"イルカたちの楽園","DOLPHIN PARADISE","226681",width=2.297)
                    b.box([side*2.371,2.672,.074],[.111,5.35,.131],"88afbd",METAL)
                    for j in range(7):
                        xx=side*(3.171+j*1.267)
                        b.box([xx,2.721,.01],[.021,5.435,.072],"bcc9c5",METAL)
                        b.box([xx,.191,.039],[1.265,.352,.096],"adc3bb",PLAIN)
                for x in [-2.317,2.317]:
                    b.box([x,2.213,.27],[.221,.422,.18],"d1e6dc",MILK,bevel=.029)
                    b.light([x,2.06,.429],4.33,"ecffe4",.33)
    fish(b,TUNNEL,"dolphin",6.346,.118,3.724,2.853)
    fish(b,TUNNEL,"dolphin",5.937,.583,4.132,2.353)
    fish(b,TUNNEL,"dolphin",6.817,3.328,3.476,2.578)
    fish(b,TUNNEL,"dolphin",6.384,3.983,4.441,2.54)
    for a,y,r in [(.55,3.11,-7.459),(3.216,3.211,-6.111),(-1.31,4.553,-4.153),(2.011,4.056,2.993)]:
        shoal(b,TUNNEL,"sardine",43,r,a,y,.224,(.659,.452,.23))
    for i in range(11):
        fish(b,TUNNEL,"amber",-5.051,U(-pi,pi),U(3.11,3.821),U(.42,.667))
    b.msg("22 m tunnel")


def _reef_portal(b):
    # Cross the gallery tank at right angles to the separate dolphin tunnel.
    with b.at([1,0,13],pi/2):
        _waterway(b,10.,10.,4.722,.866,1.413)
    b.walk(rect(-4.651,12.153,6.651,13.847))
    for r,a,y,ct in [(3.813,-1.24,2.682,43),(-3.81,.714,3.491,51),(-3.146,2.461,3.261,67),(2.915,.064,4.146,41)]:
        shoal(b,REEF,"sardine",ct,r,a,y,.211,(.383,.579,.249))
    for i in range(23):
        fish(b,REEF,choose(["stripe","bream"]),U(2.74,4.37),U(-pi,pi),U(2.511,3.994),U(.237,.421))
    fish(b,REEF,"ray",2.752,.917,3.041,1.221)
    for s in TWO:
        with b.at([1+5.119*s,0,13],s*pi/2):
            b.barrier(3.339,.277,2.224,.529)
            _information(b,[3.339,.899,.311],"のと海遊回廊","NOTO MARINE GALLERY","1f557d",1.85)
            for x in [-4.872,4.872]:
                b.rod([x,.02,0],[x,4.917,0],.178,"1c3753",METAL,m=21,cap=True)
                for y in [.35,.418,4.62]:b.ring([x,y,0],.179,.016,"78b5c9",METAL,22,6)
        for z in [7.805,18.195]:
            b.light([1+2.045*s,1.53,z],5.75,"71d8ef",.671)


def _jelly(b,p,scale,c,extra):
    with b.at(p,group="glass"):
        u,v=np.meshgrid(np.linspace(0,tau,27),np.linspace(.023,pi*.577,13))
        q=np.stack([np.cos(u)*np.sin(v),.536*np.cos(v)+.046*np.cos(u*10.)*np.sin(v)**4,
                    np.sin(u)*np.sin(v)],-1)*scale
        b.grid(q,c,DRIFT,smoothx=True,extra=extra)
        for i in range(6):
            a=i*1.047
            z=np.linspace(0,1,13)
            off=U(-1.3,2.4)
            reach=U(.317,.749)
            u=a+z*1.1
            pts=np.stack([np.cos(u)*(.417+.184*np.sin(z*11.+off)),-.021-z*reach*3.,
                          np.sin(u)*.389+.134*np.cos(z*11.+off)],1)*scale
            b.tube(pts,np.linspace(.048,.008,len(z))*scale,c,DRIFT,m=5,extra=extra)
        for i in range(4):
            pts=np.stack([.24*np.cos(i*pi/2+z*1.41),.221+.114*np.sin(6.28*z),.24*np.sin(i*pi/2+z*1.41)],1)
            b.tube(pts*scale,.053*scale,"f5daff",DRIFT,m=6,extra=extra)


def _medusae(b):
    for j,(x,z,tint,glow) in enumerate([(-20.,-11.44,"652858","ff8cdd"),(-16.282,-11.739,"1a567f","82e7fc"),
                                          (-12.622,-11.44,"443280","c4a8ff"),(-19.495,-5.759,"15587a","80e4ea"),
                                          (-13.174,-5.816,"6f294d","ffc4a7")]):
        with b.at([x,0,z]):
            b.barrier(0,0,2.227,2.227)
            for v in [0,3.331]:
                b.lathe(O,[(v,.008),(v,1.101),(v+.041,1.121),(v+.161,1.097),(v+.213,.916),(v+.219,.008)],
                        "162446",METAL,m=54)
                b.ring([0,v+.147,0],1.094,.019,glow,MILK,64,6)
            with b.at(O,group="glass"):arc(b,.885,.203,3.343,0,tau,"9de2ec",ACRYLIC,64)
            arc(b,.869,.205,3.337,0,tau,tint,BLUE,64,1.)
            for y in [.206,3.339]:
                b.rod([0,y,0],[0,y+.017,0],.856,tint,BLUE,m=49,cap=True)
            for _ in range(11):
                t=U(0,tau);r=U(.163,.626)
                _jelly(b,[r*sin(t),U(.706,3.079),r*cos(t)],U(.087,.191),glow,rnd())
            bubbles(b,[.391,.213,.217],3.111,19)
            b.light([0,.563,0],4.533,glow,.677)
            b.light([0,2.899,0],4.433,glow,.721)
            if j<3:
                _information(b,[0,.509,.997],["ミズクラゲ","アカクラゲ","タコクラゲ"][j],
                             ["Aurelia","Chrysaora","Mastigias"][j],"314c69",.936)
                b.box([0,.256,.985],[.032,.49,.039],"345169",METAL)
    # Reflections of the tanks in the dark metal soffit.
    b.box([-16.396,3.631,-8.627],[16.617,.269,17.758],"262442",METAL)
    for x in np.linspace(-23.552,-10.61,8):
        b.box([x,3.493,-8.624],[.023,.014,17.449],"533970",METAL)
    for z in [-16.623,-8.437,-.712]:
        for x in [-21.931,-16.36,-10.712]:
            b.rod([x,3.427,z],[x,3.48,z],.094,"dc94e9",MILK,m=13,cap=True)
    b.label([-16.311,2.459,-17.778],4.683,.431,"クラゲの光アート","c4dfef",ts="sans")
    b.label([-16.311,2.084,-17.777],2.927,.165,"JELLYFISH LIGHT ART","acb5d8",ts="sans",weight=400)


def _star(b,p,r,c,a):
    with b.at(p,a):
        u,v=np.meshgrid(np.linspace(0,tau,81),np.linspace(.0,1,9))
        edge=.41+.59*(.5+.5*np.cos(u*5))**3.25
        h=(.047+.196*(1-v**1.812))*(1+.097*np.cos(5*u))
        q=np.stack([v*edge*np.cos(u),h,v*edge*np.sin(u)],-1)*r
        b.grid(q,c,SEAFLOOR,extra=1.,smoothx=True,shade=.793+.343*(1-v))
        b.grid([q[-1],q[-1]*[1,0,1]],c,SEAFLOOR,extra=1.)
        for j in range(5):
            angle=j*tau/5
            for t in [.287,.438,.593,.733,.854]:
                pos=r*V(cos(angle)*t,.051+.213*(1-t**1.812),sin(angle)*t)
                b.ellipsoid(pos,[r*.025]*3,"ffd69a",SEAFLOOR,m=5,n=3,extra=1.)


def _urchin(b,p,r):
    with b.at(p):
        b.ellipsoid(O,[r*.813,r*.77,r*.813],"211929",SEAFLOOR,m=12,n=7,extra=1)
        for i in range(94):
            a=i*2.4; y=U(-.287,1.); w=sqrt(1-y*y)
            n=V(w*cos(a),y,w*sin(a))
            b.rod(n*r*.571,n*r*U(.904,1.327),r*.048,choose(["2a2230","312039","4e3042"]),
                  SEAFLOOR,s=.0003,m=4,extra=1.)


def _conch(b,p,r):
    with b.at(p,rot(U(0,tau))@rz(.872)):
        theta,t=np.meshgrid(np.linspace(0,tau,13),np.linspace(0,tau*3.36,57))
        rad=.74*np.exp(-.161*t)
        x=np.cos(t)*(rad+.101+rad*.718*np.cos(theta));z=np.sin(t)*(rad+.101+rad*.718*np.cos(theta))
        y=.048*t+.558*rad*np.sin(theta)
        q=np.stack([x,y,z],-1)*r
        b.grid(q,"c99253",SEAFLOOR,shade=.87+.236*np.sin(t*17.43),smoothx=True,extra=1.)
        b.tube(q[0],r*.041,"f6dfc2",SEAFLOOR,m=5,extra=1.)


def _cucumber(b,p,r,a):
    with b.at(p,a):
        t=np.linspace(-1,1,14)
        q=r*np.stack([t,t*0,.131*np.cos(t*3.71)],1)
        b.tube(q,r*.283*np.sqrt(np.maximum(.03,1.-t**4)),"534631",SEAFLOOR,m=13,extra=1.)
        for _ in range(31):
            x=U(-.85,.85);a=U(.21,pi-.21)
            p=r*V(x,0,.131*cos(x*3.71));n=r*V(0,sin(a),cos(a))
            b.rod(p+n*.189,p+n*U(.27,.349),r*.053,"786244",SEAFLOOR,s=.0011,m=5,extra=1.)


def _crab(b,p,r):
    with b.at(p,U(-1.,1.)):
        b.ellipsoid(O,[r,r*.423,r*.74],"be5d39",SEAFLOOR,m=17,n=9,extra=1.)
        for side in TWO:
            for j in range(4):
                x=side*(1.232-.111*j)
                a=.3-j*.234
                b.tube(A([[x*.47,0,a],[x,.183,a*1.548],[x*1.34,-.073,2.06*a],
                          [x*1.31,-.301,2.81*a]])*r,[r*.088,r*.079,r*.051,.0011],
                       "a54d2b",SEAFLOOR,m=6,extra=1.)
            b.tube(A([[.41*side,.09,.324],[1.202*side,.211,.836],[.949*side,.312,1.203]])*r,
                   [.119*r,.138*r,.167*r],"cf7141",SEAFLOOR,m=7,extra=1.)
            b.ellipsoid(V(.931*side,.327,1.11)*r,[r*.187,r*.19,r*.317],"d96b38",SEAFLOOR,m=12,n=7,extra=1.)
            b.ellipsoid(V(.298*side,.268,.597)*r,[r*.086]*3,"261728",SEAFLOOR,m=7,n=4,extra=1.)


def _touch(b):
    # Coordinates are local to the pale-blue bay. The water plane follows the scalloped coping.
    with b.at([7.66,0,-7.807]):
        W=4.79
        b.box([0,1.628,-.71],[2*W+.384,3.266,.239],"7cb6d6",PLAIN)
        b.box([0,3.172,1.163],[2*W+.825,.186,4.112],"e5dfd1",PLAIN)
        for s in TWO:
            b.box([s*(W+.042),1.537,1.128],[.202,3.09,3.902],"e8dfd2",PLAIN)
            b.barrier(s*W,1.076,.675,4.728)
            b.box([s*(W-.143),1.636,.342],[.153,3.053,1.808],"92bfd6",PLAIN)
            b.box([s*W,1.487,3.079],[.24,2.986,.312],"bab5ae",METAL)
        b.barrier(0,-.714,2*W+.479,.481)
        b.box([0,2.871,3.024],[W*2+.71,.562,.349],"e7e2d5",PLAIN)
        b.label([0,2.935,3.205],2.796,.348,"ふれあい水槽","3e6259",ts="sans")
        b.label([0,2.724,3.205],2.196,.107,"TOUCH POOL","448392",ts="sans",weight=500)
        for x in np.linspace(-4.11,4.11,6):
            b.box([x,3.049,.883],[1.18,.063,.317],"e7e3d6",METAL)
            b.box([x,2.997,.883],[1.113,.06,.298],"fff6de",MILK)
            b.light([x,2.634,1.173],3.49,"fff5de",.927)
        # Continuous eroded limestone. Positions are sampled once across the whole basin.
        xx=np.linspace(-W,W,139)
        def shore(u):
            return 1.497+.186*np.sin(u*1.152+.51)+.094*np.sin(u*2.716)+.036*np.cos(u*4.38)
        x,v=np.meshgrid(xx,np.linspace(0,1,42))
        z=.517-.613*v-.23*v*v+.078*np.sin(3.7*x+4.14*v)+.067*np.sin(8.2*x-13.1*v)
        wear=.038*np.sin(14*x+8*v)+.032*np.cos(6*x-17*v)+np.random.uniform(-.047,.047,x.shape)
        y=.387+v*(1.81+.126*np.cos(x*.96)+.119*np.sin(1.78*x+.42)+.058*np.sin(x*2.279))
        b.grid(np.stack([x,y+wear*.322,z+wear],-1),"b5a386",STONE,shade=.913+wear*1.21+.037*np.cos(z*32.))
        slope=np.stack([x[-1],y[-1]+wear[-1]*.322,z[-1]+wear[-1]],-1)
        b.grid([slope,slope*[1,1,0]+[0,-.183,-.723]],"bcaa94",STONE)

        z=shore(xx)
        for i in range(14):
            u=(i+.5)/14*W*2-W
            d=float(shore(u))
            b.barrier(u,(d-.412)*.5,W*2/14+.017,d+1.361)
        rim=[]
        for yy,offset in [(-.12,.233),(.348,.234),(.603,.223),(.644,.198),(.658,.143),(.655,.048),(.631,.012),(.556,.01),(.411,-.03)]:
            rim.append(np.stack([xx,np.full(len(xx),yy)+np.random.uniform(-.004,.004,len(xx)),z+offset],-1))
        b.grid(rim,"a48c6a",STONE,shade=np.broadcast_to(A([.584,.746,.813,.963,1.087,1.052,.948,.864,.772])[:,None],(9,len(xx))))
        def row(y,z):return np.stack([xx,np.full(len(xx),y),z+0*xx],-1)
        b.grid([row(.411,-.342),row(.411,z+.106)],"e4cc99",SEAFLOOR,n=Y,extra=1.)
        b.grid([row(.551,-.29),row(.551,z+.012)],"bce4dc",ACRYLIC,n=Y,extra=1.,group="glass")
        for x in [-3.337,.159,3.281]:
            xx1=x+.162;g=float(shore(xx1))-.394
            b.box([xx1,.417,g],[.337,.014,.236],"c7bf9a",SEAFLOOR,extra=1.)
            for j in range(9):
                for i in range(13):
                    b.rod([xx1-.144+i*.024,.422,g-.088+j*.022],[xx1-.144+i*.024,.427,g-.088+j*.022],.0041,
                          "7a7864",SEAFLOOR,m=5,cap=True,extra=1)
        for i in range(9):
            u=U(-4.427,4.427)
            reef_rock(b,[u,.431,.644],[U(.078,.173),U(.052,.134),U(.059,.119)],"968a77",False,1.)
        for xx1 in np.linspace(-4.41,4.41,39):
            if min(abs(xx1-x)for x in [-3.177,.33,3.439])<.222:continue
            z=U(.814,float(shore(xx1))-.139)
            if z<.813:z=.817
            a=rnd()
            if a<.26:_star(b,[xx1,.415,z],U(.087,.124),choose(["d87543","be5147","bf8c45","706987"]),U(0,tau))
            elif a<.47:_urchin(b,[xx1,.448,z],U(.042,.058))
            elif a<.68:_conch(b,[xx1,.459,z],U(.041,.071))
            elif a<.89:_cucumber(b,[xx1,.441,z],U(.092,.134),U(0,tau))
            else:_crab(b,[xx1,.446,z],U(.039,.051))
        for i in range(112):
            x=U(-4.513,4.51);r=U(.007,.029)
            b.ellipsoid([x,.412,U(.568,1.167)],[r,.5*r,.71*r],choose(["917650","ad9d75","a2a273","937855"]),SEAFLOOR,
                        m=6,n=4,extra=1.)
        # Photographed yellow title card, handwritten-style text and species samples.
        b.box([0,1.856,.351],[2.158,.61,.055],"efb83b",PLAIN,bevel=.019)
        for x in [-.876,.876]:
            b.rod([x,1.848,-.432],[x,1.848,.34],.023,FERRIC,METAL,m=7)
        b.label([0,1.923,.386],1.829,.332,"ふれあい水槽","242329",ts="sans")
        b.label([0,1.698,.386],1.538,.111,"海の生きものにさわってみよう","604129",ts="sans")
        for j,(x,label) in enumerate([(-3.748,"ムラサキウニ"),(-2.899,"マナマコ"),(-1.677,"ヒトデ"),
                                       (.26,"イトマキヒトデ"),(1.513,"サザエ"),(2.697,"カニ"),(3.737,"ヤドカリ")]):
            y=1.097+.07*sin(x*3)
            b.rod([x,y,-.273],[x,y,.631],.018,FERRIC,METAL,m=7)
            with b.at([x,y,.641],rx(-.249)):
                b.box([0,0,0],[.492,.241,.028],"e8ae48",PLAIN,bevel=.008)
                b.box([0,0,.017],[.464,.211,.012],"fff8df",PLAIN)
                b.label([0,-.052,.029],min(.431,len(label)*.059),.072,label,"352e2a",ts="sans")
                with b.at([0,.043,.03],rx(pi/2)):
                    if j==0:_urchin(b,O,.038)
                    elif j==1:_cucumber(b,O,.094,.18)
                    elif j in [2,3]:_star(b,O,.066,"b94e41" if j==2 else "a47a4f",.572)
                    elif j==5:_crab(b,O,.032)
                    else:_conch(b,O,.041)
        for i in range(2):
            b.box([-.49+1.199*i,.051,2.429],[1.121,.102,.741],"8d9699",METAL,bevel=.023)
            b.box([-.49+1.199*i,.104,2.429],[1.092,.02,.694],"99b7bd",PLAIN,bevel=.009)
            x=7.66-.49+1.199*i
            b.walk(rect(x-.568,-5.733,x+.568,-5.02),.114)
    b.msg("Touch pool")


def _bench(b,p,width=2.413,angle=0):
    with b.at(p,angle):
        b.barrier(0,0,width+.162,.756)
        for side in TWO:
            for a in TWO:
                b.rod([side*width*.385,.025,a*.161],[side*width*.385,.427,a*.161],.032,STEEL,METAL,m=9)
                b.rod([side*width*.385,.006,a*.161],[side*width*.385,.044,a*.161],.062,FERRIC,METAL,m=12)
            b.box([side*width*.385,.376,0],[.112,.051,.51],"566576",METAL)
        for i in range(6):
            b.box([0,.438,(i-2.5)*.084],[width,.063,.081],"456981",METAL,bevel=.01)


def _main_hall(b):
    outline=Polygon([(-25,-18),(21,-18),(21,21),(-10,21),(-10,5),(-25,5)])
    basin=rect(-4,8,6,18)
    walk=outline.buffer(-.382,join_style=2).difference(basin.buffer(.436))
    b.walk(walk)
    b.walk(rect(20.371,12.836,21.645,15.564))
    for x in [-8,16]:b.walk(rect(x-1.381,-18.573,x+1.381,-17.461))
    shelter(b,5.5,1.5,31,39,5.216,base=-.536,wood=False)
    shelter(b,-17.5,-6.5,15.012,23,5.211,base=-.263,wood=False)
    # Clear floor reaches the acrylic without a join line.
    b.slab(outline.difference(basin),-.316,-.013,"354561",SLATE)
    _floor(b,outline.difference(basin),0,"224267",1)
    # Separate warm touch bay, indigo jellyfish stage and observation aisle.
    b.polygon(rect(-24.76,-17.787,-8.141,.263),.003,"272443",METAL)
    b.polygon(rect(2.41,-8.664,12.83,-3.886),.004,"ddd8cb",SLATE)
    b.polygon(outline,5.182,"24395a",METAL)
    b.slab(outline.buffer(.359,join_style=2),5.188,5.522,"98abae",METAL)
    b.slab(outline.buffer(.604,join_style=2),5.519,5.617,"4695b1",METAL)
    for i in range(16):
        b.box([5.302,5.621,-16.461+i*2.346],[30.84,.082,.074],"bdccc4",METAL)
    # Exact portal positions are shared with the deck and covered connections.
    _entry(b,[21,0,14.2],pi/2,13.599,5.29,"水族館　本館","NOTOJIMA AQUARIUM",3.43,"22688c",dark=True)
    _entry(b,[-8,0,-18],pi,11.78,5.29,"のと海遊回廊","NOTO MARINE GALLERY",3.5,"28668d",dark=True)
    _entry(b,[16,0,-18],pi,9.995,5.29,"展望テラス","BAY TERRACE",3.38,"27648b",dark=True)
    walls=[(-25,-6.5,-pi/2,23.321),(-17.5,5,0,15.349),(-10,13,-pi/2,16.341),(5.5,21,0,31.338),
           (21,-5.3,pi/2,25.456),(-19.449,-18,pi,11.237),(4.446,-18,pi,13.19)]
    for x,z,a,w in walls:
        with b.at([x,0,z],a):
            b.box([0,2.611,0],[w,5.379,.327],"e4e6d9",PLAIN)
            b.box([0,2.561,-.187],[w,5.373,.062],"192b4c",METAL)
            b.box([0,.113,-.231],[w,.228,.054],"233a56",METAL)
            for q in np.linspace(-w*.482,w*.482,int(w/1.268)+1):
                b.box([q,2.568,.179],[.023,5.232,.039],"c0c9c5",STONE)
                b.box([q,2.568,-.232],[.022,5.232,.039],"293e5b",METAL)
            for y,d,c in [(4.926,.294,"3f91af"),(4.702,.121,"a4c5ca"),(.346,.556,"aebdb7")]:
                b.box([0,y,.205],[w,d,.128],c,PLAIN)
            for y in [.261,4.339]:
                b.box([0,y,-.251],[w-.062,.027,.028],"4d91c0",MILK)
    for x,z,a,w,label,sub in [
        (-24.672,-7.349,pi/2,4.447,"クラゲの光アート","JELLYFISH LIGHT ART"),
        (15.649,20.661,pi,4.764,"のと海遊回廊","NOTO MARINE GALLERY"),
        (20.672,-3.733,-pi/2,3.379,"ふれあい水槽","TOUCH POOL")]:
        with b.at([x,1.952,z],a):_information(b,O,label,sub,"294778",w)
    # LED projection ceiling follows the gallery. The water shaders move with the fish.
    _floor(b,rect(-9.627,4.663,20.64,20.693),5.12,"215383",1.)
    for x in [-7.44,1.7,9.569,17.12]:
        for z in [4.831,20.214]:_big_light(b,x,z,0,4.721,4.769,"74c3e4")
    for x in [-6.732,-1.69,4.194,10.855,16.742]:
        for z in [-15.117,-10.181,.366]:
            _big_light(b,x,z,0,3.731,4.729,"92bcd9" if z<0 else "75cbe7")
    for x,z in [(-6.727,4.972),(7.608,6.03),(18.569,6.269),(-6.723,19.22),(7.611,19.366),
                (-6.812,-13.829),(.183,-13.21),(12.913,-13.611)]:
        b.rod([x,.0,z],[x,5.267,z],.257,"283f61",METAL,m=23)
        b.barrier(x,z,.847,.847)
        for h,r,c in [(.142,.279,"395778"),(.321,.268,"66899c"),(4.81,.319,"607e9f")]:
            b.rod([x,h-.081,z],[x,h+.081,z],r,c,METAL,m=18)
    for p,a in [([14.53,0,19.561],0),([-22.623,0,3.726],0),
                ([-1.275,0,-16.693],0),([19.114,0,-4.863],pi/2)]:
        _bench(b,p,2.121,a)
    # Along the passage the dark cylinder wall screens the brighter rock pool.
    b.box([-8.318,1.77,-6.65],[.181,3.52,12.932],"192946",METAL)
    b.barrier(-8.318,-6.65,.513,13.31)
    for z in np.linspace(-12.829,-.64,9):
        b.box([-8.198,1.79,z],[.064,3.591,.113],"315570",METAL)
    _reef_portal(b)
    _medusae(b)
    _red_bream(b)
    _touch(b)
    b.msg("Exhibition gallery")


def _checker_plate(b,y,r,density):
    """Pressed radial edge and diamond tread cut into the circular steel footboards."""
    b.rod([0,y-.025,0],[0,y,0],r,"a69d8b",METAL,m=96,cap=True)
    b.ring([0,y,0],r-.009,.008,"ddd1bb",METAL,108,5)
    for i in range(2):
        with b.at(O,(i-.5)*pi/2):
            for x in np.arange(-r+.023,r-.023,density):
                z=sqrt((r-.015)**2-x*x)
                if z<.023:continue
                b.box([x,y+.0014+i*.0004,0],[.004,.0034,2*z],"ccc2ae",METAL)
    for a in np.arange(16)*tau/16:
        x,z=(r-.031)*sin(a),(r-.031)*cos(a)
        b.rod([x,y,z],[x,y+.005,z],.0069,"747469",METAL,m=7,cap=True)


def _scope(b,x,z,angle=-.197):
    # The pale blue coin binoculars on the sea-facing corner of the red aggregate terrace.
    # The two concentric steps are both physical walking surfaces.
    for radius,h in [(1.283,.151),(.968,.347)]:
        b.walk(Point(x,z).buffer(radius-.018,quad_segs=30),h)
    with b.at([x,0,z],angle):
        for radius,y,h,t in [(1.283,0,.151,.032),(.968,.151,.347,.026)]:
            b.lathe(O,[(y,radius-.035),(h-.037,radius-.033),(h-.024,radius-.019)],
                    "b3b2a6",GRANITE,m=98)
            b.ring([0,h-.033,0],radius-.022,.011,FERRIC,METAL,92,5)
            _checker_plate(b,h,radius,t)
        b.barrier(0,0,1.041,1.041)
        b.lathe(O,[(.342,.121),(.357,.121),(.371,.103),(.52,.103),(.531,.112),
                   (.632,.112),(.651,.094)],"516969",METAL,42)
        _checker_plate(b,.677,.478,.027)
        b.ring([0,.679,0],.082,.012,"c7c8be",METAL,44,6)
        # Powder-coated column, with narrow weathering below the service cover.
        a,t=np.meshgrid(np.linspace(0,tau,53),np.linspace(0,1,39))
        v=.676+t*.869
        stain=np.exp(- ((a-1.63-.058*np.sin(t*19.))/(.084+.071*t))**2)*np.clip(1.26*t+.13,0,1)
        coat=C("58c4ce")*(1-stain[...,None]) + C("896f51")*stain[...,None]
        b.grid(np.stack([.087*np.cos(a),v,.087*np.sin(a)],-1),coat,METAL,smoothx=True)
        b.lathe(O,[(1.488,.093),(1.524,.096),(1.555,.089),(1.591,.062),(1.602,.049),(1.633,.049)],
                "55cbd4",GLAZE,41)
        for y,c in [(1.494,"579895"),(1.525,"83e0dd"),(1.602,"546c70"),(1.628,"b6d5ce")]:
            b.ring([0,y,0],.094 if y<1.58 else .055,.0058,c,METAL,36,6)
        b.box([0,1.331,.057],[.162,.259,.161],"4ab8c3",METAL,bevel=.024)
        b.box([0,1.313,.14],[.141,.179,.014],"79d1d5",METAL,bevel=.008)
        b.box([0,1.441,.122],[.171,.072,.043],"e5dbbd",METAL,bevel=.006)
        b.label([0,1.456,.145],.133,.024,"双眼望遠鏡","474337",ts="sans")
        b.label([0,1.421,.145],.117,.022,"１００円","524332",ts="sans")
        for xx,yy in [(-.05,1.38),(.05,1.38),(.05,1.244),(-.05,1.244),(0,1.354)]:
            b.rod([xx,yy,.14],[xx,yy,.15],.0057,"546b70",METAL,m=8,cap=True)
        b.rod([.068,1.262,.089],[.096,1.262,.089],.019,"526467",METAL,m=11,cap=True)
        # Forked yoke, through axle, end caps, pivot pin, switch box and coin slot.
        b.box([0,1.659,0],[.252,.063,.089],"54c8d0",GLAZE,bevel=.016)
        for s in TWO:
            b.tube([[s*.056,1.659,0],[s*.105,1.659,0],[s*.151,1.667,0],[s*.17,1.713,0],[s*.17,1.806,0]],
                   [.031,.032,.032,.031,.029],"51ccd3",GLAZE,m=12,fac=4)
            b.rod([s*.112,1.804,0],[s*.198,1.804,0],.034,"4f7782",METAL,m=21,cap=True)
            b.rod([s*.186,1.804,0],[s*.201,1.804,0],.027,"d7e9e5",METAL,m=18,cap=True)
            b.rod([s*.199,1.804,0],[s*.207,1.804,0],.013,"9fa699",METAL,m=6,cap=True)
        b.box([.179,1.757,.003],[.094,.253,.156],"5dd3dc",METAL,bevel=.011)
        b.box([.173,1.765,.084],[.073,.185,.019],"e9e3d4",METAL,bevel=.005)
        b.box([.171,1.795,.096],[.008,.033,.006],"383f47",METAL,bevel=.002)
        b.rod([.172,1.731,.091],[.172,1.731,.111],.018,"3b4850",METAL,m=12,cap=True)
        b.rod([.172,1.731,.106],[.172,1.731,.114],.011,"8fa2a6",METAL,m=10,cap=True)
        # The twin eyecups face the land. The larger objectives look out over Nanao Bay.
        with b.at([0,1.814,0],rx(-.091)):
            b.box([0,-.012,-.033],[.262,.113,.283],"45c2ca",GLAZE,bevel=.037)
            b.box([0,.046,-.038],[.266,.044,.304],"edeee2",METAL,bevel=.016)
            b.box([0,.022,-.039],[.271,.008,.308],"7ebabc",METAL,bevel=.004)
            for s in TWO:
                for x,y,z,length,r,c,k in [
                    (.066,0,-.199,.067,.059,"69cfd5",GLAZE),
                    (.066,0,-.235,.018,.053,"a1baba",METAL),
                    (.066,0,-.243,.009,.043,"163e54",GLAZE),
                    (.066,.004,-.247,.006,.036,"28607b",GLAZE),
                    (.033,.019,.108,.063,.029,"a5bcc0",METAL),
                    (.033,.019,.143,.032,.027,"202c35",PLAIN),
                    (.033,.019,.16,.009,.019,"475e71",GLAZE)]:
                    b.rod([x*s,y,z-length*.5],[x*s,y,z+length*.5],r,c,k,m=25,cap=True)
                for zz in [.132,.143,.153]:
                    b.ring([s*.033,.019,zz],.027,.0017,"161f29",METAL,23,5,rx(pi/2))
                b.ring([s*.066,0,-.245],.046,.003,"2a353b",METAL,29,6,rx(pi/2))
                b.ellipsoid([s*.066+.009,.014,-.251],[.01,.003,.0018],"9ccee2",GLAZE,m=11,n=6)
                b.ellipsoid([s*.033+.005,.025,.165],[.004,.0024,.001],"a8dcee",GLAZE,m=8,n=4)
            b.rod([0,.002,.066],[0,.005,.123],.014,"61747d",METAL,m=13,cap=True)


def _seat_lattice(b,p,angle):
    color="eff1e9"
    with b.at(p,angle):
        b.barrier(0,.027,.691,.741)
        for s in TWO:
            for t in TWO:
                b.tube([[s*.205,.017,t*.209],[s*.19,.184,t*.177],[s*.154,.345,t*.177],[s*.172,.447,t*.175]],
                       [.009,.011,.012,.014],color,METAL,m=7,fac=2)
                b.rod([s*.205,0,t*.209],[s*.205,.023,t*.209],.014,STEEL,METAL,m=7,cap=True)
            b.tube([[s*.171,.434,.174],[s*.143,.573,.209],[s*.166,.746,.244],[s*.193,.886,.26]],
                    [.014,.011,.012,.012],color,METAL,m=8,fac=3)
            b.rod([s*.193,.443,-.189],[s*.193,.443,.191],.012,color,METAL,m=7)
            b.rod([-.193,.443,s*.191],[.193,.443,s*.191],.012,color,METAL,m=7)
        for i in range(10):
            q=-.171+i*.038
            b.rod([-.191,.441,q],[.191,.441,q],.006,color,METAL,m=5)
            b.rod([q,.448,-.191],[q,.448,.191],.006,color,METAL,m=5)
        for y,w1,z in [(.516,.158,.198),(.877,.193,.259),(.891,.193,.259)]:
            b.rod([-w1,y,z],[w1,y,z],.008,color,METAL,m=6)
        # Diagonal cutwork in the backrest, clipped to its widening side rails.
        for side in TWO:
            for i in range(-4,5):
                u=i*.069
                v0=max(-.175,(-.159-u)/.861);v1=min(.175,(.159-u)/.861)
                if v1<=v0:continue
                def at(t):return [side*(u+.861*t),.693+t,.227+.181*t]
                b.rod(at(v0),at(v1),.008,color,METAL,m=6)


def _terrace_table(b,x,z,yaw,n):
    metal="eff0e3"
    with b.at([x,0,z],yaw):
        b.barrier(0,0,1.185,1.185)
        b.ring([0,.717,0],.517,.018,metal,METAL,66,7)
        b.ring([0,.71,0],.458,.01,metal,METAL,65,6)
        for s in TWO:
            with b.at(O,s*pi/4):
                for q in np.linspace(-.471,.471,25):
                    r=sqrt(.519**2-q*q)
                    b.rod([q,.717+s*.003,-r],[q,.717+s*.003,r],.0068,metal,METAL,m=6)
        for i in range(4):
            with b.at(O,i*pi/2):
                b.tube([[.325,.021,0],[.237,.036,0],[.139,.102,0],[.111,.217,0],[.174,.371,0],[.237,.526,0],
                        [.172,.622,0],[.161,.705,0]],.014,metal,METAL,m=7,fac=3)
                for y,r,cx in [(.198,.114,.235),(.486,.084,.137)]:
                    t=np.linspace(-.87,5.37,19)
                    rad=np.linspace(r,r*.283,len(t))
                    b.tube(np.stack([cx+rad*np.cos(t),y+rad*np.sin(t),t*0],-1),.0079,metal,METAL,m=6)
                b.rod([.323,.004,0],[.323,.027,0],.018,STEEL,METAL,m=8)
        b.ring([0,.368,0],.15,.012,metal,METAL,27,6)
        for i in range(n):
            a=i*tau/n+U(-.079,.079);r=U(.676,.847)
            _seat_lattice(b,[sin(a)*r,0,cos(a)*r],a+U(-.167,.167))


def _verge(b,p,q):
    """Blue tile drip cap on the seaside parapet, with through-brackets for the guard rail."""
    L=math.dist(p,q)
    a=atan2(p[1]-q[1],q[0]-p[0])
    with b.at([(p[0]+q[0])*.5,0,(p[1]+q[1])*.5],a):
        for y,h,d,c,k in [(.117,.259,.291,"afa99c",STONE),(.253,.047,.322,"777871",METAL),
                          (.446,.369,.337,"eee9da",PLAIN),(.648,.048,.354,"a2afa9",METAL)]:
            b.box([0,y,0],[L+.161,h,d],c,k)
        b.rod([-L*.5,.658,0],[L*.5,.658,0],.114,"225383",GLAZE,m=13,cap=True)
        for s in TWO:
            b.box([0,.668,s*.143],[L,.049,.092],"275381",GLAZE)
        for x in np.linspace(-L*.5,L*.5,max(3,round(L/.42))):
            b.rod([x-.019,.659,0],[x+.019,.659,0],.121,"335e87",GLAZE,m=13,cap=True)
        for x in np.linspace(-L*.5,L*.5,max(2,round(L/1.267)+1)):
            b.box([x,.756,.207],[.029,.886,.035],STEEL,METAL)
            for y in [.349,.565]:
                b.box([x,y,.181],[.063,.079,.038],"566367",METAL)
                b.rod([x,y,.212],[x,y,.232],.009,"c8cdcb",METAL,m=6,cap=True)
        for y in [.947,1.198]:
            b.box([0,y,.207],[L+.203,.031 if y>1 else .023,.04],STEEL,METAL)


def _cafe(b):
    x,z=34.22,-46.62
    w,d=11.28,11.58
    with b.at([x,0,z]):
        b.barrier(0,0,w+.76,d+.76)
        b.box([0,1.718,0],[w,3.484,d],"f0ecde",PLAIN)
        for i in range(4):
            with b.at(O,i*pi/2):
                W,D=(w,d) if i%2==0 else (d,w)
                for j in range(7):
                    xx=(j-3)*W*.134
                    b.box([xx,1.626,D*.5+.039],[W*.129,1.893,.131],"477186",WINDOW)
                    b.box([xx,1.394,D*.5+.113],[W*.129,.044,.048],STEEL,METAL)
                    b.box([xx,2.257,D*.5+.113],[W*.129,.04,.051],STEEL,METAL)
                for y,h,c in [(.297,.441,"a3aead"),(.663,.073,"6f8191"),(2.702,.139,"a6afaa"),(3.441,.194,"559bba")]:
                    b.box([0,y,D*.5+.043],[W+.193,h,.253],c,METAL)
                b.box([0,2.967,D*.5+.159],[4.982,.521,.057],"286481",METAL)
                b.label([0,2.978,D*.5+.195],3.461,.264,"N O T O J I M A","f2f5ef",ts="sans")
                b.label([0,2.79,D*.5+.195],1.944,.087,"TERRACE  •  CAFE","96e1e7",ts="sans")
                for s in TWO:
                    b.rod([s*(W*.5-.172),-.049,D*.5+.172],[s*(W*.5-.172),3.472,D*.5+.172],
                          .058,"bbc7c5",METAL,m=10)
                g=[[[-W*.5-.493,3.446,D*.5+.493],[W*.5+.493,3.446,D*.5+.493]],[[-.156,5.852,.176],[.156,5.852,.176]]]
                b.grid(g,"68869c",METAL)
                for q in np.linspace(-1,1,23):
                    b.rod([(W*.5+.493)*q,3.458,D*.5+.493],[.156*q,5.868,.176],.016,"829eaf",METAL,m=6)
        b.rod([0,5.72,0],[0,5.947,0],.36,FERRIC,METAL,m=15,cap=True)
    b.roof(x,z,w,d)


def _deck(b):
    from scipy.spatial import Delaunay
    poly=Polygon([(10,-61.71),(14.12,-65.77),(29.41,-66.087),(37.72,-64.03),(42,-59.35),
                  (42,-40),(10,-40)])
    b.walk(poly.buffer(-.404))
    b.walk(rect(14.315,-40.67,17.693,-39.45))
    b.walk(rect(9.45,-59.109,10.539,-56.189))
    b.walk(rect(41.472,-56.484,42.533,-53.294))
    b.slab(poly,BAY-.15,-.064,"dfdfd2",PLAIN)
    # Scatter the actual red aggregate and moss as vertex pigmentation. No repeating tile edges.
    boundary=poly.exterior
    points1=list(boundary.coords[:-1])+[boundary.interpolate(s).coords[0] for s in np.arange(.091,boundary.length,.294)]
    for zz in np.arange(-65.944,-40.012,.221):
        for xx in np.arange(10.087,41.992,.224):
            q=(xx+U(-.072,.072),zz+U(-.071,.071))
            if poly.contains(Point(*q)):points1.append(q)
    r=A(points1);xx,zz=r.T
    tri=Delaunay(r)
    cover=.31*np.sin(xx*1.27+zz*.78)+.19*np.sin(.739*xx-1.67*zz)+.101*np.cos(3.75*xx+2.41*zz)
    cover+=.117*np.sin(.159*xx*zz)+np.random.uniform(-.14,.14,len(xx))
    moss=np.clip(cover+.113+.211*np.cos(zz*.839+xx*.154),.0,.91)
    color=C("ab7562")*(1.-moss[:,None])+C("808038")*moss[:,None]
    b.add(np.column_stack([xx,xx*0,zz]),tri.simplices,color,PAVING,Y,r,shade=np.random.uniform(.918,1.06,len(xx)))
    outline=list(poly.exterior.coords)
    for p,q in zip(outline[:4],outline[1:5]):_verge(b,p,q)
    _verge(b,(42,-59.35),(42,-56.928))
    _verge(b,(42,-52.813),(42,-40))
    _verge(b,(42,-40),(17.981,-40))
    _verge(b,(14.019,-40),(10,-40))
    _verge(b,(10,-40),(10,-55.759))
    _verge(b,(10,-59.579),(10,-61.71))
    for x,z in [(22.447,-65.6),(34.72,-64.355)]:
        b.barrier(x,z,.32,.322)
        b.rod([x,.493,z],[x,3.879,z],.018,"5f867b",METAL,m=10,cap=True)
        b.rod([x,.491,z],[x,.741,z],.038,"859b9c",METAL,m=9,cap=True)
        for y in [.614,.912,1.217,3.713]:
            b.ring([x,y,z],.024,.006,STEEL,METAL,11,4)
    b.tube([[22.447,3.831,-65.6],[28.5,3.649,-65.113],[34.72,3.828,-64.355]],.0017,"7b8581",METAL,m=4,fac=5)
    _scope(b,29.146,-64.263,.303)
    _terrace_table(b,33.417,-59.938,.381,4)
    _terrace_table(b,36.693,-56.425,-.123,3)
    _terrace_table(b,20.138,-60.533,.113,3)
    _terrace_table(b,23.467,-51.181,-.094,4)
    _cafe(b)
    b.msg("Telescope terrace")


def _canopy(b,x,z,w,d,n,angle=0):
    # A chain of double-curved membranes. Each bay pinches down at four corners.
    length=d/n
    b.roof(x,z,w,d,angle)
    with b.at([x,0,z],angle):
        def row(u,v):
            h=2.243+1.547*np.sqrt(np.clip(1.-(.5*u*u+.5*v*v),0,1))-.061*(u*v)**2
            return np.stack([u*w*.5,h,v*length*.5],-1)
        u,v=np.meshgrid(np.linspace(-1,1,23),np.linspace(-1,1,23))
        grid=row(u,v)
        for i in range(n):
            dz=-d*.5+(i+.5)*length
            with b.at([0,0,dz]):
                b.grid(grid,"61c3df" if i%3!=1 else "91d6e2",PLAIN,shade=.97+.048*np.cos(v*5.141))
                # Closely spaced edge tape and inner aluminium tube.
                for s in TWO:
                    edge=grid[:,0 if s<0 else -1]
                    b.tube(edge,.036,SEA_WHITE,METAL,m=8)
                    b.tube(edge-[s*.047,.035,0],.022,"768f9a",METAL,m=7)
                    for j in range(3,22,4):
                        p=edge[j]
                        b.rod(p+Y*.011,p+Y*.036,.012,"a9bec4",METAL,m=6,cap=True)
                if i==0:b.tube(grid[0],.041,SEA_WHITE,METAL,m=8)
                b.tube(grid[-1],.041,SEA_WHITE,METAL,m=8)
                b.tube(grid[len(grid)//2]-[0,.037,0],.017,"f0f5e6",METAL,m=6)
                b.box([0,3.673,0],[.111,.057,.74],"edffef",MILK,bevel=.012)
                if i%2==0:b.light([0,3.572,0],4.719,"cdf3fc",.367)
        for i in range(n+1):
            zz=-d*.5+i*length
            for s in TWO:
                x1=s*w*.5
                post=tuple(np.round(b.xyz([x1,0,zz]),3))
                if post in b.canopy_posts:continue
                b.canopy_posts.add(post)
                b.barrier(x1,zz,.443,.491)
                for t in TWO:
                    b.rod([x1,0,zz+t*.077],[x1,2.26,zz+t*.077],.042,"f3f5ef",METAL,m=10)
                    for h in [.064,1.921,2.154]:
                        b.rod([x1,h-.036,zz+t*.077],[x1,h+.036,zz+t*.077],.051,"c3ced0",METAL,m=9)
                    b.rod([x1,1.776,zz+t*.077],[x1,2.248,zz],.031,SEA_WHITE,METAL,m=7)
                    if i==0 and t<0 or i==n and t>0:continue
                    q=row(s*.906,-t*.68)
                    b.rod([x1,2.194,zz],q+[0,0,zz+t*length*.5],.018,"9fb4b8",METAL,m=7)
                b.box([x1,.036,zz],[.188,.071,.314],FERRIC,METAL,bevel=.018)
                for h in [.361,1.369,2.177]:
                    b.box([x1,h,zz],[.062,.046,.178],STEEL,METAL)
                for t in TWO:
                    for u in TWO:
                        b.rod([x1+t*.059,.057,zz+u*.119],[x1+t*.059,.085,zz+u*.119],.014,"c9d4d6",METAL,m=6,cap=True)


def _promenade(b):
    runs=[(30,19.805,3.6,7.61,2,0),(30,14.2,3.6,3.6,1,0),(24.6,14.2,3.6,7.2,2,pi/2),
          (-8,-25,3.6,14,4,0),(16,-29,3.6,22,6,0),
          (-8,-54.93,3.6,1.86,1,0),(-8,-57.66,3.6,3.6,1,0),(1.9,-57.66,3.6,16.2,5,pi/2)]
    b.canopy_posts=set()
    for run in runs:_canopy(b,*run)
    # Continuous anti-slip poolside coating with a separate edge strip formed from one polygon.
    route_A=unary_union([rect(21,10.811,33.63,18.571),rect(26.186,12.191,33.733,23.8)])
    route_B=rect(-11.827,-32,-4.193,-18)
    route_C=rect(12.349,-40,19.691,-18)
    route_D=unary_union([rect(-11.618,-61.25,-4.403,-54),rect(-8.25,-61.237,10,-54.271)])
    for p in [route_A,route_B,route_C,route_D]:
        b.slab(p,-.273,-.009,"9ba79f",STONE)
        b.polygon(p,0,"6fcacc",PAVING)
        b.polygon(p.difference(p.buffer(-.098)),.002,"95dad5",METAL)
    b.walk(unary_union([rect(21.446,11.25,33.1,18.12),rect(26.665,12.23,33.317,23.571)]))
    b.walk(rect(-11.42,-31.61,-4.599,-18.42))
    b.walk(rect(12.758,-39.747,19.292,-18.425))
    b.walk(unary_union([rect(-11.196,-60.807,-4.854,-54.432),rect(-8.172,-60.791,9.789,-54.698)]))
    # Small deck railings near the water and the external octagonal tank.
    for p,q in [([-11.618,0,-61.192],[9.966,0,-61.192]),([-11.619,0,-61.106],[-11.619,0,-54.05]),
                ([-4.273,0,-54.397],[9.944,0,-54.397]),([-11.644,0,-31.991],[-11.644,0,-18.06]),
                ([-4.329,0,-31.945],[-4.329,0,-18.039]),([19.523,0,-39.981],[19.523,0,-18.007])]:
        rail(b,p,q,1.149,1.53,STEEL,"a7c0c7",True)
    for x,z,a,label in [(-8,-21.44,0,"トンネル水槽"),(16,-24.717,0,"展望テラス"),(30,19.582,pi,"青の世界")]:
        with b.at([x,2.988,z],a):
            b.box([0,0,0],[2.018,.433,.039],"25769d",METAL,bevel=.014)
            b.label([0,0,.024],1.533,.236,label,"f1ffff",ts="sans")
            for s in TWO:b.rod([s*.74,.213,0],[s*.74,.816,0],.008,STEEL,METAL,m=6)
    for x,z in [(32.833,12.681),(32.87,21.886),(27.512,21.816),(-5.074,-28.318),(-10.977,-21.837)]:
        b.barrier(x,z,.883,.883)
        b.lathe([x,0,z],[(0,.234),(.122,.271),(.46,.351),(.491,.378),(.533,.342),(.427,.286)],"f0f3eb",STONE,19)
        b.rod([x,.426,z],[x,.453,z],.298,"534538",STONE,m=18,cap=True)
        hedge(b,[x,.694,z],[.391,.317,.391],"659549",1.14)
    b.msg("Canopies")


def _red_bream(b):
    """A shoal in the long narrow observation wall opposite the acrylic passage."""
    with b.at([-8.748,0,12.71],pi/2):
        b.barrier(0,0,12.267,2.716)
        b.box([0,2.44,-1.08],[11.842,4.929,.168],"134c6a",BLUE)
        b.box([0,.667,0],[11.689,.114,2.111],"8d9f93",SEAFLOOR)
        b.box([0,3.341,0],[11.721,.088,2.122],"298295",BLUE)
        for side in TWO:
            b.box([side*5.818,2.531,0],[.201,5.178,2.348],ULTRA,METAL)
            b.box([side*5.682,1.972,0],[.092,2.762,2.077],"15607c",BLUE)
            for h in [.769,3.187]:
                b.box([side*5.621,h,1.172],[.179,.194,.231],"476b80",METAL,bevel=.028)
        for y,h,c in [(.361,.761,"294767"),(4.161,1.947,"1f3256")]:
            b.box([0,y,1.081],[11.591,h,.226],c,METAL)
        for h in [.761,3.161]:
            b.box([0,h,1.039],[11.567,.076,.322],"476a87",METAL)
            b.box([0,h,1.207],[11.42,.021,.014],"79c3ce",MILK)
        for x in np.linspace(-5.32,5.32,14):
            b.box([x,3.416,1.226],[.49,.077,.08],"537398",METAL)
        for t in [-4.15,-2.17,.868,3.541]:
            b.light([t,2.041,1.39],4.38,"38c7c4",.526)
        for t in [-5.198,-2.911,2.637,5.231]:bubbles(b,[t,.767,-.268],2.392,28,.084)
        _panel(b,[0,1.977,1.103],11.311,2.433,"91e1e7")
        b.label([0,3.941,1.203],4.591,.373,"マダイの音と光の世界","cdeffa",ts="sans")
        b.label([0,3.65,1.203],2.788,.134,"RED SEA BREAM","86c9db",ts="sans",weight=500)
        _information(b,[3.331,.413,1.225],"マダイ","Pagrus major","345e77")
        for x in np.linspace(-5.318,5.318,17):
            r=U(.053,.146)
            reef_rock(b,[x,.71,-.261],[r*1.773,r*.921,r],"778984")
    for a,r,y,n in [(.15,.83,1.414,38),(1.571,-.616,2.41,45),(-1.07,.754,1.961,42),
                    (3.13,-.731,1.861,47),(4.179,.766,2.339,35)]:
        shoal(b,REEF,"tai",n,r,a,y,.27,(.179,.669,.429))


def _relief(b):
    """Nanao Bay skyline from GSI DEM10B PNG z12, edited for the far plane.

    At each one-degree azimuth, the highest apparent elevation within each
    distance band is retained. Rays leave the telescope deck at 8.8 m MSL.
    Actual bands are 195, 517, 916, 1530, 2630, 3940, 5340, 6630, 8370, 9460,
    11000, 12600, 14500, 16877 m. Each row starts with its compressed radius
    in metres, then gives ridge elevations in decimetres. -90 denotes sea.
    Source https://maps.gsi.go.jp/development/demtile.html
    """
    from scipy.ndimage import gaussian_filter1d, zoom
    data=A(_NANAO,float)
    az=np.linspace(-108.,108.,data.shape[1]-1)
    r=data[:,0]
    h=data[:,1:]*.1
    # Keep tidal islets in the near bay separated from the distant headlands.
    h=gaussian_filter1d(h,.426,axis=1)
    # Lower exposed shore faces to account for the shortened waterline in this scale model.
    h[1:3,105:144]=np.maximum(-9.,h[1:3,105:144]-2.771)
    h=np.vstack([np.full(len(az),-9.124),h,np.full(len(az),-9.321)])
    rr=np.r_[103.,r,498.]
    height=zoom(h,(3,2),order=1)
    tide=np.linspace(-1,1,height.shape[1])[None,:]
    a=tide*np.deg2rad(108.)
    radius=np.interp(np.linspace(0,len(rr)-1,len(height)),np.arange(len(rr)),rr)[:,None]
    radius=radius+.61*np.cos(143*a+height*.38)+.93*np.sin(81*a+height*.2)
    xx=29.146+radius*np.sin(a);zz=-64.263-radius*np.cos(a)
    y=height+.166*np.sin(xx*.791+zz*.191)+.064*np.cos(zz*1.117+xx*.713)
    fog=np.clip((radius-130.)*.0029,0,1)[...,None]
    colors=(1-fog)*C("3d6854")+fog*C("4d748b")
    b.grid(np.stack([xx,y,zz],-1),colors,PLAIN,group="far",shade=.893+np.clip(y*.025,-.113,.17)+np.random.uniform(-.061,.071,y.shape))
    # The two small outcrops a few degrees east of north are the nearest silhouettes.
    for ir in [1,2]:
        for j in range(104,139):
            if h[ir+1,j]<-3.65:continue
            a1=rad(az[j])
            for m in range(3):
                q=a1+U(-.007,.007);u=r[ir]+U(-3,3)
                x=29.146+u*sin(q);z=-64.263-u*cos(q)
                p=[x,h[ir+1,j]-.71,z]
                with b.at(group="far"):
                    b.ellipsoid(p,[U(1.193,2.177),U(.757,1.201),U(1.19,1.875)],choose(["496e60","485f4b","385b49"]),
                                PLAIN,m=9,n=6,irreg=.177)
    # Island slopes and the vegetated, irregular ridge of the landward side.
    a,v=np.meshgrid(np.linspace(-pi*.676,pi*.676,193),np.linspace(0,1,21))
    r=115.+v*181.+17*np.sin(a*3.1)+9.581*np.cos(a*7.6+v*2.11)
    rough=.327*np.sin(a*8.11-v*2.83)+.192*np.cos(a*14.731+v*7.25)+.081*np.cos(41.21*a-v*2.151)
    y=-3.971+v**.8*(31.671+rough*22.382)+2.817*np.sin(v*3.1+a*5.735)*v
    y-=np.clip((abs(a)-1.524)*3.04,0,1)*13.761
    b.grid(np.stack([85+r*np.sin(a),y,39+r*np.cos(a)],-1),"527355",PLAIN,group="far",shade=.912+.173*rough)


def _pier(b):
    p=V(-33.76,-5.038,-59.659)
    q=V(-248.251,-5.038,-155.277)
    L=np.linalg.norm(p-q)
    a=atan2(q[0]-p[0],q[2]-p[2])
    with b.at(p,a):
        b.box([0,-.297,L*.5],[4.188,.607,L],"aaa99e",STONE)
        b.box([0,.015,L*.5],[3.91,.047,L],"b9b5aa",PAVING)
        for s in TWO:
            for x in np.arange(0,L,6.731):
                b.rod([s*1.55,-3.36,x],[s*1.55,-.493,x],.264,"757b79",STONE,m=8)
                b.rod([s*1.99,.03,x],[s*1.99,1.006,x],.031,STEEL,METAL,m=6)
            for h in [.23,.54,1.01]:b.rod([s*1.992,h,0],[s*1.992,h,L],.032,STEEL,METAL,m=6)
        for z in [27,61,112,159,211]:
            b.rod([1.738,.01,z],[1.738,3.719,z],.042,FERRIC,METAL,m=7)
            b.box([1.738,3.68,z],[.233,.333,.229],"feebbc",LIT)
        b.box([0,.046,L-.568],[5.854,.218,6.327],"a2a198",STONE)
        b.rod([0,0,L],[0,2.752,L],.19,"b54e43",METAL,m=8)
        b.rod([0,2.751,L],[0,3.123,L],.224,"ff9c7b",LIT,m=9)
    b.box([-32.376,-2.49,-56.553],[6.38,5.233,7.624],"adb2a6",STONE,a=-.348)
    with b.at([-33.873,.111,-57.46],-.417):
        b.box([0,1.841,0],[6.446,3.642,5.301],"eae9de",PLAIN)
        b.box([0,3.737,0],[6.893,.247,5.781],"4588a1",METAL)
        b.box([0,1.579,-2.689],[3.22,2.703,.041],"365061",WINDOW)
        for x in [-.992,.992]:
            b.box([x,1.613,-2.719],[.052,2.724,.033],FERRIC,METAL)
        with b.at([0,3.19,-2.716],pi):
            b.label(O,2.817,.379,"海づりセンター","365969",ts="sans")


def _skiff(b,p,a,c):
    with b.at(p,a):
        u=np.linspace(-1,1,27)
        for s in TWO:
            hull=[]
            for y,w in [(-.312,.46),(-.098,.74),(.371,.941),(.548,.973)]:
                x=w*s*(1.-np.clip((u+.037)*.984,0,1)**2.51)*(.992-.094*u*u)
                h=y+.167*np.maximum(u,.0)**2.36
                hull.append(np.stack([x,h,u*2.846],-1))
            b.grid(hull,c,PLAIN)
            b.tube(hull[-1],.046,"dfddd4",METAL,m=6)
            b.tube(hull[2],.03,"4b8ea2",METAL,m=5)
        b.box([0,.393,-.584],[1.549,.087,3.857],"d7ded8",PLAIN)
        b.box([0,.218,-2.81],[1.751,.617,.113],c,PLAIN)
        b.box([0,.869,-.471],[1.274,.924,1.441],"ecebdd",PLAIN)
        b.box([0,1.245,-.451],[1.315,.384,1.478],"658793",WINDOW)
        b.box([0,1.481,-.465],[1.588,.142,1.717],"d9dacf",PLAIN)
        b.rod([.161,1.312,-.457],[.161,3.55,-.457],.022,STEEL,METAL,m=6)
        b.rod([.166,2.17,-.457],[.166,2.46,-.457],.078,"e49e51",GLAZE,m=8)
        b.box([0,.361,-2.977],[.526,.734,.337],"334459",METAL,bevel=.106)
        for s in TWO:
            for z in [-1.522,.642]:
                b.ellipsoid([s*.937,.284,z],[.101,.231,.113],"ebe5d7",PLAIN,m=8,n=4)


def _amphitheatre(b):
    # The stepped outdoor arena east of the terrace with alternating blue and white tensile sails.
    with b.at([98.137,0,-56.783],.271):
        b.lathe(O,[(-.18,14.47),(.931,14.37),(1.043,14.307),(1.113,13.917),(1.014,13.693)],"c7d4d4",
                STONE,88,scale=(1.11,.857))
        b.lathe(O,[(.931,13.719),(.995,13.717),(.996,.001)],"48b8c3",GLAZE,86,scale=(1.11,.854))
        a,u=np.meshgrid(np.linspace(0,tau,96),np.linspace(.0001,1.,17))
        b.grid(np.stack([15.113*u*np.sin(a),1.007+.013*np.sin(52*u+4*np.cos(a*5)),11.594*u*np.cos(a)],-1),
               "54c4cf",ACRYLIC,group="glass",extra=1.,smoothx=True)
        for i in range(8):
            r=16.043+i*1.281;y=i*.487+.074
            band(b,r,r+1.291,y,-.707,1.344,"b9ccc9",STONE,48)
            arc(b,r,y-.511,y,-.707,1.344,"94aba9",STONE,48)
            for j in range(6):
                a0=-.691+j*.334
                band(b,r+.31,r+.907,y+.428,a0,a0+.296,"5bafbc" if i%2 else "80c4cb",METAL,12)
                arc(b,r+.307,y+.31,y+.43,a0,a0+.296,"477d93",METAL,12)
                for k in range(3):
                    t=a0+.03+.119*k
                    b.rod([(r+.637)*sin(t),y,(r+.637)*cos(t)],[(r+.637)*sin(t),y+.399,(r+.637)*cos(t)],.061,STEEL,METAL,m=6)
        for j in range(6):
            a0=-.718+j*.344
            cloth="77bdd1" if j%2==0 else "e3e8dc"
            t,v=np.meshgrid(np.linspace(0.,1.,28),np.linspace(0.,1.,31))
            a=a0+.347*t;r=13.519+13.152*v
            y=5.39+3.184*v+5.404*np.exp(-27.117*((v-.588)**2+(t-.5)**2))
            y+=.721*np.sin(pi*t)+.371*np.sin(pi*v)
            pts=np.stack([np.sin(a)*r,y,np.cos(a)*r],-1)
            b.grid(pts,cloth,PLAIN)
            for edge in [pts[0],pts[-1],pts[:,0]]:b.tube(edge,.103,"6f97a2",METAL,m=7)
            summit=pts[18,14]
            b.rod(summit*[1,0,1],summit+Y*.911,.128,STEEL,METAL,m=9)
            for q in [pts[0,0],pts[0,-1],pts[-1,0],pts[-1,-1]]:
                b.rod(summit+Y*.625,q,.024,STEEL,METAL,m=6)
            b.rod(pts[-1,0]*[1,0,1],pts[-1,0],.136,STEEL,METAL,m=8)
            b.rod(pts[-1,0]*[1,.45,1],pts[0,0],.09,STEEL,METAL,m=7)
        arc(b,26.338,-.187,3.647,-.706,1.347,"c8dedb",PLAIN,56)
        for y,h,c in [(3.631,.24,"539cb1"),(3.878,.071,"77acb5"),(.253,.201,"abbcb6")]:
            arc(b,26.363,y,y+h,-.706,1.347,c,METAL,56)
        for a0 in [-.705,1.347]:
            with b.at(O,a0):
                for i in range(8):
                    y=i*.487+.074
                    b.box([0,y*.5,16.684+i*1.281],[.147,y+.052,1.317],"b2cccb",PLAIN)
                    b.rod([0,y,16.684+i*1.281],[0,y+.973,16.684+i*1.281],.029,STEEL,METAL,m=8)
                b.rod([0,.912,16.141],[0,4.839,26.317],.042,STEEL,METAL,m=8)
        # Raised blue show apron and the low sea-facing service screen.
        with b.at([0,0,-10.066],-.12):
            b.box([0,.596,-2.927],[17.896,1.252,4.303],"cfdedb",PLAIN)
            b.box([0,1.256,-2.931],[17.979,.087,4.311],"649dad",PLAIN)
            b.box([0,1.819,-5.029],[18.271,3.708,.331],"cfddd5",PLAIN)
            for x in [-7.81,-5.28,5.28,7.81]:
                b.box([x,2.074,-4.712],[1.624,2.173,.413],"5e8e9b",METAL)
                b.box([x,2.334,-4.478],[1.226,.927,.064],"3f6778",WINDOW)
            b.box([0,2.809,-4.724],[8.831,1.381,.613],"1a6786",METAL)
            b.label([0,2.969,-4.413],6.85,.537,"イルカ・アシカショー","f3ffff",ts="sans")
            b.label([0,2.478,-4.413],4.247,.237,"NOTOJIMA AQUARIUM","b4ecdd",ts="sans",weight=600)
            for side in TWO:
                b.rod([side*8.671,1.109,-3.083],[side*8.671,7.977,-3.083],.038,STEEL,METAL,m=7)
                b.rod([side*8.671,7.977,-3.083],[side*4.061,7.655,4.019],.017,STEEL,METAL,m=5)
                b.rod([side*4.061,7.655,4.019],[side*4.061,6.571,4.019],.009,STEEL,METAL,m=5)
                b.ellipsoid([side*4.061,6.393,4.019],[.217,.217,.217],"d8704a",GLAZE,m=12,n=7)
            b.rod([-4.062,7.65,4.019],[4.062,7.65,4.019],.013,STEEL,METAL,m=5)
        # Real arching sprays at both ends. Shared cascade material streaks flow from the nozzles.
        for side in TWO:
            for j in range(6):
                u=np.linspace(0,1,34)
                x=side*(10.32+j*.568-3.163*u)
                z=-8.211+6.542*u
                h=.991+U(4.64,7.251)*u*(1.-u)
                line=np.stack([x,h,z],-1)
                b.rod(line[0]-Y*.417,line[0]+Y*.064,.076,STEEL,METAL,m=9,cap=True)
                with b.at(group="mist"):
                    b.tube(line,np.linspace(.031,.078,len(u)),"cce9f3",89,m=6)
                for i in range(8):
                    v=.61+i*.051
                    b.ellipsoid(line[int(v*33)]+[U(-.183,.183),U(.012,.243),U(-.142,.142)],
                                [.019,.037,.019],"d3edf3",GLASS,m=6,n=4)
    # Holding enclosure adjacent to the performance pool.
    with b.at([71.76,0,-62.807]):
        b.lathe(O,[(-.143,10.531),(3.423,10.531),(3.55,10.586)],"e4e2d5",PLAIN,m=8,a=pi/8,smooth_wall=False)
        b.lathe(O,[(3.441,10.664),(3.761,10.727),(4.895,6.517),(5.19,.03)],"85a9ad",METAL,m=16)
        for i in range(8):
            with b.at(O,i*pi/4):
                b.box([0,1.72,9.742],[7.562,1.371,.269],"59849a",WINDOW)
                for t in np.linspace(-3.765,3.765,6):
                    b.box([t,1.713,9.883],[.103,1.488,.047],STEEL,METAL)


def _seal(b,p,a):
    with b.at(p,a):
        b.ellipsoid([0,.213,0],[.319,.258,.688],"7b827e",PLAIN,m=26,n=14)
        for side in TWO:
            b.ellipsoid([.134*side,.157,-.708],[.106,.059,.217],"48555b",PLAIN,m=16,n=9,a=rot(-side*.36))
            b.ellipsoid([.29*side,.131,.182],[.093,.069,.274],"57656a",PLAIN,m=16,n=8,a=rot(-side*.437))
        b.ellipsoid([0,.401,.447],[.243,.361,.247],"8d948c",PLAIN,m=19,n=12,a=rx(.49))
        b.ellipsoid([0,.659,.573],[.229,.211,.227],"abb2ad",PLAIN,m=24,n=15)
        for side in TWO:
            b.ellipsoid([.068*side,.605,.782],[.094,.072,.074],"dbd3bc",PLAIN,m=12,n=8)
            b.ellipsoid([.119*side,.718,.747],[.032,.037,.022],"202832",GLAZE,m=12,n=7)
            b.ellipsoid([.121*side,.731,.767],[.008,.009,.005],"dfeaf0",GLAZE,m=7,n=4)
            for j in range(7):
                b.tube([[.094*side,.61,.842],[.169*side,.614+.014*j,.891],
                        [(.232+.016*j)*side,.553+.033*j,.913]],.00163,"e8e8dc",PLAIN,m=4,fac=2)
        b.ellipsoid([0,.661,.836],[.056,.032,.031],"273339",PLAIN,m=12,n=7)
        for i in range(81):
            t=U(0,tau);v=U(.06,1.211)
            n=V(cos(v)*cos(t),sin(v),cos(v)*sin(t))
            point=V(0,.213,0)+n*[.318,.257,.687]
            r=U(.004,.016)
            b.ellipsoid(point,[r,r*.85,r*1.17],choose(["414c4e","50565a","c0bcb0"]),PLAIN,m=6,n=4)


def _seal_pool(b):
    with b.at([26.841,0,-28.971]):
        b.lathe(O,[(-.18,6.053),(.645,6.053),(.737,6.031),(.741,5.731),(.579,5.701)],"cfdfdf",STONE,72)
        b.rod([0,.441,0],[0,.569,0],5.717,"3299b6",GLAZE,m=76,cap=True)
        with b.at(O,group="glass"):
            b.lathe(O,[(.578,5.712),(.579,.001)],"91f1e5",ACRYLIC,81,extra=1.)
        b.rod([0,.416,0],[0,.763,0],2.498,"718484",STONE,m=41,cap=True)
        for i in range(3):
            a=i*2.138+.413
            x=1.473*sin(a);z=1.473*cos(a)
            _seal(b,[x,.772,z],a+U(-.49,.33))
        for i in range(21):
            a=i*tau/21
            b.rod([5.953*sin(a),.71,5.953*cos(a)],[5.953*sin(a),1.728,5.953*cos(a)],.031,STEEL,METAL,m=8)
        for h in [.759,1.73]:hoop(b,5.941,h,.03,STEEL,METAL)
        with b.at(O,group="glass"):arc(b,5.935,.783,1.706,0,tau,"b3e0ea",GLASS,88)
        with b.at([-6.143,1.172,1.972],-pi/2):
            _information(b,O,"アザラシプール","SEAL POOL","136185",1.842)
            for x in [-.677,.677]:b.rod([x,-1.19,0],[x,-.037,0],.024,STEEL,METAL,m=8)


def _ride(b,p,angle,body="d53935",zebra=False):
    with b.at(p,angle):
        b.box([0,.164,0],[1.017,.127,1.793],"263139",PLAIN,bevel=.061)
        b.box([0,.391,.011],[.927,.431,1.647],body,GLAZE,bevel=.104)
        for s in TWO:
            for z in [-.556,.564]:
                b.rod([s*.384,.194,z],[s*.529,.194,z],.192,"202433",PLAIN,m=21,cap=True)
                b.rod([s*.513,.194,z],[s*.533,.194,z],.126,"e1e5db",METAL,m=20,cap=True)
                b.ring([s*.534,.194,z],.097,.008,"aab2b5",METAL,22,5,rz(pi/2))
            b.rod([s*.312,.519,.759],[s*.312,.519,.871],.086,"edc683",MILK,m=14,cap=True)
            b.rod([s*.396,.411,.767],[s*.396,.411,.849],.045,"dd8029",GLAZE,m=12,cap=True)
            b.box([s*.402,.597,-.237],[.104,.278,.619],body,GLAZE,bevel=.033)
            b.rod([s*.371,.669,-.631],[s*.371,.967,-.63],.031,"272d36",METAL,m=10)
        b.rod([-.375,.964,-.63],[.375,.964,-.63],.031,"272d36",METAL,m=10)
        b.box([0,.68,-.551],[.873,.426,.119],"2d3c44",PLAIN,bevel=.023)
        b.box([0,.589,-.307],[.796,.081,.419],"2f3a45",PLAIN,bevel=.034)
        b.box([0,.603,.507],[.864,.073,.493],body,GLAZE,bevel=.031)
        b.box([0,.511,.846],[.349,.137,.048],"243039",PLAIN,bevel=.018)
        for x in np.linspace(-.153,.153,8):
            b.box([x,.518,.873],[.018,.119,.01],STEEL,METAL)
        b.rod([-.179,.461,.289],[-.179,.832,.104],.027,"1d2533",METAL,m=9)
        b.ring([-.179,.832,.104],.132,.013,"212936",PLAIN,21,6,rx(-.386))
        b.rod([-.312,.833,.104],[-.046,.833,.104],.012,"292f36",METAL,m=8)
        if zebra:
            for x in np.linspace(-.383,.37,7):
                q=x+.038*sin(71*x)
                b.grid([[[x-.018,.642,.293],[x+.019,.642,.293]],
                        [[q-.026,.642,.519],[q+.031,.642,.519]],
                        [[x-.023,.642,.712],[x+.018,.642,.712]],
                        [[q-.016,.61,.772],[q+.011,.61,.772]]],"f6f4eb",PLAIN)
            for s in TWO:
                for j in range(11):
                    zde=-.641+j*.131;off=.032*cos(j*2.31)
                    b.grid([[[s*.468,.253,zde-.032],[s*.468,.253,zde+.032]],
                            [[s*.468,.462,zde-.036+off],[s*.468,.462,zde+.036+off]],
                            [[s*.464,.571,zde-.009],[s*.464,.571,zde+.007]]],"f5f3e9",PLAIN)
        else:
            for s in TWO:b.box([s*.466,.482,.015],[.013,.068,1.408],"f1ce82",PLAIN)
            b.box([0,.966,-.603],[.534,.054,.171],body,GLAZE)
            for s in TWO:b.rod([s*.167,.959,-.61],[s*.167,1.064,-.61],.064,"efb236",GLAZE,m=12,cap=True)


def _motoring(b):
    # The battery-car area of the entrance forecourt.
    oval=Point(0,0).buffer(1,quad_segs=37)
    oval=affinity.translate(affinity.scale(oval,10.846,8.728),46.241,9.359)
    b.slab(oval,-.382,-.047,"b6b4a7",PAVING)
    b.polygon(oval.buffer(-.18).difference(oval.buffer(-.262)),-.045,"e6dfbd",PLAIN)
    for i in range(28):
        a=(i+.17)*tau/28
        x=46.241+8.138*cos(a);z=9.359+6.188*sin(a)
        b.box([x,-.042,z],[.091,.005,1.046],"e4d49d",PLAIN,a=-a)
    _ride(b,[38.017,-.039,12.016],-1.101,"222d36",True)
    _ride(b,[40.296,-.039,5.47],-1.779,"bc3935")
    _ride(b,[45.768,-.039,6.452],-.713,"55b6b7")
    with b.at([41.438,0,16.928],pi*.87):
        b.box([0,1.412,0],[4.921,2.905,2.793],"e4dac7",PLAIN)
        b.box([0,2.913,0],[5.418,.172,3.396],"3c7b9b",METAL)
        b.box([0,1.691,1.431],[3.697,1.512,.104],"436a77",WINDOW)
        b.box([0,.929,1.572],[4.113,.124,.56],"97a9a8",METAL)
        b.box([0,2.531,1.512],[4.873,.566,.088],"497d97",METAL)
        b.label([0,2.542,1.559],2.69,.343,"バッテリーカー","f8f3e3",ts="sans")
    for i in range(28):
        a=i*tau/28
        x=46.18+11.617*cos(a);z=9.396+9.484*sin(a)
        if x<36.33 and z>10.448:continue
        hedge(b,[x,.369,z],[1.324,.625,1.231],"628f45",.698)


def _landmarks(b,info):
    # Build service wings on their published footprints. The close exhibits above
    # remain fully separate from these distant roofs and intermediate facilities.
    for i,(_,points0) in enumerate(info["buildings"]):
        if i in (0,1,2,3,6,9,10,11,16,18,20,21,26,29,30,33,34,36,37,38,41,43,45,46,53,57):continue
        foot=Polygon(points0).buffer(0)
        if foot.is_empty or not foot.is_valid or len(components(foot))!=1:continue
        foot=components(foot)[0]
        if foot.area<41 or foot.distance(Point(0,0))>185:continue
        if foot.intersects(rect(17,1,61,22)):continue
        h=4.511 if foot.area>266 else 3.226
        c=choose(["e1d9ca","c5cbc5","d3d5c1"])
        roof=choose(["628598","5594a1","7d9196"])
        b.slab(foot,-.521,h,c,PLAIN)
        b.slab(foot.buffer(.24,join_style=2),h,h+.289,roof,METAL)
        b.slab(foot.buffer(-.121),h+.283,h+.406,"92aaac",METAL)
        for x,z,a,L in _faces(foot):
            if L<1.947:continue
            with b.at([x,0,z],a):
                N=max(1,int(L/2.75))
                for j in range(N):
                    xx=(j+.5)*L/N-L*.5
                    b.box([xx,1.689,.043],[L/N*.717,1.316,.121],"496d81",WINDOW)
                    b.box([xx,1.689,.109],[.039,1.339,.047],STEEL,METAL)
                    b.box([xx,.987,.091],[L/N*.732,.068,.213],STEEL,METAL)
                b.box([0,h-.387,.052],[L,.16,.132],roof,METAL)
    for lane in info["roads"]:
        way=LineString(lane)
        if way.distance(Point(0,0))<48 or way.length<13:continue
        b.polygon(way.buffer(1.987,quad_segs=4),-.074,"8b938e",PAVING)


def _site(b):
    source=json.loads(Path(__file__).with_name("area_aquarium.json").read_text(encoding="utf-8"))
    if not np.allclose(source["origin"],[136.98222,37.14917],atol=.000014,rtol=0):
        raise ValueError("Unexpected Notojima survey origin")
    # Follow the GSI shore polyline from west to east. Remove the slender survey
    # return around the pier because its deck, piles and rails are modelled separately.
    coast=A(source["water"][0])
    west,east=[np.argmin(np.linalg.norm(coast-target,axis=1))for target in [(-214.35,227.95),(442.97,-92.5)]]
    shoreline=[(x,z)for x,z in coast[west:east+1] if not (x< -38 and z< -54)]
    land=Polygon(shoreline+[(449.393,243.),(-215.998,241.)]).buffer(0)
    cut=unary_union([rect(19.768,30.942,40.231,47.084),rect(-4.1,7.9,6.1,18.1),rect(-20.1,-54.09,4.1,-31.85)])
    dock=Polygon([(-27.717,-55.622),(-19.597,-55.619),(-11.414,-60.832),(10.117,-60.787),
                  (14.361,-65.691),(29.339,-65.95),(37.661,-63.854),(41.894,-59.277),
                  (43.69,-59.649),(55.315,-63.64),(57.312,-119.),(-27.727,-119.)])
    quay=land.intersection(dock)
    b.slab(land,BAY-.31,-5.117,"909894",STONE)
    b.slab(land.difference(quay),-5.118,-.761,"929994",STONE)
    b.slab(land.difference(unary_union([cut,quay])),-.762,-.103,"88975c",MOSS)
    b.polygon(quay,-5.107,"b1b1a7",PAVING)
    # The terrace sits on the marine ecology wing, one level above the service quay.
    b.slab(quay.intersection(rect(35.576,-74.01,55.091,-55.94)),-5.107,-1.739,"788257",MOSS)
    b.box([1.048,-2.561,-58.036],[18.162,5.063,6.141],"cbc6b8",PLAIN)
    b.box([-8.006,-2.571,-57.733],[7.161,5.071,6.852],"c1c9bf",PLAIN)
    for t in np.arange(-15.,34.,2.457):
        z= -68.61-(t+8.37)*.236
        b.rod([t,-5.192,z],[t,-4.352,z],.063,"677774",METAL,m=7)
        b.rod([t,-4.354,z],[t+2.456,-4.354,z-.581],.031,"8a9c9d",METAL,m=6)
        b.box([t,-5.012,z+.496],[1.819,.182,.249],"c9c9be",STONE,a=.228)
        b.rod([t,-5.131,z+.921],[t,-4.738,z+.921],.093,"60574b",METAL,m=7,cap=True)
    for i in range(29):
        x=U(-18.,31.);z=-68.741-(x+8.72)*.238
        r=U(.279,.814)
        b.ellipsoid([x,-6.969,z-.261],[r,r*.667,r*.744],"6f756f",STONE,m=9,n=5,irreg=.222)
    b.polygon(rect(-671,-709,686,612),BAY,"32869b",WATER)
    _relief(b)
    _pier(b)
    _landmarks(b,source)
    _amphitheatre(b)
    _seal_pool(b)
    _east_link(b)
    _motoring(b)
    _seaside_detail(b)
    for x,z,a in [(-89.848,-105.276,-.423),(69.351,-147.051,.857),(-51.617,-128.377,1.852)]:
        _skiff(b,[x,BAY,z],a,"c7dace")
    for i in range(13):
        x=-82.951+i*7.829
        z=-118.58+U(-2.229,2.657)
        b.ellipsoid([x,BAY+.172,z],[.239,.217,.239],"eac281" if i%3 else "f3e2bb",GLAZE,m=9,n=5)
    # Clipped low hedging around the visitor paths. The same seasonal systems as the other walks
    # drive every planted tree and spray, without tinting the aquarium flora.
    for x,z,w,d in [(24.787,19.831,2.029,3.469),(24.513,10.139,6.187,1.141),(34.818,9.443,1.032,5.753),
                    (-3.577,-25.197,1.024,12.204),(-12.53,-25.07,1.163,12.117),
                    (11.264,-29.016,1.433,18.311),(20.084,-23.671,.723,7.911),
                    (35.39,18.73,.914,3.81)]:
        b.box([x,.083,z],[w,.376,d],"b1b7a7",STONE,bevel=.046)
        b.box([x,.271,z],[w-.132,.061,d-.142],"585b3e",MOSS)
        count=max(2,round(max(w,d)/.657))
        for t in np.linspace(-.436,.436,count):
            xx=x+(w*t if w>d else 0);zz=z+(d*t if d>w else 0)
            hedge(b,[xx,.562,zz],[min(.638,w*.583),U(.328,.563),min(.643,d*.588)],choose(["69923d","739749","527d37"]),.862)
    for x,z,h,w,k in [(34.61,6.12,5.66,2.382,LEAF),(30.09,2.95,5.61,2.57,MAPLE),(51.33,23.42,8.73,3.78,LEAF),
                      (-16.511,-22.474,6.91,2.571,LEAF),(-1.562,-23.819,4.183,1.521,MAPLE),
                      (3.167,-28.199,5.167,1.931,LEAF),(8.341,-36.563,5.615,2.189,LEAF),
                      (8.449,-23.674,6.164,2.316,LEAF),(35.071,-32.61,5.78,2.571,MAPLE),
                      (37.619,-67.583,4.667,3.338,LEAF),(42.672,-64.006,4.84,2.84,LEAF),
                      (47.216,-63.549,6.741,3.735,LEAF),(-28.871,-51.441,6.182,2.876,LEAF)]:
        level=-1.762 if 35<x<55 and z< -61.5 else -.189
        bush_tree(b,[x,level,z],h+(1.26 if level< -1 else 0),w,k,1.07,bend=.083)
    for _ in range(101):
        s=choose([0,1,2])
        if s==0:x,z=U(-41,121),U(62,132)
        if s==1:x,z=U(119.,159.),U(-25,60)
        if s==2:x,z=U(-52,-34),U(-18,36)
        if not land.contains(Point(x,z)):continue
        h=U(5.631,12.177)
        bush_tree(b,[x,-.217,z],h,h*.349,LEAF,.365)
    for x,z in [(-1.439,-26.829),(-1.477,-22.119),(8.163,-24.113),(8.117,-31.299),
                (29.918,5.783),(25.971,6.359),(-16.726,-24.211),(37.814,-66.48),(45.145,-64.336)]:
        for _ in range(8):
            r=U(.378,.868);p=[x+U(-1.471,1.471),U(.036,.212),z+U(-1.273,1.273)]
            if x>35 and z< -61.5:p[1]-=1.736
            hedge(b,p,[r*1.31,r,r*.898],choose(["61823a","79a344","4c8036"]),.856)
            grass(b,p,[.769,.741],21,"78a448",.223)
    b.msg("Nanao Bay")


def _seaside_detail(b):
    # The cart forecourt opens off the blue path behind a low stainless guard.
    b.box([34.916,-.057,14.668],[2.432,.105,3.907],"78c4c5",PAVING)
    b.walk(rect(33.081,13.181,35.748,16.239))
    rail(b,[35.951,.038,12.678],[35.951,.038,16.578],.744,1.253,STEEL,"96a9a7",True)
    for s in TWO:
        x=34.869
        b.box([x,.112,14.671+1.929*s],[2.424,.24,.094],"cecaba",STONE)
    for x in [30.007,31.071,32.142]:
        b.box([x,.007,13.127],[.593,.011,.084],"e9cb61",PLAIN)
    # The waiting hatch and low painted splash guards are visible from the visitor side.
    with b.at([41.438,0,16.928],pi*.87):
        with b.at([2.486,0,0],pi*.5):
            b.box([0,1.512,0],[2.041,1.173,.099],"527887",WINDOW)
            b.box([0,.915,.131],[2.42,.107,.263],STEEL,METAL)
            b.box([0,2.41,.071],[2.51,.436,.078],"355c78",METAL)
            b.label([0,2.42,.118],2.03,.296,"バッテリーカー","fef3d9",ts="sans")
            b.box([0,1.49,.061],[.039,1.167,.041],STEEL,METAL)
    # A few strips of real overflow channel, cast treads and pump cabinet beside the pool.
    for x in [21.064,21.247]:
        b.box([x,-.046,-29.015],[.062,.083,14.117],"758b8a",METAL)
    b.box([21.154,-.054,-29.015],[.132,.026,14.011],"324958",METAL)
    for z in np.arange(-35.99,-22.028,.066):
        b.box([21.154,-.017,z],[.182,.026,.019],"b1c2c1",METAL)
    for x,z in [(23.611,-36.939),(24.243,-36.939)]:
        b.box([x,.401,z],[.572,.918,.477],"d7dad2",METAL,bevel=.021)
        for y in np.linspace(.172,.587,6):
            b.box([x,y,z+.238],[.415,.039,.05],"81918c",METAL)
        b.rod([x,-.112,z-.33],[x,.471,z-.33],.061,"667675",METAL,m=8)
    # A broad, high standard of detail also on the approach, where the upper cover is open.
    for j in range(5):
        with b.at([22.814+2.095*j,0,-39.671]):
            b.box([0,.649,0],[1.967,1.273,.064],"ccd9d8",PLAIN)
            b.box([0,.903,.053],[1.707,.352,.049],"679aab",METAL)
            b.box([0,1.29,0],[2.092,.067,.168],"99a8a9",METAL)
    # Garlands of small directional lamps hang below the main hall eave.
    for i in range(11):
        with b.at([21.349,0,-16.467+i*2.171]):
            b.box([0,3.503,0],[.243,.361,.191],"94a9b4",METAL,bevel=.031)
            b.box([.129,3.412,0],[.137,.263,.117],"e8f8e8",MILK,bevel=.024)
            if i%2==0:b.light([.279,3.211,0],4.068,"e5f5ec",.376)


def _east_link(b):
    """Covered branch to a raised observation landing at the performance pool."""
    spine=unary_union([rect(42.,-57.177,57.855,-52.555),rect(53.185,-54.838,57.855,-39.913),
                       rect(55.512,-44.527,72.764,-39.913)])
    b.slab(spine,-.34,0,"6ec3ce",PAVING)
    b.polygon(spine.difference(spine.buffer(-.092,join_style=2)),.003,"a3d6cd",METAL)
    b.walk(spine.buffer(-.373,join_style=2))
    b.walk(rect(72.26,-43.789,72.969,-40.635))
    for x,z,l,n,a in [(47.86,-54.866,11.72,3,pi/2),(55.52,-54.866,3.6,1,0),
                      (55.52,-48.538,9.056,3,0),(55.52,-42.21,3.6,1,0),(64.877,-42.21,15.114,4,pi/2)]:
        _canopy(b,x,z,3.6,l,n,a)
    steps(b,[72.76,0,-42.21],-pi/2,3.715,12,.154,.334,"a7b2ab",PAVING,True,.237,"c6cfbf",True)
    top=.154*12
    b.box([81.681,.892,-42.21],[9.826,1.899,3.715],"c6cfbf",STONE)
    b.box([81.681,top-.011,-42.21],[9.827,.022,3.713],"88bdbe",PAVING)
    b.walk(rect(76.745,-43.814,86.296,-40.605),top)
    for p,q in [([76.777,top,-44.023],[86.536,top,-44.023]),([76.777,top,-40.41],[86.536,top,-40.41]),
                ([86.526,top,-44.023],[86.526,top,-40.409])]:
        rail(b,p,q,1.056,1.282,STEEL,"91aaa3",True)
    for p,q in [([42,0,-56.936],[55.502,0,-56.936]),([57.598,0,-56.916],[57.598,0,-44.639]),
                ([57.662,0,-44.461],[72.76,0,-44.461]),([54.689,0,-40.013],[72.761,0,-40.013])]:
        rail(b,p,q,.994,1.393,STEEL,"84a89c",True)
    with b.at([50.599,2.916,-54.857],-pi/2):
        b.box([0,0,0],[2.613,.388,.045],"1f678d",METAL,bevel=.014)
        b.label([0,.011,.031],2.164,.265,"イルカ・アシカショー","e4f9ec",ts="sans")
        for t in TWO:b.rod([t*.979,.184,0],[t*.979,.773,0],.009,STEEL,METAL,m=6)
    # Outer line of the show pool, including tinted guard panels on the public side.
    for p,q in [([79.352,.018,-55.653],[83.09,.018,-68.851]),([83.123,.018,-68.853],[109.627,.018,-77.257]),
                ([109.679,.018,-77.251],[120.767,.018,-64.351])]:
        rail(b,p,q,1.268,1.57,STEEL,"6f8f9e",True)
    for x,z in [(88.321,-74.137),(107.219,-78.257),(119.637,-73.832),(131.322,-69.211),(126.641,-42.92)]:
        for j in range(3):
            offset=U(-2.12,2.12)
            bush_tree(b,[x+offset,-.217,z+U(-.513,.513)],U(4.784,7.312),U(1.917,2.921),LEAF,.771)
    # Architectural enclosure behind the seal pool. Seal care gallery on the footprint to its east.
    with b.at([43.921,0,-27.841]):
        w,d=13.336,10.341
        b.box([0,1.796,0],[w,3.872,d],"e8ebd9",PLAIN)
        b.box([0,3.817,0],[w+.859,.329,d+.808],"6d9db0",METAL)
        b.box([0,4.059,0],[w-.607,.159,d-.413],"9daeb2",METAL)
        for j in range(4):
            with b.at(O,j*pi/2):
                W,D=(w,d)if j%2==0 else(d,w)
                for q in range(6):
                    x=(q-2.5)*W/6.38
                    b.box([x,1.463,D*.5+.026],[W*.146,1.659,.113],"6796a5",WINDOW)
                    for y in [1.171,2.021]:
                        b.box([x,y,D*.5+.091],[W*.146,.074,.049],STEEL,METAL)
                    b.box([x-.31,1.436,D*.5+.109],[.043,1.65,.066],STEEL,METAL)
                b.box([0,2.394,D*.5+.097],[W+.157,.099,.279],"b0c3b7",PLAIN)
                b.box([0,2.851,D*.5+.044],[W,.211,.092],"6ba9bf",METAL)
                for x in np.linspace(-W*.45,W*.45,4):
                    b.rod([x,-.021,D*.5+.328],[x,3.689,D*.5+.328],.066,"b6c8c6",METAL,m=9)
                if j==3:
                    b.box([0,2.936,D*.5+.482],[4.113,.874,.188],"3c728a",METAL,bevel=.037)
                    b.label([0,3.024,D*.5+.587],2.601,.401,"アザラシ","f4f2de",ts="sans")
                    b.label([0,2.721,D*.5+.587],1.472,.148,"SEAL POOL","cdeee9",ts="sans")
    aprons=unary_union([rect(20.554,-38.186,52.236,-20.476),rect(59.477,-47.821,76.528,-35.788),
                        rect(60.047,-73.892,126.466,-28.139),rect(46.133,-53.081,61.316,-39.249)])
    b.polygon(aprons,-.076,"bcbdab",PAVING)
    for x,z,h,w,k in [(49.71,-59.51,5.499,2.391,LEAF),(51.84,-36.34,5.718,1.864,MAPLE),
                      (59.123,-59.343,5.632,2.197,LEAF),(63.738,-36.865,6.701,2.381,LEAF),
                      (49.894,-48.748,4.671,1.814,LEAF),(34.275,-22.686,5.961,1.93,MAPLE)]:
        y=-1.816 if x<55 and z< -58.8 else -.213
        bush_tree(b,[x,y,z],h,w,k,.836)
    for x,z,n,ang in [(48.73,-58.139,12,0),(58.82,-52.83,8,-pi/2),(65.463,-46.829,11,0),
                     (61.22,-39.117,14,0),(49.2,-51.786,7,0),(30.63,-21.21,12,0),(70.19,-33.274,8,0)]:
        for i in range(n):
            p=V(x,.354,z)+V(cos(ang),0,-sin(ang))*(i-(n-1)*.5)*.985
            hedge(b,p,[U(.781,1.073),U(.51,.841),U(.712,1.141)],choose(["527d44","779a4d","60883f"]),.694)


def aquarium():
    b=location("aquarium","のとじま水族館　青の世界",[30.11,52.619,.019,.17,0],fov=56,
               shadow=[30,39,31],mist=.00183,ambient=(.896,.976,1.074),far=598)
    b.metadata.update(followShadow=True,water=BAY,waterTint=[.096,.383,.538],sounds={"wild":.047})
    points(b,whale=[27.223,52.014,-.339,.154,0],porthole=[19.365,30.754,-2.301,.273,0],
           balcony=[17.75,39,-pi/2,.042,.765],blue=[30,26.919,pi,.164,0],
           arcade=[30,21.712,.17,.041,0],gallery=[12.379,13.706,1.459,.049,0],tai=[-5.551,10.417,2.19,.031,0],
           reef=[4.858,13,pi/2,.147,0],jelly=[-15.777,-1.632,.194,.019,0],
           touch=[7.36,-4.13,-.097,-.281,0],tidal=[7.137,-5.321,.17,-.817,.114],
           tunnel=[-8,-33.229,0,.076,0],dolphins=[-8.34,-41.13,-.286,.578,0],
           canopy=[16,-20.163,.056,.038,0],terrace=[24.731,-55.27,-.374,-.083,0],
           scope=[28.063,-61.833,-.427,-.098,0],bay=[29.393,-63.667,.268,-.141,.347],
           tea=[33.577,-56.61,-.161,-.132,0],seal=[18.769,-29.124,-1.598,-.086,0],
           cars=[34.096,14.83,-1.077,-.227,0],arena=[85.341,-42.987,-.774,-.069,1.848])
    _blue_hall(b)
    _main_hall(b)
    _dolphin_tunnel(b)
    _deck(b)
    _promenade(b)
    _site(b)
    # Checked against the viewer's real floor and step resolver in both directions.
    from_shark=[[30.11,52.619],[35.42,51.677],[40.44,47.926],[42.761,41.437],
                [42.67,35.4],[38.01,28.18],[33.34,26.84],[30,26.839],[30,14.2],[21,14.2],
                [12.379,13.706],[7.182,13],[-5.71,13],[-5.601,3.776],[-5.7,-1.368]]
    lookout=[[17.751,44.119],[17.751,39.],[17.751,33.742]]
    stairs=[[30.11,52.619],[25.09,51.099],[20.132,47.851],[17.751,44.119]]+lookout[1:]+[[21.59,29.678],[26.22,26.077],[30,26.839]]
    jelly=[[-5.7,-1.368],[-7.83,1.411],[-15.777,-1.632],[-16.533,-8.672]]
    north=[[-5.7,-1.368],[-5.663,-14.783],[-8,-16.047],[-8,-21.81],[-8,-33.229],
           [-8,-54.568],[-8,-57.66],[10.716,-57.66],[24.731,-55.27],[28.063,-61.833],[29.393,-63.667]]
    east=[[-5.7,-1.368],[2.186,-1.512],[7.36,-4.13],[7.137,-5.321]]
    bay=[[7.36,-4.13],[12.31,-2.531],[16,-3.731],[16,-18.336],[16,-39.139],[16,-57.66],[24.731,-55.27]]
    routes=[]
    branches=[[[17.751,33.742],[19.365,30.754],[24.3,27.671],[30,26.839]],
              [[30.11,52.619],[27.223,52.014],[25.09,51.099]],
              [[-5.71,13.],[-5.551,10.417],[-5.601,3.776]],
              [[30,14.2],[32.53,14.2],[34.096,14.83]],
              [[16,-26.55],[18.769,-29.124],[16,-30.9]],
              [[24.731,-55.27],[28.73,-57.114],[33.577,-56.61],[34.437,-54.531],[39.51,-54.73],[40.809,-56.775]]]
    arena=[[40.809,-56.775],[41.16,-54.866],[55.52,-54.866],[55.52,-42.21],[73.,-42.21],[85.341,-42.987]]
    for way,last in [(from_shark,0),(stairs,0),(jelly,0),(north,.347),(east,.114),(bay,0),(arena,1.848),*[(path,0) for path in branches]]:
        routes.extend([[0,way,last],[last,way[::-1],0]])
    b.metadata["routes"]=routes
    return b


# Edited GSI DEM10B z12 radial terrain samples, see _relief.
_NANAO = (
    (131,5,4,4,3,3,3,3,3,2,2,2,2,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-10,-9,-7,-5,-2,1,4,7,10,14,18,23,28,33,38,43,48,55,61,68,74,81,87,94,97,100,103,106,110,113,116,119,121,124,127,129,132,134,137,139,142,144,146,148,150,152,154,155,157,159,161),
    (183,164,164,164,163,162,159,156,154,150,145,141,138,136,135,135,133,130,123,116,110,104,98,91,85,79,76,73,70,68,64,60,56,52,49,45,40,35,27,19,14,9,6,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,0,-1,-90,5,6,8,8,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-4,-2,0,3),
    (221,173,180,183,185,186,187,185,183,178,176,174,172,168,164,162,159,156,151,151,150,149,147,144,142,138,133,129,125,120,115,108,99,90,83,77,73,68,62,54,44,32,19,11,9,7,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,4,5,4,5,7,5,-90,-90,-90,-90,-90,-90,-90,-90,8,10,10,9,-90,8,8,8,9,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,7,9,7,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90),
    (256,62,55,49,42,35,23,14,9,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,8,10,10,9,7,7,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,11),
    (286,44,53,44,34,37,38,39,40,38,30,24,19,12,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,12,14,12,13,14,22,36,35,41,35,38,42,41,39,43,38,40,44,44,45,42,42,52,55,58,48,54,59,55,58),
    (311,35,34,27,23,17,13,16,21,26,20,24,22,18,15,-90,12,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,18,19,25,19,13,21,37,41,43,43,45,46,47,48,49,48,48,46,43,34,32,30,27,24,15,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,18,24,27,28,30,29,32,36,39,40,41,41,40,41,35,40,40,41,43,43,43,44,43,42,41,35,41,44,47,44,45,47,45,44,52,65,60,58,58,57,66),
    (338,26,28,28,27,30,33,34,39,39,34,34,31,29,28,28,28,26,29,31,27,23,23,20,17,-90,12,12,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,12,17,19,15,13,24,26,32,31,36,36,34,36,33,32,30,33,18,28,30,30,33,34,35,37,40,42,42,44,45,45,39,39,49,47,46,46,48,49,48,49,49,48,48,44,43,41,40,38,39,38,32,29,28,29,32,30,26,14,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,13,17,19,14,16,13,20,28,20,13,16,19,23,28,30,30,29,31,23,33,32,28,26,32,18,16,15,14,12,16,33,25,25,13,-90,-90,-90,13,27,41,39),
    (363,27,26,23,27,27,27,27,24,32,35,34,30,27,21,17,21,24,28,22,18,13,17,13,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,12,-90,-90,14,16,21,26,27,29,26,21,15,30,30,33,23,18,14,15,27,24,18,14,-90,-90,-90,-90,13,-90,-90,12,13,18,16,18,17,15,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,15,16,17,14,13,15,21,26,29,32,33,35,36,37,37,37,39,41,42,41,41,41,41,41,41,40,42,44,45,44,45,44,43,46,44,46,46,44,43,43,46,46,46,45,48,43,43,46,50,50,39,46,48,46,42,48,34,42,44,40,32,26,27,43,29,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90),
    (383,31,31,32,33,33,32,36,30,35,30,29,26,26,21,11,-90,11,13,15,16,23,38,34,27,39,40,37,35,41,42,50,42,51,45,50,51,58,57,52,46,50,53,53,49,48,43,44,45,46,40,41,47,46,47,42,41,36,30,27,17,26,27,25,23,28,30,26,26,29,27,25,25,-90,-90,13,17,12,17,25,21,17,-90,-90,11,15,13,16,17,18,17,26,27,26,27,31,33,35,37,38,38,39,40,41,42,42,41,43,43,44,44,45,45,46,44,46,48,47,49,44,48,50,49,47,47,48,48,47,47,45,41,46,46,50,52,52,53,51,49,51,52,53,58,56,51,43,39,38,37,25,17,13,12,-90,11,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90),
    (403,39,37,38,46,49,48,43,50,52,51,51,44,44,59,60,63,64,69,70,71,72,80,81,85,88,90,85,81,91,88,82,81,88,77,80,75,76,72,70,81,72,69,81,78,80,73,69,73,70,67,60,70,64,67,65,63,54,51,47,51,44,42,40,36,32,30,31,29,26,28,20,13,13,29,33,36,29,29,26,23,27,26,28,29,28,30,30,27,19,22,29,33,38,40,44,40,34,40,40,42,40,45,41,46,44,47,48,48,48,47,51,50,53,54,55,54,53,54,53,52,53,53,53,51,53,53,51,52,51,49,49,47,47,47,46,47,46,47,45,42,41,43,45,45,43,36,38,24,19,16,15,15,16,12,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90),
    (425,31,30,41,45,49,52,56,54,56,56,56,58,59,62,64,68,71,76,77,80,81,84,90,91,97,96,97,100,100,100,96,100,99,98,100,98,103,96,115,131,114,106,114,108,104,106,96,85,94,91,91,92,92,78,73,72,72,68,65,59,56,50,48,47,41,36,38,38,41,32,31,19,27,35,34,34,36,28,29,39,38,43,43,44,46,47,45,40,32,46,48,49,51,52,51,47,47,54,53,54,54,55,57,57,56,55,55,55,55,58,57,58,58,57,57,57,57,53,57,58,62,59,58,58,58,56,70,63,54,55,52,50,49,48,48,48,48,46,45,43,41,39,35,31,27,23,19,20,17,13,15,11,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90),
    (447,32,29,31,31,30,27,22,22,20,37,25,39,52,57,64,70,74,79,81,84,82,67,70,80,87,86,96,96,102,104,102,98,100,101,97,105,110,107,108,130,122,117,112,105,114,105,103,98,97,93,97,92,89,88,70,70,70,68,72,69,66,68,68,62,65,62,61,59,60,55,54,35,42,51,50,46,50,44,48,53,55,57,56,57,56,58,57,58,56,56,60,59,59,60,61,60,58,61,61,61,62,63,61,61,62,61,58,59,57,61,61,62,69,68,63,64,63,62,62,61,63,62,59,58,58,57,57,56,56,56,54,53,52,51,49,50,50,47,43,41,37,36,37,30,28,24,24,18,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90),
    (473,46,44,33,41,51,56,61,60,45,60,69,78,90,86,82,79,60,51,51,47,53,67,62,67,64,72,78,78,81,80,87,90,104,110,108,111,112,122,121,123,123,123,122,125,125,117,117,108,111,109,106,102,99,100,95,94,91,82,78,81,78,75,76,71,72,69,68,66,63,64,62,62,63,61,59,60,60,59,58,58,60,59,60,62,63,66,65,66,67,66,67,65,64,65,64,66,67,70,73,73,72,77,76,78,80,72,76,78,71,68,68,67,67,67,67,66,64,64,63,61,62,61,56,51,47,57,56,58,57,56,55,54,52,51,52,50,49,48,47,46,45,43,38,32,28,28,16,18,9,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90,-90),
)
