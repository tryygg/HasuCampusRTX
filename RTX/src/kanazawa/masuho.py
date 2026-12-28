"""Shika ・ Masuhogaura and Togi Kaido.
Hand-modelled fixtures, joinery, glass craft, food and local planting. Metres.
Plan aligned to GSI's vector map + seamlessphoto; simplified sections through
DEM5A at the two access stairs, bench datum at roughly 14.55 m above sea level.
Contemporary ate seat after the 2024 restoration, no old wooden backrest.
References: hot-ishikawa.jp/blog/detail_707.html, shika-guide.jp/spot/id/1158/
and togi-michinoeki.com/ . No photographic or video textures.
"""
from food import *


SEA, STRAND, HAND = 117, 118, 119
MSL, TOWN, SEAWALK = -14.55, -7.30, -.62
RD = [51.4,TOWN,64.]
YAW = pi/2 - .383
NORTH_STAIRS, SOUTH_STAIRS = -31.5, 92.
CROSS = (NORTH_STAIRS,SOUTH_STAIRS)
WEST, ROADLINE, CAP = -13.16, -14.49, -18.22
LANDING, SHORE_STEP = -8.25, MSL+1.52
UNITS = ("946552","a87960","bd8769","b57658")
MEADOW = ("969f56","a1ab59","a9aa62","b0a667","aeb365")
REEDS = ("a7a64e","adad5b","ada863","939d4e","bfa563","c6ad6f")
VINE = ("567538","728448","577444","577f46","717e39","78933d")
PETALS = ("fec8c5","ffdae0","ee8a94","fff2d8","f5bcaa","e97a85","f9cdb2")


def station_pt(x,z,y=0):
    return (rot(YAW)@V(x,y,z)+RD)[[0,2]].round(5).tolist()


def station_pose(x,z,yaw=0,pitch=-.085):
    return [*station_pt(x,z),yaw+YAW,pitch,TOWN]


def walk_link(b,p,h=None,goal=None):
    if h is None:h=0
    if goal is None:goal=h
    b.metadata['routes'] += [[h,p,goal],[goal,p[::-1],h]]


def xgrade(b,x0,x1,y0,y1,z,width,deck=False):
    """Positive travel is +X; the player may use either direction."""
    b.metadata['curves'].append(["slope",.5*(x0+x1),z,width/2,.5*(x1-x0),y0,y1-y0,-pi*.5])
    if not deck:return
    dx=x1-x0;th=atan2(y1-y0,dx);L=math.hypot(dx,y1-y0)
    with b.at([x0,y0,z],rz(th)):
        n=round(L/.155);dx=L/n
        for i in range(n):
            b.box([(i+.5)*dx,-.033,0],[dx-.003,.066,width+.342],C("ad7150")*U(.958,1.068),WOOD)
        for s in TWO:
            b.box([L*.5,-.102,s*(width*.5+.056)],[L,.131,.118],"734632",WOOD)
        b.box([L*.5,-.125,0],[L,.128,.125],"86523a",WOOD)
    for s in TWO:
        zz=z+s*(width*.5+.099)
        ns=max(2,round(dx*n/1.52)+1)
        for t in np.linspace(0,1,ns)[:-1]:
            x=x0+(x1-x0)*t;y=y0+(y1-y0)*t
            b.box([x,y+.397,zz],[.113,1.044,.102],"995a3e",WOOD,bevel=.008)
            b.box([x,y+.923,zz],[.137,.044,.13],"6c5142",METAL,bevel=.009)
            b.rod([x,y+.133,zz-.061],[x,y+.133,zz+.061],.019,"4c3429",METAL,m=8,cap=True)
            if y>.24 and (x<-9.2 or x>-2.32):
                b.box([x,y*.412,zz],[.105,y+.077,.091],"76503e",WOOD)
        b.beam([x0,y0+.873,zz],[x1,y1+.873,zz],.087,.095,"975e3e",WOOD,up=Y,bevel=.008)
        b.barrier((x0+x1)*.5,zz,x1-x0+.392,.441)


# The wet edge is constrained by the observed beach rather than an infinitely
# straight coastline. S is an across-shore coordinate in metres, not a UV ratio.
def coastline(z):
    return (np.interp(z,[-1550,-1080,-825,-550,-396,-288,-237,-210,-180,-126,-86,-52,-35,-6,18,66,
                         92,120,146,184,235,314,431,612,818,1150],
                       [-555,-302,-213,-123,-111,-98,-95,-94,-87,-86,-85,-81,-77,-74,-72,-69.8,
                        -69.5,-71.4,-75.1,-74.5,-70.4,-79,-119,-196,-320,-551])
            +.412*np.sin(z*.113)+.247*np.sin(z*.247-.031)+.137*np.sin(z*.516+.67))


def topography(x):
    return np.interp(x,[-59.4,-57,-45,-42.45,CAP,-17.64,ROADLINE,WEST,7.1,14.6,16.4,23.9,206],
                     [SHORE_STEP,SHORE_STEP,LANDING,LANDING,SEAWALK,SEAWALK,SEAWALK,0,0,
                      TOWN*.5,TOWN*.5,TOWN,TOWN])


def ocean(b):
    # Fine moving breakers, coarser swell away from the shore. Preserve a shared
    # grid at the transition so a grazing view cannot expose a water-plane seam.
    offs=np.r_[np.arange(-3.0,7.01,.25),np.arange(7.5,21.1,.5),
               np.arange(22.,46.,1.5),np.arange(48.,95.,3.),[100,108,122,143,169,202,246,
               302,370,463,572,699,820,980,1200,1500]][::-1]
    zs=np.unique(np.r_[np.arange(-1560,-390,17.),np.arange(-403,-320,4.),np.arange(-320,207.1,.8),
                       np.arange(210,376,3.),np.arange(378,1590,18.)])
    u,z=np.meshgrid(offs,zs)
    b.grid(np.stack((coastline(z)-u,MSL+0*u,z),2),"4fabbf",SEA,uv=np.stack((u,z),2),n=Y,group="water")
    # Slender damp edge, shell band, dry sand. The undisturbed waterline is y=MSL.
    z0=np.unique(np.r_[np.arange(-1220,-340,9.),np.arange(-341,211,.8),np.arange(211,1260,9.)])
    t,z=np.meshgrid(np.r_[-.09,-.036,0.,.018,.044,.07,.125,.19,.245,.285,.34,.41,.5,.6,.7,.8,.91,1.],z0)
    edge=coastline(z);x=edge+t*(-59.4-edge)
    y=MSL+t*(SHORE_STEP-.015-MSL)
    p=np.stack((x,y,z),2)
    b.grid(p,"efdec5",STRAND,uv=np.stack((x-edge,z),2),shade=.97+.013*np.sin(z*.551+x*.341),group="solid")
    # Piecewise cross-sections keep the walk coupled to the tide line without
    # introducing a step every time the viewer moves a little further offshore.
    for z in np.arange(-271.8,170.4,2.4):
        q=coastline(z)
        xgrade(b,q,-59.4,MSL,SHORE_STEP,z,2.4004)
    b.walk(rect(-59.41,-272.99,-57.13,171.6),SHORE_STEP)
    # Small shells lie mostly on the wrack line. Nearby examples have ribs,
    # a convex nacre shell and a separate concave lip.
    for j in range(480):
        z=U(-38,-24) if j<118 else U(-271,168)
        q=coastline(z);x=q+(.31+.051*sin(.445*z)+U(-.127,.202))*(-59.4-q)
        y=MSL+(x-q)*(SHORE_STEP-MSL)/(-59.4-q)
        shell(b,[x,y+.003,z],U(.013,.033),choose(PETALS+("e9e0cd","d4b791")),False,j<31)
    N=1460
    z=np.random.uniform(-270,170,N)
    x0=coastline(z);r=np.random.uniform(.13,.86,N)
    x=x0+(-59.4-x0)*r
    p=np.stack((x,MSL+(SHORE_STEP-MSL)*r,z),-1)
    # Worn fragments of nacre and polished beach glass.
    a=np.random.random(N)*tau
    u=np.stack((np.cos(a),0*a+.055,np.sin(a)),1)*np.random.uniform(.009,.041,(N,1))
    v=np.stack((-u[:,2],np.maximum(.001,u[:,1]),u[:,0]),1)
    pts=np.stack((p-u*.71,p+v*.63,p+u,p-v*.72,p+.005*Y),1)
    fs=np.array([[1,0,4],[2,1,4],[3,2,4],[0,3,4]])[None]+np.arange(N)[:,None,None]*5
    b.add(pts,fs,np.repeat([C(choose(("97846f","eee3ca","c9b4aa","a9a083","c3aca2","9f7f69"))) for _ in range(N)],5,axis=0),STONE,Y)


def shell(b,p,r,c,open_face=False,detail=True):
    with b.at(p,rot(U(-pi,pi))@rx(U(-.14,.14))):
        a,t=np.meshgrid(np.linspace(-2.02,2.02,21 if detail else 7),
                         np.linspace(.011,1,8 if detail else 4))
        w=t*(1.-.126*np.sin(a)**2)
        x=.89*np.sin(a)*w
        z=np.cos(a)*w-.322
        y=.274*np.cos(t*1.57)+.034*t*t-.048*np.sin(a)**2
        if detail:y+=.018*np.cos(a*16.1)*t
        if open_face:y=.23-y
        b.grid(np.stack((x,y,z),2)*r,c,PORCELAIN,shade=.92+.093*t+.039*np.sin(a*12.))
        if detail:
            b.tube(np.stack((x[-1],y[-1],z[-1]),1)*r,.022*r,"f9d8cd",PORCELAIN,m=4)


def terraces(b):
    # Two crest paths and the coastal apron. The same joins are used for
    # physical floor grades, the staircase stringers and the surface skin.
    spans=[(-59.4,-57,"d2c2ac",PAVING),(-57,-45,"b9ab76",MOSS),(-45,-42.45,"d3c2a9",STONE),
           (-42.45,CAP,"a4a055",MOSS),(CAP,ROADLINE,"97918a",PAVING),(ROADLINE,WEST,"a5a951",MOSS),
           (WEST,7.1,"acab68",MOSS),(7.1,14.6,"7f9848",MOSS),(14.6,16.4,"88904b",MOSS),
           (16.4,23.9,"8b9654",MOSS),(23.9,139,"a7a396",PAVING),(139,598,"889d68",MOSS)]
    for x0,x1,c,k in spans:
        for a,d,low in [(-1220,-334,True),(-334,216,False),(216,1260,True)]:
            zA=np.arange(a,d,21.7 if low else 2.2 if x0<20 else 7.)
            xA=np.linspace(x0,x1,(2 if low else max(2,min(28,1+math.ceil((x1-x0)/1.22)))))
            x,z=np.meshgrid(xA,np.r_[zA,d])
            y=topography(x)-.015
            if x0>20:y=np.minimum(y,TOWN-.032)
            if x0 in (-57,-42.45,7.1,16.4):
                strength=np.sin(pi*(x-x0)/(x1-x0))
                y+=strength*(.23*np.sin(.151*z+x*.288)+.11*np.cos(.986*z+x*.512))*(
                    np.clip((abs(z-(92. if x0>0 else -31.5))-2.6)/7.8,0,1))
            b.grid(np.stack((x,y,z),2),c,k,shade=.98+.025*np.sin(.319*x+.167*z),group="far" if low else "solid")
    # A broad uncovered walkway facing the sea. No per-paver overlapping edges.
    b.walk(rect(WEST-.01,-302,7.11,181))
    xgrade(b,ROADLINE,WEST,SEAWALK,0,(-302+181)*.5,483)
    b.walk(rect(CAP+.19,-302,ROADLINE+.01,181),SEAWALK)
    b.walk(rect(23.89,39,91.,96.2),TOWN)
    # Upper lane and narrow granite water channels.
    bed(b,1.84,-61.,3.36,508.224,"a19689",PAVING,-.003)
    for x in [.075,3.605,-17.92,-14.78]:
        y=0 if x>0 else SEAWALK
        for z in np.arange(-301.,181,24.):
            b.box([x,y-.042,z+12.],[.162,.082,24.],"c4baa4",STONE)
    for j,z in enumerate(np.arange(-287,180,21.)):
        for x in ([-15.5,2.71] if j%2==0 else [-16.2]):
            y=0 if x>0 else SEAWALK
            b.rod([x,y-.028,z],[x,y+.004,z],.283,"75695f",METAL,m=24,cap=True)
            b.ring([x,y+.005,z],.259,.008,"aba092",METAL,26,4)
            for dz in np.arange(-.181,.196,.054):
                w=2*sqrt(.213**2-dz**2)
                b.box([x,y+.008,z+dz],[w,.009,.018],"4e4747",METAL)
    # Descent to the sea, including the timber-fenced lower landing.
    for a,d in [(CAP,-42.45),(-45.,-57.)]:
        hi,lo=topography(a),topography(d);count=45 if a==CAP else 24
        steps(b,[d,lo,NORTH_STAIRS],-pi*.5,3.03,count,(hi-lo)/count,(a-d)/count,"c8b9a5",STONE,margin=.239,edge="c7c1b3")
        lograil(b,[d,lo,NORTH_STAIRS],[a,hi,NORTH_STAIRS],1.493)
    for x0,x1,y in [(-42.45,-45,LANDING),(-57,-59.4,SHORE_STEP)]:
        textbed(b,x0,x1,NORTH_STAIRS,3.03,y-.002,"b6a995")
        b.walk(rect(x1-.03,NORTH_STAIRS-1.31,x0+.03,NORTH_STAIRS+1.31),y)
    lograil(b,[-45,LANDING,NORTH_STAIRS],[-42.45,LANDING,NORTH_STAIRS],1.493)
    b.walk(rect(CAP-.02,NORTH_STAIRS-1.29,CAP+.36,NORTH_STAIRS+1.29),SEAWALK)
    for a,d in [(-304.,NORTH_STAIRS-1.537),(NORTH_STAIRS+1.537,186.)]:
        lograil(b,[CAP,SEAWALK,a],[CAP,SEAWALK,d],0.,True)
    # Station path, following the observed flight across the vegetated ridge.
    for x in [14.6,23.9]:
        y=0 if x==14.6 else TOWN*.5
        steps(b,[x,y+TOWN*.5,SOUTH_STAIRS],pi*.5,3.42,22,-TOWN/44,7.5/22,
              "bcb2a5",GRANITE,rails=True,margin=.239,edge="ded4b6")
    textbed(b,16.4,14.6,SOUTH_STAIRS,3.42,TOWN*.5,"b8ada0")
    b.walk(rect(14.59,90.62,16.41,93.38),TOWN*.5)
    lograil(b,[14.6,TOWN*.5,92.],[16.4,TOWN*.5,92.],1.666)
    for s in TWO:
        b.barrier(15.508,92.+s*1.679,17.24,.456)
    for z in [NORTH_STAIRS,SOUTH_STAIRS]:
        xgrade(b,-12.05,-6.35,0,.991,z,2.12,True)
        xgrade(b,-6.35,-.94,.991,.991,z,2.12,True)
        xgrade(b,-.94,4.83,.991,0,z,2.12,True)
    # Only the ascent can pass over the uninterrupted seat.
    for x in [-6.35,-.94]:
        for z in CROSS:
            for s in TWO:
                b.box([x,.376,z+1.11*s],[.134,.958,.125],"764836",WOOD)
    b.metadata["wood"] += [[-3.61,z,16.81,2.29,0] for z in CROSS]


def textbed(b,x0,x1,z,d,y,c):
    bed(b,(x0+x1)*.5,z,abs(x1-x0),d,c,PAVING,y,.19)


def lograil(b,p,q,offset,coast=False):
    p=A(p);q=A(q);length=np.linalg.norm((p-q)[[0,2]])
    count=round(length/(2.347 if coast else 1.667))
    edge="654c3c" if coast else "9d7051"
    for s in ([0] if coast else TWO):
        a=p+Z*offset*s;d=q+Z*offset*s
        for pp in np.linspace(a,d,count+1):
            c=C(edge)*U(.91,1.09)
            b.rod(pp-.085*Y,pp+.882*Y,.087,c,WOOD,m=11,cap=True)
            b.rod(pp+.878*Y,pp+.913*Y,.087,C(c)*1.2,WOOD,.072,m=11,cap=True)
            for h in [.36,.69]:
                u=X if coast else Z
                b.rod(pp+h*Y-u*.092,pp+h*Y+u*.092,.017,"574b47",METAL,m=6,cap=True)
        for h in [.36,.69]:
            for p0,p1 in zip(np.linspace(a,d,count+1),np.linspace(a,d,count+1)[1:]):
                b.rod(p0+h*Y,p1+h*Y,.045,C(edge)*U(.94,1.04),WOOD,m=9)


