"""Field-trip modelling library. Units in metres. Positive Z faces the viewer at the default heading."""
from studio import *
from stonework import FLAGSTONE, field as stone_field
from craft import gable, lattice, lamp, signpost, pathlamp, kawara
from trees import bush_tree, rock, pine, hedge, grass, scatter
from machiya import noren, flowerpot, grille, sconce, signlamp, rainchain, house, panes, itabari

ICE, SPINE, MILK, VARNISH = 82,83,84,85
TATAMI, SILK, WASHI, CEDAR, URUSHI, PASTE, PORCELAIN = 75,76,77,78,79,80,81
TWO = (-1,1)
DARK = "513529"
WALNUT = "865034"
OAK = "b88054"
PINE = "d9b079"
SUMI = "332930"
IVORY = "f6ecdb"
CINNABAR = "a73d32"
GILT = "e5ba60"
LACQUER = "39232a"
MINT = "477c77"


def location(key,title,pose,sun="day",fov=51,shadow=29,mist=.00155,ambient=(1.045,.988,.935),far=300):
    b=World(key,title,list(pose),sun,far)
    b.metadata.update(fov=fov,shadow=[0,0,shadow] if np.isscalar(shadow) else shadow,
                      mist=mist,ambience=list(ambient),interiors=[],wood=[],sounds={'wild':.07})
    return b


def finish(b,out):
    assert len(b.metadata['interiors'])<=8
    b.save(out,samples=int(os.getenv("AO","32")))


def shelter(b,x,z,w,d,y=3.1,base=-.14,wood=True):
    b.metadata['interiors'].append([x-w/2,base,z-d/2,x+w/2,y,z+d/2])
    b.roof(x,z,w,d)
    if wood:b.metadata['wood'].append([x,z,w,d,0])


def points(b,**kwargs):
    b.metadata['views'].update({key:list(v) for key,v in kwargs.items()})


def bed(b,x,z,w,d,c,k=PAVING,y=0,h=.082):
    b.box([x,y-h/2,z],[w,h,d],c,k)


def over(b,p,w,d,c,k=WOOD,t=.06,r=.006):
    b.box(V(*p)-[0,t/2,0],[w,t,d],c,k,bevel=r)


def arc(b,r,ya,yb,a1,a2,c,k=WOOD,m=48,ex=0):
    t=np.linspace(a1,a2,m+1)
    q=np.array([[r*sin(a),ya,r*cos(a)] for a in t])
    uv=np.stack(((t-t[0])*r,t*0),1)
    b.grid([q,q+[0,yb-ya,0]],c,k,uv=[uv,uv+[0,yb-ya]],n=np.stack([q*[1,0,1]]*2)/r,extra=ex)


def band(b,ra,rb,y,a1,a2,c,k=WOOD,m=64,y2=None):
    t=np.linspace(a1,a2,m+1)
    q=np.stack([np.sin(t),t*0,np.cos(t)],1)
    uv=np.stack(((t-t[0])*rb,t*0),1)
    p=np.array([q*ra+[0,y,0],q*rb+[0,y if y2 is None else y2,0]])
    b.grid(p,c,k,uv=[uv,uv+[0,rb-ra]],n=(None if y2 is not None else np.broadcast_to(Y,p.shape)))


def hoop(b,r,y,q,c,k=METAL,m=96,a1=0,a2=tau):
    b.tube([(r*sin(a),y,r*cos(a)) for a in np.linspace(a1,a2,m+1)],q,c,k,m=7)


def facing(b,p,w,h,c=GLASS,k=GLASS):
    if np.isscalar(c) and c==GLASS:c="cae3ed"
    with b.at(p):
        b.grid([[[-w/2,-h/2,0],[w/2,-h/2,0]],[[-w/2,h/2,0],[w/2,h/2,0]]],c,k,
               n=np.broadcast_to(Z,(2,2,3)),uv=[[[0,0],[w,0]],[[0,h],[w,h]]])


def screen(b,p,w,h,frame=DARK,paper="f9efda",dx=.265,dy=.248,glass=False):
    with b.at(p):
        facing(b,O,w,h,paper,GLASS if glass else SHOJI)
        for s in TWO:
            b.box([s*(w/2-.022),0,0],[.044,h,.084],frame,WOOD)
            b.box([0,s*(h/2-.024),0],[w-.074,.048,.081],frame,WOOD)
        for x in np.linspace(-w/2,w/2,max(2,round(w/dx))+1)[1:-1]:
            b.box([x,0,0],[.014,h-.061,.037],frame,WOOD)
        for y in np.linspace(-h/2,h/2,max(2,round(h/dy))+1)[1:-1]:
            b.box([0,y,0],[w-.052,.016,.03],frame,WOOD)


