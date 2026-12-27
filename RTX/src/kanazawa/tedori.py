"""Tedori Fish Land, Nomi. 105 #42 / #43 walk, metres, Y-up.

The local axes follow the north wall of the main building (8.88° from east).
Positions use the edited GSI footprint and aerial, reconciled with the current
park map. New/repositioned rides and enclosed rooms are photo-based estimates.
Ride detail numbers 104–111 are paired with the vertex motion in streets-shader.js.
No photo planes, attractions' character art or likenesses are embedded.
"""
from copy import copy

from fieldwork import *
from urban import backdrop, geography

_WHITE, _BONE, _BLUE, _GREEN = "f5f4eb", "f7edcf", "2783c6", "14885e"
_RED, _WINE, _YELLOW, _NAVY = "ed413a", "bb2241", "f9be24", "205794"
_AQUA, _PINK, _ORANGE, _PURPLE = "23bdb5", "ea80a7", "ed792e", "8262c4"
_SILVER, _GRIP, _WINDOW, _TYRE = "b2c3c3", "4e5361", "547387", "30323b"
_RIDE = (_RED, _YELLOW, _AQUA, _PURPLE, _BLUE, _PINK, _ORANGE, _GREEN)
_MOVE = "tedoriMotion"
_WHEEL, _CABIN, _BULB, _FROG, _SHIP_A, _SHIP_B, _CHAIRS, _HELI = range(104, 112)


def _circle(n):
    return np.arange(n)*tau/n


def _disc(b,p,r,h,c,k=METAL,m=28):
    b.rod(p,A(p)+Y*h,r,c,k,m=m,cap=True)


def _button(b,p,r,l,c,k=METAL,m=14):
    b.rod(p,A(p)+Z*l,r,c,k,m=m,cap=True)


def _face(b,p,w,h,ink,base=_WHITE,txt=_NAVY,a=0,lit=False):
    """Enamel sign with a rolled frame. Normal faces positive local Z."""
    with b.at(p,a):
        b.box(O,[w,.996*h,.045],base,METAL,bevel=min(.012,h*.053))
        for y in [-.449,.449]:
            b.box([0,h*y,.021],[w*.96,.019*h,.006],txt,METAL)
        b.label([0,0,.0266],w*.88,h*.682,ink,txt,ts="sans",glow=lit)


def _star(b,p,r,c,k=METAL,m=5):
    ring=np.array([[sin(t),cos(t),0] for t in _circle(m*2)])
    ring[1::2]*=.482
    v=np.vstack([ring*r,[0.,0.,r*.178]])+p
    b.add(v,[(j,(j+1)%(2*m),2*m) for j in range(2*m)],c,k,Z)


def _fence(b,p,q,c=_WHITE,h=1.012,bars=True,hit=False,pitch=.151):
    p,q=A(p),A(q)
    v=q-p
    span=float(np.linalg.norm(v))
    if span<.011:return
    yaw=atan2(-v[2],v[0])
    with b.at((p+q)*.5,yaw):
        n=max(1,round(span/1.661))
        for j,x in enumerate(np.linspace(-span/2,span/2,n+1)):
            b.rod([x,0,0],[x,h,0],.026,c,METAL,m=8)
            if j<n:b.rod([x,0,0],[x,.052,0],.057,c,METAL,m=8,cap=True)
        for ht,r in [(.12,.017),(h,.029)]+([] if bars else [(.49*h,.017),(.746*h,.017)]):
            b.rod([-span/2,ht,0],[span/2,ht,0],r,c,METAL,m=9,cap=True)
        if bars:
            for j in range(n):
                sub=max(2,round(span/n/pitch))
                for s in range(1,sub):
                    x=(j+s/sub)*span/n-span/2
                    b.rod([x,.107,0],[x,h,0],.011,c,METAL,m=5)
        if hit:b.barrier(0,0,span+.28,.334)


def _square_fence(b,w,d,c=_WHITE,h=1.025,bars=True,gate=0):
    x,z=w/2,d/2
    for s in TWO:
        _fence(b,[s*x,0,-z],[s*x,0,z],c,h,bars)
    _fence(b,[-x,0,-z],[x,0,-z],c,h,bars)
    if gate:
        for s in TWO:_fence(b,[s*x,0,z],[s*gate/2,0,z],c,h,bars)
        _fence(b,[-gate/2,0,z],[gate/2,0,z],c,h,False)
        _face(b,[0,.731,z+.043],min(1.24,gate*.91),.345,"入 口",_WINE,_WHITE)
    else:_fence(b,[-x,0,z],[x,0,z],c,h,bars)


def _round_fence(b,r,c=_WHITE,n=24,h=1.046):
    pts=[V(sin(a)*r,0,cos(a)*r) for a in _circle(n)]
    for p,q in zip(pts,pts[1:]+pts[:1]):
        _fence(b,p,q,c,h)
        b.barrier(*((p+q)/2)[[0,2]],float(np.linalg.norm(p-q))+.338,.378,atan2(p[2]-q[2],q[0]-p[0]))
    _face(b,[0,.747,r+.038],1.117,.321,"入 口",_RED,_WHITE)


def _canopy(b,x,y,z,w,d,post=_YELLOW,colors=(_YELLOW,"83cbd7"),bay=3.55):
    """Corrugated roof with exposed steel trusses, purlins, spandrels and vents."""
    with b.at([x,y,z]):
        n=max(2,int(w*4.2))
        u=np.linspace(-w/2,w/2,n*4+1)
        a=.019*np.sign(np.cos((np.arange(len(u))-.51)*pi*.5))
        p=np.column_stack([u,a,np.zeros(len(u))])
        b.grid([p-[0,0,d/2],p+[0,0,d/2]],"b1c9ca",METAL)
        for i in TWO:
            b.box([0,-.094,i*(d/2-.12)],[w,.163,.099],post,METAL)
            b.box([i*w/2,-.071,0],[.085,.137,d],post,METAL)
            b.box([0,-.058,i*d*.176],[w,.114,.074],post,METAL)
            count=max(2,round(w/.804))
            for j in range(count):
                b.box([w*((j+.5)/count-.5),-.102,i*d*.5],[w/count,.235,.028],colors[j%len(colors)],METAL)
        for j,u in enumerate(np.linspace(.229-w/2,w/2-.229,max(2,round(w/bay))+1)):
            for s in TWO:
                b.box([u,-y/2,s*(d/2-.29)],[.101,y,.101],post,METAL)
                b.beam([u,-.753,s*(d/2-.29)],[u,-.132,s*(d/2-.95)],.067,.069,post,METAL)
            b.box([u,-.104,0],[.086,.184,d],post,METAL)
            if j%2==0:litbar(b,u,-.249,0,.119,min(1.66,d*.57))
        b.light([0,-.417,0],min(7.81,w*.63),"fff4cf",.35)


def _booth(b,p,a=0,c=_ORANGE,ink="3 枚",hit=False):
    with b.at(p,a):
        b.box([0,1.121,0],[1.376,2.242,1.22],c,METAL,bevel=.058)
        for j in range(4):
            with b.at(O,j*pi*.5):
                z=.614 if j%2==0 else .692
                b.box([0,1.469,z],[.919,.828,.053],_GRIP,METAL,bevel=.027)
                b.box([0,1.469,z+.029],[.841,.751,.023],_WINDOW,WINDOW,bevel=.018)
                b.box([0,1.048,z+.017],[.955,.052,.147],_SILVER,METAL)
            b.box([-.426+j*.286,.462,.611],[.022,.679,.031],C(c)*.91,METAL)
        b.box([0,2.226,0],[1.49,.111,1.358],_RED,METAL,bevel=.028)
        b.lathe([0,2.245,0],[(0,.988),(.235,.363),(.264,.01)],_RED,METAL,m=4,a=pi/4,scale=(1.075,.979))
        b.label([0,2.048,.624],.743,.193,ink,_WHITE,ts="sans")
        if hit:b.barrier(0,0,1.73,1.606)


def _gate_board(b,p,title,price,a=0,c=_GREEN):
    with b.at(p,a):
        for s in TWO:b.rod([s*.516,0,0],[s*.516,1.335,0],.022,c,m=9)
        b.box([0,.843,0],[1.107,1.059,.063],c,METAL,bevel=.023)
        b.box([0,.762,.033],[1.045,.826,.009],_WHITE)
        b.label([0,1.263,.041],.924,.126,title,_WHITE,ts="sans")
        b.label([0,1.071,.043],.861,.113,"のりもの券  "+str(price)+" 枚",_WINE,ts="sans")
        b.label([0,.898,.043],.948,.096,"ご利用のお客様へ",c,ts="sans")
        for i,text in enumerate(["係員の案内に従ってください","運転中は立ち上がらないでください","乗車中の撮影はご遠慮ください"]):
            b.label([0,.742-.113*i,.042],.887,.064,text,"334152",ts="sans")
        for s in TWO:
            b.box([s*.516,.024,0],[.117,.048,.339],c,METAL)
            b.rod([s*.516,.028,-.121],[s*.516,.225,0],.019,c)
        b.barrier(0,0,1.302,.443)

def _gondola(b,j,c):
    """The entire cabin shares one byte of attachment phase. Never infer it from
    a vertex position, since door jambs and hangers span several radial degrees."""
    ex=j/255
    def shell(profile,c,m=20):
        b.lathe(O,profile,c,_CABIN,m=m,scale=(1.006,.893),extra=ex)
    def strut(p,q,r,c,m=8):
        b.rod(p,q,r,c,_CABIN,m=m,extra=ex,cap=True)
    clear=j in (8,18)
    for s in TWO:
        strut([0,-.393,s*.255],[0,.014,s*.255],.063,"b73141",10)
        strut([-.433,-.553,s*.255],[0,-.083,s*.255],.036,_RED)
        strut([.433,-.553,s*.255],[0,-.083,s*.255],.036,_RED)
    shell([(-.516,.956),(-.467,.931),(-.361,.757),(-.313,.366),(-.311,0)],c)
    shell([(-.519,.941),(-.502,.964),(-.467,.949)],_WHITE)
    shell([(-2.189,0),(-2.177,.539),(-2.1,.801),(-1.938,.925),(-1.464,.961)],c)
    shell([(-1.557,.964),(-1.506,.963)],_WHITE)
    shell([(-1.508,.961),(-1.445,.967)],"859daa")
    for t in TWO:
        b.box([t*.679,-1.847,0],[.401,.108,.973],_BONE,_CABIN,extra=ex)
    for k,a in enumerate(_circle(8)):
        def pane(d,r,h):
            return V(sin(d)*r*1.006,h,cos(d)*r*.893)
        d=a-pi/8
        e=a+pi/8
        strut(pane(d,.961,-1.49),pane(d,.957,-.496),.032,c)
        if not clear:
            b.grid([[pane(d,.955,-1.47),pane(e,.955,-1.47)],
                    [pane(d,.955,-.501),pane(e,.955,-.501)]],
                   col("49667d","9ccdd8",.18+.16*cos(a)+.078*(k%2)),_CABIN,
                   n=V(sin(a),0,cos(a)),extra=ex)
            b.grid([[pane(d,.958,-.675),pane(e,.958,-.675)],
                    [pane(d,.958,-.532),pane(e,.958,-.532)]],"84a9bb",_CABIN,
                   n=V(sin(a),0,cos(a)),extra=ex)
        if k in (0,4):
            strut(pane(d,.964,-1.465),pane(d,.963,-2.012),.015,_SILVER)
            strut(pane(e,.964,-1.465),pane(e,.963,-2.012),.015,_SILVER)
            strut(pane(d,.963,-1.273),pane(e,.963,-1.273),.017,_SILVER)
        else:
            strut(pane(d,.962,-1.063),pane(e,.962,-1.063),.016,_WHITE)


def _ferris(b):
    # Two vertical trusses on four cobalt A-frame legs. The rim has ten full
    # spokes but twenty individual hanger brackets, as in the park photograph.
    with b.at([46,0,-89],-.6):
        for s in TWO:
            for v in TWO:
                foot=V(v*9.093,.434,s*5.73)
                top=V(0,26.8,s*1.727)
                b.box(foot-[0,.122,0],[2.13,.69,2.11],"b8b6ae",STONE)
                b.box(foot+[0,.227,0],[1.481,.087,1.451],_NAVY,METAL)
                b.rod(foot,top,.374,"244e9c",METAL,s=.299,m=20)
                for f in [.05,.235,.505,.816,.958]:
                    u=foot+(top-foot)*f
                    b.rod(u,u+norm(top-foot)*.129,.448-.078*f,_NAVY,METAL,m=16,cap=True)
                for a in _circle(6):_disc(b,foot+[.539*cos(a),.26,.539*sin(a)],.041,.078,_SILVER,m=6)
            for side in TWO:
                b.rod([s*8.51,2.14,side*5.47],[s*6.685,7.422,-side*4.66],.122,_NAVY,m=12)
                b.rod([s*6.685,7.422,side*4.66],[s*6.685,7.422,-side*4.66],.134,_NAVY,m=12)
            b.rod([-6.684,7.422,s*4.66],[6.684,7.422,s*4.66],.153,_NAVY,m=12)
            b.rod([0,26.8,s*1.85],[0,7.422,s*4.652],.159,_NAVY,m=12)
            b.rod([-8.271,2.82,s*5.39],[0,7.422,s*4.66],.116,_NAVY,m=12)
            b.rod([8.271,2.82,s*5.39],[0,7.422,s*4.66],.116,_NAVY,m=12)
            b.rod([0,26.8,s*1.289],[0,26.8,s*1.921],1.062,_NAVY,m=32,cap=True)
            b.rod([0,26.8,s*1.917],[0,26.8,s*2.103],.676,"4175c1",m=24,cap=True)
        with b.at([0,26.8,0],group=_MOVE):
            b.rod([0,0,-1.541],[0,0,1.541],1.377,"2d60b4",_WHEEL,m=42,cap=True)
            for s in TWO:
                for r,thick,c in [(1.421,.059,_BONE),(10.476,.108,"3753ac"),(21.887,.156,_YELLOW),(22.121,.099,_YELLOW)]:
                    b.ring([0,0,s*1.174],r,thick,c,_WHEEL,120,8,rx(pi/2))
            for j,a in enumerate(_circle(20)):
                with b.at(O,rz(a)):
                    for s in TWO:
                        z=s*1.173
                        if j%2==0:
                            for st,en,c,width in [(1.144,10.527,"8759ae",.775),(10.527,22.03,"14b6a0",.462)]:
                                b.box([(st+en)/2,0,z],[en-st,width,.326],c,_WHEEL)
                                for side in TWO:
                                    b.box([(st+en)/2,side*width*.49,z],[en-st,.064,.402],C(c)*1.105,_WHEEL)
                                for r in np.arange(st+.25,en-.12,.455):
                                    b.box([r,0,z+s*.19],[.11,.109,.063],_BONE,_BULB)
                            for r in [1.44,10.526,21.88]:
                                b.box([r,0,z],[.6,.686,.475],_NAVY,_WHEEL)
                                for y in [-.197,.197]:
                                    b.rod([r,y,z],[r,y,z+s*.29],.067,_SILVER,_WHEEL,m=8,cap=True)
                            for side in TWO:
                                b.rod([10.526,side*.25,z],
                                      [22*cos(pi/10),side*22*sin(pi/10),z],.019,_GRIP,_WHEEL,m=5)
                        for side in TWO:
                            b.rod([21.897,side*.807,z],[24.2,0,z],.067,_RED,_WHEEL,m=9)
                        b.rod([22.032,0,z],[24.2,0,z],.057,_RED,_WHEEL,m=9)
                        # Stays sit inside the swept envelope of the hanging
                        # cabin's rounded base, including at the upper quadrant.
                        if s>0:b.rod([21.79,0,z],[21.79,0,-z],.068,_YELLOW,_WHEEL,m=8)
                        b.rod([21.803,0,z],[21.801*cos(pi/10),21.801*sin(pi/10),-z],.039,_YELLOW,_WHEEL,m=7)
                        b.rod([24.2,0,z],[24.2,0,s*1.31],.151,_RED,_WHEEL,m=10,cap=True)
                        for k in range(10):
                            ang=pi*k/100
                            b.ellipsoid([22.115*cos(ang),22.115*sin(ang),z+s*.123],
                                        [.087,.087,.098],"ffe7a1",_BULB,6,4)
                    b.rod([24.2,0,-1.176],[24.2,0,1.176],.112,"bc3446",_WHEEL,m=12)
                    for r in [10.52,16.7]:
                        if j%2==0:b.rod([r,0,-1.19],[r,0,1.19],.067,_AQUA,_WHEEL,m=7)
                colors=(_RED,_YELLOW,_AQUA,_PURPLE,_BLUE,_RED,"f3f1e9",_GREEN,"e2e9ed",_YELLOW)
                with b.at([24.2*cos(a),24.2*sin(a),0]):
                    _gondola(b,j,colors[j%10])
        b.box([0,.198,0],[14.8,.396,6.01],"91a3ac",METAL)
        for side in TWO:
            _fence(b,[-7.293,.391,side*2.892],[7.293,.391,side*2.892],_NAVY,1.134)
            for j in range(3):
                b.box([side*(7.42+j*.336),.313-j*.119,1.966],[.341,.127,1.913],_SILVER,METAL)
            for x in [-4.224,4.224]:
                b.box([x,.396,side*1.212],[5.1,.012,.167],_YELLOW)
            _canopy(b,0,3.674,side*2.446,14.47,1.933,_BLUE,(_BLUE,_WHITE))
        _booth(b,[3.536,0,5.702],0,_BLUE,"4 枚")
        _face(b,[0,3.766,3.51],4.116,.726,"大 観 覧 車",_NAVY,_WHITE,lit=True)
        for j in range(3):_fence(b,[-4,0,4.32+j*1.11],[2.12,0,4.32+j*1.11],"5394ba",.913,False)
        b.barrier(0,0,21.564,13.793)
        _gate_board(b,[-3.31,0,7.184],"大観覧車",4,c=_BLUE)

def _hull_bead(b,pts,r,c,k):
    """The sheer line always advances in X. Y therefore stays transverse,
    including amidships where an X reference collapses the whole section."""
    tangent=norm(np.gradient(pts,axis=0))
    side=norm(np.cross(tangent,Y))
    up=norm(np.cross(side,tangent))
    a=np.linspace(0,tau,8)[None,:,None]
    n=side[:,None]*np.cos(a)+up[:,None]*np.sin(a)
    distance=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    uv=np.stack(np.meshgrid(a.ravel()*r,distance),axis=-1)
    b.grid(pts[:,None]+r*n,c,k,uv=uv,n=n)


def _longboat(b,k,c):
    # Hull built in the axle frame, with independently profiled sheer and keel.
    u=np.linspace(-1,1,41)
    y=-12.31+2.347*u**4
    w=np.maximum(.068,1.021*(1-u**6)**.57)
    def section(d,s):
        return np.column_stack([7.33*u,y+d,w*s])
    b.grid([section(.873,-1),section(.873,1)],"a3763c",k)
    for s in TWO:
        b.grid([section(-.759,0),section(-.698,s*.584),section(-.344,s*.841),
                section(.274,s*.994),section(.906,s),section(.927,s*.887)],c,k)
        for d,g,r,co in [(-.339,.854,.048,_BONE),(.111,.964,.071,_YELLOW),(.899,1.009,.083,_YELLOW)]:
            _hull_bead(b,section(d,s*g),r,co,k)
        for j in range(-7,8):
            t=j/8.8
            p=[7.33*t,-12.31+2.347*t**4+.53,s*1.009*(1-t**6)**.57]
            b.rod(p,A(p)+Z*s*.051,.169,_YELLOW,k,m=10,cap=True)
            b.rod(A(p)+Z*s*.048,A(p)+Z*s*.082,.106,_BLUE,k,m=10,cap=True)
        for i in range(6):
            x=s*(.568+.837*i)
            h=-11.402+2.347*(x/7.33)**4
            b.box([x,h+.131,0],[.454,.237,1.671],"dd4745",k,bevel=.051)
            b.box([x+s*.209,h+.496,0],[.123,.629,1.661],"d62b41",k,rz(-s*.13),.04)
            for side in TWO:
                b.rod([x-.29*s,h+.041,side*.799],[x-.218*s,h+.636,side*.799],.031,_SILVER,k,m=7)
            b.rod([x-.218*s,h+.636,-.801],[x-.218*s,h+.636,.801],.034,_SILVER,k,m=7)
        # Lacquered prow with a carved volute and graduated scale crests.
        pts=[(s*x,yy,0) for x,yy in [(5.309,-10.977),(6.401,-10.34),(6.981,-9.65),
               (7.137,-8.719),(7.513,-8.089),(7.973,-8.02),(8.365,-8.176)]]
        b.tube(pts,[.665,.706,.614,.466,.378,.252,.193],"15ab71",k,m=14,fac=3,cap=True)
        for j in range(7):
            b.ellipsoid([s*(6.13+j*.249),-9.66+j*.284,0],[.248,.383,.098],_YELLOW,k,9,6,rz(-s*.478))
        for sign in TWO:
            p=V(s*4.67,-10.892,sign*1.071)
            b.rod(p,[0,0,sign*.884],.115,_GRIP,k,m=12)
            b.rod(p,[s*1.61,-7.31,sign*.964],.077,_GRIP,k,m=10)
            b.rod([s*1.61,-7.31,sign*.964],[0,0,sign*.884],.086,_GRIP,k,m=10)
            for v in [.183,.34,.549,.821]:
                b.rod(p*(1-v)+V(0,0,sign*.884)*v,[s*2.46*(1-v),-10.892*(1-v),sign*(1.028-.144*v)],.037,_SILVER,k,m=7)
            b.rod([0,0,sign*.512],[0,0,sign*1.099],.511,c,k,m=18,cap=True)


def _twin(b):
    with b.at([-16,0,-81],-.45):
        for j,s in enumerate(TWO):
            z=s*3.591
            for d in TWO:
                left=V(d*7.882,.543,z)
                peak=V(0,14.6,z)
                b.box([left[0],.383,z],[1.771,.766,1.528],"508abd",STONE)
                b.rod(left,peak,.251,"78bc39",s=.212,m=15)
                b.rod(left+Z*s*.266,peak+Z*s*.266,.064,"98c937",m=8)
                b.rod(left-Z*s*.266,peak-Z*s*.266,.064,"98c937",m=8)
                if j==1 and d==1:
                    for u in np.linspace(.018,.972,43):
                        p=(1-u)*left+u*peak
                        b.rod(p+V(.223,0,.256),p+V(.223,0,-.256),.018,_BONE,m=6)
                    for side in TWO:
                        b.rod(left+[.223,0,side*.279],peak+[.223,0,side*.279],.027,_WHITE,m=8)
            for height in [4.514,8.65,10.4]:
                dx=7.867*(14.6-height)/14.1
                b.rod([-dx,height,z],[dx,height,z],.079,"78bc39",m=9)
            b.rod([0,14.6,z-.514],[0,14.6,z+.514],.496,_YELLOW,m=18,cap=True)
            with b.at([0,14.59,z+s*.526],pi*j+pi):
                _button(b,O,.763,.116,"f3a52b",m=10)
                _star(b,[0,0,.125],.653,_RED)
                _face(b,[0,-4.995,0],7.12,1.065,"ツインドラゴン",_YELLOW,"e14f2b",lit=True)
                for i in range(17):
                    for edge in TWO:_button(b,[(i-8)*.425,-4.995+edge*.471,.042],.038,.057,_BONE,NEON,m=6)
            with b.at([0,14.6,s*1.452],group=_MOVE):
                _longboat(b,[_SHIP_A,_SHIP_B][j],["307bd5","19964e"][j])
            # Keep queue decks entirely outside the swept hull.
            b.box([0,.595,s*5.103],[16.92,1.19,2.524],_BLUE,METAL)
            b.box([0,1.201,s*5.103],[16.972,.052,2.543],_SILVER,METAL)
            _fence(b,[-8.412,1.222,s*6.353],[8.412,1.222,s*6.353],_BLUE)
            for i in range(7):
                b.box([-8.59-.299*i,.569-.085*i,s*5.104],[.307,1.129-.17*i,2.11],_BLUE,METAL)
                b.box([-8.613-.299*i,1.144-.17*i,s*5.104],[.304,.034,2.115],_WHITE,METAL)
        b.rod([0,14.6,-3.595],[0,14.6,3.595],.283,_GRIP,m=18)
        _booth(b,[5.886,1.218,5.013],0,"8c745d","4 枚")
        for s in TWO:b.rod([s*7.878,.617,-3.652],[s*7.878,.617,3.652],.237,_GREEN,m=10)
        b.barrier(0,0,23.411,13.351)
        _gate_board(b,[-5.291,0,6.971],"ツインドラゴン",4,c=_BLUE)

def _course(points,interval=.414,bank=.0):
    """Sample by chord length then by arc length. Banking is continuous through
    the join; adjacent girder, running rails and sleepers use the same frame."""
    src=A(points)
    src=np.concatenate([src,src[:1]])
    dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(src,axis=0),axis=1))]
    fit=CubicSpline(dist,src,bc_type="periodic")
    t=np.linspace(0,dist[-1],round(dist[-1]*14)+1)
    lengths=np.r_[0,np.cumsum(np.linalg.norm(np.diff(fit(t),axis=0),axis=1))]
    t=np.interp(np.linspace(0,lengths[-1],round(lengths[-1]/interval),endpoint=False),lengths,t)
    p=fit(t)
    forward=norm(fit(t,1))
    x=norm(np.cross(Y,forward))
    up=norm(np.cross(forward,x))
    roll=np.clip(np.sum(x*fit(t,2),axis=1)*bank,-.697,.697)
    c,s=np.cos(roll)[:,None],np.sin(roll)[:,None]
    return p,x*c-up*s,up*c+x*s,forward


def _loop_tube(b,pts,right,up,r,c,k=METAL,m=8):
    a=np.linspace(0,tau,m+1)[None,:,None]
    n=right[:,None]*np.cos(a)+up[:,None]*np.sin(a)
    xyz=pts[:,None]+r*n
    b.grid(np.concatenate([xyz,xyz[:1]]),c,k,n=np.concatenate([n,n[:1]]))


_PEDAL_PATH=[(48.63,3.11,-48.6),(48.63,3.11,-32.76),(48.77,3.13,-24.29),(52.63,3.28,-13.66),
          (54.32,3.23,-3),(54.4,3.37,12),(56.27,3.22,19.44),(64.12,3.19,21.5),
          (68.59,3.06,14.76),(67.32,3.15,1.85),(63.517,3.442,-11.34),(60.886,2.883,-21.76),
          (59.18,3.148,-37.37),(53.719,3.26,-50.725)]
_KART_PATH=[(7,-72),(5,-84),(16,-94),(22,-102),(34,-111.7),(51,-109.1),(67,-100.3),(73,-86.37),
         (70,-72.4),(61,-65.212),(45,-65.428),(34,-72.046),(24,-78.731),(15,-75.29)]