def seatline():
    """Use a true 460.900 m continuous centreline, including the returns."""
    bends=[(-281.,0),(-250.,0),(-246.,1.25),(-238.,1.25),(-235.,0),
           (-189.,0),(-185.,.62),(-179.,.62),(-175.,0),(-147.,0),(-125.,0),
           (-98.,0),(-94.,1.32),(-87.,1.32),(-83.,0),(-60.,0),
           (-41.,0),(-37.,1.08),(-26.,1.08),(-22.,0),(-4.,0),
           (3.,0),(7.,1.28),(15.,1.28),(19.,0),(38.,0),
           (58.,0),(69.,0),(72.,1.7),(76.,1.7),(80.,2.69),(84.,2.69),
           (87.,1.24),(96.,1.24),(99.,0),(117.,0),(144.,0),
           (148.,1.16),(153.,1.16),(156.,0)]
    p=A([[-8.12+.008*z+x,z] for z,x in bends])
    end=p[-1]+(460.9-np.sum(np.linalg.norm(np.diff(p,axis=0),axis=1)))*norm(V(.008,1.))
    p=np.vstack((p,end));d=np.diff(p,axis=0);L=np.linalg.norm(d,axis=1)
    assert abs(sum(L)-460.9)<1e-7
    forward=d/L[:,None];sides=forward[:,::-1]*[1,-1]
    n=norm(sides[:-1]+sides[1:]);m=n/np.sum(n*sides[1:],axis=1,keepdims=True)
    return p,L,np.vstack((sides[0],m,sides[-1]))


PLAN,LENS,MITERS=seatline()


def bx(z):
    return np.interp(z,PLAN[:,1],PLAN[:,0])


# The paths, the flower strip and the cut edge of the turf use exactly the
# same mitres. In particular no grass can spill onto the six lookout bays.
BAYS=((-251.,-236.),(-98.,-83.),(-44.,-21.),(1.,20.),(62.,101.),(143.,157.))


def brick_edge(z):
    west=bx(z)-2.35
    for l,r in BAYS:
        w=np.clip(np.minimum(z-l,r-z)*.346,0.,1.)
        west=west*(1.-w)-12.934*w
    return west


def seaside_meadow(b):
    """A wind-pruned verge. The sea path is lower than the brick promenade."""
    rng=np.random.default_rng(460900)
    rand=rng.uniform

    def verge(x,z,radius):
        return ((x>ROADLINE+.08+radius)&(x<brick_edge(z)-.145-radius)&
                (abs(z-SOUTH_STAIRS)>1.34)&(abs(z-NORTH_STAIRS)>1.34))

    # Fine bent blades catch highlights at the lip of the slope. Add shallow
    # banks of softer tufts underneath. The slight local lean is shared, but
    # the individual sprays change width, heading and height.
    z=rand(-282.,172.,49326)
    x=rand(ROADLINE,-8.,len(z))
    swell=.48+.23*np.sin(1.58*x+.527*z)+.195*np.sin(4.211*x-.889*z)+.156*np.sin(2.6*z+3.161*x)
    mask=verge(x,z,.069)&(rand(0,1,len(x))<.67+.366*swell)
    x,z,swell=x[mask],z[mask],swell[mask]
    n=len(x)
    h=rand(.052,.144,n)*(.76+.366*swell)
    width=rand(.071,.166,n)
    front=norm(np.stack((rand(-1.,1.,n),rand(-.082,.086,n),rand(-1.,1.,n)),1))
    base=np.stack((x,topography(x)-.015,z),1)
    tint=col("528848","9bb75f",np.clip(.72*swell+rand(-.186,.386,n),0,1)[:,None])
    scatter(b,base+(.434*h-.005)[:,None]*Y,width,tint,REED,norm(Y+.19*front),
            growth=rand(.044,.174,n),front=front,aspect=h*.526/width)

    # Five-vertex, tapered blades with a knee. stMap.y >= 2 selects the
    # actual geometry in the foliage pass instead of the spray cutout.
    count=min(n,3172)
    roots=base[rng.choice(n,count,replace=False)].repeat(6,axis=0)
    n=len(roots)
    a=rand(0,tau,n)
    u=np.stack((np.cos(a),a*0,np.sin(a)),1)
    v=np.cross(Y,u)
    roots+=u*rand(.001,.059,(n,1))
    roots[:,1]=topography(roots[:,0])-.022
    h=rand(.064,.184,(n,1))
    lean=u*rand(.13,.69,(n,1))+[.27,0,.069]
    w=v*rand(.004,.012,(n,1))
    knee=roots+h*(.56*Y+.33*lean)
    blades=np.stack((roots-w,roots+w,knee-w*.696,knee+w*.696,roots+h*(Y+lean)),1)
    faces=(np.arange(n)[:,None]*5+[0,2,1,1,2,3,2,4,3]).reshape(-1,3)
    t=rand(.0,1.,(n,1))
    color=col("699b48","b0cf67",t)
    wet=norm(Y+.296*u).repeat(5,axis=0)
    uv=np.broadcast_to([[0,3.],[1,3.],[0,2.44],[1,2.44],[.5,2.001]],(n,5,2))
    b.add(blades,faces,color.repeat(5,axis=0),REED,wet,uv,
          np.tile([0,0,.057,.057,.163],n),np.tile([.66,.66,.96,.96,1.21],n),group="flora")

    # Small drifts of salt-tolerant flowers. Golden centres, five cupped
    # petals, separate stems. Blossom visibility follows the live season.
    z=rand(-281.,171.,1030)
    x=rand(WEST-.22,-9.64,len(z))
    good=verge(x,z,.13)
    clumps=np.repeat(np.stack((x[good],z[good]),1),6,axis=0)
    p=clumps+rng.normal(0,[.204,.356],clumps.shape)
    x,z=p.T
    good=verge(x,z,.035)
    x,z=x[good],z[good]
    n=len(x)
    feet=np.stack((x,topography(x)-.019,z),1)
    heads=feet+np.stack((rand(-.033,.062,n),rand(.099,.189,n),rand(-.055,.053,n)),1)
    d=np.array([.0028,0,.0017])
    stems=np.stack((feet-d,feet+d,heads-d*.52,heads+d*.52),1)
    faces=(np.arange(n)[:,None]*4+[0,2,1,1,2,3]).reshape(-1,3)
    b.add(stems,faces,"688b3b",STEM,Y,extra=np.tile([0,0,.049,.049],n),group="branches")
    a=np.arange(10)*tau/10+rand(0,tau,(n,1))
    size=rand(.015,.032,(n,1))
    rad=size*np.tile([1.,.473],5)
    dx=np.cos(a)*rad;dz=np.sin(a)*rad
    dy=rad*.48+dx*rand(-.32,.37,(n,1))+dz*rand(-.51,.48,(n,1))
    ring=np.stack((dx,dy,dz),2)
    petals=heads[:,None]+np.concatenate((np.zeros((n,1,3)),ring*.266,ring),axis=1)
    ix=np.arange(10)+1;nx=ix%10+1
    pattern=np.stack((ix*0,nx,ix,ix,nx,ix+10,nx,nx+10,ix+10),axis=1).ravel()
    faces=(np.arange(n)[:,None]*21+pattern).reshape(-1,3)
    palette=A([C(c)for c in ("fffbe2","fff7dd","fffbec","f9d1dd","efb1c6","ffe289")])
    tone=palette[rng.integers(0,len(palette),n)][:,None].repeat(21,1)
    tone[:,0]=C("ffb438");tone[:,1:11]=.48*tone[:,1:11]+.52*C("ffd164")
    b.add(petals,faces,tone,BLOOM,Y,np.broadcast_to([.5,2.51],(n,21,2)),.066,group="flora")


def coastal_shelterbelt(b):
    """Layered evergreen crowns beyond the upper path, open at the stairs."""
    for j in range(128):
        z=-304.+4.016*j+U(-1.43,1.43)
        if abs(z-SOUTH_STAIRS)<6.5:continue
        x=U(8.55,12.23)
        # Expose the station approach. Keep the shorter hedges in front.
        h=U(3.5,6.13)+.812*sin(.127*z)+.363*sin(.272*z)
        w=U(1.79,3.11)
        foot=V(x,topography(x)-.31,z)
        b.rod(foot,foot+[.56,h*.82,.071],.107,"544a38",BARK,m=6)
        for i in range(3):
            p=foot+V(U(-.21,.86),h*(.43+.195*i),U(-.79,.79))
            r=V(w*(1.01-.186*i),h*.293,w*(1.13-.167*i))
            tint=C(choose(("275e48","3c8052","3d794a","43864c","487f49")))*(.83+.15*i)
            b.ellipsoid(p,r*.667,tint*.824,PLAIN,8,4,irreg=.148)
            hedge(b,p,r,tint,.493,BUSH)
        if j%2==0:
            p=V(U(6.42,7.68),.405,z+.37)
            hedge(b,p,[1.33,1.09,1.872],choose(("4f8f49","5f954e","477f48")),.541,BUSH)


def boardwalk(b):
    # The brick apron is one manifold ribbon. The shader resolves the mortar
    # at pixel scale; UV rows have the same pitch across every survey join.
    sections=np.arange(-283.,177.,8.)
    end=PLAN[-1,1]+1.935
    for a,d in zip(sections,np.minimum(np.r_[sections[1:],end],end)):
        if a>=d:continue
        z_line=np.unique(np.r_[np.linspace(a,d,23),PLAN[(PLAN[:,1]>a)&(PLAN[:,1]<d),1]])
        t,z=np.meshgrid(np.linspace(0,1,14),z_line)
        west=brick_edge(z)
        east=bx(z)-.38
        x=west*(1.-t)+east*t
        y=np.full_like(x,.003)
        b.grid(np.stack((x,y,z),2),"c0a399",FLAGSTONE,uv=np.stack((x/.209,(z-a)*9.),2),n=Y,extra=191./255.)
        for side in [0,-1]:
            xx=x[:,side:side+1] if side==0 else x[:,-1:]
            xx=xx+np.array([-.129,0.] if side==0 else [0.,.129])
            zz=np.repeat(z[:,:1],2,axis=1)
            b.grid(np.stack((xx,np.full_like(xx,.002),zz),2),"b18770",BRICK,n=Y)
    # Bench proper, its more than 350 pairs of fixings and the sloping bank
    # behind it. Mitred lofts meet at identical points at every change of bearing.
    for i,L in enumerate(LENS):
        a,d=PLAN[i:i+2];ma,md=MITERS[i:i+2]
        ang=atan2(d[0]-a[0],d[1]-a[1])
        across=V(cos(ang),-sin(ang))
        def strip(t,u,y):
            v=(1.-t[...,None])*(a+ma*u[...,None])+t[...,None]*(d+md*u[...,None])
            return np.stack((v[...,0],y+0*t,v[...,1]),-1)
        # A single broad, pale, bullnosed board with thin seams between lengths.
        al=np.linspace(-pi/2,pi/2,8)
        prof=np.array([(.213+.032*cos(q),.401+.032*sin(q)) for q in al])
        prof=np.vstack((prof*[-1,1],prof[::-1],prof[0:1]*[-1,1]))
        contour=np.r_[0,np.cumsum(np.linalg.norm(np.diff(prof,axis=0),axis=1))]
        for j in range(max(1,round(L/3.641))):
            s=max(1,round(L/3.641))
            t0=j/s;t1=(j+1)/s
            u,t=np.meshgrid(prof[:,0],np.linspace(t0,t1,max(3,round(L/s/.51))))
            p=strip(t,u,prof[:,1])
            b.grid(p,C("ecd1a8")*U(.983,1.036),WOOD,
                   uv=np.stack(((t-t0)*L,contour+0*t),-1),smoothx=True)
            if j>0:
                b.tube(p[0,1:-1],.0013,"98775a",WOOD,m=4)
            if (i==0 and j==0) or (i==len(LENS)-1 and j==s-1):
                edge=p[0 if i==0 else -1,:-1]
                b.add(edge,[[0,h,h+1] for h in range(1,len(edge)-1)],"d6b384",WOOD,
                      V(sin(ang),0,cos(ang))*(-1 if i==0 else 1))
        # Rear ceramic foot, grout and end bands.
        for lo,hi,h0,h1,c,k in [(.38,.92,-.02,.073,"907764",PAVING),
            (.92,2.058,.073,.721,"926954",BRICK),(2.058,2.222,.721,.721,"957260",BRICK),
            (2.222,3.57,.721,-.021,"a4a65e",MOSS)]:
            u,t=np.meshgrid(np.linspace(lo,hi,4),np.linspace(0,1,int(L/.62)+2))
            b.grid(strip(t,u,h0+(u-lo)*(h1-h0)/(hi-lo)),c,k)
        n=max(1,round(L/2.36))
        for j in range(n):
            t0=j/n+.09/L;t1=(j+1)/n-.09/L
            s,t=np.meshgrid(np.linspace(0,1,7),np.linspace(t0,t1,9))
            # Hand tiles: 10 columns of six, warm, blue-green, rose.
            rows=(.935+s*1.105)
            u=np.stack(((t-t0)*10./(t1-t0),s*6.),2)
            b.grid(strip(t,rows,.099+s*.631),"f4d3bb",HAND,uv=u,extra=rnd())
            p=strip(np.asarray(j/n),np.asarray(.91),.079)
            q=strip(np.asarray(j/n),np.asarray(2.062),.748)
            b.beam(p,q,.162,.049,"946852",BRICK,up=Y,bevel=.005)
        bars=round(L/.258)
        for j in range(bars):
            for offset,y in [(.866,.083),(2.127,.734)]:
                center=strip(np.asarray((j+.5)/bars),np.asarray(offset),y)
                b.box(center,[.158,.063,L/bars-.004],C("8d6353")*U(.918,1.11),BRICK,ang)
        count=max(1,round(L/1.299))
        for j in range(count):
            x,z=a+(d-a)*(j+.5)/count
            with b.at([x,0,z],ang):
                b.box([0,.017,0],[.439,.063,.195],"bdb1a3",GRANITE)
                b.box([0,.164,0],[.373,.246,.148],"c6bdae",GRANITE,bevel=.008)
                b.box([0,.324,0],[.406,.091,.116],"ca9c67",WOOD)
                for s in TWO:
                    b.rod([0,.327,s*.052],[0,.327,s*.071],.015,"867463",METAL,m=7,cap=True)
        gaps=[(z-1.409,z+1.409)for z in CROSS]
        segs=np.unique([a[1],d[1]]+[v for gap in gaps for v in gap if a[1]<v<d[1]])
        for l,r in zip(segs,segs[1:]):
            z=(l+r)*.5
            if min(abs(z-q)for q in CROSS)<1.39:continue
            x=bx(z)
            c=V(x,z)+across*1.503
            b.barrier(c[0],c[1],3.748,(r-l)/cos(ang)+.208,ang)
    # Bound the obtuse corners too. Separate straight gates leave a small
    # wedge of walkable ground inside the projecting mitre of a return.
    for x,z in PLAN[1:-1]:
        b.barrier(x+1.968,z,3.89,2.624)
    # Add fore-seats and renewal joints at the two public platforms.
    for z in (-246.2,-240.,-90.,-37.6,-26.,8.4,13.4,73.3,78.6,81.6,84.6,87.6,95.8,149.9):
        companion(b,bx(z)-1.11,z)
    for z in [-263.7,-193.94,-137.8,-87.4,-36.11,5.39,39.38,70.4,102.1,147.5]:
        beachlamp(b,bx(z)-.668,z)
    for x,z in [(-11.78,70.36),(-9.144,89.375),(-11.406,-35.23),(-5.27,95.32)]:
        with b.at([x,0,z]):
            b.lathe(O,[(0.,.159),(.077,.152),(.1,.119),(.962,.117),(.998,.11),(1.008,.026)],"a67c72",METAL,m=14)
            b.rod([0,.735,0],[0,.817,0],.119,"f7dfab",GLOW,m=16)
            b.rod([0,.903,0],[0,.946,0],.118,"675355",METAL,m=16)
            b.barrier(0,0,.474,.474)
    # Low monument. The historic name is retained on the local signage.
    with b.at([-11.23,0,65.6],0):
        rectall(b,0,0,1.62,.631,0,.163,"787574",GRANITE,.028)
        b.box([0,.487,0],[1.377,.655,.427],"635d5a",GRANITE,bevel=.053)
        b.box([0,.553,.222],[1.178,.38,.029],"a7825f",BRASS,bevel=.006)
        b.label([0,.619,.239],1.061,.163,"世界一長いベンチ","392d23")
        b.label([0,.462,.239],.831,.092,"増穂浦　460.9 m","463425")
    # Recessed side paths are protected from accidental entry at a return.
    for x,z,yaw,name,sub in [(-2.5,85.4,0,"サンセットヒルイン増穂","世界一長いベンチ　460.9 m"),
                             (5.41,89.2,pi,"道の駅 とぎ海街道","←　特産品・お食事"),
                             (-14.911,-34.53,pi,"増穂浦海岸","さくら貝の浜　→"),
                             (25.51,89.33,pi/2,"世界一長いベンチ","↑　夕日の丘")]:
        with b.at([x,SEAWALK if x<-13 else TOWN if x>10 else 0,z],yaw):
            for xx in [-.694,.694]:
                b.rod([xx,0,0],[xx,1.463,0],.052,"725248",WOOD,m=9,cap=True)
            b.box([0,1.21,0],[1.622,.472,.107],"674739",WOOD,bevel=.014)
            b.label([0,1.294,.056],1.46,.169,name,"f5e6c8")
            b.label([0,1.086,.056],1.372,.127,sub,"efce98")
            b.label([0,1.263,-.056],1.432,.216,name,"f3e3c3",pi)
            b.barrier(0,0,1.82,.363)