def rectseat(b,x,z,w,d,h,t,c,k=WOOD,rad=.012,hit=True):
    b.box([x,h-t/2,z],[w,t,d],c,k,bevel=rad)
    if hit:b.barrier(x,z,w+.18,d+.18)


def litbar(b,x,y,z,w=.18,d=1.22,k=MILK,h=.094,color="fff5d7"):
    b.box([x,y,z],[w,h,d],"827b71",METAL,bevel=.011)
    b.box([x,y-h*.49,z],[w*.912,h*.55,d*.975],color,k,bevel=.014)


def paneled(b,x,z,w,d,y=0,c="c79a69",step=.16,length=2.23,angle=0,k=WOOD,joint=.004):
    with b.at([x,y,z],angle):
        num=math.ceil(d/step);s=d/num
        bed(b,0,0,w,d,"47352c",k,-.007)
        for i in range(num):
            u=-w/2
            while u<w/2-.001:
                x2=min(w/2,u+length*(U(.29,1.01) if u==-w/2 else U(.93,1.08)))
                if w/2-x2<.24:x2=w/2
                b.box([(u+x2)/2,-.012,-d/2+(i+.5)*s],[max(.002,x2-u-joint*.88),.024,s-joint],
                      C(c)*U(.927,1.055),k)
                u=x2