def _pier_clearance(p):
    """Swept envelopes for the lower train, cycle rail and kart lanes.
    Compare the whole inclined member with each corridor, including the roof
    of a passing pedal cart, before the column shoe is placed.
    """
    ped=_course(_PEDAL_PATH,.186)[0]
    lane=_course([(x,.028,z) for x,z in _KART_PATH],.23)[0]
    return [(ped,1.23,-.62,2.213),(lane,2.867,-.15,1.699),(p,1.426,.13,2.307)]


def _column_layout(q,side,forward,routes):
    foot=q*[1,0,1]
    inclined=q[1]>6.92
    span=min(1.843,.151*q[1]) if inclined else 0.
    peak=q-Y*(.43 if inclined else 0.)
    cross=norm(side*[1,0,1])
    axis=norm(forward*[1,0,1])
    near=[]
    for p,r,lo,hi in routes:
        # Distant segments cannot reach even the widest candidate frame.
        local=p[np.linalg.norm((p-q)*[1,0,1],axis=1)<9.427]
        if len(local):near.append((local,r,lo,hi))

    def passes(a,b):
        steps=np.linspace(a,b,33)
        for p,r,lo,hi in near:
            delta=steps[:,None]-p[None]
            on=(delta[...,1]>lo)&(delta[...,1]<hi)
            if np.any(on&(delta[...,0]**2+delta[...,2]**2<r*r)):return False
        return True

    # First try the standard splay. If a track crosses the foot, extend or
    # stagger the portal and then raise its cross tie above the moving vehicle.
    for push in [0.,.652,-.652,1.132,-1.132,1.891,-1.891,2.833,-2.833]:
        for shift in [0.,.66,-.66,1.32,-1.32,2.114,-2.114]:
            mid=foot+push*axis+shift*cross
            for d in ([span,span+.774,span+1.646,span+2.478,max(.641,span-.791)] if inclined else [0.]):
                bases=[mid+v*d*cross for v in (TWO if inclined else [0])]
                if not all(passes(x,peak) for x in bases):continue
                if not inclined:return bases,peak,None
                for f in [.328,.481,.592,.691,.782,.847]:
                    a,z=[x*(1-f)+peak*f for x in bases]
                    if passes(a,z):return bases,peak,(a,z)
    raise ArithmeticError("No clear arch under "+str(q))


def _coaster(b,points,big=False):
    span=.578 if big else .388
    depth=.449 if big else .282
    ds=.518 if big else .376
    p,right,up,fwd=_course(points,ds,4.24 if big else 1.42)
    n=len(p)
    for s in TWO:
        _loop_tube(b,p+right*s*span,right,up,.067 if big else .046,_RED,m=10)
    _loop_tube(b,p-up*depth,right,up,depth*.468,"b53638",m=12)
    # Each rib is a three-member saddle joining both rails to the tubular spine.
    for j in range(n):
        a=p[j]-right[j]*span
        z=p[j]+right[j]*span
        foot=p[j]-up[j]*depth
        b.beam(a,z,.1 if big else .073,.097 if big else .059,"d8343e",METAL,up=fwd[j])
        if big or j%2==0:
            for side in [a,z]:
                b.rod(side,foot,.051 if big else .036,_RED,m=6)
    piers=[]
    routes=_pier_clearance(p) if big else None
    for j in range(0,n,10 if big else 8):
        q=p[j]-up[j]*depth
        q0=q*[1,0,1]
        r=.195 if big else .104
        dist=np.linalg.norm((p-q)*[1,0,1],axis=1)
        if np.any((dist<span+1.326)&(p[:,1]<q[1]-.311)):continue
        if big and ((32<q[0]<40 and -55<q[2]<-28 and q[1]>5.4) or (18<q[0]<36 and -78<q[2]<-60)):continue
        if big and q[0]<0:continue
        if big and q[2]<-66 and q[0]<45:continue
        bases,peak,tie=_column_layout(q,right[j],fwd[j],routes) if big else ([q0],q,None)
        if tie is not None:
            for base in bases:
                b.box(base+Y*.158,[.922,.316,.922],"bcbbb7",STONE)
                b.rod(base+Y*.316,peak,r*.779,_WHITE,m=10)
                b.rod(base+Y*.316,base+Y*.429,r*1.239,_SILVER,m=9,cap=True)
            b.rod(q-Y*.63,q,r+.028,_SILVER,m=10)
            b.rod(tie[0],tie[1],.068,_WHITE,m=8)
        else:
            q0=bases[0]
            b.box(q0+Y*.089,[.717,.178,.717],"bfbdb0",STONE)
            b.rod(q0,q,r,_WHITE,m=9)
            b.rod(q0+Y*.149,q0+Y*.24,r*1.39,_SILVER,m=8,cap=True)
        b.rod(q-right[j]*span,q+right[j]*span,r*.738,_WHITE,m=8)
        if big and q[0]<34:
            for base in bases:b.barrier(base[0],base[2],1.184,1.184)
        piers.append(q0)
    return p,right,up,fwd,piers


def _dragon_car(b,j):
    # Moulded train, +Z direction. The lead car carries an original carved
    # river dragon, while the other shells share a continuous scalloped stripe.
    shell="229e4d"
    trim="126746"
    for s in TWO:
        for off in [-.319,.319]:
            b.rod([s*.306,.104,off],[s*.451,.104,off],.105,_TYRE,m=13,cap=True)
            b.rod([s*.408,.108,off],[s*.478,.108,off],.061,_SILVER,m=9,cap=True)
        b.rod([s*.319,.142,-.407],[s*.319,.142,.404],.052,"4e575d",m=8)
        b.rod([s*.343,-.044,-.293],[s*.431,-.044,-.293],.061,_TYRE,m=10,cap=True)
    b.box([0,.229,0],[1.119,.182,1.15],trim,GLAZE,bevel=.048)
    b.box([0,.319,0],[1.18,.172,1.156],shell,GLAZE,bevel=.049)
    b.box([0,.429,-.279],[1.07,.264,.532],"e05042",GLAZE,bevel=.073)
    b.box([0,.782,-.497],[1.064,.71,.136],"c72e38",GLAZE,rx(-.112),.056)
    b.ellipsoid([0,1.132,-.54],[.521,.097,.076],"cf3142",GLAZE,16,7)
    b.box([0,.561,.442],[1.098,.474,.271],shell,GLAZE,bevel=.089)
    for sign in TWO:
        b.box([sign*.54,.538,-.323],[.083,.395,.425],shell,GLAZE,bevel=.027)
        b.tube([[sign*.545,.393,-.532],[sign*.541,.743,-.422],[sign*.541,.481,-.197],
                [sign*.541,.425,.13],[sign*.541,.754,.371],[sign*.541,.679,.526]],
               .043,"82be49",GLAZE,8,fac=3,cap=True)
        b.rod([sign*.457,.435,.183],[sign*.457,.885,.041],.028,_SILVER,m=8)
        for jx in range(2):
            b.rod([sign*.55,.475+jx*.095,-.354],[sign*.59,.475+jx*.095,-.354],
                  .043,"f4c830",m=8,cap=True)
    b.rod([-.457,.885,.041],[.457,.885,.041],.037,_GRIP,m=10,cap=True)
    if j==7:
        b.tube([(0,.472,-.442),(0,.593,-.766),(0,.887,-.936),(0,1.063,-.865)],
               [.342,.254,.145,.051],shell,GLAZE,14,fac=3,cap=True)
    if j:return
    b.ellipsoid([0,.553,.658],[.601,.324,.487],shell,GLAZE,22,9)
    b.tube([(0,.551,.606),(0,.814,.819),(0,1.162,.832),(0,1.504,.696),(0,1.768,.741)],
           [.374,.357,.278,.233,.269],shell,GLAZE,16,fac=4)
    b.tube([(0,.662,.871),(0,.943,1.097),(0,1.149,1.058),(0,1.428,.889),(0,1.672,.934)],
           [.204,.197,.173,.119,.104],"f8be4a",GLAZE,16,fac=4)
    for j in range(7):
        y=.71+j*.108
        b.ellipsoid([0,y,1.224-.239*((y-.973)*1.72)**2],[.181,.016,.075],"ba782d",GLAZE,12,6)
    for j in range(8):
        h=.968+j*.12
        z=.53-.166*(h-.968)
        b.ellipsoid([0,h,z],[.052,.113,.119],"ef9340",GLAZE,12,6,rx(-.39))
    b.ellipsoid([0,1.829,.887],[.291,.277,.356],shell,GLAZE,26,13)
    for h,co in [(1.581,shell),(1.645,"a72f37"),(1.763,shell)]:
        b.ellipsoid([0,h,1.164],[.271,.11 if h!=1.645 else .055,.381],co,GLAZE,24,10)
    for s in TWO:
        b.ellipsoid([s*.134,1.819,1.359],[.146,.119,.193],shell,GLAZE,16,9)
        b.ellipsoid([s*.147,1.898,1.452],[.054,.024,.052],trim,METAL,12,6,rx(.438))
        b.ellipsoid([s*.224,1.955,.991],[.079,.116,.109],_WHITE,GLAZE,15,8)
        b.ellipsoid([s*.258,1.967,1.051],[.052,.084,.061],"243246",GLAZE,14,7)
        b.ellipsoid([s*.268,2.006,1.095],[.024,.027,.026],_WHITE,GLAZE,9,5)
        b.tube([[s*.209,2.036,.892],[s*.245,2.086,.809],[s*.29,2.204,.667]],
               [.08,.06,.013],"e5b758",GLAZE,10,fac=4,cap=True)
        b.tube([[s*.181,1.791,1.262],[s*.342,1.739,1.157],[s*.383,1.741,.906],
                [s*.311,1.783,.826]],.021,"f2c657",GLAZE,8,fac=4)
    for x in [-.139,-.043,.043,.139]:
        b.rod([x,1.672,1.482-x*x*3.34],[x,1.618,1.482-x*x*3.34],.021,_WHITE,s=.007,m=7)


def _dragon(b):
    with b.at([-40,0,-70]):
        # The return leg crosses below the helix with over 3m of clearance.
        path=[(-10,1.12,-4),(-10,1.12,-2),(-10,1.12,0),(-10,1.12,2),
              (-10,1.12,4),(-9.2,1.18,7),(-6.7,1.51,9),(-2,2,9),
              (3,2.43,8.66),(7,3.46,6.3),(8,4.1,2.4),(6,4.6,-1.8),
              (1,4.59,-3.2),(-4,4.36,-2.35),(-5.6,4.01,1.03),(-3.8,3.02,4.26),
              (0,2.27,5.12),(3,1.51,3.8),(4,1.31,.63),(4.7,1.18,-4.4),
              (3.1,1.27,-7.56),(-1.4,1.37,-9.29),(-6,1.2,-9.16),(-9.1,1.13,-7.6)]
        bed(b,-1.083,0,21.534,20.446,"bfc3bd",PAVING,y=.031)
        _coaster(b,path)
        for j in range(8):
            with b.at([-10,1.12,3.87-j*1.183]):_dragon_car(b,j)
        # Front boarded lift, electrical cabinets, mirrored safety railing, accessible deck.
        b.box([-12.181,.699,0],[3.004,1.388,13.597],"257999",METAL)
        b.box([-12.181,1.413,0],[3.021,.051,13.614],"c7d2d0",METAL)
        for s in TWO:
            for j in range(6):
                b.box([-12.085,.662,s*(.617+1.086*j)],[3.21,1.175,1.036],
                      _BLUE if j%2 else "2cabc5",METAL)
            b.box([-10.82,1.441,s*3.351],[.117,.009,6.566],_YELLOW)
        for j in range(8):
            b.box([-13.722,.374+.085*j,0],[.014,.041,10.434],_SILVER,METAL)
        _canopy(b,-11.315,4.234,0,4.784,13.72,_YELLOW,(_YELLOW,"7bbdda"),2.25)
        for z in np.linspace(-6.62,6.62,6):
            b.box([-11.315,4.13,z],[4.643,.209,.094],_YELLOW,METAL)
            b.box([-13.478,2.621,z],[.091,2.998,.091],_YELLOW,METAL)
            b.box([-9.122,2.621,z],[.091,2.998,.091],_YELLOW,METAL)
        for s in TWO:
            _fence(b,[-13.543,1.437,s*6.679],[-10.82,1.437,s*6.679],_WHITE)
            _fence(b,[-13.543,1.437,s*6.679],[-13.543,1.437,s*1.041],_WHITE)
        _face(b,[-12.109,3.709,6.867],2.773,.524,"ドラゴンコースター",_GREEN,_BONE,lit=True)
        _face(b,[-13.767,3.921,0],4.812,.686,"ドラゴンコースター",_GREEN,_BONE,-pi/2,True)
        b.barrier(-.787,0,20.811,20.761)
        b.barrier(-10.713,0,.469,13.656)
        for s in TWO:
            b.barrier(-12.142,s*6.796,3.397,.42)
            b.barrier(-13.583,s*3.919,.433,5.844)
        steps(b,[-15.931,0,0],-pi/2,2.044,8,.17981,.281,_BLUE,METAL,True,base=True)
        b.walk(rect(-53.689,-76.786,-50.647,-63.214),1.4385)
        shelter(b,-51.315,-70,4.784,13.72,4.14,wood=False)
        _fence(b,[-10.865,0,10.421],[9.614,0,10.421],_WHITE)
        _fence(b,[-10.865,0,-10.421],[9.614,0,-10.421],_WHITE)
        _fence(b,[9.614,0,-10.421],[9.614,0,10.421],_WHITE)
        for s in TWO:_fence(b,[-10.865,0,s*6.679],[-10.865,0,s*10.421])
        _gate_board(b,[-14.01,0,3.654],"ドラゴンコースター",3,-pi/2)

def _frog(b):
    with b.at([-70,0,-33],pi/2):
        bed(b,0,0,10.88,8.526,"b05e5c",PAVING,.04)
        _square_fence(b,10.726,8.48,"bd2853",1.108,gate=2.39)
        b.barrier(0,0,11.073,8.841)
        for x in [-2.36,0,2.36]:_fence(b,[x,.042,-2.692],[x,.042,-3.957],_WINE,.914,False)
        b.box([0,.159,-.798],[3.85,.251,3.67],"e9c367",METAL,bevel=.058)
        b.box([0,5.791,-.863],[1.29,11.119,1.154],"ffca32",METAL,bevel=.075)
        b.box([0,6.343,-.281],[1.104,9.776,.045],"f3e6bf",METAL)
        b.box([0,11.501,-.808],[1.766,.815,1.607],_YELLOW,METAL,bevel=.059)
        for s in TWO:
            b.box([s*.713,5.879,-.307],[.146,11.008,.188],"cd7142",METAL)
            b.rod([s*.676,.433,-.173],[s*.676,11.487,-.173],.051,_SILVER,m=14)
            b.rod([s*.659,.432,-1.371],[s*.659,11.404,-1.371],.046,_GRIP,m=11)
            for j in range(37):
                _button(b,[s*.713,1.251+j*.264,-.208],.051,.057,_BONE,NEON,7)
            for j in range(16):
                b.box([s*.677,.628+.648*j,-.776],[.082,.068,1.106],_YELLOW,METAL)
        for i,ch in enumerate("FROG JUMPING"):
            if ch!=" ":b.label([0,10.325-.659*i,-.243],.64,.537,ch,"207e69",ts="sans")
        # Pond-leaf crown and a generic ceramic frog finial.
        b.ellipsoid([0,11.975,-.79],[.884,.154,.729],"73b84b",GLAZE,24,9)
        b.ellipsoid([0,12.42,-.79],[.601,.582,.543],"78a939",GLAZE,20,10)
        b.ellipsoid([0,12.318,-.483],[.407,.393,.292],_BONE,GLAZE,20,10)
        b.ellipsoid([0,12.93,-.74],[.676,.381,.608],"8ab83b",GLAZE,18,10)
        for s in TWO:
            b.ellipsoid([s*.406,13.238,-.623],[.23,.245,.24],"78ae3c",GLAZE,14,8)
            b.ellipsoid([s*.406,13.286,-.49],[.173,.193,.144],_BONE,GLAZE,14,8)
            b.ellipsoid([s*.406,13.286,-.364],[.069,.118,.048],_GRIP,GLAZE,14,8)
            b.ellipsoid([s*.511,12.149,-.54],[.325,.193,.44],"73a749",GLAZE,13,7)
        b.tube([(-.314,12.846,-.238),(0,12.802,-.136),(.314,12.846,-.238)],.025,_WINE,GLAZE,7,fac=4)
        with b.at([0,.27,.292],group=_MOVE):
            b.box([0,.55,0],[3.876,.524,.904],"2a9d6f",_FROG,bevel=.108)
            b.box([0,1.173,-.163],[3.861,1.436,.487],"62b441",_FROG,bevel=.098)
            b.box([0,1.923,-.173],[3.997,.17,.66],"77bd3a",_FROG,bevel=.067)
            for x in [-1.47,-.876,-.293,.293,.876,1.47]:
                j=round((x+1.47)/.589)
                b.ellipsoid([x,1.967,-.168],[.379,.116,.377],"77bc48",_FROG,14,6)
                b.box([x,.739,.241],[.517,.179,.566],_WHITE,_FROG,bevel=.049)
                b.box([x,1.229,.043],[.503,.977,.164],"a8e2d2",_FROG,rx(-.104),.057)
                b.box([x,1.176,.116],[.443,.837,.119],"28a9a5",_FROG,rx(-.104),.053)
                b.ellipsoid([x,.59,.265],[.256,.291,.251],_RIDE[j],_FROG,14,7)
                b.box([x,.946,.358],[.397,.095,.19],"ab203d",_FROG,bevel=.036)
                for s in TWO:
                    b.rod([x+s*.216,.764,.117],[x+s*.216,.95,.392],.023,_SILVER,_FROG,m=7)
                    b.ellipsoid([x+s*.105,1.816,.082],[.068,.089,.064],_WHITE,_FROG,9,6)
                    b.ellipsoid([x+s*.105,1.826,.137],[.036,.054,.026],_GRIP,_FROG,8,5)
                _star(b,[x,1.347,.174],.106,_BONE,_FROG)
            b.rod([-1.895,.932,.421],[1.895,.932,.421],.053,_WINE,_FROG,m=10,cap=True)
            for x in [-.69,.69]:
                b.box([x,1.161,-.446],[.231,1.118,.291],_SILVER,_FROG)
        _booth(b,[-4.659,0,3.726],0,"e8883e")
        _gate_board(b,[1.722,0,4.63],"フロッグジャンピング",3)
        _face(b,[-1.717,.852,4.293],.892,.291,"入 口",_WINE,_WHITE)


def _helicopters(b):
    with b.at([-50,0,-49]):
        _round_fence(b,7.617)
        _disc(b,O,7.581,.112,"9e9283",PAVING,64)
        b.lathe(O,[(.126,2.852),(.267,2.815),(.785,1.841),(.884,1.257),
                   (1.126,1.169),(1.243,1.003),(3.188,.953),(3.237,.599)],_NAVY,METAL,m=32)
        with b.at(O,group=_MOVE):
            b.lathe(O,[(.948,1.279),(1.519,1.176),(2.191,.739),(2.416,.508),
                       (2.791,.482),(3.428,.991),(3.576,1.021),(3.62,0)],_RED,_HELI,m=32)
            b.lathe(O,[(3.367,.984),(3.53,1.055),(3.675,1.043),(3.69,0)],_YELLOW,_HELI,m=32)
            for a in _circle(20):
                b.ellipsoid([1.042*sin(a),3.547,1.042*cos(a)],[.077,.077,.077],_NAVY,_HELI,8,5)
            for j,a in enumerate(_circle(8)):
                c=(_AQUA,_PINK,_BLUE,_YELLOW,_GREEN,_ORANGE,_RED,_PURPLE)[j]
                y=1.859+.614*sin(a*3+.371)
                with b.at(O,a):
                    b.box([0,1.864,.884],[.321,1.123,.487],_WHITE,_HELI,rx(-.44),.037)
                    b.rod([0,1.592,1.024],[0,y-.218,5.495],.142,_SILVER,_HELI,m=12)
                    b.rod([0,1.759,1.014],[0,y-.116,5.357],.069,_WHITE,_HELI,m=10)
                    b.rod([0,1.116,1.167],[0,y-.304,4.851],.064,_GRIP,_HELI,m=10)
                    b.rod([0,1.11,1.156],[0,(y-.307)*.5+.549,2.956],.086,_SILVER,_HELI,m=9)
                    with b.at([0,y,5.6],pi/2):
                        b.ellipsoid([0,.147,.106],[.673,.61,.811],c,_HELI,20,10)
                        b.ellipsoid([0,.526,.208],[.639,.656,.783],c,_HELI,20,12)
                        b.ellipsoid([0,.611,.372],[.608,.536,.687],"48687b",_HELI,20,11)
                        b.ellipsoid([0,.128,.428],[.667,.303,.679],c,_HELI,18,9)
                        b.box([0,.172,.991],[.603,.109,.097],_BONE,_HELI,bevel=.038)
                        for s in TWO:
                            b.tube([(s*.527,.282,.496),(s*.451,.673,.676),(s*.326,1.045,.539)],
                                   .029,c,_HELI,7,fac=3)
                            b.box([s*.577,.522,-.076],[.062,.683,.525],"3a4756",_HELI,bevel=.025)
                            b.box([s*.623,.148,-.077],[.052,.208,.58],c,_HELI,bevel=.021)
                            b.rod([s*.367,-.417,-.61],[s*.367,-.417,.783],.043,_SILVER,_HELI,m=9)
                            for z in [-.357,.518]:
                                b.rod([s*.367,-.417,z],[s*.271,-.129,z],.035,_GRIP,_HELI,m=8)
                        b.rod([0,.359,-.357],[0,.737,-1.649],.28,c,_HELI,s=.097,m=12)
                        b.box([0,.941,-1.494],[.094,.746,.314],c,_HELI,rx(-.234),.029)
                        b.rod([-.158,.951,-1.607],[.182,.951,-1.607],.074,_GRIP,_HELI,m=8)
                        b.box([.147,.967,-1.615],[.034,.789,.073],_BONE,_HELI,rx(.695))
                        b.rod([0,1.077,0],[0,1.428,0],.055,_GRIP,_HELI,m=10)
                        b.box([0,1.426,0],[.127,.047,1.683],c,_HELI,rad(59))
                        b.box([0,1.426,0],[.127,.047,1.683],_BONE,_HELI,rad(-31))
                        b.ellipsoid([0,1.457,0],[.129,.084,.129],_RED,_HELI,11,6)
        _face(b,[0,.698,7.653],1.859,.348,"ヘリコプター",_WHITE,_RED)


def _swinger(b):
    with b.at([-38,0,-14]):
        _round_fence(b,8.284)
        _disc(b,O,8.273,.091,"b6a487",PAVING,64)
        b.lathe(O,[(.084,1.99),(.235,1.98),(.362,1.363),(1.438,1.072),
                   (4.367,1.069),(5.116,1.348),(6.322,1.36)],_BONE,METAL,m=36)
        for a in _circle(16):
            with b.at(O,a):
                b.box([0,2.622,1.083],[.157,4.696,.134],_RED,METAL)
                b.box([0,4.674,1.246],[.158,.723,.123],_BLUE,METAL)
        for r,y in [(1.303,4.496),(1.432,5.162),(1.387,6.029)]:
            hoop(b,r,y,.091,_BLUE)
        with b.at(O,group=_MOVE):
            for j,a in enumerate(_circle(24)):
                q=j%2
                with b.at(O,a):
                    r=5.416
                    u=np.linspace(-pi/24,pi/24,5)
                    base=np.stack([np.sin(u),np.zeros(5),np.cos(u)],axis=1)
                    b.grid([base*r+Y*6.741,base*1.16+Y*7.523,base*.023+Y*7.839],
                           [_YELLOW,_RED][q],_CHAIRS)
                    b.grid([base*1.18+Y*6.247,base*r+Y*6.729],[_RED,"f3c663"][q],_CHAIRS)
                    b.grid([base*r+Y*6.726,
                            base*r+Y*(7.256+np.cos(u*24)*.141)[:,None]],_BONE,_CHAIRS)
                    b.box([0,6.953,r],[.917,.318,.082],_BLUE,_CHAIRS,bevel=.037)
                    for x in [-.556,.556]:
                        b.rod([x,6.674,r-.051],[x,7.278,r-.051],.046,_RED,_CHAIRS,m=8)
                        _star(b,[x,7.281,r],.116,_YELLOW,_CHAIRS)
                    b.rod([0,6.399,1.134],[0,6.724,r],.055,_RED,_CHAIRS,m=7)
                    for u0 in np.arange(1.457,5.448,.399):
                        b.ellipsoid([0,6.266+u0*.075,u0],[.047,.062,.047],_BONE,_CHAIRS,6,4)
                    zz=5.648-.824*q
                    yy=1.252+.084*q
                    for s in TWO:
                        b.rod([s*.142,6.664,zz-.48],[s*.294,yy+.373,zz],.012,_GRIP,_CHAIRS,m=5)
                        b.rod([s*.294,yy+.373,zz],[s*.292,yy,zz+.211],.014,_SILVER,_CHAIRS,m=6)
                        b.rod([s*.294,yy+.373,zz],[s*.292,yy,zz-.209],.014,_SILVER,_CHAIRS,m=6)
                    c=(_AQUA,_YELLOW,_RED,_BLUE,_GREEN,_PINK)[j%6]
                    b.box([0,yy,zz],[.504,.097,.538],c,_CHAIRS,bevel=.028)
                    b.box([-.219,yy+.217,zz],[.087,.509,.544],c,_CHAIRS,rz(.105),.031)
                    b.rod([.177,yy+.199,zz-.282],[.177,yy+.199,zz+.282],.017,_SILVER,_CHAIRS,m=7)
                    for s in TWO:
                        b.box([-.031,yy+.117,zz+s*.255],[.454,.234,.047],c,_CHAIRS,bevel=.017)
                        _star(b,[-.036,yy+.128,zz+s*.282],.095,_BONE,_CHAIRS)
            for r,y in [(5.403,6.734),(4.557,6.63),(1.078,7.543)]:
                b.ring([0,y,0],r,.074,_BLUE,_CHAIRS,72,6)
            b.lathe(O,[(7.657,.636),(7.898,.329),(8.449,.166),(8.66,.014)],_RED,_CHAIRS,m=16)
        _face(b,[-.02,.638,8.322],2.219,.329,"ファミリースインガー",_RED,_WHITE)