def companion(b,x,z):
    with b.at([x,0,z]):
        for j in range(6):
            b.box([(j-2.5)*.097,.471,0],[.092,.049,1.765],C("8a4c3d")*U(.94,1.06),WOOD,bevel=.004)
        for t in TWO:
            b.box([0,.403,t*.658],[.52,.089,.112],"643729",WOOD)
            for j in range(4):
                xx=(j-1.5)*.124
                b.box([xx,.184,t*.658],[.123,.358,.124],"824737",WOOD)
                b.rod([xx,.261,t*.711],[xx,.261,t*.732],.017,"362731",METAL,m=9,cap=True)
        b.barrier(0,0,.85,1.995)


def beachlamp(b,x,z):
    with b.at([x,0,z],-.21):
        c="855444"
        b.lathe(O,[(0,.183),(.081,.185),(.092,.129),(.818,.113),(.842,.074),(4.142,.052),(4.173,.108),(4.23,.107),(4.26,.009)],c,METAL,13)
        for yy in [.163,.82,3.669]:
            b.ring([0,yy,0],.125 if yy<1 else .063,.01,"ab8b75",BRASS,18,6)
        b.tube([[0,3.74,0],[0,3.927,0],[-.051,4.117,0],[-.176,4.229,0],[-.355,4.249,0],[-.479,4.249,0]],.041,c,METAL,9)
        with b.at([-.567,4.225,0],rz(.083)):
            b.box(O,[.549,.081,.198],"695753",METAL,bevel=.022)
            b.box([-.045,-.047,0],[.389,.03,.16],"ffd79d",GLOW,bevel=.008)
        b.barrier(0,0,.525,.525)
        b.light([-.529,4.,0],9.48,"ffb277",1.283)


def windmill(b,x,y,z,height):
    x=round(x);top=round(y+height);hub=V(x,top,z)
    b.rod([x,y-4,z],hub,.491,"dedad2",METAL,s=.292,m=10,group="far")
    b.ellipsoid(hub,[.635,.564,1.26],"e2ded6",METAL,m=9,n=5)
    b.rod(hub+.91*Z,hub+1.83*Z,.498,"f6ebde",METAL,s=.102,m=11,cap=True)
    t=U(0,tau)
    for a in np.arange(3)*tau/3+t:
        radii=np.array([.016,.053,.144,.259,.37,.482])
        w=np.array([.104,.169,.379,.31,.169,.041])[...,None]
        angle=np.linspace(0,tau,6)[None,:]
        span=radii[:,None]*height
        xx=w*np.cos(angle)+.004*span**1.58
        pp=np.stack((xx,span+0*angle,.362*w*np.sin(angle)+.035*xx),-1)
        pts=pp@rz(a).T+hub+Z*1.286
        b.grid(pts,"fbf9ef",STRAND,uv=np.broadcast_to(hub[:2],pts.shape[:2]+(2,)),extra=1.,group="solid")


def shore_horizon(b):
    # Scale the remote headlands into the far range. Leave open water due west.
    for sign in TWO:
        x,t=np.meshgrid(np.linspace(-747,240,329),np.linspace(0,1,17))
        fade=np.clip((x+734.)/157.,0.,1.)
        edge=589.-.298*x+21.*np.sin(x*.025+sign)+9.*np.sin(x*.063+sign)
        if sign>0:edge-=114
        z=sign*(edge+t*203.)
        slope=(17.+5.4*np.sin(x*.016)+5.8*np.sin(x*.042+sign)+1.8*np.sin(x*.135)+.85*np.cos(x*.387))
        h=(np.sin(pi*.689*t)**.617)*slope*fade+(.411*np.sin(x*.939+z*.621)+.911*np.sin(z*.396+1.38*x))
        y=MSL+np.where(t<.041,-2.31,h)+np.clip((x+247.)*.065,0.,13.)*t
        p=np.stack((x,y,z),2)
        tones=col("354f50","699066",np.clip(y[...,None]+17,0,29)/29.)
        b.grid(p,tones,PLAIN,shade=.981+.093*np.sin(.277*x+.395*z),group="far")
        for j in range(138):
            x=U(-561,-115)
            edge=589.-.298*x+21.*sin(x*.025+sign)+9.*sin(x*.063+sign)
            if sign>0:edge-=114
            width=U(2.08,6.53);high=U(1.71,3.67);z=sign*(edge+U(2.,17.))
            b.box([x,MSL+high*.46,z],[width,high,4.506],choose(("b2babc","d1cbc0","877967","928577")),PLAIN,U(-.291,.263),group="far")
            b.box([x,MSL+high,z],[width+.393,.61,4.843],"657475",SLATE,group="far")
        for j in range(7):
            x=-624+j*81.+U(-22.,14.)
            edge=589.-.298*x+21.*sin(x*.025+sign)+9.*sin(x*.063+sign)
            if sign>0:edge-=114
            y=MSL+9.26
            windmill(b,x,y,sign*(edge+78.),U(18.93,27.))
        for n in range(3):
            q=V(-372.-n*38.,MSL+.396,sign*(652.+n*7.-106*(sign>0)))
            b.box(q,[37.88,1.611,2.729],"787e7e",STONE,.174*sign,group="far")
    for k in range(3):
        z,t=np.meshgrid(np.linspace(-1247,1287,368),np.linspace(0,1,12))
        x=196.+90.*k+t*126.+23.*np.cos(z*.018+k)
        y=TOWN-7.3+(np.sin(t*2.124))**.714*(49.+21.*k+14.*np.sin(z*.016+k)+
                     5.1*np.sin(z*.063-k)+1.85*np.sin(z*.14+x*.07)+.997*np.sin(z*.314))
        b.grid(np.stack((x,y,z),-1),["728a5e","718d74","849a89"][k],PLAIN,
               shade=.91+.107*t+.074*np.sin(x*.413+z*.292),group="far")


def roof_pyramid(b):
    # Distinctive glazed roof of the adjacent seaside mall.
    c="c0cbd0"
    bed(b,79,-18.7,47.,45.6,"c9c8c4",TILE,TOWN+5.63,5.9)
    for y in [TOWN+5.51,TOWN+5.79]:
        b.box([79,y,-18.7],[47.82,.233,46.36],"9ca1a1",METAL)
    for x in np.linspace(57.,101.,14):
        b.box([x,TOWN+2.81,4.153],[2.83,3.77,.084],"62808d",WINDOW)
        b.box([x,TOWN+4.811,4.242],[3.19,.211,.51],"6f7574",METAL)
    for z in np.linspace(-39.5,2.,16):
        b.box([55.419,TOWN+2.76,z],[.124,3.92,2.36],"6b8991",WINDOW)
    with b.at([77,TOWN+5.84,-21]):
        w=11.595;h=10.593
        for s in range(4):
            with b.at(O,s*pi*.5):
                a=V(-w,0,w);q=V(w,0,w);u=Y*h
                b.add([a,q,u],[[0,1,2]],"8199a8" if s%2 else "c8c9c5",WINDOW)
                for j in range(14):
                    t=j/14.
                    b.rod(a*(1-t)+u*t,q*(1-t)+u*t,.052,c,METAL,m=7)
                    b.rod(a*(1-t)+q*t,u,.059,c,METAL,m=6)
                    if s%2==1:
                        o=(a+q)*.5*(1-t)+u*t
                        w1=(1.-t)*w
                        for k in range(13):
                            b.box(o+V((k-6.)*(w1/7.),.171,-.074),[w1*.122,.056,.802],
                                  C("7994a4")*U(.91,1.12),GLASS,rx(.744))
        b.box([0,h,0],[.635,.278,.635],"c1ced4",METAL)
    for x in [57.4,63.2,69.,94.]:
        b.box([x,TOWN+6.17,-5.812],[4.613,.841,3.434],"abb5b3",METAL)
        for z in [-6.346,-5.412]:
            b.rod([x,TOWN+6.566,z],[x,TOWN+6.641,z],.422,"616768",METAL,m=12,cap=True)


def nearby(b):
    data=json.loads(Path(__file__).with_name('area_masuho.json').read_text(encoding='utf8'))
    roof_pyramid(b)
    # GSI footprints outside the authored station. Low roofline, not a ring of
    # hills around the scene: the sea has a deliberately unobstructed horizon.
    for idx,(elev,ring) in enumerate(data["buildings"]):
        if idx in (3,16,109,292,373,406):continue
        block=floorplan(ring).simplify(.3)
        if block.is_empty:continue
        x,z=block.centroid.coords[0]
        if x<26 or x>256 or abs(z)>404 or block.area<16:continue
        if block.intersects(rect(24,36.8,99,97)):continue
        h=elev if 2.8<elev<13.9 else U(4.43,7.413) if block.area<384 else U(6.489,9.178)
        if idx in [83,84]:h=3.35
        tint=choose(["ccc2a9","cabba8","b3ada7","c8ccbf","baad92","968b85","ad9d88","bdd0cc"])
        with b.at([0,TOWN,0],group="far"):
            for poly in components(block):
                if poly.area<11:continue
                q=A(poly.exterior.coords)
                for a,d in zip(q,q[1:]):
                    L=np.linalg.norm(d-a)
                    if L<.05:continue
                    f0,f1=V(a[0],-.09,a[1]),V(d[0],-.09,d[1])
                    bays=max(1,round(L/2.412))
                    pts=[[f0,f1],[f0+Y*h,f1+Y*h]]
                    b.grid(pts,C(tint)*U(.902,1.062),52,uv=[[[0,0],[bays,0]],[[0,round(h/3.43)],[bays,round(h/3.43)]]],
                           extra=rnd())
                    if x<139 and abs(z)<229:
                        b.beam(f0+Y*h,f1+Y*h,.413,.267,"6a635f",SLATE,up=Y)
                b.polygon(poly,h,"676669",ROOF)
                if poly.area<518 and x<201:
                    com=A(poly.minimum_rotated_rectangle.exterior.coords)[:4]
                    if np.linalg.norm(com[1]-com[0])>np.linalg.norm(com[2]-com[1]):com=np.roll(com,1,axis=0)
                    v=np.column_stack([com[:,0],np.full(4,h),com[:,1]])
                    r1,r2=(v[0]+v[1])*.5+1.51*Y,(v[2]+v[3])*.5+1.51*Y
                    b.grid([[v[0],v[3]],[r1,r2],[v[1],v[2]]],"545153",ROOF)
                    b.add([v[0],v[1],r1,v[2],v[3],r2],[[0,1,2],[3,4,5]],tint,PLAIN)
    # Port utility lines beyond the visitor apron.
    for z in np.arange(-149.,205.,31.6):
        x=112.2-.076*z
        b.rod([x,TOWN,z],[x,TOWN+10.71,z],.146,"8e8c85",STONE,s=.087,m=10)
        for y in [9.32,10.212]:
            b.box([x,TOWN+y,z],[2.168,.106,.128],"7b7975",METAL)
            for d in [-.94,0,.94]:
                t=np.linspace(0,1,9)
                path=np.stack((x+d-2.4016*t,TOWN+y-.713*np.sin(t*pi),z+31.6*t),1)
                b.tube(path,.018,"4b4b4f",METAL,m=4)


def dune_life(b):
    rng=np.random.uniform
    # Low beach bindweed, pale seed heads and windswept shrubs. Lower grasses
    # are cut back at each tread and throughout the clear walking ribbon.
    slots=[(-57.,-45.,9138,.19),(-42.35,-18.25,16481,.221),
           (-13.061,-11.51,3156,.108),(-2.31,-.2,1743,.179),(3.7,6.84,4442,.222),
           (7.15,23.19,6370,.331)]
    for x0,x1,N,h in slots:
        x=rng(x0,x1,N);z=rng(-309.,193.,N)
        if x0<-18.3:
            mask=abs(z-NORTH_STAIRS)>1.711
        elif x0>7:
            mask=abs(z-SOUTH_STAIRS)>2.115
        else:
            mask=(abs(z-92.)>1.375)&(abs(z+31.5)>1.375)
            if x0<-10.7:
                for l,r in BAYS:
                    mask&=(z<l)|(z>r)
                mask&=x<bx(z)-2.531
            if x0<0 and x0>-4:mask&=x>bx(z)+3.56
        x=x[mask];z=z[mask]
        n=len(x);dim=rng(h*.661,h*1.642,n);yy=topography(x)
        if x0 in (-57.,-42.35,7.15):
            from_x,to_x=np.where(x<8,7.1,16.4),np.broadcast_to(23.9,n)
            if x0<-18.3:
                from_x,to_x=(-57.,-45.) if x0==-57. else (-42.45,CAP)
            else:
                from_x=np.where(x<15.5,7.1,16.4);to_x=np.where(x<15.5,14.6,23.9)
            yy=yy+np.maximum(0.,np.sin(pi*(x-from_x)/(to_x-from_x)))*(
                .23*np.sin(.151*z+x*.288)+.11*np.cos(.986*z+x*.512))*np.clip((abs(z-(92. if x0>0 else -31.5))-2.6)/7.8,0,1)
        p=np.stack((x,yy+dim*.37-.017,z),-1)
        front=norm(rng(-1,1,(n,3))*[1.,.19,1.])
        tint=col("76883c","d9b760",np.clip(.5+.251*np.sin(x*.596+z*.158)+rng(-.281,.291,(n,)),0,1)[:,None])
        scatter(b,p,dim*.578,tint,REED,norm(front*.5+Y),front=front,aspect=1.159)
    # Windswept vegetation on the landward side screens the parking area.
    for j in range(372):
        z=U(-319.,201.);x=U(10.21,22.1)
        if abs(z-92)<4.307:continue
        w=U(.94,2.95);h=w*U(.634,1.32);p=V(x,topography(x)+.21*h,z)
        c=choose(VINE)
        b.ellipsoid(p,[w*.804,h*.78,w*.77],C(c)*.827,PLAIN,8,4,irreg=.119)
        hedge(b,p,[w,h,w*1.21],c,.409,BUSH)
    for j in range(215):
        z=U(-296.,188.);x=U(-54.151,-22.7)
        if abs(z+31.5)<3.4:continue
        w=U(.31,1.371)
        hedge(b,[x,topography(x)+.066,z],[w,w*.489,w*1.12],choose(VINE),.332,BUSH)
    for x0,dz in [(-56.622,-35.91),(-55.671,-28.8),(-20.696,-28.11),(-19.94,88.219),
                  (-54.31,70.219),(7.414,88.),(7.329,96.)]:
        for j in range(18):
            x=x0+U(-.584,.591);z=dz+U(-.848,.841);yy=topography(x)
            if x<0:yy+=.029
            grass(b,[x,yy,z],[.242,.244],n=17,c=choose(VINE),h=.207)
            c=choose(("f3cbd4","fff3e6","e9b7ec","efc7d0"))
            p=V(x,yy+U(.115,.227),z)
            b.rod(p-.21*Y,p,.002,"71823f",STEM,m=4)
            t,a=np.meshgrid([.014,.022,.036],np.linspace(0,tau,12))
            y=(t-.01)*.919+.004*np.sin(5*a)
            b.grid(p+np.stack((t*np.cos(a),y,t*np.sin(a)),2),c,PASTE,shade=.88+3*t)
            b.ellipsoid(p+[0,.008,0],[.013,.008,.013],"fdcf82",FOOD,6,3)
    for j in range(168):
        z=U(-275.,173.)
        if min(abs(z-i)for i in CROSS)<1.78:continue
        x=bx(z)+U(.12,.43)
        grass(b,[x,-.011,z],[.159,U(.34,1.641)],19,choose(REEDS),U(.053,.154))
    # Coastal pines and their understory are far enough back to retain the view.
    for j,z in enumerate([-246,-201,-118,-93,-73,-49,-29,9,43,54,82,101,118,140,189]):
        x=U(13.184,20.628);h=U(4.241,6.761)
        if j%3==0:pine(b,[x,topography(x)-.318,z],h,detail=.29,axis=.513)
        else:bush_tree(b,[x,topography(x)-.296,z],h,quality=.397,bend=.164)


SLATE_TILE="484348"
POST="825134"
TIMBER="79432a"
UMBER="46302a"
MORTAR="d6b38f"
PORCH="d9cfb0"
WALL="eee5d0"
XWEST,XEAST,FORE,BACK=-11.918,8.739,8.916,-12.083
DINER=-4.435


def shade_bounds(b):
    """Station roof, porch and museum cover. Rotate the actual footprints for
    shelter detection; approximate the light volumes with overlapping strips."""
    rooms=[(XWEST,BACK,XEAST,FORE),(XWEST,-14.281,DINER,-6.361),(8.721,1.54,15.71,12.451)]
    eaves=[(-4.96,FORE,5.224,13.186),(XWEST-.45,FORE,-4.819,11.306),(5.131,FORE,8.798,10.821)]
    for i,(x0,z0,x1,z1) in enumerate(rooms+eaves):
        x,z=station_pt(.5*(x0+x1),.5*(z0+z1))
        b.roof(x,z,x1-x0+.419,z1-z0+.4,YAW)
        if i<len(rooms):b.metadata['wood'].append([x,z,x1-x0,z1-z0,YAW])
    shape=unary_union([Polygon([station_pt(x,z) for x,z in rect(a,d,c,e).exterior.coords]) for a,d,c,e in rooms])
    lo,_,hi,_=shape.bounds
    line=np.linspace(lo-.12,hi+.12,9)
    for a,d in zip(line,line[1:]):
        x0,z0,x1,z1=shape.intersection(rect(a,30,d,100)).bounds
        b.metadata['interiors'].append([x0-.062,TOWN-.086,z0-.067,x1+.062,TOWN+5.647,z1+.068])