def paver(b,x,z,w,d,y=0,step=.47,c='c6c0b6',k=PAVING,brick=False):
    """Continuous, AO-tessellated surface. UV units count courses, not metres."""
    cols=max(1,round(w/step));rows=max(1,round(d/step*(1.82 if brick else 1)))
    # Keep the old slab-by-slab random sequence stable for the surrounding trees.
    for _ in range(cols*rows+(rows//2 if brick else 0)):rnd()
    bed(b,x,z,w,d,C(c)*.96,k,y-.006)
    stone_field(b,x,z,w,d,y,cols,rows,C(c)*.989,brick)


def detail_rng(b,tag=""):
    # Stable per placement, even when a different shop adds objects upstream.
    xyz=",".join(str(round(float(v)*1000)) for v in b.origin)
    return random.Random(str(tag)+"/"+xyz)


@contextmanager
def detail_scope(b,tag):
    """Isolate additions which call older builders that use the shared random stream."""
    saved=R.getstate()
    R.setstate(detail_rng(b,tag).getstate())
    try:
        yield
    finally:
        R.setstate(saved)


def piping(b,w,d,y,r,thick,c,k=SILK):
    corners=[]
    r=min(w*.48,d*.48,r)
    for i,(x,z) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for a in np.linspace(i*pi/2,(i+1)*pi/2,5):
            corners.append([x*(w/2-r)+r*cos(a),y,z*(d/2-r)+r*sin(a)])
    b.tube(corners+corners[:1],thick,c,k,6)


def stool(b,p,w=.392,d=.39,h=.435,c=WALNUT,seat="c49771",back=True,hit=True):
    with b.at(p):
        for s in TWO:
            for t in TWO:
                high=t==1 and back
                top=h+.402 if high else h-.032
                x,z=s*w*.428,t*d*.443
                b.beam([x,.008,z],[s*w*.376,top,t*d*(.578 if high else .38)],.034,.039,c,WOOD,bevel=.003)
                b.box([x,.006,z],[.039,.012,.044],"43332c",PLAIN,bevel=.003)
            b.box([s*w*.405,h*.451,d*.021],[.026,.026,d*.889],c,WOOD,bevel=.004)
            b.box([0,h-.088,s*d*(.49 if back and s>0 else .396)],[w*.8,.062,.024],c,WOOD,bevel=.004)
        b.box([0,h-.054,0],[w,.033,d],c,WOOD,bevel=.011)
        b.box([0,h-.023,0],[w-.011,.05,d-.018],seat,SILK,bevel=.022)
        piping(b,w-.012,d-.019,h-.023,.022,.0026,C(seat)*.77)
        if back:
            # Curved horizontal slats intersect both raked back legs.
            for j in range(3):
                x=np.linspace(-w*.5,w*.5,13)
                y=h+.239+.061*j
                z=d*(.527+.014*j)+.026*(1-(2*x/w)**2)
                rows=[]
                for dy,dz in [(-.027,-.009),(-.022,-.014),(.022,-.014),(.027,-.009),
                              (.027,.009),(.022,.014),(-.022,.014),(-.027,.009),(-.027,-.009)]:
                    rows.append(np.stack((x,x*0+y+dy,z+dz+dy*.092),1))
                b.grid(rows,c,WOOD)
                for end in (0,-1):
                    b.add(A(rows)[:-1,end],[[0,i,i+1] for i in range(1,7)],C(c)*.86,WOOD,
                          X if end==-1 else -X)
        if hit:b.barrier(0,0,w+.083,d+.093)


def table(b,p,w,d,h=.724,c=WALNUT,k=WOOD,hit=True):
    with b.at(p):
        thick=min(.073,h*.124)
        rectseat(b,0,0,w,d,h,thick,c,k,.013,hit)
        x,z=w*.5-.085,d*.5-.083
        rail=min(h*.225,.118)
        y=h-thick-rail*.5
        for s in TWO:
            b.box([0,y,s*z],[2*x,rail,.04],C(c)*.81,k,bevel=.005)
            b.box([s*x,y,0],[.04,rail,2*z],C(c)*.81,k,bevel=.005)
            for side in TWO:
                b.box([s*x,(h-thick)*.5,side*z],[.081,h-thick,.081],C(c)*.84,k,bevel=.006)
                b.box([s*x,.009,side*z],[.085,.018,.085],C(c)*.63,k,bevel=.004)
                b.beam([s*(x-.109),y,side*z],[s*x,y,side*(z-.109)],.038,rail*.71,C(c)*.795,k,up=Y,bevel=.004)


def cubbies(b,p,cols,rows,sx,sy,depth,c,back="755748",k=WOOD,t=.033):
    w,h=cols*sx,rows*sy
    with b.at(p):
        b.box([0,h/2,-depth+.024],[w,h,.048],back,k)
        for i in range(cols+1):b.box([(i-cols*.5)*sx,h*.5,-depth/2],[t,h+t,depth],c,k)
        for j in range(rows+1):b.box([0,j*sy,-depth/2],[w,t,depth+.007],c,k)


def rectall(b,x,z,w,d,y,top,c,k=WOOD,r=.008,pad=.16):
    b.box([x,(top+y)/2,z],[w,top-y,d],c,k,bevel=r)
    if pad is not None:b.barrier(x,z,w+pad,d+pad)


def sprig(b,p,h=.78):
    flowerpot(b,p,h*.209,h,c="745345")


def steps(b,p,angle,width,count,rise,tread,c='958578',k=STONE,rails=False,margin=.139,edge="bfb5a7",base=False):
    """Start on the low side. A heading of zero ascends toward -Z."""
    length=count*tread
    with b.at(p,angle):
        center=b.xyz([0,0,-length*.5]);yaw=atan2(b.rotation[0,2],b.rotation[0,0])
        b.metadata['curves'].append(["stairs",center[0],center[2],width*.5-margin,length*.5,center[1]+rise,[tread,rise],yaw])
        for j in range(count):
            h=(j+1)*rise;z=-(j+.5)*tread
            b.box([0,h*.5 if base else h-rise*1.3,z],[width,h if base else rise*2.6,tread+.0004],C(c)*U(.967,1.031),k)
            if edge:
                b.box([0,h-.006,z+tread*.5-.016],[width,.016,.042],edge,METAL)
                b.box([0,h-.0007,z+tread*.5-.057],[width,.002,.012],"52483e",SLATE)
        for s in TWO:
            x=s*(width*.5-.032)
            b.beam([x,-rise,0],[x,rise*(count-1),-length],.083,.315,"665549",k,up=Y)
            if rails:
                for i in np.linspace(.5,count-.5,max(2,1+int(length/.97))):
                    b.rod([x,i*rise-.07,-i*tread],[x,i*rise+.921,-i*tread],.017,"554b4d",METAL,m=9)
                for g in [.58,.909]:
                    b.rod([x,g,0],[x,rise*count+g,-length],.018 if g<.9 else .034,"72513b" if g>.9 else "564445",
                          WOOD if g>.9 else METAL,m=14,cap=True)


def rail(b,p,q,h=.998,spacing=1.36,c='61565a',top="865139",glass=False):
    p=A(p,float);q=A(q,float);length=np.linalg.norm(p-q)
    for point in np.linspace(p,q,max(2,int(length/spacing)+2)):
        b.rod(point,point+Y*h,.021,c,METAL,m=9)
        b.rod(point,point+Y*.051,.05,c,METAL,m=10,cap=True)
    b.rod(p+h*Y,q+h*Y,.035,top,WOOD,m=14,cap=True)
    b.rod(p+.132*Y,q+.132*Y,.015,c,METAL,m=8)
    if glass:
        b.grid([[p+.143*Y,q+.143*Y],[p+(h-.047)*Y,q+(h-.047)*Y]],"b8dedb",GLASS)
    else:
        for i in range(1,4):
            v=.132+i*(h-.142)*.25
            b.rod(p+v*Y,q+v*Y,.009,c,METAL,m=6)
