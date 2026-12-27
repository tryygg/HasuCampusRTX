"""Kanazawa port, Oono. Hand-built metres, +Y up.

Magnetic-free frames relative to the GSI crops: X crosses the bridge, +Z
looks upriver. At the museum the long axis of the main gallery is X.
See the public floor plan https://www.ohno-karakuri.jp/guide.php
and Ishikawa's architectural note
https://www.pref.ishikawa.lg.jp/eizen/kanazawa/karakuri/karakuri.html .
Heights, internal bays, exhibit designs, moorings and vegetation are
interpretations. Port fittings follow the open launches and net haulers
in https://kmy4.livedoor.blog/archives/1846425.html . The teaching exhibits
combine original drawings with the instrument references noted below.
No programme frames, image backgrounds, or figure assets.
"""
from gardens import *

GEAR, PINION, SWING, BEACON, BUOY = range(112,117)
COPPER = 'b97143'
HINOKI = 'c48a53'
MOGI = '723d29'
ASH = '98603e'
BROWN = '4f2922'
SHELL = 'e0b57e'
PLASTER_WALL = 60
PAINT = 'efeadd'
IRON = '405967'
MARINE = '28758f'
LAMP = 'ffe4ad'
DUSK = '515467'


def _foot(b,p,q,width):
    """Add a blocking strip in world (or enclosing local) coordinates."""
    p,q=A(p),A(q)
    mid=(p+q)/2
    delta=q-p
    b.barrier(mid[0],mid[-1],math.hypot(delta[0],delta[-1])+.066,width,
              atan2(-delta[-1],delta[0]))


def _stand(b,p,q,a=0):
    """Coordinate frame with X along an edge, +Z to its right."""
    p,q=A(p),A(q)
    mid=(p+q)*.5
    return b.at([mid[0],a,mid[-1]],atan2(p[-1]-q[-1],q[0]-p[0]))


def _aim(p,q):
    dx,dy,dz=A(q)-A(p)-[0,1.62,0]
    return [p[0],p[2],atan2(-dx,-dz),atan2(dy,math.hypot(dx,dz)),p[1]]


def _map(b,vol,y=0):
    # Unlike b.barrier, walk polygons are already in global coordinates.
    b.walk(vol,y)


def _rim(p,rx0,rz0,n=64,exponent=2.42):
    """A Lamé curve sampled at uniform distances for the post spacing."""
    t=np.linspace(0,tau,n*32+1)
    u,v=np.cos(t),np.sin(t)
    r=(abs(u/rx0)**exponent+abs(v/rz0)**exponent)**(-1/exponent)
    pts=np.column_stack((r*u,r*v))
    s=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    y=np.linspace(0,s[-1],n+1)[:-1]
    return np.column_stack([np.interp(y,s,d) for d in pts.T])+p


def _layer(ring,y):
    return np.column_stack((ring[:,0],np.full(len(ring),y),ring[:,1]))


def _skin(b,rings,c,k,top=True):
    # Continuous texture coordinates along every perimeter, in metres.
    rings=A(rings)
    rings=np.concatenate([rings,rings[:,:1]],axis=1)
    u=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(rings[0],axis=0),axis=1))]
    v=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(rings[:,0],axis=0),axis=1))]
    uv=np.stack(np.meshgrid(u,v),-1)
    b.grid(rings,c,k,uv=uv,smoothx=True)
    if top:
        b.polygon(Polygon(rings[-1][:,[0,2]]),rings[-1,0,1],c,k)


def _wall(b,p,q,h,c,k=PLASTER_WALL,t=.16,y=0,hit=False):
    span=math.dist(p,q)
    with _stand(b,p,q):
        b.box([0,y+h/2,0],[span+.025,h,t],c,k)
        if hit:b.barrier(0,0,span+.105,t+.27)


def _curb(b,line,w=.16,h=.155,c='999c99',y=0,k=GRANITE):
    for p,q in zip(line,line[1:]):
        if math.dist(p,q)>.001:
            b.beam([p[0],y+h*.5,p[1]],[q[0],y+h*.5,q[1]],w,h,c,k,up=Y)


def _lantern(b,p,h=.41,hang=False):
    with b.at(p):
        w=h*.56
        b.box([0,h*.5,0],[w,h-.034,w],LAMP,MILK)
        for y in [.011,h-.011]:
            b.box([0,y,0],[w+.036,.028,w+.036],BROWN,WOOD,bevel=.005)
        for x in TWO:
            for z in TWO:
                b.box([x*w/2,h*.5,z*w/2],[.017,h,.017],MOGI,WOOD)
        for y in [.1*h,.89*h]:
            b.box([0,y,0],[w+.011,.009,w+.011],COPPER,BRASS)
        if hang:b.rod([0,h,0],[0,h+.71,0],.009,BROWN,METAL,m=6)
        b.light([0,h*.57,.16],3.76 if hang else 2.7,'ffd394',.557 if hang else .475)


def _ooculus(b,ring,base,rise,drum,detail=True):
    """Fanned blue-grey seam roof, raised lantern, layered fascias."""
    center=ring.mean(0)
    def at(scale,y):return _layer((ring-center)*scale+center,y)
    t=base+rise
    _skin(b,[at(.984,base-.23),at(1.012,base-.159),at(1.012,base-.081)],'6e5544',WOOD,False)
    _skin(b,[at(1.012,base-.079),at(1.019,base),at(1.,base+.05),
             at(.8,base+.071+rise*.177),at(.54,base+.061+rise*.52),at(drum,t)],
          '626c79',ROOF,False)
    r0=at(1.008,base+.038)
    r1=at(.8,base+.09+rise*.177)
    r2=at(.54,base+.08+rise*.52)
    r3=at(drum,t+.017)
    if detail:
        for q in zip(r0,r1,r2,r3):b.tube(q,.018,'8e9293',METAL,m=5)
    for s in np.linspace(.13,.937,7 if detail else 4):
        f=np.interp(s,[0,.177,.52,1],[1,.8,.54,drum])
        r=at(f,base+.075+rise*s)
        b.tube(np.vstack([r,r[0]]),.021,'525862',ROOF,m=5)
    _skin(b,[at(drum,t-.05),at(drum,t+.86)],'91a1a2',WINDOW,False)
    for p,q in zip(at(drum,t),at(drum,t+.86)):
        b.rod(p,q,.058,'6f5140',WOOD,m=7)
    _skin(b,[at(drum*1.13,t+.823),at(drum*1.15,t+.95),
             at(.04,t+1.28)],'535968',ROOF)
    b.rod([center[0],t+1.26,center[1]],[center[0],t+1.34,center[1]],.156,
          '8b8269',METAL,m=16,cap=True)