def roof_sheet(b,x,z,half,start,end,base,rise,front=True):
    # The gable runs along local Z; the lower projection has a slatted vent.
    for s in TWO:
        a=V(x,base+rise,z);e=V(x+s*half,base,z)
        pitch=math.hypot(half,rise)
        b.beam(a,e,end-start,.183,SLATE_TILE,ROOF,up=Y)
        b.beam(a-.137*Y,e-.137*Y,end-start-.117,.14,"ad784c",WOOD,up=Y)
        for j in range(1,max(2,round(pitch/.273))):
            t=j/round(pitch/.273)
            p=a*(1.-t)+e*t+Y*.086
            b.box(p,[.067,.042,end-start-.055],"38383e",ROOF)
        for f in [start,end]:
            b.beam([a[0],a[1],f],[e[0],e[1],f],.158,.298,"e0d3b7",PLAIN,up=Y)
            b.beam([a[0],a[1]+.184,f],[e[0],e[1]+.184,f],.212,.076,"565152",METAL,up=Y)
        for j in np.arange(start+.078,end-.019,1.064):
            b.beam([a[0],a[1]-.241,j],[e[0],e[1]-.241,j],.089,.138,POST,WOOD,up=Y)
        b.box([e[0],base-.138,z],[.245,.28,end-start+.189],"635048",WOOD)
        b.rod([e[0]+s*.158,base-.112,start],[e[0]+s*.158,base-.112,end],.068,"625a58",METAL,m=9,cap=True)
    b.rod([x,base+rise+.163,start-.127],[x,base+rise+.163,end+.127],.146,"5e554e",ROOF,m=10,cap=True)
    if front:
        for z0 in [BACK,FORE]:
            pp=[[x-half+.82,base-.02,z0],[x+half-.82,base-.02,z0],[x,base+rise-.232,z0]]
            b.add(pp,[[0,1,2]],WALL,PLAIN,Z)
            for xx in np.arange(x-half+.911,x+half-.879,1.032):
                y=base+rise*(1.-abs(xx-x)/half)-.199
                if y>base:b.box([xx,(base+y)*.5,z0],[.073,y-base,.146],UMBER,WOOD)
            b.box([x,base,z0],[2*half-1.21,.311,.286],TIMBER,WOOD)
    else:
        wall=end-.531
        pts=[[x-half+.2,base-.019,wall],[x+half-.2,base-.019,wall],[x,base+rise-.067,wall]]
        b.add(pts,[[0,1,2]],"322a2a",WOOD,Z)
        for j in np.arange(-half+.394,half-.331,.131):
            h=rise*(1.-abs(j)/half)-.116
            if h>0:b.box([x+j,base+h*.5,wall+.039],[.039,h,.073],UMBER,WOOD)
        for y in np.arange(.078,rise-.13,.121):
            w=half*2*(1.-(y+.071)/rise)
            if w>.05:b.box([x,y+base,wall+.076],[w,.047,.042],"684736",WOOD)
        b.box([x,base,wall],[half*2-.201,.171,.182],"624332",WOOD)


def mono_eave(b,x0,x1,z0,z1,y0,y1):
    x=(x0+x1)*.5
    b.beam([x,y0,z0],[x,y1,z1],x1-x0,.163,"5a5151",ROOF,up=Y)
    b.beam([x,y0-.129,z0],[x,y1-.129,z1],x1-x0-.027,.164,"9a6745",WOOD,up=Y)
    for p in np.linspace(x0,x1,round((x1-x0)/.477)+1):
        b.beam([p,y0+.076,z0],[p,y1+.076,z1],.042,.064,"403b3d",ROOF,up=Y)
        b.beam([p,y0-.219,z0],[p,y1-.219,z1],.068,.101,"704328",WOOD,up=Y)
    for t in np.arange(0.,1.,.231/(z1-z0)):
        b.box([x,y0*(1-t)+y1*t+.093,z0*(1-t)+z1*t],[x1-x0,.052,.069],"3f3d41",ROOF)
    b.box([x,y1-.062,z1],[x1-x0,.221,.094],UMBER,WOOD)
    b.rod([x0,y1-.146,z1+.107],[x1,y1-.146,z1+.107],.073,"5c5550",METAL,m=11,cap=True)


def window_wall(b,p,w,h,yaw=0,clerestory=True,n=4,hit=True):
    with b.at(p,yaw):
        if hit:b.barrier(0,0,w+.518,.494)
        for y,t in [(.371,.786),(h-.354,.734)]:
            b.box([0,y,0],[w,t,.172],WALL,PLAIN)
        for y,t in [(.085,.172),(.768,.123),(2.762,.146),(h-.683,.128)]:
            b.box([0,y,0],[w+.014,t,.217],TIMBER,WOOD)
        bottom=.809;top=2.716
        for a,d in [(bottom,top),(2.821,h-.701)]:
            if d-a<.09:continue
            if a>2.8 and not clerestory:
                b.box([0,(a+d)*.5,0],[w,d-a,.123],WALL,PLAIN)
                continue
            facing(b,[0,(a+d)*.5,0],w-.124,d-a,"a2bec8",GLASS)
            for i in range(n):
                x=-w/2+(i+.5)*w/n
                b.box([x,(a+d)*.5,0],[.033,d-a,.048],"554e4b",METAL)
                if a<2.8:
                    for y in [1.01,1.79,2.37]:
                        b.box([x,y,.028],[.074,.016,.019],"a09784",METAL)
                    b.box([x,1.973,0],[w/n,.029,.056],"554d47",METAL)
        for x in np.linspace(-w/2,w/2,n+1):
            b.box([x,h*.5,0],[.17,h,.256],POST,WOOD)
            b.box([x,.221,0],[.214,.443,.274],"c3b8ab",GRANITE)
        b.box([0,.81,0],[w,.035,.336],"99653a",WOOD)


def brick_pier(b,x,z,h=3.226,sz=.488):
    with b.at([x,0,z]):
        b.box([0,.154,0],[sz+.062,.308,sz+.062],"c5bcb0",GRANITE,bevel=.014)
        b.box([0,(h+.271)*.5,0],[sz,h-.282,sz],MORTAR,BRICK)
        n=round((h-.289)/.094)
        gap=(h-.289)/n
        for j in range(n):
            y=.289+gap*(j+.5)
            b.box([0,y,0],[sz+.009,gap-.003,sz+.009],C(MORTAR)*U(.956,1.033),BRICK)
        b.box([0,h-.139,0],[sz+.206,.202,sz+.207],"70503d",WOOD)
        b.barrier(0,0,sz+.285,sz+.285)



def oak_floor(b,x,z,w,d,y,c,step,length):
    # Long boards bake in short matching spans. A shadow under a fixture then
    # stays local to its feet instead of darkening the opposite end of the aisle.
    rows=math.ceil(d/step)
    cols=math.ceil(w/.141)
    with b.at([x,y,z]):
        dx=w/cols;dz=d/rows
        for row in range(rows):
            a=-.5*w;i0=0
            while a<.5*w-.001:
                b1=min(w*.5,a+length*(U(.29,1.01) if a==-w*.5 else U(.93,1.08)))
                if .5*w-b1<.24:b1=.5*w
                i1=round((b1+w*.5)/dx)
                u,v=np.meshgrid(np.arange(i0,i1+1),[row,row+1])
                # A low contrast joint lies in the wood colour and shifted
                # grain itself. No backer, sliver triangle or open floor joint.
                px=u*dx-.5*w;pz=v*dz-.5*d
                offset=.128*((row*11+i0*3)%23)
                b.grid(np.stack((px,px*0,pz),2),C(c)*U(.968,1.038),WOOD,
                       uv=np.stack((px+offset,pz+offset*3.87),2),n=Y)
                i0=i1;a=b1


def station_hall(b):
    cream="e8d7ba";w=XEAST-XWEST
    # Continuous entrance, counter, market and rear gallery on one floor.
    b.box([-.544,-.113,-1.61],[23.57,.159,21.23],"a59983",STONE)
    oak_floor(b,-1.591,-1.58,20.651,20.992,y=.001,c="cda979",step=.163,length=2.815)
    oak_floor(b,-8.183,-13.18225,7.442,2.2125,y=.001,c="c4a275",step=.183,length=2.361)
    bed(b,12.109,6.994,7.232,11.004,"ccc4b7",PAVING,y=-.002)
    for x in [XWEST,XEAST]:
        yaw=(-1 if x<0 else 1)*pi*.5
        for z0,z1,n in [(BACK,-6.357,2),(-6.357,-1.48,2),(-1.48,3.889,2),(3.889,FORE,2)]:
            if x>0 and z0>-.1:
                b.box([x,2.281,(z0+z1)*.5],[.19,4.562,z1-z0],WALL,PLAIN)
                b.barrier(x,(z0+z1)*.5,.449,z1-z0+.147)
            else:window_wall(b,[x,0,(z0+z1)*.5],z1-z0,4.613,yaw,n=n)
    for x0,x1 in [(XWEST,DINER),(DINER,-3.79),(3.81,XEAST)]:
        if x1-x0<.712:
            rectall(b,(x0+x1)*.5,FORE,x1-x0,.206,0,4.56,cream,PLAIN,0)
        else:window_wall(b,[(x0+x1)*.5,0,FORE],x1-x0,4.612,clerestory=False,n=3 if x0<-10 else 2)
    # Full-height inset automatic glass doors. The leaves are parked to either side.
    b.box([0,3.674,FORE],[7.612,1.9,.232],WALL,PLAIN)
    for s in TWO:
        x=2.515*s
        facing(b,[x,1.385,FORE],2.574,2.672,"8ba6b1",GLASS)
        for xx in [1.236,2.518,3.79]:
            b.box([s*xx,1.385,FORE],[.076,2.777,.125],"3e3835",METAL)
        for yy in [.077,1.019,2.687]:
            b.box([x,yy,FORE],[2.559,.092,.104],"373836",METAL)
        b.box([x,1.12,FORE+.039],[2.553,.061,.014],"e1d3ac",METAL)
        for xx in [1.876,3.148]:
            b.box([s*xx,1.617,FORE+.041],[.379,.534,.025],"faf0d9",PAPER)
            b.label([s*xx,1.753,FORE+.057],.34,.08,"ご案内","8f3c32")
            for j in range(7):
                b.box([s*xx,1.622-j*.032,FORE+.061],[.245+.037*cos(31*j),.01,.004],"6d6152",PAPER)
        b.barrier(x,FORE,2.977,.493)
    b.box([0,2.756,FORE],[7.823,.229,.253],"503c2e",METAL)
    b.box([0,2.627,FORE+.072],[.267,.067,.093],"282d31",METAL)
    b.box([0,.009,FORE],[7.626,.017,.103],"78736c",METAL)
    b.box([0,2.912,FORE-.181],[.579,.225,.048],"3c8b72",LIT)
    b.label([0,2.91,FORE-.215],.453,.153,"出口",WHITE,pi)
    # Walls at back of the sales hall, plus the small projecting museum bay.
    for x0,x1,y0,y1 in [(DINER,XEAST,0.,4.645),(XWEST,DINER,2.691,4.647)]:
        b.box([(x0+x1)*.5,(y0+y1)*.5,BACK],[x1-x0,y1-y0,.184],WALL,PLAIN)
        if y0==0:b.barrier((x0+x1)*.5,BACK,x1-x0+.204,.45)
    for x,z,w,d in [((XWEST+DINER)*.5,-14.244,DINER-XWEST,.161),
                     (XWEST,-13.166,.161,2.16),(DINER,-13.166,.161,2.16),
                     (DINER,-11.212,.168,1.754),(DINER,-7.245,.168,1.856),
                     (-8.157,-6.39,7.441,.166)]:
        rectall(b,x,z,w,d,0,3.259,WALL,PLAIN,0,.26)
    b.box([-8.18,3.229,-10.378],[7.811,.164,8.353],"ede3d6",PLAIN)
    b.box([-8.18,3.379,-13.386],[8.069,.206,2.921],SLATE_TILE,ROOF)
    # Ridge and purlins over the exposed wooden dining hall.
    roof_sheet(b,-1.578,-1.655,11.16,-12.995,9.685,4.644,2.442)
    for xx in [DINER,.07,4.381]:
        for zz in [-6.35,-1.53,3.881]:
            if xx==.07:continue
            x=xx if xx!=4.381 else 4.402
            b.box([x,2.344,zz],[.235,4.688,.235],POST,WOOD)
            b.barrier(x,zz,.596,.596)
            b.box([x,4.071,zz],[.431,.347,.363],TIMBER,WOOD)
    for z in [-11.953,-9.049,-6.35,-3.935,-1.53,1.126,3.881,6.442,8.832]:
        b.box([-1.59,4.291,z],[20.723,.341,.187],TIMBER,WOOD)
        for x in [-10.736,-6.35,-2.164,2.323,6.528]:
            litbar(b,x,4.015,z,.157,1.412)
        for x in [-10.555,-5.876,-.692,4.335]:
            b.rod([x,4.23,z-.149],[x,4.025,z-.145],.023,"594b44",METAL,m=7)
            v=V(x,3.971,z-.163)
            b.rod(v+.106*Y,v-.091*Y,.062,"f8efdb",METAL,m=10)
            b.rod(v-.096*Y,v-.082*Y,.06,"fff4cd",MILK,m=11,cap=True)
    for x in [DINER,4.388]:
        b.box([x,4.037,-1.582],[.243,.31,21.039],POST,WOOD)
    for x,z in [(-8.233,1.418),(-8.35,6.14),(-2.464,4.136),(-2.212,-3.85),(4.751,-6.29),(4.,3.618),(-8.21,-10.215)]:
        b.light([x,3.053 if z>-9 else 2.654,z],6.238,"ffe6c2",.854)
    # Front porch and deep hipped side canopies.
    roof_sheet(b,.049,10.446,4.357,8.002,12.89,3.61,1.379,front=False)
    for x in [-4.219,4.331]:
        brick_pier(b,x,12.099,3.338,.483)
        brick_pier(b,x,9.153,3.339,.619)
    mono_eave(b,-5.174,5.273,11.898,13.094,3.541,3.262)
    mono_eave(b,-12.61,-4.319,8.48,11.236,3.511,2.938)
    mono_eave(b,4.344,9.231,8.577,10.782,3.591,3.054)
    for z in [9.61,10.85,12.293]:
        b.box([.04,3.108,z],[9.83,.261,.262],"714530",WOOD)
        for x in [-3.61,3.7]:
            b.rod([x,3.014,z+.051],[x,2.951,z+.273],.102,"c1b29c",METAL,m=12)
            b.rod([x,2.951,z+.276],[x,2.941,z+.288],.091,"fff2d7",GLOW,m=13,cap=True)
    for x in [-11.899,-7.582]:
        rectall(b,x,10.786,.179,.179,0,2.937,UMBER,WOOD,0,.314)
    # Projecting right-hand visitor facilities and covered notice boards.
    for x,z,w,d in [(12.198,1.532,6.996,.208),(15.661,6.994,.204,10.923),
                    (12.226,12.418,6.947,.191)]:
        rectall(b,x,z,w,d,.0,3.023,"e1d8bf",PLAIN,0,.296)
    b.box([12.128,3.076,6.996],[7.775,.234,11.757],"615750",ROOF)
    mono_eave(b,8.553,16.362,11.282,13.551,3.262,2.962)
    b.barrier(12.116,6.969,7.514,11.373)
    b.barrier(12.337,12.627,7.39,.574)
    for x in [8.86,12.283,15.681]:
        b.box([x,1.439,12.61],[.211,2.878,.288],"554739",WOOD)
    for x,name in [(10.56,"周辺観光案内"),(13.938,"富来の見どころ")]:
        b.box([x,1.443,12.554],[2.826,1.671,.094],"58483e",WOOD)
        b.box([x,1.443,12.616],[2.688,1.526,.044],"f3e9c8",PAPER)
        b.label([x,2.,12.643],2.32,.234,name,"4a6b57")
        for i in range(4):
            xx=x+(i-1.5)*.619
            b.box([xx,1.463,12.647],[.548,.436,.009],["618e98","748c5a","db9567","797593"][i],PAPER)
            b.label([xx,1.137,12.657],.542,.131,["増穂浦","巌門","機具岩","福浦港"][i],"714b30")
            for j in range(3):
                b.box([xx,1.03-j*.066,12.649],[U(.39,.518),.024,.01],"917060",PAPER)
        b.barrier(x,12.549,3.105,.511)
    bed(b,0,10.901,10.64,3.906,"bdb2a0",PAVING,-.006)
    bed(b,-8.511,10.092,6.714,2.361,"bcb5a3",PAVING,-.007)
    bed(b,6.672,9.887,2.701,1.951,"c1b7aa",PAVING,-.007)