def _vending(b,p,a=0,ink=_NAVY):
    with b.at(p,a):
        b.box([0,.927,0],[1.063,1.79,.741],ink,METAL,bevel=.039)
        b.box([0,1.246,.366],[.974,.946,.063],_BONE,MILK,bevel=.023)
        for j in range(3):
            y=.894+j*.262
            b.box([0,y-.016,.409],[.927,.043,.137],_SILVER,METAL)
            for k in range(10):
                x=(k-4.5)*.0891
                c=_RIDE[(j*4+k//2)%8]
                b.lathe([x,y,.427],[(0,.031),(.014,.034),(.117,.034),(.139,.024),(.152,.024)],c,GLAZE,m=9)
                _disc(b,[x,y+.152,.427],.022,.008,_WHITE,m=8)
                _disc(b,[x,y+.046,.427],.0347,.026,_BONE,m=9)
                _button(b,[x,y-.031,.482],.013,.007,_BLUE if j!=2 else _RED,NEON,m=8)
        b.box([0,1.261,.487],[.958,.863,.009],"b8ddec",GLASS)
        b.box([.316,.584,.389],[.311,.286,.051],_TYRE,METAL,bevel=.012)
        _button(b,[.357,.654,.42],.047,.013,_SILVER)
        b.box([.356,.663,.437],[.041,.008,.011],_TYRE)
        b.box([.317,.502,.42],[.242,.04,.019],_GRIP,METAL)
        b.label([-.2,.562,.377],.467,.122,"DRINK",_WHITE,ts="sans")
        b.box([0,.267,.378],[.783,.197,.047],_TYRE,METAL,bevel=.017)
        b.box([0,.285,.405],[.73,.116,.012],_GRIP,METAL)
        b.label([0,.288,.416],.331,.054,"取出口",_BONE,ts="sans")
        for x in [-.425,.425]:b.box([x,.052,0],[.098,.104,.815],_GRIP,METAL)
        b.barrier(0,.041,1.346,1.101)


def _ridge(b,width,depth,eaves,rise,color=_RED,trim=_BONE,step=.19):
    for s in TWO:
        p=V(0,eaves+rise,0)
        q=V(s*width/2,eaves,0)
        r=(q-p)
        b.beam(p,q,.124,depth,color,METAL)
        for off in TWO:
            b.beam(p+[0,0,off*depth/2],q+[0,0,off*depth/2],.183,.092,trim,METAL)
        for u in np.linspace(0,1,max(3,round(np.linalg.norm(r)/step))):
            t=p+u*r+norm(V(s*rise,width/2,0))*.063
            b.rod(t-[0,0,depth/2],t+[0,0,depth/2],.018,C(color)*.904,m=6)
        b.box([q[0],eaves-.081,0],[.094,.196,depth+.069],trim,METAL)
    b.rod([0,eaves+rise,-depth/2],[0,eaves+rise,depth/2],.088,C(color)*.942,m=12,cap=True)


def _bench(b,p,a=0,color="976138",wood=True):
    with b.at(p,a):
        for s in TWO:
            b.box([s*.696,.194,0],[.149,.388,.441],_SILVER,METAL,bevel=.013)
            b.box([s*.696,.36,0],[.159,.074,.533],_GRIP,METAL)
        for i in range(5):
            b.box([0,.414,(i-2)*.108],[1.914,.054,.103],C(color)*U(.924,1.046),WOOD if wood else METAL,bevel=.009)
            for s in TWO:_disc(b,[s*.696,.441,(i-2)*.108],.012,.003,_SILVER,m=7)
        b.barrier(0,0,2.173,.823)


def _ticket(b):
    with b.at([-16,0,-49],-pi/2):
        b.box([0,1.391,0],[6.587,2.779,7.273],"ce5345",METAL)
        for s in TWO:
            for j in range(17):
                b.box([s*3.298,.079+j*.158,0],[.039,.153,7.319],C("bd4737")*U(.966,1.073),METAL)
            b.box([s*3.301,1.496,-2.442],[.049,1.449,1.672],_WHITE,METAL)
            b.box([s*3.342,1.493,-2.441],[.033,1.29,1.48],_WINDOW,WINDOW)
            b.grid([[[-3.281,2.746,s*3.642],[3.281,2.746,s*3.642]],
                    [[0,6.473,s*3.642],[.001,6.473,s*3.642]]],_BONE,METAL,n=s*Z)
            b.box([0,2.748,s*4.376],[7.688,.22,1.699],_BONE,METAL)
            for x in [-3.573,0,3.573]:
                b.rod([x,0,s*5.117],[x,2.698,s*5.117],.044,_WHITE,m=10)
                b.rod([x,0,s*5.117],[x,.116,s*5.117],.089,_SILVER,m=9,cap=True)
            for x in [-2.12,2.12]:litbar(b,x,2.607,s*4.387,.14,.966)
        _ridge(b,7.343,8.133,2.82,3.676,"dd4232")
        for x in np.arange(-2.916,2.96,.184):
            h=3.26-abs(x)*.987
            b.box([x,2.917+h/2,3.659],[.021,h,.023],_WHITE,METAL)
        b.box([0,2.812,5.206],[7.714,.319,.137],_BONE,METAL)
        for j in range(26):
            b.box([(j-12.5)*.294,2.807,5.284],[.292,.293,.026],[_YELLOW,"f7d765"][j%2],METAL)
        b.box([0,3.65,3.766],[3.804,1.347,.129],_WHITE,METAL,bevel=.049)
        b.label([0,3.99,3.841],2.109,.442,"中央","d52e28",ts="sans",glow=True)
        b.label([0,3.42,3.842],3.329,.466,"チケット売場","b62f2b",ts="sans",glow=True)
        _star(b,[-1.52,3.98,3.842],.247,_YELLOW)
        _star(b,[1.52,3.98,3.842],.247,_AQUA)
        b.label([0,2.804,5.311],3.065,.217,"のりもの券 ・ 回数券",_WINE,ts="sans")
        b.box([0,1.277,3.684],[4.088,2.547,.145],"f6ecdf",METAL)
        for j in range(7):b.box([0,.074+.112*j,3.76],[4.065,.105,.025],_WHITE,METAL)
        over(b,[0,.981,3.958],4.18,.56,_GRIP,METAL)
        for s in TWO:
            x=s*.999
            b.box([x,1.46,3.781],[1.872,1.027,.062],"455060",METAL)
            b.box([x,1.456,3.817],[1.78,.953,.022],"67787c",WINDOW)
            for u in [-.55,.55]:b.box([x+u,1.465,3.844],[.033,.995,.03],_SILVER,METAL)
            b.box([x,1.041,3.892],[.609,.117,.309],_TYRE,METAL,bevel=.021)
            b.box([x,1.087,3.92],[.472,.041,.223],"899fa4",METAL)
            for side in TWO:
                _button(b,[x+side*.659,1.392,3.876],.088,.014,_SILVER,m=12)
                for a in _circle(8):_button(b,[x+side*.659+.043*cos(a),1.392+.043*sin(a),3.89],.009,.004,_TYRE,m=6)
            _face(b,[x,1.795,3.866],1.478,.197,"のりもの券" if s<0 else "回 数 券",_RED,_WHITE)
            b.light([x,2.112,4.227],3.5,"f2d8ad",.383)
        b.box([0,2.214,3.778],[4.046,.441,.048],_BONE,METAL)
        b.label([0,2.223,3.81],3.642,.296,"手取フィッシュランド",_WINE,ts="sans")
        _vending(b,[-2.685,0,4.049],0,_NAVY)
        _vending(b,[2.685,0,4.049],0,_RED)
        b.barrier(0,.165,6.905,7.988)
        for x in [-3.574,0,3.574]:
            for s in TWO:b.barrier(x,s*5.118,.396,.396)
        b.roof(-16,-49,10.465,7.573)
        shelter(b,-20.357,-49,1.619,7.373,2.657,wood=False)
        for j in range(4):
            _bench(b,[3.931,0,-2.996+2.033*j],pi/2,"53837a",False)
        # Freestanding sign with a geometric miniature of the park.
        with b.at([-3.789,0,3.041],-pi/2):
            for x in [-.911,.911]:b.rod([x,0,0],[x,2.126,0],.048,_BLUE,m=10)
            b.box([0,1.421,0],[2.177,1.536,.153],_GREEN,METAL,bevel=.037)
            b.box([0,1.309,.08],[2.086,1.213,.026],"f0dfad")
            b.label([0,2.039,.085],1.819,.175,"園 内 ご 案 内",_WHITE,ts="sans")
            for x,y,w,d,t,c in [(-.404,1.665,.394,.195,"つりぼり",_BLUE),(.64,1.674,.435,.284,"観覧車",_RED),
                    (-.745,1.184,.461,.245,"不思議な家",_PURPLE),(-.305,1.356,.384,.224,"コースター",_GREEN),
                    (.146,1.188,.389,.23,"切符売場",_RED),(.33,.859,1.298,.211,"ゲームコーナー",_NAVY)]:
                b.box([x,y,.097],[w,d,.014],c)
                b.label([x,y,.11],w*.884,d*.448,t,_WHITE,ts="sans")
            b.barrier(0,0,2.477,.416)


def _compact(b,p,c,a=0,ears=False):
    with b.at(p,a):
        for s in TWO:
            for z in [-.429,.471]:
                b.rod([s*.324,.173,z],[s*.466,.173,z],.168,_TYRE,m=12,cap=True)
                b.rod([s*.444,.173,z],[s*.474,.173,z],.084,_SILVER,m=10,cap=True)
        b.box([0,.206,0],[.995,.134,1.64],_GRIP,METAL,bevel=.054)
        b.box([0,.396,0],[.899,.31,1.504],c,GLAZE,bevel=.117)
        b.box([0,.534,-.349],[.806,.073,.521],_YELLOW,GLAZE,bevel=.021)
        b.box([0,.732,-.604],[.83,.448,.092],c,GLAZE,rx(-.191),.031)
        b.ellipsoid([0,.607,.496],[.466,.324,.411],c,GLAZE,18,10)
        b.rod([0,.564,.22],[0,.776,.045],.035,_GRIP,m=8)
        b.ring([0,.773,.046],.159,.019,_TYRE,METAL,20,6,rx(-.597))
        for s in TWO:
            b.ellipsoid([s*.394,.534,-.264],[.073,.168,.441],c,GLAZE,13,8)
            _button(b,[s*.256,.518,.73],.067,.074,_BONE,NEON)
            if ears:
                b.ellipsoid([s*.197,.988,.526],[.142,.302,.084],c,GLAZE,15,9,rz(-s*.368))
                b.ellipsoid([s*.197,.988,.566],[.102,.243,.064],_BONE,GLAZE,13,8,rz(-s*.368))
        for k in [-1,0,1]:b.box([0,.326+k*.034,.763],[.358,.016,.039],_GRIP,METAL)
        for s in TWO:
            b.ellipsoid([s*.281,.532,.793],[.082,.072,.056],_BONE,NEON,12,7)
            b.ellipsoid([s*.231,.618,.834],[.069,.062,.044],_YELLOW,GLAZE,12,7)
            b.box([s*.452,.391,-.114],[.018,.051,.623],_BONE,METAL)
            _button(b,[s*.278,.433,-.764],.056,.038,_RED,NEON)
        _star(b,[0,.729,.888],.068,_BONE)
        b.barrier(0,.046,1.354,2.079)


def _plaza(b):
    for j,(x,z,c,ang) in enumerate([(-26,-55,_PINK,-.37),(-23.54,-55.32,_AQUA,.32),(-28.637,-55.54,_YELLOW,-.771)]):
        _compact(b,[x,0,z],c,ang,j==0)
    _face(b,[-26,1.616,-57.371],2.722,.552,"ミニカー広場",_BLUE,_BONE)
    for x in [-27.159,-24.841]:
        b.rod([x,0,-57.381],[x,1.756,-57.381],.031,_BLUE,m=8)
        b.barrier(x,-57.381,.364,.364)
    for x,z in [(-53,-28),(-55.47,-28),(-57.94,-28),(16,-38),(28,-38)]:
        _bench(b,[x,0,z],pi,_BLUE,False)
    _ticket(b)

def _clockface(b,p,r,a):
    with b.at(p,rz(a)):
        _button(b,O,r,.096,"994b44",m=40)
        _button(b,[0,0,.096],r*.882,.022,_BONE,m=40)
        for j,t in enumerate(_circle(12)):
            with b.at(O,rz(t)):
                b.box([0,r*.718,.12],[r*.039,r*(.229 if not j%3 else .105),.011],_GRIP,METAL)
        for u,v in [(1.056,.412),(-.763,.672)]:
            with b.at(O,rz(u)):b.box([0,r*v*.5,.139],[.032,r*v,.017],_NAVY,METAL)
        _button(b,[0,0,.142],r*.085,.018,_RED,m=12)


def _mirror(b,p,w,h,a,twist=0,style=0):
    with b.at(p,rot(a)@rz(twist)):
        for s in TWO:
            b.box([0,s*h/2,0],[w+.09,.078,.139],"774637",WOOD)
            b.box([s*w/2,0,0],[.079,h,.137],"bd8f4f",METAL)
        # Bent sheet metal. Warp the normal field along with its silhouette.
        x,y=np.meshgrid(np.linspace(-w/2,w/2,22),np.linspace(-h/2,h/2,32))
        z=.042+.062*np.sin(x*2.7+y*3.6+style)+.018*np.cos(y*6.71+style)
        p=np.stack([x,y,z],-1)
        b.grid(p,"b9c4cd",MIRROR,n=-normal_grid(p))


def _castle_gate(b):
    for x in [-4.531,4.531]:
        b.box([x,1.302,4.634],[.173,2.605,.486],"c9a877",METAL)
    with b.at([-.01,0,4.84]):
        for x in [-2.846,2.846]:
            b.rod([x,.017,1.408],[x,3.227,1.408],.11,_YELLOW,m=15)
            _disc(b,[x,0,1.408],.183,.11,"e5a635",m=16)
        b.box([0,3.124,.724],[8.462,.216,1.853],_BONE,METAL)
        for j in range(4):
            b.box([0,3.236+j*.158,1.587+j*.045],[8.295+.136*j,.153,.345],"e7b932",METAL)
        for side,txt in [(-1,"MYSTERY"),(1,"ZONE")]:
            with b.at([side*1.156,3.611,2.012],rz(-side*.21)):
                b.box(O,[2.071,.686,.142],"cf4774",METAL,bevel=.021)
                b.label([0,0,.078],1.921,.529,txt,_BONE,ts="sans",glow=True)
        for x in [-2.12,2.12]:
            b.box([x,4.486,-.233],[1.185,.778,.111],_GRIP,METAL,bevel=.033)
            for t in TWO:
                for s in TWO:
                    b.box([x+t*.259,4.486+s*.16,-.165],[.471,.267,.058],"718999",WINDOW)
        b.box([0,4.471,-.197],[2.742,.978,.169],"293049",WINDOW,bevel=.044)
        for x in [-1.233,1.233]:
            b.box([x,4.683,-.093],[.09,.696,.102],_GRIP,METAL)
        for x in [-4.921,4.921]:
            b.lathe([x,0,-.32],[(0,.851),(.238,.751),(3.956,.751),(4.16,.842),(4.286,.894)],_WHITE,METAL,m=26)
            b.lathe([x,0,-.32],[(4.266,.939),(4.384,.938),(5.876,.041)],"a84237",ROOF,m=24)
            for a in [-.763,0,.763]:
                with b.at([x,3.489,-.32],a):
                    b.box([0,0,.738],[.327,1.063,.052],"323446",WINDOW,bevel=.024)
                    b.ellipsoid([0,.521,.736],[.166,.198,.041],"323446",WINDOW,12,7)
        b.box([0,1.429,-.132],[1.989,2.758,.242],"5f6289",METAL)
        for i in range(19):
            u=i/19
            with b.at([0,1.49,.017+i*.003],rz(u*.842)):
                w=1.48-1.39*u
                for s in TWO:
                    b.box([s*w*.5,0,0],[.031,w,.012],_BONE if i%2 else "8baece",METAL)
                    b.box([0,s*w*.5,0],[w,.031,.012],_BONE if i%2 else "8baece",METAL)
        for side in TWO:
            _face(b,[side*1.928,2.45,.011],1.326,.298,"入 口" if side<0 else "出 口",_WHITE,_WINE)
            b.box([side*1.936,.012,.174],[1.506,.026,1.06],_GREEN if side<0 else _RED,PAVING)
            litbar(b,side*1.928,3.004,.732,.134,.922)
        b.light([0,2.981,1.13],4.274,"f5dab1",.327)


def _crooked_gate(b):
    for s in TWO:
        x=s*4.925
        for t in TWO:
            b.box([x+t*1.021,1.312,4.618],[.173,2.627,.459],"b6753c",METAL,rz(.102),.024)
        b.box([x,2.69,4.942],[2.81,.221,1.079],"e4a457",METAL,rx(.181))
        _face(b,[x,2.648,5.491],1.526,.25,"入 口" if s<0 else "出 口",_WHITE,_WINE)
        b.box([x,.013,5.212],[1.891,.024,1.47],"609788",PAVING)
    b.box([0,4.408,4.915],[15.916,.168,1.592],"dedccd",METAL)
    for j,x in enumerate([-6.335,-2.947,0,2.947,6.335]):
        litbar(b,x,4.245,4.948,.965,.14)
    with b.at([0,3.247,4.615],rz(.108)):
        b.label([0,0,0],5.851,.973,"不思議な家","b33e55",ts="sans",glow=True)
        b.label([-.053,.054,-.009],5.855,.977,"不思議な家","e79b99",ts="sans")
    for j,x in enumerate([-2.777,.011,2.788]):
        _mirror(b,[x,1.326,4.764],1.427,2.219,-.117+j*.109,(-.085,.163,-.169)[j],j)
        b.barrier(x,4.835,1.977,.582)
    _clockface(b,[-5.225,3.506,4.577],.561,.304)
    _clockface(b,[5.718,3.518,4.577],.494,-.241)
    with b.at([1.562,1.283,4.619],rz(.391)):
        for s in TWO:
            b.box([s*.358,0,0],[.061,1.034,.072],"99aecd",METAL)
            b.box([0,s*.517,0],[.783,.061,.072],"99aecd",METAL)
        for turn in [.27,-.27]:b.box(O,[.049,1.013,.048],"9fa6bd",METAL,rz(turn))
    for x in [-5.11,5.11]:
        b.lathe([x,0,1.654],[(4.216,.659),(5.643,.623),(5.691,.81)],_YELLOW,METAL,m=21)
        b.lathe([x,0,1.654],[(5.643,.792),(5.836,.758),(7.073,.041)],_RED,ROOF,m=21)


def _illusion_interior(b,spooky):
    # The traversable floor stays level. The portals, trim, clock and painted
    # perspective grid lean, preserving the tilted-room optical illusion.
    c="343153" if spooky else "8e5240"
    accent="c59755" if spooky else "926652"
    for j in range(17):
        for k in range(10):
            x=(j-8)*.823
            z=(k-4.5)*.834
            def q(dx,dz):
                u,v=x+dx,z+dz
                return [u+.355*sin(.489*v+u*.104),.012,v+.113*sin(u*.824)]
            cc=(["382c47","5e4a62"] if spooky else ["f0dec4","578694"])[(j+k)%2]
            b.grid([[q(-.4115,-.417),q(.4115,-.417)],[q(-.4115,.417),q(.4115,.417)]],cc,GLAZE,n=Y)
    b.box([0,3.46,0],[15,.096,8.881],"252439" if spooky else "cda978",METAL)
    for s in TWO:
        b.box([s*7.229,1.738,0],[.217,3.452,8.76],c,WOOD)
        for j in range(4):
            with b.at([s*7.094,1.755,-3.086+2.036*j],-s*pi/2):
                _mirror(b,[0,0,.142],1.505,2.27,0,.092*sin(j*2),j)
        b.box([s*5.196,1.744,-4.293],[4.48,3.466,.143],c,WOOD)
    b.box([0,1.744,-4.293],[6.153,3.466,.143],c,WOOD)
    for j in range(6):
        x=-5.647+j*2.282
        with b.at([x,1.692,-4.108],rz(.228*cos(j*1.294))):
            if j%2==0:
                _clockface(b,[0,0,.094],.688,j*.813)
            else:
                _mirror(b,[0,0,.112],1.122,2.109,0,-.034,j)
    for j in range(7):
        x=(j-3)*1.829
        if spooky and abs(j-3)==1:x*=1.438
        a=.134*cos(.71*j)
        with b.at([x,1.474,0],rx(a)):
            for s in TWO:
                b.box([0,.11,s*1.908],[.141,3.863,.154],accent,WOOD)
                b.box([0,.116,s*2.016],[.113,3.611,.065],"e3b974",BRASS)
                b.beam([0,.641,s*1.924],[0,1.394,s*1.171],.118,.124,accent,WOOD)
                b.barrier(0,s*1.941,.477,.784)
            b.box([0,1.46,0],[.177,.193,3.921],accent,WOOD)
        if j%2==0:
            b.rod([x,3.448,0],[x,2.769,0],.022,_GRIP,m=8)
            b.lathe([x,2.603,0],[(0,.258),(.161,.248),(.237,.113)],accent,METAL,m=14)
            _disc(b,[x,2.553,0],.187,.077,"ffe9b9",MILK,m=14)
            b.light([x,2.494,0],3.461,"c5a2ff" if spooky else "ffdc95",.477 if spooky else .729)
    for s in TWO:
        # Low dividers return the guest from a front door into the central hall.
        u=1.931 if spooky else 4.925
        b.box([s*(u-1.148),1.647,3.126],[.14,3.294,2.289],c,WOOD)
        b.barrier(s*(u-1.148),3.146,.487,2.531)
    if not spooky:
        with b.at([0,0,-3.677],.191):
            b.box([0,.737,0],[2.735,.114,.732],_BONE,WOOD,rz(.151),.012)
            for s in TWO:
                for t in TWO:
                    b.box([s*1.192,.382+.091*s,t*.29],[.077,.765+.182*s,.085],accent,WOOD)
            for i in range(5):
                x=(i-2)*.41
                with b.at([x,.806+.151*x,0],rz(.151)):
                    b.lathe(O,[(0,.066),(.023,.083),(.162,.112),(.17,.092),(.04,.073)],_RIDE[i],GLAZE,m=15)
                    b.ring([.116,.097,0],.051,.011,_RIDE[i],GLAZE,14,6,rx(pi/2))
            b.barrier(0,0,3.128,1.116)


def _illusions(b):
    for spooky,z in [(False,-15),(True,3.5)]:
        with b.at([-69.961,0,z],pi/2):
            door=1.937 if spooky else 4.925
            w=7.734
            b.box([0,2.254,-4.46],[2*w,4.536,.186],"e6e3d8",METAL)
            b.box([0,4.517,0],[2*w+.291,.198,9.569],"a6b5b4",ROOF)
            b.barrier(0,-4.415,2*w+.315,.51)
            for side in TWO:
                b.box([side*w,2.237,0],[.146,4.488,9.046],"d7d7cc",METAL)
                b.barrier(side*7.405,0,.974,9.527)
            for x1,x2 in [(-w,-door-.961),(-door+.961,door-.961),(door+.961,w)]:
                mid=(x1+x2)/2
                b.box([mid,2.242,4.435],[x2-x1,4.482,.204],"f2eddb",METAL)
                for j in range(23):
                    b.box([mid,.09+.193*j,4.549],[x2-x1,.187,.019],C("eeeae2")*U(.954,1.012),METAL)
                b.barrier(mid,4.46,x2-x1+.452,.58)
            for side in TWO:
                b.box([side*door,3.469,4.414],[1.926,2.023,.211],"eeeae2",METAL)
            if spooky:_castle_gate(b)
            else:_crooked_gate(b)
            _illusion_interior(b,spooky)
            shelter(b,-69.961,z,9.114,15.415,4.323,wood=False)
            b.roof(-64.694,z,1.681,14.976)
    # Striped gable of the neighbouring surprise house.
    with b.at([-69.517,0,-46.314],pi/2):
        b.box([0,1.81,0],[9.751,3.617,9.476],"efe4bf",METAL)
        b.grid([[[-4.878,3.58,4.748],[4.878,3.58,4.748]],
                [[0,5.537,4.748],[.001,5.537,4.748]]],_BONE,METAL,n=Z)
        _ridge(b,10.409,10.013,3.366,2.207,"c83e4a")
        for j in range(5):
            for s in TWO:
                b.beam([0,5.659,-4.095+2.007*j],[s*5.217,3.452,-4.095+2.007*j],.037,.987,_YELLOW,METAL)
        b.box([0,1.236,4.741],[2.582,2.472,.166],_BLUE,METAL)
        for side in TWO:
            b.box([side*.617,1.234,4.859],[1.166,2.317,.088],"315782",WINDOW)
            b.rod([side*.091,.877,4.933],[side*.091,1.418,4.933],.029,_BONE,m=8)
            _star(b,[side*2.91,2.698,4.79],.738,_ORANGE)
        _face(b,[0,3.308,4.866],5.675,.854,"ビックリ HOUSE",_WHITE,_RED)
        b.barrier(0,0,10.114,10.09)

def _claw(b,p,a,j):
    c=(_RED,_AQUA,_PINK,_YELLOW)[j%4]
    with b.at(p,a):
        b.box([0,.419,0],[1.439,.819,1.086],_BONE,METAL,bevel=.049)
        b.box([0,.362,.54],[1.331,.634,.026],c,GLAZE,bevel=.013)
        b.box([0,.373,.569],[1.237,.539,.037],_WHITE,METAL,bevel=.017)
        b.box([-.254,.373,.591],[.578,.332,.041],_GRIP,METAL,bevel=.018)
        b.box([-.254,.393,.616],[.519,.256,.012],"6e8394",WINDOW)
        b.label([-.254,.387,.629],.343,.066,"PRIZE",_BONE,ts="sans")
        b.box([.337,.389,.606],[.202,.34,.039],_SILVER,METAL)
        _td_coin_mechanism(b,[.341,.387,.634])
        b.box([0,1.404,-.507],[1.398,1.296,.046],"c7a9b4",MIRROR)
        b.box([0,1.39,.526],[1.404,1.146,.018],"d7ece9",GLASS)
        for s in TWO:
            b.box([s*.699,1.407,0],[.014,1.183,1.05],"d7ece9",GLASS)
            for t in TWO:
                b.box([s*.687,1.431,t*.514],[.074,1.239,.072],_WHITE,METAL)
                b.box([s*.678,1.45,t*.553],[.027,1.06,.014],c,NEON)
            b.box([s*.477,1.934,0],[.042,.049,1.071],_SILVER,METAL)
        b.box([0,1.933,.071],[1.126,.071,.086],_SILVER,METAL)
        dx=.211*sin(j*2.814)
        b.rod([dx,1.774,.073],[dx,1.93,.073],.014,_GRIP,m=7)
        b.lathe([dx,1.631,.073],[(0,.062),(.051,.11),(.142,.114),(.171,.063)],c,GLAZE,m=13)
        for q in _circle(3):
            with b.at([dx,1.66,.073],q):
                b.tube([(0,0,.071),(0,-.119,.21),(0,-.253,.203),(0,-.304,.112)],.013,_SILVER,METAL,m=6,fac=2,cap=True)
        for n in range(14):
            v=V((n%4-1.5)*.301+U(-.024,.024),.921+.148*(n//11),-.342+.293*((n//4)%3))
            co=_RIDE[(n+j)%8]
            if n%3==0:
                b.ellipsoid(v,[.134,.138,.133],co,GLAZE,10,6)
                b.ring(v,.126,.012,_BONE,METAL,12,5,rx(.656))
            else:
                with b.at(v,U(-.174,.177)):
                    b.box(O,[.249,.17,.222],co,PAPER)
                    b.box([0,.004,0],[.041,.174,.224],_WHITE,PAPER)
                    b.box([0,.001,0],[.251,.174,.046],_BONE,PAPER)
        b.box([0,2.109,0],[1.465,.284,1.111],_WHITE,METAL,bevel=.046)
        b.box([0,2.127,.546],[1.351,.207,.044],c,GLAZE,bevel=.018)
        b.label([0,2.129,.576],1.176,.151,"PRIZE  CATCH",_WHITE,ts="sans",glow=True)
        litbar(b,0,1.955,-.316,1.19,.088)
        b.box([0,.798,.657],[1.238,.12,.291],c,GLAZE,bevel=.047)
        for i in [-.34,.34]:
            _disc(b,[i,.851,.689],.075,.033,_BONE,m=12)
            _disc(b,[i,.881,.689],.061,.028,_RED,NEON,m=12)
            _disc(b,[i-.184,.853,.687],.027,.103,_GRIP,m=8)
            b.ellipsoid([i-.184,.969,.686],[.051,.05,.05],"4facd1",GLAZE,10,5)
        b.barrier(0,.098,1.779,1.724)


def _air_hockey(b,p,a=0):
    with b.at(p,a):
        b.barrier(0,0,2.054,3.179)
        _td_hockey_controls(b)
        for x in TWO:
            for z in TWO:
                b.box([x*.584,.35,z*1.02],[.259,.625,.288],_BLUE,METAL,bevel=.056)
                _disc(b,[x*.584,0,z*1.02],.158,.092,_GRIP,m=14)
        b.box([0,.623,0],[1.582,.398,2.664],"2c62a6",GLAZE,bevel=.086)
        b.box([0,.778,0],[1.644,.118,2.726],_RED,GLAZE,bevel=.039)
        b.box([0,.849,0],[1.412,.031,2.487],"bee7ee",GLAZE)
        for s in TWO:
            b.box([s*.747,.86,0],[.119,.127,2.556],_BONE,GLAZE,bevel=.032)
            b.box([s*.744,.913,0],[.074,.029,2.233],_RED if s>0 else _BLUE,NEON,bevel=.01)
            b.box([0,.88,s*1.281],[1.443,.107,.094],_BONE,GLAZE,bevel=.026)
            b.box([0,.879,s*1.237],[.537,.046,.026],_TYRE,METAL)
            b.box([0,.621,s*1.34],[.59,.13,.077],_TYRE,METAL,bevel=.021)
            b.box([0,.539,s*1.358],[.513,.037,.112],_SILVER,METAL)
            b.box([0,.867,s*.661],[1.382,.002,.018],_RED)
            for x in [-.413,.413]:
                b.ring([x,.866,s*.617],.139,.007,_BLUE,METAL,26,5)
            b.ring([0,.866,s*1.15],.254,.009,_WINE,METAL,32,5)
            x=s*.196
            co=_BLUE if s>0 else _RED
            b.lathe([x,.868,s*.917],[(0,.089),(.018,.093),(.029,.081),(.031,.044),
                     (.044,.029),(.087,.028),(.102,.034),(.111,.006)],co,GLAZE,m=24)
            b.box([s*.774,.626,0],[.067,.147,1.367],_YELLOW,GLAZE)
            b.box([s*.824,1.279,0],[.138,1.472,.109],_RED if s<0 else _BLUE,METAL,bevel=.036)
            for y in np.arange(.769,1.936,.146):
                _button(b,[s*.827,y,.055],.031,.012,_BONE,NEON,m=7)
                _button(b,[s*.827,y,-.062],.031,.012,_BONE,NEON,m=7)
            with b.at([0,1.971,s*.091],pi if s<0 else 0):
                b.box(O,[1.772,.373,.162],_BLUE,GLAZE,bevel=.059)
                b.box([0,-.011,.086],[1.547,.267,.042],_TYRE,METAL)
                for u in TWO:
                    b.label([u*.517,0,.116],.242,.192,"03" if u<0 else "02","ff834b" if u<0 else "67d9ff",ts="sans",glow=True)
                b.label([0,.005,.117],.439,.139,"0 : 42","ffdf65",ts="sans",glow=True)
                b.box([0,.285,-.055],[1.398,.239,.231],_RED,GLAZE,bevel=.079)
                b.label([0,.285,.068],1.212,.147,"AIR  HOCKEY",_WHITE,ts="sans",glow=True)
                b.label([0,-1.226,1.281],.663,.059,"GAME  START",_BONE,ts="sans")
        x,z=np.meshgrid((np.arange(25)-12)*.054,(np.arange(46)-22.5)*.052)
        holes=np.stack([x,x*0+.8655,z],-1).reshape(-1,1,3)+A(
            [[-.002,0,-.002],[-.002,0,.002],[.002,0,.002],[.002,0,-.002]])
        faces=4*np.arange(x.size)[:,None]+A([0,1,2,0,2,3])
        b.add(holes,faces,"528bab",METAL,Y)
        b.box([0,.866,0],[1.398,.002,.026],_RED)
        b.ring([0,.868,0],.246,.012,"3267a4",METAL,42,6)
        _disc(b,[.216,.87,.135],.066,.016,"df4038",GLAZE,m=18)
        litbar(b,0,1.76,0,1.33,.169)
        b.light([0,1.606,0],2.313,"d1ecff",.463)


def _rhythm(b,p,a):
    with b.at(p,a):
        b.barrier(0,.447,2.62,1.926)
        b.box([0,1.016,0],[2.064,2.034,.692],_RED,GLAZE,bevel=.111)
        b.box([0,1.412,.356],[1.789,.971,.13],_BONE,METAL,bevel=.04)
        b.box([0,1.406,.432],[1.677,.857,.028],"3a7ba1",SCREEN)
        b.label([0,1.67,.457],1.131,.137,"RHYTHM  FESTIVAL",_BONE,ts="sans",glow=True)
        for s in TWO:
            b.box([0,1.379+s*.134,.452],[1.561,.178,.009],"344b65")
            for j in range(9):
                _button(b,[-.668+.167*j,1.382+s*.133,.464],.063,.013,_YELLOW if j%3 else _RED,NEON,m=10)
            _button(b,[s*.411,2.197,.146],.269,.119,_YELLOW,m=23)
            _star(b,[s*.411,2.197,.269],.213,_RED,NEON)
            _button(b,[s*.958,1.952,.293],.216,.126,_AQUA,m=17)
            b.box([s*.514,.336,.801],[.771,.61,.583],_ORANGE,METAL,bevel=.052)
            with b.at([s*.511,.879,.786],rx(.672)):
                b.lathe(O,[(-.244,.322),(-.202,.332),(0,.356),(.234,.334),(.26,.317)],"ce5d33",GLAZE,m=32)
                _disc(b,[0,.256,0],.334,.043,"f4dfb8",PAPER,m=32)
                b.ring([0,.262,0],.334,.019,_BONE,METAL,36,7)
                for u in _circle(21):
                    b.ellipsoid([.336*sin(u),.197,.336*cos(u)],[.014,.014,.014],_TYRE,METAL,6,4)
            for k in TWO:
                x=s*.512+k*.234
                b.rod([x,.247,1.148],[x+.039*k,.668,1.147],.023,"bb835d",WOOD,m=8,cap=True)
                b.rod([x,.286,1.146],[x+.013*k,.443,1.148],.027,_RED,m=8)
        b.box([0,2.085,0],[1.9,.389,.511],_AQUA,METAL,bevel=.074)


def _arcade(b):
    # A continuous terrazzo floor with flush colour inlays, not a stack of slabs.
    z,x=np.meshgrid(np.linspace(0,23.343,41),np.linspace(-37.579,-4.151,55),indexing='ij')
    points=np.stack([x,0*x+.005,z],axis=2)
    q=np.stack([points[:-1,:-1],points[1:,:-1],points[1:,1:],points[:-1,1:]],axis=2)
    j,k=np.meshgrid(np.arange(54),np.arange(40))
    cols=A([C(v) for v in ["dc6578","e69768","cc5b6e","e2d8c9"]])
    color=cols[np.where(((j+2*k)%7==0)|((2*j-k)%9==0),(j+k)%3,3)]
    faces=4*np.arange(j.size)[:,None]+A([0,1,2,0,2,3])
    b.add(q,faces,np.repeat(color.reshape(-1,3),4,axis=0),GLAZE,Y,uv=q[...,[0,2]])
    _air_hockey(b,[-31.47,0,8.684])
    _air_hockey(b,[-31.47,0,14.768],pi/2)
    _rhythm(b,[-27.527,0,19.736],pi)
    _rhythm(b,[-32.932,0,19.736],pi)
    for j in range(8):
        _claw(b,[-36.728,0,4.679+j*1.539],pi/2,j)
        _claw(b,[-25.491,0,4.679+j*1.539],-pi/2,2+j)
    for j in range(4):_claw(b,[-35.664+j*1.549,0,22.21],pi,j+2)
    for j in range(3):_vending(b,[-36.672,0,17.573+j*1.129],pi/2,[_RED,_BLUE,_AQUA][j])
    with b.at([-24.632,0,9.91]):
        b.box([0,1.721,0],[.281,3.442,13.181],"dbadba",METAL)
        b.barrier(0,0,.629,13.472)
        for s in TWO:
            _face(b,[s*.198,2.773,0],5.837,.644,"クレーンゲーム",_YELLOW,_WINE,s*pi/2,True)
    # Unbranded glass-front capsule dispensers with mechanical turn handles.
    for j in range(10):
        x=-22.682
        with b.at([x,0,3.937+.887*j],pi/2):
            for v in [0,.791]:
                co=(_AQUA,_YELLOW,_RED,_PINK)[j%4]
                b.box([0,.217+v,0],[.632,.386,.597],co,GLAZE,bevel=.039)
                b.box([0,.563+v,0],[.612,.361,.538],"c3d0d3",GLASS,bevel=.028)
                b.box([0,.741+v,0],[.629,.054,.583],co,METAL)
                _button(b,[.13,.257+v,.3],.069,.044,_SILVER,m=12)
                b.box([.131,.26+v,.356],[.034,.111,.041],_BONE,METAL)
                b.box([-.137,.183+v,.305],[.169,.106,.015],_GRIP,METAL)
                for k in range(12):
                    b.ellipsoid([-.193+.126*(k%4),.444+v+.043*(k//5),-.143+.15*(k//4)],
                                [.065,.065,.065],choose(_RIDE),GLAZE,8,5)
            b.barrier(0,0,1.035,1.027)
    _face(b,[-31.213,2.741,16.847],8.832,.493,"キッズゲート",_YELLOW,_RED,pi,True)
    for x in [-34.987,-27.762]:
        b.rod([x,2.849,16.842],[x,3.505,16.842],.025,_GRIP,m=7)
    _face(b,[-31.394,2.872,2.641],5.818,.741,"JOY  PARK",_RED,_WHITE,pi,True)

def _food_court(b):
    for j,x in enumerate([-18.879,-15.271,-7.991]):
        for v,z in enumerate([4.471,7.814,11.157,14.50]):
            c=(_PINK,"6bade1","e6c99b")[(j+v//2)%3]
            with b.at([x,0,z]):
                b.box([0,.738,0],[1.429,.071,.786],"dfac51",GLAZE,bevel=.022)
                for x0 in [-.506,.506]:
                    _disc(b,[x0,0,0],.227,.047,_GRIP,m=15)
                    _disc(b,[x0,.041,0],.039,.676,_SILVER,m=10)
                for s in TWO:
                    b.box([0,.234,s*.779],[1.483,.392,.589],"5b5351",METAL)
                    b.box([0,.439,s*.762],[1.495,.142,.541],c,GLAZE,bevel=.051)
                    b.box([0,.731,s*1.024],[1.498,.634,.155],c,GLAZE,rx(s*.149),.047)
                    for d in TWO:
                        b.box([d*.733,.689,s*1.053],[.039,.597,.169],_SILVER,METAL,rx(s*.111))
                b.barrier(0,0,1.789,2.593)
                if j+v in (1,3):
                    b.box([.429,.906,.282],[.219,.279,.064],_RED,METAL,rx(-.134),.017)
                    b.label([.429,.928,.321],.177,.084,"MENU",_BONE,ts="sans")
                    _disc(b,[.523,.774,-.061],.046,.106,_BONE,GLAZE,m=14)
                    for d in range(6):
                        pos=.519+U(-.026,.026)
                        b.rod([pos,.857,-.061],[pos+U(-.034,.034),1.008,-.061+U(-.019,.019)],.004,"d2ad74",WOOD,m=6)
    for x in [-20.601,-13.285,-5.773]:
        _disc(b,[x,0,10.691],.241,3.252,"e6a3b8",m=20)
        b.lathe([x,3.093,10.691],[(0,.261),(.086,.281),(.114,.486),(.207,.526),(.242,.714),(.318,.733)],_BONE,METAL,m=24)
        b.barrier(x,10.691,.795,.795)
    with b.at([-12.929,0,19.251],pi):
        b.box([0,.47,0],[15.938,.927,1.002],"ded2ba",METAL)
        b.box([0,.957,0],[16.14,.087,1.169],"ede2c5",GLAZE,bevel=.022)
        b.box([0,2.827,.072],[16.483,1.097,.791],"477b68",METAL)
        b.barrier(0,-1.506,16.494,4.687)
        for j,txt in enumerate(["うどん ・ そば","ラーメン","カレーライス","ソフトクリーム"]):
            x=(j-1.5)*3.942
            _face(b,[x,2.798,.514],3.714,.727,txt,["376958","c85047","db9c3b","308ba9"][j],_WHITE,lit=True)
            litbar(b,x,2.235,.151,2.734,.134)
            for k in range(5):
                px=x+.591*(k-2)
                b.box([px,1.822,-2.206],[.491,.787,.042],_BONE,PAPER)
                _button(b,[px,1.928,-2.183],.19,.016,_RIDE[(k+j)%8],m=16)
                _button(b,[px,1.942,-2.162],.131,.016,"edbc74",m=15)
                b.box([px,1.583,-2.177],[.316,.034,.013],_WINE)
                b.box([px,1.508,-2.177],[.204,.023,.013],_GRIP)
                b.box([px,.476,.514],[.414,.723,.026],"ebe1cc",METAL)
            for side in TWO:
                b.rod([x+side*1.859,1,.124],[x+side*1.859,2.264,.124],.042,_SILVER,m=8)
            b.box([x+.894,1.201,.114],[.37,.347,.182],_GRIP,METAL,rx(-.189),.023)
            b.box([x+.894,1.226,.218],[.307,.229,.024],"69babd",SCREEN,rx(-.189))
            for r in range(3):
                b.box([x-.741,1.02+.018*r,.073],[.549,.023,.387],_ORANGE,GLAZE,bevel=.008)
            for r in range(4):
                b.lathe([x-.741,1.069+r*.029,.073],[(0,.061),(.031,.112),(.037,.104),(.021,.053)],_BONE,GLAZE,m=16)


def _aquarium(b,p,a,columns):
    with b.at(p,a):
        span=columns*1.354
        b.box([0,1.336,-.285],[span,2.648,.131],"1b2c55",METAL)
        b.box([0,.226,0],[span,.448,.651],"354058",METAL)
        b.barrier(0,0,span+.413,1.127)
        for j in range(columns+1):
            b.box([j*1.354-span/2,1.487,0],[.047,2.37,.677],"9aa7b1",METAL)
        for i in range(4):
            h=.443+i*.709
            b.box([0,h,0],[span,.079,.733],"93a5b6",METAL)
            b.box([0,h,.356],[span,.109,.068],"cad1d5",METAL)
            if i==3:break
            for j in range(columns):
                x=(j+.5)*1.354-span/2
                litbar(b,x,h+.613,-.09,1.171,.076,h=.046,color="8cc3ff")
                b.box([x,h+.318,-.198],[1.312,.586,.046],["3852b2","2879ac","32488d"][(i+j)%3],SCREEN)
                b.box([x,h+.317,.307],[1.287,.569,.017],"89c5d9",GLASS)
                b.box([x,h+.091,.063],[1.311,.127,.494],"a8b2b8",SAND)
                b.box([x-.477,h+.031,.397],[.243,.093,.016],_WHITE,PAPER)
                b.label([x-.477,h+.023,.412],.193,.046,["グッピー","テトラ","熱帯魚"][(j+i)%3],_NAVY,ts="sans")
                b.tube([[x-.527,h+.565,-.119],[x-.504,h+.431,-.101],[x-.403,h+.23,-.109]],
                       .016,_GRIP,METAL,6,fac=3)
                for r in range(4):
                    x0=x+U(-.496,.493)
                    b.ellipsoid([x0,h+.153,U(-.078,.168)],[.102,.066,.072],choose(["7c8388","889197","62697d"]),STONE,8,5)
                    if r<2:
                        for u in [-.086,0,.061]:
                            b.tube([[x0,h+.122,-.109],[x0+u,h+.255,-.091],[x0+.8*u,h+U(.319,.413),-.073]],
                                   [.025,.018,.004],"68a876",GLAZE,5)
                for r in range(4):
                    with b.at([x+U(-.461,.461),h+U(.272,.501),U(-.051,.218)],choose([0,pi])+U(-.227,.227)):
                        co=choose([_ORANGE,_YELLOW,"d8e9ee","6cc5cf","ea7042"])
                        b.ellipsoid(O,[.083,.038,.026],co,GLAZE,10,6)
                        b.add([[-.048,0,0],[-.126,.042,0],[-.126,-.042,0]],[[0,1,2]],co,GLAZE,Z)
                        for side in TWO:
                            b.ellipsoid([.049,.013,side*.021],[.007,.007,.005],_TYRE,METAL,6,4)
            for u in np.linspace(-span*.386,span*.386,2):
                if i==1:b.light([u,1.8,.517],3.745,"5178ef",.758)


def _shopwing(b):
    # The blue-lit central aisle links the indoor entrance and the food court.
    for x,s in [(-3.1,1),(3.698,-1),(4.618,1),(11.258,-1)]:
        _aquarium(b,[x,0,-.514 if x<0 else .168],s*pi/2,7 if x<0 else 8)
    for u in [.331,7.914]:
        _face(b,[u,2.821,-5.612],4.29,.49,"熱帯魚 コーナー",_NAVY,_WHITE,pi,True)
    b.box([13.89,1.69,-.014],[4.163,3.412,18.562],"2b3651",METAL)
    b.barrier(13.89,-.014,4.501,18.806)
    # The front wing contains a short second aisle of games and the exchange counter.
    for i in range(7):
        _claw(b,[-3.113,0,-12.884-i*1.669],pi/2,1+i)
        _claw(b,[4.286,0,-12.884-i*1.669],-pi/2,i)
        _claw(b,[6.077,0,-12.884-i*1.669],pi/2,i+2)
    for z in [-11.688,-24.283]:
        _face(b,[5.187,2.855,z],5.831,.556,"クレーンゲーム",_RED,_BONE,pi,True)
    for i in range(5):
        _vending(b,[15.415,0,-12.961-i*1.169],-pi/2,_RIDE[(i+4)%8])
    with b.at([13.779,0,-26.813],-pi/2):
        b.box([0,.478,0],[8.472,.956,1.051],"65aaba",METAL)
        over(b,[0,1.014,0],8.58,1.157,_BONE,METAL)
        b.box([0,1.618,-.392],[8.429,1.207,.115],"b7d5db",GLASS)
        _face(b,[0,2.712,.27],6.269,.806,"カ ウ ン タ ー",_BLUE,_WHITE,lit=True)
        for x in [-3.913,-1.376,1.376,3.913]:
            b.rod([x,1,-.377],[x,2.996,-.377],.048,_BONE,m=8)
        for x in [-2.567,2.567]:
            b.box([x,1.219,.194],[.459,.334,.295],"3d4756",METAL,rx(-.191),.038)
            b.box([x,1.247,.342],[.374,.226,.028],"82ae9e",SCREEN,rx(-.191))
        b.barrier(0,-.992,8.771,3.447)
    _face(b,[5.726,2.852,-29.431],8.451,.616,"ゲームコーナー",_AQUA,_BONE,pi,True)


def _entrance(b,x,z,w,openings,title):
    """Front curtain wall at z, doors centred on world X."""
    with b.at([x,0,z],pi):
        limits=[-w/2]
        for d in sorted(x-u for u in openings):
            limits.extend([d-1.683,d+1.683])
            for s in TWO:
                b.box([d+s*1.68,1.354,0],[.117,2.733,.431],"778b95",METAL)
                b.box([d+s*2.362,1.299,.225],[1.257,2.572,.033],"c6d8dc",GLASS)
                b.box([d+s*2.362,1.136,.248],[1.267,.086,.029],_RED,METAL)
                b.box([d+s*1.784,1.339,.283],[.047,2.602,.045],_SILVER,METAL)
                b.box([d+s*1.781,1.085,.308],[.228,.173,.022],_RED,METAL)
            b.box([d,2.672,0],[3.442,.205,.451],_GRIP,METAL)
            b.box([d,.014,-.332],[3.162,.025,1.773],"517d82",CLOTH)
            b.box([d,.02,.286],[3.415,.044,.169],_SILVER,METAL)
            _face(b,[d,2.736,.322],1.936,.276,title,_BLUE,_WHITE,lit=True)
        limits.append(w/2)
        for u,v in zip(limits[::2],limits[1::2]):
            ng=max(1,round((v-u)/1.239))
            for t in range(ng):
                xx=u+(v-u)*(t+.5)/ng
                ww=(v-u)/ng
                b.box([xx,.185,0],[ww,.379,.221],"cac8be",METAL)
                b.box([xx,1.536,0],[ww,2.311,.031],"aac6cc",GLASS)
                b.box([xx-ww/2,1.53,0],[.073,2.322,.171],_SILVER,METAL)
                b.box([xx,1.045,.021],[ww,.089,.051],_RED,METAL)
            b.barrier((u+v)/2,0,v-u+.411,.763)
        b.box([0,3.059,0],[w,.778,.241],"eee7d9",METAL)
        b.box([0,3.373,.711],[w+.224,.19,1.861],_BONE,METAL)
        for h,c in [(3.316,_RED),(3.487,_YELLOW),(3.606,_BLUE)]:
            b.box([0,h,1.593],[w+.236,.141,.131],c,METAL)
        for i in range(round(w/2.212)):
            litbar(b,-w*.485+i*2.212,3.239,.804,1.239,.117)
    b.roof(x,z-.783,w,1.559)


def _hall(b,x,z,w,d,blue=False):
    if x>0:bed(b,x,z,w,d,"6990ab" if blue else "e2d8c9",GLAZE,.005)
    b.box([x,3.566,z],[w+.17,.215,d+.173],"7c8ba6" if blue else "e7ddce",METAL)
    for u in np.linspace(x-w/2,x+w/2,max(2,round(w/1.2))+1):
        b.box([u,3.448,z],[.028,.036,d],_SILVER,METAL)
    for j,v in enumerate(np.linspace(z-d/2+.913,z+d/2-.913,max(2,round(d/2.361)))):
        b.box([x,3.445,v],[w,.029,.035],_SILVER,METAL)
        count=max(2,int(w/2.12))
        for u in np.linspace(x-w*.5+1.209,x+w*.5-1.209,count):
            litbar(b,u,3.398,v,1.786,.16,h=.087,color="b2d6f6" if blue else "fff4da")
        if j%2==0:
            for u in np.linspace(x-w*.376,x+w*.376,max(2,round(w/7))):
                b.light([u,3.216,v],5.681,"b2d9ff" if blue else "fff1d9",.406 if blue else .566)


def _hallwall(b,x,z,w,d,c="dfd3bc"):
    b.box([x,1.741,z],[w,3.486,d],c,METAL)
    b.box([x,.116,z],[w+.026,.232,d+.026],_SILVER,METAL)
    b.barrier(x,z,w+.341,d+.341)


def _offices(b,x,z,w,d):
    with b.at([x,0,z]):
        b.box([0,5.782,0],[w,4.338,d],"f1ead4",METAL)
        b.box([0,7.961,0],[w+.351,.233,d+.419],"279bad",ROOF)
        for side in TWO:
            for v,u,a,l in [(side*d/2,0,(1-side)*pi*.5,w),(0,side*w/2,side*pi/2,d)]:
                with b.at([u,0,v],a):
                    for y,c,h in [(3.883,_RED,.271),(4.236,_YELLOW,.187),(7.52,_RED,.211),(7.787,_BLUE,.143)]:
                        b.box([0,y,.043],[l+.016,h,.126],c,METAL)
                    n=round(l/2.74)
                    for j in range(n):
                        step=l/n
                        xj=(j+.5)*step-l/2
                        b.box([xj,5.994,.029],[step*.826,1.679,.153],_WHITE,METAL)
                        for g in [-1,0,1]:
                            b.box([xj+g*step*.259,6.089,.114],[step*.239,1.356,.046],"688aa1",WINDOW)
                            b.box([xj+g*step*.259,6.376,.145],[step*.243,.052,.032],_BONE,METAL)
                        b.box([xj,5.161,.184],[step*.871,.103,.334],_SILVER,METAL)
        for a in np.arange(-w/2+1,w/2,3.2):
            b.box([a,8.109,0],[.111,.087,d+.363],"51aeae",ROOF)
        for u in [-.324,.324]:
            b.box([w*u,8.424,d*.112],[2.817,.789,1.557],"9cacae",METAL)
            for k in range(7):b.box([w*u,8.131+k*.093,d*.112-.789],[2.555,.049,.079],"657479",METAL)


def _buildings(b):
    _entrance(b,-20.872,0,33.416,[-31.471,-11.618],"JOY PARK")
    _entrance(b,6.056,-34.931,20.412,[6.021],"手取フィッシュランド")
    _hall(b,-20.872,11.673,33.412,23.349)
    _hall(b,6.056,-21.634,20.416,26.598)
    _hall(b,6.056,.332,20.416,17.33,True)
    shelter(b,-20.872,11.673,33.409,23.343,3.416,wood=False)
    shelter(b,6.056,-12.975,20.409,43.912,3.416,wood=False)
    _hallwall(b,-37.584,11.697,.18,23.394)
    _hallwall(b,-20.876,23.394,33.416,.18)
    _hallwall(b,-4.152,-17.469,.18,34.937)
    _hallwall(b,-4.152,16.188,.18,14.426)
    _hallwall(b,16.283,-12.965,.18,43.942)
    _hallwall(b,6.066,9.017,20.422,.18,"405b78")
    for u,v in [(0,3.116),(6.719,8.981)]:
        _hallwall(b,-4.152,(u+v)/2,.18,v-u)
    _arcade(b)
    _food_court(b)
    _shopwing(b)
    # Outer wings and clerestory. Keep all generated fields inside the GSI outline.
    b.box([-20.87,1.844,28.764],[33.41,3.688,10.702],"e7dbc8",METAL)
    b.box([6.059,1.844,21.516],[20.415,3.688,25.021],"d5d9d8",METAL)
    b.box([31.779,1.843,17.04],[31.051,3.686,34.042],"e4dacc",METAL)
    b.barrier(31.785,17.041,31.457,34.447)
    _offices(b,-20.872,17.039,33.416,34.078)
    _offices(b,6.052,-.425,20.418,69.042)
    _offices(b,31.779,17.043,31.051,34.084)
    for i in range(10):
        x=17.932+i*3.069
        b.box([x,1.798,-.026],[2.848,2.737,.119],"748e9e",WINDOW)
        b.box([x,1.61,-.106],[.068,2.98,.121],_BONE,METAL)
        b.box([x,1.168,-.12],[2.886,.067,.083],_WHITE,METAL)
    _face(b,[30.95,3.857,-.351],9.628,.91,"P E T   S H O P",_RED,_WHITE,pi,True)
    _face(b,[6.021,4.302,-35.333],9.961,1.057,"手取フィッシュランド",_WHITE,_RED,pi,True)
    _face(b,[-30.852,4.192,-.364],9.388,.956,"ゲームコーナー",_RED,_BONE,pi,True)
    _face(b,[-12.065,4.182,-.379],8.667,.938,"フードコート",_BLUE,_BONE,pi,True)
    for x in [-3.429,15.442]:
        _disc(b,[x,0,-35.113],.616,8.207,_BONE,m=18)
        b.lathe([x,8.204,-35.113],[(0,.827),(.243,.811),(.357,.736),(2.519,.031)],_AQUA,ROOF,m=20)
        for h in [3.832,6.737,7.593,8.091]:
            _disc(b,[x,h,-35.113],.711,.126,_RED,m=18)
        b.rod([x,10.653,-35.113],[x,11.849,-35.113],.029,_SILVER,m=8)
        b.add([[x,11.836,-35.113],[x+1.055,11.533,-35.113],[x,11.239,-35.113]],[[0,1,2]],_RED,CLOTH,Z)
        b.barrier(x,-35.113,1.581,1.58)

def _pony(b,c,saddle,phase):
    # Carved carousel horses. Positive X is the running direction.
    b.ellipsoid([0,.801,0],[.519,.244,.221],c,GLAZE,15,8,rz(.049))
    b.ellipsoid([-.338,.808,0],[.263,.271,.246],c,GLAZE,12,7)
    b.tube([(.276,.799,0),(.419,1.04,0),(.496,1.244,0),(.642,1.292,0)],
           [.212,.165,.119,.13],c,GLAZE,m=12,fac=3)
    b.ellipsoid([.669,1.257,0],[.231,.118,.128],c,GLAZE,15,8,rz(-.462))
    b.ellipsoid([.817,1.176,0],[.119,.086,.111],C(c)*.889,GLAZE,12,7)
    b.ellipsoid([-.049,1.034,0],[.326,.081,.261],saddle,GLAZE,15,7)
    b.ellipsoid([-.054,1.103,0],[.216,.044,.186],"804841",GLAZE,13,6)
    for s in TWO:
        b.rod([.532,1.351,.075*s],[.498,1.493,.102*s],.043,c,GLAZE,s=.009,m=7)
        b.ellipsoid([.674,1.302,s*.109],[.032,.029,.019],"302b35",GLAZE,8,5)
        b.ellipsoid([.837,1.183,s*.096],[.024,.014,.018],_GRIP,GLAZE,8,5)
        b.tube([(.791,1.222,.116*s),(.647,1.187,.129*s),(.32,.989,.248*s),(.091,1.212,.191*s)],
               .013,GILT,BRASS,6,fac=2)
        b.tube([(.559,1.385,.103*s),(.651,1.194,.134*s),(.717,1.134,.119*s)],
               .018,saddle,GLAZE,m=6,fac=3)
        b.ellipsoid([-.066,.921,s*.206],[.252,.155,.063],saddle,GLAZE,11,7)
        _star(b,[-.081,.938,s*.265],.097,GILT,BRASS)
        b.rod([.104,.879,s*.224],[.061,.579,s*.227],.019,"8c503d",GLAZE,m=6)
        b.ring([.061,.586,s*.227],.065,.012,GILT,BRASS,12,5,rx(pi/2))
        for front in TWO:
            lift=.5+.5*sin(phase+s*1.61+front*2.14)
            a=V(.332*front,.726,s*.128)
            joint=V(front*(.364+lift*.163),.389+lift*.188,s*.148)
            heel=V(front*.413-(.197-.082*front)*lift,.136+lift*.215,s*.149)
            b.tube([a,joint,heel],[.113,.066,.048],c,GLAZE,m=8,fac=2)
            b.rod(heel+[.005,.033,0],heel+[.042,-.062,0],.053,"6a4b45",GLAZE,s=.076,m=8,cap=True)
    for j in range(6):
        b.ellipsoid([.302+j*.039,1.021+j*.062,0],[.084,.16,.141],saddle,GLAZE,9,6,rz(-.17))
    b.tube([(-.482,.892,0),(-.662,.889,.03),(-.857,.683,.071),(-1.031,.57,.052),(-1.116,.611,.022)],
           [.063,.118,.105,.082,.014],saddle,GLAZE,m=9,fac=3,cap=True)


def _coach_wheel(b):
    """The outer flange bears on the deck 31 mm below the carriage origin."""
    tire, gold, rim = "593338", "deac50", "fff0bc"
    for radius, tube, z, c in [(.264,.023,0,tire),(.261,.013,.022,gold),(.243,.008,.022,rim)]:
        b.ring([0,0,z],radius,tube,c,BRASS if c!=tire else METAL,40,7,rx(pi/2))
    for j,a in enumerate(_circle(12)):
        with b.at(O,rz(a)):
            b.rod([0,.043,.009],[0,.249,0],.013,rim if j%2 else gold,BRASS,s=.007,m=7)
            b.rod([0,.201,.003],[0,.235,.001],.008,gold,BRASS,s=.015,m=7)
    for r,h,z,c in [(.058,.062,-.028,gold),(.048,.021,.034,_BONE),(.032,.013,.055,gold)]:
        _button(b,[0,0,z],r,h,c,BRASS,m=24)
    _button(b,[0,0,.068],.019,.012,_WINE,GLAZE,m=8)


def _coach_window(b,width,height):
    """Open oculus with a stepped inner reveal. The rider can see through it."""
    a=np.linspace(0,tau,45)
    outline=np.stack([width*np.cos(a)*(1+.096*np.sin(a)),height*np.sin(a),0*a],-1)
    # Rolled moulding has a darker cove, ivory bead and gilded outer fillet.
    for u,v,z0,z1,c,k in [
        (.818,.818,-.069,.019,"8a5a30",BRASS),(.818,.914,.019,.027,_WHITE,GLAZE),
        (.914,1.074,.027,.014,GILT,BRASS),(1.074,1.074,.014,-.069,"a96531",BRASS),
        (1.074,.818,-.069,-.069,"c58439",BRASS)]:
        b.grid([u*outline+Z*z0,v*outline+Z*z1],c,k,smoothx=True)
    for r,t,z,c in [(.821,.011,.026,"f5d094"),(.927,.009,.034,"bd8046"),(1.054,.017,.021,"ffcf62")]:
        b.tube(outline*r+Z*z,t,c,BRASS,m=7)
    for s in TWO:
        # Mirrored acanthus tips at the crown and a raised wedge at the waist.
        b.tube([[0,height*.991,.038],[s*width*.45,height*1.147,.044],
                [s*width*.91,height*1.072,.028],[s*width*1.037,height*1.184,.021]],
               [.035,.023,.016,.006],GILT,BRASS,m=7,fac=4)
        b.tube([[0,-height*1.097,.011],[s*width*.66,-height*.957,.037],
                [s*width*.94,-height*.731,.029],[s*width*.993,-height*.548,.021]],
               [.027,.031,.019,.006],"edbc5f",BRASS,m=7,fac=4)
    b.ellipsoid([0,height*1.094,.032],[.057,.081,.028],"f6c75a",BRASS,14,7)
    b.ellipsoid([0,height*1.107,.056],[.023,.04,.014],"9c3444",GLAZE,12,6)


def _coach_roof(b):
    # Ribbed pressed-metal canopy. Twelve gores meet below a turned brass finial.
    t=np.linspace(0,tau,97)
    def course(r,y):
        scallop=1.+.011*np.cos(12*t)*r
        return np.stack([1.151*np.cos(t)*r*scallop,y+.017*np.cos(12*t)*r,
                         .741*np.sin(t)*r*scallop],-1)
    rings=[(1.,1.928),(.986,2.017),(.895,2.137),(.691,2.256),(.387,2.332),(.105,2.357)]
    b.grid([course(r,y) for r,y in rings],"af3444",GLAZE,smoothx=True)
    b.grid([course(.009,1.935),course(1.,1.928)],"862938",GLAZE,n=-Y)
    b.grid([course(1.003,1.929),course(1.015,1.971),course(1.001,2.016)],GILT,BRASS,smoothx=True)
    b.tube(course(1.003,1.925),.017,"fad480",BRASS,m=7)
    for a in _circle(12):
        rib=[[1.151*cos(a)*r*1.012,y+.018*r,.741*sin(a)*r*1.012] for r,y in rings]
        b.tube(rib,.012,"f0b74b",BRASS,m=7)
        with b.at(rib[1],atan2(.741*cos(a),1.151*sin(a))):
            b.ellipsoid([0,.028,.004],[.056,.066,.022],"e6b050",BRASS,11,6)
            b.tube([[0,.019,0],[0,.146,-.048],[0,.226,-.107]],
                   [.043,.077,.009],"f7cc6f",BRASS,m=8,fac=3)
    b.lathe([0,2.333,0],[(0,.151),(.037,.156),(.054,.119),(.071,.083),(.137,.053),(.156,.086)],
            "e5ad46",BRASS,m=32)
    b.ellipsoid([0,2.52,0],[.095,.097,.095],"fece72",BRASS,24,10)


def _carriage(b):
    # Based on the park's merry-go-round: a blue lower body, open red saloon,
    # ivory ovals, twin opposing benches and a clear entrance on each side.
    gold, blue, velvet = "eabe61","274ba2","9c2844"
    b.box([0,.348,0],[1.971,.148,1.126],"662a37",WOOD,bevel=.049)
    b.box([0,.426,0],[1.933,.041,1.123],"bc6d4c",WOOD,bevel=.013)
    for s in TWO:
        x=.658*s
        b.rod([x,.256,-.694],[x,.256,.694],.037,"70443a",METAL,m=12)
        for z in [-.49,.49]:
            b.tube([[s*.23,.292,z],[s*.416,.207,z],[x,.197,z],[s*.837,.276,z]],
                   .021,"997135",BRASS,m=8,fac=3)
        # Back wall above the seat is pierced, with a window onto the horses.
        with b.at([s*.986,0,0],s*pi/2):
            b.box([0,.701,-.048],[1.176,.788,.096],velvet,GLAZE,bevel=.031)
            with b.at([0,1.499,.02]):_coach_window(b,.396,.443)
            for side in TWO:
                b.box([side*.505,1.457,-.053],[.175,.974,.118],velvet,GLAZE,bevel=.052)
                b.rod([side*.455,.794,.019],[side*.535,1.961,.024],.029,gold,BRASS,m=9)
            for a in np.linspace(-.464,.464,5):
                b.ellipsoid([a,.768,.009],[.086,.132,.024],gold,BRASS,11,5)
        b.box([s*.681,.588,0],[.509,.132,1.027],"b8384b",GLAZE,bevel=.046)
        b.box([s*.885,.824,0],[.108,.524,1.01],"c64856",GLAZE,rz(-s*.137),.038)
        for j in range(5):
            b.ellipsoid([s*.82,.814,(j-2)*.175],[.019,.024,.024],gold,BRASS,9,5)
    for side in TWO:
        with b.at(O,0 if side>0 else pi):
            for s in TWO:
                with b.at([s*.658,.256,.654]):_coach_wheel(b)
                x=.696*s
                with b.at([x,0,.575]):
                    # A curved apron, edged at both ends. Gold leaves are raised
                    # above its surface so they catch grazing sunlight.
                    u=np.linspace(-.328,.328,19)
                    q=np.stack([u,u*0,.016-.042*(u/.328)**2],-1)
                    b.grid([q+[0,.371,-.022],q+[0,.602,0],q+[0,.941,0],
                            q+[0,1.021,-.013]],blue,GLAZE,n=Z)
                    for h in [.369,.967,1.019]:
                        b.tube(q+[0,h,.003 if h>.4 else -.013],.019,gold,BRASS,m=7)
                    for d in TWO:
                        b.rod([d*.318,.391,-.034],[d*.318,1.132,-.02],.026,gold,BRASS,m=9)
                        b.tube([[0,.667,.032],[d*.081,.772,.03],[d*.189,.782,.024],
                                [d*.248,.893,.018]],[.013,.041,.031,.004],_BONE,GLAZE,m=8,fac=3)
                        b.tube([[0,.67,.033],[d*.123,.658,.034],[d*.191,.724,.024]],
                               [.023,.021,.004],gold,BRASS,m=7,fac=4)
                    b.ellipsoid([0,.753,.031],[.038,.153,.03],gold,BRASS,12,7)
                    with b.at([0,1.452,.017]):_coach_window(b,.318,.479)
                b.tube([[s*.369,.44,.551],[s*.315,.808,.585],[s*.331,1.386,.608],
                        [s*.346,1.747,.567],[s*.272,1.833,.499],[0,1.91,.521]],
                       [.055,.044,.036,.051,.059,.067],gold,BRASS,m=9,fac=4)
                b.tube([[s*.354,.71,.552],[s*.315,.766,.675],[s*.309,.968,.706],
                        [s*.31,1.192,.682],[s*.327,1.226,.583]],.017,"ffe097",BRASS,m=10,fac=4)
                b.rod([s*.31,.847,.701],[s*.31,1.069,.696],.023,"883e32",GLAZE,m=10)
            b.box([0,.226,.666],[.57,.063,.263],gold,BRASS,bevel=.017)
            for x in (-.212,.212):
                b.rod([x,.217,.679],[x,.349,.523],.026,"875133",METAL,m=9)
            for x in np.linspace(-.224,.224,8):
                b.box([x,.26,.662],[.027,.009,.214],_GRIP,METAL,bevel=.003)
    _coach_roof(b)


def _cartouche(b,w,h):
    b.ellipsoid([0,0,.057],[w,.498*h,.097],GILT,BRASS,20,9)
    b.ellipsoid([0,0,.122],[w*.889,h*.436,.065],"3967b1",GLAZE,20,9)
    b.ellipsoid([0,0,.151],[w*.812,h*.391,.066],"b4c9db",MIRROR,22,9)
    for a in _circle(14):
        b.ellipsoid([w*.841*cos(a),h*.42*sin(a),.185],[.029,.031,.029],_BONE,NEON,6,4)
    for s in TWO:
        b.ellipsoid([0,s*h*.549,.058],[w*.246,.132,.096],GILT,BRASS,10,6)
        b.ellipsoid([0,s*h*.571,.132],[.058,.059,.045],_RED,GLAZE,8,5)
        for v in TWO:
            b.tube([(0,s*h*.491,.086),(v*w*.536,s*h*.473,.081),
                    (v*w*.994,s*h*.198,.074),(v*w*1.147,s*h*.226,.076),
                    (v*w*1.102,s*h*.341,.086)],.038,GILT,BRASS,m=6,fac=3)


def _mount(b,j,row,a):
    # Collect the whole carved mount, including deferred brass rods and hoof
    # caps, before assigning a common stroke. Keep the original material IDs.
    horse=copy(b)
    horse.raw={};horse.sections={};horse.boxset={};horse.rodset={};horse.nfaces=0
    _pony(horse,[_BONE,"b8dae7","e5a584","dfd4ef"][(j+row)%4],_RIDE[(j+row)%8],a)
    horse.boxes()
    horse.rods()
    horse.collect(_MOVE)
    for part in horse.sections[_MOVE]:
        # 0 is rigid on this turntable. Slots 1–16 are phased in waves.
        part[4][:,0]=1+(j*5+row*8)%16
        b.sections.setdefault(_MOVE,[]).append(part)
    b.nfaces+=horse.nfaces


def _carousel(b):
    with b.at([1,0,-55]):
        _round_fence(b,8.716)
        _disc(b,O,8.624,.132,"dbcfa4",PAVING,84)
        _disc(b,[0,.119,0],7.619,.367,"b48b5d",WOOD,88)
        for r,d in [(7.587,.456),(7.521,.535),(2.024,.472)]:
            hoop(b,r,d,.044,GILT,BRASS)
        _disc(b,[0,.456,0],7.518,.062,"d4ae7d",WOOD,84)
        for j,a in enumerate(_circle(10)):
            with b.at(O,a):
                b.box([0,2.396,1.948],[1.282,3.894,.079],[_PINK,_NAVY,_YELLOW][j%3],METAL)
                with b.at([0,2.738,2.043]):_cartouche(b,.546,1.69)
                for s in TWO:
                    b.rod([s*.594,.486,2.024],[s*.594,4.368,2.024],.043,GILT,BRASS,m=9)
        for j,a in enumerate(_circle(16)):
            with b.at(O,a):
                t=np.linspace(-pi/16,pi/16,8)
                base=np.stack([np.sin(t),np.zeros(8),np.cos(t)],axis=1)
                b.grid([base*7.655+Y*4.462,base*5.817+Y*4.967,base*.521+Y*6.014,base*.004+Y*6.169],
                       ["64c6b9","f5df83","ea998e","f3d598"][j%4],CANOPY)
                b.grid([base*7.649+Y*4.483,base*7.649+Y*3.529],_BONE,METAL)
                b.grid([base*7.643+Y*3.547,base*.023+Y*3.577],"e9d0a1",METAL)
                with b.at([0,4.088,7.603]):_cartouche(b,.816,1.081)
                with b.at([1.431,4.079,7.529],.188):_cartouche(b,.369,1.366)
            # The roof, fence and centre drum stay fixed. Each lamp rail
            # carries its own shafts so the mounts never orbit past their rods.
            with b.at(O,a,group=_MOVE):
                b.box([0,3.509,4.799],[.156,.104,5.557],_BONE,METAL)
                for u in np.arange(2.226,7.437,.247):
                    b.ellipsoid([0,3.428,u],[.042,.064,.041],_RED if int(u*4)%3 else _YELLOW,NEON,6,4)
                for row,reach in enumerate([3.836,6.036]):
                    if row==1 and j in [0,8]:
                        with b.at([0,.549,reach]):_carriage(b)
                        continue
                    if row==0 and j%2:continue
                    b.rod([0,.529,reach],[0,3.501,reach],.029,GILT,BRASS,m=9)
                    for y in [.531,2.611,3.379]:
                        _disc(b,[0,y,reach],.054,.129,GILT,BRASS,m=8)
                    with b.at([0,.807,reach]):
                        _mount(b,j,row,a)
        for y in [3.63,4.435]:hoop(b,7.694,y,.073,GILT,BRASS,96)
        b.lathe([0,6.046,0],[(0,.581),(.197,.278),(.293,.181),(.61,.54),(.854,.632),(.944,.709)],
                GILT,BRASS,m=20)
        for a in _circle(9):
            b.ellipsoid([.681*sin(a),7.027,.681*cos(a)],[.096,.221,.091],GILT,BRASS,8,6)
        b.ellipsoid([0,6.921,0],[.618,.222,.618],_RED,GLAZE,17,8)
        _face(b,[0,.759,8.786],2.345,.396,"メリーゴーランド",_RED,_BONE)
        for s in TWO:b.light([s*3.828,3.25,3.636],5.445,"ffe3a3",.436)


def _super_swinger(b):
    with b.at([-17,0,-24],-.347):
        _square_fence(b,13.9,13.32,_WHITE,1.14,gate=2.414)
        b.barrier(0,0,14.231,13.641)
        b.box([0,.124,0],[13.964,.217,13.407],"bec3bb",PAVING)
        for j,x in enumerate([-3.836,0,3.836]):
            c=(_YELLOW,_BLUE,"c83148")[j]
            with b.at([x,.223,0]):
                for s in TWO:
                    b.rod([s*1.792,0,0],[s*1.792,4.113,0],.089,_WHITE,m=11)
                    for z in TWO:
                        b.rod([s*1.792,0,z*3.811],[s*1.792,4.114,0],.073,_WHITE,m=10)
                        b.rod([s*1.792,0,z*4.082],[s*1.792,6.604,z*4.082],.059,_WHITE,m=10)
                        b.rod([s*1.792,6.604,z*4.082],[s*.853,7.568,z*4.082],.057,_WHITE,m=9)
                        b.rod([s*.853,7.568,z*4.082],[0,7.568,z*4.082],.057,_WHITE,m=9)
                b.rod([-1.892,4.094,0],[1.892,4.094,0],.141,_SILVER,m=11)
                a=(1.374,.09,-.731)[j]
                center=V(0,4.094-2.788*cos(a),2.788*sin(a))
                for s in TWO:
                    b.rod([s*1.356,4.094,0],center+X*s*1.081,.094,c,m=11)
                    counter=V(s*1.356,4.094+2.38*cos(a),-2.38*sin(a))
                    b.rod([s*1.356,4.094,0],counter,.064,c,m=10)
                    b.box(counter,[.091,.572,.361],c,METAL,rx(-a),.026)
                with b.at(center):
                    b.box([0,-.933,0],[2.063,.147,1.574],c,METAL)
                    b.box([0,-.274,-.12],[1.804,.224,.561],c,GLAZE,bevel=.062)
                    for s in TWO:
                        b.box([0,.166,s*.406],[1.815,.896,.096],c,METAL,bevel=.03)
                        for z in TWO:
                            b.rod([s*.966,-.872,z*.723],[s*.966,.84,z*.721],.042,c,m=8)
                        b.rod([s*.966,.814,-.717],[s*.966,.814,.717],.034,c,m=8)
                        b.rod([-.966,.836,s*.723],[.966,.836,s*.723],.036,c,m=8)
                    for u in np.linspace(-.847,.847,12):
                        b.rod([u,-.884,.718],[u,.854,.718],.016,c,m=7)
                        b.rod([u,.854,.718],[u,.854,-.718],.016,c,m=7)
                    for d in [-.571,0,.571]:
                        b.rod([d,.369,-.341],[d,.369,.391],.044,_GRIP,m=8)
        _face(b,[0,8.143,4.12],6.717,.773,"SUPER  SWINGER",_YELLOW,_WINE,lit=True)

def _jet(b,c):
    b.box([0,.188,0],[1.143,.26,2.509],_BLUE,METAL,bevel=.086)
    b.ellipsoid([0,.327,0],[.731,.278,1.483],_WHITE,GLAZE,25,10)
    b.ellipsoid([0,.492,.946],[.682,.373,.667],_WHITE,GLAZE,23,10)
    b.ellipsoid([0,.714,1.071],[.196,.177,.462],c,GLAZE,17,8,rx(.31))
    b.ellipsoid([0,.739,1.081],[.087,.163,.368],_YELLOW,GLAZE,14,7,rx(.31))
    for s in TWO:
        b.box([s*.619,.614,-.151],[.128,.409,1.631],_WHITE,GLAZE,bevel=.044)
        b.box([s*.691,.653,-.121],[.024,.104,1.566],c,METAL)
        b.rod([s*.594,.699,-.814],[s*.594,1.844,-.677],.031,_SILVER,m=8)
        b.rod([s*.602,1.823,-.677],[s*.602,1.823,.655],.032,_SILVER,m=8)
        b.box([s*.422,.334,1.469],[.181,.116,.059],_BONE,NEON,bevel=.022)
        for off in [-.803,.868]:
            b.rod([s*.18,.038,off],[s*.267,.038,off],.162,_TYRE,m=14,cap=True)
    for z in [-.707,.017]:
        b.box([0,.635,z],[1.069,.123,.416],"8a4750",GLAZE,bevel=.052)
        b.box([0,.847,z-.157],[1.059,.535,.102],"b34c4a",GLAZE,rx(-.151),.041)
        b.rod([-.531,.931,z+.29],[.531,.931,z+.29],.023,_GRIP,m=8)
    b.box([0,1.839,0],[1.502,.108,1.64],c,METAL,bevel=.045)
    b.box([0,1.909,0],[1.267,.061,1.339],_YELLOW,METAL,bevel=.024)


def _skyjet(b):
    path=[(-54,4.321,-37.32),(-50,4.321,-37.32),(-43,4.321,-37.32),(-36,4.321,-37.32),
          (-28,4.321,-37.32),(-20,4.282,-37.32),(-14,4.252,-37.721),(-9.694,4.163,-41.962),
          (-8.573,4.124,-49.526),(-8.502,4.122,-56.18),(-5.142,4.137,-62.671),
          (-1.326,4.184,-68.274),(.725,4.382,-78.625),(.469,4.397,-94.728),(-3.743,4.342,-101.093),
          (-16,4.327,-103.85),(-30,4.344,-103.73),(-45,4.337,-103.566),(-56,4.348,-101.097),
          (-61,4.286,-94),(-61.677,4.313,-84.61),(-61.693,4.284,-65.521),(-61.359,4.277,-50.617),
          (-60.463,4.291,-42.076)]
    p,x,up,fwd=_course(path,.538)
    for h,r,c in [(0,.109,"8193a6"),(-.354,.098,"6c7d95")]:
        _loop_tube(b,p+up*h,x,up,r,c,m=9)
    for j,v in enumerate(p):
        b.rod(v,v-up[j]*.374,.038,"8796a6",m=6)
        if j%2==0:
            b.rod(v-up[j]*.357,p[(j+1)%len(p)],.024,_SILVER,m=6)
        if j%12:continue
        if -54.718<v[0]<-29.332 and abs(v[2]+37.32)<1.524:continue
        co=(_BLUE,_YELLOW,_GREEN,_PINK,"7fb5cb")[(j//12)%5]
        x0,z0=v[0],v[2]
        b.rod([x0,0,z0],v-Y*.431,.128,co,m=14)
        b.rod(v-Y*.687,v-Y*.332,.171,co,m=14)
        _disc(b,[x0,0,z0],.227,.134,"9ba1a5",STONE,m=12)
        b.barrier(x0,z0,.811,.811)
    for j in [round(.173*len(p)),round(.646*len(p)),round(.822*len(p))]:
        with b.at(p[j]+Y*.224,atan2(fwd[j,0],fwd[j,2])):_jet(b,_RIDE[j%8])
    y=4.127
    b.box([-42.346,y-.14,-35.513],[23.68,.281,6.005],_BLUE,METAL)
    b.box([-42.346,y-.018,-34.514],[23.701,.051,3.996],_SILVER,METAL)
    for x0 in np.linspace(-54.037,-30.627,17):
        b.box([x0,y-.289,-35.6],[.127,.236,5.997],"2b5881",METAL)
    for j,x0 in enumerate([-53.829,-50.648,-46.655,-41.08,-36.347,-31.094]):
        for s in TWO:
            z=-35.597+s*2.468
            _disc(b,[x0,0,z],.16,y-.109,[_PINK,_BLUE,_WHITE,_GREEN,_YELLOW,_ORANGE][j],m=11)
            b.rod([x0,y-1.221,z],[x0,y-.194,z-1.111*s],.086,_SILVER,m=9)
            b.barrier(x0,z,.717,.717)
    for x in [-49.117,-36.124]:
        with b.at([x,4.534,-37.32],pi/2):_jet(b,_RED)
    with b.at([0,y,0]):_canopy(b,-42.359,3.249,-35.474,23.718,6.03,_YELLOW,("b2b6af",_SILVER),3.588)
    shelter(b,-42.366,-35.477,23.694,6.013,7.27,3.92,False)
    b.roof(-42.348,-35.513,23.629,5.994)
    for x0 in [-54.153,-30.506]:
        _fence(b,[x0,y,-36.437],[x0,y,-32.556],_WHITE,1.108,True,True)
    for u,v in [(-54.168,-50.275),(-47.822,-30.521)]:
        _fence(b,[u,y,-32.562],[v,y,-32.562],_WHITE,1.092,True,True)
    _fence(b,[-54.123,y,-36.274],[-30.474,y,-36.274],_BLUE,1.02,False,True)
    _face(b,[-42.464,4.851,-32.481],4.216,.589,"スカイジェット",_BLUE,_WHITE,lit=True)
    b.walk(rect(-54.152,-36.284,-30.512,-32.497),y)
    steps(b,[-49.024,0,-25.61],0,2.415,23,y/23,.3,_WHITE,METAL,True,edge=_SILVER)
    for xx in [-50.206,-47.842]:b.barrier(xx,-29.238,.349,6.821)
    # Small return-trolley garage occupies the underside of the steel deck.
    b.box([-38.611,1.488,-34.513],[15.378,2.976,3.503],"f4d378",METAL)
    b.metadata.setdefault("lowBlocks",[]).append([-38.611,-34.513,15.716,3.877,0,3.266])
    for x0 in [-44.54,-41.517,-38.495,-35.473,-32.452]:
        b.box([x0,1.344,-32.724],[2.743,2.683,.166],"9aa9ac",METAL)
        for i in range(16):
            b.box([x0,.111+i*.164,-32.636],[2.675,.129,.027],"bfcbc9",METAL)
        b.box([x0,.92,-32.61],[.193,.062,.036],_GRIP,METAL)
    for s in TWO:
        b.rod([-30.597,7.256,-35.448],[-30.597,7.926,-35.448],.027,_GRIP,m=8)
        b.rod([-30.597,7.783,-35.454],[-30.597,7.716,-35.454+s*.316],.081,_GRIP,s=.207,m=12)
        b.rod([-30.597,7.728,-35.454+s*.29],[-30.597,7.716,-35.454+s*.326],.201,_SILVER,m=12,cap=True)

def _camel(b):
    dots=[(39,3.4,-54),(39,3.4,-48),(39,3.4,-42),(39,3.4,-36),(39,3.4,-30),
          (40,4.55,-20),(48,8.948,-9),(53,13.21,5),(61,16.521,17),
          (73,15.233,10),(74,8.917,-10),(70,8.793,-44),(58,13.03,-57),
          (39,15.234,-63),(23,13.112,-63),(15,10.039,-56),(22,7.069,-48),
          (35,8.911,-48),(45,9.862,-36),(52,8.437,-25),(61,6.283,-24),
          (65,5.113,-40),(59,4.112,-55),(47,3.986,-61),(40,3.419,-59)]
    p,x,up,fwd,piers=_coaster(b,dots,True)
    climb=np.flatnonzero((p[:,2]>-24)&(fwd[:,2]>.294)&(p[:,0]<61)&(p[:,1]>4.04))
    # Chain lift and operator catwalk over the first crest.
    for j in climb:
        q=p[j]-x[j]*1.053
        v=q-up[j]*.19
        b.box(v,[.551,.078,.58],"a37963",METAL,np.stack([x[j],up[j],fwd[j]],1))
        b.rod(p[j]-up[j]*.021,p[(j+1)%len(p)]-up[(j+1)%len(p)]*.021,.069,_GRIP,m=7)
        if not j%3:
            b.rod(v-x[j]*.226,v-x[j]*.226+Y*.939,.027,_RED,m=7)
        if j+1 in climb:
            t=p[j+1]-x[j+1]*1.279-up[j+1]*.19
            for y in [.438,.935]:
                b.rod(v-x[j]*.226+Y*y,t+Y*y,.029,_RED,m=7)
    # Braced portal over the west return curve. Span the queue below it.
    for j,q in enumerate(p):
        if j%11 or q[0]<16 or q[0]>36 or q[2]>-60:continue
        v=q[0]
        a=V(v,q[1]-.764,-59.211)
        t=V(v,q[1]-.764,-64.031)
        b.rod(a,t,.16,_WHITE,m=11)
        b.rod((a+t)*.5,q-up[j]*.384,.161,_SILVER,m=9)
        for base in [a,t]:
            b.rod(base*[1,0,1],base,.194,_WHITE,m=11)
            b.box(base*[1,0,1]+Y*.146,[.834,.292,.834],"a9b4ae",STONE)
            b.barrier(base[0],base[2],1.13,1.13)
            b.rod(base-Y*1.671,base+norm(a+t-2*base)*1.376,.086,_WHITE,m=8)
    # The roller train waits on the level brake run.
    for i in range(8):
        with b.at([39,3.4,-34.89-i*2.261]):
            b.box([0,.313,0],[1.677,.277,2.126],_RED,METAL,bevel=.069)
            b.box([0,.498,0],[1.694,.227,2.091],_WHITE,GLAZE,bevel=.077)
            for s in TWO:
                for q in [-.675,.675]:
                    b.rod([s*.472,.107,q],[s*.703,.107,q],.114,_TYRE,m=12,cap=True)
                    b.rod([s*.629,-.085,q],[s*.514,-.085,q],.072,_GRIP,m=9,cap=True)
                b.box([s*.788,.696,0],[.124,.518,1.997],_WHITE,GLAZE,bevel=.052)
                b.box([s*.86,.746,0],[.022,.097,1.94],_RED,METAL)
                for z in [-.446,.381]:
                    b.box([s*.359,.674,z],[.667,.153,.51],_WINE,GLAZE,bevel=.041)
                    b.box([s*.359,.966,z-.245],[.661,.715,.157],_WINE,GLAZE,rx(-.124),.047)
                    for h in [-.258,.258]:
                        b.rod([s*.359+h,.601,z+.256],[s*.359+h,.974,z+.129],.021,_GRIP,m=7)
                    b.rod([s*.359-.258,.974,z+.129],[s*.359+.258,.974,z+.129],.032,_GRIP,m=7)
            if not i:
                b.ellipsoid([0,.74,.971],[.837,.381,.49],_WHITE,GLAZE,21,9)
                b.ellipsoid([0,.751,1.128],[.154,.347,.369],_RED,GLAZE,14,7)
    # Covered loading deck and stairs. It is viewed from the adjacent concourse.
    with b.at([35.362,0,-42.364],-pi/2):
        b.box([0,1.87,0],[23.471,3.74,5.359],"b4b9ac",METAL)
        b.box([0,3.707,0],[23.495,.162,5.461],_SILVER,METAL)
        with b.at([0,3.771,0]):_canopy(b,0,2.924,0,23.788,5.417,_WHITE,(_RED,_YELLOW))
        _fence(b,[-11.631,3.761,2.577],[11.633,3.761,2.577],_WHITE)
        _face(b,[0,5.944,2.763],10.174,.714,"スーパーキャメルコースター",_RED,_BONE,lit=True)
        for s in TWO:
            for j in range(20):
                b.box([s*(11.866+.273*j),1.821-.092*j,1.239],[.28,3.652-.184*j,2.417],"9facae",METAL)
                b.box([s*(11.866+.273*j),3.665-.184*j,1.239],[.278,.031,2.441],_SILVER,METAL)
            for z in [.062,2.436]:
                b.rod([s*11.738,4.622,z],[s*17.193,1.021,z],.033,_WHITE,m=9)
                for j in range(6):
                    b.rod([s*(11.812+1.054*j),3.622-.704*j,z],[s*(11.812+1.054*j),4.592-.704*j,z],.023,_WHITE,m=8)
        b.barrier(0,-.451,34.909,6.683)
    b.roof(35.362,-42.364,5.489,23.816)
    _booth(b,[30.483,0,-48.349],-pi/2,_RED,"5 枚",True)


def _pedal_track(b):
    dots=_PEDAL_PATH
    p,x,up,fwd=_course(dots,.601)
    for h in [0,.375]:_loop_tube(b,p-up*h,x,up,.048,_BLUE,m=8)
    for j,v in enumerate(p):
        b.rod(v,v-up[j]*.389,.036,_BLUE,m=6)
        if j%8==0:
            b.rod(v*[1,0,1],v-up[j]*.381,.102,_YELLOW,m=10)
            b.rod(v*[1,0,1],v*[1,0,1]+Y*.426,.145,_GREEN,m=10)
    for j in np.linspace(2,len(p)-9,7).astype(int):
        with b.at(p[j],atan2(fwd[j,0],fwd[j,2])):
            b.box([0,.187,0],[1.24,.11,1.323],_RED,METAL,bevel=.027)
            for s in TWO:
                b.box([s*.306,.456,-.286],[.531,.202,.36],_TYRE,METAL,bevel=.061)
                b.box([s*.306,.714,-.417],[.531,.568,.113],_TYRE,METAL,bevel=.038)
                b.rod([s*.53,.219,-.406],[s*.53,1.782,-.387],.026,_GRIP,m=7)
                b.rod([s*.367,.128,.447],[s*.367,.751,.336],.023,_SILVER,m=7)
                b.rod([s*.367-.162,.751,.336],[s*.367+.162,.751,.336],.026,_GRIP,m=7)
            b.ellipsoid([0,1.813,0],[.963,.132,1.004],_RIDE[j%8],GLAZE,14,7)


def _kart(b,p,a,c,j):
    with b.at(p,a):
        for s in TWO:
            for z in [-.671,.636]:
                b.rod([s*.501,.154,z],[s*.686,.154,z],.157,_TYRE,m=15,cap=True)
                b.rod([s*.659,.154,z],[s*.691,.154,z],.084,_SILVER,m=12,cap=True)
                _disc(b,[s*.703,.126,z],.081,.091,_TYRE,m=12)
                _disc(b,[s*.703,.217,z],.046,.021,_SILVER,m=9)
            x=s*.284
            b.box([x,.361,-.204],[.493,.137,.511],_TYRE,METAL,bevel=.047)
            b.box([x,.64,-.487],[.511,.707,.153],_TYRE,METAL,rx(-.185),.046)
            for y in range(6):
                b.box([x,.464+.088*y,-.374-y*.017],[.413,.052,.038],"515059",METAL,bevel=.014)
            b.box([s*.568,.291,-.046],[.099,.21,1.177],c,GLAZE,bevel=.041)
            b.rod([s*.652,.148,-.851],[s*.649,.148,.824],.038,_SILVER,m=9)
        b.box([0,.156,0],[1.304,.124,1.938],_GRIP,METAL,bevel=.037)
        b.ellipsoid([0,.293,.639],[.637,.237,.526],c,GLAZE,19,9)
        b.ellipsoid([0,.289,-.803],[.621,.203,.322],c,GLAZE,17,8)
        for s in TWO:
            b.ellipsoid([s*.32,.384,.807],[.092,.107,.334],_YELLOW if j%2 else _BONE,GLAZE,13,7,rot(.181*s)@rx(.317))
            b.tube([(s*.648,.147,.751),(s*.603,.144,.986),(s*.443,.153,1.169),
                    (0,.15,1.213)],.042,_SILVER,METAL,m=7,fac=2)
        b.rod([-.269,.309,.424],[-.269,.616,.146],.032,_GRIP,m=9)
        b.ring([-.269,.623,.132],.171,.022,_TYRE,METAL,20,6,rx(-.735))
        for t in _circle(3):
            b.rod([-.269,.623,.132],V(-.269,.623,.132)+rx(-.735)@V(.17*cos(t),0,.17*sin(t)),.016,_GRIP,m=7)
        b.box([0,.34,-.971],[.316,.134,.061],_BONE,METAL)


def _go_karts(b):
    # Low double rails and island curbs surround the continuous kart circuit.
    pts=_KART_PATH
    center=np.array([[u,.028,v] for u,v in pts])
    p,x,up,fwd=_course(center,.543)
    lane=p[:,None]+x[:,None]*np.linspace(-2.49,2.49,6)[None,:,None]
    b.grid(np.concatenate([lane,lane[:1]]),"877e77",PAVING,n=Y,
           uv=np.concatenate([lane,lane[:1]])[...,[0,2]])
    for s in TWO:
        q=p+x*2.376*s
        _loop_tube(b,q+Y*.075,x,up,.089,_WINE if s<0 else _BONE,m=8)
        _loop_tube(b,q+Y*.337,x,up,.051,"dd723b",m=8)
        for j in range(0,len(q),3):
            b.rod(q[j],q[j]+Y*.342,.037,_BONE,m=6)
    for j in range(0,len(p),4):
        b.box(p[j]+Y*.003,[.084,.005,.867],"f3c969",PLAIN,atan2(fwd[j,0],fwd[j,2]))
    for j in [27,102,229]:
        _kart(b,p[j],atan2(fwd[j,0],fwd[j,2]),_RIDE[j%8],j)
    # Short sheltered inspection lane, parallel to the public side of the course.
    with b.at([24.089,0,-69.908],-.12):
        bed(b,0,0,16.764,7.994,"8b8580",PAVING,.035)
        _canopy(b,0,3.514,0,16.926,7.997,_WHITE,(_WHITE,"414654"),5.687)
        for i in range(6):
            for j in range(16):
                b.box([.986*(j-7.5),3.552,-3.188+i*1.281],[.986,.037,1.28],
                      _WHITE if (i+j)%2 else "454653",METAL)
        for j,x0 in enumerate([-3.72,-.73,2.29,5.304]):
            for i,z0 in enumerate([-1.637,1.483]):
                _kart(b,[x0,.041,z0],(-1)**i*.058,_RIDE[(j+4*i)%8],i+j)
                for side in TWO:
                    b.box([x0+side*.976,.037,z0],[.083,.006,2.612],_BONE)
        _booth(b,[-7.252,.033,.997],0,"687271","4 枚")
        _face(b,[0,3.118,4.044],4.714,.556,"ゴーカート",_WHITE,_RED,lit=True)
        for side in TWO:
            _fence(b,[side*8.247,0,-3.864],[side*8.247,0,3.864],_WHITE,1.009,False)
            _fence(b,[side*1.239,0,3.883],[side*8.229,0,3.883],_YELLOW,.929,False)
        b.barrier(0,0,17.284,8.395)
    b.roof(24.089,-69.908,16.921,7.997,-.12)

def _fishing(b):
    # Concrete fishing basin, covered pegs and an equipment counter in the NW corner.
    with b.at([-45.523,0,-93.727]):
        b.box([0,.089,0],[21.766,.178,14.428],"91887e",STONE)
        b.polygon(rect(-10.461,-6.729,10.461,6.729),.212,"367790",WATER)
        for s in TWO:
            b.box([0,.196,s*6.997],[21.757,.392,.547],"d1c6b0",STONE)
            b.box([s*10.695,.196,0],[.528,.392,13.852],"d1c6b0",STONE)
            _fence(b,[-10.795,.391,s*6.978],[10.789,.391,s*6.978],_BLUE,.751,False)
            _fence(b,[s*10.695,.39,-6.832],[s*10.695,.39,6.832],_SILVER,.689,False)
            with b.at([s*12.176,0,0],s*pi/2):
                _canopy(b,0,2.634,0,13.984,2.841,_WHITE,(_BLUE,_WHITE),3.316)
                for i in range(10):
                    x=(i-4.5)*1.214
                    _disc(b,[x,0,.133],.146,.079,_GRIP,m=11)
                    _disc(b,[x,.079,.133],.042,.352,_SILVER,m=9)
                    _disc(b,[x,.389,.133],.211,.088,_BLUE if i%2 else _YELLOW,GLAZE,m=14)
                    if i%3==0:
                        _disc(b,[x+.328,.013,.005],.139,.248,_SILVER,m=14)
                        _disc(b,[x+.328,.263,.005],.122,.009,_BLUE,m=14)
                        b.ring([x+.328,.265,.005],.139,.012,_SILVER,METAL,14,6,rx(pi/2))
                        b.tube([(x,.263,-.474),(x,.713,-1.112),(x,1.231,-1.776),
                                (x,1.469,-2.382),(x,1.617,-3.186)],
                               [.021,.017,.013,.008,.005],"734d36",WOOD,6,fac=2)
                        b.rod([x,1.617,-3.186],[x,.261,-3.177],.002,_GRIP,m=5)
                        b.ellipsoid([x,.255,-3.177],[.026,.062,.026],_RED,GLAZE,8,5)
            b.roof(-45.523+s*12.176,-93.727,2.838,13.984)
            b.barrier(s*12.177,0,1.551,14.038)
        b.barrier(0,0,22.143,14.749)
        _face(b,[0,1.414,7.103],3.74,.617,"つ り ぼ り",_WHITE,_BLUE,lit=True)
        for u in [-1.537,1.537]:
            b.rod([u,.21,7.041],[u,1.655,7.041],.033,_BLUE,m=8)
        _booth(b,[8.915,0,7.769],0,_BLUE,"受 付",True)
        for j in range(49):
            x=U(-9.638,9.651);z=U(-6.318,6.317)
            b.ellipsoid([x,.214,z],[U(.025,.068),.003,U(.079,.168)],"a8caca",FOAM,7,4,U(-1,1))
    # Small platform railway beside the pool.
    p,x,up,fwd=_course([(-69.28,.162,-63),(-69.318,.162,-81.43),(-68.46,.162,-91.687),
                         (-64.37,.162,-92.61),(-62.94,.162,-83.23),(-62.91,.162,-62.68),
                         (-64.65,.162,-57.75),(-67.74,.162,-58.09)],.454)
    for s in TWO:_loop_tube(b,p+x*.322*s,x,up,.031,"736f67",m=7)
    for j,v in enumerate(p):
        b.box(v-Y*.079,[1.107,.085,.151],"87674b",WOOD,np.stack([x[j],up[j],fwd[j]],1))
    for j in range(4):
        z=-69.125-j*2.116
        with b.at([-62.927,0,z]):
            c=(_BLUE,_GREEN,_RED,_YELLOW)[j]
            b.box([0,.397,0],[1.109,.213,1.989],c,METAL,bevel=.039)
            for s in TWO:
                for v in [-.664,.664]:
                    b.rod([.161*s,.257,v],[.483*s,.257,v],.18,_TYRE,m=11,cap=True)
                    b.rod([.435*s,.257,v],[.492*s,.257,v],.128,_RED,m=11,cap=True)
                for v in [-.759,.759]:
                    b.rod([s*.499,.487,v],[s*.499,1.822,v],.033,c,m=7)
                b.box([s*.503,.685,0],[.08,.472,1.698],c,METAL)
                b.box([s*.503,1.073,0],[.08,.08,1.678],GILT,METAL)
            b.box([0,1.831,0],[1.306,.135,2.008],_BONE,METAL,bevel=.034)
            for v in [-.611,.177]:
                b.box([0,.728,v],[.929,.138,.307],_WINE,GLAZE,bevel=.032)
                b.box([0,.937,v-.129],[.924,.451,.106],_WINE,GLAZE,bevel=.028)
            if not j:
                b.rod([0,.851,.491],[0,.851,1.114],.356,_RED,m=18,cap=True)
                _button(b,[0,.851,1.124],.237,.041,GILT,m=17)
                _disc(b,[0,1.134,.856],.134,.374,_TYRE,m=13)
                _disc(b,[0,1.503,.856],.182,.079,_RED,m=13)
        b.barrier(-62.927,z,1.651,2.289)
    for x0 in [-70.494,-61.207]:
        _fence(b,[x0,0,-94.993],[x0,0,-56.239],"8b7149",.849,False,True)
    for z in [-94.993,-56.239]:
        _fence(b,[-70.494,0,z],[-61.207,0,z],"987555",.852,False,True)
    _face(b,[-61.145,1.131,-72.339],2.764,.573,"おとぎ列車",_RED,_BONE,pi/2)
    for z in [-73.291,-71.411]:
        b.rod([-61.239,0,z],[-61.239,1.274,z],.037,_RED,m=7)


def _ground(b):
    # One uninterrupted weathered asphalt surface. AO and grain are continuous
    # at the draw-batch boundary. There is no tile atlas on the outdoor ground.
    x,z=np.meshgrid(np.linspace(-77,81,199),np.linspace(-116,34.4,189))
    p=np.stack([x,x*0,z],-1)
    value=.967+.017*np.sin(x*.16+z*.427)+.011*np.cos(x*.547-z*.173)+.014*np.sin(x*.414-z*.357)
    value+=.027*np.cos(z*.121-x*.119)
    b.grid(p,"9e9183",PAVING,uv=p[...,[0,2]],n=Y,shade=value.ravel(),group="terrain")
    b.polygon(rect(-340,-337,337,339),-.153,"8a9c67",MOSS,group="far")
    b.polygon(rect(-85,-127,88,63),-.068,"918b7e",PAVING,group="far")
    # Independently navigable station deck and small coaster platform are
    # registered later, on top of this lower surface.
    b.walk(Polygon([(-74.364,27.482),(-74.364,-52.389),(-63.843,-54.892),
                    (-60.944,-57.827),(-60.942,-104.74),(-30.277,-104.74),
                    (-30.277,-86.418),(-24.818,-75.034),(-16.961,-70.175),(-6.765,-68.713),
                    (4.442,-66.543),(14.528,-64.658),(17.612,-65.812),(28.476,-64.23),
                    (33.861,-60.682),(33.861,-24.895),(37.181,-18.831),(37.181,-.423),
                    (16.081,-.423),(16.081,8.919),(-4.487,8.919),(-4.487,23.113),
                    (-37.912,23.113),(-37.912,27.482)]))
    # Drain slots and access covers follow the paving edge, away from doorways.
    for x0,z0,span,a in [(-23.918,-2.336,31.07,0),(-53.118,-2.336,17.28,0),
                         (17.987,-17.374,29.414,pi/2),(-62.663,4.132,29.66,pi/2),
                         (-5.803,-17.621,29.834,pi/2)]:
        with b.at([x0,0,z0],a):
            b.box([0,.006,0],[span,.013,.191],"72726d",METAL)
            for x1 in np.arange(-span/2+.04,span/2-.027,.082):
                b.box([x1,.013,0],[.032,.004,.139],"4d5253",METAL)
    for x0,z0 in [(-53.06,-8.42),(-26.228,-34.73),(15.338,-44.619),(-29.886,-61.866),(24.681,-19.983)]:
        _disc(b,[x0,0,z0],.337,.014,"625c55",METAL,m=32)
        for r in [.311,.203,.116]:b.ring([x0,.016,z0],r,.006,_GRIP,METAL,32,5)
        for t in _circle(12):
            b.rod([x0+.122*sin(t),.012,z0+.122*cos(t)],[x0+.291*sin(t),.012,z0+.291*cos(t)],.007,_SILVER,m=5)


def _planter_rim(b,r,tones):
    """Radiused, staggered wedge courses with individual sloped shoulders."""
    _disc(b,O,r*.971,.178,"806653",PAVING,m=64)
    _disc(b,[0,.168,0],r*.935,.067,"6e5841",MOSS,m=64)
    # The same 22 brick tones as the previous layout feed all three courses.
    for row,(y0,y1,outer,tone) in enumerate([(0,.092,.993,.776),(.092,.179,1.,.89),(.179,.29,1.042,1.)]):
        count=22 if row==2 else 25
        for j in range(count):
            step=tau/count
            a=step*(j+.5*(row%2))
            t=np.linspace(a+.0028/r,a+step-.0028/r,5)
            profile=[(r*.913,y0+.004),(r*outer-.008,y0+.004),
                     (r*outer,y0+.012),(r*outer,y1-.009),
                     (r*outer-.009,y1),(r*.915,y1),(r*.906,y1-.008),(r*.906,y0+.009)]
            xyz=np.array([np.stack([u*np.cos(t),v+0*t,u*np.sin(t)],-1) for u,v in profile])
            c=C("c58b6d")*(tone*tones[(j+row*7)%22])
            # Separate normals at course bevels make the top and front read as stone.
            parts=np.concatenate([xyz,np.roll(xyz,-1,0)],1).reshape(len(profile),2,5,3)
            normal=norm(np.cross(parts[:,1]-parts[:,0],np.gradient(parts[:,0],axis=1)))
            faces=10*np.arange(len(parts))[:,None]+grid_faces(5,2).reshape(1,-1)
            b.add(parts,faces,c,BRICK,normals=np.repeat(normal[:,None],2,axis=1),
                  uv=parts[...,[0,2]]+parts[...,1:2])
            for k,sign in [(0,-1),(-1,1)]:
                v=xyz[:,k]
                b.add(v,[[0,q,q+1] for q in range(1,len(v)-1)],C(c)*.87,BRICK,
                      sign*V(-sin(t[k]),0,cos(t[k])))


def _bed_blossom(b,p,r,c,phase):
    """Modelled calyx, folded blades and five cupped petals on a rooted stem."""
    bottom=p*[1,0,1]+Y*.213
    leaf=("608545","839647","638750","7a9147")[int(phase*11)%4]
    stem=bottom+V(r*.28*cos(phase),0,r*.28*sin(phase))
    b.rod(stem,p,.0047,leaf,STEM,s=.0032,m=5)
    for j in range(2):
        with b.at(stem+(p-stem)*(.27+.28*j),phase+j*2.869):
            b.grid([[[-.005,0,0],[0,.001,0],[.005,0,0]],
                    [[-.021,.034,.037],[0,.041,.036],[.021,.034,.037]],
                    [[-.003,.044,.087],[0,.045,.091],[.003,.044,.087]]],leaf,GLAZE)
    # A single mesh carries all five petal blades, including the pale throat.
    with b.at(p,rot(phase)@rx(.262+.171*sin(phase))):
        petal=np.array([[[-.074,0,.078],[0,.07,.104],[.074,0,.078]],
                        [[-.47,.192,.602],[0,.245,.603],[.467,.192,.602]],
                        [[-.279,.412,.913],[0,.378,1.01],[.278,.412,.913]]])*r
        v=np.stack([petal@rot(a).T for a in _circle(5)])
        faces=9*np.arange(5)[:,None]+grid_faces(3,3).reshape(1,-1)
        b.add(v,faces,c,CLOTH,np.stack([normal_grid(t) for t in v]),
              shade=np.tile([.863,.941,.861,.962,1,.964,1.053,1.081,1.047],5))
        b.ellipsoid([0,r*.189,0],[r*.275,r*.17,r*.275],"f4c55c",GLAZE,8,4)


def _planting(b,p,r,h,tree=False):
    # Preserve the original layout random sequence, including the grass sprays.
    colors=("bc5e80","f7d6ba","e7a35c","e6c75e","c57180","c5cde7","f5e8d1")
    with b.at(p):
        _planter_rim(b,r,[U(.929,1.056) for _ in range(22)])
        phase=p[0]*1.37-p[2]*.851
        if tree:
            bush_tree(b,[0,.219,0],h,kind=choose([LEAF,CHERRY,MAPLE]),quality=.782)
        else:
            # Keep the radius governing hedge()'s sample count unchanged.
            hedge(b,[0,.312,0],[r*.674,h*(.864+.122*sin(phase)),r*.739],
                  ("567139","638742","4e7746","718c35")[int(abs(phase*8))%4],quality=1.165)
        for j,a in enumerate(_circle(12)):
            angle=a+.061*cos(phase+3*a)
            reach=r*(.706+.044*sin(phase+a*4))
            v=V(reach*cos(angle),.236,reach*sin(angle))
            grass(b,v,[.208,.149],n=11,h=.164+.049*sin(angle*3+phase),
                  c=("75903d","638647","869f4f","5a783c")[(j//2)%4])
            for k in range(4):
                p0=v+[U(-.117,.117),U(.121,.266),U(-.117,.117)]
                hue=choose([0,1,2,3])
                accent=colors[(j//3+int(abs(phase))+int(hue==2))%len(colors)]
                _bed_blossom(b,p0,.049+.011*sin(j+phase+k*4.249),accent,phase+j*3.711+k*1.147)
        b.barrier(0,0,1.797*r+.31,1.797*r+.31)


def _carousel_border(b):
    """Clipped evergreens in the original intervals, each rooted in a low
    sandstone collar. Radius .485 fixes the downstream numpy sampling count."""
    palette=("587b35","597937","718e3d","486940","789443","587939")
    for j in range(13):
        a=pi*(-.389+j*.057)
        x=1+sin(a)*9.42
        z=-55+cos(a)*9.42
        phase=j*2.399963+.385
        h=.413+.105*sin(phase)+.038*cos(phase*.43)
        with b.at([x,0,z],a):
            b.lathe(O,[(.004,.346),(.018,.372),(.089,.378),(.104,.367),(.105,.322),
                       (.064,.307),(.062,.001)],"aa886b",PAVING,m=32)
            _disc(b,[0,.071,0],.318,.017,"706144",MOSS,m=28)
            b.rod([0,.071,0],[0,.303,0],.034,"624336",BARK,s=.019,m=9)
            for k in range(4):
                v=V(.262*sin(phase+k*1.571),.327+.039*cos(k+phase),.23*cos(phase+k*1.571))
                b.rod([0,.133,0],v,.017,"664b39",BARK,s=.008,m=6)
                # The inner mass is recessed below the fine atlas leaves.
                b.ellipsoid(v*[.86,.94,.79],[.136,h*.421,.124],C(palette[j%6])*.779,MOSS,10,6)
            hedge(b,[.031*sin(phase),.069+.752*h,.018*cos(phase)],
                  [.485,h,.399+.061*sin(phase)],palette[j%6],quality=.897)
        b.barrier(x,z,1.044,1.037)


def _lamp(b,p,a=0):
    with b.at(p,a):
        b.lathe(O,[(0,.189),(.131,.194),(.168,.146),(.689,.101),(.708,.068),
                   (3.672,.048),(3.721,.113),(3.794,.113)],"426e73",METAL,m=12)
        for s in TWO:
            b.tube([(0,3.298,0),(s*.385,3.368,0),(s*.632,3.599,0),(s*.698,3.829,0)],.041,"427578",METAL,m=8,fac=2)
            _disc(b,[s*.701,3.796,0],.135,.083,"3e7874",m=12)
            b.ellipsoid([s*.704,4.036,0],[.218,.233,.218],_BONE,LIT,13,7)
        b.light([0,3.981,0],7.516,"ffd9a2",.437)
        b.barrier(0,0,.687,.687)


def _midway(b):
    for x,z,r,h,tree in [(-27.355,-10.773,1.223,5.771,True),(-54.447,-10.154,1.53,6.439,True),
                         (-22.921,-7.09,1.393,4.841,True),(-11.527,-11.138,1.136,.893,False),
                         (13.74,-44.377,1.512,5.391,True),(21.847,-16.993,1.412,5.767,True),
                         (-44.184,2.013,1.526,6.091,True),(-68.998,17.151,1.457,5.383,True),
                         (-57.854,18.062,1.195,4.867,True),(7.146,-63.783,.991,.632,False),
                         (-34.966,-84.243,.883,.661,False),(-5.158,-47.316,.878,.612,False)]:
        _planting(b,[x,0,z],r,h,tree)
    for x,z,a in [(-60.192,-1.122,0),(-56.687,-26.142,0),(-44.54,-32.374,0),
                  (-24.412,-39.079,0),(-18.389,-3.744,.389),(-2.832,-39.848,0),
                  (26.817,-57.236,.821),(28.877,-28.353,0),(-58.667,-61.972,pi/2)]:
        _lamp(b,[x,0,z],a)
    for j,z in enumerate([-3.79,-1.47,.87,3.174,5.441,7.763,10.038,12.371,14.639]):
        if z<0:continue
        _bench(b,[-38.832,0,z],-pi/2,_BLUE,False)
    with b.at([-37.711,0,11.645],-pi/2):
        for j in range(12):
            u=(j-5.5)*1.881
            b.box([u,2.12,0],[1.58,1.702,.13],_BONE,METAL)
            b.box([u,2.146,.071],[1.44,1.533,.081],_WINDOW,WINDOW)
            b.box([u,2.164,.13],[.061,1.561,.077],_SILVER,METAL)
            b.box([u,2.251,.129],[1.446,.047,.043],_WHITE,METAL)
        b.box([0,3.354,1.024],[23.164,.083,2.21],_RED,METAL,rx(.145))
        for j in range(36):
            b.box([(j-17.5)*.641,3.114,2.111],[.641,.197,.083],_YELLOW if j%2 else _BONE,METAL)
        _face(b,[0,3.819,.298],8.491,.673,"ゲームコーナー",_RED,_WHITE,lit=True)
    b.roof(-38.821,11.688,2.27,23.107)
    for x in [-61.364,-46.414]:
        _disc(b,[x,0,24.943],.239,5.912,_BLUE,m=18)
        _disc(b,[x,0,24.943],.48,.218,_WHITE,m=15)
        b.ellipsoid([x,6.066,24.943],[.444,.466,.444],_YELLOW,GLAZE,14,8)
        b.barrier(x,24.943,1.123,1.123)
    for s in TWO:
        _face(b,[-53.828,5.086,24.943+s*.181],15.452,1.219,"手取フィッシュランド",_RED,_BONE,0 if s>0 else pi,True)
    for x in np.arange(-71.2,-39.381,2.417):
        b.rod([x,0,27.613],[x,.818,27.613],.059,_SILVER,m=8,cap=True)
        _disc(b,[x,.682,27.613],.062,.088,_YELLOW,m=9)
    _booth(b,[-65.18,0,23.951],pi,_RED,"案 内",True)
    for x in [-70.3,-69.116,-67.932]:_vending(b,[x,0,22.273],pi,_RIDE[int(abs(x))%8])
    # Portal structure, rider controls and safety placards beside the Camel lift.
    with b.at([32.676,0,-42.364],-pi/2):
        for j in range(9):
            x=(j-4)*2.471
            b.box([x,1.81,.056],[2.349,3.569,.106],_WHITE,METAL)
            b.box([x,1.793,.113],[2.214,3.372,.039],"cad6ce",METAL)
            b.box([x,2.968,.142],[2.033,.729,.029],"647b91",WINDOW)
            b.box([x,2.968,.164],[.091,.769,.021],_WHITE,METAL)
            b.box([x,.73,.151],[2.239,.319,.051],"dd6742",METAL)
            if j%2:
                for i in range(7):
                    b.box([x,1.314+i*.131,.173],[1.961,.103,.077],"c2c6b8",METAL,rx(.118))
        _face(b,[0,2.216,.261],4.186,.486,"スーパーキャメルコースター",_RED,_BONE)
    _carousel_border(b)


def _small_rides(b):
    # The little radial ride sits in the gap between the monorail station and
    # flying chairs. Bent steel arms and individual foot rests, no mascot panel.
    with b.at([-30.231,0,-24.879]):
        _round_fence(b,3.291,_BLUE,n=16,h=.826)
        _disc(b,O,3.231,.143,"4eb4bc",GLAZE,m=40)
        b.lathe(O,[(.142,.571),(.318,.692),(.41,.648),(1.273,.446),
                   (1.586,.418),(1.73,.213)],_RED,GLAZE,m=21)
        for j,a in enumerate(_circle(8)):
            with b.at(O,a):
                co=(_RED,_BLUE,_AQUA,_YELLOW)[j%4]
                b.tube([(0,1.243,.239),(0,1.087,.866),(0,.656,1.281),
                        (0,.749,1.708),(0,1.101,2.084),(0,.778,2.48)],
                       [.133,.111,.081,.076,.078,.091],_NAVY,METAL,m=9,fac=4)
                b.box([0,.473,2.432],[.717,.127,.787],co,GLAZE,bevel=.047)
                b.box([0,.683,2.161],[.724,.53,.103],co,GLAZE,rx(-.082),.022)
                for s in TWO:
                    b.box([s*.333,.607,2.431],[.067,.301,.642],co,GLAZE,bevel=.022)
                    b.rod([s*.303,.624,2.657],[s*.302,.884,2.67],.017,_SILVER,m=6)
                b.rod([-.302,.882,2.669],[.302,.882,2.669],.019,_SILVER,m=7)
                b.box([0,.536,2.417],[.527,.066,.509],_BONE,GLAZE,bevel=.021)
                _star(b,[0,.476,2.838],.093,_YELLOW)
        b.ellipsoid([0,1.842,0],[.465,.444,.462],"f56d35",GLAZE,20,12)
        b.ring([0,1.805,0],.528,.041,_YELLOW,METAL,27,7,rz(.267))
        _star(b,[0,1.903,.46],.186,_BONE,NEON)
    # Shade tables and umbrellas behind the mini-car photo stop.
    for j,(x,z) in enumerate([(-39.171,-47.069),(-39.341,-52.897),(-63.786,14.561),(-49.373,8.941)]):
        with b.at([x,0,z]):
            _disc(b,O,.24,.052,_GRIP,m=12)
            _disc(b,[0,.023,0],.063,2.929,_SILVER,m=12)
            _disc(b,[0,.728,0],.716,.068,"e4c597",WOOD,m=32)
            for k,a in enumerate(_circle(10)):
                with b.at(O,a):
                    u=np.linspace(-pi/10,pi/10,6)
                    d=np.stack([np.sin(u),np.zeros(len(u)),np.cos(u)],axis=1)
                    b.grid([d*.011+Y*2.874,d*.82+Y*2.641,d*1.665+Y*2.242,
                            d*1.67+Y*(2.153-np.cos(u*10)*.038)[:,None]],
                           _BONE if not k%2 else [_RED,_AQUA,_YELLOW,_BLUE][j],CLOTH)
                    b.rod([0,2.666,0],[0,2.211,1.667],.012,_SILVER,m=6)
            for a in _circle(4):
                with b.at(O,a+.325):
                    for u in TWO:
                        for v in TWO:
                            b.rod([u*.198,0,1.154+v*.176],[u*.147,.438,1.154+v*.137],.017,_SILVER,m=7)
                        b.rod([u*.183,.411,1.291],[u*.203,.839,1.364],.02,_SILVER,m=7)
                    b.box([0,.448,1.121],[.475,.072,.454],_BONE,METAL,bevel=.021)
                    b.box([0,.771,1.338],[.457,.216,.068],_BONE,METAL,rx(.128),.022)
            b.barrier(0,0,3.017,3.017)
    # Wayfinding, styled with the same primary-colour enamel as the ticket hut.
    for x,z,a in [(-24.821,-53.29,-1.092),(-56.731,-22.02,.881),(13.683,-53.872,-.977),(-39.372,5.122,-1.326)]:
        with b.at([x,0,z],a):
            _disc(b,O,.154,.307,_SILVER,m=12)
            _disc(b,[0,.301,0],.057,2.974,_BLUE,m=10)
            b.ellipsoid([0,3.287,0],[.136,.137,.136],_YELLOW,GLAZE,12,7)
            for i,(txt,c) in enumerate([("チケット売場",_RED),("大観覧車",_BLUE),("ゲームコーナー",_GREEN)]):
                direction=atan2([x+16,x-46,x+31.471][i],[z+49,z+89,z][i])-a+pi/2
                with b.at([0,3.036-.292*i,0],direction):
                    b.box([.428,0,0],[1.156,.243,.087],c,METAL,bevel=.012)
                    for s in TWO:
                        b.add([[.988,-.175,.046*s],[1.237,0,.046*s],[.988,.175,.046*s]],
                              [[0,1,2]],c,METAL,s*Z)
                        b.label([.523,0,.054*s],.858,.141,txt,_WHITE,0 if s>0 else pi,ts="sans")
            b.barrier(0,0,.619,.619)
    with b.at([3.884,0,8.836],pi):
        _face(b,[0,2.221,0],5.492,.752,"アクアリウム",_BLUE,_WHITE,lit=True)
        for j in range(15):
            x=(j%5-2)*1.732+.141*sin(j*2.712)
            y=.42+.514*(j//5)+.183*cos(j*2.227)
            with b.at([x,y,.119],rz(.204*sin(j))):
                c=["f7d682","76cbd3","eef3eb"][j%3]
                b.ellipsoid(O,[.291,.115,.037],c,GLAZE,11,6)
                b.add([[-.228,0,0],[-.484,.158,0],[-.484,-.158,0]],[[0,1,2]],c,METAL,Z)
                _button(b,[.177,.019,.027],.023,.014,_GRIP,m=8)
    # The rows on the north entrance wall continue around the game corner.
    with b.at([-26.396,0,23.22],pi):
        _face(b,[0,2.159,0],5.116,.577,"JOY   PARK",_AQUA,_BONE,lit=True)
        for i in range(9):
            _star(b,[(i-4)*.671,1.003+.286*sin(i*2),.044],.24,_RIDE[i%8],NEON)


def _td_car_trim(b,c):
    # Visible through the southern portal. Keep the parking grid and colours
    # from the aerial alignment. Unmarked family cars, no logo or plate text.
    for s in TWO:
        with b.at([s*.797,0,-.258],s*pi/2):
            b.box([0,1.037,.019],[2.146,.049,.076],c,METAL)
            for j in (-1.021,-.219,.146,1.058):
                b.box([j,1.273,.012],[.052,.483,.037],c,METAL,rz(-j*.149))
            b.box([0,.543,.072],[2.076,.053,.029],"5e6468",METAL)
            b.box([.143,.727,.071],[.013,.537,.014],"4d565c",METAL)
            for j in (-.694,.203):
                b.box([j,.903,.087],[.171,.033,.036],_SILVER,METAL)
            b.rod([s*-.956,1.118,.014],[s*-.902,1.15,.143],.026,_GRIP,METAL,m=7)
            b.ellipsoid([s*-.894,1.172,.165],[.081,.064,.113],c,METAL,m=10,n=6)
        for u in TWO:
            with b.at([s*.914,.248,u*1.29],s*pi/2):
                _button(b,[0,0,-.023],.204,.038,"85898c",m=14)
                _button(b,[0,0,.018],.136,.018,"b8bbb6",m=12)
                for i in range(5):
                    with b.at(O,rz(i*tau/5)):
                        b.box([0,.116,.021],[.037,.118,.029],"d7d7d1",METAL)
    for s in TWO:
        with b.at([0,0,s*1.971],0 if s>0 else pi):
            b.box([0,.429,.017],[1.573,.093,.097],"676668",METAL)
            b.box([0,.586,.041],[.354,.161,.054],_WHITE,METAL)
            if s>0:
                for y in (.676,.727,.776):
                    b.box([0,y,.034],[.674,.027,.053],_GRIP,METAL)
            for t in TWO:
                b.box([t*.619,.716,.027],[.231,.142,.063],_BONE if s>0 else "bc4735",GLAZE)
                b.box([t*.695,.658,.031],[.124,.051,.069],_ORANGE,GLAZE)


def _td_forecourt(b):
    # Bollard caps, pavement drainage and directional paint remain outboard
    # of the portal so the open arrival route is completely unchanged.
    for x in np.arange(-71.2,-39.381,2.417):
        _disc(b,[x,0,27.613],.129,.051,"777e80",m=10)
        _disc(b,[x,.798,27.613],.066,.026,"939b9c",m=10)
    for s in TWO:
        with b.at([-53.828+s*7.414,0,24.943]):
            for h in (.182,.351,3.849,4.153,5.762):
                _disc(b,[0,h,0],.274,.082,_BONE if h<1 else _YELLOW,m=14)
            for t in TWO:
                # Low diagonal brackets are set 4 m above the paving.
                b.rod([0,3.919,.128*t],[-s*1.116,4.511,.127*t],
                      .069,_BLUE,METAL,m=9)
                b.rod([0,4.134,.117*t],[-s*.703,4.509,.118*t],
                      .041,_SILVER,METAL,m=9)
            _disc(b,[0,5.619,0],.329,.124,_BONE,m=16)
    for i in range(11):
        x=-69.438+i*2.935
        b.box([x,.006,28.091],[2.884,.011,.256],"797d76",STONE)
        for s in TWO:
            b.box([x,.014,28.091+s*.116],[2.858,.013,.019],_SILVER,METAL)
        for j in range(24):
            b.box([x+.116*(j-11.5),.014,28.091],[.034,.009,.168],_GRIP,METAL)
    for j in range(10):
        x=-53.828+(j-4.5)*.867
        b.box([x,.007,31.424],[.374,.011,4.938],"d3ccba",PAVING)
    for x in (-63.846,-42.952):
        with b.at([x,0,31.48],pi*.5):
            b.box([0,.01,0],[.307,.011,2.086],"e2dcce",PAVING)
            b.add([[-.711,.016,1.043],[0,.016,2.069],[.711,.016,1.043]],[[0,1,2]],
                  "ded6c2",PAVING,Y)
    for j in range(39):
        x=-71.646+j*3.104
        if -62<x<-47:continue
        for s in TWO:
            b.box([x+1.527+s*.598,.031,42.719],[.843,.198,.194],"afa89a",PAVING)
            b.box([x+1.527+s*.598,.051,42.613],[.234,.054,.029],_YELLOW,METAL)


def _district(b):
    # Road-centre geometry and building footprints are projected in the original
    # grid then rotated into the park frame. Clip all of them at the site edge.
    angle=.155
    data=geography("area_tedori")
    reserve=affinity.rotate(rect(-79,-118.5,82,36.54),angle,origin=(0,0),use_radians=True)
    with b.at(O,angle):
        backdrop(b,"area_tedori",reserve,reach=236,level=-.083)
        for path_ in data["roads"]:
            line=LineString(path_)
            if line.distance(Point(0,0))>216:continue
            polygon=line.buffer(3.28,cap_style=2,join_style=2).difference(reserve)
            b.polygon(polygon,-.084,"8d8b7e",PAVING,group="far")
    # Raised western bank and flood-control verge behind the frog tower.
    z=np.arange(-119,34,2.26)
    profile=[(-92.514,5.087),(-84.21,5.034),(-82.938,4.959),(-76.141,.279),(-74.997,.005)]
    p=np.array([[[x,y+.092*sin(t*.183),t] for t in z] for x,y in profile])
    b.grid(p,"98a05f",MOSS,n=-normal_grid(p))
    for i in range(171):
        z0=U(-107,25)
        x0=U(-82.718,-76.6)
        y0=.247-.69*(x0+76.14)
        grass(b,[x0,y0,z0],(.736,1.307),n=46,h=.396,c="94a254")
    _fence(b,[-82.826,4.967,-116],[-82.826,4.967,28],"797f76",1.223,False)
    for x,z,w,d in [(-.51,-117.648,154.214,3.261),(81.985,-44.438,4.893,148.741)]:
        bed(b,x,z,w,d,"72834f",MOSS,.111)
    for u in range(45):
        v=-73.193+3.37*u
        if u%2==0:
            bush_tree(b,[v,.113,-117.334],U(4.976,9.604),kind=choose([LEAF,CHERRY,MAPLE]),quality=.514)
        hedge(b,[v,.451,-116.808],[U(1.389,2.311),U(.817,1.747),1.265],"648043",.719)
    for j in range(21):
        z0=-111.451+6.25*j
        bush_tree(b,[82.215,.113,z0],U(5.387,8.727),kind=choose([MAPLE,LEAF]),quality=.437)
        hedge(b,[80.86,.621,z0],[1.276,1.388,2.497],quality=.592)
    for j in range(19):
        z0=-104.271+j*6.538
        if -41<z0<-24:continue
        bush_tree(b,[U(-81.414,-79.481),2.37,z0],U(3.629,7.433),quality=.475)
    # Grove and islands around the kart circuit.
    for j,(x0,z0,h0) in enumerate([(14.1,-84.6,4.77),(10.772,-82.31,5.61),(14.26,-88.751,3.833),
                                 (46.661,-103.001,5.537),(64.265,-83.397,5.314),(63.198,-89.749,5.419),
                                 (68.426,-58.263,4.196),(50.413,-70.384,3.278)]):
        bush_tree(b,[x0,0,z0],h0,quality=.566)
        hedge(b,[x0,.428,z0],[1.625,.839,1.288],"729345",.71)
    for x in [-85.517,88.268]:
        for j in range(7):
            z0=-125+26.164*j
            b.rod([x,0,z0],[x,13.096,z0],.196,"8e9689",METAL,s=.105,m=11)
            for yy in [8.41,10.689]:
                b.box([x,yy,z0],[3.096,.122,.101],_GRIP,METAL)
                for sign in TWO:
                    xx=x+sign*1.238
                    _disc(b,[xx,yy,z0],.092,.248,_BONE,m=8)
                    if j<6:
                        b.tube([[xx,yy+.211,z0],[xx,yy-.471,z0+6.441],[xx,yy-.679,z0+13.083],
                                [xx,yy-.422,z0+19.55],[xx,yy+.211,z0+26.164]],.017,_GRIP,METAL,5,fac=2)
    for j in range(4):
        x0=102.247+j*23.612
        bed(b,x0,-27.278,22.161,162.112,choose(["89965f","899b5a","9b995a"]),MOSS,-.128)
    # Painted parking bays and small cars outside the south gate.
    for j in range(39):
        x0=-71.646+j*3.104
        b.box([x0,-.043,40.153],[.094,.018,5.613],_BONE)
        if j%3!=1 or -62<x0<-47:continue
        with b.at([x0+1.472,0,40.183],pi if j%2 else 0):
            c=choose(["677990","bdd8de","dc654f","ebe4d0","584a52"])
            _td_car_trim(b,c)
            b.box([0,.628,0],[1.732,.836,3.981],c,METAL,bevel=.185)
            b.box([0,1.195,-.264],[1.619,.663,2.387],_WINDOW,WINDOW,bevel=.162)
            b.box([0,1.541,-.291],[1.554,.131,2.24],c,METAL,bevel=.051)
            for s in TWO:
                for u in TWO:
                    b.rod([.677*s,.248,u*1.29],[.914*s,.248,u*1.29],.316,_TYRE,m=16,cap=True)
                b.box([.61*s,.665,1.962],[.343,.137,.074],_BONE,METAL)
    for s in TWO:
        _fence(b,[79.779 if s>0 else -74.571,0,-114.72],
               [79.779 if s>0 else -74.571,0,27.41],"6f8c7d",1.337,False)
    _fence(b,[-74.539,0,-114.68],[79.716,0,-114.68],"758678",1.355,False)


# Returns are visible along the two service passages, from the open plaza,
# and while circling the ticket island. All fittings stay within the slab's
# original clearance, apart from soffit brackets above head height.
def _td_sash(b,x,y,w,h,trim=_WHITE,panes=2):
    with b.at([x,y,0]):
        b.box([0,0,.019],[w,h,.061],trim,METAL)
        b.box([0,0,.054],[w-.103,h-.107,.018],"536f7d",WINDOW)
        b.box([0,h*.186,.069],[w-.099,.046,.031],_SILVER,METAL)
        for i in range(1,panes):
            b.box([(i/panes-.5)*w,0,.076],[.042,h-.074,.039],trim,METAL)
        b.box([0,-h*.5,.052],[w+.077,.067,.119],_SILVER,METAL)
        for s in TWO:
            b.box([s*(w*.5-.103),-h*.5-.048,.037],[.049,.136,.072],trim,METAL)


def _td_louvre(b,x,y,w,h,c):
    with b.at([x,y,.006]):
        b.box([0,0,.017],[w,h,.042],c,METAL)
        b.box([0,0,.047],[w-.081,h-.083,.042],"454f51",METAL)
        count=round(h/.081)
        for v in np.linspace(-h*.5+.069,h*.5-.069,count):
            b.box([0,v,.078],[w-.087,.029,.077],_SILVER,METAL,rx(.501))
        for s in TWO:b.box([s*(w*.5-.034),0,.069],[.033,h-.051,.052],c,METAL)


def _td_service(b,x,c,glazed=False):
    with b.at([x,0,0]):
        b.box([0,1.099,.023],[1.153,2.223,.054],"5c635e",METAL)
        b.box([0,1.103,.047],[1.071,2.127,.028],c,METAL)
        if glazed:
            b.box([0,1.554,.073],[.864,.822,.035],_BONE,METAL)
            b.box([0,1.554,.092],[.768,.718,.016],_WINDOW,WINDOW)
        else:
            b.box([0,1.566,.069],[.398,.187,.027],_BONE,METAL)
            for i in range(3):b.box([0,1.617-i*.052,.084],[.299-i*.041,.017,.006],_GRIP,METAL)
        for y in (.393,1.013,1.874):
            b.rod([-.536,y-.072,.071],[-.536,y+.072,.071],.021,_SILVER,METAL,m=7,cap=True)
        _button(b,[.369,1.015,.058],.041,.054,_SILVER,m=10)
        b.rod([.368,1.018,.109],[.211,1.018,.109],.016,_BONE,METAL,m=7,cap=True)
        b.box([0,.183,.07],[1.034,.251,.018],"879594",METAL)
        b.box([0,2.357,.164],[1.386,.073,.383],_SILVER,METAL,rx(.083))
        b.box([0,2.285,.129],[.499,.077,.113],"fff0c7",MILK)


def _td_drainpipe(b,x,h,c):
    b.rod([x,0,.063],[x,h,.063],.048,c,METAL,m=10,cap=True)
    for y in np.linspace(.281,h-.191,math.ceil(h/1.483)):
        b.box([x,y,.039],[.149,.049,.078],_SILVER,METAL)
        _disc(b,[x,y-.027,.063],.053,.054,_SILVER,m=10)


def _td_long_walls(b):
    # Recessed lower floor between the ride hall and the aquarium wing.
    # Vary services on the two sides; retain the continuous red fascia.
    for s,x in [(-1,-4.242),(1,16.373)]:
        with b.at([x,0,-17.471],s*pi/2):
            for y,h,c in ((.892,.131,"c48369"),(3.172,.131,_WHITE),(3.295,.053,_RED)):
                b.box([0,y,.019],[34.685,h,.055],c,METAL)
            for j in range(12):
                u=(j-5.5)*2.827
                kind=("WVWWSVWWVWCW" if s<0 else "CSVWWVWWCSVW")[j]
                if kind=="W":_td_sash(b,u,2.067,2.322,1.467,panes=3)
                elif kind=="S":_td_service(b,u,"869899",j%3!=0)
                elif kind=="V":
                    _td_louvre(b,u,2.215,1.694,.913,"d9d8ca")
                    b.box([u,1.295,.057],[1.731,.061,.11],_SILVER,METAL)
                else:
                    for side in TWO:
                        v=u+side*.442
                        _td_louvre(b,v,2.419,.617,.654,_BONE)
                        b.box([v,1.611,.048],[.631,.715,.107],"bcc1ba",METAL)
                        b.box([v,1.679,.107],[.342,.163,.017],_GRIP,METAL)
                        for m in TWO:
                            b.rod([v+m*.106,.209,.048],[v+m*.106,1.271,.048],.024,_SILVER,METAL,m=7)
                if j%4==0 or j==11:_td_drainpipe(b,u-1.352,3.825,"9fa9a3")
                b.box([u+1.391,1.768,.018],[.053,3.134,.071],"c5bfb1",METAL)
    # Supports and lamps beneath the existing striped shelter over the benches.
    with b.at([-37.711,0,11.645],-pi/2):
        for i in range(7):
            x=(i-3)*3.758
            b.box([x,2.757,.089],[.081,1.166,.167],_SILVER,METAL)
            b.rod([x,2.598,.071],[x,3.198,1.807],.039,_BONE,METAL,m=7)
            b.rod([x,3.43,.063],[x,3.168,2.07],.033,_WHITE,METAL,m=7)
            if i<6:
                b.box([x+1.879,3.247,1.109],[1.216,.081,.219],_SILVER,METAL)
                b.box([x+1.879,3.197,1.109],[1.144,.039,.174],"fff4d2",MILK)


def _td_ticket_back(b):
    with b.at([-16,0,-49],-pi/2):
        for s in TWO:
            with b.at([s*3.32,0,0],s*pi/2):
                _td_drainpipe(b,-3.208*s,2.787,_BONE)
                _td_drainpipe(b,3.378*s,2.79,_BONE)
                b.box([0,2.746,.031],[7.538,.155,.121],"ead9b4",METAL)
                for i in range(7):
                    v=(i-3)*1.026
                    b.box([v,2.749,.119],[.051,.187,.087],"c1b591",METAL)
                # The side window is part of the original kiosk.
                b.box([s*2.44,1.483,.056],[.052,1.297,.064],_WHITE,METAL)
                b.box([s*2.44,.784,.081],[1.773,.064,.152],_BONE,METAL)
                for k,c in enumerate((_AQUA,_YELLOW,_BONE)):
                    x=-s*(2.144-k*1.205)
                    b.box([x,1.682,.034],[.937,1.267,.064],"f2eca8",METAL)
                    b.box([x,1.681,.072],[.863,1.197,.026],_BONE,METAL)
                    b.box([x,2.096,.089],[.811,.253,.01],c,METAL)
                    _star(b,[x,2.091,.096],.106,_WHITE if k<2 else _RED)
                    for j in range(6):
                        b.box([x-.067,1.848-j*.117,.091],[.528-(j%3)*.038,.034,.012],_GRIP,METAL)
                        b.box([x+.289,1.848-j*.117,.093],[.099,.039,.013],_WINE,METAL)
        with b.at([0,0,-3.637],pi):
            _td_service(b,-1.926,"a84539",True)
            _td_sash(b,1.473,1.579,1.716,1.312)
            _td_louvre(b,-.625,2.03,.671,.562,_BONE)
            for v in np.arange(-3.08,3.095,.192):
                h=3.278-abs(v)*.978
                b.box([v,2.919+h*.5,.026],[.023,h,.043],_WHITE,METAL)
            b.box([0,2.812,1.569],[7.714,.319,.137],_BONE,METAL)
            for j in range(26):
                b.box([(j-12.5)*.294,2.807,1.647],[.292,.293,.026],[_YELLOW,"f7d765"][j%2],METAL)
            _face(b,[0,3.671,.117],3.041,.697,"チケット売場",_BONE,_WINE)
            for s in TWO:_star(b,[s*1.876,3.659,.079],.251,_AQUA if s<0 else _YELLOW)
            for x in (-3.571,0,3.571):
                b.rod([x,2.138,1.481],[x,2.641,.623],.031,_WHITE,METAL,m=8)
                b.rod([x,2.276,1.476],[x,2.665,1.074],.019,_BONE,METAL,m=7)


def _td_illusion_returns(b):
    # Closed staff facades on the sides of both walk-through attractions.
    for spooky,z in [(False,-15),(True,3.5)]:
        with b.at([-69.961,0,z],pi/2):
            trim="9275a9" if spooky else "4c9886"
            for side in TWO:
                with b.at([side*7.807,0,0],side*pi/2):
                    for y,c,h in ((.211,trim,.207),(3.774,trim,.106),(4.222,_BONE,.184)):
                        b.box([0,y,.007],[9.026,h,.071],c,METAL)
                    for j in range(22):
                        b.box([(j-10.5)*.407,2.014,.024],[.023,3.381,.015],"d0cdc5",METAL)
                    _td_drainpipe(b,-side*4.031,4.371,"a6b3af")
                    _td_drainpipe(b,side*3.885,4.402,"a6b3af")
                    if (side>0)==spooky:_td_service(b,.593*side,"7c918d")
                    else:_td_louvre(b,.593*side,2.417,1.496,.814,_BONE)
                    for i in TWO:
                        _td_sash(b,side*(.377+2.483*i),3.187,1.578,.713)
                        x=side*(.291+i*2.386)
                        b.box([x,1.423,.066],[.714,.793,.112],_SILVER,METAL)
                        b.box([x,1.432,.121],[.653,.737,.026],"b9bcb4",METAL)
                        for k in range(4):
                            b.box([x,1.622-k*.056,.137],[.462,.019,.023],"687577",METAL)
                        for t in TWO:
                            b.rod([x+t*.126,.281,.074],[x+t*.126,1.044,.074],.021,_SILVER,METAL,m=8)
            with b.at([0,0,-4.553],pi):
                for y,c in ((.294,trim),(4.321,"c0c6bf")):
                    b.box([0,y,.018],[15.442,.151,.101],c,METAL)
                for x in np.linspace(-6.791,6.791,6):
                    _td_louvre(b,x,3.565,1.615,.673,_WHITE)
                for x in (-7.543,0,7.543):_td_drainpipe(b,x,4.453,_SILVER)
            # A small ornamental top and base on each of the gold entry posts.
            if spooky:
                for x in (-2.856,2.836):
                    for y in (.085,2.81):
                        b.lathe([x,y,6.248],[(0,.147),(.039,.163),(.067,.143),(.125,.114)],
                                "e29c31",BRASS,m=16)
                for s in TWO:
                    for j in range(3):
                        _star(b,[s*(.266+j*.222),.461+.113*(j%2),4.921],
                              .077+.017*j,_BONE if j==0 else _YELLOW)
            else:
                # Painted optical relief, clear of the mirrors and both exits.
                for s in TWO:
                    x=s*6.858
                    for j in range(4):
                        with b.at([x,1.613,4.578+j*.009],rz(.091+s*j*.129)):
                            width=1.004-j*.207
                            for t in TWO:
                                b.box([0,t*width*.5,0],[width,.059,.008],_YELLOW if j%2 else trim,METAL)
                                b.box([t*width*.5,0,0],[.059,width,.009],_YELLOW if j%2 else trim,METAL)
    # Raked two-tone valance, painted wave and green side shutter at the
    # neighbouring surprise house. Keep the entrance free of character art.
    with b.at([-69.517,0,-46.314],pi/2):
        for s in TWO:
            for i in range(10):
                z=-4.51+i*1.002
                c=_YELLOW if i%2 else "be3f52"
                b.box([s*5.157,3.242,z],[.101,.313,.992],c,CANOPY)
            for i in range(5):
                x=s*(i+.5)*1.039
                y=5.437-abs(x)*.427
                b.box([x,y,5.021],[1.127,.289,.078],_YELLOW if i%2 else _WINE,
                      CANOPY,rz(-s*.404))
            for v,c in ((.232,_AQUA),(.467,_BLUE)):
                x=np.linspace(1.346,4.813,41)
                y=v+.194*np.abs(np.sin(3.44*x))
                z=x*0+4.751+v*.023
                b.grid([np.stack([x*s,y,z],1),np.stack([x*s,y+.169,z],1)],c,METAL,n=Z)
            with b.at([s*4.876,0,0],s*pi/2):
                b.box([0,.167,0],[9.477,.262,.133],"86acaa",METAL)
                _td_drainpipe(b,s*4.358,3.258,_SILVER)
                if s>0:
                    b.box([0,1.448,.049],[6.868,2.847,.115],"509970",METAL)
                    for k in range(29):
                        b.box([.228*(k-14),1.445,.105],[.037,2.761,.053],"66b183",METAL)
                    for k in TWO:
                        b.box([k*3.427,1.446,.087],[.101,2.91,.149],_GRIP,METAL)
                    b.box([0,2.919,.116],[6.985,.161,.212],_RED,METAL)
                else:
                    _td_service(b,.248,"957f6a")
                    for k in TWO:_td_louvre(b,k*2.512,2.311,1.25,.804,_WHITE)
            b.box([s*1.521,1.268,4.789],[.189,2.528,.071],_WHITE,METAL)
            b.box([s*1.531,1.667,4.844],[.131,.724,.053],_AQUA,METAL)


def _td_ship_deck(b):
    # The reference has bright blue fascia with circular gold reliefs on
    # the guardrail. Keep all ornament on the outboard side of the deck.
    with b.at([-16,0,-81],-.45):
        for side in TWO:
            with b.at([0,0,side*6.368],pi if side<0 else 0):
                b.box([0,.089,.022],[16.805,.114,.064],"2766a5",METAL)
                for j in range(11):
                    x=(j-5)*1.661
                    b.box([x,.624,.017],[.052,.943,.061],"236fb6",METAL)
                    for y in (.226,1.041):_button(b,[x,y,.039],.027,.016,_SILVER,m=8)
                for j in (-4,-3,3,4):
                    x=j*1.596
                    with b.at([x,1.736,.018]):
                        _button(b,O,.391,.067,"b98732",BRASS,m=24)
                        _button(b,[0,0,.071],.349,.024,"efd27d",BRASS,m=24)
                        b.ring([0,0,.099],.296,.012,"b97b39",BRASS,24,5,rx(pi/2))
                        # A raised spiral echoes the colour and movement of a wave.
                        t=np.linspace(.114,1.746*tau,36)
                        r=np.linspace(.254,.027,len(t))
                        b.tube(np.stack([r*np.cos(t),r*np.sin(t),t*0+.098],1),.022,
                               "d29743",BRASS,m=6)
                        for i in range(8):
                            a=tau*i/8
                            _button(b,[.327*cos(a),.327*sin(a),.089],.014,.017,_BONE,m=6)
                    for y in (1.409,2.053):b.box([x,y,.014],[.844,.044,.084],_BLUE,METAL)
            for t in TWO:
                z=side*5.104+t*.967
                for j in (0,3,6):
                    x=-8.613-.299*j
                    b.rod([x,1.144-.17*j,z],[x,2.176-.17*j,z],.031,_BLUE,METAL,m=9)
                b.rod([-8.613,2.176,z],[-10.407,1.156,z],.036,_BLUE,METAL,m=9,cap=True)


def _td_skyjet_bays(b):
    # Shutters and roller mechanisms on the front, louvred panels and a
    # service door behind. No new obstruction beneath the upper boardwalk.
    for j,x in enumerate((-44.54,-41.517,-38.495,-35.473,-32.452)):
        with b.at([x,0,-32.641]):
            b.box([0,2.711,.035],[2.834,.155,.159],"8c9a9a",METAL)
            b.box([0,.051,.047],[2.673,.095,.073],"738989",METAL)
            for s in TWO:
                b.box([s*1.324,1.384,.046],[.069,2.562,.084],_SILVER,METAL)
                for y in (.413,1.736,2.476):
                    _button(b,[s*1.324,y,.076],.015,.024,"526a6c",m=8)
                x1=s*.266
                b.tube([[x1-.073,.902,.023],[x1-.051,.852,.093],[x1+.051,.852,.093],
                        [x1+.073,.902,.023]],.012,_GRIP,METAL,m=7)
            b.box([0,2.739,.124],[.437,.129,.041],_BLUE,METAL)
            for k in range(j+1):b.box([.061*(k-j*.5),2.737,.149],[.026,.078,.011],_WHITE,METAL)
        with b.at([x,0,-36.265],pi):
            if j!=3:
                _td_louvre(b,0,2.044,1.617,.793,_BONE)
                _td_sash(b,0,1.017,1.624,.687)
            else:_td_service(b,.311,"6e8184",True)
            b.box([0,.139,.051],[2.994,.192,.101],_SILVER,METAL)
            b.box([1.39,1.482,.031],[.068,2.923,.096],_BONE,METAL)
        for s in TWO:
            z=-34.519+1.832*s
            b.rod([x-1.167,3.084,z],[x+1.161,3.774,z],.034,_GRIP,METAL,m=8)
            b.rod([x+1.167,3.084,z],[x-1.161,3.774,z],.034,_GRIP,METAL,m=8)
            b.box([x,3.051,z],[3.022,.123,.154],"7194a8",METAL)
            b.box([x,3.795,z],[3.022,.124,.164],"7194a8",METAL)
            b.box([x-1.401,3.423,z],[.118,.771,.139],_SILVER,METAL)
        b.box([x,2.971,-34.515],[.371,.055,3.607],_SILVER,METAL)
    for s in TWO:
        with b.at([-38.611+s*7.689,0,-34.513],s*pi/2):
            _td_louvre(b,0,2.064,1.715,.873,_WHITE)
            _td_drainpipe(b,s*1.456,3.073,"98aaad")


def _td_coin_mechanism(b,p):
    """Coin acceptor, reject button and recessed return tray."""
    with b.at(p):
        b.box(O,[.183,.337,.024],_SILVER,METAL)
        b.box([0,.081,.021],[.149,.114,.027],"4c5558",METAL)
        _button(b,[0,.081,.027],.053,.019,"d0d6cb",m=12)
        b.box([0,.081,.048],[.014,.079,.009],_TYRE,METAL,rz(.027))
        _button(b,[.036,-.018,.013],.028,.019,_RED,GLAZE,m=9)
        b.box([0,-.096,.021],[.118,.068,.021],_TYRE,METAL)
        b.box([0,-.124,.044],[.123,.021,.071],_BONE,METAL,rx(-.197))
        for x in TWO:
            _button(b,[x*.075,.149,.009],.009,.011,"757975",m=6)


def _td_hockey_controls(b):
    for s in TWO:
        # Side-mounted stations and illuminated corner caps.
        with b.at([s*.798,0,-s*.886],s*pi/2):
            b.box([0,.573,.001],[.372,.431,.131],_BLUE,METAL,bevel=.031)
            _td_coin_mechanism(b,[0,.564,.069])
            for x in TWO:
                b.box([x*.136,.575,.076],[.024,.294,.021],_BONE,GLAZE)
            for j in range(9):
                b.box([-.395-.034*j,.638,.012],[.013,.084,.014],_BONE,METAL,rz(-.189))
        with b.at([0,0,1.362*s],0 if s>0 else pi):
            for t in TWO:
                x=t*.544
                b.box([x,.589,.002],[.28,.176,.09],_BONE,METAL,bevel=.026)
                _button(b,[x,.599,.047],.061,.021,_GRIP,m=14)
                _button(b,[x,.599,.069],.048,.016,_YELLOW if t>0 else _AQUA,NEON,m=16)
                b.box([x,.592,.009],[.037,.197,.142],_BONE,METAL)
                _button(b,[t*.352,.591,-.049],.019,.082,_SILVER,m=7)
            for y in (.559,.662):
                b.box([0,y,.028],[.476,.012,.036],"7d8386",METAL)
        # Underside fan cowling, foot collars and accessible levelling nuts.
        for t in TWO:
            with b.at([s*.584,0,t*1.02]):
                _disc(b,[0,.079,0],.142,.067,_SILVER,m=12)
                _disc(b,[0,.114,0],.151,.031,_GRIP,m=6)
                b.box([0,.237,t*.151],[.117,.044,.021],"c2c7bd",METAL)
        b.box([s*.819,1.804,0],[.217,.133,.126],_WHITE,METAL,bevel=.031)
        for t in TWO:
            _button(b,[s*.818,1.804,t*.073-.011],.034,.022,_SILVER,m=12)
        b.tube([[s*.79,.831,-.057],[s*.916,.861,-.056],[s*.914,1.707,-.056],
                [s*.867,1.787,-.04]],.013,_GRIP,METAL,m=6)
    b.box([0,.371,0],[.986,.158,1.549],_GRIP,METAL,bevel=.047)
    for i in range(16):
        for s in TWO:
            b.box([s*.499,.361,(i-7.5)*.086],[.023,.079,.046],_TYRE,METAL,rx(-.147))


def _td_arcade_fitout(b):
    # Outside the current machine footprints, only shallow wall-mounted
    # fittings. No hidden obstacle along the cross-aisle to the cafeteria.
    with b.at([-24.491,0,9.91],pi/2):
        b.box([0,.116,.025],[13.179,.226,.072],"967786",METAL)
        for y,c in ((.413,_BONE),(.491,_YELLOW),(3.225,_BONE)):
            b.box([0,y,.019],[13.083,.054,.067],c,METAL)
        for j in range(15):
            x=(j-7)*.855
            b.box([x,1.819,.004],[.023,2.679,.029],"cd8890",METAL)
        # Overlapping, bent ribbons with individual enamel rosettes.
        for i,c in enumerate((_AQUA,_BONE,_PINK)):
            x=np.linspace(-6.477,6.477,112)
            y=1.069+.097*i+.391*np.sin(x*1.146)+.189*np.sin(x*2.58)
            z=x*0+.041+.008*i
            b.grid([np.stack([x,y,z],1),np.stack([x,y+.092,z],1)],c,METAL,n=Z)
        for j in range(12):
            x=(j-5.5)*1.031
            y=1.911+.218*cos(x*1.532)
            v=.189+.051*sin(j*1.761)
            _button(b,[x,y,.027],v,.062,_BONE,m=18)
            _button(b,[x,y,.091],v*.864,.018,_RIDE[(j+2)%8],m=16)
            _star(b,[x,y,.112],v*.731,_BONE)
    # Back of the capsule row, viewed along the narrow return aisle.
    for j in range(10):
        with b.at([-22.682,0,3.937+.887*j],pi/2):
            for y in (0,.791):
                b.box([0,.489+y,-.285],[.563,.512,.038],"f4e6d0",METAL)
                b.box([0,.511+y,-.311],[.47,.36,.021],_RIDE[j%8],METAL)
                with b.at([0,.529+y,-.321],pi):_star(b,O,.122,_BONE)
                for s in TWO:
                    b.box([s*.287,.546+y,0],[.031,.357,.541],_BONE,METAL)
                    _button(b,[s*.261,.094+y,.296],.011,.011,_SILVER,m=7)
                b.box([-.136,.169+y,.311],[.189,.029,.106],_SILVER,METAL)
                b.box([-.142,.313+y,.302],[.189,.013,.017],_SILVER,METAL)
                b.box([-.068,.384+y,.301],[.041,.053,.017],_BONE,METAL)
            b.box([0,.045,0],[.627,.086,.692],"5c6264",METAL)
    # Electronics access hatches behind the rhythm cabinets.
    for x in (-27.527,-32.932):
        with b.at([x,0,20.083]):
            for s in TWO:
                _td_louvre(b,s*.491,1.541,.712,.489,"945743")
                b.box([s*.493,.694,.027],[.826,.844,.055],"b74237",METAL)
                b.box([s*.493,.699,.058],[.75,.756,.034],"ae3f39",METAL)
                b.box([s*.493,.883,.082],[.372,.172,.019],_BONE,METAL)
                for j in range(3):
                    b.box([s*.493,.839+.037*j,.092],[.263,.013,.004],_GRIP,METAL)
                _button(b,[s*.511,.393,.061],.034,.042,_SILVER,m=10)
                b.rod([s*.919,.131,.057],[s*.919,1.834,.057],.022,_GRIP,METAL,m=7)
    # Service belt behind the backlit wall signs. The wall face is at +Z=23.304.
    with b.at([-26.396,0,23.304],pi):
        for i in range(5):
            x=(i-2)*1.476
            b.box([x,.176,.019],[1.481,.291,.034],"bb695d",METAL)
            b.box([x,2.976,.017],[1.449,.272,.059],_RIDE[(i+1)%8],METAL)
            _star(b,[x,2.986,.054],.093,_BONE)
        for s in TWO:
            b.box([s*3.431,1.639,.039],[.107,3.123,.093],_YELLOW,METAL)
            for y in (.334,2.264):_button(b,[s*3.431,y,.082],.029,.023,_BONE,m=10)
    # Recessed return-air grilles above the public circulation aisles.
    for x,z in [(-31.491,4.071),(-28.153,11.981),(-31.47,17.144),
                (-12.633,4.177),(-11.582,15.55),(.836,-13.571),(9.303,-27.681)]:
        with b.at([x,3.449,z],rx(pi/2)):
            _td_louvre(b,0,0,.967,.587,"d5d0c0")
    # Extend the aquarium wall relief into both edges of the blue hall.
    with b.at([3.884,0,8.921],pi):
        for i,c in enumerate(("385978","32667d","559895")):
            x=np.linspace(-7.457,7.59,128)
            y=.152+.083*i+.074*np.sin(x*2.21+i*.286)
            z=x*0+.049-i*.008
            b.grid([np.stack([x,.034+0*x,z],1),np.stack([x,y,z],1)],c,GLAZE,n=Z)
        for j in range(9):
            x=(j-4)*1.522
            for k in range(3):
                y=.748+.369*k+.213*sin(j*4.251+k*.617)
                b.ring([x+.127*cos(j+k),y,.019],.039+.034*(k%2),.007,
                       "99d7d3",METAL,10,4,rx(pi/2))
        for s in TWO:
            for j in range(9):
                x=s*(4.835+j*.274)
                h=.639+.923*(.5+.5*cos(j*2.168))
                t=np.linspace(0,1,11)
                p=np.stack([x+.124*np.sin(t*5.617+j)*t,t*h+.106,t*.022+.078],1)
                b.tube(p,np.linspace(.052,.008,11),"529d8d" if j%2 else "74b6a5",METAL,m=6)


def tedori():
    b=location("tedori","手取フィッシュランド",[-32,-43,-.945,.133,0],
               fov=55,shadow=42,mist=.00148,ambient=(1.05,1.016,.988),far=351)
    b.metadata.update(followShadow=True,layered=True,water=.212,waterTint=[.119,.337,.378],
                      sounds={"wild":.072,"tree":[[-61,2,-18],[16,1,-41]],"water":[[-46,1,-92]]})
    _ground(b)
    _ferris(b)
    _twin(b)
    _dragon(b)
    _frog(b)
    _helicopters(b)
    _swinger(b)
    _plaza(b)
    _illusions(b)
    _buildings(b)
    _carousel(b)
    _super_swinger(b)
    _skyjet(b)
    _camel(b)
    _pedal_track(b)
    _go_karts(b)
    _fishing(b)
    _midway(b)
    _small_rides(b)
    _district(b)
    _td_ticket_back(b)
    _td_long_walls(b)
    _td_illusion_returns(b)
    _td_ship_deck(b)
    _td_skyjet_bays(b)
    _td_arcade_fitout(b)
    _td_forecourt(b)
    points(b,
        ticket=[-28.911,-45.91,-1.238,.161,0],
        midway=[-35.224,-23.621,-.901,.137,0],
        wheel=[9.615,-60.336,-.91,.394,0],
        twin=[-24,-64,-.436,.275,0],
        mini=[-27.829,-51.139,-.292,-.093,0],
        dragon=[-52.881,-63.809,-.899,-.074,1.4385],
        skyjet=[-46.112,-33.948,.856,.01,4.127],
        frog=[-55.731,-33,pi/2,.286,0],
        mystery=[-56.614,3.5,pi/2,.132,0],
        illusion=[-56.795,-14.021,1.484,.153,0],
        tilted=[-69.997,-9.552,0,-.046,0],
        swing=[-49.127,-2.545,-.638,.159,0],
        heli=[-57,-39,-.572,.097,0],
        horse=[-6.994,-42.198,-.591,.088,0],
        kart=[25.346,-62.426,.092,.083,0],
        camel=[20.187,-41.267,-1.121,.152,0],
        pond=[-43.627,-82.361,.119,-.114,0],
        hockey=[-31.468,5.353,pi,-.124,0],
        games=[-27.441,16.283,pi,-.091,0],
        food=[-11.673,3.983,2.721,-.105,0],
        fish=[.749,-6.138,pi,-.077,0],
        gate=[-53.881,12.319,pi,.183,0])
    b.metadata["routes"]=[
        [0,[[-32,-43],[-28.911,-45.91],[-27.829,-51.139],[-21.401,-52.794],[-21,-60],[-24,-64]],0],
        [0,[[-32,-43],[-35.837,-52],[-36.611,-58.163],[-56.86,-58.163],[-56.86,-70],
            [-55.931,-70],[-52.817,-70],[-52.881,-64.214]],1.4385],
        [0,[[-32,-43],[-57,-39],[-58,-39],[-58,-33],[-60.327,-30.124],[-60.327,-26.571],[-52.441,-24],[-49.024,-24],[-49.024,-34],
            [-46.112,-33.948]],4.127],
        [0,[[-55.731,-33],[-60.327,-30.124],[-60.327,-26.571],[-56.795,-14.021],[-56.795,-10.075],[-69.997,-10.075],[-69.997,-19.925],
            [-56.795,-19.925],[-55.483,3.5],[-55.483,5.437],[-69.997,5.437],[-69.997,1.563],[-55.483,1.563]],0],
        [0,[[-56.614,3.5],[-47.224,3.5],[-47.224,-1.137],[-31.468,-1.137],[-31.468,5.353],
            [-28.186,5.353],[-28.186,16.283],[-27.441,16.283]],0],
        [0,[[-31.468,5.353],[-31.471,1.966],[-11.672,1.966],[-11.673,3.983],[-11.654,16.978],
            [-5.024,16.978],[-5.024,5.119],[.749,5.119],[.749,-6.138],[.749,-26.739],[6.021,-26.739],[6.021,-38.69]],0],
        [0,[[-32,-43],[-26,-41.238],[-6.994,-42.198],[7.93,-39.219],[15.205,-40.177],[20.187,-41.267],
            [24.52,-43],[24.52,-60.852],[25.346,-62.426]],0],
        [0,[[-56.86,-70],[-56.86,-82.361],[-43.627,-82.361]],0],
    ]
    return b