def _gallery(b):
    n=44
    ring=_rim([0,0],15.55,10.56,n)
    # Ship-shaped space frame. The skin expands upward, the two rows of
    # struts intersect on different planes, leaving the two portals clear.
    rl=ring*.957
    rh=ring*1.052
    lo=_layer(rl,.42)
    hi=_layer(rh,5.47)
    out=ring*1.031
    carpet=Polygon(rl).buffer(.095)
    b.slab(carpet,-.231,.014,'918786',SILK)
    walk=Polygon(rl).buffer(-.397)
    _map(b,walk)
    for i in range(n):
        j=(i+1)%n
        portal=i%(n//2) in (0,n//2-1)
        p,q,r,s=lo[i],lo[j],hi[i],hi[j]
        outward=norm((p+q)*[1,0,1])
        length=math.dist(p,q)
        if portal:
            b.beam(p*.998+[0,2.403,0],q*.998+[0,2.403,0],.191,.259,MOGI,WOOD,Y)
            a=p*.54+r*.46
            d=q*.54+s*.46
            b.grid([[a,d],[r,s]],'e6d3b5',SHOJI)
            b.beam(a,s,.116,.135,ASH,WOOD,outward)
            b.beam(d,r,.062,.082,HINOKI,WOOD,outward)
        else:
            with _stand(b,p,q):
                b.box([0,.25,0],[length+.012,.53,.59],'bd986c',PLASTER_WALL)
                b.box([0,.504,.225],[length+.014,.12,.232],MOGI,WOOD)
                b.box([0,.192,.302],[length,.089,.054],'706158',STONE)
            # Milled lattices sit in front of a diffusing translucent skin.
            b.grid([[p,q],[r,s]],'fde6c6',SHOJI)
            b.grid([[p+outward*.015,q+outward*.015],
                    [r+outward*.015,s+outward*.015]],'96958c',WINDOW)
            b.beam(p,s,.116,.187,ASH,WOOD,outward)
            b.beam(q,r,.074,.103,MOGI,WOOD,outward)
            for t in (.354,.674):
                l=p*(1-t)+r*t
                u=q*(1-t)+s*t
                b.beam(l,u,.107,.13,MOGI,WOOD,outward)
                for offset in [0.,.33]:
                    v0=l+(u-l)*offset
                    v1=v0+(r-p)*.316+(u-l)*.61
                    b.beam(v0,v1,.039,.072,ASH,WOOD,outward)
            # Structural X is two bays wide. Avoid sawing through the
            # gable ends where the entrance and exit actually pass.
            if i%(n//2)<n//2-2:
                a0=p+outward*.342-Y*.335
                a1=hi[(i+2)%n]+outward*.27
                c0=lo[(i+2)%n]-outward*.156-Y*.381
                c1=r-outward*.178
                b.beam(a0,a1,.278,.283,'ac7041',WOOD,outward,bevel=.017)
                b.beam(c0,c1,.226,.238,'9a5834',WOOD,outward,bevel=.011)
                b.beam(a0-Y*.061,a0+(a1-a0)*.087,.315,.329,'6f6968',METAL,outward)
                for t in (.1,.49,.923):
                    v=a0*(1-t)+a1*t
                    b.rod(v+outward*.126,v+outward*.19,.043,'7b553b',BRASS,m=8,cap=True)
        if i%(n//2):
            b.beam(p-Y*.391,r,.117,.148,MOGI,WOOD,outward)
        b.beam(r,s,.238,.393,ASH,WOOD,Y)
        b.beam(r+Y*.257,s+Y*.257,.262,.29,'efd4a1',PLASTER_WALL,Y)

    # Raised lantern. Thick trusses contract toward the oculus above the
    # suspended central exhibit. The radial crown is open underneath.
    eaves=ring*1.111
    _ooculus(b,eaves,5.96,2.637,.305)
    ceiling=_layer(eaves,5.717)
    cap=_layer(eaves*.287,8.259)
    _skin(b,[ceiling,cap],'99552f',WOOD,False)
    _skin(b,[cap,_layer(eaves*.288,8.877)],'ffde98',MILK,False)
    b.polygon(Polygon(eaves*.291),8.89,'8e5231',WOOD)
    for i in range(n):
        p,q=ceiling[i],cap[i]
        b.beam(p-Y*.24,q-Y*.24,.182,.466,choose(['b17647','a5633a','b47043']),WOOD,Y)
        # Rafter ties follow the actual non-circular ceiling, not a cone.
        for f in (.277,.614,.952):
            a=p*(1-f)+q*f-Y*.104
            d=ceiling[i-1]*(1-f)+cap[i-1]*f-Y*.104
            b.beam(a,d,.136,.178,'d59862',WOOD,Y)
        if i%2==0:
            t=A([q[0]*.88,6.394,q[2]*.88])
            b.beam(t,q-Y*.366,.146,.116,MOGI,WOOD,Y)
            b.beam(t,cap[(i+2)%n]-Y*.383,.12,.132,HINOKI,WOOD,Y)
            b.beam(t,[.09*t[0],5.381,.09*t[2]],.146,.149,HINOKI,WOOD,Y)
    for y,ratio in [(6.377,.88),(6.568,.905),(7.987,1.),(8.205,1.)]:
        _skin(b,[_layer(eaves*.287*ratio,y-.087),_layer(eaves*.287*ratio,y+.087)],
              'd89e67',WOOD,False)
        q=_layer(eaves*.287*ratio,y+.074)
        b.tube(np.vstack([q,q[0]]),.045,'653524',WOOD,7)
    b.lathe([0,5.049,0],[(0,.001),(.01,.278),(.083,.396),(.267,.623),(.37,.64),
                         (.448,.541),(.458,.001)],'9e5b37',WOOD,48)
    b.ring([0,5.114,0],.347,.02,'d9ac6d',BRASS,50)
    b.light([0,5.78,0],9.33,'ffdab0',.769)
    for s in TWO:
        x=15.02*s
        b.box([x,2.739,0],[.493,.329,4.039],MOGI,WOOD)
        for j in TWO:
            b.box([x,1.328,j*1.864],[.476,2.71,.233],ASH,WOOD)
        with b.at([x-.284*s,2.743,0],-s*pi/2):
            b.box(O,[1.18,.245,.045],'6c4731',WOOD)
            b.label([0,0,.031],.993,.147,'入口　展示室' if s>0 else '展示ギャラリー',IVORY,ts='sans')
    for z in np.arange(-10,10.01,1):
        span=16.47*max(.005,1-abs(z/11.4)**2.42)**(1/2.42)
        b.roof(0,float(z),2*span,1.081)
    return ring

def _wheel(b,p,r,z,teeth,k,phase=0):
    """Cut wheel, separate pin boss and arbor. Shader pivots are world units."""
    with b.at([p[0],p[1],z],rz(phase)):
        for radius in (.819*r,.95*r):
            b.ring(O,radius,r*.053,'d49547',k,teeth*3,6,rx(pi/2))
        for i in range(8):
            a=i*tau/8
            b.box([sin(a)*r*.44,cos(a)*r*.44,0],[r*.079,r*.719,.054],
                  'b97236',k,a=rz(-a),bevel=.006)
        for i in range(teeth):
            a=tau*i/teeth
            b.box([sin(a)*r*.992,cos(a)*r*.992,0],[.032,.071,.058],
                  'e4b160',k,a=rz(-a),bevel=.005)
            b.box([sin(a)*r*.886,cos(a)*r*.886,0],[.092,.063,.048],
                  'bd7c3b',k,a=rz(-a))
        b.rod([0,0,-.041],[0,0,.048],r*.188,'9a562f',k,m=32,cap=True)
        b.rod([0,0,-.31],[0,0,.067],.037,'ddae68',BRASS,m=18,cap=True)
        b.rod([0,0,.062],[0,0,.084],.017,'422f2b',METAL,m=8,cap=True)
        b.rod([0,.73*r,0],[0,.73*r,.067],.016,'f5cea1',k,m=10,cap=True)
        # The ferrules and rosettes co-rotate with the wheel. Nothing here
        # changes the two shader pivots or projects into the meshing teeth.
        b.ring([0,0,.047],r*.143,.0065,'e5b665',k,36,6,rx(pi/2))
        b.ring([0,0,.023],r*.848,.005,'e2a658',k,teeth*2,5,rx(pi/2))
        for i in range(8):
            a=i*tau/8
            pin=V(sin(a)*r*.771,cos(a)*r*.771,0)
            b.rod(pin+Z*.016,pin+Z*.041,.009,'f1c27c',k,m=9,cap=True)
            with b.at(O,rz(-a)):
                b.box([0,.269*r,0],[.115*r,.029,.058],'deb15d',k)
        b.rod([0,0,.081],[0,0,.091],.018,'714630',BRASS,m=20,cap=True)
        b.box([0,0,.093],[.024,.004,.005],'3d3031',METAL,a=rz(.426))


def _escapement(b):
    b.box([0,.418,4.27],[2.86,.818,1.13],BROWN,WOOD)
    b.box([0,.835,4.27],[2.989,.083,1.218],HINOKI,WOOD,bevel=.016)
    b.box([0,.646,4.848],[2.491,.24,.034],'aa723e',WOOD,bevel=.01)
    b.label([0,.647,4.872],1.958,.137,'歯車と振り子のしくみ',IVORY)
    b.box([0,1.692,4.008],[2.212,1.654,.119],'673523',WOOD,bevel=.02)
    for s in TWO:
        b.box([s*1.059,1.699,4.218],[.124,1.711,.385],ASH,WOOD,bevel=.017)
        for y in [.93,2.488]:
            b.rod([s*1.059,y,4.39],[s*1.059,y,4.435],.029,GILT,BRASS,m=10,cap=True)
    b.box([0,2.543,4.23],[2.404,.127,.579],HINOKI,WOOD,bevel=.023)
    b.box([0,2.622,4.23],[2.224,.038,.501],BROWN,WOOD)
    b.box([0,2.476,4.311],[1.88,.022,.189],LAMP,MILK)
    b.light([0,2.355,4.579],2.836,'ffdab3',.497)
    b.rod([0,1.543,4.227],[0,1.035,4.227],.013,'daa34c',SWING,m=12)
    b.rod([0,1.038,4.188],[0,1.038,4.262],.107,'c38c50',SWING,m=28,cap=True)
    b.rod([0,1.038,4.255],[0,1.038,4.264],.079,'f2c775',SWING,m=28,cap=True)
    b.ring([0,1.038,4.266],.084,.007,'be722f',SWING,32,6,rx(pi/2))
    b.rod([0,1.543,4.086],[0,1.543,4.259],.046,GILT,BRASS,m=12,cap=True)
    _wheel(b,[-.288,1.775],.43,4.361,36,GEAR)
    _wheel(b,[.428,1.775],.2867,4.361,24,PINION,pi/24)
    for s in TWO:
        q=s*.826
        b.rod([q,1.51,4.177],[q,2.306,4.177],.012,GILT,BRASS,m=8)
        b.lathe([q,1.132,4.177],[(0,.009),(.024,.062),(.288,.063),(.33,.024),(.395,.01)],
                'cc934c',BRASS,26)
        # A sheave at the crown carries the fall of the weight back to the case.
        b.box([q,2.384,4.107],[.114,.146,.051],MOGI,WOOD,bevel=.006)
        b.rod([q,2.352,4.094],[q,2.352,4.215],.019,'a8753d',BRASS,m=16,cap=True)
        b.rod([q,2.352,4.148],[q,2.352,4.196],.064,'c89752',BRASS,m=24,cap=True)
        b.ring([q,2.352,4.199],.048,.006,GILT,BRASS,24,5,rx(pi/2))
        b.rod([q-s*.056,2.35,4.181],[q-s*.056,2.001,4.168],.006,'ba8b57',ROPE,m=6)
        b.rod([q-s*.056,2.001,4.168],[q-s*.207,1.874,4.157],.006,'ba8b57',ROPE,m=6)
        b.rod([q-s*.207,1.874,4.062],[q-s*.207,1.874,4.17],.016,'af7445',BRASS,m=12,cap=True)
        for y in [1.172,1.215,1.375,1.408]:
            b.rod([q,y,4.177],[q,y+.012,4.177],.067,'835732',BRASS,m=24,cap=True)
    for x in np.linspace(-.358,.358,17):
        b.box([x,.934+.187*(1-cos(x*1.68)),4.123],[.01,.053 if abs(x)<.001 else .024,.059],
              GILT,BRASS,a=rz(x*1.68))
    b.barrier(0,4.29,3.186,1.433)


def _die(b,p,s,layout=(3,5,1),paint='c7864c'):
    with b.at(p):
        b.box(O,[s]*3,paint,WOOD,bevel=.0065)
        patterns=[(),[(0,0)],[(-1,-1),(1,1)],[(-1,-1),(0,0),(1,1)],
                  [(-1,-1),(1,1),(-1,1),(1,-1)],
                  [(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],
                  [(x,y) for x in TWO for y in (-1,0,1)]]
        for j,pose in enumerate([0,rx(-pi/2),pi/2,pi,rx(pi/2),-pi/2]):
            val=layout[j%3] if j<3 else 7-layout[j%3]
            with b.at(O,pose):
                for x,y in patterns[val]:
                    b.rod([x*s*.284,y*s*.283,s*.497],[x*s*.284,y*s*.283,s*.512],
                          s*(.133 if val==1 else .082),'772b20' if val==1 else '492a21',WOOD,m=9,cap=True)


def _puzzle(b,p,mode):
    """Original miniature tabletop mechanisms, modelled on all visible sides."""
    with b.at(p):
        if mode==0:
            with b.at([-.134,0,.018],-.164):
                for idx in range(7):
                    i=idx%2
                    j=(idx//2)%2
                    z=.059 if idx<4 else -.059
                    _die(b,[(i-.5)*.119,.06+j*.119,z],.118,
                         [(2,4,6),(4,1,5),(3,5,1),(1,6,3)][idx%4])
            with b.at([.203,.066,.117],.397):_die(b,O,.132)
        elif mode==1:
            with b.at([.045,0,.027],.183):
                b.box([0,.122,0],[.277,.235,.279],'83462a',WOOD,bevel=.014)
                b.box([0,.183,.14],[.265,.019,.006],'4c2a21',WOOD)
                for y in [.067,.14]:
                    for x in [-.075,.075]:
                        b.rod([x,y,.139],[x,y,.145],.023,'462e20',WOOD,m=16,cap=True)
                for x,z in [(-.069,0),(0,0),(.069,0),(-.069,-.072),(0,.077),(.069,.077)]:
                    b.rod([x,.239,z],[x,.244,z],.022,'402318',WOOD,m=18,cap=True)
                b.rod([0,.108,-.147],[0,.108,-.14],.036,'c29443',BRASS,m=18,cap=True)
                b.rod([.135,.118,0],[.143,.118,0],.024,'e2b470',BRASS,m=16,cap=True)
            for i in range(3):
                b.ellipsoid([-.232+i*.062,.032,.166],(.031,)*3,('e5bf72','94272c','263956')[i],URUSHI,12,6)
        elif mode==2:
            b.box([0,.026,0],[.466,.052,.33],ASH,WOOD,bevel=.01)
            for s in TWO:
                b.box([s*.225,.068,0],[.014,.053,.33],PINE,WOOD)
                b.box([0,.068,.157*s],[.437,.053,.014],PINE,WOOD)
            for i in range(7):
                x=-.18+.057*i
                b.box([x,.065,.035*(-1)**i],[.009,.047,.208],HINOKI,WOOD)
                b.rod([x+.027,.05,.098*(-1)**i],[x+.027,.054,.098*(-1)**i],.017,BROWN,WOOD,m=12,cap=True)
            b.ellipsoid([-.155,.072,.123],(.019,)*3,'d8be83',BRASS,14,7)
        elif mode==3:
            b.box([0,.021,0],[.411,.043,.152],ASH,WOOD,bevel=.008)
            for x in [-.135,0.,.135]:
                b.rod([x,.043,0],[x,.253,0],.007,BROWN,WOOD,m=10,cap=True)
            for i in range(7):
                x=[-.135,-.135,.135,0,0,.135,0][i]
                y=.043+([0,1,0,0,1,1,2][i])*.024
                b.rod([x,y,0],[x,y+.021,0],.064-i*.006,('993e2c','f1c65c','456553')[i%3],
                      URUSHI,m=18,cap=True)
        elif mode==4:
            b.box([0,.026,0],[.477,.053,.279],'814921',WOOD,bevel=.008)
            for i in range(7):
                x=(i-3)*.063
                y=.063+.033*(i%3)
                b.rod([x,.05,0],[x,.267,0],.005,'ba7e3d',BRASS,m=7)
                b.ellipsoid([x,y+.076,0],[.026,.029,.027],('ae492c','597680','b89d62')[i%3],GLAZE,10,6)
            b.box([0,.268,0],[.485,.024,.062],ASH,WOOD)
        elif mode==5:
            for dx,dz,s in [(-.112,.017,1),(.115,-.065,.82),(.141,.113,.63)]:
                profile=[(.0,.004),(.025,.014),(.053,.067),(.064,.085),(.092,.087),
                         (.112,.057),(.123,.026),(.208,.012),(.211,.001)]
                with b.at([dx,.004,dz],rz(dx*1.4)):
                    b.lathe(O,A(profile)*s,HINOKI,WOOD,24)
                    for j in range(3):
                        b.ring([0,s*(.077+.008*j),0],.086*s,.004*s,
                               ('972524','ead067','2e5048')[j],URUSHI,25,5)
        elif mode==6:
            for i in range(3):
                with b.at([.12*(i-1),0,.07*sin(2*i)],i*.56):
                    _die(b,[0,.056,0],.11,[(2,5,3),(3,1,5),(5,1,4)][i],['a16938','c79867','c47e4f'][i])
        elif mode==7:
            # Interlocking burr puzzle/key.
            with b.at([0,.18,0],rot(.39)@rz(.304)):
                for a,c in zip([0,pi/2,rz(pi/2)],['8d4b24','a96632','d19951']):
                    with b.at(O,a):
                        for s in TWO:
                            b.box([0,.046*s,0],[.314,.081,.084],c,WOOD,bevel=.008)
                            for j in TWO:
                                b.box([.127*j,.046*s,0],[.012,.083,.086],BROWN,WOOD)
        else:
            b.box([0,.039,0],[.391,.077,.24],BROWN,WOOD,bevel=.01)
            b.box([0,.118,0],[.407,.083,.251],HINOKI,WOOD,bevel=.007)
            for i in range(9):
                for j in range(5):
                    x,z=(i-4)*.04,(j-2)*.04
                    b.box([x,.162,z],[.028,.005,.028],('754324','b48252','eace95','553728')[(i+3*j)%4],
                          WOOD,a=pi/4)
            b.box([0,.087,.13],[.04,.062,.012],GILT,BRASS)
            b.rod([0,.089,.132],[0,.089,.144],.007,BROWN,METAL,m=10,cap=True)


def _model_ship(b,x,y,z,s=1):
    """Small Kitamaebune. The timbers, covers and footropes run to both rails."""
    with b.at([x,y,z]):
        def station(u,v,t):
            # Broad stern on the left; the bow has a steeper rise and narrow stem.
            belly=.152+.848*max(0,sin(pi*u))**.521
            breadth=(.065+.091*v)*belly*(1.116-.179*u)
            return s*V((u-.5)*(.805+.369*v),
                       .067+.226*v+(.121*v+.014)*abs(2*u-1)**2+.047*v*u**5,
                       breadth*t)
        b.box([0,.016*s,0],A([.874,.032,.336])*s,BROWN,WOOD,bevel=.007*s)
        b.box([0,.035*s,0],A([.811,.017,.311])*s,ASH,WOOD,bevel=.004*s)
        for u in [.233,.767]:
            k=station(u,0,0)
            b.box(k-Y*.012*s,A([.056,.04,.284])*s,MOGI,WOOD)
            for t in TWO:
                b.beam(k+V(0,-.018,.116*t)*s,station(u,.246,t),.039*s,.032*s,ASH,WOOD,up=X)
        us=np.linspace(0,1,25)
        for t in TWO:
            # Lapstrakes, dark rubbing rail and shaped ribs, not printed seams.
            def row(v):return A([station(u,v,t) for u in us])
            for i,c in enumerate(['51332c','7d3b27','98522e','b16a3a','8c4a30']):
                a,b0=row(i*.2),row((i+1)*.2)
                b.grid([a,b0]if t<0 else [b0,a],c,WOOD)
                b.tube(b0,.006*s,BROWN,WOOD,m=5)
            b.tube(row(1)+Y*.005*s,.013*s,'673725',WOOD,m=8)
            for u in np.linspace(.086,.923,14):
                p=station(u,.094,t)
                q=station(u,.986,t)
                b.beam(p,q,.01*s,.011*s,HINOKI,WOOD)
            for u in np.linspace(.115,.891,10):
                p=station(u,.998,t)
                b.rod(p,p+Y*.048*s,.006*s,BROWN,WOOD,m=6)
            b.tube(row(1)+Y*.05*s,.006*s,MOGI,WOOD,m=6)
        for u in [0,1]:
            b.grid([[station(u,v,t) for t in TWO] for v in [0,.25,.5,.75,1]],ASH,WOOD)
            b.beam(station(u,0,0),station(u,1,0)+Y*.093*s,.024*s,.046*s,MOGI,WOOD)
        for i in range(9):
            l,r=i*2/9-1,(i+1)*2/9-1
            b.grid([[station(u,1,t) for u in us] for t in [l,r]],
                   C('ca9360')*(.971+.046*(i%2)),WOOD)
        b.grid([[station(u,0,t) for u in us] for t in [1,-1]],MOGI,WOOD)
        b.tube([station(u,0,0) for u in us],.011*s,BROWN,WOOD,m=6)
        # Rudder and the aft deckhouse with lattice shutters.
        b.beam(V(-.481,.123,0)*s,V(-.573,.421,0)*s,.071*s,.026*s,'573524',WOOD)
        b.beam(V(-.552,.426,0)*s,V(-.323,.357,0)*s,.021*s,.02*s,MOGI,WOOD)
        b.box(V(-.345,.378,0)*s,V(.201,.125,.186)*s,MOGI,WOOD,bevel=.005*s)
        for t in TWO:
            b.box(V(-.345,.391,t*.093)*s,V(.177,.059,.01)*s,BROWN,WOOD)
            for x0 in np.linspace(-.427,-.263,6):
                b.box(V(x0,.388,t*.099)*s,V(.009,.078,.009)*s,HINOKI,WOOD)
        b.box(V(-.345,.446,0)*s,V(.231,.021,.238)*s,ASH,WOOD,bevel=.006*s)
        for x0 in [-.152,.132,.313]:
            y0=station(.5+x0/1.174,1,0)[1]
            b.box([x0*s,y0+.009*s,0],V(.136,.039,.164)*s,'6e412b',WOOD)
            for i in range(-2,3):
                b.box([x0*s,y0+.029*s,.031*i*s],V(.126,.011,.026)*s,HINOKI,WOOD)
        # Square yard, mast foot, sheave and boltrope. The billow has vertical
        # seams and a slight twist so the sail also reads edge-on from the aisle.
        b.rod(Y*.284*s,Y*1.091*s,.017*s,MOGI,WOOD,s=.009*s,m=16)
        b.rod(Y*.299*s,Y*.36*s,.042*s,COPPER,BRASS,s=.031*s,m=18,cap=True)
        b.rod(Y*1.066*s,Y*1.095*s,.017*s,GILT,BRASS,m=14,cap=True)
        def sail(u,v):
            x0=(u-.5)*(.541+.176*v)
            bulge=sin(v*pi)
            return s*V(x0,.482+.526*v+.017*sin(pi*u)*(v-1),
                       .028+.122*bulge+.011*sin(pi*9*u)**2*bulge+.061*x0)
        for v in [0,1]:
            b.rod(sail(-.092,v),sail(1.092,v),.011*s,MOGI,WOOD,m=12,cap=True)
            b.rod(sail(.5,v),sail(.5,v)-Z*.031*s,.014*s,HINOKI,WOOD,m=8)
        for i in range(9):
            q=np.array([[sail((i+u)/9,v) for u in [0,.5,1]] for v in np.linspace(0,1,11)])
            b.grid(q,C('f1e6cc')*(.973+.024*(i%2)),CLOTH)
            b.tube(q[:,0,:],.0031*s,'b09970',ROPE,m=5)
            if i==8:b.tube(q[:,-1,:],.0031*s,'b09970',ROPE,m=5)
        for t in TWO:
            for j in [0,1]:
                b.rod(Y*1.065*s,station(.044 if j==0 else .952,1,t),.0037*s,'674831',ROPE,m=5)
                b.rod(sail(j,0),station(.243+.496*j,1,t),.0034*s,'81613b',ROPE,m=5)
                b.rod(sail(j,1),station(.055+.875*j,1,t),.0031*s,'745134',ROPE,m=5)
            b.rod(Y*1.075*s,sail(0 if t<0 else 1,1),.004*s,BROWN,ROPE,m=6)
            # Shrouds and ratlines aft of the cloth, ending at the gunwale.
            a=station(.166,1,t)
            c=station(.284,1,t)
            top=V(-.198,.993,.012)*s
            b.rod(a,top,.004*s,BROWN,ROPE,m=6)
            b.rod(c,top,.004*s,BROWN,ROPE,m=6)
            for q in np.linspace(.056,.729,10):
                b.rod(a*(1-q)+top*q,c*(1-q)+top*q,.0028*s,'97754c',ROPE,m=5)


def _brass_ball(b,p,r,c=GILT,m=24):
    # Single poles, avoiding the stack of collapsed triangles at lathe caps.
    v=np.linspace(-pi/2,pi/2,11)[1:-1,None]
    u=tau*np.arange(m)[None,:]/m
    n=np.stack([np.cos(v)*np.cos(u),np.broadcast_to(np.sin(v),(len(v),m)),
                np.cos(v)*np.sin(u)],axis=2).reshape(-1,3)
    last=len(n)-m
    i=np.arange(m)
    j=(i+1)%m
    faces=[np.column_stack((i*0+len(n),i,j)),
           np.column_stack((i*0+len(n)+1,last+j,last+i))]
    for t in range(0,last,m):
        faces.extend([np.column_stack((i,i+m,j))+t,np.column_stack((j,i+m,j+m))+t])
    n=np.vstack([n,-Y,Y])
    b.add(n*r+p,np.vstack(faces),c,BRASS,normals=n)


def _hand_crank(b,p,r,stroke,handle,c=GILT):
    with b.at(p,rz(-.914)):
        b.rod(-Z*.014,Z*.024,r,c,BRASS,m=16,cap=True)
        b.beam(O,Y*stroke,r*1.33,r*.758,c,BRASS)
        b.rod(Y*stroke-Z*.015,Y*stroke+Z*handle,r*.451,c,BRASS,m=10,cap=True)
        b.rod(Y*stroke+Z*.018,Y*stroke+Z*handle,r*.701,MOGI,WOOD,s=r*.91,m=16,cap=True)


def _electrostatic(b):
    """Twin influence plates, neutralising brushes and two foil-clad Leyden jars.
    A teaching model, distinct from the Benkichi device in the inner shop.
    """
    b.box([0,.023,0],[.774,.046,.457],BROWN,WOOD,bevel=.009)
    b.box([0,.054,0],[.752,.027,.437],ASH,WOOD,bevel=.006)
    centre=Y*.464
    for s in TWO:
        # Glass, a turned perimeter and individual tinfoil sectors on the outside.
        z=s*.034
        with b.at(centre+Z*z,0 if s>0 else pi):
            b.rod(-Z*.004,Z*.004,.311,'9bc4cd',GLASS,m=52,cap=True)
            b.ring(O,.308,.007,'8eb2ab',METAL,48,5,rx(pi/2))
            for i in range(20):
                a=tau*(i+.079*s)/20
                with b.at([0,0,.006],rz(a)):
                    b.grid([[[-.012,.184,0],[.012,.184,0]],
                            [[-.021,.201,0],[.021,.201,0]],
                            [[-.021,.266,0],[.021,.266,0]],
                            [[-.013,.282,0],[.013,.282,0]]],
                           ('c2d0ca' if i%2 else 'b6c8ca') if s>0 else '819fa3',METAL,n=Z)
            b.rod(O,Z*.051,.049,COPPER,BRASS,s=.039,m=24,cap=True)
            b.rod(Z*.046,Z*.076,.026,GILT,BRASS,m=24,cap=True)
            with b.at(Z*.056,rz(.826)):
                b.rod(-X*.235,X*.235,.009,GILT,BRASS,m=8)
                for t in TWO:
                    b.rod(X*.231*t,X*.231*t-Z*.023,.014,COPPER,BRASS,m=12,cap=True)
                    for dx in [-.009,0,.009]:
                        x=.231*t+dx
                        b.rod([x,0,-.021],[x-.012*t,0,-.048],.0035,'67433a',METAL,m=6)
        # Rear post is behind the drive pulley.
        x=.283*s
        b.lathe([x,.066,.133],[(0,.064),(.013,.071),(.203,.071),(.223,.069),
                               (.232,.048),(.263,.047)],'98c8b8',GLASS,m=28)
        b.rod([x,.079,.133],[x,.23,.133],.073,'a4aaa5',METAL,m=28,cap=True)
        for y in [.078,.218,.321]:
            b.rod([x,y,.133],[x,y+.013,.133],.079 if y<.27 else .058,GILT,BRASS,m=28,cap=True)
        b.rod([x,.226,.133],[x,.429,.133],.009,GILT,BRASS,m=10)
        b.rod([x,.332,.133],[x,.367,.133],.037,BROWN,WOOD,s=.023,m=20,cap=True)
        b.tube([[x,.414,.133],[s*.361,.454,.091],[s*.361,.464,0],
                [s*.361,.466,-.069]],.012,GILT,BRASS,m=8)
        for side in TWO:
            b.rod([s*.353,.464,side*.069],[s*.236,.464,side*.069],.008,GILT,BRASS,m=8)
            for p in range(6):
                xx=s*(.254+.012*p)
                b.rod([xx,.464,side*.069],[xx,.464,side*.045],.003,'ddb561',BRASS,m=5)
        _brass_ball(b,V(x,.413,.133),.026,COPPER,14)
        # The split brass terminals rise above the collectors. Leave an air gap.
        end=V(s*.072,.764,.126)
        b.rod([x,.413,.133],end,.01,GILT,BRASS,m=10)
        _brass_ball(b,end,.047,'eab963')
        b.rod([s*.361,.069,0],[s*.361,.46,0],.02,MOGI,WOOD,s=.015,m=16)
        for y in [.068,.396]:
            b.rod([s*.361,y,0],[s*.361,y+.029,0],.025,GILT,BRASS,m=16,cap=True)
    b.rod(centre-Z*.188,centre+Z*.143,.016,GILT,BRASS,m=16)
    b.box([0,.262,-.175],[.077,.398,.047],MOGI,WOOD,bevel=.009)
    for y in [.086,.431]:
        b.box([0,y,-.174],[.091,.045,.067],COPPER,BRASS,bevel=.005)
    b.rod([0,.464,-.213],[0,.464,-.148],.046,MOGI,WOOD,m=24,cap=True)
    # Belt reduction, crank and two pulleys on the rear side.
    for x,y,r in [(0,.464,.026),(.145,.192,.103)]:
        b.rod([x,y,-.158],[x,y,-.221],r,'995632',WOOD,m=24,cap=True)
        b.ring([x,y,-.196],r,.006,'573934',ROPE,28,5,rx(pi/2))
    for x0,y0,x1,y1 in [(-.026,.459,.045,.166),(.018,.483,.221,.26)]:
        b.rod([x0,y0,-.196],[x1,y1,-.196],.005,'573934',ROPE,m=6)
    b.box([.145,.138,-.133],[.051,.144,.046],ASH,WOOD,bevel=.004)
    with b.at([.145,.192,-.222],pi):_hand_crank(b,O,.019,.071,.072)
    b.box([0,.233,.123],[.041,.339,.039],MOGI,WOOD,bevel=.006)
    b.rod([0,.392,.123],[0,.464,.123],.021,COPPER,BRASS,m=16)
    b.rod(centre+Z*.101,centre+Z*.156,.031,GILT,BRASS,m=24,cap=True)


def _benkichi(b):
    """Enlarged shop model, based on the Ishikawa Prefectural History Museum
    photograph of the rotary interrupter attributed to Ono Benkichi, GI00322.
    https://www.ishikawa-rekihaku.jp/collection/detail.php?cd=GI00322
    """
    wood='974830'
    metal='604332'
    for y,w,h,d,c in [(.019,.829,.038,.578,BROWN),(.042,.816,.028,.568,wood),
                      (.071,.751,.039,.516,MOGI),(.246,.677,.335,.45,wood),
                      (.408,.689,.027,.457,BROWN),(.428,.696,.036,.469,wood)]:
        b.box([0,y,0],[w,h,d],c,WOOD,bevel=.009)
    for s in TWO:
        b.box([s*.325,.246,0],[.024,.324,.454],BROWN,WOOD)
        for t in TWO:
            q=V(s*.245,.446,t*.159)
            b.rod(q,q+.012*Y,.032,metal,BRASS,m=24,cap=True)
            b.rod(q+.008*Y,q+.061*Y,.02,metal,BRASS,s=.016,m=16,cap=True)
            _brass_ball(b,q+.063*Y,.019,metal,16)
        b.box([0,.453,s*.064],[.139,.016,.112],metal,BRASS,bevel=.004)
        b.box([0,.553,s*.048],[.083,.223,.033],metal,BRASS,bevel=.008)
        b.rod([0,.477,s*.064],[0,.477,s*.076],.018,COPPER,BRASS,m=20,cap=True)
        for dx in TWO:
            b.rod([dx*.048,.458,s*.098],[dx*.048,.467,s*.098],.009,COPPER,BRASS,m=10,cap=True)
    with b.at([0,.666,0]):
        b.rod(-Z*.024,Z*.024,.197,'49332e',METAL,m=64,cap=True)
        for i in range(24):
            with b.at(O,rz(tau*i/24)):
                b.box([0,.192,0],[.026,.014,.052],'d4a960',BRASS)
        for s in TWO:
            for i,r in enumerate([.085,.121,.164,.187]):
                b.ring([0,0,.023*s],r,.006,metal if i<3 else '74543b',BRASS,48,6,rx(pi/2))
            b.rod([0,0,s*.031],[0,0,s*.072],.042,metal,METAL,m=24,cap=True)
            b.rod([0,0,s*.067],[0,0,s*.086],.028,COPPER,BRASS,m=24,cap=True)
        _hand_crank(b,[0,0,.097],.022,.078,.112,metal)
        arc=np.linspace(-1.385,1.017,24)
        b.tube([[.216*cos(t),.216*sin(t),0]for t in arc],.011,metal,BRASS,m=10,cap=True)
        b.rod([.113,.184,0],[.101,.166,0],.014,'cdac67',BRASS,m=12,cap=True)
        b.rod([.042,-.221,0],[.043,-.169,0],.017,metal,BRASS,m=12,cap=True)


def _bellows_camera(b):
    """Cherry wood field camera, rising front and a tapered leather bellows."""
    # Hinged tripod feet, brass slide shoes and folding spreaders.
    for angle in [pi,-1.113,1.113]:
        with b.at(O,angle):
            b.rod([0,0,.225],[0,.018,.225],.019,'714330',WOOD,m=16,cap=True)
            b.rod([0,.013,.225],[0,.041,.208],.016,'613a2e',WOOD,s=.02,m=12,cap=True)
            b.beam([0,.027,.219],[0,.246,.079],.036,.026,ASH,WOOD,bevel=.004)
            b.beam([0,.051,.204],[0,.063,.197],.044,.034,GILT,BRASS)
            for s in TWO:
                b.beam([s*.018,.166,.131],[s*.026,.306,.047],.017,.029,HINOKI,WOOD)
                b.rod([s*.028,.182,.124],[s*.044,.182,.124],.009,GILT,BRASS,m=10,cap=True)
            b.rod([0,.16,.139],[0,.205,0],.006,GILT,BRASS,m=8)
    b.rod([0,.193,0],[0,.324,0],.025,COPPER,BRASS,m=24,cap=True)
    b.lathe(O,[(.284,.046),(.292,.079),(.313,.092),(.324,.092),(.328,.064)],MOGI,WOOD,m=32)
    b.box([0,.33,0],[.423,.026,.39],MOGI,WOOD,bevel=.007)
    for s in TWO:
        b.box([s*.152,.357,.036],[.068,.034,.432],ASH,WOOD,bevel=.004)
        b.box([s*.152,.375,.036],[.036,.008,.422],GILT,BRASS)
        for z in np.linspace(-.128,.227,20):
            b.box([s*.152,.381,z],[.028,.007,.006],'875631',BRASS)
        # Geared focus shaft, milled knobs and guide screws.
        b.rod([.16*s,.399,.153],[.257*s,.399,.153],.009,'6c4f31',BRASS,m=10)
        b.rod([.216*s,.399,.153],[.245*s,.399,.153],.031,GILT,BRASS,m=24,cap=True)
        for n in range(12):
            a=n*tau/12
            p=V(.216*s,.399+.031*cos(a),.153+.031*sin(a))
            b.rod(p,p+X*.029*s,.0036,'985827',BRASS,m=5)
    # Dark slide in the back standard, a folding carrying handle and ground glass.
    b.box([0,.555,-.146],[.479,.42,.055],ASH,WOOD,bevel=.009)
    b.box([0,.561,-.177],[.427,.357,.023],BROWN,WOOD,bevel=.005)
    b.box([0,.56,-.191],[.367,.307,.012],'8e9581',GLAZE)
    for s in TWO:
        b.box([0,.56+.051*s,-.199],[.36,.004,.004],'cec7a8',PLAIN)
        b.box([s*.061,.56,-.2],[.004,.304,.004],'cec7a8',PLAIN)
        b.rod([s*.218,.591,-.176],[s*.218,.591,-.212],.017,GILT,BRASS,m=12,cap=True)
        b.box([s*.112,.766,-.141],[.044,.018,.047],COPPER,BRASS)
    b.tube([[-.112,.766,-.141],[-.082,.809,-.141],[.082,.809,-.141],
            [.112,.766,-.141]],.012,BROWN,WOOD,m=9,fac=3)
    # Independent faces on front/back slopes keep the fold line sharp at oblique angles.
    def fold(t,peak):
        x=.193-.051*t+.017*peak
        y=.164-.04*t+.017*peak
        r=.024-.005*t
        z=-.122+.256*t
        return A([[-x+r,-y,z],[x-r,-y,z],[x,-y+r,z],[x,y-r,z],[x-r,y,z],
                  [-x+r,y,z],[-x,y-r,z],[-x,-y+r,z],[-x+r,-y,z]])+Y*.56
    last=fold(0,0)
    for i in range(20):
        row=fold((i+1)/20,1-i%2)
        for q in range(8):
            b.grid([row[q:q+2],last[q:q+2]],'754133' if i%2 else '422628',SILK)
        last=row
    # Front standard, brass rise slots, and threaded portrait objective.
    b.box([0,.558,.149],[.388,.362,.042],ASH,WOOD,bevel=.008)
    b.box([0,.561,.172],[.305,.269,.024],MOGI,WOOD,bevel=.006)
    for s in TWO:
        b.box([s*.177,.545,.173],[.022,.319,.014],GILT,BRASS)
        b.box([s*.177,.62,.181],[.007,.159,.005],BROWN,METAL)
        b.rod([s*.177,.57,.177],[s*.177,.57,.211],.014,'dca54d',BRASS,m=14,cap=True)
        b.beam([s*.173,.378,.246],[s*.176,.606,.18],.018,.012,COPPER,BRASS)
        for t in TWO:
            b.rod([s*.132,.56+.109*t,.181],[s*.132,.56+.109*t,.192],.009,GILT,BRASS,m=10,cap=True)
    with b.at([0,.56,.178],rx(pi/2)):
        b.lathe(O,[(0,.116),(.009,.121),(.021,.121),(.026,.102),
                   (.035,.083),(.109,.083),(.117,.102),(.146,.106),(.159,.098),
                   (.16,.079)],'daa24f',BRASS,m=36)
        for y,r in [(.024,.108),(.048,.085),(.094,.085),(.126,.104),(.147,.106)]:
            b.rod([0,y,0],[0,y+.007,0],r,'915633',BRASS,m=28)
        # A recessed pupil and one optical surface. Stacking opaque end caps
        # here causes a fan of dark fragments when the camera turns sideways.
        b.lathe(O,[(.157,.08),(.164,.078),(.164,.068),(.149,.063)],'342d2c',METAL,m=36)
        b.lathe(O,[(.149,.066),(.158,.059),(.163,.043),(.165,.035)],'355864',GLAZE,m=36)
        b.rod(Y*.142,Y*.165,.035,'1f303b',GLAZE,m=36,cap=True)
        b.ring(Y*.163,.074,.0035,'edc678',BRASS,36,5)
        b.rod([-.09,.071,0],[-.116,.071,0],.011,COPPER,BRASS,m=14)
        b.rod([-.106,.071,0],[-.121,.071,0],.022,GILT,BRASS,m=16,cap=True)


def _drum(b):
    """Taiko with a convex lacquer shell and a crank-driven pair of beaters."""
    b.box([0,.021,0],[.684,.042,.467],BROWN,WOOD,bevel=.009)
    b.box([0,.05,0],[.657,.024,.443],ASH,WOOD,bevel=.005)
    for s in TWO:
        x=s*.248
        b.box([x,.08,0],[.107,.057,.404],MOGI,WOOD,bevel=.009)
        b.box([x,.343,-.024],[.05,.497,.061],ASH,WOOD,bevel=.006)
        for t in TWO:
            b.beam([x,.102,t*.161],[x,.319,-.024],.029,.038,HINOKI,WOOD,up=X,bevel=.004)
        b.rod([x,.581,-.024],[s*.183,.581,-.024],.024,GILT,BRASS,m=14)
        b.rod([s*.225,.576,-.024],[s*.274,.576,-.024],.058,'9c532a',WOOD,m=24,cap=True)
        b.rod([x,.576,-.024],[s*.286,.576,-.024],.027,COPPER,BRASS,m=18,cap=True)
        b.rod([x,.327,.012],[x,.327,.033],.016,GILT,BRASS,m=12,cap=True)
    with b.at([0,.584,-.025],rx(pi/2)):
        b.lathe(O,[(-.137,.171),(-.113,.183),(-.062,.198),(0,.202),
                   (.062,.198),(.113,.183),(.137,.171)],'a64029',URUSHI,m=44)
        for s in TWO:
            b.rod(Y*.131*s,Y*.148*s,.172,'efcd9d',SILK,m=44,cap=True)
            b.ring(Y*.144*s,.168,.009,'e7bd86',SILK,44,6)
            b.ring(Y*.117*s,.182,.008,'582c26',WOOD,40,6)
            for i in range(20):
                a=(i+.25*s)*tau/20
                p=V(.154*cos(a),.146*s,.154*sin(a))
                b.rod(p,p+Y*.009*s,.0086,'633226',METAL,s=.007,m=8,cap=True)
        # The lacing follows the curve rather than entering the bulging shell.
        for i in range(32):
            side=1 if i%2 else -1
            points=[]
            for u,r in [(0,.186),(.263,.202),(.5,.211),(.737,.202),(1,.186)]:
                a=(i+u)*tau/32
                points.append([r*cos(a),side*(.123-u*.246),r*sin(a)])
            b.tube(points,.0057,'dabd85',ROPE,m=5)
    # Countershaft, escapement wheel and paired off-centre crank pins.
    b.rod([-.301,.209,-.014],[.298,.209,-.014],.016,COPPER,BRASS,m=16)
    for s in TWO:
        x=s*.132
        b.box([x,.139,-.014],[.037,.149,.052],ASH,WOOD,bevel=.005)
        b.rod([x,.23,-.038],[x,.23,.224],.013,COPPER,BRASS,m=12)
        with b.at([x,.23,.173],rz(.53*s)):
            b.rod(-Z*.024,Z*.021,.08,'d79e51',BRASS,m=32,cap=True)
            b.rod(Z*.021,Z*.024,.063,MOGI,WOOD,m=28,cap=True)
            b.rod(Z*.024,Z*.031,.021,GILT,BRASS,m=16,cap=True)
            for j in range(14):
                with b.at(O,rz(tau*j/14)):
                    b.box([0,.081,0],[.017,.018,.035],HINOKI,WOOD)
            b.rod([0,.045,.023],[0,.045,.061],.011,GILT,BRASS,m=10,cap=True)
        # Link from eccentric pin to pivot, then a lever and a turned beater.
        q=V(x-.045*sin(.53*s),.23+.045*cos(.53*s),.227)
        pivot=V(.189*s,.364,.191)
        tip=V(s*.081,.589+.042*s,.158 if s>0 else .192)
        b.beam(q,pivot,.019,.018,COPPER,BRASS)
        b.beam([s*.248,.301,.006],pivot,.029,.023,ASH,WOOD)
        b.rod(pivot-Z*.032,pivot+Z*.027,.023,GILT,BRASS,m=14,cap=True)
        b.rod(pivot,tip,.011,HINOKI,WOOD,s=.017,m=12)
        _brass_ball(b,tip,.03,'e1af6f',18)
    # Common drive wheel linking the two eccentric disks.
    b.rod([0,.23,-.029],[0,.23,.217],.014,COPPER,BRASS,m=12,cap=True)
    b.rod([0,.23,.151],[0,.23,.192],.042,COPPER,BRASS,m=24,cap=True)
    b.rod([0,.23,.19],[0,.23,.211],.022,GILT,BRASS,m=18,cap=True)
    for i in range(8):
        with b.at([0,.23,.17],rz(tau*i/8+.185)):
            b.box([0,.044,0],[.014,.016,.033],'d69b50',BRASS)
    b.rod([-.029,.208,-.014],[.029,.208,-.014],.038,MOGI,WOOD,m=16,cap=True)
    with b.at([.298,.209,-.014],pi/2):
        _hand_crank(b,O,.014,.081,.061)


def _instrument(b,j,compact=False):
    if j==0:
        _model_ship(b,0,0,0,.811 if compact else 1.049)
    elif j==1:
        # Orbits and gimbals.
        b.lathe(O,[(0,.18),(.037,.211),(.065,.094),(.27,.054),(.351,.152)],ASH,WOOD,30)
        with b.at([0,.668,0],rz(-.354)):
            for a,rr in [(0,.318),(rx(.746),.315),(rx(pi/2),.325),(rz(pi/2),.33)]:
                b.ring(O,rr,.013,GILT,BRASS,52,6,a)
            b.rod(-Y*.405,Y*.405,.011,'97552e',BRASS,m=9)
            b.ellipsoid(O,[.189]*3,'537a7b',GLAZE,24,12)
            for i in range(8):
                b.ring(O,.191,.003,'e2c987',BRASS,28,5,rot(i*pi/8)@rx(pi/2))
            for i in range(-3,4):
                b.ring([0,i*.045,0],sqrt(.191**2-(i*.045)**2),.002,'edd99e',BRASS,26,5)
    elif j==2:
        # Vertical weight-driven clock.
        b.box([0,.528,0],[.291,1.055,.286],BROWN,WOOD,bevel=.013)
        for y,w in [(.025,.438),(.73,.422),(1.108,.476)]:
            b.box([0,y,0],[w,.069,w],ASH,WOOD,bevel=.008)
        b.rod([0,.916,.134],[0,.916,.184],.143,'f5da98',BRASS,m=48,cap=True)
        for i in range(12):
            a=i*tau/12
            b.box([.118*sin(a),.916+.118*cos(a),.186],[.012,.026,.006],BROWN,WOOD,a=rz(-a))
        for a,sz in [(-.526,.064),(1.074,.095)]:
            b.rod([0,.916,.194],[sin(a)*sz,.916+sz*cos(a),.194],.006,BROWN,METAL,m=7)
        b.box([0,.368,.145],[.211,.591,.006],'46261e',WOOD)
        for x in (-.068,.064):
            h=.157 if x<0 else .377
            b.rod([x,h,.168],[x,.715,.168],.005,GILT,BRASS,m=7)
            b.rod([x,h,.168],[x,h+.186,.168],.031,'be8438',BRASS,m=16,cap=True)
    elif j==3:_drum(b)
    elif j==4:_electrostatic(b)
    elif j==5:_bellows_camera(b)
    else:
        # Free-standing pinwheel and a stepped escapement.
        b.box([0,.034,0],[.865,.067,.32],ASH,WOOD)
        for x in [-.18,.18]:
            b.box([x,.287,0],[.045,.529,.078],BROWN,WOOD)
            b.rod([x,.5,-.044],[x,.5,.113],.022,GILT,BRASS,m=12,cap=True)
            b.ring([x,.5,.08],.159,.011,GILT,BRASS,24,6,rx(pi/2))
            for j in range(8):
                a=tau*j/8+x*3
                b.box([x+.097*sin(a),.5+.097*cos(a),.072],[.026,.174,.035],HINOKI,WOOD,a=rz(-a))
                b.box([x+.163*sin(a),.5+.163*cos(a),.073],[.072,.037,.061],MOGI,WOOD,a=rz(-a+.282))

def _print(b,w,h,j,frame=True):
    """Paper cutaways. Each layer is authored vector geometry, no copied panels."""
    if frame:
        b.box(O,[w+.072,h+.069,.048],BROWN,WOOD,bevel=.006)
        b.box([0,0,.031],[w,h,.017],'eeddb4',WASHI)
    with b.at([0,0,.041]):
        if j%2==0:
            for i in range(3):
                color=['b8ad94','97a59a','507371'][i]
                x=np.linspace(-.454,.454,21)
                y=.057*np.sin(x*10+2.564*j+i)+.055*np.cos(x*22+i*2)-.108*i
                p=[[a*w,b0*h,.001+i*.002] for a,b0 in zip(x,y)]
                b.grid([[[a*w,-.346*h,.001+i*.002]for a in x],p],color,WASHI)
            b.rod([-.27*w,.217*h,.001],[-.27*w,.217*h,.005],.098*min(w,h),'a64830',PLAIN,m=24,cap=True)
            for i in range(3):
                b.box([.317*w,.205*h+i*.043*h,.012],[.196*w,.007*h,.003],MOGI,PLAIN)
        else:
            for i in [-1,1]:
                with b.at([i*.174*w,.021*h,.007]):
                    r=min(.129*w,.263*h)
                    for s in [1,.715,.239]:
                        b.ring(O,s*r,.0044,MOGI,PLAIN,22,4,rx(pi/2))
                    for t in np.arange(0,tau-.01,tau/8):
                        b.rod(O,[r*sin(t),r*cos(t),0],.003,MOGI,PLAIN,m=4)
                    for l in range(3):
                        b.box([0,(-.393+l*.031)*h,0],[.215*w,.005*h,.004],BROWN,PLAIN)


def _case(b,p,w,rise=1.13,depth=.702):
    with b.at(p):
        for s in TWO:
            for t in TWO:
                b.box([s*w*.497,rise*.49,t*depth*.49],[.019,rise,.019],COPPER,BRASS)
            b.box([s*w/2,rise/2,0],[.005,rise,depth],"d0dfdf",GLASS)
            b.box([0,rise/2,s*depth/2],[w,rise,.005],"d1dada",GLASS)
            b.box([0,rise,s*depth/2],[w,.021,.019],GILT,BRASS)
            b.box([s*w/2,rise,0],[.02,.018,depth],GILT,BRASS)
        b.box([0,rise,0],[w,.006,depth],"c3e1e2",GLASS)


def _card(b,p,caption,w=.334):
    with b.at(p,rx(-1.117)):
        b.box(O,[w,.124,.012],BROWN,WOOD)
        b.box([0,0,.009],[w-.016,.11,.006],IVORY,WASHI)
        b.label([0,.011,.015],w-.061,.039,caption,ts='sans')
        for y in [-.029,-.039]:
            b.box([0,y,.014],[w*.721,.0017,.002],'795037',PLAIN)


def _showcases(b,ring):
    # Seven thematic alcoves, in a loop with the large working mechanism
    # toward the south and a smaller, more intimate gallery on the inside.
    canopy=_rim([0,0],7.152,5.468,78)
    b.slab(Polygon(canopy),3.496,3.806,'ddc3a8',PLASTER_WALL)
    b.polygon(Polygon(canopy),3.492,'fff1db',WASHI)
    for r,y,c in [(1.008,3.789,'ab815d'),(1.009,3.83,'c6ad8a'),(1.004,3.494,'c69878')]:
        q=_layer(canopy*r,y)
        b.tube(np.vstack([q,q[0]]),.033,c,BRASS,m=6)
    for i in range(0,len(canopy),2):
        x,z=canopy[i]*.879
        b.rod([x,3.484,z],[x,3.427,z],.096,DARK,METAL,s=.081,m=14)
        b.rod([x,3.43,z],[x,3.419,z],.074,'fff2cc',MILK,m=14,cap=True)
        if i%6==0:b.light([x,3.303,z],3.895,'ffe1ba',.524)
    titles=['北前船','天球儀','和時計','太鼓の仕掛け','静電気','写真機','からくりの伝統']
    # Empty sector on +Z. Interior corridor into the central room from +X.
    arc=np.array([[5.328*sin(t),3.625*cos(t)] for t in np.linspace(.534,tau-.534,12)])
    for i,(p,q) in enumerate(zip(arc,arc[1:])):
        span=math.dist(p,q)
        if i in [1,2]:continue
        with _stand(b,p,q):
            b.box([0,1.747,0],[span+.047,3.495,.179],
                  'ecd1a4' if i%3 else 'efddc5',PLASTER_WALL)
            for s in TWO:
                b.box([s*span/2,1.77,.019],[.153,3.519,.26],'ae7544',WOOD)
            for y in [.137,2.782,3.379]:
                b.box([0,y,.109],[span,.091,.065],HINOKI,WOOD)
            j=(i-3)%7
            b.box([0,.36,.526],[span*.927,.705,.967],BROWN,WOOD)
            b.box([0,.638,.531],[span*.919,.209,.985],'cea179',WOOD)
            b.box([0,.782,.561],[span*.954,.091,.961],HINOKI,WOOD,bevel=.012)
            b.box([0,.841,.56],[span*.839,.038,.817],'edbd86',WASHI)
            for s in TWO:
                b.box([s*span*.457,.468,1.038],[.155,.896,.123],'453733',WOOD)
            if i in (0,10):
                with b.at([0,.86,.521]):_instrument(b,5 if i==0 else 1)
                _card(b,[0,.928,.941],'光学の道具' if i==0 else '星空と暦')
            else:
                with b.at([0,.86,.481]):_instrument(b,j)
                _card(b,[0,.928,.946],titles[j])
            if i not in [0,3,7,10]:_case(b,[0,.874,.561],span*.753,1.293)
            with b.at([0,2.289,.111]):_print(b,min(span*.741,1.316),.712,i)
            b.box([0,2.983,.103],[min(1.438,span*.872),.24,.024],DUSK,WOOD)
            b.label([0,2.977,.122],min(1.142,span*.762),.127,titles[j] if i else '光学の道具',IVORY)
            b.barrier(0,.497,span+.082,1.484)
            # Facing inwards, behind the solid exhibition wall.
            with b.at([0,1.706,-.121],pi):_print(b,min(1.328,span*.692),.922,i+1)
    _escapement(b)
    for s in TWO:
        b.box([s*2.069,1.756,3.488],[.264,3.472,.362],'c89159',WOOD,bevel=.015)
        b.barrier(s*2.069,3.488,.556,.645)
        b.box([s*1.993,1.949,3.703],[.387,1.928,.043],'41454d',WOOD)
        b.label([s*1.993,1.953,3.738],.216,1.533,
                'からくりの世界' if s<0 else '大野弁吉',IVORY,vertical=True)
    with b.at([0,0,-1.613]):
        b.box([0,.424,0],[2.659,.848,.695],ASH,WOOD)
        b.box([0,.871,0],[2.711,.049,.772],HINOKI,WOOD,bevel=.008)
        b.barrier(0,0,2.965,1.032)
        for j in range(3):
            with b.at([(j-1)*.855,.906,0]):_puzzle(b,O,(1+j*3)%9)
        _case(b,[0,.901,0],2.544,.631,.643)
    # Actual worktables from the episode sit along the window wall, not
    # against the raised centre. Preserve sight lines to the criss-cross screen.
    pool=['立体さいころ','三つの穴','迷路','輪の移しかえ','玉の道','こま','さいころ','組み木','秘密箱']
    for i in [2,4,6,8,10,12,14,16,18,20,24,26,28,30,32,34,36,38,40,42]:
        p=ring[i]*.811
        tangent=norm(ring[(i+1)%len(ring)]-ring[i-1])
        yaw=atan2(-tangent[1],tangent[0])+pi
        with b.at([p[0],.015,p[1]],yaw):
            case=i in [24,26,40,42,6,18]
            w=2.171 if case else 2.316
            t=.788
            table(b,O,w,.876,t,HINOKI)
            if case:
                for j in TWO:
                    with b.at([j*.437,t,0]):_instrument(b,((i//2)+j)%7,compact=True)
                _case(b,[0,t,0],w*.909,1.211,.779)
            else:
                for j in TWO:
                    # Hero location of the folding die and blind box.
                    mode=(0 if j<0 else 1) if i==32 else (i+j+1)%9
                    with b.at([.449*j,t,.012],.084*j):_puzzle(b,O,mode)
                    _card(b,[j*.487,t+.062,.343],pool[mode])
                _lantern(b,[.951,t,-.25],.334)
                b.box([-.968,t+.139,-.275],[.26,.272,.044],'cc9355',WOOD)
                b.label([-.968,t+.174,-.241],.207,.074,'体験',IVORY)
                if i%4:
                    for sx in TWO:
                        stool(b,[sx*.556,.015,.774],.429,.376,.398,ASH,'9e5643',back=False)
    b.light([1.533,2.182,.394],4.93,'ffdbac',.73)
    b.light([-.636,2.435,-1.5],4.71,'ffd7a4',.711)

def _shop_cabinet(b):
    """Inset cabinet for electrostatic experiments. The striped posts and
    shallow display drawers recall a merchant's shop within the rotunda."""
    with b.at([-3.827,.013,.16],pi/2):
        b.box([0,1.663,-.353],[2.919,3.308,.247],ASH,WOOD)
        b.box([0,1.721,-.206],[2.793,2.761,.119],'a57144',WOOD)
        for s in TWO:
            b.box([s*1.477,1.692,0],[.173,3.399,.96],MOGI,WOOD)
            b.box([s*1.387,1.572,.399],[.156,3.113,.189],HINOKI,WOOD)
            for x in [-.043,0,.043]:
                b.box([s*1.385+x,1.602,.508],[.022,3.078,.028],MOGI,WOOD)
        for y,c in [(.19,ASH),(2.986,MOGI),(3.19,HINOKI)]:
            b.box([0,y,.041],[3.147,.166,1.119],c,WOOD,bevel=.012)
        b.box([0,2.918,.192],[2.479,.048,.315],LAMP,MILK)
        b.box([0,2.766,.378],[1.913,.354,.073],DUSK,WOOD)
        b.label([0,2.774,.424],1.707,.166,'エレキテルの店先',IVORY)
        for s in TWO:
            x=s*1.011
            cubbies(b,[x,.453,.348],2,5,.258,.398,.457,HINOKI,MOGI,t=.021)
            for j in range(10):
                with b.at([x+(.129 if j%2 else -.129),.481+(j//2)*.398,.091]):
                    c=choose(['8c6c56','f8e8c9','657986','677068','d0bf8f'])
                    rr=U(.056,.091)
                    scale=U(.721,1.07)
                    b.lathe(O,[(0,rr*.688),(.014*scale,rr*.851),(.093*scale,rr),
                                (.138*scale,rr*.874),(.178*scale,rr*.418),
                                (.214*scale,rr*.344),(.221*scale,rr*.472)],c,GLAZE,19)
                    b.rod([0,.221*scale,0],[0,.249*scale,0],rr*.376,MOGI,WOOD,m=12,cap=True)
                    b.box([0,.089,rr-.003],[.064,.078,.012],'ede0b1',WASHI)
        with b.at([.0,1.522,-.119]):_print(b,1.097,1.141,1)
        b.box([0,.504,.081],[2.667,.688,.595],BROWN,WOOD)
        for j in range(6):
            x=(j%3-1)*.861
            y=.344+.286*(j//3)
            b.box([x,y,.451],[.838,.267,.124],ASH,WOOD,bevel=.011)
            b.rod([x,y,.521],[x,y,.561],.027,GILT,BRASS,m=8,cap=True)
            b.ring([x,y-.049,.568],.052,.009,'6a4d29',BRASS,16,6,rx(pi/2))
        b.box([0,.859,.531],[2.834,.091,1.148],HINOKI,WOOD,bevel=.014)
        with b.at([0,.9045,.571],-.128):_benkichi(b)
        _card(b,[.949,.979,.893],'起電器')
        _lantern(b,[-1.123,.911,.671],.399)
        b.barrier(0,-.002,3.321,2.536)
        b.light([0,2.486,.968],3.69,'ffcf8a',.683)
    # Warm fan of timber panels and a small engraved side board by the gallery.
    with b.at([1.961,.036,.312],-pi/2):
        for s in TWO:
            b.box([s*1.731,1.63,0],[.219,3.241,.211],HINOKI,WOOD)
            b.barrier(s*1.731,0,.437,.438)
        b.box([0,2.946,0],[3.815,.323,.222],MOGI,WOOD)
        b.label([0,2.946,.124],1.71,.192,'大野弁吉の技術',IVORY)
        for j in range(11):
            x=(j-5)*.321
            b.box([x,2.661,.011],[.073,.298,.073],ASH,WOOD)

def _corridor(b,pts,west=False):
    """Continuous eaves, floor and wall runs around the two courtyard paths."""
    way=A(pts,float)
    unit=norm(np.diff(way,axis=0))
    n=np.column_stack((-unit[:,1],unit[:,0]))
    avg=norm(n[1:]+n[:-1])
    join=np.vstack([n[:1],avg/np.sum(avg*n[:-1],axis=1)[:,None],n[-1:]])
    # Remove a sliver of overlap with the exhibition carpet beneath the doors.
    W=1.536 if not west else 1.622
    outline=lambda v:Polygon(np.vstack([way+join*v,(way-join*v)[::-1]])).buffer(0)
    b.slab(outline(W+.123),-.107,.005,'938680' if not west else '838081',SILK)
    _map(b,outline(W-.267))
    eave=outline(W+.342)
    b.slab(eave,3.03,3.247,'777478',ROOF)
    b.polygon(eave,3.025,'d3b081' if not west else 'e9ddc6',WOOD if not west else WASHI)
    # The right-angle junctions have longer mitres than their centre lines.
    for vertex in [1,len(way)-2]:
        b.roof(*way[vertex],2*W+.514,2*W+.514)
    for side in TWO:
        x,z=way[0]
        b.barrier(x+.643*(1 if x>0 else -1),z+side*W,1.767,.538)
        b.barrier(way[-1,0]+side*W,way[-1,1],.453,.53)
    for i,(p,q) in enumerate(zip(way,way[1:])):
        span=math.dist(p,q)
        a=atan2(p[1]-q[1],q[0]-p[0])
        mid=(p+q)/2
        b.roof(*mid,span+1.359,W*2+.343,a)
        with _stand(b,p,q):
            nbeams=max(1,round(span/.365))
            if not west:
                for s in TWO:
                    b.grid([[[-span/2,3.011,0],[span/2,3.011,0]],
                            [[-span/2,2.739,s*W],[span/2,2.739,s*W]]],'96603b',WOOD,
                           uv=[[[0,0],[span,0]],[[0,W],[span,W]]])
                b.box([0,2.921,0],[span,.158,.116],BROWN,WOOD)
                for x in np.linspace(-span/2,span/2,nbeams,endpoint=False):
                    for s in TWO:
                        b.beam([x,2.996,0],[x,2.712,s*W],.052,.079,'bd7946',WOOD,up=X)
            if span>1.956:
                lights=max(1,round(span/3.296))
                for x in (np.arange(lights)+.5)*span/lights-span/2:
                    if west:litbar(b,x,2.916,0,.488,.147)
                    else:_lantern(b,[x,2.279,0],.427,True)
        for side in TWO:
            r=way[i]+join[i]*side*W
            t=way[i+1]+join[i+1]*side*W
            width=math.dist(r,t)
            if width<.1:continue
            with _stand(b,r,t):
                if side==1:b.rotation=b.rotation@rot(pi)
                # Local +Z faces inward, regardless of which side of the hall.
                timber=ASH if not west else '938172'
                count=max(1,round(width/1.343))
                pitch=width/count
                for h,y in [(.798,.366),(.367,2.864)]:
                    b.box([0,y,0],[width+.117,h,.239],SHELL if not west else 'e4d2b4',PLASTER_WALL)
                for y in [.091,.802,2.641]:
                    b.box([0,y,0],[width+.091,.095,.309],timber,WOOD)
                for j in range(count+1):
                    x=(j-count/2)*pitch
                    b.box([x,1.532,0],[.124,3.058,.264],timber,WOOD)
                for j in range(count):
                    x=(j+.5-count/2)*pitch
                    if west and side<0:
                        b.box([x,1.714,0],[pitch+.022,1.859,.187],'efe8d9',WASHI)
                        if pitch>.75:
                            with b.at([x,1.629,.131]):_print(b,pitch*.694,.839,4*i+j)
                    else:
                        facing(b,[x,1.706,0],pitch,1.871,'bad7d8',GLASS)
                        for yy in [.903,2.551]:
                            b.box([x,yy,0],[pitch,.044,.125],timber,WOOD)
                        if pitch>.657:
                            b.box([x+pitch*.219,1.747,0],[.044,1.65,.102],timber,WOOD)
                            b.box([x+pitch*.266,1.278,.092],[.081,.126,.04],'584336',BRASS,bevel=.009)
    for end,p in enumerate((way[0],way[-1])):
        with b.at([p[0],0,p[1]],pi/2 if not end else 0):
            for side in TWO:
                b.box([side*(W-.085),1.465,0],[.14,2.936,.13],MOGI,WOOD)
            b.box([0,2.758,0],[W*2,.504,.223],ASH,WOOD)


def _front(b):
    # Ticket hall with three open portals. The eastern face looks out to sea.
    cx,z=17.27,38.34
    w,d=9.296,6.303
    back,front=z-d,z+d
    rr=3.552
    perimeter=rect(cx-w+rr,back+rr,cx+w-rr,front-rr).buffer(rr,quad_segs=12)
    b.slab(perimeter,-.137,.013,'bd8050',WOOD)
    _map(b,perimeter.buffer(-.572))
    b.barrier(10.976,32.184,1.325,1.589)
    b.slab(perimeter.buffer(.349),3.891,4.234,'c3ae88',PLASTER_WALL)
    b.polygon(perimeter.buffer(.35),3.887,'d09b66',WOOD)
    b.slab(perimeter.buffer(.465),4.206,4.356,'796b59',METAL)
    b.roof(cx,z,w*2-.27,d*2-.005)
    cap=_rim([17.32,37.044],8.195,5.072,66)
    _ooculus(b,cap,4.379,1.785,.326)
    for s in TWO:
        for t in TWO:
            c=V(cx+s*(w-rr),0,z+t*(d-rr))
            r=np.array([c+[s*rr*cos(a),0,t*rr*sin(a)] for a in np.linspace(0,pi/2,13)])
            top=c+(r-c)*.87+Y*3.903
            b.grid([r,top],SHELL,PLASTER_WALL)
            b.grid([r-(r-c)*.057,top-(r-c)*.057],'edddbd',PLASTER_WALL)
            b.tube(r+.057*Y,.074,'907f65',STONE,m=8)
            b.tube(top-.289*Y,.033,'725646',METAL,m=7)
        x=cx+s*w
        with b.at([x,0,z],-s*pi/2):
            b.box([0,.474,0],[5.616,.96,.19],SHELL,PLASTER_WALL)
            b.box([0,3.395,.287],[5.56,1.022,.648],SHELL,PLASTER_WALL)
            for i in range(5):
                x=(i-2)*1.093
                b.box([x,1.872,.109],[.238,2.108,.376],SHELL,PLASTER_WALL)
            for i in range(4):
                x=(i-1.5)*1.096
                screen(b,[x,1.906,.104],.918,1.969,ASH,'bfd7df',.433,.887,True)
                b.box([x,.902,-.073],[1.015,.122,.631],ASH,WOOD)
                b.box([x,2.893,-.175],[1.022,.078,.671],MOGI,WOOD,a=rx(-.187))
    for zz,free in [(back,[(10.731,13.871),(17.719,20.881)]),(front,[(17.448,21.119)])]:
        lo,hi=cx-w+rr,cx+w-rr
        for a,c in free+[(hi,hi)]:
            if a>lo:
                span=a-lo
                x=.5*(lo+a)
                # The west-hand opening slightly wraps the rounded corner.
                if zz==back and span>3.2:
                    # Tall opening overlooking the sheltered central garden.
                    b.box([x,.137,zz],[span+.067,.284,.31],SHELL,PLASTER_WALL)
                    b.box([x,3.526,zz],[span+.067,.749,.31],SHELL,PLASTER_WALL)
                    for i in (-1,0,1):
                        u=x+i*span/3.
                        screen(b,[u,1.326,zz],span/3,2.148,ASH,'d6ecdf',1.32,2.273,True)
                        screen(b,[u,2.788,zz],span/3,.741,ASH,'d6ecdf',1.32,.879,True)
                        b.box([u,2.388,zz],[span/3,.102,.173],MOGI,WOOD)
                        b.box([u+span*.107,1.209,zz+.099],[.052,.171,.045],'bf9372',BRASS)
                else:b.box([x,1.943,zz],[span+.064,3.935,.32],SHELL,PLASTER_WALL)
                for y in [.134,3.713]:
                    b.box([x,y,zz],[span+.055,.162,.353],'926640',WOOD)
            if c>a:
                b.box([(a+c)*.5,3.315,zz],[c-a+.083,1.278,.34],SHELL,PLASTER_WALL)
                for x in [a,c]:
                    b.box([x,1.384,zz],[.137,2.814,.376],ASH,WOOD)
                    if zz==front:
                        b.box([x,1.399,zz+.367],[.166,2.838,.489],MOGI,WOOD)
                b.box([(a+c)*.5,2.684,zz],[c-a+.244,.167,.482],MOGI,WOOD)
            lo=c
    b.box([12.262,2.422,32.184],[1.805,.339,.117],DUSK,WOOD)
    b.label([12.262,2.422,32.249],1.549,.169,'展示ギャラリー',IVORY)
    b.box([19.304,2.415,32.198],[1.551,.329,.117],DUSK,WOOD)
    b.label([19.304,2.415,32.264],1.324,.174,'展示室へ',IVORY)
    # Rounded lip of the entry portico and two glazed sliding leaves.
    x=19.285
    b.box([x,3.032,front+.682],[5.382,.244,1.764],SHELL,PLASTER_WALL,bevel=.085)
    b.box([x,3.179,front+.716],[5.53,.068,1.926],IRON,METAL)
    b.label([x,3.593,front+.185],5.047,.319,'石川県金沢港大野からくり記念館','49372f')
    for s in TWO:
        with b.at([x+s*1.686,0,front+.142]):
            screen(b,[0,1.281,0],.744,2.49,MOGI,'a1b3bc',.787,.638,True)
            b.barrier(0,0,.874,.383)
            b.rod([-.287*s,.772,.09],[-.287*s,1.49,.09],.022,GILT,BRASS,m=10)
        # Cast brackets follow the curved transition to a horizontal soffit.
        pts=V(x+s*2.684,0,front+.654)+np.array([[-s*1.197*(1-cos(a)),1.37+1.584*sin(a),0]
                                                for a in np.linspace(0,pi/2,16)])
        pts=np.vstack([[x+s*2.684,0,front+.654],pts])
        b.grid([pts-Z*.688,pts+Z*.718],SHELL,PLASTER_WALL)
        for depth in [-.68,.711]:
            q=pts+Z*depth
            b.grid([q,q+X*s*.249],SHELL,PLASTER_WALL)
        b.grid([pts-Z*.688+X*s*.249,pts+Z*.718+X*s*.249],SHELL,PLASTER_WALL)
    b.roof(x,front+.684,5.582,1.951)
    b.box([x,.021,front+.27],[2.494,.015,1.8],'805242',SILK)
    # Reception island and the red demonstration table.
    with b.at([22.682,0,37.167],-pi/2):
        rectall(b,0,0,4.172,.881,.016,.957,'b47c45')
        b.box([0,.992,0],[4.228,.117,1.028],MOGI,WOOD,bevel=.028)
        for x in np.arange(-1.91,2.012,.124):
            b.box([x,.446,.448],[.048,.796,.034],'d8a46c',WOOD)
        b.box([0,.681,.483],[1.105,.296,.071],BROWN,WOOD)
        b.label([0,.677,.526],.683,.187,'受付',IVORY)
        # An angled small till, brochures and origami objects.
        b.box([-.577,1.147,-.098],[.392,.209,.301],'b4aea3',TILE,bevel=.024)
        b.box([-.579,1.293,-.087],[.391,.312,.061],IRON,METAL,a=rx(-.246),bevel=.012)
        _puzzle(b,[1.285,1.054,0],5)
        _card(b,[-1.456,1.116,.347],'入館案内')
        for i in range(4):
            b.box([.159+.189*i,1.128,0],[.136,.203,.063],
                  ['ded9ac','b49c79','8db8c3','eff2e4'][i],WASHI,a=rx(-.32))
        for x in (-1.577,1.577):
            _lantern(b,[x,2.889,-.172],.469,True)
    with b.at([13.312,0,38.756],-.196):
        table(b,O,2.448,1.478,.653,MOGI)
        b.box([0,.687,0],[2.529,.091,1.566],'bf4e4b',SILK,bevel=.037)
        with b.at([0,.7325,0]):
            _instrument(b,3)
            _case(b,[0,0,0],.778,.956,.578)
            _card(b,[-.923,.064,.314],'からくり実演')
        with b.at([2.017,0,-.579],rot(.77)):
            for s in TWO:
                b.beam([s*.312,.025,.191],[s*.182,1.417,-.114],.034,.038,ASH,WOOD)
            b.beam([0,.018,-.448],[0,1.254,-.069],.036,.041,ASH,WOOD)
            b.box([0,.969,-.046],[.743,1.051,.057],'f1e5ce',WASHI,a=rx(-.199))
            with b.at([0,1.33,-.086],rx(-.199)):
                b.label([0,0,.021],.576,.095,'実演のご案内',CINNABAR)
            with b.at([0,.887,.023],rx(-.199)):
                _print(b,.591,.497,3,True)
            b.barrier(0,-.036,.885,.875)
        for s in TWO:
            for x in [-.837,0,.837]:
                p=V(x,.036,s*1.159)
                b.lathe(p,[(0,.18),(.271,.219),(.329,.192)],
                        '8b5430',WOOD,18)
                b.lathe(p,[(.262,.196),(.283,.309),(.371,.314),(.4,.253),(.404,.0)],
                        'a6393a',SILK,24)
                b.barrier(x,s*1.159,.717,.717)
    for x in [14.399,19.161]:
        for zz in [34.526,39.512,42.816]:
            litbar(b,x,3.838,zz,.201,.332)
            b.light([x,3.647,zz],5.479,'ffdbb2',.623)
    with b.at([15.124,0,44.109],pi):
        cubbies(b,O,5,4,.348,.337,.343,'c4894e')
        b.barrier(0,-.143,1.939,.612)
        for j in range(15):
            p=[(j%5-2)*.348,.034+(j//5)*.337,-.169]
            if j%3==0:_die(b,V(*p)+Y*.062,.123)
            else:
                b.lathe(p,[(0,.064),(.066,.095),(.128,.078),(.179,.041),(.22,.042)],
                        choose(['718889','c2a981','e6d7bb']),GLAZE,17)

def _annex(b):
    # The separate curved children's wing sits left of the approach.
    pts=[(10.527,49.058),(13.51,49.12),(14.531,51.527),(16.753,52.926),
         (18.807,54.412),(19.588,55.85),(19.588,58.546),(19.892,60.22),
         (19.329,62.624),(17.234,64.623),(15.781,66.517),(15.708,69.573),
         (14.625,71.703),(14.634,74.24),(16.404,75.836),(16.193,78.405),
         (14.896,79.219),(10.063,79.101)]
    footprint=Polygon(pts)
    b.slab(footprint,-.112,.014,'bb7c4e',WOOD)
    _map(b,footprint.buffer(-.518))
    for i,(p,q) in enumerate(zip(pts,pts[1:]+[pts[0]])):
        w=math.dist(p,q)
        if i==5:
            b.box([19.59,3.286,57.198],[.346,1.47,w],SHELL,PLASTER_WALL)
            for z in [55.883,58.492]:
                b.box([19.599,1.319,z],[.373,2.631,.144],ASH,WOOD)
            b.box([19.588,2.603,57.198],[.429,.185,2.797],MOGI,WOOD)
            b.label([19.779,3.015,57.198],2.189,.263,'子どもからくり体験棟',BROWN,pi/2)
            continue
        with _stand(b,p,q):
            window=i in (3,7,8,10,13,15)
            if window:
                b.box([0,.55,0],[w+.142,1.161,.298],SHELL,PLASTER_WALL)
                b.box([0,3.428,0],[w+.137,1.174,.298],SHELL,PLASTER_WALL)
                screen(b,[0,1.98,0],1.055,1.853,'76523a','cedeef',.524,.612,True)
                for s in TWO:
                    b.box([s*(w+1.089)*.25,1.982,0],[(w-1.013)*.5+.132,1.813,.304],SHELL,PLASTER_WALL)
                for y in [1.073,2.92]:
                    b.box([0,y,-.09 if i%2 else .09],[1.247,.117,.593],ASH,WOOD)
            else:
                b.box([0,1.993,0],[w+.192,4.051,.314],SHELL,PLASTER_WALL)
            b.box([0,.083,0],[w+.143,.196,.376],'84715f',STONE)
    roof=footprint.buffer(.448)
    b.slab(roof,3.985,4.297,'85807a',ROOF)
    b.polygon(roof,3.98,'eadbb9',WASHI)
    b.roof(13.003,64.167,6.241,30.817)
    b.roof(17.258,59.131,5.686,11.418)
    for x,z,r in [(15.666,59.342,1.912),(13.403,67.294,1.528)]:
        b.rod([x,3.9,z],[x,3.971,z],r*.819,'fff3d7',MILK,m=48,cap=True)
        b.ring([x,3.877,z],r*.817,.059,ASH,WOOD,52)
        b.rod([x,4.222,z],[x,5.358,z],r*.582,'9fb5bb',WINDOW,s=r*.894,m=28)
        for a in np.arange(0,tau-.05,tau/13):
            v=V(sin(a),0,cos(a))
            b.beam(V(x,4.289,z)+v*(.571*r),V(x,5.339,z)+v*(.894*r),.079,.103,'8e5835',WOOD)
        b.rod([x,5.321,z],[x,5.627,z],r,'5c564d',ROOF,s=r*.063,m=32,cap=True)
        b.light([x,3.458,z],6.18,'ffe4bd',.806)
    for k,(x,z,w,d) in enumerate([(15.392,59.974,1.794,2.707),(13.761,64.168,1.38,1.841),
                                 (13.253,68.624,1.139,1.896)]):
        with b.at([x,0,z]):
            b.lathe(O,[(.011,.899),(.093,.905),(.127,1),(.693,1),(.706,.0)],
                    'cf9963',WOOD,43,scale=(w*.5,d*.5))
            b.lathe(O,[(.671,1.063),(.723,1.064),(.747,.991),(.747,.001)],
                    'e1ae76',WOOD,46,scale=(w*.5,d*.5))
            b.barrier(0,0,w+.27,d+.214)
            for j,zz in enumerate([-.296*d,0,.296*d]):
                with b.at([0,.748,zz],.3*cos(j)): _puzzle(b,O,3*k+j)
    with b.at([11.313,.061,59.384],pi/2):
        cubbies(b,O,8,4,.575,.4,.392,ASH)
        for i in range(8):
            for j in range(4):
                p=V((i-3.5)*.575,.037+j*.4,-.177)
                if (i+j)%2==0:_puzzle(b,p,(i+j)%6)
                else:
                    for k in range(4):
                        b.box(p+[0,.035+.07*k,0],[.346,.066,.238],
                              ['ce8c56','b0533d','b1ba87','48909a'][k],WOOD,bevel=.006)
        b.barrier(0,-.245,4.828,.689)
    for z in [52.,55.,72.,75.]:
        with b.at([10.713-.0154*(z-49),1.807,z],pi/2):_print(b,1.431,.894,round(z))
        litbar(b,12.438,3.84,z,.228,.918)
        b.light([12.249,3.539,z],4.84,'ffd4ad',.627)
    # Freestanding canopy posts and glazed overhead ribs link the entrances.
    for z in [46.93,51.135,53.238,55.34]:
        for x in [19.247,21.624]:
            b.rod([x,0,z],[x,2.488,z],.082,'695749',METAL,m=10)
            b.barrier(x,z,.418,.418)
            b.beam([x,2.484,z],[20.439,2.991,z],.066,.099,'503e31',METAL)
    for s in TWO:
        b.box([20.441+s*.603,2.754,51.202],[1.313,.061,8.691],
              'c4e1e9',GLASS,a=rz(-s*.4))
        b.beam([20.436+s*1.173,2.495,46.798],[20.436+s*1.173,2.495,55.622],
               .116,.119,'6c5b49',METAL)
    b.roof(20.438,51.214,2.547,8.561)
    return footprint

def _port_water(b,key,sea,ground,reach,land='c2bb9f'):
    # Take only the major navigable channel(s). Very thin WA drain lines
    # and tiny basins are rendered separately instead of being cut into roads.
    data=geography('area_'+key)
    area=rect(-reach,-reach,reach,reach)
    geo=unary_union([Polygon(q).buffer(0)for q in data['water']])
    clipped=geo.intersection(area).buffer(0)
    wet=unary_union([p for p in components(clipped) if p.area>2401])
    wet=wet.buffer(.237).buffer(-.237).simplify(.063).intersection(area)
    # The shoreline spans hundreds of metres. Put it in the existing terrain
    # pass so it cannot force 11–20 mm quantisation on nearby brasswork.
    with b.at(group='terrain'):
        b.slab(area.difference(wet),sea-.71,ground,land,GRAVEL)
    b.polygon(wet.buffer(.263),sea,'548493',WATER)
    b.metadata.update(water=sea,waterTint=[.119,.346,.382],followShadow=True)
    return wet


def _port_rail(b,p,q,sea=False,high=.771):
    # White highway W-beam guard: rolled crown and the two horizontal folds.
    p,q=A(p),A(q)
    span=math.dist(p,q)
    if span<.05:return
    midpoint=(p+q)*.5
    with b.at(midpoint,rot(atan2(p[2]-q[2],q[0]-p[0]))@
              rz(atan2(q[1]-p[1],math.hypot(q[0]-p[0],q[2]-p[2])))):
        n=max(1,round(span/3.856))
        for i,x in enumerate(np.linspace(-span/2,span/2,n+1)):
            b.rod([x,-.112,0],[x,high,0],.068,'929694',METAL,m=9,cap=True)
            b.rod([x,high-.009,0],[x,high+.019,0],.073,'d5dbd3',METAL,m=9,cap=True)
            for y in [-.217,-.062]:
                b.rod([x,high+y,.067],[x,high+y,.143],.019,'717272',METAL,m=6,cap=True)
            if i%3==0:
                b.rod([x,high-.118,.119],[x,high-.118,.174],.061,
                      'eb9d45' if sea else 'fff8db',BRASS,m=14,cap=True)
        section=np.array([[-.302,.091],[-.258,.134],[-.223,.135],[-.163,.081],
                          [-.137,.081],[-.083,.135],[-.054,.135],[0.,.091]])
        ys=high+section[:,0]
        b.grid([np.column_stack([np.full(len(ys),xx),ys,section[:,1]]) for xx in [-span/2,span/2]],
               'e8e7df',METAL)
        for y in [high-.296,high-.014]:
            b.box([0,y,.082],[span,.017,.041],'b8b8ac',METAL)


class _PortHorizon:
    """Keep the standard GSI building projection; the northern horizon is sea."""
    def __init__(self,b):self.b=b
    def __getattr__(self,key):return getattr(self.b,key)
    def grid(self,p,c,k=0,**kw):
        if kw.get('group')=='far' and k==PLAIN and len(p)>2:
            p=A(p).copy()
            direction=p[:,:,2]/np.maximum(1,np.linalg.norm(p[:,:,[0,2]],axis=-1))
            p[:,:,1]=np.where(p[:,:,1]<0,p[:,:,1]-4.28,
                              p[:,:,1]*np.clip(.18+.746*direction,0,.684)-2.68)
            c=col(c,'7b95af',.635)
        self.b.grid(p,c,k,**kw)


def _dockyard(b,p,a=0):
    """Tank silhouettes and pipe bridges across the port, on the distant bank."""
    with b.at(p,a,group='far'):
        b.box([0,-1.032,26],[44,2.086,229],'7f8c8c',STONE)
        for i in range(9):
            with b.at([0,0,(i-3)*23.77]):
                r=U(7.427,10.809)
                h=U(9.093,16.187)
                c=choose(['d5dbd9','d5daca','ebe6de','d5e4e4','b4c7c2'])
                b.lathe(O,[(0,r*1.039),(.438,r*1.038),(.493,r),
                           (h-.421,r),(h,r*1.016),(h+.226,r*1.019),(h+1.384,r*.043)],c,SLATE,29)
                for y in [h*.332,h*.716,h+.187]:
                    b.ring([0,y,0],r*1.008,.057,'9ea49f',METAL,30,4)
                for dx in TWO:
                    b.rod([-r-.189,.119,dx*.43],[-r-.189,h+.659,dx*.43],.043,'b3a495',METAL,m=6)
                for y in np.arange(.5,h,.48):
                    b.rod([-r-.175,y,-.443],[-r-.175,y,.443],.026,'a9978b',METAL,m=4)
                if i in [1,4,8]:
                    rr=[V(-r-.515,3.818,0),V(-r-3.197,3.818,0),V(-r-3.447,3.648,0),V(-r-3.447,.031,0)]
                    b.tube(rr,.238,'c1b6a6',METAL,m=8)
        for y in [1.336,2.019,2.555]:
            b.rod([-15,y,-83],[-15,y,128],.19,'a88570',METAL,m=8)
        for z in np.arange(-83,128,6.72):
            b.box([-15,1.286,z],[.324,2.681,.26],'887a71',METAL)
        b.box([0,5.325,-123],[32,10.645,61],'999e9e',METAL)
        b.box([0,10.638,-123],[33,.683,62],'787f87',METAL)


def _petals(b,x,z,i):
    c=choose(['ad2825','d05e45','dc443d','ed9385','f7ddcc'])
    if i%11==1:c='fff5e2'
    b.lathe([x,.002,z],[(0,.134),(.206,.212),(.21,.233),(.249,.233),(.253,.188)],
            'a76949',TILE,14)
    b.rod([x,.219,z],[x,.235,z],.201,'5c4536',MOSS,m=15,cap=True)
    hedge(b,[x,.322,z],[.226,.141,.238],'547638',.415)
    for j in range(6):
        a=j*2.4
        u=x+.153*cos(a)*(.2+.149*j)
        v=z+.153*sin(a)*(.2+.149*j)
        h=U(.412,.529)
        for j2 in range(5):
            pt=V(u+.029*cos(j2*tau/5),h,v+.029*sin(j2*tau/5))
            b.ellipsoid(pt,[.029,.026,.029],C(c)*U(.87,1.154),SILK,5,3)
        b.ellipsoid([u,h+.011,v],[.017,.02,.017],'f5ca63',FOOD,6,3)


def _forecourt(b,annex):
    sea=-3.942
    wet=_port_water(b,'karakuri',sea,-.184,369,'bbb18e')
    backdrop(_PortHorizon(b),'area_karakuri',rect(-30,-17,31,81),253,False)
    _dockyard(b,[224,-2.36,8],.178)
    # Grass courts between the wings, sand-coloured stone under the walls.
    court=Polygon([(-16,4),(14.244,4),(18.034,23.978),(16.923,31.985),
                   (12.763,31.979),(7.487,25.933),(-3.48,18.437),(-13.519,12.29)])
    b.slab(court,-.184,-.021,'8d9b4a',MOSS)
    for x,z,h,w in [(-9.7,9.351,3.176,1.693),(3.678,16.481,4.1,2.283),(12.412,12.551,4.82,2.063),
                    (13.571,23.492,3.674,1.671),(5.261,21.016,2.284,1.06)]:
        pine(b,[x,-.032,z],h,w,.809,bend=-.188,axis=U(-pi,pi),lift=.31)
        for i in range(3):
            hedge(b,[x+U(-1.2,1.2),.202,z+U(-1.6,1.6)],
                  [U(.478,.942),U(.376,.744),U(.571,1.133)],'627f3b',.776)
    for i in range(27):
        x,z=U(-6,15),U(11,26)
        if court.buffer(-.495).contains(Point(x,z)):
            grass(b,[x,-.013,z],(.387,.31),22,choose(['8fa248','699234','96a74a']),.182)
    # Swept brick path from the parking apron into the ticket office.
    lawn=Polygon([(7.51,44.585),(13.885,42.625),(24.133,42.944),(28.018,41.09),
                  (34.964,62.627),(36.432,74.63),(7.99,83.315)])
    plaza=Polygon([(14.14,77.104),(20.12,63.971),(27.936,62.629),(32.712,64.319),
                   (38.642,73.401),(46.937,99.318),(14.788,103.471)])
    line=smooth([(19.262,44.544),(20.361,47.835),(23.782,52.617),(26.122,56.287),
                 (26.863,60.151),(26.192,68.641)],n=7)
    walk=path(line,2.812).union(path([[19.507,57.163],[26.484,57.163]],2.274))
    walk=walk.intersection(rect(15,44.356,30,65.803))
    paved=walk.union(plaza)
    b.slab(lawn.difference(paved),-.174,-.026,'93a152',MOSS)
    b.slab(plaza,-.148,-.017,'928e87',SLATE)
    # Global UV courses avoid seams at the fork and the curved end.
    border=walk.buffer(.108).difference(walk)
    b.slab(border,-.074,.011,'d5bd9b',GRANITE)
    for x0 in np.arange(15.,30.,1.244):
        for z0 in np.arange(44.,66.,1.002):
            cell=walk.intersection(rect(x0,z0,x0+1.244,z0+1.002))
            if cell.area<1.e-7:continue
            for poly in components(cell):
                if poly.area<1.e-7:continue
                xz,f=tria(poly)
                uv=(xz-[22.464,55.022])/[.311,.167]
                b.add(_layer(xz,.009),f,'ad7665',FLAGSTONE,Y,uv,extra=1.)
    b.slab(rect(17.828,44.31,20.619,45.141),-.097,.006,'8b7967',STONE)
    _map(b,walk.buffer(-.086).union(plaza.buffer(-.281).difference(annex.buffer(.473))).union(rect(17.81,43.791,20.881,45.346)))
    _map(b,rect(18.728,56.22,22.181,58.087))
    # Visitor can also walk the eastern flank up to a clear view of the
    # timber gallery from the sea wall. No artificial background canvas.
    seaside=smooth([(50,91),(44.78,76.86),(36.448,42.21),(23.74,-10.92),
                    (19.77,-17.11),(11.61,-22.21),(5.99,-23.33),(-39.61,-23.3),
                    (-62.18,-22.81)],7)
    road=path(seaside,11.374)
    b.slab(road,-.282,-.051,'838584',SLATE)
    access_pts=smooth([(43.622,92.978),(33.516,54.456),(26.222,23.77),(18.315,-9.436),
                       (13.319,-14.629),(4.713,-17.377),(-17.674,-17.38),
                       (-33.38,-17.36),( -46.831,-17.36)],6)
    pav=path(access_pts,1.926)
    b.slab(pav,-.142,-.017,'aba593',SLATE)
    for s in TWO:
        lane=LineString(seaside).offset_curve(s*4.944)
        b.polygon(lane.buffer(.083),-.042,'ebe6d8',TILE)
    for j in range(0,len(seaside)-5,4):
        a=LineString(seaside[j:j+3])
        b.polygon(a.buffer(.072,cap_style='flat'),-.040,'dfd9c4',TILE)
    b.slab(path([[33.681,70.164],[43.63,91.107]],7.446),-.132,-.028,'918d86',SLATE)
    sea_access=road.union(pav).union(path([[33.681,70.164],[43.63,91.107]],7.446))
    sea_walls=Polygon([(-30,-30),(31,-32),(41,-8),(67,94),(42,95),
                       (28.511,34.438),(23.719,13.75),(14.623,-11),(-30,-15.901)])
    _map(b,sea_access.intersection(sea_walls).buffer(-.207))
    sea_edge=np.array([[26.6,-64.3],[35.6,-19.8],[63.3,95],[71.14,126.35]])
    for p,q in zip(sea_edge,sea_edge[1:]):
        _wall(b,p,q,4.203,'8e8d85',GRANITE,1.075,sea-.135)
        _port_rail(b,[p[0]-.55,0,p[1]],[q[0]-.55,0,q[1]],True)
    for x,z in [(35.232,27.413),(50.515,87.271),(21.449,-22.292),(-14.41,-28.827)]:
        streetlight(b,[x,-.092,z],-1.53,6.981)
        b.barrier(x,z,.559,.559)
    # Folded metal sign on a broad cast stone plinth by the front door.
    with b.at([28.764,-.021,56.646],-.143):
        b.lathe(O,[(0,.868),(.141,1.032),(.866,1.051),(.908,1.136),(.928,0)],
                'a9a397',GRANITE,44,scale=(1.46,.824))
        with b.at([0,1.076,0],rx(-1.131)):
            b.box(O,[2.416,.894,.086],'5e5e5b',METAL,bevel=.025)
            b.label([0,.091,.053],2.027,.211,'金沢港大野からくり記念館',IVORY)
            b.label([0,-.183,.055],1.927,.086,'OHNO KARAKURI MUSEUM',IVORY,ts='sans')
        b.barrier(0,0,3.576,2.297)
    flowers=LineString(line)
    for s in TWO:
        way=flowers.offset_curve(1.671*s)
        for i,t in enumerate(np.arange(.909,way.length-2.711,.789)):
            x,z=way.interpolate(t).coords[0]
            if x<21.091 and z>48.096 or 55.568<z<58.641 or z>63.718:continue
            if z>61.4:b.barrier(x,z,.637,.642)
            _petals(b,x,z,i)
    for x,z in [(25.396,47.859),(29.834,58.339),(21.294,61.449),(23.921,49.183)]:
        with b.at([x,-.024,z]):
            b.lathe(O,[(0,.293),(.128,.257),(.473,.129),(1.105,.136),(1.307,.36)],
                    '797469',METAL,16)
            b.rod([0,1.283,0],[0,1.421,0],.349,'fff2cb',LIT,s=.306,m=16,cap=True)
            b.lathe(O,[(1.416,.384),(1.524,.166),(1.63,.013)],'676664',METAL,16)
            b.light([0,1.504,0],4.774,'ffdcad',.612)
            b.barrier(0,0,.658,.658)
    for i in range(21):
        x=26.667+i*.397+U(-.379,.379)
        z=43.849+i*1.206
        hedge(b,[x,.327,z],[1.214,.667,1.381],choose(['547435','6c8a39','466437']),.718)
    for x,z,h in [(27.243,46.281,4.872),(31.254,57.458,4.144),(33.321,63.126,3.78),
                  (28.332,51.662,3.539),(7.093,44.851,4.256),(-19.641,-13.162,3.443)]:
        pine(b,[x,-.105,z],h,1.937,detail=.711,bend=U(-.19,.186),axis=U(0,tau))
    for i in range(9):
        x,z=U(-28,17),U(-53,-38)
        bush_tree(b,[x,-.173,z],U(4,7.08),quality=.36)
    # Distant mooring and service road.
    for x in np.arange(22,42,2.712):
        b.box([x,-.008,91.84],[.101,.015,5.293],'e7dfcb',TILE)
    for s in TWO:
        for j in range(7):
            z=83.28+2.859*j
            x=17.087+s*.08
            b.box([x,.014,z],[4.421,.023,.108],'e1dcc9',TILE)
    b.metadata['sounds']={'wild':.101}

def karakuri():
    b=location('karakuri','金沢港大野からくり記念館',
               _aim([-8.953,0,-4.863],[2.314,3.852,-1.703]),fov=57,
               shadow=[0,1,27],mist=.00198,ambient=(1.113,.97,.855),far=348)
    east=[[14.0,0],[18.676,0],[20.439,10.233],[21.971,23.428],
          [21.649,24.943],[19.306,26.512],[19.306,32.646]]
    west=[[-14.0,0],[-18.875,0],[-18.832,4.013],[-17.674,6.661],
          [-14.539,10.581],[-8.134,15.082],[-3.619,18.927],[-.268,23.35],
          [1.611,25.693],[4.714,26.374],[8.834,28.328],[12.262,30.782],[12.262,32.747]]
    ring=_gallery(b)
    _showcases(b,ring)
    _shop_cabinet(b)
    _corridor(b,east)
    _corridor(b,west,True)
    _front(b)
    annex=_annex(b)
    _forecourt(b,annex)
    b.metadata['interiors']=[
        [-16.279,-.116,-10.991,16.279,8.948,10.991],
        [7.865,-.116,31.841,26.539,3.899,44.747],
        [9.88,-.116,48.922,20.101,3.998,79.398],
        [14.,-.116,-1.671,22.479,3.041,11.679],
        [17.386,-.116,11.442,23.869,3.041,32.321],
        [-20.675,-.116,-1.779,-8.377,3.041,17.276],
        [-11.284,-.116,11.917,3.533,3.041,26.576],
        [-2.945,-.116,22.527,14.159,3.041,32.915]]
    b.metadata['wood']=[[17.27,38.37,18.477,12.401,0],[14.819,63.131,9.291,31.3,0]]
    approach=[[26.127,66.35],[26.804,60.408],[26.041,56.423],
              [23.528,52.25],[20.512,48.122],[19.288,45.016],[19.287,40.48],
              [19.305,34.552]]
    loop=[[14.,0],[10.277,0],[8.448,-4.537],[5.542,-6.222],
          [-1.584,-6.848],[-6.211,-5.976],[-8.953,-4.863],[-11.389,0],[-14.,0]]
    return_to_door=[[12.262,34.462],[16.812,35.027],[19.305,39.663],[19.287,44.002]]
    full=approach+east[::-1]+loop+west+return_to_door
    b.metadata['routes']=[[0,full,0],[0,full[::-1],0],
                          [0,[[-8.953,-4.863],[-11.25,0],[-9.33,4.734],[-6.496,6.077],
                              [0,6.441],[7.295,5.828],[10.277,0]],0],
                          [0,[[10.277,0],[6.825,.036],[3.184,.103],[.812,.133]],0],
                          [0,[[26.804,60.408],[26.041,57.257],[19.307,57.159],
                              [15.742,57.212]],0]]
    points(b,
        crown=_aim([9.67,0,2.866],[.431,4.23,.461]),
        windows=_aim([7.182,0,-5.241],[-4.863,1.931,-9.461]),
        gear=_aim([0,0,6.652],[0,1.572,4.017]),
        puzzle=_aim([-1.577,0,-7.449],[-1.603,1.046,-8.557]),
        invention=_aim([.812,0,.133],[-3.256,1.583,.154]),
        sail=_aim([7.366,0,-3.372],[5.397,1.424,-3.572]),
        corridor=_aim([20.653,0,12.031],[19.126,1.496,2.366]),
        gallery=_aim([-12.552,0,11.851],[-17.227,1.685,6.39]),
        lobby=_aim([18.69,0,42.45],[15.683,1.361,37.04]),
        workshop=_aim([17.64,0,57.496],[14.137,1.041,61.235]),
        front=_aim([26.018,0,56.961],[18.663,2.372,42.332]),
        roof=_aim([-17.872,0,-21.346],[.38,3.657,.702]),
        approach=_aim([35.417,0,78.432],[17.16,2.794,43.707]),
        harbour=_aim([29.131,0,10.949],[88.,2.1,24.991]))
    return b

# Oono bridge / marina. Sea datum is 1.47 m below the quays, with the
# eastern port service road and western lighthouse on their own terraces.
SEA = -1.474
EAST = 3.586
WEST = 5.249
DECK = 6.854
RISE = 3.641
BRZ = 6.399
RAIL = '437eac'
SLIP = '7e888b'


def _marine_loft(b,stations,c,k=GLAZE):
    """Hard chines and clipped corners. Stations are y, half breadth, stern, bow, clip."""
    sections=[]
    for y,x,z0,z1,r in stations:
        sections.append([[-x+r,y,z0],[x-r,y,z0],[x,y,z0+r],[x,y,z1-r],
                         [x-r,y,z1],[-x+r,y,z1],[-x,y,z1-r],[-x,y,z0+r],[-x+r,y,z0]])
    a=A(sections)
    for i in range(8):
        b.grid(a[:,i:i+2],c,k)
    f=[[0,j,j+1] for j in range(1,7)]
    b.add(a[0,:8],f,c,k,normals=-Y)
    b.add(a[-1,:8],A(f)[:,::-1],c,k,normals=Y)


def _portlight(b,l0,r0,l1,r1):
    """Cast rubber glazing bead on a splayed wheelhouse facet, +Y up."""
    n=norm(np.cross(r0-l0,l1-l0))
    h=math.dist(l0,l1)
    w=min(math.dist(l0,r0),math.dist(l1,r1))
    def surface(u,v):
        return (l0*(1-u)+r0*u)*(1-v)+(l1*(1-u)+r1*u)*v
    def loop(g,d):
        radius=min(.054,w*.17)
        x,z=g/w,g/h
        i,j=radius/w,radius/h
        uv=[(i,1-z),(1-i,1-z),(1-x,1-j),(1-x,j),(1-i,z),
            (i,z),(x,j),(x,1-j),(i,1-z)]
        return A([surface(u,v)+d*n for u,v in uv])
    rim=loop(.028,.023)
    b.grid([loop(0,.001),loop(.009,.031),rim],'253439',PLAIN,smoothx=True)
    b.add(rim[:-1],[[0,j+1,j] for j in range(1,7)],'375364',WINDOW,normals=n)
    return lambda u,v: surface(u,v)+n*.044


def _wheelhouse(b,w,d,length,ca,rim,ob,j,close):
    # The bridge projects further over the bow at the head than at the sill.
    # Preserve the two random aerial lengths so the next mooring stays put.
    _marine_loft(b,[(.145,.509*w,-d*.51,d*.53,.16),(.842,.475*w,-d*.493,d*.467,.127),
                    (.91,.465*w,-d*.487,d*.448,.116)],ob)
    _marine_loft(b,[(.881,.506*w,-d*.52,d*.508,.141),(.975,.526*w,-d*.536,d*.528,.155),
                    (1.008,.525*w,-d*.535,d*.524,.149)],rim)
    x=.457*w
    _marine_loft(b,[(.996,x,-.431*d,.311*d,.087),(1.742,x,-.399*d,.479*d,.087)],ob)
    for s in TWO:
        left,right=sorted((s*.019,s*(x-.097)))
        pane=_portlight(b,V(left,1.052,d*.3236),V(right,1.052,d*.3236),
                        V(left,1.691,d*.4675),V(right,1.691,d*.4675))
        if close:
            # Separate crank, wiper arm and blade sitting above the sloping glass.
            pin=pane(.541,.038)
            b.rod(pin-Z*.049,pin+Z*.027,.027,IRON,METAL,m=8,cap=True)
            b.rod(pin+Z*.024,pane(.367,.496)+Z*.016,.011,'222e34',METAL,m=6)
            b.beam(pane(.265,.168)+Z*.015,pane(.469,.824)+Z*.015,.022,.023,'223037',PLAIN)
        def side(u,v):
            y=1.061+.617*v
            t=(y-.996)/.746
            a=(-.431+.032*t)*d+.106
            z=(.311+.168*t)*d-.106
            return V(s*x,y,a+(z-a)*u)
        for u,v in [(0,.422),(.454,1)]:
            if s>0:u,v=v,u
            _portlight(b,side(u,0),side(v,0),side(u,1),side(v,1))
        b.box([s*x,1.351,-d*.418],[.071,.708,.081],ob,METAL)
        if close:
            b.rod([s*x,1.113,d*.264],[s*(x+.241),1.283,d*.341],.016,IRON,METAL,m=7)
            b.box([s*(x+.241),1.353,d*.341],[.129,.193,.054],ob,GLAZE,a=.318*s)
            b.box([s*(x+.234),1.353,d*.311],[.105,.167,.026],IRON,WINDOW,a=.318*s)
            b.tube([(s*x,1.124,-d*.43),(s*(x+.072),1.124,-d*.43),
                    (s*(x+.072),1.581,-d*.416),(s*x,1.581,-d*.416)],.017,'abbec3',METAL,6)
    if close:
        for s in TWO:
            # Sliding windows in the aft bulkhead, above the companionway.
            l,r=sorted((s*.021,s*(x-.101)),reverse=True)
            _portlight(b,V(l,1.071,-.4278*d),V(r,1.071,-.4278*d),
                       V(l,1.666,-.4023*d),V(r,1.666,-.4023*d))
            b.box([s*w*.298,.492,-d*.514],[.047,.649,.089],rim,METAL)
        b.box([0,.539,-d*.511],[w*.581,.693,.103],C(ob)*.886,GLAZE)
        b.box([.211*w,.677,-d*.547],[.031,.167,.033],IRON,METAL)
        for m in range(3):
            b.box([0,.332+.057*m,-d*.539],[.38*w,.033,.018],rim,METAL)
        # Louvered access panel on the fore face.
        with b.at([0,.597,.493*d],rx(-atan2(.063*d,.697))):
            b.box(O,[w*.631,.316,.049],rim,METAL)
            b.box([0,0,.021],[w*.594,.271,.033],ob,GLAZE)
            if j%2:
                for t in TWO:
                    b.rod([t*.174,.049,.028],[t*.174,.049,.09],.018,IRON,METAL,m=7)
                b.rod([-.184,.049,.09],[.184,.049,.09],.017,IRON,METAL,m=7)
                b.box([0,-.047,.048],[.491*w,.042,.029],rim,METAL)
            else:
                for i in range(4):
                    b.box([0,.049*i-.076,.047],[w*.425,.017,.021],IRON,METAL,a=rx(.357))
    else:
        b.box([0,1.346,-d*.419],[w*.644,.586,.049],'334c5a',WINDOW)
        b.box([0,1.33,-d*.449],[.048,.646,.028],ob,GLAZE)
    _marine_loft(b,[(1.717,.519*w,-d*.523,d*.539,.121),
                    (1.764,.599*w,-d*.582,d*.591,.162)],ob)
    _marine_loft(b,[(1.755,.605*w,-d*.589,d*.595,.163),
                    (1.898,.606*w,-d*.589,d*.595,.163),
                    (1.938,.527*w,-d*.52,d*.552,.145)],ca)
    b.rod([0,1.92,0],[0,2.939,0],.037,PAINT,METAL,s=.027,m=9)
    b.rod([-.409,2.636,0],[.409,2.636,0],.024,PAINT,METAL,m=7)
    for s in TWO:
        b.rod([s*.332,2.511,0],[s*.35,2.992+U(.148,.857),-.103],.009,IRON,METAL,m=5)
        b.rod([s*.304,2.639,0],[s*.304,2.743,0],.057,
              'ae4a29' if s<0 else '277251',GLAZE,m=9,cap=True)
    if j%3:
        b.rod([0,2.899,0],[0,3.018,0],.127,ob,GLAZE,s=.174,m=16,cap=True)
        b.rod([0,3.011,0],[0,3.046,0],.169,IRON,METAL,m=16)
        b.box([0,3.101,0],[.957,.125,.176],ob,GLAZE,a=.296,bevel=.024 if close else 0)
    else:
        b.rod([0,2.919,0],[0,3.013,0],.058,'f5d594',GLAZE,m=9,cap=True)
    if j%3==1 and length<9.5:
        for s in TWO:
            b.rod([s*.481*w,.177,-.37*length],[s*.481*w,1.781,-.37*length],.028,PAINT,METAL,m=6)
        b.box([0,1.791,-.231*length],[1.111*w,.061,.292*length],ca,CLOTH)
    if not close:return
    # Through-bolted mast heel and two spreader knees.
    b.rod([0,1.931,0],[0,2.119,0],.121,ob,GLAZE,s=.055,m=12)
    for s in TWO:
        b.rod([0,2.393,0],[s*.258,2.632,0],.017,PAINT,METAL,m=6)
    # Searchlight with a trunnion, pale reflector glass and rolled rim.
    with b.at([.182*w,1.938,.289*d],-.184 if j%2 else .126):
        b.rod(O,Y*.054,.112,IRON,METAL,m=12,cap=True)
        for s in TWO:
            b.rod([s*.079,.039,0],[s*.137,.173,0],.019,'b5c6c6',METAL,m=6)
        b.rod([-.145,.179,0],[.145,.179,0],.031,IRON,METAL,m=8,cap=True)
        b.rod([0,.179,-.126],[0,.179,.071],.081,ob,GLAZE,s=.135,m=20,cap=True)
        b.rod([0,.179,.067],[0,.179,.093],.14,IRON,METAL,m=20,cap=True)
        b.rod([0,.179,.09],[0,.179,.098],.111,'ffdfa2',GLAZE,m=20,cap=True)
    # Two clips tied through the rail hold a taped rescue ring on the quay side.
    s=1 if j%5 else -1
    with b.at([s*(w*.512+.089),.609,-d*.093],rot(s*pi/2)):
        for t in TWO:
            b.tube([(t*.145,.271,-.162),(t*.145,.226,.047),(t*.145,.124,.078)],.017,IRON,METAL,6)
        # Split the torus at the four tape seams instead of overlapping tubes.
        v=np.linspace(0,tau,9)[None,:]
        for i in range(4):
            for a0,a1,m,c in [(0,.421,3,IVORY),(.421,pi/2,5,'eb672d')]:
                u=np.linspace(i*pi/2+a0,i*pi/2+a1,m+1)[:,None]
                n=np.stack((np.cos(u)*np.cos(v),np.sin(u)*np.cos(v),
                            np.broadcast_to(np.sin(v),(m+1,9))),axis=2)
                centre=.218*np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=2)
                b.grid(centre+.059*n,c,GLAZE,n=n)


def _fish_box(b,p,tint,count,angle):
    """Open polyethylene fish trays with handholds, ribs and a projecting lip."""
    with b.at(p,angle):
        for i in range(count):
            c=C(tint)*(1.057 if i else 1.)
            with b.at([0,.212*i,0],.038*i):
                b.box([0,.021,0],[.414,.044,.519],c,TILE)
                b.box([0,.046,0],[.368,.012,.475],c*.754,PLAIN)
                for s in TWO:
                    b.box([.199*s,.178,0],[.033,.061,.519],c,TILE)
                    b.box([.207*s,.206,0],[.033,.019,.551],c*1.111,TILE)
                    b.box([0,.202,.258*s],[.398,.027,.033],c*1.087,TILE)
                    for t in TWO:
                        b.box([t*.139,.162,.251*s],[.122,.066,.024],c,TILE)
                    for z in np.linspace(-.243,.243,6):
                        b.box([.196*s,.093,z],[.023,.132,.037],c,TILE)
                    for x in [-.113,0,.113]:
                        b.box([x,.087,.248*s],[.04,.111,.02],c,TILE)
                    b.box([0,.13,.248*s],[.389,.027,.024],c,TILE)


def _motor(b,length,ca,ob,j):
    """Tilting outboard on its transom bracket. The raised drive exposes the prop."""
    with b.at([0,.521,-.5*length]):
        b.box([0,-.086,-.032],[.334,.279,.145],IRON,METAL)
        for s in TWO:
            b.beam([s*.137,-.165,.055],[s*.137,.041,-.218],.058,.108,IRON,METAL,X)
            b.rod([s*.153,.024,.019],[s*.153,.024,.139],.039,IRON,METAL,m=7,cap=True)
        b.rod([-.209,-.015,-.119],[.209,-.015,-.119],.065,'9caaa8',METAL,m=10,cap=True)
        with b.at([0,-.017,-.119],rx(.666 if j%2 else .533)):
            b.rod([0,-.57,-.237],[0,.111,-.237],.061,'454e5a',METAL,s=.121,m=12)
            b.box([0,-.107,-.141],[.2,.177,.283],'404e59',METAL)
            b.box([0,-.376,-.286],[.267,.033,.321],'434f5a',METAL)
            b.rod([0,-.517,-.043],[0,-.517,-.386],.026,'435967',METAL,s=.083,m=10,cap=True)
            b.rod([0,-.517,-.36],[0,-.517,-.485],.063,'bdac80',BRASS,s=.033,m=10,cap=True)
            for n in range(3):
                with b.at([0,-.517,-.417],rz(tau*n/3)):
                    b.grid([[[-.021,.029,-.023],[.036,.033,.029]],
                            [[-.012,.101,-.043],[.094,.081,.033]],
                            [[.048,.137,-.021],[.089,.119,.009]]],'ab9d81',BRASS)
        c='394959' if j%3 else '5f747e'
        _marine_loft(b,[(.004,.163,-.421,-.096,.072),(.102,.233,-.527,-.022,.082),
                        (.309,.224,-.562,-.025,.082),(.392,.195,-.493,-.056,.079),
                        (.418,.121,-.425,-.127,.051)],c,METAL)
        _marine_loft(b,[(.126,.239,-.542,-.017,.086),(.167,.237,-.549,-.016,.085)],ob)
        for s in TWO:
            b.box([s*.229,.237,-.271],[.022,.064,.264],ca,METAL)
            for i in range(4):
                b.box([s*.185,.109+i*.025,-.068],[.025,.012,.021],'202c34',PLAIN)
        b.tube([[.145,.063,-.179],[.211,.148,-.038],[.297,.147,.124],
                [.348,-.082,.176],[.431,-.287,.252]],.016,'25353a',PLAIN,6,2)


def _windlass(b,p,c,turns=6):
    """A port-starboard spindle, double end plates, helical line and brake."""
    with b.at(p):
        b.box([0,.025,0],[.519,.064,.308],c,METAL)
        b.rod([-.289,.205,0],[.296,.205,0],.059,IRON,METAL,m=12,cap=True)
        b.rod([-.144,.205,0],[.144,.205,0],.093,'967e54',ROPE,m=18)
        for s in TWO:
            x=s*.215
            b.beam([x,.028,.09],[x,.232,0],.05,.147,c,METAL)
            b.rod([s*.147,.205,0],[s*.18,.205,0],.151,c,METAL,m=22,cap=True)
            b.rod([s*.24,.205,0],[s*.286,.205,0],.082,'bbc5be',METAL,m=12,cap=True)
        t=np.linspace(0,1,14*turns+1)
        a=tau*turns*t
        b.tube(np.stack([.252*t-.126,.205+.108*np.sin(a),.108*np.cos(a)],axis=1),
               .021,'cab183',ROPE,m=6)
        b.rod([.283,.205,0],[.283,.337,.066],.012,IRON,METAL,m=6)
        b.rod([.273,.337,.066],[.368,.337,.066],.024,'453433',PLAIN,m=8,cap=True)


def _coil(b,p,j):
    # One continuous line. The loose end rests against the outer turn.
    t=np.linspace(0,1,61)
    a=t*3.75*tau+.847*j
    r=.083+.108*t
    points=np.stack([.89*r*np.cos(a),.016+.018*np.sin(t*pi),1.139*r*np.sin(a)],axis=1)
    b.tube(points+p,.017,'c59c65',ROPE,m=6,cap=True)


def _fender(b,f,s):
    """Sidewall profile of a used tyre hanging clear of the waterline."""
    with b.at(f+[s*.112,-.193,0],rz(-s*pi/2)):
        b.lathe(O,[(-.046,.121),(-.069,.141),(-.059,.181),(-.046,.208),
                   (.036,.208),(.062,.189),(.071,.141),(.041,.121),
                   (-.046,.121)],'353d44',PLAIN,m=20)
        for t in TWO:
            b.rod([-s*.207,-.112,-.19*t],[-s*.127,.061,-.069*t],.012,'bba078',ROPE,m=6)


def _boat(b,p,a,j,detail=1.,size=1,moored=True,yard=False):
    """Fibreglass launch, flared five-strake hull, open stern and raised bow.
    +Z is the bow. Variants include a davit, canopy, open runabout and cabin.
    """
    with b.at(p,a):
        length=size*U(6.24,8.826)
        width=size*U(1.923,2.368)
        ca=choose(['267084','1e6568','418ca1','6d9fac','58678b','235a7a','37627d'])
        rim=choose(['47778b','6e94a6','9e5b41','6b7771'])
        ob=choose(['f0ebd5','e5e7e2','dddccb','ece9df'])
        h=size*.689
        # Width and gunwale at a given station, measured from the stern.
        ts=np.linspace(0,1,16 if detail>.7 else 11)
        def hull(t,s,f=1):
            wt=width*.511*(.86+.14*sin(t*pi)-.842*t**5.4)
            return V(wt*f*s,h*(.805+.374*t**4+.08*cos(t*pi*2)),length*(t-.5))
        gun=[A([hull(t,s) for t in ts])for s in TWO]
        inner=[]
        close=detail>.7 or yard
        open_launch=j%4==2
        deck_colour=['8eadaf','89b9ad','96b6ad'][j%3]
        for s,rail in zip(TWO,gun):
            keel=rail*[.081,0,.859]-Y*.467
            chine=rail*[.738,0,.923]-Y*.201
            boot=rail*[.879,.183,.95]
            band0=rail*[.943,.417,.975]
            band1=rail*[.968,.564,.989]
            low=rail*[.859,.379,.938]
            b.grid([keel,chine,boot],ca,METAL)
            b.grid([boot,band0],ob,GLAZE)
            b.grid([band0,band1],ca,GLAZE)
            b.grid([band1,rail],ob,GLAZE)
            b.grid([low,rail],deck_colour if open_launch else C(ob)*.941,GLAZE)
            if close:
                for i in range(1,len(ts)-1,2):
                    b.beam(low[i],rail[i],.038,.049,C(deck_colour)*1.129,GLAZE,Z)
                b.tube((low*.466+rail*.534)*[.982,1,1],.029,C(deck_colour)*1.093,GLAZE,m=5)
            b.tube(rail,.047,'414d59',METAL,m=6)
            inner.append(low)
            if detail>.6:
                b.tube(rail*[.974,.619,.989],.012,'ecd9b5',METAL,m=5)
                b.tube(rail*[.949,.925,.988],.029,'f5f4ef',METAL,m=5)
            if j%4!=2:
                c0=.642 if j%5 else .534
                guard=[]
                for t in np.linspace(c0,1.,6 if close else 5):
                    q=hull(t,s)
                    top=q*.985+Y*(.379+.064*sin(pi*(t-c0)/(1-c0)))
                    b.rod(q,top,.016,'b6c4c7',METAL,m=7 if close else 5)
                    if close:
                        b.rod(q,q+Y*.067,.038,'98aeb0',METAL,m=7,cap=True)
                    guard.append(top)
                b.tube(guard,.022,'b9c4bd',METAL,m=7 if close else 5,fac=3 if close else 1)
                if close:
                    b.tube(guard-Y*.196,.009,'94a4aa',METAL,m=5)
                    b.rod(guard[0]-Z*.252-Y*.375,guard[0],.017,'98aeb0',METAL,m=6)
                    if s==1:b.rod(guard[-1],guard[-1]*[-1,1,1],.022,'b9c4bd',METAL,m=6)
            if detail>.57:
                for t in [.19,.44,.726]:
                    f=hull(t,s)
                    if close and (t==.44 or (t==.19 and j%3)):
                        _fender(b,f,s)
                        continue
                    b.rod(f,f+[s*.197,-.216,.021],.012,'baab83',ROPE,m=6)
                    b.ellipsoid(f+[s*.167,-.241,.021],[.109,.185,.123],ob,GLAZE,8,4)
        for i in [0,-1]:
            b.grid([[gun[0][i],gun[1][i]],[inner[0][i]-Y*.463,inner[1][i]-Y*.463]],ob,TILE)
            b.beam(gun[0][i],gun[1][i],.095,.061,'515864',METAL,Y)
        b.grid(inner[::-1],deck_colour,GLAZE)
        def aboard(x,z):
            # Invert the shrunken inner rail rather than using the sheer height.
            t=z/(length*.938)+.5
            return V(x,np.interp(t,ts,inner[0][:,1]),z)
        for i in range(-3,0):
            b.grid([[gun[t][i-1]for t in range(2)],[gun[t][i] for t in range(2)]],ob,TILE)
        # Cabin, sloped windscreen, twin side windows, mast and whip aerials.
        if j%4!=2:
            w=width*U(.524,.697)
            d=length*U(.172,.257)
            with b.at([0,0,-.06*length]):
                _wheelhouse(b,w,d,length,ca,rim,ob,j,close)
        else:
            for f in [-.324,-.123,.185]:
                half=width*(.418 if f<-.21 else .454)
                b.box([0,.427,f*length],[half*2,.094,.341],deck_colour,GLAZE)
                for s in TWO:
                    b.box([s*half*.783,.281,f*length],[.041,.254,.309],deck_colour,GLAZE)
            if close:
                b.box([-.245,.254,.041*length],[.553,.144,.879],deck_colour,GLAZE,bevel=.034)
                b.box([-.245,.326,.041*length],[.568,.04,.892],C(deck_colour)*1.136,GLAZE)
            if detail>.52:
                b.box([-.274,.68,-.276*length],[.523,.413,.327],rim,METAL)
                b.ring([-.274,.911,-.331*length],.153,.022,IRON,METAL,16,5,rx(.65))
        # Outboard, insulated boxes and squid jigging davit.
        if close:_motor(b,length,ca,ob,j)
        else:
            b.box([0,.306,-length*.512],[.455,.779,.468],IRON,METAL)
            b.box([0,.678,-length*.516],[.487,.239,.576],'373e49',METAL)
            b.box([0,.67,-length*.56],[.362,.051,.11],ob,TILE)
        if detail>.46:
            for s in TWO:
                c=choose(['598a8c','5b859a','e8daba','b96836'])
                if close and size<1.3:
                    _fish_box(b,aboard(s*.412,-length*(.222 if open_launch else .293)),c,2 if s==1 and not open_launch else 1,.056*s)
                else:
                    b.box([s*(.913 if size>1.3 else .514),.392,-length*.308],[.368,.303,.48],c,TILE)
                    b.box([s*(.913 if size>1.3 else .514),.551,-length*.308],[.391,.043,.497],C(c)*1.097,TILE)
            if close and size<1.3:
                if j%4!=2:
                    _windlass(b,aboard(-.089,length*.238),ca,6 if j%3 else 5)
                    _coil(b,aboard(.398,length*.152),j)
                else:
                    _coil(b,aboard(.368,length*.076),j)
            if j%3==0:
                b.rod([-.827,.471,-.389*length],[-.827,1.841,-.389*length],.035,PAINT,METAL,m=8)
                b.rod([-.827,1.836,-.389*length],[-1.454,2.487,-.387*length],.033,IRON,METAL,m=7)
                b.rod([-1.454,2.49,-.387*length],[-1.454,.526,-.387*length],.011,IRON,ROPE,m=6)
                b.rod([-.896,1.287,-.389*length],[-.707,1.287,-.389*length],.146,ca,METAL,m=12,cap=True)
            if j%4==1 and close and size<1.3:
                _net_marker(b,hull(.198,-1),-1,j)
        # Tie lines are drawn to independent quay cleats in the same local frame.
        if moored:
            for s in TWO:
                q=hull(.9,s)
                x=q[0]+s*.241
                dz=(math.copysign(5.864,b.rotation[0,2])-x*b.rotation[0,0])/b.rotation[0,2]
                end=V(x,1.573,dz)
                b.tube([q,.5*(q+end)-Y*.129,end],.018,'99764e',ROPE,m=6,fac=4 if close else 1)
        if detail>.761:
            for t in [.124,.762]:
                for s in TWO:
                    w0=hull(t,s)
                    b.rod(w0,w0+Y*.112,.052,IRON,METAL,m=8,cap=True)
                    b.rod(w0+Y*.103-Z*.078,w0+Y*.103+Z*.078,.029,IRON,METAL,m=7)
            if j%4!=2:
                b.label([0,1.829,-length*.06+d*.595+.006],min(.777,w*.793),.107,'大野丸' if j%3 else '金澤丸',IVORY)


def _bollard(b,p,yaw=0):
    with b.at(p,yaw):
        b.box([0,.047,0],[.449,.092,.325],IRON,METAL,bevel=.016)
        b.lathe(O,[(.066,.143),(.105,.141),(.221,.098),(.339,.141),(.345,.025)],
                '383e42',METAL,14)
        b.rod([-.247,.269,0],[.247,.269,0],.063,'4b4645',METAL,m=12,cap=True)
        for s in TWO:
            b.rod([s*.151,.087,.111],[s*.151,.106,.111],.017,'b3a791',METAL,m=6,cap=True)


def _fishing_gear(b,x,z,j):
    with b.at([x,.019,z],U(-.375,.375)):
        for k in range(1+j%3):
            with b.at([.017*k,.303*k,0],U(-.117,.117)):
                c=choose(['5b899a','bd763d','8daba1','438073'])
                b.box([0,.021,0],[.673,.051,.415],c,TILE)
                for s in TWO:
                    for y in [.067,.148,.221,.292]:
                        b.box([0,y,s*.203],[.69,.027,.034],c,TILE)
                        b.box([s*.325,y,0],[.033,.027,.428],c,TILE)
                    for xx in np.linspace(-.326,.326,7):
                        b.box([xx,.167,s*.198],[.028,.275,.027],c,TILE)
                    b.box([s*.332,.146,0],[.024,.252,.024],c,TILE)
        for k in range(4):
            b.ring([.611,.03+.044*k,.017],.188+.011*k,.024,'9b784d',ROPE,18,5)
        for j0 in range(j%3+1):
            b.ellipsoid([-.485+.13*j0,.101,.293+.107*j0],[.134,.109,.113],
                        'd67840' if j0%2 else 'efe6cc',GLAZE,11,6)
        b.barrier(.156,.092,1.742,1.117)


def _mooring(b):
    # Registered west and east bank. Ropes tie to the yellow fender edge,
    # the boats are not tilted cards. Narrow ladder recesses remain open.
    for side,way,zones in [
        (-1,[[-29,-61.8],[-34.3,65.7],[-28.6,65.6],[-30.4,103.5],[-24.3,200.6]],
         [(-54,-7,5.61),(21,60,5.899),(115,158,11.47)]),
        (1,[[26.4,-92.4],[31.1,.71],[33,109.4],[42.3,190.2]],
         [(19,79,4.841),(84,135,4.769),(141,182,5.634)])]:
        for a,d in zip(way,way[1:]):
            _wall(b,a,d,1.796,'777977',GRANITE,.401,SEA-.15)
            _wall(b,a,d,.149,'aeaaa1',STONE,.469,.002)
            if math.dist(a,d)<8:continue
            nv=norm(np.subtract(d,a))
            outer=V(-side*nv[1],side*nv[0])
            for i,u in enumerate(np.arange(.88,math.dist(a,d)-.67,1.711)):
                x,z=A(a)+nv*u+outer*.181
                with b.at([x,0,z],atan2(outer[0],outer[1])):
                    b.box([0,-.081,0],[1.652,.268,.211],
                          'd4a44a' if i%2 else '3f4546',METAL,bevel=.016)
                    if i%2:
                        b.ring([0,-.488,.191],.302,.103,'363838',PLAIN,16,6,rx(pi/2))
                        b.rod([0,.098,-.078],[0,-.162,.224],.022,'5c5144',METAL,m=6)
                    if i%4==0:_bollard(b,[0,.149,-.216])
        for lo,hi,step in zones:
            for j,z in enumerate(np.arange(lo,hi,step)):
                if side==1 and (24<z<28 or 131<z<137):continue
                x=np.interp(z,*np.array(way).T[::-1])
                near=side>0 and 49<z<150
                detail=.99 if near else (.597 if abs(z)<87 else .295)
                angle=-.334*side+pi/2*side
                with b.at([x-side*5.845,SEA,z],angle+U(-.018,.018)):
                    _boat(b,O,0,j,detail,U(.868,1.065))
                if near and j%3==0:
                    _fishing_gear(b,x+.97,z+1.361,j)
                    for m in range(2):
                        px=x-side*(3.867+U(-.39,.39))
                        z2=z+.863+.784*m
                        b.ellipsoid([px,SEA+.038,z2],[.139,.188,.144],
                                    'e5ab4e' if m else 'e1d4b5',BUOY,11,6)
    # A red/green channel pair and small floating markers at the outer arm.
    for i,(x,z) in enumerate([(-16.446,-83.69),(12.554,-83.61),(-17.157,174.814),(19.383,163.411)]):
        with b.at([x,SEA,z]):
            c='af4232' if i%2 else '267859'
            b.lathe(O,[(-.154,.291),(.117,.534),(.211,.551),(.361,.312),(.386,0.)],c,BUOY,18)
            b.rod([0,.319,0],[0,1.325,0],.057,c,BUOY,m=8)
            b.rod([0,1.081,0],[0,1.317,0],.161,c,BUOY,s=.083 if i%2 else .164,m=10,cap=True)
            b.rod([0,1.336,0],[0,1.472,0],.067,'fbd4a3',BUOY,m=9,cap=True)

def _bz(x):
    """GSI centreline is level in plan through the main 180 metres."""
    if x>90:return BRZ-.0036*(x-90)**2
    if x< -90:return BRZ+.00216*(x+90)**2
    return BRZ


def _by(x):
    if x>90:return DECK+(EAST-DECK)*min(1.,(x-90)/54.)
    if x< -90:return DECK+(WEST-DECK)*min(1.,(-90-x)/54.)
    return DECK+RISE*(1-(x/90)**2)


def _bridge_p(x,z=0,y=0):
    return V(x,_by(x)+y,_bz(x)+z)


def _deckpose(x,z,target):
    return _aim(_bridge_p(x,z),target)


def _slab_run(b,ts,x1,x2,y1,y2,c,k,extra=0):
    g=np.array([[_bridge_p(x,x1,y1),_bridge_p(x,x2,y2)] for x in ts])
    uv=np.array([[[x/1.118,x1/.784],[x/1.118,x2/.784]] for x in ts])
    b.grid(g,c,k,uv=uv,n=Y if x1!=x2 and y1==y2 else None,extra=extra)


def _bridge(b):
    # Three-span articulated continuous frame (published overall length 180 m).
    # Retaining walls start at the abutments, not over the waterway.
    b.metadata['curves'].append(['arch',0,BRZ,90,5.981,DECK,RISE])
    for d in TWO:
        for j in range(18):
            x=d*(91.5+3*j)
            b.metadata['curves'].append(['slope',x,_bz(x),5.279,1.5001,_by(x+1.5),
                                        _by(x-1.5)-_by(x+1.5),pi/2])
    ts=np.arange(-144.,144.01,1.5)
    _slab_run(b,ts,-4.296,4.296,-.069,-.069,'777779',SLATE)
    for i in range(-23,24):
        x=i*6
        _slab_run(b,np.linspace(x-.921,x+.921,4),-.071,.071,-.053,-.053,'e5d0a3',TILE)
    for s in TWO:
        _slab_run(b,ts,s*3.874,s*4.012,-.053,-.053,'f2ece0',TILE)
        _slab_run(b,ts,s*4.193,s*6.548,0,0,'96918c',SLATE)
        _slab_run(b,ts,s*4.193,s*4.193,-.069,0,'b7aca2',STONE)
        _slab_run(b,ts,s*4.193,s*4.371,.008,.008,'c3bbb2',GRANITE)
        _slab_run(b,ts,s*6.236,s*6.657,.022,.022,'908f91',GRANITE)
        _slab_run(b,ts,s*6.641,s*6.641,.022,-.743,'aca6a0',GRANITE)
        _slab_run(b,ts,s*6.652,s*6.652,-.569,-.679,'77797b',GRANITE)
        _slab_run(b,ts,s*6.592,s*6.592,-.732,-.869,'cbc6bb',GRANITE)
        # Shallow haunches, heavier over the two concrete piers.
        length=np.linspace(-90,90,121)
        def depth(x):return 1.639+1.706*(max(0,1-abs(abs(x)-36)/23.8))**1.672
        strip=np.array([[_bridge_p(x,s*6.644,-.726),_bridge_p(x,s*4.719,-1.059),
                         _bridge_p(x,s*4.273,-depth(x)),_bridge_p(x,0,-depth(x))]
                        for x in length])
        b.grid(strip,'908d88',GRANITE)
        # Grey cast parapet and the sun-faded enamel tube from the bridge walk.
        # The sloping foot and drip groove use the same longitudinal stations.
        for za,ya,zb,yb,c in [(6.209,.019,6.242,.247,'8e8b85'),
                             (6.242,.246,6.278,.810,'a09e9b'),
                             (6.278,.808,6.31,.835,'bdbbb3'),
                             (6.31,.834,6.612,.834,'aaa9a3'),
                             (6.612,.834,6.649,.784,'aaa69e'),
                             (6.649,.784,6.649,.017,'a39f97')]:
            _slab_run(b,ts,s*za,s*zb,ya,yb,c,GRANITE)
        b.tube([_bridge_p(x,s*6.378,1.124) for x in ts],.077,'4b8cbd',METAL,m=14)
        b.tube([_bridge_p(x,s*6.371,1.172) for x in ts],.038,'aac1c9',METAL,m=8)
        # Short blue stanchions, splice collars, reveal joints, maintenance lids.
        for i,x in enumerate(np.linspace(-144,144,97)):
            with b.at(_bridge_p(x,s*6.373)):
                b.box([0,.865,0],[.189,.068,.141],'888984',METAL)
                b.box([0,.969,0],[.109,.318,.128],RAIL,METAL)
                if i%2==0:
                    b.beam([0,.253,-s*.136],[0,.809,-s*.101],.009,.012,'706d68',STONE)
                b.rod([-.113,1.124,0],[.113,1.124,0],.085,'5d8aad',METAL,m=10)
                for y in [.296,.965]:
                    b.rod([0,y,-.066*s],[0,y,-.093*s],.026,'c5d0d2',METAL,m=8,cap=True)
                if i%3==0:
                    b.box([0,.961,-.11*s],[.063,.09,.058],'efe5bd',GLAZE)
                if i%7==1:
                    b.box([0,.005,-s*1.914],[.662,.019,.287],'5e6364',METAL)
                    for j in range(12):
                        b.box([.052*(j-5.5),.018,-s*1.914],[.026,.011,.241],'37393a',METAL)

        for x in [-89.963,89.963]:
            with b.at(_bridge_p(x,s*6.191)):
                b.box([0,.55,0],[1.267,1.136,.519],'736966',GRANITE,bevel=.038)
                b.box([0,1.132,0],[1.369,.087,.584],'ad9f8a',GRANITE,bevel=.023)
                with b.at([0,.698,-s*.284],pi if s>0 else 0):
                    b.box(O,[1.049,.468,.065],'34333a',METAL,bevel=.023)
                    b.label([0,.031,.042],.821,.239,'大野大橋',GILT)
            # Keep the parapet available to view but outside the passable strip.
            b.barrier(x,_bz(x)+s*6.191,1.469,.914)
    for x in [-89.93,89.93,0.]:
        for u in [x-.097,x+.097]:
            _slab_run(b,[u-.034,u+.034],-4.188,4.188,-.041,-.041,'4e4e4e',METAL)
    for side in TWO:
        x=side*36.415
        y=_by(x)-3.109
        b.box([x,y-.314,BRZ],[4.195,.686,10.08],'a9a5a1',GRANITE,bevel=.08)
        for s in TWO:
            xx=x+.993*s
            b.box([xx,(y-.68)*.5,BRZ],[.827,y+.438,8.161],'97958d',GRANITE,bevel=.103)
            b.beam([xx,y-1.977,BRZ],[x+s*1.736,y-.49,BRZ],.659,8.162,'a5a39b',GRANITE,Z)
        b.box([x,.064,BRZ],[5.18,1.064,10.782],'6b6b63',GRANITE,bevel=.106)
        b.box([side*89.83,DECK/2-.382,BRZ],[1.362,DECK-.326,12.938],'9c9b95',GRANITE)
        for edge in TWO:
            rr=np.array([[_bridge_p(x,edge*6.557,-.101),
                         [x,-.003,_bz(x)+edge*6.557]]
                        for x in np.linspace(side*90,side*144,24)])
            b.grid(rr,'a09b91',GRANITE)
        for j in [94,116,136]:
            x=side*j
            b.box([x,(_by(x)-.6)/2,_bz(x)],[.641,_by(x)-.5,12.957],'908d88',GRANITE)
        for x in [-134.462,-72.487,-15.81,44.22,105.513]:
            if side>0 and x not in [-72.487,44.22]:continue
            if side<0 and x in [-72.487,44.22]:continue
            q=_bridge_p(x,side*6.254)
            with b.at(q,pi if side>0 else 0):
                b.rod(O,[0,7.171,0],.099,'9a9a95',METAL,s=.061,m=11)
                b.rod(O,[0,1.068,0],.136,'838584',METAL,s=.117,m=10)
                b.tube([[0,7.144,0],[0,7.552,.116],[0,7.984,.533],
                        [0,8.143,1.274],[0,8.231,2.327]],.065,'777e82',METAL,m=10,fac=3)
                b.box([0,8.24,2.631],[.381,.168,1.017],'b1b1ac',METAL,bevel=.034)
                b.box([0,8.135,2.642],[.338,.063,.883],'ffebc0',LIT)
                b.light([0,7.563,2.593],12.633,'ffd294',1.71)
            b.barrier(q[0],q[2],.468,.497)


def _slope(b,x,z,w,d,high,low,c='868383'):
    """Straight grade descending toward +Z, on a continuous retaining bed."""
    pts=[[x-w/2,high,z-d/2],[x+w/2,high,z-d/2],
         [x-w/2,low,z+d/2],[x+w/2,low,z+d/2]]
    b.grid([pts[:2],pts[2:]],c,SLATE)
    b.metadata['curves'].append(['slope',x,z,w/2-.294,d/2+.057,low,high-low,0])
    for s in TWO:
        u=x+s*w/2
        p=V(u,high,z-d/2)
        q=V(u,low,z+d/2)
        b.grid([[p,q],[p*[1,0,1]-Y*.19,q*[1,0,1]-Y*.19]],'959690',GRANITE)
        b.beam(p+.052*Y,q+.052*Y,.254,.143,'beb7af',GRANITE,X)
        b.beam(p-X*s*.476+Y*.015,q-X*s*.476+Y*.015,.087,.02,'e8e7d7',TILE,Y)
        if high-low>1.436:_port_rail(b,p,q)

def _lighthouse(b):
    """Oono's square white tower: 26.4 m above its masonry plinth."""
    base=6.426
    cx,cz=-111.5,109.5
    plinth=rect(cx-12.32,cz-10.431,cx+12.32,cz+10.473)
    b.slab(plinth,WEST-.144,base-.193,'958f83',GRANITE)
    b.slab(plinth,base-.193,base,'869446',MOSS)
    with b.at([cx,base,cz]):
        b.box([0,.481,0],[5.213,.991,5.186],'e9e2d4',STONE)
        b.box([0,3.276,0],[4.628,6.56,4.628],'e3e1d7',PLASTER_WALL)
        b.box([0,14.448,0],[4.138,16.531,4.138],'f4efe4',PLASTER_WALL)
        for i in range(4):
            with b.at(O,i*pi/2):
                for s in TWO:
                    b.box([s*1.954,14.352,2.079],[.091,16.438,.071],'d0cec6',PLASTER_WALL)
                if i in (0,2):
                    for y in [4.663,10.149,15.802,21.281]:
                        z=2.338 if y<6.46 else 2.085
                        b.box([0,y,z],[.716,1.236,.092],'d2d0c6',STONE)
                        b.box([0,y,z+.053],[.562,1.107,.034],'364852',WINDOW)
                        b.box([0,y-.625,z+.09],[.783,.129,.217],'e6dbc4',STONE)
                        for k in TWO:
                            b.box([k*.293,y,z+.083],[.043,1.12,.078],PAINT,METAL)
                if i==2:
                    b.box([0,1.229,2.362],[1.312,2.472,.184],'bfc3c1',METAL,bevel=.028)
                    b.box([0,1.264,2.473],[1.032,2.183,.152],'77807c',METAL)
                    b.label([0,2.955,2.346],1.728,.318,'大野灯台',IRON)
                    b.box([.433,1.11,2.579],[.138,.043,.069],GILT,BRASS)
                for y,h,w in [(6.456,.253,4.681),(22.351,.252,4.541),(22.655,.269,5.951)]:
                    b.box([0,y,w*.49],[w,h,.216],'e1ded1',STONE)
        b.box([0,22.674,0],[6.092,.296,6.092],PAINT,PLASTER_WALL)
        for i in range(4):
            with b.at(O,i*pi/2):
                for y in [23.012,23.429,23.892]:
                    b.rod([-2.891,y,2.892],[2.891,y,2.892],.032,'b7b8b1',METAL,m=6)
                for x in np.linspace(-2.891,2.891,8):
                    b.rod([x,22.77,2.891],[x,23.896,2.891],.038,'9b9c98',METAL,m=6)
        b.lathe(O,[(22.797,1.789),(23.138,1.719),(23.407,1.694),(23.523,1.696)],
                PAINT,PLASTER_WALL,42)
        b.lathe(O,[(23.511,1.518),(25.397,1.518)],'91aeb6',GLASS,32)
        b.lathe(O,[(25.346,1.533),(25.513,1.937),(25.671,1.921),(26.253,.714),
                   (26.32,.326),(26.4,0)],'dfddd2',METAL,40)
        for i in range(12):
            a=tau*i/12
            x,z=sin(a)*1.5,cos(a)*1.5
            b.rod([x,23.291,z],[x,25.459,z],.051,'6f777f',METAL,m=8)
        b.rod([0,23.452,0],[0,24.449,0],.258,IRON,METAL,m=16)
        for s in TWO:
            b.rod([0,24.429,s*.248],[0,24.429,s*.897],.331,'d4c9aa',BEACON,s=.674,m=24,cap=True)
            b.rod([0,24.429,s*.899],[0,24.429,s*.941],.596,'fff1c6',BEACON,m=24,cap=True)
        b.light([0,24.537,0],6.947,'fff1c5',1.083)
        for s in TWO:
            b.rod([2.533*s,22.784,2.547],[2.533*s,26.383+.751*s,2.547],.036,IRON,METAL,m=8)
        for i in range(4):
            with b.at(O,i*pi/2):
                h=10.066 if i%2==0 else 11.851
                r=11.892 if i%2==0 else 10.087
                for x in np.linspace(-r,r,13):
                    b.rod([x,0,h],[x,1.474,h],.041,'8c928e',METAL,m=6)
                for y in np.linspace(.191,1.421,6):
                    b.rod([-r,y,h],[r,y,h],.013,'92968c',METAL,m=5)
        with b.at([6.058,-1.041,-11.467],pi):
            b.box([0,1.223,0],[.706,2.494,.095],'e2dfd2',METAL)
            b.label([0,1.181,.054],.332,1.865,'大野灯台',IRON,vertical=True)
            b.box([0,2.235,.059],[.41,.121,.035],CINNABAR,METAL)
    for j in range(9):
        x=cx+10.65-j*2.474
        hedge(b,[x,WEST+.314,cz-11.949],[1.862,.997,1.074],choose(['416931','6c893c','486737']),.581)


def _wireline(b,poles,side=1,thin=False):
    # Utility lines with porcelain insulators and sag under their own weight.
    prev=None
    for j,base in enumerate(poles):
        h=U(7.284,8.981)
        c=V(*base)
        b.rod(c,c+Y*h,.143,'8b847a',GRANITE,s=.091,m=9,cap=True)
        b.rod(c+.97*Y,c+1.55*Y,.155,'665347',METAL,m=10)
        for dy in [1.094,1.221,1.348]:
            b.rod(c+dy*Y,c+(dy+.064)*Y,.158,'d8ad44',METAL,m=10)
        b.barrier(c[0],c[2],.518,.518)
        ports=[]
        for dy in [.429,1.771] if not thin else [.42]:
            q=c+Y*(h-dy)
            b.box(q,[1.738,.095,.112],IRON,METAL)
            for x in [-.693,.313,.691]:
                w=q+X*x
                b.rod(w,w+.222*Y,.021,IRON,METAL,m=6)
                for f in [.101,.147,.192]:
                    b.rod(w+f*Y,w+(f+.036)*Y,.061,'dddacc',GLAZE,m=8,cap=True)
                ports.append(w+Y*.233)
        if j%3==0:
            q=c+X*side*.379+Y*(h-2.613)
            b.rod(q,q+.845*Y,.263,'717876',METAL,m=12,cap=True)
            b.rod(q+.778*Y,q+.829*Y,.288,'929896',METAL,m=13,cap=True)
            b.box(q-Y*.031,[.808,.067,.454],'777b7c',METAL)
        if prev:
            for n0,(p,q) in enumerate(zip(prev,ports)):
                drop=min(1.063,.023*math.dist(p,q))
                curve=[p*(1-t)+q*t-Y*4*drop*t*(1-t) for t in np.linspace(0,1,13)]
                b.tube(curve,.012 if n0%2 else .018,'39373b',PLAIN,m=4)
        prev=ports


def _guide(b,p,a,name,small='大野町'):
    with b.at(p,a):
        b.rod(O,[0,2.261,0],.041,'6d6b66',METAL,m=9)
        b.box([0,2.078,.051],[1.927,.511,.074],DUSK,METAL,bevel=.022)
        b.label([0,2.134,.095],1.674,.221,name,IVORY,ts='sans')
        b.label([0,1.925,.096],1.443,.079,small,'e7ceb6',ts='sans')
        b.barrier(0,0,.328,.33)


def _ribbed_wall(b,p,a,span,h,tint,pitch=.228):
    """Folded sheet, continuous from the curb to the eave. No decal strips."""
    with b.at(p,a):
        count=max(3,round(span/pitch))
        x=(np.arange(count)[:,None]+[0,.198,.362,.834])/count-.5
        x=np.r_[x.ravel(),.5]*span
        z=np.resize([.016,.016,.043,.043],len(x))
        wall=np.stack((x,np.full_like(x,h),z),axis=1)
        b.grid([wall,wall-Y*(h-.58)],tint,METAL,
               shade=np.tile(np.resize([.931,.947,1.013,1.017],len(x)),2))


def _bay_hood(b,p,w,c):
    # Both struts are high tie rods. Keep the path below the canopy clear.
    with b.at(p):
        b.beam([0,.112,.079],[0,-.027,.916],.072,w,c,METAL,X)
        b.box([0,-.052,.915],[w,.119,.059],C(c)*.844,METAL)
        for s in TWO:
            x=s*w*.435
            b.rod([x,.542,.065],[x,-.008,.836],.019,'9b998d',METAL,m=6)
            b.box([x,.557,.075],[.113,.12,.109],c,METAL)
        for x in np.linspace(-.48*w,.48*w,7):
            b.beam([x,.159,.073],[x,.017,.916],.023,.016,C(c)*1.164,METAL,X)


def _storehouse(b,p,a,w,d,h,tint='bdb8a8',roof='58646a',bays=3,marine=False):
    """Low harbour shed with wrapped wall cladding and corrugated bay doors."""
    with b.at(p,a):
        b.box([0,h*.5,-d*.5],[w,h,d],tint,PLASTER_WALL)
        b.box([0,.312,-d*.5],[w+.061,.636,d+.063],'999384',STONE)
        dark=C(tint)*.739
        for t in TWO:
            q=V(t*w*.5,h,-d*.5)
            tri=[q-Z*d*.5,q+Y*1.376,q+Z*d*.5]
            b.add(tri,[[0,1,2]],tint,PLASTER_WALL,normals=X*t)
            _ribbed_wall(b,[t*w*.5,0,-d*.5],t*pi/2,d,h,C(tint)*.966)
            for z in [-.18*d,-.5*d,-.811*d]:
                with b.at([t*w*.5,0,z],t*pi/2):
                    bw=d*.151
                    b.box([0,h*.524,.082],[bw,h*.291,.102],'485560',WINDOW)
                    for y in [.378,.668]:
                        b.box([0,h*y,.139],[bw+.128,.062,.147],PAINT,METAL)
                    for x in [-.5*bw,0,.5*bw]:
                        b.box([x,h*.524,.144],[.054,h*.293,.085],PAINT,METAL)
                    b.box([0,h*.556,.154],[bw,.036,.069],dark,METAL)
            for z in [-d,0]:
                b.box([t*w*.5,h*.5,z],[.122,h,.128],dark,METAL)
        _ribbed_wall(b,O,0,w,h,tint)
        _ribbed_wall(b,[0,0,-d],pi,w,h,tint,.263)
        # Back-alley maintenance door, ventilator and water returns.
        with b.at([0,0,-d],pi):
            sx=-w*.28
            b.box([sx,1.092,.073],[1.178,2.177,.094],dark,METAL)
            b.box([sx,1.078,.128],[1.006,2.093,.055],roof,METAL)
            b.box([sx,1.599,.164],[.786,.684,.031],'425865',WINDOW)
            for x in [-.379,0,.379]:
                b.box([sx+x,1.598,.192],[.034,.684,.042],PAINT,METAL)
            b.rod([sx+.362,.898,.193],[sx+.362,1.139,.193],.024,PAINT,METAL,m=6)
            for y in [.909,1.132]:
                b.rod([sx+.362,y,.146],[sx+.362,y,.194],.024,PAINT,METAL,m=6)
            b.box([.266*w,h*.697,.083],[1.455,.831,.121],'435157',METAL)
            for y in np.linspace(-.336,.379,7):
                b.box([.266*w,h*.697+y,.161],[1.424,.058,.102],dark,METAL,a=rx(.46))
        for s in TWO:
            p0=V(0,h+1.389,-d*.5)
            p1=V(0,h-.142,-d*.5+s*(d*.5+.441))
            b.beam(p0,p1,.147,w+.836,roof,METAL,X)
            for dx in np.arange(-w*.5,w*.5,.431):
                b.rod(p0+X*dx+Y*.079,p1+X*dx+Y*.079,.024,C(roof)*1.18,METAL,m=4)
            b.box([0,h-.115,p1[2]],[w+.829,.165,.147],'62656a',METAL)
            for t in TWO:
                x=t*w*.478
                z=(0 if s>0 else -d)+s*.157
                b.tube([[x,.081,z+s*.123],[x,.193,z],[x,h-.486,z],
                        [x,h-.231,p1[2]],[x,h-.108,p1[2]]],.061,'b3ada1',METAL,m=8)
                for y in [.473,h*.566]:
                    b.rod([x,y,z],[x,y+.061,z],.074,roof,METAL,m=8)
        dx=w/bays
        for i in range(bays):
            x=(i+.5-bays*.5)*dx
            if marine and i==0:
                b.box([x,h*.434,.064],[dx*.763,h*.621,.16],'414349',WINDOW)
                for s in [-1,0,1]:
                    b.box([x+dx*.367*s,h*.434,.171],[.088,h*.639,.099],PAINT,METAL)
                for y in [.133,.552,.736]:
                    b.box([x,h*y,.17],[dx*.774,.071,.11],PAINT,METAL)
                b.box([x,h*.79,.142],[dx*.92,.558,.096],'e5e4d9',METAL)
                b.label([x,h*.79,.196],dx*.752,.347,'船 舶 整 備',IRON,ts='sans')
                _bay_hood(b,[x,h*.677,0],dx*.876,roof)
            else:
                # Pressed steel roller shutter, recessed guides and transom lights.
                edge=dx*.421
                height=h*.691
                b.box([x,height*.5,.092],[edge*2,height,.111],dark,METAL)
                count=round(height/.142)
                y=(np.arange(count)[:,None]+[0,.096,.174,.911])/count
                y=np.r_[y.ravel(),1.]*height
                z=np.resize([.153,.156,.191,.187],len(y))
                a=np.stack([x+np.full_like(y,edge),y,z],axis=1)
                colour=col('9ba4a3',tint,.116+.106*(i%3))
                b.grid([a-2*edge*X,a],colour,METAL,
                       shade=np.tile(np.resize([.862,.854,1.082,1.],len(y)),2))
                for t in TWO:
                    b.box([x+edge*t,h*.354,.171],[.109,h*.708,.149],roof,METAL)
                    b.box([x+edge*t,h*.357,.248],[.061,h*.701,.036],C(roof)*1.178,METAL)
                    b.box([x+t*edge*.624,.459,.213],[.167,.051,.069],dark,METAL)
                b.box([x,.064,.192],[edge*2,.117,.069],dark,METAL)
                b.box([x,h*.715,.184],[dx*.889,.052*h,.325],roof,METAL)
                b.box([x,h*.84,.087],[dx*.69,h*.109,.116],'52616b',WINDOW)
                for t in [-1,-.333,.333,1]:
                    b.box([x+t*dx*.342,h*.841,.163],[.051,h*.122,.063],PAINT,METAL)
                for t in TWO:
                    b.box([x,h*(.841+t*.053),.151],[dx*.708,.041,.087],PAINT,METAL)
                _bay_hood(b,[x,max(2.397,h*.741),0],dx*.891,roof)
        b.barrier(0,-d*.5,w+.47,d+.834)


def _westbank(b):
    upper=Polygon([(-271,-6),(-138,-4),(-115,2),(-83.47,1),
                   (-82.544,34.461),(-80.214,84.326),(-75.263,135.902),
                   (-47.71,222.6),(-104,293),(-271,322)])
    rampcut=Polygon([(x,_bz(x)-6.657)for x in np.arange(-144,-88,2)]+
                    [(x,_bz(x)+6.657)for x in np.arange(-90,-146,-2)])
    b.slab(upper.difference(rampcut),-.204,WEST-.058,'869143',MOSS)
    # Attach the bridge to the actual service lane; terrace visible from
    # the river is a continuous, planted embankment down to the lower quay.
    skirt=np.array([[[-83.89,WEST-.015,z],[-62.014,.014,z]] for z in [13.1,41.164,71.185]])
    b.grid(skirt,'819447',MOSS)
    skirt=np.array([[[-81.+j*3.11,WEST-.046,69.+j*18.],[-62+j*2.976,-.014,69.+j*18.]]
                    for j in range(7)])
    b.grid(skirt,'769047',MOSS)
    way=[(-143.875,_bz(-144)),(-157,17.496),(-174.81,24.109),(-202.144,34.563),(-220,40)]
    road=path(smooth(way,5),12.76).intersection(rect(-265,-2,-143.922,65))
    branch=path(smooth([(-152.141,15.684),(-135.257,34.586),(-113.71,61.451),
                        (-94.769,71.57),(-86.317,84.964),(-80.71,135.155)],5),6.936)
    side=path([(-138.26,66.82),(-86.75,69.54)],6.211)
    lane=road.union(branch).union(side)
    b.slab(lane,WEST-.092,WEST,'898785',SLATE)
    b.walk(lane.buffer(-.299).difference(rampcut.buffer(.252)),WEST)
    b.walk(rect(-145.41,11.101,-143.9,19.844),WEST)
    lawn=rect(-137.16,62.145,-84.331,123.885).difference(rect(-127.29,95.671,-97.684,122.167))
    b.walk(lawn,WEST)
    for s in TWO:
        line=LineString(smooth(way,7)).offset_curve(s*4.767)
        b.polygon(line.buffer(.078),WEST+.012,'eadfc9',TILE)
    for i in range(3):
        z=34.363+i*29.713
        streetlight(b,[-87.24,WEST,z],-pi/2,6.199)
        b.barrier(-87.24,z,.483,.483)
    _lighthouse(b)
    _storehouse(b,[-156.548,WEST,64.011],2.477,31.786,17.67,5.851,'c1b8a7','686d71',5)
    _storehouse(b,[-153.247,WEST,95.185],-.651,27.319,17.91,7.326,'c6c2b5','716d6a',4)
    _storehouse(b,[-116.27,WEST,81.266],pi,10.46,4.67,3.281,'beaf94','645d54',2)
    _guide(b,[-90.851,WEST,86.577],2.789,'大野灯台','ONO LIGHTHOUSE')
    _wireline(b,[[-83.78,WEST,52.31],[-85.315,WEST,78.894],
                 [-81.252,WEST,107.275],[-76.146,WEST,135.691],
                 [-71.222,WEST,164.632]],-1)
    _wireline(b,[[-52.564,0,14.679],[-54.332,0,48.748],[-50.616,0,82.533],
                 [-47.216,0,117.394],[-44.847,0,153.188]],thin=True)
    # West boat yard, launch ramp, access apron and navigation piles.
    quay=Polygon([(-64.15,-55.617),(-29.49,-58.5),(-34.4,65.625),
                  (-29.28,65.814),(-30.543,103.43),(-26.65,160.547),
                  (-48.54,161.085),(-59.65,85.739)])
    b.slab(quay,-.216,0,'b1aba2',STONE)
    for j in range(18):
        z=-.843+3.274*j
        b.box([-47.788,.007,z],[5.857,.011,.086],'dadace',TILE)
    _storehouse(b,[-55.82,.011,157.552],1.473,11.85,6.715,4.572,'b99568','5d5957',2)
    for j in range(34):
        x,z=U(-183,-83.911),U(127.624,219.482)
        h=U(5.151,11.831)
        bush_tree(b,[x,WEST-.06,z],h,w=h*.49,quality=.286)
    for i in range(14):
        x,z=U(-137.664,-98.23),U(125.583,147.335)
        pine(b,[x,WEST-.066,z],U(5.583,8.183),detail=.396,bend=U(-.166,.164))
    for i in range(21):
        x,z=U(-134,-104),U(70.494,94.168)
        if 78.49<z<84.59:continue
        hedge(b,[x,WEST+.219,z],[U(.616,1.642),.926,1.633],
              choose(['476738','6c8835','517947']),.402)
        b.barrier(x,z,.858,.861)

def _seafront(b):
    # Harbour service office, maroon acoustic screen and the coastal road
    # by which the programme reaches the junction at the east end of the bridge.
    rim=lambda z:227.08+z/3
    sea_road=lambda z:213.036+z/3
    terrace=Polygon([(100,-237),(rim(-232),-232),(rim(116),116),(218,119),
                     (194,68),(131,62),(130,15.19),(117.8,15.19),
                     (106.,19.29),(88.47,17.38),(89.,-21.14),(65.,-68.492)])
    cut=Polygon([(x,_bz(x)-6.642)for x in np.arange(90,145,2)]+
                [(x,_bz(x)+6.642)for x in np.arange(144,88,-2)])
    b.slab(terrace.difference(cut),-.14,EAST-.079,'a49c83',GRAVEL)
    shore=[[rim(z),z]for z in [-232,-100,-41,8,61,116]]
    for p,q in zip(shore,shore[1:]):
        _wall(b,p,q,EAST-SEA+.357,'888884',GRANITE,.987,SEA-.051)
        _port_rail(b,[p[0]-1.439,EAST-.026,p[1]],[q[0]-1.439,EAST-.026,q[1]],True,.893)
    coast=[(sea_road(z),z)for z in [-181,-110,-83,-27.56,21.31,55.47,106.624]]
    bridge=[(144.,_bz(144.)),(147.4,-7.49),(203.85,-27.58)]
    slip=[(144.937,-2.095),(144.562,5.523),(139.984,12.672),(132.148,14.061),(124.377,15.)]
    edge=LineString(bridge)
    bridgep=path(bridge,12.857).intersection(rect(143.956,-53.,217.85,9.012))
    main=path(coast,10.965)
    curve=path(smooth(slip,5),7.751).difference(cut).difference(rect(118.676,15.207,129.942,19.041))
    paving=bridgep.union(main).union(curve)
    b.slab(paving,EAST-.101,EAST,'7c8080',SLATE)
    for s in TWO:
        for line in [edge,LineString(coast)]:
            markings=line.offset_curve(4.456*s).buffer(.079).difference(main if line is edge else bridgep)
            b.polygon(markings,EAST+.012,'ede8dc',TILE)
    for j in np.arange(0,LineString(coast).length-3.016,7.2):
        p,q=[LineString(coast).interpolate(j+i).coords[0] for i in [0,2.848]]
        paint=path([p,q],.121).difference(bridgep)
        b.polygon(paint,EAST+.014,'e9dbbd',TILE)
    seaway=LineString(coast).offset_curve(6.859)
    townway=LineString(coast).offset_curve(-6.967)
    foot=seaway.buffer(1.597).union(townway.buffer(1.673)).difference(bridgep)
    b.slab(foot,EAST-.113,EAST+.031,'aba298',PAVING)
    b.walk(paving.union(foot).buffer(-.193).intersection(rect(143.681,-93.933,245.78,61.332)),EAST)
    b.walk(curve.buffer(-.214).difference(cut.buffer(.249)),EAST)
    b.walk(rect(120.401,11.936,129.244,15.207),EAST)
    b.walk(rect(143.927,-8.214,147.294,.987),EAST)
    b.barrier(148.436,.054,2.769,.891,.344)
    b.roof(166.,5.,26.59,12.732,.345)
    # Low roadside public-service building at the actual long footprint.
    for x,z,w,d in [(158.089,-3.302,23.277,11.66),(184.632,-12.511,23.411,12.877)]:
        with b.at([x,EAST,z],pi+.344):
            b.box([0,3.643,-.499*d],[w,7.341,d],'dcc8a4',PLASTER_WALL)
            b.box([0,.278,-d*.5],[w+.114,.576,d+.112],'958d7d',GRANITE)
            for y in [3.396,7.274]:
                b.box([0,y,-d*.5],[w+.223,.251,d+.222],'b5a58a',STONE)
            b.box([0,7.548,-d*.5],[w+.57,.22,d+.57],'6d7070',METAL)
            for level in range(2):
                for i in range(8):
                    x0=w*((i+.5)/8-.5)
                    if i==3 and level==0:
                        screen(b,[x0,1.362,.083],2.734,2.712,IRON,'3e535d',.89,.88)
                        b.box([x0,2.987,.71],[3.967,.236,1.977],IRON,METAL)
                        continue
                    y=1.783+level*3.39
                    b.box([x0,y,.042],[w*.083,1.721,.12],'596565',WINDOW)
                    for k in [-1,0,1]:
                        b.box([x0+w*.042*k,y,.121],[.057,1.738,.047],'d8d9cf',METAL)
                    b.box([x0,y-.853,.121],[w*.097,.111,.269],PAINT,METAL)
            for s in TWO:
                b.rod([s*w*.483,.218,.195],[s*w*.483,7.39,.195],.068,'a8aca4',METAL,m=8)
            b.barrier(0,-d*.499,w+.263,d+.434)
    # Vertical acoustic fins are expressed as two alternating pitches. A
    # reinforced foundation and horizontal returns are visible from both ends.
    fence=[(196.441,-19.923),(199.817,-15.43),(210.863,17.786),(209.534,22.353)]
    for p,q in zip(fence,fence[1:]):
        L=math.dist(p,q)
        with _stand(b,p,q,EAST):
            b.box([0,.46,0],[L+.17,.952,.471],'817a70',GRANITE)
            b.box([0,.956,0],[L+.193,.082,.553],'9a9387',STONE)
            b.box([0,2.141,0],[L,2.382,.112],'482923',METAL)
            for s in TWO:
                b.box([0,2.127+s*1.162,0],[L,.084,.249],'5e3a31',METAL)
            m=max(2,round(L/.144))
            for i in range(m):
                x=L*((i+.5)/m-.5)
                c='643f3a' if i%2 else '824d40'
                b.box([x,2.13,-.074],[L/m*.609,2.251,.134],c,METAL)
                for s in TWO:
                    b.box([x+L/m*s*.33,2.13,-.048],[.016,2.218,.116],C(c)*.86,METAL,a=s*.232)
            for x in np.linspace(-L/2,L/2,max(2,round(L/2.026)+1)):
                b.box([x,2.143,-.12],[.114,2.399,.197],'6c493e',METAL)
            b.barrier(0,0,L+.124,.741)
    _wireline(b,[[196.247,EAST,-51.45],[201.955,EAST,-14.501],[211.53,EAST,16.647],
                 [222.658,EAST,47.682]],side=-1,thin=True)
    for z in [-83.252,-40.445,7.568,51.386]:
        x=sea_road(z)+5.315
        streetlight(b,[x,EAST,z],-1.222,7.324)
        b.barrier(x,z,.518,.518)
    with b.at([202.14,EAST,-21.144],.317):
        for x in np.arange(-4.759,4.766,.861):
            b.box([x,.018,0],[.442,.015,3.161],'efece2',TILE)
    with b.at([198.423,EAST,-27.39],-1.227):
        for x in np.arange(-4.277,4.27,.883):
            b.box([x,.017,0],[.439,.014,2.918],'e9e7df',TILE)
    _guide(b,[194.52,EAST,-29.411],-.966,'からくり記念館','大野町四丁目')
    _guide(b,[147.837,EAST,2.519],2.797,'大野大橋','ONO OHASHI')
    for z in np.arange(-89.,48.,3.186):
        x=sea_road(z)+10.672
        hedge(b,[x,EAST+.173,z],[1.426,.753,2.179],choose(['57723a','668742','5f7b37']),.492)
        for i in range(3):
            grass(b,[x+U(-1.043,.1),EAST-.049,z+U(-1.078,1.017)],
                  (.311,.438),18,choose(['699038','688044','789b42']),.341)
    _dockyard(b,[409.349,-.631,-58.63],.306)
    # Green-roofed square hut near the park seen on the approach.
    with b.at([211.437,EAST,36.868],.312):
        b.box([0,1.627,0],[8.982,3.285,7.878],'e3d9bf',PLASTER_WALL)
        for s in TWO:
            b.box([s*2.037,1.354,3.977],[1.382,2.723,.096],'524840',WOOD)
            b.box([s*2.037,2.111,4.049],[1.127,.368,.054],'8eb2b3',WINDOW)
            b.box([s*1.354,1.811,3.983],[.116,3.444,.141],'c5b48e',STONE)
        skirt=rect(-5.22,-4.636,5.22,4.636)
        ring=A(skirt.exterior.coords[:-1])
        _skin(b,[_layer(ring,3.178),_layer(ring*.975,3.358),_layer(ring*.186,5.137)],'7eaa8e',ROOF)
        for q in ring:
            b.beam([q[0],3.269,q[1]],[q[0]*.186,5.197,q[1]*.186],.108,.081,'55796c',METAL)
    for i in range(19):
        x,z=U(172.9,205.6),U(28.437,57.88)
        pine(b,[x,EAST-.114,z],U(4.2,7.41),detail=.318,axis=U(0,tau))

    # The museum remains visible across the boat storage apron. Its
    # playable interior belongs to the second map point, not this backdrop.
    with b.at([138.369,EAST,-142.337],.0873,group='far'):
        shell=_rim([0,0],15.56,10.64,40)
        _ooculus(b,shell*1.097,5.96,2.637,.305,False)
        _skin(b,[_layer(shell*.956,0),_layer(shell*1.057,5.831)],'827970',WINDOW,False)
        for i,p in enumerate(_layer(shell*.977,.023)):
            for s in TWO:
                q=_layer(shell*1.075,5.679)[(i+2*s)%len(shell)]
                b.beam(p,q,.228,.277,'a86942',WOOD)
        _wall(b,[17.772,0],[21.018,32.364],3.136,SHELL,t=3.337)
        hall=_rim([17.166,38.29],9.2,6.341,36)
        _skin(b,[_layer(hall,0),_layer(hall*.953,4.128)],SHELL,PLASTER_WALL)
        _ooculus(b,hall*.867,4.227,1.979,.301,False)
        b.box([14.92,2.112,64.34],[8.375,4.27,27.824],SHELL,PLASTER_WALL)
        b.box([14.92,4.322,64.34],[9.136,.321,28.712],'929079',ROOF)


def _harbour_street(b):
    # The descending side road meets the lower fish quay and the old
    # shopfronts. Walk it all the way back to the bridge without teleporting.
    _slope(b,124.372,44.652,10.695,58.933,EAST,.0)
    approach=smooth([(124.375,73.965),(106.328,78.307),(92.614,89.608),
                     (78.323,86.881),(69.87,83.97),(49.653,89.821),(37.094,91.845)],6)
    service=[[36.675,34.517],[36.69,91.88],[36.6,109.68],[41.08,147.55],[47.439,186.42]]
    old=[[69.87,83.97],[77.2,112.8],[81.5,132.3],[86.4,165.0],[94.5,190.7],[99.1,206.8]]
    wharf=Polygon([(31.135,14.242),(80.151,14.97),(79.14,84.739),(47.38,89.474),
                   (34.923,90.568),(32.144,89.031)])
    base=Polygon([(31.142,11.711),(106.74,11.435),(114.17,39.131),(118.11,66.562),
                  (131.17,69.973),(135.17,100.291),(102.247,145.641),(119.17,214.19),
                  (54.386,213.37),(39.146,158.461),(33.347,109.409)])
    b.slab(base,-.147,-.039,'b7af99',GRAVEL)
    b.slab(wharf,-.077,-.017,'afa79a',STONE)
    road=path(approach,7.718).union(path(service,7.213)).union(path(old,6.047))
    road=road.union(path([(40.58,146.825),(61.779,141.92),(82.981,141.146)],5.512))
    road=road.union(path([(37.163,107.801),(53.067,104.515),(75.163,100.637)],5.317))
    b.slab(road,-.064,0,'838383',SLATE)
    walk=road.buffer(-.263).intersection(rect(33.758,21.568,132.746,183.872))
    walk=walk.difference(rect(118.767,69.064,130.,74.112))
    walk=walk.difference(rect(32.,113.8,33.976,119.9))
    walk=walk.union(rect(119.497,73.753,128.619,75.349))
    b.walk(walk)
    # Asphalt edge strips and small rectangular service lids. No repeated
    # separated paving blocks across the central route.
    for line,offset in [(LineString(service),2.819),(LineString(old),2.433)]:
        for s in TWO:
            strips=line.offset_curve(s*offset).buffer(.063)
            for j in [99.189,141.294,84.293,90.983]:
                strips=strips.difference(rect(30,j-4.1,91,j+4.1))
            b.polygon(strips,.011,'dfd8c6',TILE)
    for x,z in [(36.903,69.45),(37.196,112.725),(40.968,154.937),
                (78.971,121.446),(84.311,151.291),(75.584,101.321)]:
        b.rod([x,.002,z],[x,.012,z],.363,'4f5254',METAL,m=28,cap=True)
        b.ring([x,.015,z],.298,.011,'747775',METAL,32,4)
        for s in TWO:
            b.box([x+.109*s,.023,z],[.019,.012,.395],'85817a',METAL)
    # Two genuine rows of locally dimensioned frontage, alternating plaster,
    # tarred weatherboards, tiled eaves, folding shutters and small gardens.
    loc=lambda z:float(np.interp(z,*np.array(old).T[::-1]))
    for d in TWO:
        for i,(z,w) in enumerate([(93.546,7.393),(107.815,6.678),(115.971,8.869),
                                  (124.911,8.327),(133.194,7.623),(148.411,6.987),
                                  (157.863,9.887),(168.433,8.84),(179.196,9.382)]):
            if d<0 and i in [2,6]:continue
            if i==0 and d>0:z,w=97.046,5.346
            x=loc(z)+d*U(3.69,4.477)
            theta=atan2(loc(z+1)-loc(z-1),2)-d*pi/2
            # Local X follows the street, facade +Z toward the centreline.
            with b.at([x,0,z],theta):
                style=['faded','sumi','tea','stone','honey','choco','shirahata','faded','amber'][(i+d)%9]
                text='大野の醤油' if i==3 and d==1 else ('醸造' if i==7 and d<0 else '')
                depth=U(7.513,10.141)
                if i==0 and d>0:depth=6.435
                house(b,O,w,depth,1 if i==4 else 2,style,
                      tier=1 if i in (1,3,4,5) else 0,variant=(i+d)%6,caption=text,
                      flowers=2 if i in (2,3,5) else 0,side=[1] if i in (0,1,5) else None)
                b.barrier(0,-depth*.5,w+.412,depth+1.042)
                if i in [0,5,6]:
                    flowerpot(b,[w*.319,.024,.653],r=.222,h=1.162)
                    b.barrier(w*.319,.653,.597,.476)
                if i in [3,8] and d==1:
                    bicycle(b,[-w*.235,.021,.912],-.131,frame='495f5f')
                    b.barrier(-w*.235,.912,1.758,.581)
    # Fishing cooperative, workshops and low waterside stores.
    for z,x,w,d,h in [(46.9,41.056,7.615,7.29,3.651),(75.697,43.383,9.871,10.563,4.25),
                      (98.513,45.322,7.763,8.38,3.757),(118.657,47.077,12.886,11.607,4.185),
                      (131.37,50.723,8.37,10.47,3.251),(156.482,48.863,11.972,15.325,5.467),
                      (173.4,52.091,9.956,10.92,4.771)]:
        _storehouse(b,[x,0,z],-pi/2+.107,w,d,h,choose(['c7b598','98a2a0','cec9be','aba598']),
                    choose(['656c72','747775','805a49']),2 if w<10 else 3,z in [46.9,118.657])
    for i in range(10):
        z=21.739+i*5.044
        x=57.11 if i%3 else 65.143
        b.box([x,.334,z],[3.737,.583,.234],IRON,METAL)
        for s in TWO:
            b.box([x+1.486*s,.359,z],[.209,.744,2.014],IRON,METAL)
        _boat(b,[x,1.172,z],pi/2,i,.306,.856,False,yard=True)
    for x,z in [(39.954,66.138),(39.634,94.743),(41.396,119.773),
                (44.716,153.726),(73.867,91.175),(83.312,131.431),(81.481,152.632)]:
        streetlight(b,[x,0,z],-1.493,5.349)
        b.barrier(x,z,.449,.449)
    _wireline(b,[[40.439,0,33.678],[39.937,0,64.473],[40.222,0,93.437],
                 [41.849,0,121.519],[44.588,0,151.041],[49.604,0,181.627]],1)
    _wireline(b,[[loc(z)-2.492,0,z] for z in [93.625,116.956,136.545,156.921,178.229]],-1)
    _guide(b,[69.833,0,88.389],2.793,'大野町','ONO MACHI')
    # A few grass banks and port-side pines mark the park boundary.
    for i in range(23):
        x,z=U(102.714,174.311),U(99.132,146.819)
        bush_tree(b,[x,-.123,z],U(4.471,7.824),quality=.347)
    for i in range(17):
        x,z=U(85.63,113.439),U(24.481,63.483)
        bush_tree(b,[x,-.135,z],U(3.617,6.471),quality=.348)
    for i in range(17):
        x,z=U(80.439,93.167),U(20.173,76.853)
        hedge(b,[x,.316,z],[2.086,1.174,2.237],choose(['4c7e3b','6e963b','5a863e']),.459)

def _truck(b,p,a=0,c='e9e6dc',van=False):
    """Short-wheelbase port vehicle with a pressed steel cargo bed."""
    with b.at(p,a):
        b.box([0,.428,0],[1.413,.273,3.256],'4c4c49',METAL)
        b.box([0,.695,.988],[1.492,.616,1.409],c,METAL,bevel=.064)
        b.box([0,1.287,.828],[1.426,.711,1.081],c,METAL,bevel=.038)
        b.box([0,1.683,.777],[1.518,.131,1.283],c,METAL,bevel=.042)
        b.box([0,1.294,1.434],[1.312,.624,.145],'3f5359',WINDOW,a=rx(-.183))
        b.box([0,1.314,.264],[1.232,.396,.065],'3c5054',WINDOW)
        b.box([0,.476,1.682],[1.512,.163,.111],'525758',METAL,bevel=.019)
        b.box([0,.638,1.711],[.821,.148,.051],'313437',METAL)
        b.box([0,.54,1.754],[.329,.144,.013],'e4bf59',TILE)
        for side in TWO:
            b.box([side*.712,1.328,.858],[.055,.491,.844],'435558',WINDOW)
            b.box([side*.738,.88,.496],[.061,.042,.194],IRON,METAL)
            b.rod([side*.676,1.031,1.327],[side*.864,1.241,1.33],.02,IRON,METAL,m=5)
            b.box([side*.862,1.264,1.33],[.145,.214,.112],IRON,METAL,bevel=.024)
            b.box([side*.531,.837,1.684],[.292,.182,.073],IVORY,GLAZE,bevel=.011)
            b.box([side*.66,.72,1.689],[.131,.057,.04],'dc8646',GLAZE)
            b.box([side*.577,.528,-1.676],[.231,.115,.073],'af3427',GLAZE)
            for z in [-1.052,1.121]:
                q=V(side*.652,.283,z)
                b.rod(q-X*side*.061,q+X*side*.126,.279,'313237',PLAIN,m=18,cap=True)
                b.rod(q+X*side*.121,q+X*side*.142,.167,'98999c',METAL,m=16,cap=True)
                b.rod(q+X*side*.143,q+X*side*.165,.064,'5b5c5e',METAL,m=8,cap=True)
        if van:
            b.box([0,1.074,-.718],[1.512,1.286,1.987],c,METAL,bevel=.076)
            for s in TWO:
                b.box([s*.753,1.317,-.744],[.036,.511,1.649],'4f6365',WINDOW)
                b.box([s*.773,1.332,-.792],[.033,.561,.088],c,METAL)
            b.box([0,1.306,-1.711],[1.351,.517,.044],'435257',WINDOW)
        else:
            b.box([0,.561,-.686],[1.536,.112,1.919],c,METAL)
            for s in TWO:
                b.box([s*.736,.781,-.693],[.064,.377,1.861],c,METAL)
                b.box([s*.742,.961,-.693],[.077,.036,1.89],C(c)*.816,METAL)
            b.box([0,.774,-1.634],[1.524,.347,.084],c,METAL)
            b.box([-.192,.711,-.783],[.728,.24,.977],'587d7f',CLOTH,bevel=.041)
            for i in range(3):
                b.box([-.198,.842,-.463-.297*i],[.719,.021,.04],'b7ad78',ROPE)
        b.barrier(0,0,1.819,3.633)


def _net_marker(b,p,s,variant):
    """Unlettered safety pennant on a canted bamboo spar."""
    root=A(p)
    top=root+V(s*.246,1.613,-.184)
    b.rod(root,top,.021,'7e674a',WOOD,s=.012,m=6)
    u,v=np.meshgrid(np.linspace(0,1,9),[0.,.5,1.])
    flag=top+(root-top)*(.031+.201*v)[...,None]
    flag+=np.stack([s*(.149*u+.077*np.sin(5*u+variant*.721)*u),
                    -.089*u-.096*v*u,.449*u+.026*np.sin(6*u+v)],axis=2)
    b.grid(flag,'cd5144' if variant%3 else 'de813b',CLOTH)


def _trawl_gear(b,c,j):
    """Framed line reel, fairlead and flags at the ends of the boom."""
    for s in TWO:
        x=s*.661
        for z in [-3.859,-3.061]:
            b.beam([x,.213,z],[x,1.287,-3.47],.081,.113,c,METAL,X)
        b.rod([s*.693,1.288,-3.47],[s*.829,1.288,-3.47],.117,'cdc5a4',METAL,m=12,cap=True)
        b.rod([x,1.288,-3.47],[x,.922,-4.219],.019,'ab8554',ROPE,m=6)
        b.rod([x,.221,-4.197],[x,.938,-4.197],.037,IRON,METAL,m=6)
        b.rod([.081*s,2.928,-2.819],[1.185*s,2.292,-2.779],.021,'e3e1d6',METAL,m=6)
        _net_marker(b,[s*1.221,2.081,-2.829],s,j+int(s>0))
    b.rod([-.746,.933,-4.195],[.746,.933,-4.195],.066,'8e9d9a',METAL,m=12,cap=True)
    b.rod([.824,1.288,-3.47],[.824,1.09,-3.563],.028,IRON,METAL,m=8)
    b.rod([.811,1.09,-3.563],[.968,1.09,-3.563],.041,'584038',WOOD,m=8,cap=True)


def _trawler(b,p,a,j):
    """Larger near-shore workboat, aft winch, gantry, booms and spotlights."""
    with b.at(p,a):
        _boat(b,O,0,4+j%2,.931,1.58,False)
        c=['29708a','348898','316568','366481'][j%4]
        for s in TWO:
            x=1.222*s
            b.rod([x,.783,-2.824],[x,3.121,-2.824],.059,c,METAL,m=9)
            b.rod([x,1.06,-3.749],[x,2.931,-2.824],.044,PAINT,METAL,m=7)
            b.rod([x,2.886,-2.824],[x*1.216,3.891,-4.155],.041,c,METAL,m=8)
            b.rod([x,3.091,-2.824],[x,.938,-4.686],.011,IRON,ROPE,m=5)
            b.rod([x,1.044,-3.532],[x,1.303,-4.433],.037,IRON,METAL,m=6)
            b.rod([x*.761,1.822,-1.734],[x*.825,3.572,-1.361],.021,IRON,METAL,m=6)
            for t in range(6):
                b.ellipsoid([x,-.046+.087*(t%2),2.563+t*.203],[.142,.193,.137],
                            'db7435' if t%3 else 'edbf5b',BUOY,8,5)
        b.rod([-1.398,3.187,-2.824],[1.398,3.187,-2.824],.072,c,METAL,m=8)
        b.rod([0,.84,-2.822],[0,4.217,-2.812],.055,PAINT,METAL,m=8)
        for t in range(7):
            x=-1.049+.349*t
            b.rod([x,3.17,-2.822],[x,2.954,-2.83],.013,IRON,METAL,m=6)
            b.rod([x,3.017,-2.801],[x,2.879,-2.902],.113,IVORY,GLAZE,m=8,cap=True)
        b.rod([-.603,1.288,-3.47],[.603,1.288,-3.47],.311,'80857d',METAL,m=16,cap=True)
        for x in np.linspace(-.578,.578,14):
            b.ring([x,1.288,-3.47],.314,.037,'ad8a57',ROPE,18,5,rz(pi/2))
        for x in [-.658,.658]:
            b.rod([x-.041,1.288,-3.47],[x+.041,1.288,-3.47],.426,c,METAL,m=18,cap=True)
        _trawl_gear(b,c,j)
        b.box([0,.584,2.876],[1.69,.256,1.733],c,CLOTH,bevel=.052)


def _lift(b,p):
    with b.at(p):
        c='879eaa'
        for x in TWO:
            for z in TWO:
                u,t=x*3.122,z*3.056
                b.box([u,3.059,t],[.326,6.211,.459],c,METAL)
                b.rod([u,.567,t],[u,.567,t+.193],.51,'363d40',PLAIN,m=16,cap=True)
                b.rod([u,.567,t+.194],[u,.567,t+.232],.227,c,METAL,m=14,cap=True)
                b.beam([u,4.332,t],[u,6.044,.553*t],.221,.241,c,METAL)
            b.box([x*3.121,6.107,0],[.393,.62,6.882],c,METAL)
            b.box([0,6.112,x*3.057],[6.989,.416,.59],c,METAL)
            b.box([x*3.121,1.141,0],[.482,.542,6.681],c,METAL)
        for s in TWO:
            b.box([0,5.884,2.282*s],[6.416,.241,.373],'51616a',METAL)
            b.rod([-2.087,5.779,2.281*s],[-2.087,1.163,2.281*s],.031,IRON,ROPE,m=6)
            b.rod([2.087,5.779,2.281*s],[2.087,1.163,2.281*s],.031,IRON,ROPE,m=6)
            b.tube([[-2.087,1.163,2.281*s],[0,.393,2.281*s],[2.087,1.163,2.281*s]],.092,
                   '596665',CLOTH,5,3)
        for i in range(12):
            b.rod([2.682,1.323+i*.416,3.343],[3.373,1.323+i*.416,3.343],.025,IRON,METAL,m=6)
        for x in [2.682,3.373]:
            b.rod([x,1.176,3.343],[x,6.449,3.343],.035,IRON,METAL,m=6)
        b.barrier(0,0,7.489,7.033)


def _port_detail(b):
    _lift(b,[45.732,0,25.311])
    for x,z,a,van in [(46.854,35.629,-1.46,True),(67.12,54.6,1.52,False),
                      (52.329,147.87,-1.579,True),(-47.769,36.885,-1.624,False),
                      (-46.195,77.601,-1.213,True),(-40.536,109.837,.254,True),
                      (-43.78,118.9,-.177,False),(-50.56,124.17,1.58,False)]:
        _truck(b,[x,.027,z],a,choose(['dfded4','b0b9b7','d2cbb8','809398']),van)
    for x,z in [(170.331,8.936),(184.168,4.365),(156.771,16.136)]:
        _truck(b,[x,EAST,z],.318,'c7ceca',True)
    for j,(x,z) in enumerate([(-26.347,78.836),(-26.451,93.981),(-26.478,108.454),
                                (-22.139,165.871),(-20.714,181.852)]):
        _trawler(b,[x,SEA,z],.023 if j%2 else pi+.014,j)
    for j,z in enumerate(np.arange(194.149,310.53,6.037)):
        x=np.interp(z,[190,240,275,315],[42.3,50.31,55.753,61.883])
        _boat(b,[x-5.531,SEA,z],1.306,j,.345,.837,False)
    # West workings: ropes, tool huts, long nets, and a boat trailer.
    for i in range(14):
        x,z=U(-51.447,-37.684),U(63.653,143.543)
        _fishing_gear(b,x,z,i)
    for i in range(13):
        t=i*.517
        b.box([-50.733+t,.091,95.933],[.42,.172,4.768],'a37752',WOOD)
        if i%4==0:
            b.box([-50.733+t,.547,95.737],[.448,.86,4.393],'9f8160',WOOD)
    for i in range(8):
        xs=U(-57.766,-48.184)
        z=U(-34.92,36.477)
        b.box([xs,.553,z],[3.331,1.076,1.653],
              choose(['527889','4a6168','b2784e','90958c']),CLOTH,bevel=.094)
        for s in TWO:b.box([xs+s*.847,1.099,z],[.052,.03,1.64],'c3aa83',ROPE)
    for z,w in [(146.183,8.915),(170.612,7.638),(196.788,8.121),(211.734,7.279)]:
        x=-39.931+(z-145)*.049
        _storehouse(b,[x,0,z],1.583,w,6.251,3.184,choose(['958b7e','a1a8a5','898d7c']),
                    '626975',2)
    for z in np.arange(56,144,7.05):
        x=-58.782+(z-56)*.077
        _port_rail(b,[x,.114,z],[x+.532,.117,z+7.064],False,.93)
    # Planting on the break in slope and the north bank breakwater.
    for i in range(31):
        z=U(19.435,121.342)
        x=-79.337+max(0,z-70)*.17+U(-1.698,1.482)
        h=4.533+U(-.318,.189)
        hedge(b,[x,h,z],[1.838,1.046,2.446],
              choose(['4d753f','759243','567239','809042']),.471)
    for i in range(23):
        z=U(143.531,262.179)
        x=-63.765+(z-150)*.102+U(-4.237,4.293)
        bush_tree(b,[x,.0,z],U(7.956,13.293),quality=.309)
    for i in range(48):
        x,z=U(-145.148,-71.272),U(148.535,249.328)
        hedge(b,[x,10.173+1.398*sin(x*.077),z],[6.571,3.167,5.751],
              choose(['3b6342','637d3e','47643a','628248']),.342)
    for z in [23.381,39.146,98.762,119.259,151.83]:
        for j in range(4):
            x,z0=-45.51+U(-3,3),z+U(-1.87,1.87)
            b.rod([x,0,z0],[x,1.21,z0],.089,'999a95',METAL,m=8,cap=True)
            b.rod([x,.867,z0],[x,1.08,z0],.096,'c1a654',METAL,m=8)
    # Continue the canal to its measured crossing at the south end.
    with b.at([79.575,.371,494.01],.4191,group='far'):
        b.box([0,3.233,0],[84.046,1.497,8.764],'746863',STONE)
        for s in TWO:
            for y in [4.378,4.906]:
                b.box([0,y,4.209*s],[84.134,.091,.093],'73534a',METAL)
            for x in np.arange(-41.,42.,2.49):
                b.box([x,4.478,4.204*s],[.093,1.112,.09],'806961',METAL)
            b.box([s*18.16,.978,0],[1.316,3.994,6.664],'8a867d',GRANITE)
    # Outer channel: flanking quays, transit shed, net booms and stacked tubs.
    _storehouse(b,[29.14,-.018,-82.713],-1.539,32.724,11.951,4.991,
                'b4c1ba','6c7e83',6,True)
    _storehouse(b,[51.286,-.018,-115.472],-2.134,19.529,9.264,5.367,
                'd7d5c9','597284',4)
    for i in range(11):
        z=-49.328-i*6.111
        _boat(b,[20.471+.049*(z+90),SEA,z],1.361,i,.329,.885,False)
    for i in range(15):
        x,z=U(-93.552,-77.919),U(-192.42,-87.547)
        b.rod([x,.154,z],[x,1.177,z],.88,'8c8d8b',GRANITE,m=8,cap=True)
        b.rod([x,1.162,z],[x,1.531,z],.817,'999c92',STONE,m=8,cap=True)
    b.box([-82.319,.32,-188.838],[7.936,1.306,198.37],'8c8b87',STONE)
    for j in range(8):
        _boat(b,[-69.139+.159*j,SEA,-116.914-j*8.391],-1.312,j,.301,.94,False)
    for x,z in [(74.33,-52.271),(89.296,-88.671),(51.657,-26.56)]:
        b.rod([x,-.101,z],[x,7.462,z],.21,'858985',METAL,m=9)
        b.rod([x,7.462,z],[x-1.7,7.862,z],.109,'7c7a74',METAL,m=7)
        b.box([x-1.77,7.827,z],[.738,.167,.621],IVORY,LIT)


def _roadside_sign(b,p,a,kind=0):
    with b.at(p,a):
        b.rod([0,0,0],[0,3.419,0],.042,'997e6c',METAL,m=9,cap=True)
        b.barrier(0,0,.368,.368)
        if kind==0:
            for y in (2.477,3.158):
                b.rod([0,y,.011],[0,y,.079],.324,'b94536',METAL,m=34,cap=True)
                b.rod([0,y,.081],[0,y,.097],.268,'eadfcb' if y>3. else '446189',METAL,m=36,cap=True)
            b.box([0,2.477,.109],[.591,.061,.033],'b94536',METAL,a=rz(-.889))
            b.label([0,3.166,.108],.426,.284,'30','21394e',ts='sans')
        elif kind==1:
            # Convex mirror, hood and two-colour warning panel.
            b.rod([0,2.944,.037],[0,2.944,.175],.478,'ca6e36',METAL,m=32,cap=True)
            b.ellipsoid([0,2.944,.166],[.435,.435,.091],'acc0bd',MIRROR,24,12)
            b.box([0,1.984,.105],[.166,.718,.051],'f2efd5',METAL)
            b.label([0,1.967,.137],.105,.424,'注意',CINNABAR,vertical=True)
        else:
            b.box([0,2.96,.018],[1.397,.736,.088],'506b86',METAL)
            b.label([0,3.057,.078],1.207,.279,'金沢港',IVORY,ts='sans')
            b.label([0,2.799,.077],1.104,.102,'KANAZAWA PORT',IVORY,ts='sans')


def _harbour_fittings(b):
    _roadside_sign(b,[-87.795,WEST,83.169],2.907)
    _roadside_sign(b,[74.367,0,103.951],-.332,1)
    _roadside_sign(b,[122.133,EAST,11.859],1.573,2)
    _roadside_sign(b,[145.289,EAST,10.882],-.871,1)
    _roadside_sign(b,[209.561,EAST,-18.369],.351)
    _roadside_sign(b,[69.131,0,88.021],-.481,1)
    # Cable tray, weathered joints and blue enamel reflectors along the
    # concrete outer face, set clear of the actual footway.
    for s in TWO:
        for x in [-61.594,64.726]:
            with b.at(_bridge_p(x,s*6.243,.533),pi if s>0 else 0):
                b.box(O,[2.196,.449,.051],'3c899d',METAL,bevel=.016)
                b.label([0,.037,.032],1.872,.207,'大野川',IVORY,ts='sans')
                b.label([0,-.132,.033],1.425,.068,'ONO RIVER',IVORY,ts='sans')
        for x in np.arange(-85,90,15.):
            with b.at(_bridge_p(x,s*6.199,.446),pi if s>0 else 0):
                b.box(O,[.079,.146,.049],'f1cf78',GLAZE)
    # Partially rust-coloured breakwater guard with a narrow planted return
    # near the acoustic screen. The rail faces the road.
    p,q=V(209.673,EAST,-41),V(211.465,EAST,-35.506)
    _port_rail(b,p,q)
    for t in np.linspace(.05,.935,8):
        a=p*(1-t)+q*t
        b.box(a+[.007,.601,.078],[.036,.041,.908],'ad704e',METAL,a=.317)
    _wireline(b,[[149.564,EAST,-14.736],[168.501,EAST,-21.448],[187.152,EAST,-28.556]],
              side=1,thin=True)
    for j in range(19):
        x=148.718+j*2.238
        z=-17.799-(x-148.718)*.351
        hedge(b,[x,EAST+.173,z],[1.806,.618,1.444],choose(['587c42','78853a','467445']),.527)
        if j%4==0:bush_tree(b,[x,EAST-.095,z-1.478],U(3.887,5.436),quality=.477)
    # Dry stacked compacted concrete blocks and shore grass at the hillside.
    for i in range(18):
        x,z=-82.89+.021*i,20.119+3.946*i
        b.box([x,5.236,z],[.194,.375,3.935],'817e72',GRANITE,bevel=.011)
        if i%2:
            b.box([x+.031,5.413,z],[.315,.119,.466],'aba59b',STONE)
    for i in range(44):
        z=U(16.813,106.119)
        x=-62.741+max(z-69.,0)*.16
        hedge(b,[x,.417,z],[1.469,.746,1.82],choose(['698337','6a8c46','658337']),.391)
        grass(b,[x+1.133,0,z],(.758,.817),31,choose(['839449','728445','809345']),.333)
    # A fence with repeated white posts at the base of the lighthouse hill.
    b.barrier(-82.831,88.615,1.134,12.139)
    for i in range(14):
        z=83.138+i*.842
        b.box([-83.136,WEST+.324,z],[.179,.731,.217],'b7b1a2' if i%3 else '777069',GRANITE)
        if i:
            b.rod([-83.136,WEST+.531,z-.85],[-83.136,WEST+.531,z],.034,'645245',METAL,m=6)
    # Densify the small detached outbuilding and parked inventory on
    # the far apron behind the town houses.
    _storehouse(b,[54.21,0,196.035],-1.382,12.364,21.189,4.729,'cfc3ab','657075',3)
    for i in range(24):
        x=53.554+i*.329
        z=196.593+i*1.616
        b.box([x,0,z],[.151,.611,1.58],'9f9892',GRANITE,a=.177)
    for z in np.arange(201,291,9.793):
        x=48.314+(z-194)*.159
        b.rod([x,.076,z],[x,.316,z],.127,IRON,METAL,m=8)
        b.rod([x,.316,z-.147],[x,.316,z+.147],.069,IRON,METAL,m=8)


def ohno():
    b=location('ohno','大野港・大野大橋',
               _deckpose(5.349,5.76,[-17.31,3.827,102.356]),fov=53,
               shadow=[0,6.4,34.917],mist=.00243,ambient=(1.047,1.011,.957),far=629)
    _port_water(b,'ohno',SEA,-.192,664,'a6a389')
    # In the near and middle ground every building and vessel has its own
    # model. The GSI skyline fills the built-up continuation to the south.
    protected=Polygon([(-226,-55),(-112,-41),(2,-117),(95,-196),(175,-211),
                       (245,71),(129,138),(116,187),(37,193),(-79,149),(-182,177)])
    backdrop(_PortHorizon(b),'area_ohno',protected,548,True,-.12)
    _bridge(b)
    _seafront(b)
    _harbour_street(b)
    _westbank(b)
    _mooring(b)
    _port_detail(b)
    _harbour_fittings(b)
    points(b,
        tower=_deckpose(-59.276,5.224,[-102.778,12.645,93.476]),
        bridge=_deckpose(1.884,5.412,[-63.073,8.955,15.748]),
        east=_deckpose(25.648,5.465,[32.867,1.24,57.663]),
        seaward=_deckpose(-5.426,-5.565,[-15.438,3.59,-68.232]),
        footpath=_aim([210.693,EAST,12.266],[195.241,EAST+1.451,-14.267]),
        walkback=_aim([205.547,EAST,-4.99],[214.083,EAST+1.52,18.399]),
        port=_aim([203.836,EAST,-33.768],[245.,4.624,-46.937]),
        corner=_aim([195.311,EAST,-22.671],[171.827,EAST+1.627,-9.624]),
        slope=_aim([124.372,1.784,44.827],[91.763,2.586,97.911]),
        quay=_aim([35.117,0,71.239],[30.274,.941,92.247]),
        boat=_aim([35.098,0,120.887],[29.282,-.613,124.707]),
        lane=_aim([77.343,0,113.493],[80.842,1.981,137.947]),
        backstreet=_aim([86.293,0,163.439],[78.332,1.336,111.671]),
        lighthouse=_aim([-92.339,WEST,76.878],[-111.509,15.789,109.49]))
    cross=[[float(x),_bz(x)+4.531]for x in np.linspace(-144.,144.,97)]
    across=[[5.349,BRZ+5.76],[5.349,BRZ+4.531]]+cross[50:]
    road=[[144.933,-2.139],[144.562,5.523],[139.984,12.672],
          [132.148,14.061],[124.372,15.063],[124.372,73.965],
          [106.328,78.307],[92.614,89.608],[78.323,86.881],[69.87,83.97]]
    lane=[[77.2,112.8],[81.5,132.3],[86.4,165.0]]
    dock=[[49.653,89.821],[37.094,91.845],[36.6,109.68],[41.08,147.55]]
    coast=[[144.623,-3.856],[148.719,-7.633],[203.85,-27.58],[215.913,9.329],[210.693,12.266]]
    upland=[[-144.703,16.841],[-151.622,15.977],[-135.257,34.586],
            [-113.71,61.451],[-96.653,71.97],[-92.339,76.878]]
    b.metadata['routes']=[
        [WEST,cross,EAST],[EAST,cross[::-1],WEST],
        [_by(5.349),across+road+lane,0],
        [EAST,[cross[-1]]+road+dock,0],
        [0,(road+dock)[::-1]+[cross[-1]],EAST],
        [EAST,[cross[-1]]+coast,EAST],
        [WEST,[cross[0]]+upland,WEST]]
    b.metadata['sounds']={'wild':.073}
    return b