def road_banner(b,p,text,top,bg):
    with b.at(p,-.282):
        b.barrier(.224,0,1.173,.835)
        b.box([0,.079,0],[.479,.158,.432],"aea79a",STONE,bevel=.037)
        b.rod([0,.137,0],[0,2.849,0],.019,"eae4ca",METAL,m=9,cap=True)
        b.rod([-.048,2.743,0],[.782,2.743,0],.013,"ddd3bd",METAL,m=7)
        for y in np.linspace(.82,2.616,6):
            b.box([.031,y,0],[.088,.064,.012],"d7ccb9",CLOTH)
        # Fabric and border share the same real rippled cross-section. The
        # printed strokes are on the flatter front section near the pole.
        x,y=np.meshgrid(np.linspace(.061,.718,19),np.linspace(.636,2.685,23))
        z=.037*np.sin(.621+13.36*x+y*2.)*x-.053*x
        b.grid(np.stack((x,y,z),2),bg,FLAG,uv=np.stack([x,y],2),n=Z,extra=(x-.06)*.11)
        b.label([.364,1.639,.027],.457,1.464,text,"fff0d4",ts="brush",vertical=True)
        b.label([.37,2.498,.028],.548,.113,top,"fff0d1",ts="sans")
        for xx in [.108,.662]:
            b.box([xx,1.66,.017],[.012,1.923,.007],"f2dbac",CLOTH)


def vending(b,x,z,c):
    with b.at([x,0,z]):
        rectall(b,0,0,1.061,.741,.04,1.871,c,METAL,.032,.349)
        b.box([0,1.283,.379],[.981,.876,.049],"38333a",METAL,bevel=.012)
        for i in range(3):
            y=.958+i*.273
            b.box([0,y-.048,.42],[.938,.024,.112],"b6b9b6",METAL)
            b.box([0,y+.179,.41],[.952,.027,.092],"f3faff",MILK)
            for xx in np.linspace(-.408,.405,11):
                body=choose(["8ac1d6","fdd6aa","b85338","c59150","5a7391","9ba141"])
                b.rod([xx,y-.033,.421],[xx,y+.114,.421],.028,body,GLAZE,m=7,s=.032)
                b.rod([xx,y+.113,.421],[xx,y+.145,.421],.024,"ddd9d4",METAL,m=7,s=.015,cap=True)
                b.rod([xx,y+.023,.421],[xx,y+.087,.421],.033,"f8ead1",PAPER,m=7)
                b.box([xx,y-.061,.48],[.044,.013,.011],"f9e5c0",GLOW)
        b.box([0,.266,.38],[.837,.236,.033],"332e35",METAL,bevel=.013)
        b.box([0,.283,.411],[.814,.129,.021],"55545a",GLASS)
        b.box([.342,.649,.408],[.251,.234,.07],"45404a",METAL)
        b.box([.349,.684,.455],[.211,.039,.034],"aba9a4",METAL)
        b.label([-.096,.621,.388],.538,.151,"お飲み物",WHITE)
        for xx in [-.393,.393]:
            b.box([xx,.037,0],[.172,.073,.776],"615c57",STONE)


def compressor(b,p):
    with b.at(p):
        for s in TWO:b.box([s*.412,.993,0],[.039,1.986,.523],"645645",METAL)
        for y in [.497,1.441]:
            b.box([0,y,0],[.79,.73,.568],"b7b5a5",METAL,bevel=.029)
            b.rod([-.071,y,.282],[-.071,y,.298],.271,"514e4b",METAL,m=19,cap=True)
            b.ring([-.071,y,.299],.273,.018,"b8b4aa",METAL,27,6,rx(pi*.5))
            for j in range(13):
                u=(j-6)*.041
                b.box([-.071+u,y,.306],[.011,2*sqrt(.271**2-u*u),.009],"999387",METAL)
            b.box([.271,y+.184,.29],[.119,.086,.011],"e9e0be",PAPER)
        b.barrier(0,0,1.132,.956)


def station_signs(b):
    with b.at([-8.662,0,11.87],-.06):
        for x in [-2.165,1.986]:
            b.box([x,.091,0],[.673,.182,.645],"a49882",GRANITE)
            b.rod([x,.111,0],[x,1.428,0],.045,"767069",METAL,m=9)
        b.box([0,.877,0],[5.748,1.386,.139],"c3c3b5",METAL,bevel=.028)
        b.box([0,.886,.079],[5.537,1.235,.024],"eee9dc",PLAIN)
        b.box([-1.561,1.109,.098],[2.112,.55,.018],"a5352f",PLAIN)
        b.box([0,.517,.1],[5.524,.45,.021],"294740",PLAIN)
        b.label([-1.567,1.12,.111],1.993,.499,"道の駅","fff6e4",ts="brush")
        b.label([1.118,1.139,.104],2.977,.557,"とぎ海街道","302a2a",ts="brush")
        b.label([0,.52,.114],5.119,.361,"観光案内所　特産品　おみやげ","fef8e7",ts="brush")
        for x in np.arange(-2.544,2.705,1.046):
            for y in [.248,1.505]:
                b.rod([x,y,.093],[x,y,.125],.021,"777570",METAL,m=8,cap=True)
            b.rod([x,1.531,-.033],[x,1.604,.102],.033,"696966",METAL,m=8,cap=True)
        b.barrier(0,0,5.977,.932)
    for xx,c in [(-10.776,"ad453b"),(-9.643,"eee9d9")]:
        vending(b,xx,9.472,c)
    compressor(b,[-5.485,0,9.504])
    for x,z,txt,hue in [(-2.521,13.452,"営業中","b05037"),(2.884,13.652,"男爵ソフト","b58729"),
                        (6.277,11.752,"甘えび","ac4936")]:
        road_banner(b,[x,0,z],txt,"富 来",hue)
    for x,z in [(2.608,9.635),(7.116,9.424)]:
        with b.at([x,0,z]):
            for zz in np.arange(-.142,.209,.113):
                b.box([0,.407,zz],[2.269,.069,.109],OAK,WOOD,bevel=.007)
            for y in [.644,.766,.888]:
                b.box([0,y,-.238],[2.269,.102,.058],OAK,WOOD,rx(-.132))
            for s in TWO:
                b.box([s*.811,.191,0],[.163,.382,.428],"a5a3a0",GRANITE)
                b.beam([s*.811,.121,-.114],[s*.811,.92,-.289],.047,.052,UMBER,WOOD)
            b.barrier(0,0,2.556,.913)
    # Black lacquer struts carrying the awning, drain chains and gutters.
    for x in [-12.377,5.175,9.081,15.764]:
        z=11.116 if x<0 else 10.715 if x<10 else 13.288
        b.rod([x,.0,z],[x,2.924,z],.049,"5c534b",METAL,m=10)
        for y in [.207,.923,1.967,2.732]:
            b.rod([x,y,z],[x,y+.043,z],.063,"ab9d87",METAL,m=9)
        b.barrier(x,z,.384,.384)


def kei_car(b,x,z,yaw,c,van):
    """Short wheelbase port-town compacts without marks or liveries."""
    with b.at([x,0,z],yaw):
        b.barrier(0,0,2.133,3.987)
        h=1.781 if van else 1.512
        d=1.573 if van else 1.356
        # Smooth body, chamfered corners and tapered glasshouse.
        def skin(h0,h1,w0,w1,d0,d1,z0,z1,col,mat):
            a,t=np.meshgrid(np.linspace(0,tau,33),np.linspace(0,1,4))
            x=np.sign(np.cos(a))*np.power(np.abs(np.cos(a)),.322)*(w0*(1.-t)+w1*t)
            z=np.sign(np.sin(a))*np.power(np.abs(np.sin(a)),.281)*(d0*(1.-t)+d1*t)+z0*(1.-t)+z1*t
            b.grid(np.stack((x,h0*(1-t)+h1*t,z),-1),col,mat,smoothx=True)
        skin(.197,.341,.677,.788,1.594,1.724,0,0,c,METAL)
        skin(.341,.806,.788,.779,1.724,1.693,0,0,c,METAL)
        skin(.806,.895,.779,.746,1.693,d,0,d-1.652,c,METAL)
        skin(.895,h-.069,.743,.66,d,d-.329,d-1.652,d-1.802,"444951",WINDOW)
        b.box([0,h-.056,d-1.804],[1.314,.124,2*d-.608],c,METAL,bevel=.056)
        b.box([0,.252,0],[1.278,.138,2.995],"373637",METAL)
        for s in TWO:
            b.beam([s*.707,.841,0],[s*.653,h-.032,0],.114,.113,c,METAL)
            b.beam([s*.721,.837,-1.509],[s*.648,h-.032,-1.427],.092,.108,c,METAL)
            b.beam([s*.707,.834,2*d-1.741],[s*.627,h-.01,2*d-2.214],.082,.113,c,METAL)
            b.box([s*.782,.921,.769],[.233,.105,.157],c,METAL,bevel=.026)
            b.box([s*.782,.697,.242],[.051,.056,.186],"c8c7be",METAL,bevel=.01)
            b.box([s*.782,.697,-.831],[.051,.056,.186],"c8c7be",METAL,bevel=.01)
            b.box([s*.506,.677,1.647],[.289,.144,.101],"f4ecd3",GLAZE,bevel=.021)
            b.box([s*.557,.675,-1.634],[.225,.401,.107],"9d3029",GLAZE,bevel=.031)
            b.box([0,.426,s*1.73],[.371,.181,.042],"d8b964" if van else "e7e3d5",METAL,bevel=.01)
            b.label([0,.438,s*1.756],.261,.109,"石 川","435d4b",pi if s<0 else 0)
            for zz in [-1.081,1.099]:
                q=V(s*.738,.286,zz)
                b.rod(q-X*.095,q+X*.095,.292,"383738",PLAIN,m=19,cap=True)
                b.rod(q+X*s*.092,q+X*s*.113,.178,"b8b8b2",METAL,m=16,cap=True)
                b.ring(q+X*s*.119,.137,.016,"7b7974",METAL,14,5,rz(pi/2))
                for i in range(6):
                    b.rod(q+X*s*.132,q+X*s*.132+V(0,.138*cos(i*pi/3),.138*sin(i*pi/3)),.019,"d6d2cb",METAL,m=5)
        for y in [.536,.59,.644]:b.box([0,y,1.73],[.56,.023,.069],"3c3938",METAL)


def station_lot(b):
    x,z=np.meshgrid(np.linspace(23.943,132.,56),np.linspace(28.,103.,41))
    b.grid(np.stack((x,x*0+TOWN-.023,z),2),"9f9c96",PAVING,n=Y)
    # The pedestrian lane joins the old flight without a curb across its head.
    trail=[[23.9,92.],[40.,92.],[48.,92.],station_pt(-19.811,15.7),station_pt(-16.592,18.246)]
    apron=path(trail,2.523)
    b.polygon(apron,TOWN-.009,"bea990",PAVING)
    b.polygon(apron.buffer(.166).difference(apron),TOWN-.01,"d7cebc",STONE)
    for x,z,yaw in [(31.,94.42,0),(41.726,89.755,pi),(53.21,91.516,.23)]:
        with b.at([x,TOWN,z],yaw):
            b.box([0,.165,0],[3.23,.33,.861],"b6a795",GRANITE,bevel=.036)
            b.box([0,.334,0],[3.019,.018,.702],"73604b",MOSS)
            for xx in np.linspace(-1.24,1.29,5):
                hedge(b,[xx,.549,0],[.44,.352,.331],choose(VINE),.877,BUSH)
                for j in range(8):
                    f=V(xx+U(-.261,.261),U(.597,.846),U(-.272,.274))
                    b.ellipsoid(f,[.055,.036,.039],choose(("e2a970","f8dfc5","dd9275","edd498")),PASTE,6,4)
            b.barrier(0,0,3.54,1.344)
    # Two banks of white parking stripes and a modest assortment of parked cars.
    with b.at(RD,YAW):
        for z in [23.94,30.38]:
            for j in range(-6,8):
                x=j*2.53
                b.box([x,-.015,z],[.104,.008,5.129],"e3dccf",PLAIN)
                b.box([x+.171,-.014,z+2.537],[.415,.007,.109],"e4ded3",PLAIN)
                if j<7:
                    zz=z+(1.752 if z<26 else -1.92)
                    for off in [.602,1.885]:
                        b.box([x+off,.056,zz],[.521,.128,.168],"b9b6ab",STONE,bevel=.014)
                        b.barrier(x+off,zz,.757,.367)
        for j in range(-5,5):
            z=j*2.59
            b.box([-15.886,-.014,z],[5.016,.008,.104],"dfdbcb",PLAIN)
        for i,(x,z,yaw,c) in enumerate([(-11.385,30.5,pi,"e3dfd2"),(-3.795,23.92,.019,"ced8d3"),
               (6.331,23.97,pi,"597581"),(13.913,23.92,-.047,"d8c6a7"),(3.795,30.4,-.022,"944443"),
               (-15.963,-7.76,-pi*.5,"afbebb"),(-15.87,-1.226,pi*.5,"dddcd4"),(-15.807,6.437,-pi*.5,"687986")]):
            kei_car(b,x,z,yaw,c,i%3!=1)
        for z in np.arange(13.426,18.52,.614):
            b.box([0,-.013,z],[2.911,.008,.248],"f3ead9",PLAIN)
        for x in [-5.634,-2.094,2.094,5.634]:
            b.box([x,-.014,16.034],[.124,.009,4.957],"f0e8d8",PLAIN)
        for x in [-3.843,3.843]:
            b.label([x,-.006,16.067],2.316,.821,"優 先","f4eedf",rx(-pi*.5))
        for x in [-20.84,19.973]:
            for z in [-4.997,18.041]:
                b.rod([x,0,z],[x,6.446,z],.085,"737570",METAL,m=11,s=.052)
                b.box([x,6.369,z],[1.627,.103,.101],"757675",METAL)
                for dx in [-.794,.794]:
                    b.box([x+dx,6.183,z],[.412,.137,.647],"aaa598",METAL,bevel=.037)
                    b.box([x+dx,6.108,z],[.376,.028,.571],"fff1c4",GLOW)
                b.barrier(x,z,.483,.483)
    for z in [45.746,95.547]:
        with b.at([89.662,TOWN,z],pi*.5):
            b.rod(O,Y*5.66,.127,"a8a696",METAL,m=11)
            b.box([0,4.709,0],[3.501,1.528,.194],"ebebdb",METAL,bevel=.048)
            b.box([0,4.713,.116],[3.369,1.422,.044],"316b8a",PLAIN)
            b.label([0,4.916,.142],3.123,.421,"道の駅　とぎ海街道","faf5e6",ts="sans")
            b.label([0,4.391,.142],2.011,.323,"←　Ｐ　食事",WHITE,ts="sans")
            b.barrier(0,0,.575,.575)
    bed(b,102.,-15.,8.829,362.,"747477",PAVING,TOWN-.024)
    for z in np.arange(-157.,155.,8.139):
        b.box([102,TOWN-.017,z],[.174,.009,4.197],"e4ca96",PLAIN)
        for x in [98.164,105.836]:b.box([x,TOWN-.017,z],[.123,.011,8.127],"eddbc4",PLAIN)


def dane_chair(b,x,z,a,c):
    """Lightweight moulded seat, rounded back and tubular armrests."""
    with b.at([x,0,z],a):
        b.barrier(0,-.042,.644,.733)
        b.box([0,.443,0],[.459,.056,.442],c,PLAIN,bevel=.026)
        u,v=np.meshgrid(np.linspace(-1,1,14),np.linspace(0,1,10))
        y=.449+.393*v-.028*(abs(u)**10)*(v**8)
        for f in [-.011,.011]:
            b.grid(np.stack((u*(.211+.022*v),y,-.189-.105*v+.057*u*u+f),2),c,PLAIN)
        for s in TWO:
            b.tube([[s*.217,.049,.198],[s*.215,.389,.158],[s*.213,.608,.172],
                    [s*.21,.644,.124],[s*.21,.632,-.184],[s*.21,.496,-.205],
                    [s*.213,.32,-.172],[s*.219,.031,-.222]],.014,c,METAL,m=8,fac=2,cap=True)
            b.box([s*.206,.635,-.039],[.047,.047,.321],c,PLAIN,bevel=.015)
        b.tube(np.stack((u[-1]*.233,y[-1],-.294+.057*u[-1]**2),1),.012,c,PLAIN,m=7,cap=True)
        for s in [0,-1]:
            b.tube(np.stack((u[:,s]*(.211+.022*v[:,s]),y[:,s],-.132-.105*v[:,s]),1),.012,c,PLAIN,m=7,cap=True)


def salt_cream(b,p,garnish=True):
    """Fluted, tightly curled potato soft-serve in the short wafer cup."""
    with b.at(p):
        cup=[(.0,0),(.0,.025),(.004,.028),(.076,.042),(.084,.046),(.09,.051),(.092,.053),
             (.095,.053),(.098,.05),(.096,.046),(.089,.044)]
        b.lathe(O,cup,"d79643",PASTE,m=38)
        for j in range(30):
            a=tau*j/30.
            with b.at(O,a):
                b.box([0,.079,.043],[.004,.008,.0014],"e7ad5c",PASTE)
        a,t=np.meshgrid(np.linspace(-pi,pi,54),np.linspace(.0,1.,14))
        y=t*(.067-.0034*np.sin(3*a))
        r=.0285+y*.191
        b.grid(np.stack((r*np.sin(a),y+.001,r*np.cos(a)),2),"fff5de",PAPER)
        b.ellipsoid([0,.038,.036],[.019,.018,.0021],"d9ad6f",PLAIN,16,8,rx(-.179))
        b.label([0,.037,.0394],.029,.012,"男爵","684533",rx(-.18))
        b.label([0,.016,.034],.036,.008,"富 来","604933",rx(-.18))
        # A continuous spiral swept with a six-lobed nozzle profile. The end
        # folds towards the centre instead of turning into a sharp cone.
        t=np.linspace(0,1,206)
        a=t*tau*3.349
        radial=.029*(1.-t**1.94)
        yy=.092+t*.091+.020*t**7
        center=np.stack((radial*np.cos(a)+.011*t**9-.004*t,yy,radial*np.sin(a)-.008*t**12),1)
        tangent=norm(np.gradient(center,axis=0))
        outer=norm(np.cross(tangent,Y))
        binorm=norm(np.cross(outer,tangent))
        angle=np.linspace(0,tau,29)[None,:,None]
        radius=(.0227-.0026*t-.0021*t**2-.0171*t**12)[:,None,None]
        flutes=1.+.107*np.cos(angle*6.+t[:,None,None]*.961)
        q=center[:,None]+(outer[:,None]*np.cos(angle)+binorm[:,None]*np.sin(angle))*flutes*radius
        b.grid(q,"fff6e7",PASTE,shade=np.broadcast_to(.983+.047*np.cos(angle[...,0]*6.),q.shape[:2]),smoothx=True)
        b.ellipsoid([0,.116,0],[.036,.043,.036],"fff5e4",PASTE,17,13)
        if garnish:
            # A thin, partly embedded potato crisp with a curled edge.
            with b.at([-.045,.117,-.009],rz(.751)@rx(-.266)):
                a,t=np.meshgrid(np.linspace(0,tau,25),np.linspace(.008,1.,10))
                x=.024*t*np.cos(a)
                y=.035*t*np.sin(a)*(1.-.11*np.cos(a))
                z=.0062*t**2*np.sin(a+.4)+.0023*np.sin(x*368.)*np.cos(y*54.)
                b.grid(np.stack((x,y,z),2),"f9e3a4",FOOD,shade=.99+.051*np.sin(727*x))
            for j in range(22):
                i=R.randrange(4,175);k=R.randrange(0,27)
                pt=q[i,k]
                b.box(pt,[.0014,.0016,.0014],"fffcf1",PORCELAIN,rot(i)@rz(k))


def shrimp_bun(b,p):
    """Baked roll, cream cheese, crinkled lettuce and sweet-shrimp kakiage."""
    with b.at(p):
        plate(b,O,.126,.018,"ffefd3",PORCELAIN,m=44)
        b.ring([0,.0167,0],.116,.0012,"747a72",GLAZE,m=57,minor=5)
        b.lathe([0,.005,0],[(.001,.001),(.001,.044),(.005,.052),(.014,.057),(.023,.057),
                            (.027,.053),(.028,.002)],"e5a457",PASTE,m=46)
        b.ellipsoid([0,.036,0],[.055,.009,.055],"f7dba6",PASTE,26,9,irreg=.106)
        for i in range(11):
            with b.at([0,.039,0],i*tau/11.):
                t,w=np.meshgrid(np.linspace(0.,1.,11),np.linspace(-1.,1.,17))
                phase=U(-pi,pi)
                x=w*np.sin((.012+.882*t)*pi)**.51*U(.028,.043)
                z=t*U(.068,.083)+t**2*.0057*np.sin(w*7.+phase)
                y=.0071*t+.0065*t*t*np.sin(10*w+phase)+.007*np.sin(5.72*t+phase)*t+.0033*t*t*np.sin(14*w+6*t)
                b.grid(np.stack((x,y,z),2),col("61802f","c8d94a",t[...,None]),PASTE)
                b.tube(np.stack((x[8],y[8],z[8]),1),.0008,"bacc5b",FOOD,m=4)
        b.ellipsoid([0,.066,0],[.055,.019,.055],"a65324",PASTE,26,15,irreg=.197)
        for j in range(14):
            a=j*tau/14
            with b.at([.042*sin(a),.067+U(-.007,.005),.042*cos(a)],rot(a)@rz(U(-.422,.658))):
                t=np.linspace(-1.841,1.675,11)
                curve=np.stack((.014*np.sin(t),.005*np.sin(2*t),.015*np.cos(t)),1)
                b.tube(curve,np.linspace(.0084,.0034,len(t)),choose(("dd8e43","d07a2e","b96634","e59446")),FOOD,m=7,cap=True)
                for i in range(4,10,2):
                    b.rod(curve[i],curve[i+1]*.39+curve[i]*.61,.0072-i*.00031,"ffb46c",PASTE,m=7)
        for i in range(108):
            a=U(-pi,pi);r=U(.036,.059)
            q=V(sin(a)*r,U(.056,.084),cos(a)*r)
            b.ellipsoid(q,[U(.0024,.0064),U(.002,.0055),U(.003,.009)],
                        choose(("f5ad46","a85120","eea55d","9a4923","d88338","7b361e")),FOOD,6,4,rot(a),irreg=.217)
        for j in range(15):
            a=U(-pi,pi)
            with b.at(O,a):
                b.tube([[0,.084,.047],[0,.076,.052],[.002,.071,.053],[.004,.065,.057]],
                    [.0039,.0031,.0034,.0016],"782e15",TEA,m=6)
        t,a=np.meshgrid(np.linspace(.0,pi*.5,17),np.linspace(.0,tau,53))
        rad=.059*np.cos(t)*(1.+.012*np.sin(9*a+1.62*t)+.009*np.sin(15*a-3.11*t))
        y=.084+.0367*np.sin(t)+.0014*np.sin(3*a)*np.cos(t)
        b.grid(np.stack((rad*np.sin(a),y,rad*np.cos(a)),2),
               col("f2bd71","ce792a",np.sin(t)[...,None]),PASTE,
               n=norm(np.stack((np.cos(t)*np.sin(a),1.61*np.sin(t),np.cos(t)*np.cos(a)),2)),shade=.992+.023*np.sin(a*7.+t*9.))
        b.rod([0,.081,0],[0,.085,0],.057,"d68e47",PASTE,m=44,cap=True)


def placard(b,p,title,kind):
    with b.at(p,rx(-.125)):
        b.box(O,[.566,.625,.031],"ac7744",WOOD)
        b.box([0,.001,.018],[.534,.59,.014],"fff7d7",PAPER)
        b.box([0,-.199,.03],[.518,.131,.011],"f3ca68",PAPER)
        b.label([0,-.191,.039],.497,.089,title,"402e29",ts="sans")
        if kind==0:
            for y,c,w,h in [(-.022,"efb057",.142,.042),(.018,"98b24a",.179,.019),(.065,"9c4d2a",.156,.036),(.126,"d78b38",.15,.05)]:
                b.ellipsoid([0,y,.038],[w,h,.008],c,FOOD,m=15,n=6,irreg=.088)
        elif kind==1:
            b.rod([0,-.092,.065],[0,.037,.065],.038,"d18c39",FOOD,s=.07,m=12)
            for j in range(5):b.ellipsoid([.008*sin(j),.048+j*.029,.058],[.08-.01*j,.026,.018],"fff7e5",PASTE,11,5)
        else:
            b.ellipsoid([0,.061,.034],[.189,.113,.019],"b55b44" if kind%2 else "60636b",GLAZE,16,8)
            b.ellipsoid([0,.074,.041],[.162,.088,.02],"ffedbc",PASTE,13,5)
            for j in range(13):
                a=j*2.4;r=U(.03,.117)
                b.ellipsoid([cos(a)*r,.079+.461*sin(a)*r,.061],[.041,.022,.014],
                        choose(("935b35","cc8d50","598143","eeb153","b64d34")),FOOD,7,4)


def kitchen_pass(b):
    # Timber service pass, back shelves and the characteristic row of framed dishes.
    b.barrier(-8.177,-3.757,7.597,5.695)
    rectall(b,-8.176,-1.576,7.213,.883,0,.976,"bd8952",WOOD,.013,.244)
    for y in np.linspace(.137,.889,7):
        b.box([-8.176,y,-1.121],[7.203,.082,.024],"d2975a",WOOD)
    over(b,[-8.179,1.013,-1.556],7.446,1.073,"d8a469",WOOD,.072,.014)
    for z in np.arange(-2.,-1.069,.107):
        b.box([-8.184,1.013,z],[7.367,.002,.102],C("dda86d")*U(.921,1.07),WOOD)
    b.box([-8.177,2.992,-1.464],[7.427,1.253,.169],"d5b081",WOOD)
    b.box([-8.177,2.353,-1.422],[7.461,.147,.227],POST,WOOD)
    b.box([-8.17,3.651,-1.426],[7.373,.153,.248],POST,WOOD)
    for i,label in enumerate(("甘えびバーガー","男爵ソフト","能登豚丼","海鮮丼","えびカレー","うどん","甘えびかき揚げ")):
        x=-11.151+i*.977
        placard(b,[x,2.926,-1.354],label,i)
        if i%2==1:litbar(b,x,3.494,-1.237,.438,.143,MILK,h=.061)
    for x in [-11.748,-8.177,-6.477,-4.613]:
        b.box([x,1.855,-1.768],[.164,3.707,.183],"a56c3d",WOOD)
    for x,w in [(-11.499,.513),(-6.127,.673),(-4.914,.542)]:
        b.box([x,1.648,-1.726],[w,1.436,.178],"ba834f",WOOD)
        for y in np.arange(1.116,2.303,.129):
            b.box([x,y,-1.621],[w-.012,.117,.021],C("c6894d")*U(.904,1.11),WOOD)
    b.box([-8.152,3.369,-3.928],[7.527,.184,5.031],"f3e0c8",PLAIN)
    b.barrier(DINER,-3.92,.523,5.211)
    b.box([DINER,1.812,-3.92],[.157,3.612,4.975],"d8b58d",WOOD)
    for x in [-10.397,-8.134,-5.979]:
        litbar(b,x,3.163,-4.318,.164,1.831)
    for x in np.linspace(-11.087,-5.182,6):
        b.box([x,.417,-5.787],[1.158,.84,.838],"a9a9a6",METAL)
        b.box([x,.851,-5.787],[1.169,.041,.863],"e0dace",METAL)
        for s in TWO:
            b.box([x+s*.283,.426,-5.354],[.544,.733,.045],"ccccc3",METAL)
            b.box([x+s*.143,.679,-5.317],[.162,.026,.047],"888581",METAL)
    b.box([-9.841,1.558,-6.243],[3.473,1.119,.035],"a5c8c3",WINDOW)
    for xx in np.arange(-11.58,-8.,.557):
        b.box([xx,1.542,-6.205],[.049,1.14,.071],"615b5a",METAL)
    for yy in [1.129,1.571,1.953]:
        b.box([-6.49,yy,-6.113],[3.463,.047,.454],"897560",METAL)
        for j in range(8):
            x=-7.943+.418*j
            for t in range(3):
                b.rod([x,yy+.043+.05*t,-5.911],[x,yy+.094+.05*t,-5.911],.093,
                      "e8dfd0" if j%2 else "71473b",GLAZE,m=10,s=.122,cap=True)
    # Twin-lever dispenser.
    b.box([-10.492,1.503,-2.943],[.791,1.133,.76],"ccc6ad",METAL,bevel=.041)
    b.box([-10.492,1.433,-2.547],[.651,.681,.086],"4b4946",METAL,bevel=.016)
    for x in [-10.662,-10.488,-10.314]:
        b.rod([x,1.51,-2.479],[x,1.73,-2.366],.033,"333134",METAL,m=9,cap=True)
        b.rod([x,1.5,-2.478],[x,1.394,-2.478],.028,"ede0c9",METAL,m=9,s=.011,cap=True)
    # Cream banner and shaved-ice pennant.
    for x,y,w,h,c in [(-9.783,2.019,1.769,.502,"fff2d8"),(-8.545,1.938,.497,.639,"fff4de")]:
        b.box([x,y,-1.648],[w,h,.019],c,CLOTH)
        b.rod([x-w*.54,y+h*.491,-1.662],[x+w*.54,y+h*.491,-1.662],.011,"745347",WOOD,m=7)
    b.label([-9.791,2.097,-1.627],1.506,.132,"能登のじゃがいも",WALNUT)
    b.label([-9.791,1.935,-1.627],1.542,.191,"男爵ソフトクリーム","51322b",ts="brush")
    b.label([-8.546,1.969,-1.617],.413,.425,"氷","be4033",ts="brush")
    for i in range(2):
        x=np.linspace(-.248,.248,34)
        b.tube(np.stack((x-8.545,1.654+.044*i+.021*np.sin(x*37),0*x-1.616),1),.011,"315f87",CLOTH,m=5)
    # Display shelf with the food at the same counter, no image quads.
    x=-8.748
    b.box([x,1.061,-1.338],[.737,.092,.447],"8a6041",WOOD,bevel=.01)
    b.box([x,1.124,-1.338],[.779,.044,.466],"dcad6c",WOOD,bevel=.008)
    shrimp_bun(b,[x-.135,1.147,-1.297])
    salt_cream(b,[x+.116,1.146,-1.267])
    menu(b,[x+.279,1.147,-1.369],.163,.199,"男爵いも")
    for cx,word in [(-9.377,"甘えびかきあげ"),(-7.881,"能登の塩"),(-5.679,"お渡し口")]:
        menu(b,[cx,1.019,-1.371],.256,.199,word)
    for x in [-10.858,-10.564]:
        b.rod([x,1.021,-1.32],[x,1.28,-1.32],.076,"ebebd7",PORCELAIN,m=16)
        for y in np.arange(1.125,1.282,.017):
            b.ring([x,y,-1.32],.077,.002,"ccb992",METAL,13,4)
    # POS at the right of the pass and return hatch.
    b.box([-6.294,1.098,-1.44],[.489,.166,.423],"e1dccb",PLAIN,bevel=.027)
    b.box([-6.294,1.306,-1.467],[.418,.266,.058],"46413b",METAL,rx(.304),bevel=.013)
    b.box([-6.294,1.309,-1.432],[.379,.216,.011],"93b3a8",SCREEN,rx(.304))
    b.label([-5.41,2.042,-1.579],.782,.187,"食器返却口","5c3b31")
    for j in range(8):
        tray(b,[-5.054,1.019+j*.024,-1.601],.539,.401,c="513535")
    b.barrier(-8.73,-1.326,.944,.7)


def cafe(b):
    kitchen_pass(b)
    for side,x in [(-1,-10.44),(1,-6.253)]:
        colseat="8bb6ba" if side<0 else "91877b"
        for i,z in enumerate([1.699,4.029,6.378]):
            with b.at([x,0,z]):
                pedestal(b,O,1.512,.809,"d19b5d",h=.745,leg="5f5a55")
                for s in TWO:
                    for t in TWO:dane_chair(b,t*.393,s*.692,pi if s>0 else 0,colseat)
                menu(b,[-.502,.747,-.229],.168,.197,"富来の味")
                jar(b,[.558,.747,-.21],.107,"f0ede0","塩",.033,"bbb8a9")
                b.box([.319,.793,-.243],[.264,.094,.154],"f1ebdb",PAPER,bevel=.008)
                b.box([.326,.855,-.241],[.129,.04,.032],"fff7e5",PAPER,rx(-.162))
                if (side,i) in [(-1,1),(1,0)]:
                    tray(b,[.115,.749,.082],.49,.38)
                    if side<0:
                        shrimp_bun(b,[.046,.761,.063]);salt_cream(b,[.266,.761,.129])
                    else:
                        don(b,[.064,.761,.063],.123,.077,"733631",True)
                        chop(b,[.078,.761,.25])
                if (side,i)==(1,2):
                    glass(b,[.249,.749,-.131],"9b6b42",ice=False)
                    salt_cream(b,[-.017,.748,.053],False)
    # The video-side window counter has a deep ledge and little triangular flags.
    with b.at([-11.683,0,3.313],pi*.5):
        b.box([0,1.041,0],[6.731,.079,.346],"ba864d",WOOD)
        b.box([0,2.304,.01],[5.19,.126,.161],"654732",WOOD)
        b.barrier(0,0,6.767,.537)
        for j in range(20):
            x=(j-9.5)*.237
            b.add([[x-.083,2.232,.082],[x+.083,2.232,.082],[x,2.087,.086]],[[0,1,2]],
                  choose(("d88059","c3bb82","d8cb8e","729597","ebe3db")),CLOTH,Z)
    for x,z,th in [(-6.238,.058,-.174),(-10.693,.11,.126)]:
        with b.at([x,0,z],th):
            b.box([0,1.281,0],[.211,2.563,.207],POST,WOOD)
            b.barrier(0,0,.549,.507)
            handbill(b,[0,1.68,.116],.383,.571,"富来")
            b.box([0,3.241,0],[.199,1.524,.199],POST,WOOD)
    b.box([-8.165,4.031,.053],[7.498,.172,.213],TIMBER,WOOD)


def vidro_cap(b,p,mode,tint):
    """Hand-shaped glass plugs. Miniature owls, hares and fish."""
    with b.at(p,rot(U(-.279,.198))):
        def ball(x,y,z,w,h,d,c,tilt=0,m=9):
            b.ellipsoid([x,y,z],[w,h,d],c,GLAZE,m,6,tilt)
        def eyes(x,y,z,dx=.0019):
            for s in TWO:
                ball(s*x,y,z,dx,dx,.00138,"332732",m=7)
                ball(s*x-.00033,y+.00053,z+.00114,.00062,.00062,.00044,"fffde8",m=5)
        if mode==0:
            ball(0,.016,.001,.015,.019,.013,tint)
            ball(0,.012,.011,.0095,.011,.004,"fff7ec")
            for s in TWO:
                ball(.0063*s,.023,.012,.0068,.007,.0027,"ffe38b")
                ball(.008*s,.03,.007,.009,.003,.005,tint,rz(s*.209))
            eyes(.0061,.0228,.0144,.00331)
            ball(.0,.0173,.0143,.0021,.0038,.0025,"d57a30")
        elif mode==1:
            ball(0,.011,0,.015,.012,.013,"fff8f2")
            ball(-.009,.021,.007,.011,.011,.009,"fff8f2")
            for s in TWO:
                ball(-.009+.004*s,.034,.005,.0038,.013,.0038,"fff8f2",rz(-s*.283))
                ball(-.009+.004*s,.034,.0075,.0019,.011,.002,"f6baaa",rz(-s*.283))
                ball(-.009+.004*s,.021,.015,.0014,.0014,.0014,"402d38",m=6)
            ball(.015,.013,-.003,.008,.007,.006,"fffbef")
            ball(-.009,.018,.017,.0018,.0019,.0014,"e58c89")
        elif mode==2:
            ball(0,.013,0,.019,.013,.014,"fcf0e8")
            ball(0,.019,-.003,.018,.01,.013,tint)
            eyes(.009,.014,.012)
            for s in TWO:ball(.019*s,.012,0,.004,.008,.005,tint,rz(.521*s))
            ball(0,.011,.014,.0022,.0013,.0013,"c9796e")
        else:
            ball(-.004,.014,0,.018,.013,.013,"fbf3e6",rz(.039))
            ball(-.005,.019,-.001,.018,.009,.012,tint,rz(-.044))
            ball(-.02,.012,.001,.008,.004,.006,tint)
            b.tube([[.004,.014,0],[.014,.016,0],[.021,.022,0],[.022,.031,0]],[.01,.008,.004,.003],tint,GLAZE,m=8)
            ball(.021,.032,0,.01,.0023,.005,tint)
            ball(-.008,.014,.012,.0017,.0017,.0017,"403238",m=6)
            ball(.001,.011,.012,.005,.0028,.0028,tint,rz(-.251))


def vidro(b,p,mode):
    with b.at(p):
        b.lathe(O,[(0,.001),(.001,.016),(.002,.018),(.004,.019),(.029,.0195),
            (.036,.018),(.041,.013),(.045,.013),(.046,.016),(.05,.016),(.051,.014),
            (.05,.011),(.044,.011)],"eaf2ed",GLASS,m=15)
        b.rod([0,.042,0],[0,.054,0],.011,"c29564",WOOD,s=.0129,m=10,cap=True)
        for i in range(30):
            t=i*2.3999
            q=V(.0109*cos(t),.006+.000981*i,.0104*sin(t))
            with b.at(q,rot(t+.41)@rx(U(-1.32,1.32))):
                shell(b,O,U(.0068,.0108),choose(PETALS),False,False)
        # Bright narrow double refraction makes the contour legible even when
        # the player looks directly through the very clear glass.
        b.ring([0,.0035,0],.0181,.00088,"f5e6d1",GLAZE,14,4)
        b.rod([.014,.01,.013],[.014,.028,.013],.00071,"fff8eb",PORCELAIN,m=5,cap=True)
        c=choose(["416671","313a56","5b6650","864e31"]) if mode==0 else choose(["5eb195","eab84b","7eb3cd","d2756b","535790","c59dae"])
        vidro_cap(b,[0,.053,0],mode,c)


def gift_stand(b,pos):
    with b.at(pos):
        # Tilted rows of Sakura-shell bottles, corked and kiln-topped one by one.
        for j in range(4):
            h=.114+.069*j
            z=-.091*j
            b.box([0,h*.5,z],[.814,h,.096],"bd8554",WOOD,bevel=.006)
            b.box([0,h,z],[.848,.023,.102],"ddb77b",WOOD,bevel=.005)
            for i in range(10):
                x=(i-4.5)*.076+.009*(j%2)
                b.rod([x,h+.008,z],[x,h+.013,z],.022,"755232",WOOD,m=12,cap=True)
                vidro(b,[x,h+.011,z],(i//2+j)%4)
        b.box([0,.054,.057],[.714,.086,.014],"fff2d6",WASHI)
        b.label([0,.054,.066],.663,.076,"さくら貝のビードロボトル","805341")
        for s in TWO:
            xx=.556*s
            with b.at([xx,.113,-.211],rot(-s*.147)):
                b.box([0,0,0],[.168,.244,.013],"aa6a38",WOOD)
                b.box([0,.0,.01],[.153,.219,.013],"fff1cf",PAPER)
                b.label([0,.0,.019],.045,.193,"さくら貝","a34f43",vertical=True)
                for i in range(5):
                    b.ellipsoid([.044*s,.082-.039*i,.017],[.017,.013,.008],choose(PETALS),PORCELAIN,7,4)
            for dz in [-.084,-.015]:
                for dx in [-.044,.026]:
                    with b.at([xx+dx,0,dz]):
                        b.lathe(O,[(0,.019),(.005,.027),(.054,.028),(.067,.019)],"e7e9df",GLASS,m=12)
                        b.rod([0,.062,0],[0,.071,0],.023,"d6b991",METAL,m=12,cap=True)
                        for i in range(8):
                            b.ellipsoid([.013*sin(i*2.41),.008+i*.0057,.014*cos(i*2.41)],[.012,.008,.005],choose(PETALS),GLAZE,6,4,rz(i*.81))


def wrapped(b,p,c,label,tall=False):
    with b.at(p):
        if tall:
            u,t=np.meshgrid(np.linspace(-1,1,6),[0,.06,.28,.76,.94,1.])
            x=.069*u*(.951+.014*np.sin(7.17*t))
            spread=np.power(np.maximum(0.,1.-u**4),.427)
            z=spread*.043*(.307+.693*np.cos(t*1.595))*(1.-.881*t**19)
            y=.191*t
            for s in TWO:
                b.grid(np.stack((x,y,z*s),2),c,WASHI)
            b.box([0,.183,0],[.134,.012,.005],"eadaaa",PAPER)
            b.box([0,.091,.039],[.056,.102,.009],"fff4db",PAPER,rx(-.185))
            b.label([0,.091,.046],.044,.093,label,WINE,rx(-.185),vertical=True)
        else:
            b.box([0,.034,0],[.219,.064,.164],c,WASHI)
            b.box([0,.034,0],[.073,.067,.168],"f7e9cc",PAPER)
            b.box([-.091,.034,.0],[.011,.067,.168],"bf814d",PAPER)
            b.label([0,.069,.004],.041,.124,label,"754638",rx(-pi*.5),vertical=True)
            b.box([0,.034,.085],[.041,.022,.002],"a54733",PAPER)


def goods(b,p,mode,title):
    with b.at(p):
        c=choose(["b84f3d","c5aa64","b99761","e7beac","60878c","758251","725e7e","965236","8d7055"])
        b.box([0,.012,0],[.636,.024,.404],"bb905f",WOOD)
        if mode==0:
            for j in range(3):
                for i in range(4):
                    wrapped(b,[(i-1.5)*.148,.028,(j-1)*.119],C(c)*U(.906,1.047),title,True)
        if mode==1:
            for i in range(6):
                for z in [-.123,.0,.117]:
                    hue="382e25" if i%3 else "693c23"
                    jar(b,[(i-2.5)*.103,.025,z],.222,hue,title,r=.041,top="b34931" if i%2 else "303333")
        if mode==2:
            for i in TWO:
                for j in TWO:
                    for k in range(R.randrange(2,5)):
                        wrapped(b,[i*.123,.024+.067*k,j*.088],C(c)*U(.951,1.039),title)
        if mode==3:
            # Small woven tray of individually wrapped confections.
            for z in [-.195,.195]:
                for y in [.037,.058,.081]:
                    b.box([0,y,z],[.612,.019,.012],"c39966",WOOD)
            for i in range(6):
                for j in range(4):
                    p=V((i-2.5)*.094,.071,(j-1.5)*.092)
                    b.ellipsoid(p,[.042,.036,.043],"eee6ce",PASTE,8,5,irreg=.11)
                    b.ellipsoid(p+.023*Y,[.027,.016,.029],c,PAPER,7,4)
                    b.box(p+.039*Y,[.037,.003,.011],IVORY,WASHI)
        b.box([.036,.058,.209],[.207,.107,.014],"f7f0df",PAPER,rx(-.17))
        b.label([.036,.064,.22],.18,.055,title,"654032",rx(-.17))


def slat_case(b,x,z,w,d,h):
    rectall(b,x,z,w,d,.018,h-.041,"926b42",WOOD,0,.342)
    over(b,[x,h,z],w+.054,d+.06,"d8b47e",WOOD,.049,.009)
    for s in TWO:
        n=round(h/.146)
        for j in range(n):
            y=(j+.5)*(h-.047)/n
            b.box([x,y,z+(d+.025)*s*.5],[w+.03,(h-.047)/n-.009,.029],C("cd975e")*U(.934,1.062),WOOD)
            b.box([x+(w+.023)*s*.5,y,z],[.026,(h-.047)/n-.009,d+.023],C("c9965d")*U(.936,1.047),WOOD)
        for j in [-1,1]:
            b.box([x+s*w*.41,.054,z+j*d*.409],[.092,.117,.094],"855d3b",WOOD)


def market_island(b,x,z,idx):
    with b.at([x,0,z]):
        names=["能登の塩","いしる","さざえ最中","いがら饅頭","甘えび","醤油","銘菓","おかき"]
        slat_case(b,0,.0,1.651,2.824,.757)
        for i in range(4):
            zz=-1.109+.631*i
            h=.77+.108*i
            b.box([0,(h+.751)*.5,zz],[1.527,h-.747,.621],"d5a871",WOOD)
            for s in TWO:
                mode=(i+(s+1)//2+idx)%4
                label=names[mode+4*((i+idx)%2)]
                if i==3 and idx==0:continue
                goods(b,[s*.384,h+.002,zz],mode,label)
        label=["さくら貝","能登の塩","能登の菓子","しょうゆ","能登の恵み","富来の特産品"][idx]
        if idx==0:
            b.box([0,.963,1.038],[1.512,.403,.714],"ca915d",WOOD)
            b.box([0,1.156,1.038],[1.572,.052,.762],"e4bd88",WOOD,bevel=.009)
            gift_stand(b,[0,1.183,1.231])
            for s in TWO:
                b.box([s*.764,1.219,.951],[.066,.232,.683],"775335",WOOD)
        else:
            goods(b,[-.379,.764,1.166],(idx+1)%4,names[(idx+1)%4])
            goods(b,[.368,.764,1.166],(idx+2)%4,names[(idx+2)%4])
        b.rod([-.681,.769,.457],[-.681,1.672,.457],.013,"61493b",METAL,m=8)
        b.box([-.681,1.559,.456],[.416,.256,.024],"f7eaca",WASHI)
        b.label([-.681,1.579,.473],.381,.102,label,"7b4b37")
        b.label([-.681,1.49,.473],.353,.047,"能登・増穂浦","b2634a")
        for s in TWO:
            with b.at([.864*s,.485,.638],s*pi*.5):
                b.box(O,[.556,.443,.026],"fff0db",WASHI)
                b.label([0,.08,.018],.472,.113,label,"9a4a30",ts="brush")
                b.label([0,-.086,.018],.407,.091,"とぎ海街道","437065")


def market_hall(b):
    # Low slatted fixtures, open lane down the centre, view through to the stairs.
    for i,z in enumerate([4.119,-.469,-5.183]):
        for n,x in enumerate([-2.381,2.366]):
            market_island(b,x,z,i*2+n)
    for z in [-5.037,.469,4.771]:
        if z<-4:continue
        slat_case(b,6.279,z,2.071,2.922,.936)
        for s in TWO:
            for k in [-1,0,1]:goods(b,[6.287+s*.444,.945,z+k*.719],(k+2)%4,["蒲鉾","地酒","醤油"][k+1])
    # Rear loft rail and closed staff stair.
    rectall(b,1.977,-11.105,12.994,1.751,0.,2.711,"936034",WOOD,0,.232)
    b.box([1.973,2.762,-11.012],[13.123,.192,2.047],"a37541",WOOD)
    b.box([1.961,3.754,-10.114],[13.123,.092,.123],TIMBER,WOOD)
    for x in np.arange(-4.33,8.45,.237):
        b.box([x,3.263,-10.114],[.061,.974,.072],POST,WOOD)
    for s in TWO:
        b.beam([6.947+s*.712,.081,-4.651],[6.947+s*.712,2.793,-10.071],.126,.231,TIMBER,WOOD,up=Y)
        b.beam([6.947+s*.712,.979,-4.651],[6.947+s*.712,3.695,-10.071],.063,.079,OAK,WOOD,up=Y)
        for t in np.linspace(0,1,20):
            b.box([6.947+s*.712,.482+2.713*t,-4.651-5.42*t],[.042,.957,.041],POST,WOOD)
    for i in range(17):
        b.box([6.95,.038+(i+1)*.165,-4.827-i*.318],[1.482,.084,.341],"af7547",WOOD)
    b.barrier(6.95,-7.253,1.864,5.968)
    # Built-in craft shelves, folded wrapping and tea ware at the back.
    b.barrier(.394,-9.903,9.881,1.119)
    for x in [-1.715,2.977]:
        b.box([x,.023,-9.728],[4.07,.061,.412],"9e7347",WOOD)
        giftwall(b,[x,.028,-9.568],0,4.041,rows=5,goods="craft" if x<0 else "wafer",cabinet="b77d45")
    b.box([.588,2.151,-9.793],[8.885,.646,.116],"4e615c",WOOD)
    b.label([.592,2.161,-9.726],7.213,.441,"能登・富来の特産品","f4e4ca",ts="brush")
    # Local information post and register near the entrance.
    with b.at([5.744,0,7.613],-.109):
        slat_case(b,.194,0,3.16,.813,.992)
        menu(b,[-.832,.996,.055],.341,.226,"お会計")
        b.box([.21,1.061,0],[.425,.133,.481],"e6dbcb",PLAIN,bevel=.019)
        b.box([.21,1.276,.0],[.383,.244,.043],"564f46",METAL,rx(.16),bevel=.013)
        b.box([.216,1.294,.031],[.341,.201,.009],"75a39d",SCREEN,rx(.16))
        for i in range(3):
            b.box([1.049,1.011+i*.033,.032],[.376,.031,.266],["bd7052","6d9778","e6b65a"][i],WASHI)
    for z in [-3.462,1.191,6.083]:
        with b.at([8.451,0,z],-pi*.5):
            handbill(b,[0,1.624,0],.576,.856,["能登の海","旬の味","ようこそ"][[-3.462,1.191,6.083].index(z)])
            b.barrier(0,0,.799,.3)
    for x,z,txt in [(-4.435,-1.531,"お食事"),(4.394,3.891,"名産品"),(4.394,-6.349,"輪島塗")]:
        b.box([x,1.94,z+.152],[.296,.866,.032],"dfb576",WOOD)
        b.label([x,1.95,z+.173],.221,.72,txt,"4a3026",vertical=True)
    # Entrance to the small shell collection beside the cropped gable.
    with b.at([DINER,0,-9.282],pi*.5):
        b.box([0,2.391,0],[2.327,.381,.178],"ae703b",WOOD)
        b.label([0,2.4,.105],2.057,.227,"さくら貝資料館","faf4de")
        b.box([0,2.84,0],[2.327,.536,.164],"e2ccb0",PLAIN)
        for x in [-1.081,1.081]:
            b.box([x,1.246,0],[.13,2.503,.188],TIMBER,WOOD)
            b.barrier(x,0,.367,.398)


def shell_case(b,pos,angle,w,d,central=False):
    with b.at(pos,angle):
        body="f7f0e3" if central else "b17b45"
        h=.892 if central else .743
        rectall(b,0,0,w,d,.01,h,body,PLAIN if central else WOOD,.014,.28)
        b.box([0,h+.009,0],[w-.037,.023,d-.035],"955c35",WOOD)
        b.box([0,h+.028,0],[w-.069,.023,d-.076],"debd8f",WASHI)
        for s in TWO:
            for t in TWO:
                xx=s*(w*.5-.014);zz=t*(d*.5-.018)
                b.box([xx,h+.156,zz],[.022,.326,.022],"92704d",BRASS)
            b.box([0,h+.318,s*(d*.5-.019)],[w,.022,.021],"8c6a49",BRASS)
        for z in [-d/2,d/2]:facing(b,[0,h+.157,z],w,.319,"e9eee8",GLASS)
        for s in TWO:
            with b.at([s*w*.5,h+.157,0],pi*.5):
                facing(b,O,d,.319,"f4e9dd",GLASS)
        with b.at([0,h+.326,0],rx(-pi*.5)):
            facing(b,O,w,d,"e4e4d2",GLASS)
        b.box([0,h+.273,-d*.5+.026],[w-.053,.014,.013],"fff0bd",MILK)
        if not central:b.barrier(0,0,w+1.306,d+.403)
        if central:
            # Three hundred small specimens, in individual trays
            # with raised brass dividers. Warm flesh and nacre vary by specimen.
            for i in range(21):
                b.box([.117*(i-10),h+.059,0],[.007,.031,1.096],"a46a36",WOOD)
            for j in range(16):
                b.box([0,h+.055,.073*(j-7.5)],[2.341,.024,.006],"a46a36",WOOD)
            for i in range(20):
                for j in range(15):
                    xx=(i-9.5)*.117;zz=(j-7)*.073
                    cc=choose(PETALS+("dea995","958b68","ede5d7","ccb890","a86444"))
                    if (i+2*j)%5:
                        shell(b,[xx,h+.053,zz],U(.0192,.034),cc,i%3==1,(i+j)%9==0)
                    else:
                        snail(b,[xx,h+.063,zz],U(.013,.024),cc)
        else:
            n=round(w/.286)
            for i in range(n):
                x=(i+.5-n*.5)*(w-.161)/n
                b.box([x,h+.049,0],[.228,.023,.317],"fff2dc",PAPER)
                if i%3==0:
                    snail(b,[x,h+.127,-.023],U(.046,.079),choose(("e5b387","fbefe0","e2c298","9d6e44")))
                else:
                    shell(b,[x,h+.083,-.024],U(.069,.111),choose(PETALS),i%5==0,True)
                b.box([x,h+.065,.124],[.107,.01,.035],"cfb181",PAPER)
                b.box([x,h+.071,.124],[.083,.002,.011],"84604b",PAPER)
                if not central:
                    b.box([x,h*.56,d*.498],[.273,.552,.024],C(body)*U(.94,1.07),WOOD)
                    b.rod([x,h*.81,d*.52],[x,h*.81,d*.551],.016,"826557",BRASS,m=7,cap=True)


def snail(b,p,r,c):
    t=np.linspace(0.,1.,23)
    radius=.76*np.exp(-2.58*t);a=t*2.18*tau+.44
    pts=r*np.stack((radius*np.cos(a),.942*t-.161,radius*np.sin(a)),1)
    with b.at(p,rot(U(-pi,pi))@rx(.34)):
        b.tube(pts,r*radius*.697,c,PORCELAIN,m=6,cap=True)


def collection(b):
    # Fixture layout derived from the station's さくら貝資料館 gallery photos.
    for x,z,w,ang in [(-8.159,-14.078,7.172,0),(-11.69,-10.26,7.328,pi*.5),
                      (-8.19,-6.556,7.107,pi)]:
        with b.at([x,0,z],ang):
            b.box([0,2.072,0],[w,2.236,.078],"f0e6d8",PLAIN)
            b.box([0,2.973,.071],[w,.051,.11],"dfcdb0",METAL)
            if x<-9 or z<-13:
                for xx in np.arange(-w*.5+.068,w*.5,.103):
                    b.box([xx,2.081,.07],[.111,1.759,.023],"f6efdf",CLOTH,.209)
            shell_case(b,[0,0,.434],0,w-.894,.65)
    shell_case(b,[-8.201,0,-10.354],0,2.548,1.279,True)
    # The thirty-six hanging waka panels are numbered, without invented verse.
    with b.at([-8.11,0,-6.752],pi):
        b.label([0,2.831,.068],2.58,.203,"増穂浦の三十六歌仙貝","714129")
        for i in range(18):
            for j in range(2):
                n=i+j*18+1
                x=(i-8.5)*.238; y=2.346-j*.571
                b.rod([x,y+.242,0],[x,y+.326,0],.004,"7c684d",METAL,m=5)
                b.box([x,y,0],[.207,.461,.037],C("a85332")*U(.837,1.12),WOOD)
                b.box([x,y,.021],[.146,.39,.014],"f4dfac",WASHI)
                b.label([x,y+.123,.031],.104,.069,str(n).rjust(2,'0'),"72372c",ts="serif")
                with b.at([x,y-.052,.044],rx(pi*.5)):
                    shell(b,O,.053,choose(PETALS),False,False)
                b.box([x,y-.141,.033],[.087,.013,.006],"b17e57",BRASS)
    for z in [-13.03,-10.477,-7.827]:
        b.box([-8.153,3.113,z],[7.107,.037,.065],"a18b71",METAL)
        for x in [-10.542,-8.39,-5.832]:
            b.rod([x,3.101,z],[x,2.916,z+.035],.047,"eaded4",METAL,m=9)
            b.rod([x,2.923,z+.038],[x,2.896,z+.041],.044,"ffe4b4",MILK,m=9,cap=True)


def tide_line(b):
    """Pink tellins gather alongside the lighter broken shells in a thin line."""
    for j in range(182):
        z=U(-33.52,-30.986)
        xx=-71.206+.474*sin(z*1.476)+.064*sin(z*8.33)+U(-.384,.346)
        h=MSL+(xx-coastline(z))*(SHORE_STEP-MSL-.014)/(-59.4-coastline(z))
        if j%5:
            shell(b,[xx,h+.004,z],U(.012,.046),choose(PETALS+("ffefdb","f9efdc","f7eadc","cbb7a0")),j%3==0,j<63)
        else:snail(b,[xx,h+.011,z],U(.006,.019),choose(("d2afa0","f5e3c2","f7d2aa","dcbaa3")))
    for i in range(32):
        a=U(0,tau);length=U(.087,.355)
        t=np.linspace(0,1,8);z0=U(-34.96,-31.119)
        x=-71.188+.52*sin(z0*1.48)+U(-.596,.564)+length*t*cos(a)
        z=z0+length*t*sin(a)+.022*np.sin(t*8.817)
        h=MSL+(x-coastline(z))*(SHORE_STEP-MSL-.014)/(-59.4-coastline(z))
        y=h+.004+.0049*np.sin(t*19.)
        b.tube(np.stack((x,y,z),1),U(.002,.006),choose(("95816b","b2966c","ae9b82","a99e6e")),BARK,m=5,cap=True)


def detail_market(b):
    # A fluted paper lantern like the one above the timber sales stand.
    with b.at([-3.898,1.919,3.911],-.229):
        b.rod([0,.75,0],[0,2.416,0],.009,"4a3f36",METAL,m=6)
        r=.267
        b.lathe(O,[(0,.17),(.034,.214),(.095,.259),(.139,r),(.623,r),(.689,.255),(.732,.195),(.736,.106)],
                "f5cb81",SHOJI,m=20)
        for y in [.011,.728]:
            b.rod([0,y-.024,0],[0,y+.024,0],.218,"43372e",WOOD,m=17,cap=True)
        for y in np.arange(.078,.691,.049):
            b.ring([0,y,0],r if .133<y<.623 else .253,.0039,"a27642",WOOD,21,4)
        for i in range(6):
            with b.at(O,i*pi/3):b.box([0,.375,r],[.009,.575,.014],"ae8145",WOOD)
        b.label([0,.368,.279],.169,.491,"富来","a4542d",vertical=True)
    # Original geometric decoration on the return wall: a little depiction
    # of the bay in layered timber and ceramic, above printed local information.
    with b.at([-4.315,1.833,-3.933],pi*.5):
        b.box(O,[3.811,1.063,.053],"714730",WOOD)
        b.box([0,0,.032],[3.713,.963,.021],"e3d6b8",WASHI)
        b.label([0,.302,.048],3.152,.277,"増穂浦のさくら貝","895436",ts="brush")
        u,v=np.meshgrid(np.linspace(-1,1,52),[0,1])
        for i,c in enumerate(["8aaf89","75a9af","66a0b9","f2cc8d"]):
            y=-.476+v*(.515-i*.11+.053*np.sin(u*4.1+i*1.1)+.025*np.cos(11.*u))
            b.grid(np.stack((u*1.849,y,.057+.003*i+0*u),2),c,PAPER,n=Z)
        for j in range(6):
            with b.at([-1.602+j*.617,-.254+.042*cos(j*3.17),.076],rx(pi*.5)):
                shell(b,O,.098,choose(PETALS),False,True)
        b.barrier(0.,0.,3.994,.432)
    for x,z,a in [(-4.271,3.923,pi*.5),(4.571,-1.494,pi*.5),(-4.295,-6.349,pi*.5)]:
        handbill(b,[x,1.475,z],.372,.547,"いしかわ","b57349",a)
        b.barrier(x,z,.431,.672)
    # A second low run of produce baskets by the long window.
    with b.at([8.003,0,-2.881],-pi*.5):
        slat_case(b,0,0,2.806,.721,.824)
        for j in range(4):
            goods(b,[(j-1.5)*.677,.825,.031],(j+1)%4,["いしる","銘菓","おかき","天然塩"][j])
    for x in [-.831,.851]:
        with b.at([x,0,8.115],pi if x<0 else 0):
            # Dark entry mat with a woven edge, continuous through the door.
            b.box([0,.004,0],[1.659,.007,1.149],"817358",CLOTH)
            for j in range(6):
                b.box([0,.008,(j-2.5)*.195],[1.649,.002,.007],"625743",CLOTH)


def surround(b):
    # Planted edging flanking the path to the station. This also makes a
    # readable transition to the neighbouring road and block model.
    for x0,z0,x1,z1,w,h in [(29.4,97.2,45.6,96.85,.729,.594),(49.6,99.58,80.1,105.93,.837,.731),
                            (30.1,37.52,69.37,37.52,.834,.702),(93.14,43.9,93.14,95.47,.891,.642)]:
        length=math.hypot(x1-x0,z1-z0)
        for u in np.linspace(0,1,round(length/1.128)):
            x=x0+(x1-x0)*u;z=z0+(z1-z0)*u
            c=choose(VINE)
            hedge(b,[x,TOWN+.142,z],[w,U(h*.91,h*1.146),w],c,.604,HEDGE)
        for t in np.arange(.103,.977,.274):
            x=x0+(x1-x0)*t;z=z0+(z1-z0)*t
            bush_tree(b,[x,TOWN-.107,z],U(3.316,4.726),quality=.472,bend=.381)
    b.box([37.,TOWN+.083,95.981],[15.974,.234,.263],"b9aa98",GRANITE,bevel=.019)
    b.barrier(37.,95.981,16.312,.911)
    # Additional low town eaves and a covered utility facade facing the stair.
    with b.at([37.227,TOWN,97.812],pi+.029):
        for i in range(3):
            x=(i-1)*2.534
            b.box([x,1.443,.126],[2.381,2.814,.236],"896a52",WOOD)
            b.box([x,1.304,.255],[2.176,2.456,.043],"b5a895",METAL)
            for j in range(26):
                b.box([x,.151+j*.091,.279],[2.102,.008,.012],"85796b",METAL)
            b.box([x,2.843,.177],[2.411,.164,.553],"625647",WOOD)
        mono_eave(b,-4.377,4.471,.119,1.232,3.201,2.819)
        for xx in [-3.917,3.951]:
            b.box([xx,1.432,.648],[.149,2.863,.169],TIMBER,WOOD)
    for z in [39.16,95.465]:
        for x in np.arange(28.1,89.,7.23):
            b.box([x,TOWN+.04,z],[.379,.114,.377],"a99e8f",GRANITE,bevel=.009)
            b.rod([x,TOWN+.08,z],[x,TOWN+.705,z],.053,"787468",METAL,m=9,cap=True)
            b.rod([x,TOWN+.56,z],[x,TOWN+.653,z],.056,"f2dd9b",GLOW,m=9)
            b.barrier(x,z,.54,.511)


def masuho():
    b=location("masuho","増穂浦海岸 ・ 道の駅 とぎ海街道",[-10.318,88.928,.225,-.096,0],sun="dusk",
               shadow=[-9,84,39.5],fov=56,mist=.00109,ambient=(1.012,.981,.938),far=1240)
    b.metadata.update(followShadow=True,water=MSL,waterTint=[.137,.443,.547],
        sun="dusk",suns=dict(morning=[.842,.273,.451],day=[-.504,.82,.258],
            dusk=[-.819,.128,-.558],night=[-.578,.368,-.718]),
        sounds={"wild":.029,"water":[[-60,SHORE_STEP,z]for z in range(-270,175,29)]+[[-21,-1,z]for z in range(-284,174,33)],
                "tree":[[8,1,z]for z in range(-264,180,51)]},routes=[])
    ocean(b)
    terraces(b)
    boardwalk(b)
    shore_horizon(b)
    nearby(b)
    dune_life(b)
    station_lot(b)
    shade_bounds(b)
    with b.at(RD,YAW):
        station_hall(b)
        station_signs(b)
        cafe(b)
        market_hall(b)
        collection(b)
        detail_market(b)
    tide_line(b)
    surround(b)
    points(b,terrace=[-9.572,89.675,.057,-.157,0],coast=[-10.913,90.33,.481,-.147,0],
           west=[-16.04,80.489,.99,-.105,SEAWALK],hands=[-9.726,32.62,-pi*.5,-.564,0],
           along=[-10.803,58.534,-.148,-.138,0],northern=[-11.95,-273.,3.21,-.171,0],
           southern=[-8.647,170.,-.151,-.148,0],bridge=[-4.162,92.,1.449,-.173,.991],
           hill=[-12.676,-31.5,1.396,-.283,0],surf=[-57.997,NORTH_STAIRS,.872,-.26,SHORE_STEP],
           shore=[-70.1,-31.5,1.538,-.244,MSL+(-70.1-coastline(-31.5))*1.52/(-59.4-coastline(-31.5))],
           steps=[6.553,92.,-pi/2,-.398,0])
    spine=-12.529
    walk_link(b,[b.metadata["pose"][:2],[spine,88.8],[spine,-287.75],[-7.871,-287.75]])
    walk_link(b,[[spine,88.8],[spine,179.],[.81,179.],[.81,94.212]])
    walk_link(b,[[spine,88.8],[spine,92.],[5.,92.]])
    walk_link(b,[[5.,92.],[6.619,92.],[6.619,34.],[6.619,NORTH_STAIRS],[spine,NORTH_STAIRS]])
    walk_link(b,[[spine,NORTH_STAIRS],[-16.52,NORTH_STAIRS],[-16.52,108.66]],0,SEAWALK)
    walk_link(b,[[-16.52,NORTH_STAIRS],[-58.312,NORTH_STAIRS]],SEAWALK,SHORE_STEP)
    walk_link(b,[[-58.312,NORTH_STAIRS],[-70.1,NORTH_STAIRS]],SHORE_STEP,b.metadata["views"]["shore"][4])
    walk_link(b,[[-58.312,NORTH_STAIRS],[-58.312,-258.4],[-58.312,149.]],SHORE_STEP)
    walk_link(b,[[5.,92.],[25.,92.],[48.,92.]],0,TOWN)
    points(b,front=station_pose(-9.945,22.635,-.542,.135),station=station_pose(-4.871,21.142,-.248,.148),
           hall=station_pose(.214,7.59,.015,-.013),diner=station_pose(-8.134,6.545,.015,.034))
    path_in=[station_pt(x,z)for x,z in [(-19.811,15.7),(-16.592,18.246),(.16,18.246),(.16,7.479)]]
    walk_link(b,[[48.,92.]]+path_in,TOWN)
    walk_link(b,[path_in[-1],station_pt(.203,8.108),station_pt(-8.14,8.108),station_pt(-8.14,.082),station_pt(-8.751,-.591)],TOWN)
    points(b,order=station_pose(-8.026,1.233,.079,-.051),taste=station_pose(-8.784,-.699,-.02,-.614),
           cream=station_pose(-8.603,-.848,.161,-.725),shrimp=station_pose(-8.885,-.875,.024,-.827),
           lunch=station_pose(-9.212,4.101,pi/2,-.554))
    points(b,market=station_pose(-.107,5.764,.159,-.079),shells=station_pose(-2.397,6.062,-.046,-.293),
           glass=station_pose(-2.414,5.879,-.051,-.392),craft=station_pose(-1.974,-7.29,.026,-.174),
           exhibit=station_pose(-5.416,-9.462,1.315,-.165),gallery=station_pose(-8.289,-12.244,pi,-.079),
           collection=station_pose(-8.315,-9.072,-.011,-.531),souvenirs=station_pose(.008,-2.727,-1.039,-.15))
    def through(*ps):
        walk_link(b,[station_pt(x,z) for x,z in ps],TOWN)
    through((.16,7.479),(-.052,6.927),(-2.381,6.927),(-2.414,5.879))
    through((.16,7.479),(.16,-8.663),(-3.207,-9.162),(-5.416,-9.462),(-6.187,-9.471),(-6.187,-12.244),(-8.289,-12.244))
    through((-6.187,-9.471),(-6.236,-8.438),(-9.937,-8.494),(-10.246,-12.244),(-8.289,-12.244))
    through((.16,-8.663),(.16,-2.735),(3.913,-2.731),(3.913,-.801))
    through((.16,7.479),(.16,1.671),(-3.762,1.671),(-3.762,-2.686),(.16,-2.686))
    through((-8.751,-.591),(-8.785,-.806),(-8.885,-.875))
    through((-8.14,6.499),(-8.14,4.101),(-9.212,4.101))
    tide_x,tide_z=-70.558,-30.913
    points(b,shellbeach=[tide_x,tide_z,.377,-1.016,MSL+(tide_x-coastline(tide_z))*1.52/(-59.4-coastline(tide_z))],
           ridge=[-6.005,91.238,.273,-.147,.991],lookout=[-2.619,-32.25,.413,-.165,.991],
           runway=[-15.611,-19.917,-.091,-.148,SEAWALK],perch=[-10.593,69.319,-.216,-.129,0])
    walk_link(b,[[-70.1,NORTH_STAIRS],[tide_x,tide_z]],b.metadata["views"]["shore"][4],
              b.metadata["views"]["shellbeach"][4])
    seaside_meadow(b)
    coastal_shelterbelt(b)
    return b
