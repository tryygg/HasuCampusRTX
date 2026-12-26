"""犀川大橋 · 犀星のみち

Reconstruction of a representative downtown reach. The 105 #42 itinerary
confirms the river but does not fix the television camera's precise position.
GSI water line / streets and building footprints, interpreted embankments and
architecture. All mesh data and props are built here in the local +Y frame.
+X towards Katamachi, +Z upriver towards Sakurabashi, lower paths at y=0.

Bridge dimensions:
https://www.hrr.mlit.go.jp/kanazawa/road/saigawa/about/
https://www.zenken.com/hinkaku/kousin/kousin_tekisuto/h30/01_sapporo/%E3%80%8701_H30.pdf#page=52
https://www.jbec.or.jp/photoarchives/17_saigawaohashi/
Walking route:
https://www.hot-ishikawa.jp/spot/detail_5451.html
"""
from gardens import *
from ohno import _aim, _stand

S_DECK = 4.576
S_WATER = -1.073
S_HALF = 62.308 / 2
S_TRUSS = 6.096  # ten equal panels between the bearings, 60.960 metres
S_RIB = 6.625
S_ROAD = 6.165
S_PLAZA = 10.8345
S_LAMP = 'ffe7b5'
S_SILVER = '97aeb0'
S_INK = '43535c'
S_DARK = '49595e'
S_LOWER = '357f83'
S_UPPER = 'bbdcd9'
S_BRONZE = 'a5885c'


def _enamel(y):
    # The blue-green repaint is graded by height in the manner of Kaga Yuzen.
    # Retain separate coats on the lower portions of the portal end posts.
    lo = np.clip((y+.26)/4.68,0,1)
    hi = np.clip((y-4.41)/1.86,0,1)
    return col(col(S_LOWER,'80bdbc',lo),S_UPPER,hi)


def _sw(x):
    """Wave-shaped bays in the widened footways."""
    u = (x + S_HALF) / S_HALF
    return S_PLAZA + sin(pi*u)**4


def _rivets(b,centres,axis,radius,paint,sides=6):
    """Procedural domed fasteners belonging to the painted steel underneath."""
    pts = A(centres).reshape(-1,3)
    if len(pts)==0:
        return
    normal = norm(A(axis))
    u = norm(np.cross(Z if abs(normal[2])<.95 else Y, normal))
    v = np.cross(normal,u)
    angles = np.arange(sides)*tau/sides
    ring = np.outer(np.cos(angles),u)+np.outer(np.sin(angles),v)
    p = np.vstack((normal*.79,ring-.014*normal))
    n = np.vstack((normal,ring*.886+normal*.463))
    j = np.arange(sides)
    tri = np.stack((j*0,1+j,1+(j+1)%sides),1)
    indices = tri[None]+(sides+1)*np.arange(len(pts))[:,None,None]
    b.add(pts[:,None]+p[None]*radius,indices,paint,METAL,np.tile(n,(len(pts),1)))


def _height(i):
    # Read off the side elevation relative to the roadway, centreline of steel.
    return (8.254,8.142,7.816,7.216,5.932)[abs(i)]


def _plate(b,pts,thickness,paint,k=METAL):
    """A thin forged plate in the current XY plane."""
    with b.at(O,rx(-pi*.5)):
        b.slab(Polygon([(x,y) for x,y in pts]),-.5*thickness,.5*thickness,paint,k)
        p,f=tria(Polygon(pts))
        b.add(np.column_stack([p[:,0],np.full(len(p),-.5*thickness),p[:,1]]),
              f,paint,k,-Y,uv=p)


def _ih(b,p,q,w,h,paint,axis=Y,flange=.042,night=False):
    delta=norm(A(q)-p)
    y=norm(A(axis)-delta*np.dot(delta,axis))
    b.beam(p,q,w*.172,h-.021,C(paint)*.842,METAL,up=y)
    for d in TWO:
        t=y*(d*(h-flange)*.5)
        b.beam(p+t,q+t,w,flange,paint,METAL,up=y)
    if night:
        b.beam(p-.5*h*y,q-.5*h*y,w*.27,.021,'fff4d7',LIT,up=y)


def _laced(b,start,finish,width,depth,kind):
    """Paired angles, lattice web, riveted splice plates and gussets.

    In this local frame Y follows the rolled section and +Z faces the walk.
    Top and bottom chords are addressed separately.
    """
    a=V(*start); h=np.linalg.norm(A(finish)-a)
    with b.at(a,localaxes((A(finish)-a)/h,Z)):
        heavy=kind=='end'
        vert=kind=='vertical'
        w,d=width*.5,depth*.5
        q=.091 if vert else .114
        # Sections join precisely at each change in enamel.
        knots=np.linspace(0,h,6 if heavy else 8)
        for y,y2 in zip(knots,knots[1:]):
            t=(y+y2)*.5
            enamel=_enamel(start[1]+t/h*(finish[1]-start[1]))
            length=y2-y
            for i in TWO:
                if heavy:
                    b.box([i*(w-.018),t,0],[.036,length,depth],enamel,METAL)
                    _rivets(b,[[i*(w+.001),v,k*(d-.063)] for k in TWO for v in np.arange(y+.084,y2-.02,.165)],
                            i*X,.023,enamel*.82)
                for j in TWO:
                    b.box([i*(w-q*.5),t,j*(d-.016)],[q,length,.032],enamel,METAL)
                    b.box([i*(w-.028),t,j*(d-q*.52)],[.033,length,q],enamel*.922,METAL)
            if heavy:
                for j in TWO:
                    b.box([0,t,j*(d-.039)],[width-.158,length,.023],enamel*.968,METAL)
            # Prominent heads on the flanges, separated from the underside plane.
            _rivets(b,[[i*(w-q*.51),u,d+.002] for i in TWO for u in np.arange(y+.076,y2-.017,.192)],
                    Z,.021,enamel*.75)
        # Open zig-zag web instead of a solid square tube.
        if not heavy:
            for j in TWO:
                n=max(5,round(h/(width*.657)))
                for u in range(n):
                    s1=1 if u%2 else -1
                    p1=V(s1*(w-.048),u*h/n,j*(d-.044))
                    p2=V(-p1[0],(u+1)*h/n,p1[2])
                    paint=_enamel(start[1]+(u+.5)*(finish[1]-start[1])/n)
                    b.beam(p1,p2,.062 if vert else .074,.025,paint,METAL)
            if not vert:
                n=max(6,round(h/(depth*.722)))
                for j in TWO:
                    for u in range(n):
                        s1=1 if u%2 else -1
                        p1=V(j*(w-.056),u*h/n,s1*(d-.055))
                        p2=V(p1[0],(u+1)*h/n,-p1[2])
                        paint=_enamel(start[1]+(u+.5)*(finish[1]-start[1])/n)
                        b.beam(p1,p2,.052,.024,paint*.956,METAL,up=X)
            else:
                for y in np.arange(.5,h-.27,.96):
                    b.box([0,y,0],[width-.044,.068,depth-.062],_enamel(y)*.85,METAL)
        # Foot, portal stiffeners, and terminal splice bands.
        for h0,dh in ([(.314,.512),(h*.48,.132),(h-.414,.645)] if heavy else
                      [(.264,.302),(h-.312,.411)]+([(h*.605,.383)] if vert else [])):
            for j in TWO:
                paint=_enamel(start[1]+min(1,h0/h)*(finish[1]-start[1]))
                b.box([0,h0,j*(d+.02)],[width+.048,dh,.045],paint,METAL)
                _rivets(b,[[u,h0+v*dh*.309,j*(d+.044)]for v in TWO
                    for u in np.linspace(-w+.035,w-.035,max(3,round(width/.134)))],j*Z,.021,paint*.826)


def _lantern(b,p,shade=S_SILVER,diam=.632):
    """Six tapered frosted panes, rim, drip edge and cast finial."""
    with b.at(p):
        r=diam*.5
        b.lathe(O,[(0,.049),(.041,.092),(.076,.081),(.102,r*.617),(.137,r*.64)],shade,METAL,12)
        b.lathe(O,[(.132,r*.571),(.53,r*.974),(.538,.01)],S_LAMP,LIT,6)
        for t in np.arange(6)*tau/6:
            dr=V(cos(t),0,sin(t))
            b.rod(dr*r*.601+Y*.111,dr*r*.994+Y*.533,.015,shade,METAL,m=6)
        b.lathe(O,[(.519,r*.94),(.54,r*1.066),(.571,r*1.092),(.599,r),(.677,r*.345),
                   (.686,r*.29),(.739,r*.187),(.748,.02),(.851,.008)],shade,METAL,6)
        b.ring([0,.644,0],.124,.013,C(shade)*.722,METAL,m=12,minor=4)
        # Light should reach the pavement 3.5–4.1 m below the bottom cap.
        b.light([0,.328,0],8.26,'ffce84',1.057)


def _swan(b,x):
    """Cast scroll under the retro footway lamps."""
    with b.at([x,3.107,.26]):
        b.box([0,0,0],[.144,.488,.115],'6b999d',METAL)
        b.box([0,.06,.407],[.076,.069,.901],'689796',METAL)
        t=np.linspace(-.23,pi*1.916,23)
        for scale,u,v in [(1,.585,-.139),(.56,.248,-.272)]:
            r=.215*scale*np.linspace(1,.356,len(t))
            stem=np.stack([np.zeros(len(t)),v+r*np.sin(t),u+r*np.cos(t)],1)
            b.tube(stem,.018,'709997',METAL,m=6)
        b.tube([[0,-.298,.016],[0,-.304,.129],[0,-.101,.413],[0,.05,.79]],.027,
                '6a9993',METAL,m=7,fac=4)
        _lantern(b,[0,.071,.803],'779da1',.636)


def _cornice(b,side):
    """Portal plaque, lattice crown, scrolls and overhead wash lights."""
    x=side*4*S_TRUSS
    y=_height(4)
    with b.at([x,y,0],side*pi*.5):
        for h in [0,.581,.905]:
            b.box([0,h,.076],[13.73,.032,.041],'759a98',METAL)
        for u in np.linspace(-6.776,6.776,47):
            b.box([u,.439,.079],[.021,.93,.026],'779c9a',METAL)
        for u in np.linspace(-6.776,6.776,13):
            b.ring([u,.677,.114],.17,.016,'729795',METAL,m=18,minor=5,ori=rx(pi*.5))
            b.ring([u,.677,.12],.103,.011,'6f9295',METAL,m=12,minor=5,ori=rx(pi*.5))
        for d in TWO:
            with b.at([d*6.662,0,0]):
                for x0 in TWO:
                    b.box([x0*.218,.503,.133],[.034,1.046,.033],'729693',METAL)
                    b.box([x0*.218,1.017,.001],[.029,.029,.333],'719291',METAL)
                b.box([0,1.017,.133],[.47,.036,.034],'779b98',METAL)
                b.box([0,.412,.148],[.47,.038,.045],'729795',METAL)
        # 2.13 x 1.34 m house-shaped cartouche. Hammered diamond border.
        for span,h,depth,th,c,k in [
                (1.065,.67,.168,.155,'719598',METAL),
                (1.024,.621,.255,.049,'abcac5',METAL),
                (.891,.467,.286,.026,'895b2e',BRASS),
                (.868,.444,.307,.017,'e2b45c',BRASS),
                (.761,.341,.329,.027,'a0c3be',METAL)]:
            rim=[(-span,-h),(span,-h),(span,h-.126),(0,h),(-span,h-.126)]
            with b.at([0,.564,depth]):
                _plate(b,rim,th,c,k)
        ring=A([[-.808,.166],[.808,.166],[.808,.837],[0,.963],[-.808,.837],[-.808,.166]])
        for u,v in zip(ring,ring[1:]):
            n=round(np.linalg.norm(v-u)/.107)
            left=norm(V(u[1]-v[1],v[0]-u[0],0))*.05
            for j in range(n):
                start=V(*(u+(v-u)*j/n),.336)
                end=V(*(u+(v-u)*(j+1)/n),.336)
                mid=.5*(start+end)+.043*Z
                b.add([start-left,start+left,end+left,end-left,mid],[[0,4,1],[1,4,2],[2,4,3],[3,4,0]],
                      'f0c971',BRASS)
        b.label([0,.526,.355],1.436,.442,'橋大川犀','214a50',ts='brush')
        b.tube([[0,.86,.048],[0,1.598,.048],[0,1.621,.273],[0,1.604,.688],[0,1.483,.709]],
                .033,'799b9d',METAL,m=8,fac=5)
        for j in range(3):
            b.ring([0,1.481,.134+.149*j],.068,.013,'709995',METAL,m=16,minor=4,ori=rot(pi*.5) @ rx(pi*.5))
        b.lathe([0,1.383,.702],[(0,.159),(.035,.157),(.056,.119),(.084,.108),(.144,.065)],'657d7f',METAL,16)
        b.ellipsoid([0,1.297,.701],[.146,.143,.146],'f4f2de',LIT)
        b.light([0,1.125,.711],2.41,'ffcf86',.702)


def _end_frame(b,side):
    """Rolled double-web crosspiece lies in the plane of the inclined posts."""
    h=_height(4)
    x=side*4*S_TRUSS
    with b.at([x,h,0],rot(side*pi*.5) @ rx(-.689)):
        for j in TWO:
            z=j*.265
            for u in [.032,-1.046]:
                b.box([0,u,z],[13.438,.109,.109],'b5d9d6',METAL)
            for i in range(8):
                x0=-6.606+i*1.6515
                for sign in TWO:
                    p=[x0,-.503+sign*.523,z]
                    q=[x0+1.6515,-.503-sign*.523,z]
                    b.beam(p,q,.108,.084,'b8dad7',METAL)
                with b.at([x0+.8258,-.503,z+j*.065]):
                    _plate(b,[(-.213,-.044),(-.08,-.14),(.08,-.14),(.213,-.044),(.213,.044),
                              (.08,.14),(-.08,.14),(-.213,.044)],.032,'bededa')
                    _rivets(b,[[u,v,j*.021] for u in [-.089,0,.089] for v in [-.068,.068]],Z*j,.023,'81aaae')
            for i in range(9):
                x0=-6.606+i*1.6515
                for k in TWO:
                    y=-.502+.522*k
                    pts=[(-.314,.064*k),(.314,.064*k),(.195,-.174*k),(.088,-.255*k),
                         (-.088,-.255*k),(-.195,-.174*k)]
                    with b.at([x0,y,z+.085*j]):
                        _plate(b,pts,.036,'beddda')
                        _rivets(b,[[u,-k*.044,.023*j] for u in [-.192,-.093,0,.093,.192]],Z*j,.023,'86b3b2')
        for y in [0,-1.024]:
            for i in range(33):
                x0=-6.6+i*.4
                b.beam([x0,y,(-1)**i*.269],[x0+.4,y,(-1)**(i+1)*.269],.068,.05,'a1ccca',METAL,up=Y)
        for v in TWO:
            t=np.linspace(0,pi/2,16)
            arc=np.stack([v*(5.193+1.22*np.cos(t)),-2.336+1.24*np.sin(t),t*0],1)
            b.tube(arc,.098,'92bfbd',METAL,m=8)
            b.grid([arc-.243*Z,arc+.243*Z],'a9d0cd',METAL)
            for j in TWO:
                b.grid([arc+j*.244*Z,np.tile(V(v*6.45,-1.054,.244*j),(16,1))],'aececa',METAL,n=j*Z)
                _rivets(b,arc+[v*.021,.048,j*.256],j*Z,.021,'87aaac')
    _cornice(b,side)


def _framing(b):
    """The 1924 ten-panel lower-deck, curved chord Warren truss."""
    for side in TWO:
        with b.at([0,S_DECK,side*S_RIB],0 if side==1 else pi):
            for i in range(-4,5):
                x=i*S_TRUSS
                y=_height(i)
                _laced(b,[x,.117,0],[x,y,0],.276,.361,'vertical')
                b.box([x,.073,0],[.652,.132,.618],'668a8e',METAL,bevel=.024)
                b.box([x,.148,0],[.565,.044,.561],'789ea0',METAL)
                _rivets(b,[[x+u,.173,z] for z in [-.228,.228] for u in [-.208,0,.208]],Y,.032,'436975')
                b.box([x,y-.422,0],[.49,.504,.422],'abd0ce',METAL)
                if i%2:
                    _swan(b,x)
                    for j in TWO:
                        foot=V(x+j*.302,.129,0)
                        top=V(x+j*(S_TRUSS-.37),_height(i+j)-.235,0)
                        _laced(b,foot,top,.414,.437,'diagonal')
                        b.box([x+j*.527,.071,0],[.694,.132,.613],'5e888c',METAL)
                        with b.at([x+j*.612,.146,.245]):
                            _plate(b,[(-.357,0),(.357,0),(.288+j*.279,.537),(-.288+j*.279,.537)],
                                   .047,'47898b')
                        _rivets(b,[[x+j*.61+u,.141,z]for z in [-.252,.252]for u in [-.184,0,.184]],Y,.031,'436975')
                if i<4:
                    nxt=V(x+S_TRUSS,_height(i+1),0)
                    section=V(x,y,0)
                    _ih(b,section,nxt,.637,.482,'b4d6d2',flange=.075)
                    for d in TWO:
                        r0=section+d*.249*Z
                        r1=nxt+d*.249*Z
                        b.beam(r0,r1,.419,.047,'add1cc',METAL)
                        _rivets(b,[p+d*.024*Z+v*Y for p in np.linspace(r0,r1,27)[:-1]for v in [-.145,.145]],
                                d*Z,.023,'82aaa8')
            for s in TWO:
                x0=s*(5*S_TRUSS-.897)
                x1=s*(4*S_TRUSS)
                _laced(b,[x0-.163*s,.133,0],[x1,_height(4)+.068,0],.652,.684,'end')
                b.box([x0,.063,0],[1.43,.106,1.166],'42575f',METAL)
                b.box([x0,.116,0],[1.53,.063,1.246],'748791',METAL,bevel=.014)
                _rivets(b,[[x0+u,.148,j*.559]for u in np.linspace(-.663,.663,9)for j in TWO],Y,.031,'4a616b')
                b.box([s*(5*S_TRUSS-1.465),1.319,.363],[.455,.144,.034],'5d9a9a',METAL)
                b.label([s*(5*S_TRUSS-1.465),1.319,.386],.421,.095,'大正十三年','375763')
    with b.at([0,S_DECK,0]):
        for side in TWO:
            _end_frame(b,side)
        # Overhead cross frames and the longitudinal roof wind bracing.
        for i in range(-4,5):
            x=i*S_TRUSS
            hi=_height(i)
            if abs(i)<4:
                y=4.553
                _ih(b,V(x,y,-S_RIB),V(x,y,S_RIB),.238,.218,'a5c8c4',night=True)
                _ih(b,V(x,hi,-S_RIB),V(x,hi,S_RIB),.222,.167,'b9d9d2')
                for j in range(5):
                    z=(j-2)*S_RIB*.5
                    _ih(b,V(x,y,z),V(x,hi,z),.126,.164,'abcdce',axis=X,flange=.031)
                    b.box([x,y+.145,z],[.202,.376,.271],'aacdc9',METAL)
                    if j<4:
                        for v in TWO:
                            p=V(x+.028*v,y,z if v<0 else z+S_RIB*.5)
                            q=V(x+.028*v,hi,z+S_RIB*.5 if v<0 else z)
                            b.beam(p,q,.099,.067,'b2d0cc',METAL,up=X)
                            b.box([x,hi-.188,z],[.182,.427,.369],'b8d6cf',METAL)
                        b.box([x,(hi+y)*.5,z+S_RIB*.25],[.139,.257,.254],'a1c6c3',METAL)
                for s in TWO:
                    t=np.linspace(0,pi*.5,17)
                    arc=np.stack([t*0+x,2.95+1.501*np.sin(t),s*(4.925+1.54*np.cos(t))],1)
                    b.grid([arc-.092*X,arc+.092*X],'a0c2bb',METAL)
                    b.tube(arc,.05,'a3c5bf',METAL,m=6)
                    with b.at([x,0,s*S_RIB]):
                        b.box([0,y-.156,0],[.383,.727,.503],'88b6b5',METAL)
                        b.box([0,y-.844,-s*.407],[.173,.235,.542],'779f9d',METAL)
                b.light([x,4.18,.078],8.4,'fff0c4',.491)
            if i==4:
                continue
            for d in TWO:
                p=V(x,hi-.129+.062*d,S_RIB*d)
                q=V(x+S_TRUSS,_height(i+1)-.129+.062*d,-S_RIB*d)
                _ih(b,p,q,.113,.102,'b0d1cf',flange=.024)
                for z in [-3.27,0,3.27]:
                    p=V(x,hi-.246,z)
                    q=V(x+S_TRUSS,_height(i+1)-.246,z)
                    if d==1:
                        b.beam(p,q,.085,.113,'93b9bc',METAL,up=Y)
            b.box([x+S_TRUSS*.5,(hi+_height(i+1))*.5-.118,0],[.464,.254,.589],'a9cfce',METAL)


def _pavement(b):
    """Flush granite inlay field with a single UV chart on the whole wave."""
    cols,rows=116,11
    u=np.linspace(-S_HALF,S_HALF,cols+1)
    zl=np.array([_sw(x) for x in u])
    y=S_DECK
    paving=[]
    colors=[]
    uv=[]
    for i in range(cols):
        left,right=u[i:i+2]
        for j in range(rows):
            z0=S_ROAD+.411*j
            z1=S_ROAD+.411*(j+1)
            # The outer course is cut to the variable-radius kerb.
            if j==rows-1:
                p=[[left,y,z0],[right,y,z0],[left,y,zl[i]],[right,y,zl[i+1]]]
                paving.append(p)
                uv.extend([[(x+S_HALF)*cols/(2*S_HALF),(z-S_ROAD)/.411] for x,_,z in p])
                colors.extend([C('bd9f8f')*U(.975,1.025)]*4)
            else:
                p=[[left,y,z0],[right,y,z0],[left,y,z1],[right,y,z1]]
                paving.append(p)
                uv.extend([[i,j],[i+1,j],[i,j+1],[i+1,j+1]])
                blue=(j%2==0 and (i+2*(j//2))%4==1)
                paint='929ea0' if blue else ('b9927c' if j%2 else 'c29780')
                colors.extend([C(paint)*U(.974,1.033)]*4)
    faces=A([[[0,2,1],[1,2,3]]])+np.arange(len(paving))[:,None,None]*4
    b.add(paving,faces,colors,FLAGSTONE,Y,uv)
    # The continuous top surface is also the walkable extent, inset for railings.
    return Polygon([[-S_HALF,S_ROAD], [S_HALF,S_ROAD]]+
                   [[x,_sw(x)-.371] for x in u[::-1]])


def _bench(b):
    for side in TWO:
        x=.753*side
        b.box([x,.224,0],[.221,.411,.466],'837a71',GRANITE,bevel=.024)
        b.box([x,.414,0],[.283,.051,.493],'6c665f',METAL)
        b.box([x,.042,0],[.263,.062,.499],'9b9080',GRANITE)
    for i in range(5):
        z=(i-2)*.094
        b.box([0,.468,z],[2.216,.068,.086],C('ae7750')*U(.953,1.072),WOOD,bevel=.008)
        _rivets(b,[[x,.503,z] for x in [-.742,.742]],Y,.011,'786451')
    for x in [-1.058,0,1.058]:
        b.tube([[x,.387,-.196],[x,.587,-.196],[x,.655,-.126],
                [x,.655,.119],[x,.604,.191],[x,.398,.191]],.025,'64717a',METAL,m=9,fac=4)


def _petunia(b):
    b.box([0,.043,0],[.552,.09,.544],'857f73',GRANITE)
    b.box([0,.269,0],[.622,.461,.622],'e2e0d6',60,bevel=.025)
    b.box([0,.509,0],[.541,.021,.541],'674734',MOSS)
    for sign in TWO:
        b.box([0,.509,.287*sign],[.626,.049,.044],'e4ded4',GRANITE)
        b.box([.287*sign,.509,0],[.044,.049,.626],'e4ded4',GRANITE)
    for j in range(27):
        p=V(U(-.236,.236),.486,U(-.236,.236))
        top=p+V(U(-.047,.047),U(.092,.251),U(-.047,.047))
        b.rod(p,top,.007,'537637',STEM,m=4)
        for k in TWO:
            t=U(0,tau)
            d=V(sin(t),U(.05,.32),cos(t))*.087
            start=(top+p)*.5
            q=start+d*.538
            x=norm(np.cross(d,Y))*.038
            b.grid([[start,q+x,start+d],[start+Y*.008,q-x,start+d+Y*.006]],
                   choose(['506930','728a31','496827']),BUSH,n=Y)
        c=choose(['fcdfdc','c44465','f6ecbd','e7936d','fedcb5'])
        for k in range(5):
            u=tau*k/5
            b.ellipsoid(top+V(cos(u),.15,sin(u))*.024,[.021,.012,.019],c,BLOOM,m=5,n=2)
        b.ellipsoid(top+Y*.009,[.011,.01,.011],'e2c05b',BLOOM,m=6,n=3)


def _bay_rail(b):
    """Slim square bent rails and vertical bars, mirroring a timber lattice."""
    u=np.linspace(-S_HALF,S_HALF,49)
    for i,(x0,x1) in enumerate(zip(u,u[1:])):
        a=V(x0,0,_sw(x0)-.123)
        d=V(x1,0,_sw(x1)-.123)
        for h,width,depth,c,k in [(.084,.17,.217,'a7a7a3',GRANITE),(.206,.043,.067,'a3b9bd',METAL),
                                  (1.124,.061,.084,'96aaae',METAL),(1.181,.066,.103,'9ebabd',METAL),
                                  (1.087,.017,.045,'ffeed0',LIT)]:
            b.beam(a+Y*h,d+Y*h,width,depth,c,k,up=Z)
        b.box(a+Y*.602,[.078,1.178,.096],'8aa8af',METAL)
        b.box(a+Y*1.201,[.089,.038,.112],'99b2b4',METAL)
        b.box(a+Y*.159,[.132,.086,.167],'8e9b9d',METAL)
        for p in np.linspace(a,d,12)[1:-1]:
            b.box(p+Y*.656,[.027,.879,.044],S_SILVER,METAL)
        if i%6==1:
            with _stand(b,a,d):
                b.box([0,.687,-.044],[.51,.353,.035],'56717a',METAL,bevel=.016)
                b.label([0,.714,-.066],.402,.087,'犀川大橋','d7e9da',pi)
                b.label([0,.617,-.066],.412,.046,'SAIGAWA OHASHI','e4daa3',pi,ts='sans')
    b.box(d+Y*.585,[.087,1.17,.107],'849ca5',METAL)


def _understructure(b):
    # Low approach under the bridge, bearing saddles and four drainage downpipes.
    with b.at([0,S_DECK,0]):
        for i in range(10):
            z=(i-4.5)*1.4223
            _ih(b,V(-S_HALF,-1.124,z),V(S_HALF,-1.124,z),.308,.714,'738f95',flange=.046)
        for side in TWO:
            z=side*S_RIB
            _ih(b,V(-S_HALF,-1.124,z),V(S_HALF,-1.124,z),.584,1.079,'3e7e83',flange=.091)
            for j in range(6):
                x0=-S_HALF+j*2.0*S_HALF/6
                b.rod([x0,-.918,z+.527*side],[x0+2*S_HALF/6,-.918,z+.527*side],.128,'7a8887',m=10)
                b.rod([x0,-.918,z+.527*side],[x0+.122,-.918,z+.527*side],.171,'4e6268',m=12)
        for i in range(-10,11):
            x=i*S_TRUSS*.5
            _ih(b,V(x,-1.365,-S_RIB),V(x,-1.365,S_RIB),.361,.693,'627c82')
            for j in TWO:
                z=_sw(x)
                p=V(x,-1.431,j*6.853);q=V(x,-.517,j*(z-.22))
                _ih(b,p,q,.166,.238,'70a3a4')
                _ih(b,p+[0,.994,0],q+Y*.027,.144,.162,'609093')
                b.box([x,-.983,j*6.871],[.256,1.051,.191],'769597',METAL)
                b.box([x,-.574,j*(z-.394)],[.341,.268,.309],'639292',METAL)
            if i<10:
                for k in range(5):
                    z0=(k-2)*2.563
                    for j in TWO:
                        b.beam([x,-1.704,z0-j*1.259],[x+3.048,-1.704,z0+j*1.259],
                               .061,.056,'58747c',METAL,up=Y)
    for side in TWO:
        x=side*(S_HALF-.469)
        b.box([x,.865,0],[.935,4.432,21.631],'837c76',GRANITE)
        b.box([x,2.267,0],[1.187,.387,21.674],'aca8a3',GRANITE)
        b.box([x,2.526,0],[1.063,.122,21.438],'b3afac',GRANITE)
        for i in range(11):
            z=(i-5)*1.403
            for h,w,d,c in [(2.602,.942,.884,'576978'),(2.728,.691,.656,'495a62'),
                            (2.84,.88,.87,'6c7c7d')]:
                b.box([x,h,z],[w,.134,d],c,METAL)
        for j in TWO:
            z=j*9.705
            b.tube([[x,4.317,z],[x,3.543,z],[x-side*.813,3.216,z],
                    [x-side*.828,.366,z],[x-side*.924,.214,z]],.116,'9e9c8b',METAL,m=12,fac=3)
            for y in [.786,1.849,2.824]:
                b.rod([x-side*.802,y,z],[x-side*.802,y+.091,z],.143,'645b56',METAL,m=12)
        for j in [-4.11,4.11]:
            b.box([x-.883*side,2.246,j],[.385,.235,.621],S_DARK,METAL)
            b.box([x-1.078*side,2.206,j],[.029,.131,.523],'ffe7c6',LIT)
    b.metadata['lowRoofs']=[[0,0,2*S_HALF,2*S_PLAZA,0,2.84]]
    for j in TWO:
        for side in TWO:
            x=j*S_HALF*.5
            b.metadata['lowRoofs'].append([x,side*11.183,13.52,.745,0,2.84])


def _deck(b):
    # The two heights remain independent where the lower river paths pass below.
    span=S_HALF*2
    b.box([0,S_DECK-.436,0],[span,.62,S_ROAD*2],'6a6664',GRAVEL)
    _understructure(b)
    _framing(b)
    street=[]
    avoid=[]
    for side in TWO:
        with b.at([0,S_DECK,0],0 if side==1 else pi):
            pathpts=[[x,_sw(x)] for x in np.linspace(-S_HALF,S_HALF,117)]
            sidepath=Polygon([[-S_HALF,S_ROAD],[S_HALF,S_ROAD]]+pathpts[::-1])
            b.slab(sidepath,-.441,-.006,'777976',GRANITE)
            with b.at(O,rx(pi)):
                b.polygon(Polygon([(x,-z)for x,z in sidepath.exterior.coords]),.445,'78a3a6',METAL)
            _bay_rail(b)
            for (x0,z0),(x1,z1) in zip(pathpts,pathpts[1:]):
                for h,w,t,c,k in [(-.179,.348,.054,'7eb1b0',METAL),(-.412,.14,.099,'4f8b93',METAL),
                                  (-.044,.054,.085,'a2b8b7',METAL),(-.358,.021,.077,'ffeecc',LIT)]:
                    b.beam([x0,h,z0],[x1,h,z1],w,t,c,k)
            b.box([0,.044,S_ROAD+.078],[span,.111,.172],'b3ada5',GRANITE)
            for x in np.arange(-S_HALF+.434,S_HALF-.081,.927):
                b.box([x,.046,S_ROAD+.086],[.009,.112,.166],'8c8476',GRANITE)
            # The ribbed textured strip is given physical relief.
            b.box([0,.003,8.744],[span,.011,.286],'bd9577',GRANITE)
            for j in range(4):
                b.box([0,.017,8.744+.058*(j-1.5)],[span,.021,.024],'d5af8c',GRANITE)
            for j in TWO:
                x=j*S_HALF*.5
                with b.at([x,0,11.087]):
                    _bench(b)
                avoid.append(rect(x-1.331,side*11.087-.521,x+1.331,side*11.087+.521))
                with b.at([j*30.834,0,6.648]):
                    _petunia(b)
                avoid.append(rect(j*30.834-.534,side*6.648-.511,j*30.834+.534,side*6.648+.511))
            for j in range(-4,5):
                x=j*S_TRUSS
                d=2.465 if j%2 else .565
                avoid.append(rect(x-d,side*S_RIB-.52,x+d,side*S_RIB+.529))
            for j in TWO:
                avoid.append(rect(j*28.709-1.967,side*S_RIB-.649,j*28.709+1.965,side*S_RIB+.639))
            for x in np.arange(-28.846,29.004,5.92):
                b.box([x,-.122,3.023],[3.063,.013,.137],'f6f2dd',PAVING)
            b.box([0,-.121,5.876],[span,.014,.12],'efece0',PAVING)
            # Dark zig-zag expansion joint at each end. The combs share one bed.
            b.box([S_HALF-.15,-.119,0],[.29,.016,12.308],'8e918f',METAL)
            for i in range(93):
                z=-6.109+i*.132
                b.beam([S_HALF-.194,-.11,z],[S_HALF-.102,-.11,z+.066],.023,.013,S_INK,METAL,up=Y)
                b.beam([S_HALF-.102,-.11,z+.066],[S_HALF-.194,-.11,z+.132],.023,.013,S_INK,METAL,up=Y)
        with b.at(O,0 if side==1 else pi):
            top=_pavement(b)
            street.append(Polygon([(x*side,z*side) for x,z in top.exterior.coords]))
    b.box([0,S_DECK-.119,0],[span-.66,.016,.174],'f5f1df',PAVING)
    deck=unary_union(street+[rect(-S_HALF,-S_ROAD,S_HALF,S_ROAD)])
    return deck,avoid


class _Saibank:
    def __init__(self, data, s):
        self.s=s  # +1, right bank (Katamachi)
        area=max((floorplan(poly) for poly in data['water']),key=lambda a:a.area)
        zs=np.arange(-326,489,2)
        edges=[]
        for z in zs:
            q=area.intersection(LineString([[-300,z],[300,z]]))
            parts=[p for p in getattr(q,'geoms',[q]) if p.geom_type=='LineString' and p.length>4]
            edges.append(max(parts,key=lambda p:p.length).bounds[0 if s<0 else 2] if parts else np.nan)
        known=np.isfinite(edges)
        slope=np.interp(zs,zs[known],A(edges)[known])
        # Remove the slivers only a few decimetres wide in the vector shoreline.
        self._river=(zs,(np.convolve(np.pad(slope,2,mode='edge'),[1,3,5,3,1],'valid')/13.))
        # The vector tile records the summer low-flow channel above the weir.
        # Place the edge of the fixed concrete apron using the GSI orthophoto.
        if s>0:
            z,x=self._river
            x[z>=258]=np.interp(z[z>=258],[258,262,266,270,276,286,294,307,326,350,393,450],
                                  [-28.43,-27.75,-26.429,-25.594,-25.021,-24.622,-24.211,
                                   -23.788,-23.733,-26.284,-32.421,-46.625])
        self.stairs=[-20.,20.,96.] if s<0 else [-20.,20.,128.]
        self.limits=(-86,132) if s<0 else (-90,212)
        self.upper=(-51,108) if s<0 else (-58,303)
        if s<0:
            knots=[(-306,-13),(-190,-7),(-141,-12.64),(-104,-14.9),(-67,-18.64),(-48,-22.02),
                   (-32,-25.442),(-21.7,-29.756),(-18.3,-29.756),(-12.15,-S_HALF),(12.15,-S_HALF),
                   (18.3,-35.067),(21.7,-35.067),(38,-39.536),(67,-47.881),(94.3,-57.083),
                   (97.7,-57.083),(131,-71.67),(168,-92.51),(205,-101.48),(255,-109.714),(304,-115)]
        else:
            knots=[(-309,78.43),(-178,71.713),(-151,62.887),(-116,55.843),(-87,47.074),(-69,42.017),
                   (-48,37.724),(-33,32.951),(-21.7,32.527),(-18.3,32.527),(-12.15,S_HALF),
                   (12.15,S_HALF),(18.3,23.446),(21.7,23.446),(37,17.48),(66,10.358),(108,4.814),
                   (126.3,3.129),(129.7,3.129),(148,2.048),(191,-.563),(225,-3.911),
                   (234.2,-4.356),(237.8,-4.356),(257,-4.464),(276,-4.878),
                   (314,-5.614),(346,-8.321),(399,-12.332)]
        self._top=A(knots).T
        self.z=np.unique(np.r_[np.arange(-335,-120,4.),np.arange(-120,245,1.25),np.arange(245,442,4.),
                                self._top[0],198.,200.,212.,229.,234.513,237.487,247.,266.,self.limits,self.upper,-S_PLAZA,S_PLAZA,
                                [z+i for z in self.stairs for i in [-1.487,1.487]]])
    def water(self,z):
        return np.interp(z,*self._river)
    def top(self,z):
        return self.s*np.maximum(self.s*np.interp(z,*self._top),self.s*self.water(z)+10.348)
    def run(self,z):
        original=np.clip((self.s*(self.top(z)-self.water(z))-6.27)*.415,2.104,4.924)
        if self.s<0:return original
        f=np.clip((A(z)-209.)/19.,0,1)
        return original*(1-f)+2.842*f
    def toe(self,z):
        return self.top(z)-self.run(z)*self.s
    def x(self,z,r):
        return self.water(z)+self.s*r
    def lane(self,z,r=3.961):
        return [float(self.x(z,r)),float(z)]
    def crest(self,z,u=1.714):
        return [float(self.top(z)+self.s*u),float(z)]
    def stair(self,z):
        x0=self.top(z)
        width=2.974
        count=27
        length=np.clip((x0-self.water(z))*self.s-5.716,6.413,9.165)
        x1=x0-self.s*length
        return x0,x1,width,count,S_DECK/count,length/count
    def fp(self,z,lo,hi):
        return Polygon(np.vstack([np.column_stack([lo,z]),np.column_stack([hi,z])[::-1]])).buffer(0)
    def crossing(self,z,direction=1):
        way=[self.lane(z),self.crest(z)]
        return way[::direction]
    def section(self,z0,z1,level=0,offset=3.95):
        """Trace a path parallel to the original shoreline, not a chord across it."""
        n=max(2,int(abs(z0-z1)*.56)+1)
        return [(self.lane if level==0 else self.crest)(z,offset) for z in np.linspace(z0,z1,n)]


def _sai_strip(b,z,x1,x2,y1,y2,c,k,steps=1,scale=(1,1),n=Y,ex=0):
    if len(z)<2:return
    u=np.linspace(0,1,steps+1)[None,:]
    x=A(x1)[:,None]*(1-u)+A(x2)[:,None]*u
    y=y1*(1-u)+y2*u+0*x
    w=0*x+A(z)[:,None]
    p=np.stack((x,y,w),2)
    uv=np.stack((x/scale[0],w/scale[1]),2)
    if n is None:
        n=normal_grid(p)
        n=np.where(n[:,:,1:2]<0,-n,n)
    b.grid(p,c,k,uv=uv,n=n,extra=ex)


def _sai_steps(b,bank,z):
    """A real stair cut through the revetment from street to flood terrace."""
    s=bank.s
    x0,x1,width,count,rise,tread=bank.stair(z)
    length=tread*count
    h=S_DECK
    with b.at([x1,0,z],-s*pi*.5):
        world=b.xyz([0,0,-length*.5])
        b.metadata['curves'].append(['stairs',world[0],world[2],width*.5-.225,
                                     length*.5,rise,[tread,rise],-s*pi*.5])
        for i in range(count):
            top=(i+1)*rise
            b.box([0,(top-.061)*.5,-(i+.5)*tread],[width,top+.061,tread+.0002],
                  C('a59884')*U(.973,1.044),GRANITE)
            b.box([0,top-.009,-i*tread-.034],[width,.024,.053],'b5ad9f',GRANITE)
            for j in [.081,.099]:
                b.box([0,top-.001,-i*tread-j],[width,.005,.008],'615b56',SLATE)
        for side in TWO:
            x=side*(width*.5-.056)
            b.barrier(x,.148,.38,.845)
            b.barrier(x,-length-.156,.39,.824)
            b.beam([x,.148,0],[x,h+.148,-length],.169,.229,'afa090',GRANITE,up=Y)
            # The cheek walls meet both the tread tops and the retained soil.
            b.grid([[[x,-.1,0],[x,-.1,-length]],[[x,.146,0],[x,h+.146,-length]]],
                   '87786b',STONE,n=side*X)
            for i in np.linspace(.029,.974,8):
                p=V(x,i*h+.163,-length*i)
                b.rod(p,p+.785*Y,.027,'665954',METAL,m=9)
                b.rod(p-Y*.037,p+.128*Y,.048,'534442',METAL,m=9)
            for c in [.619,.908]:
                p=V(x,c,0)
                q=V(x,h+c,-length)
                b.tube([p+V(0,-.195,.386),p+V(0,0,.302),p,q,q+V(0,0,-.302),q+V(0,-.195,-.376)],
                       .036 if c>.7 else .022,'775a44' if c>.7 else '5a5652',METAL,m=10,fac=1)
            b.box([x,.37,.032],[.157,.786,.134],'857364',GRANITE)
            b.box([x,h+.41,-length-.058],[.167,.856,.156],'97897b',GRANITE)


def _stonework(b,bank):
    """Split-face banks share vertices along all joints, including stair returns."""
    s=bank.s
    h=S_DECK
    slot=1.487
    stairs=bank.stairs+([236.] if s>0 else [])
    spans=list(zip([-335.]+[z+slot for z in stairs],[z-slot for z in stairs]+[441.]))
    for lo,hi in spans:
        # The two approach rails end at the bridge; no full-height barrier over a path.
        z=np.unique(np.r_[lo,bank.z[(bank.z>lo)&(bank.z<hi)],hi])
        top=bank.top(z);toe=bank.toe(z)
        # Hand-set, staggered blocks for the near face. Each row is a continuous
        # wrap on the slope so that neither a crack nor a dark interior is exposed.
        p=[];uv=[];shade=[];colors=[]
        for j in range(11):
            f=j/11.
            f1=(j+1)/11.
            y0=-.121+(h+.121)*f
            y1=-.121+(h+.121)*f1
            x0=top*f+toe*(1-f)
            x1=top*f1+toe*(1-f1)
            for i in range(len(z)-1):
                v=(z[i]+z[i+1])*.5
                paint=col('747468','9c9284',f*.8+.12)*U(.985,1.016)
                a,b0=z[i],z[i+1]
                p.extend([[x0[i],y0,a],[x0[i+1],y0,b0],
                          [x1[i],y1,a],[x1[i+1],y1,b0]])
                u0=a*.998-.5*(j%2);u1=b0*.998-.5*(j%2)
                uv.extend([[u0,j],[u1,j],[u0,j+1],[u1,j+1]])
                colors.extend([paint]*4)
                shade.extend([.978,.978,1,1])
        f=A([[[0,2,1],[1,2,3]]])+4*np.arange(len(p)//4)[:,None,None]
        if s>0:f=f[:,:,::-1]
        b.add(p,f,colors,FLAGSTONE,uv=uv,shade=shade)
        _sai_strip(b,z,top,top-s*.117,h,h-.235,'b5ada1',GRANITE,n=None)
        # Top retaining edge with a pale, weathered capstone and inset course.
        for l,r in zip(z,z[1:]):
            if abs(.5*(l+r))<S_PLAZA or l<-139 or l>267:continue
            p,q=V(bank.top(l),h,l),V(bank.top(r),h,r)
            for height,tall,depth,c in [(.07,.18,.299,'857d76'),(.52,.819,.23,'9b948b'),
                                        (.914,.088,.302,'c0b7a7')]:
                b.beam(p+Y*height,q+Y*height,depth,tall,c,GRANITE,up=Y)
            if abs((l+r)*.5)<123 and l%5<1.24:
                b.box(p+Y*.496,[.323,.984,.318],'8e877f',GRANITE)
                b.box(p+Y*1.012,[.36,.084,.361],'b7aa99',GRANITE)
                b.box(p+Y*.788-s*.163*X,[.032,.032,.131],'ffe3b2',LIT)
    for z in stairs:
        if z!=236.:_sai_steps(b,bank,z)
        # Triangular retaining ends, exposed on either flank of the flight.
        for side in TWO:
            v=z+slot*side
            x=bank.top(v);u=bank.toe(v)
            b.add([[u,-.08,v],[x,-.08,v],[x,h,v]],[[0,1,2]],'8b8276',STONE,
                  [0,0,-side],[[0,0],[1,0],[1,1]])


def _sai_ground(b,bank):
    s=bank.s
    z=bank.z
    top=bank.top(z)
    toe=bank.toe(z)
    x=bank.water(z)
    # Sloped river margin; water is offset into the stone apron so no gap can
    # open when the shader changes the wave normal in different weather.
    _sai_strip(b,z,x-.876*s,x+1.057*s,S_WATER-.738,0,'8b8e80',STONE,4,n=None,ex=.282)
    a=z if s<0 else z[z<=200.]
    u=bank.water(a)
    _sai_strip(b,a,u+1.057*s,u+2.401*s,0,0,'98a54c',MOSS,4)
    _sai_strip(b,a,u+2.401*s,u+2.488*s,0,.012,'c1b393',GRAVEL)
    _sai_strip(b,a,u+2.488*s,u+5.414*s,.012,.012,'8b8072',GRAVEL,6)
    _sai_strip(b,a,u+5.414*s,u+5.549*s,.012,0,'bdab8f',GRAVEL)
    _sai_strip(b,a,u+5.549*s,bank.toe(a)+.238*s,0,0,'97a84e',MOSS,9)
    if s>0:
        q=np.unique(np.r_[z[z>=200.],np.arange(262.,300.,.314)])
        _sai_strip(b,q,bank.water(q)+1.057,bank.toe(q)+.299,0,0,'95a550',MOSS,54)
    # Upper urban ground is a separate continuous surface; the river is open.
    _sai_strip(b,z,top,np.full(len(z),351.*s),S_DECK-.021,S_DECK-.021,'928983',GRAVEL,12)
    _sai_strip(b,z,top,top+s*3.987,S_DECK,S_DECK,'bdada1',FLAGSTONE,8,(.497,.512))
    # Upstream material change at the promenade, before the first cherry trees.
    if s>0:
        q=z[z>=148]
        x0=bank.top(q)
        _sai_strip(b,q,x0+.23,x0+4.288,S_DECK+.009,S_DECK+.009,'ae916b',GRAVEL,8)
    _stonework(b,bank)
    # Floor maps provide the same passage below either side of the bridge.
    q=z[(z>=bank.limits[0])&(z<=bank.limits[1])]
    low=bank.fp(q,bank.x(q,1.372),bank.toe(q)-s*.471)
    q=z[(z>=bank.upper[0])&(z<=bank.upper[1])]
    high=bank.fp(q,bank.top(q)+.408*s,bank.top(q)+s*3.657)
    for stepz in bank.stairs:
        x0,x1,width,_,_,_=bank.stair(stepz)
        w=width*.5
        low=low.difference(rect(min(x1,x0+2*s),stepz-w-.123,max(x1,x0+2*s),stepz+w+.123))
        high=high.union(rect(min(x0-.042*s,x0+2*s),stepz-w+.228,max(x0-.042*s,x0+2*s),stepz+w-.228))
    if s>0:
        high=high.union(rect(bank.top(236)-.038,234.735,bank.top(236)+1.2,237.265))
    town=_roadstrip(np.linspace(s*S_HALF,s*73.19,63),10.35)
    return low,high.union(town)


def _river(b,banks):
    # A narrow transition below each toe blends the shore with live reflection.
    west,east=banks
    z=np.unique(np.r_[west.z,east.z])
    _sai_strip(b,z,west.water(z)-.485,east.water(z)+.485,S_WATER,S_WATER,
               '4f8c8a',STREAM,8)


# Topography of Route 157. Centreline digitised on the two streets outside
# the approaches. The little offsets at the bridge ends are tapered to zero.
_ROAD_PROFILE=A([[-295,10.734],[-248,-9.822],[-197,-3.806],[-137,15.214],[-109.68,12.68],
                 [-91.65,6.5],[-79.1,3.26],[-67.85,1.61],[-51.42,.62],[-40.2,.33],
                 [-S_HALF,0],[S_HALF,0],[38.35,-.75],[52.14,-1.82],[57.63,-2.336],
                 [197.87,-10.38],[296.67,-16.16],[309.53,-17.89]]).T


def _rz0(x):
    return np.interp(x,*_ROAD_PROFILE)


def _roadstrip(xs,width):
    z=_rz0(xs)
    return Polygon(np.vstack([np.column_stack([xs,z-width]),np.column_stack([xs,z+width])[::-1]]))


def _gridroad(b,x,z0,z1,h,c,k,t=5):
    t=np.linspace(0,1,t+1)[None,:]
    z=z0[:,None]*(1-t)+z1[:,None]*t
    p=np.stack((x[:,None]+0*z,0*z+h,z),2)
    uv=np.stack((p[:,:,0]/.565,p[:,:,2]/.475),2)
    b.grid(p,c,k,n=Y,uv=uv)


def _sai_signal(b,x,z,d):
    """Japanese cast pole with horizontal signal, visors and blue street name."""
    with b.at([x,S_DECK,z],d*pi*.5):
        fixture='727e7e'
        b.lathe(O,[(0,.169),(.187,.169),(.272,.124),(4.117,.086),(5.831,.071),
                   (5.91,.105),(5.984,.094),(6.034,.001)],fixture,METAL,m=12)
        b.barrier(0,-.128,.821,.917)
        for h in [.205,2.121,4.687,5.482]:
            b.rod([0,h,0],[0,h+.129,0],.145 if h<3 else .114,S_INK,METAL,m=12)
        arm=-1 if z*d<0 else 1
        b.rod([0,5.411,0],[arm*4.016,5.411,0],.071,fixture,METAL,m=10)
        b.rod([0,4.758,0],[arm*1.311,5.411,0],.042,fixture,METAL,m=8)
        for dx in [2.715,3.545]:
            b.rod([dx*arm,5.409,0],[dx*arm,5.031,0],.047,fixture,METAL,m=8)
        with b.at([3.13*arm,4.989,0]):
            b.box(O,[1.395,.478,.219],'3b504e',METAL,bevel=.062)
            for j in [-1,0,1]:
                x0=j*.425
                light=('4bd6ab','ad8040','92433b')[j+1]
                b.rod([x0,0,.083],[x0,0,.165],.171,'293936',METAL,m=18,cap=True)
                b.rod([x0,0,.165],[x0,0,.183],.146,light,LIT if j==-1 else METAL,m=18,cap=True)
                a=np.linspace(-.32,pi+.32,14)
                points=np.stack([x0+.176*np.cos(a),.176*np.sin(a),a*0+.115],1)
                b.grid([points,points+[0,.003,.202]],'34494a',METAL)
        b.box([arm*1.254,5.423,.104],[2.104,.512,.076],'547e9b',METAL,bevel=.039)
        b.box([arm*1.254,5.423,.147],[2.053,.466,.023],'e7eae6',METAL)
        b.label([arm*1.254,5.486,.165],1.829,.212,'犀川大橋北詰' if x>0 else '犀川大橋南詰',
                '467197',ts='sans')
        b.label([arm*1.254,5.307,.165],1.522,.084,'Saigawa Ohashi-kita' if x>0 else 'Saigawa Ohashi-minami',
                '426484',ts='sans')
        # A compact control cabinet and gold utility bands.
        b.box([0,1.436,-.224],[.406,.58,.303],'9da59a',METAL,bevel=.03)
        b.box([0,1.44,-.38],[.33,.504,.019],'70817d',METAL)
        b.box([0,1.44,-.394],[.314,.477,.013],'9caaa5',METAL)


def _roofed_walk(b):
    """The metal canopy on the Katamachi shopfronts, with luminous soffits."""
    for s in TWO:
        for stretch in [(58.65,115.8),(119.8,161.723)]:
            a,d=stretch
            p=[a,_rz0(a)+s*9.052]
            q=[d,_rz0(d)+s*9.052]
            span=math.dist(p,q)
            angle=atan2(p[1]-q[1],q[0]-p[0])
            b.roof((p[0]+q[0])*.5,(p[1]+q[1])*.5,span,4.013,angle)
            with _stand(b,p,q,S_DECK):
                b.box([0,3.362,0],[span,.178,4.272],'9f9680',METAL)
                b.box([0,3.62,0],[span,.389,3.883],'747a74',METAL)
                b.box([0,3.608,-s*2.02],[span,.418,.239],'ede9db',METAL)
                b.box([0,3.659,-s*2.147],[span,.066,.045],'557878',METAL)
                b.box([0,3.514,-s*2.147],[span,.066,.045],'957456',METAL)
                for u in np.linspace(-span*.5+.178,span*.5-.178,1+round(span/4.875)):
                    b.box([u,1.738,-s*1.877],[.17,3.397,.176],'928c7e',METAL)
                    b.box([u,.248,-s*1.877],[.233,.477,.249],'686b62',GRANITE)
                    b.box([u,3.214,0],[.159,.188,4.203],'a3a395',METAL)
                    b.box([u,3.14,.281],[.102,.05,1.654],'fff1d2',LIT)
                    if a<100 and u<1:
                        b.barrier(u,-s*1.877,.526,.543)
                        b.light([u,3.017,0],5.521,'ffdda3',.749)


def _sai_roads(b):
    for s in TWO:
        x=np.unique(np.r_[np.linspace(S_HALF,178,121)*s,_ROAD_PROFILE[0][s*_ROAD_PROFILE[0]>=S_HALF],
                         np.arange(S_HALF,79,1.)*s])
        z=_rz0(x)
        _gridroad(b,x,z-S_ROAD,z+S_ROAD,S_DECK+.006,'67676a',GRAVEL,10)
        for j in TWO:
            _gridroad(b,x,z+j*S_ROAD,z+j*10.915,S_DECK+.023,'b6a294',FLAGSTONE,9)
            _gridroad(b,x,z+j*6.191,z+j*6.427,S_DECK+.048,'aaa499',GRANITE,1)
            _gridroad(b,x,z+j*8.467,z+j*8.746,S_DECK+.051,'d29f61',FLAGSTONE,1)
        # The black edge of the expansion joint and a bevel from bridge to asphalt.
        b.box([s*S_HALF,S_DECK-.057,0],[.097,.148,2*S_ROAD],'90908b',METAL)
        for p,q in zip(x,x[1:]):
            if abs(.5*(p+q))>=190:continue
            for z0,w in [(0,.181),(5.879,.115),(-5.879,.115),(-3.005,.126),(3.005,.126)]:
                if abs(z0)>2 and abs(z0)<4 and int(abs(p)*.247)%2:continue
                if any(abs(abs(.5*(p+q))-u)<1.985 for u in [48.2 if s>0 else 51.42]):continue
                b.beam([p,S_DECK+.017,_rz0(p)+z0],[q,S_DECK+.017,_rz0(q)+z0],w,.011,'e7e8de',PAVING,up=Y)
        # Zebra stripes and the narrow tactile warnings on both sides.
        cx=46.722 if s>0 else -50.719
        cz=_rz0(cx)
        for u in np.arange(-5.705,5.915,.89):
            b.box([cx,S_DECK+.022,cz+u],[3.671,.018,.404],'edeee8',PAVING)
        for j in TWO:
            b.box([cx,S_DECK+.067,cz+j*6.996],[3.663,.031,.419],'d4a35e',GRANITE)
            for k in range(3):
                _rivets(b,[[u,S_DECK+.086,cz+j*6.992+.111*(k-1)]for u in np.linspace(cx-1.71,cx+1.71,34)],
                        Y,.023,'c89a5b')
            b.box([cx+j*3.02,S_DECK+.022,cz-j*2.943],[.33,.024,5.647],'f2ebd9',PAVING)
            x0=cx-j*2.483
            _sai_signal(b,x0,_rz0(x0)+j*6.764,-j)
        # Street drainage and covered conduits, built into the outer pavement.
        for j in TWO:
            for x0 in np.arange(33.294,96.33,7.122)*s:
                z0=_rz0(x0)+j*6.589
                b.box([x0,S_DECK+.053,z0],[.644,.031,.323],'4b4c4c',METAL)
                for x1 in np.linspace(x0-.301,x0+.301,15):
                    b.box([x1,S_DECK+.075,z0],[.017,.021,.322],'878887',METAL)
    _roofed_walk(b)


def _sai_shopfront(b,w,n,series,near,vertical,name):
    """Made-to-fit bays on the actual footprint edges. Front towards +Z."""
    stride=3.145
    dark=choose(['554d49','464948','6a5b4d','595a5a','4b4542','666358'])
    pale=choose(['c5b9a8','c7c2b5','e1dacc','b2aea5','d4cfc4','c0b098'])
    panel=(series%3==1)
    if w<1.16:
        return
    count=max(1,min(10,round(w/2.414)))
    bay=w/count
    for i in range(n):
        y=i*stride
        width=bay*(.846 if panel else .767)
        height=1.443 if i else 1.974
        b.box([0,y+.073,.074],[w,.138,.157],C(dark)*1.085,SLATE)
        for j in range(count):
            x=(j-(count-1)*.5)*bay
            center=y+(1.495 if i else 1.28)
            b.box([x,center,.117],[width+.126,height+.113,.124],dark,METAL)
            lit=choose([True,False,False])
            tint=choose(['526470','60737b','586b72','66737a','4b6069','5d7178'])
            b.box([x,center,.188],[width-.013,height,.026],tint,WINDOW if lit else GLASS)
            b.box([x,center,.224],[.048,height,.039],dark,METAL)
            if near:
                b.box([x,center+height*.249,.218],[width,.037,.034],dark,METAL)
                b.box([x,center-height*.526,.141],[width+.187,.082,.263],pale,TILE)
                if series%5==2 and i>0:
                    b.box([x,center+height*.494,.294],[width+.153,.105,.473],dark,METAL,a=rx(.2))
        if i==0:continue
        if series%4 in [0,3] and near:
            b.box([0,y+.452,.643],[w,.709,.139],pale,60)
            b.box([0,y+.057,.319],[w,.164,.714],C(pale)*.8,TILE)
            b.box([0,y+.929,.643],[w,.054,.084],dark,METAL)
            for x in np.linspace(-w*.44,w*.44,count+1):
                b.box([x,y+.853,.642],[.034,.186,.045],dark,METAL)
        elif panel and i<n-1:
            b.box([0,y+2.715,.08],[w,.58,.176],dark,TILE)
    if near and w>4.212:
        b.box([0,2.737,.152],[w-.242,.745,.296],dark,TILE)
        b.box([0,2.895,.48],[w-.097,.119,.916],C(dark)*.844,METAL)
        tint=choose(['824434','405b5f','975844','31596a','5b5c42'])
        if name:
            sign_width=min(5.078,w-.364)
            b.box([0,2.612,.327],[sign_width,.56,.096],tint,METAL)
            b.label([0,2.63,.391],min(.466*len(name),w*.8),.323,name,
                    'fcf0ce',ts='serif',glow=True)
        if series%3==2:
            noren(b,[0,2.201,.447],min(w*.67,3.344),.597,tint,None,leaves=5)
        for x in np.arange(-w*.46,w*.458,1.316):
            b.box([x,2.811,.616],[.171,.036,.109],S_LAMP,LIT)
        for j in TWO:
            b.box([j*(w*.5-.118),1.508,.148],[.187,3.017,.309],dark,WOOD)
        b.light([0,2.414,.676],3.86,'ffd48b',.432)
        if vertical and name:
            # Projecting vertical blades mark the busier Katamachi side.
            x=w*.441
            for j in range(2):
                b.box([x,4.453+j*2.669,.466],[.122,.072,.832],S_DARK,METAL)
            b.box([x,5.823,.816],[.589,3.387,.664],'554742',METAL,bevel=.025)
            for j in TWO:
                b.box([x+j*.311,5.823,.816],[.041,3.202,.614],tint,METAL)
                b.label([x+j*.341,5.823,.822],.426,min(.461*len(name),2.741),name,
                        'fff0d0',j*pi*.5,ts='sans',vertical=True,glow=True)
            b.label([x,5.803,1.167],.391,min(.463*len(name),2.741),name,
                    'fff0d0',ts='sans',vertical=True,glow=True)


def _sai_block(b,poly,n,seq,near,name):
    from shapely.geometry.polygon import orient
    poly=orient(poly,-1)
    h=3.145*n
    base=S_DECK
    x,z=poly.centroid.coords[0]
    tone=choose(['b9afa1','cbbfad','d2cec4','a69b90','b7ad9c','bdb1a5','c8beb3','958d82'])
    b.slab(poly,base-.106,base+h,tone,60)
    b.slab(poly.buffer(.132,join_style=2,mitre_limit=1.65),base+h-.051,base+h+.188,
           C(tone)*.788,SLATE)
    labelused=False
    for p,q in zip(poly.exterior.coords,list(poly.exterior.coords)[1:]):
        w=math.dist(p,q)
        if w<1.2:continue
        dx,dz=(q[0]-p[0])/w,(q[1]-p[1])/w
        front=((-dz)*x<-.52*abs(x) or dx*z<-.54*abs(z))
        signed=near and front and w>4.82 and (abs(z)<27 or w>8) and not labelused
        with _stand(b,p,q,base):
            if front:
                _sai_shopfront(b,w,n,seq,near,abs(z)<32 and n>2,name if signed else '')
                if signed:labelused=True
            else:
                b.grid([[[-w/2,0,.014],[w/2,0,.014]],[[-w/2,h,.014],[w/2,h,.014]]],
                       C(tone)*.887,52,n=Z,uv=[[0,0],[round(w/2.6),0],[0,n],[round(w/2.6),n]],
                       extra=U(.12,.586))
            b.box([0,h+.226,.016],[w,.381,.155],tone,60)
            b.box([0,h+.437,.014],[w,.072,.244],'777878',SLATE)
            if w>6:
                b.rod([-.468*w,.067,.176],[-.468*w,h,.176],.052,'77756f',METAL,m=7)
    # Roof access, lattice on the evaporators, antenna and reservoir supports.
    if n>2 and poly.area>82:
        x,z=poly.representative_point().coords[0]
        y=base+h+.186
        b.box([x,y+1.114,z],[3.169,2.254,2.292],C(tone)*.897,60)
        b.box([x,y+2.221,z],[3.398,.168,2.483],'7e8179',SLATE)
        for i in range(3):
            x0=x-.875+i*.879
            b.box([x0,y+.357,z+1.531],[.825,.692,.537],'aaa698',METAL)
            b.box([x0,y+.353,z+1.805],[.677,.49,.032],'566365',METAL)
            for j in range(4):
                b.box([x0,y+.158+j*.124,z+1.829],[.689,.025,.029],'868e8d',METAL)
        b.rod([x-.915,y+2.241,z],[x-.915,y+5.613,z],.035,S_DARK,METAL,m=6)
        for u in range(3):
            b.rod([x-1.456,y+5.55-.196*u,z],[x-.372,y+5.55-.196*u,z],.016,S_DARK,METAL,m=5)
        if seq%3==1:
            for d in TWO:
                for t in TWO:
                    b.box([x+.662*d,y+.722,z-2+.647*t],[.109,1.402,.096],S_DARK,METAL)
            b.lathe([x,y+1.247,z-2],[(0,.002),(.023,.894),(.141,.965),(1.433,.965),
                                      (1.527,.878),(1.754,.523),(1.778,.002)],'b6b6a6',METAL,m=19)
            for dy in [.348,1.341]:
                b.ring([x,y+1.247+dy,z-2],.961,.029,'7b8277',METAL,m=19,minor=5)


def _sai_town(b,data,banks):
    west,east=banks
    z=np.linspace(-257,332,590)
    corridor=west.fp(z,west.top(z)-4.731,east.top(z)+4.731)
    road=_roadstrip(np.linspace(-235,259,495),11.163)
    reserved=unary_union([corridor,road])
    manual=[]
    # Black timber profiles and low tiled roofs on the Nomachi side.
    for x,z,w,d,angle,name,kind in [
            (-38.584,-11.653,6.034,5.793,.059,'川床','sumi'),
            (-48.931,-11.789,8.294,6.186,-.067,'川魚','sumi'),
            (-49.647,12.759,8.942,7.612,pi+.032,'茶房','tea'),
            (-59.828,14.066,8.427,9.306,pi+.016,'割烹','faded')]:
        footprint=rect(x-w*.526,min(z,z-d*cos(angle))-.619,x+w*.526,max(z,z-d*cos(angle))+.614)
        manual.append(footprint)
        with b.at([x,S_DECK,z],angle):
            house(b,O,w,d,2,kind,tier=0,variant=1,caption=name,back=True)
    protected=unary_union([reserved,*manual])
    detail=[]
    words=['和食','喫茶','カラオケ','片町','加賀料理','おでん','鮨','うどん','甘味','茶舗','金澤','旬菜']
    seq=0
    for _,pts in data['buildings']:
        a=floorplan(pts)
        if a.area<23.4:continue
        x,z=a.centroid.coords[0]
        if abs(z)>243 or math.hypot(x,z)>272:continue
        if not (a.distance(reserved)<6.7 or abs(x)<70 and abs(z)<48):continue
        if abs(z)<33 and abs(x)>117:continue
        if a.intersects(unary_union(manual)):continue
        for p in components(a.difference(protected)):
            p=p.simplify(.433)
            if p.area<17.94 or p.area<.44*a.area:continue
            near=math.hypot(x,z)<76
            n=choose([2,2,3,3,4])
            if x>0 and abs(z)<32 and p.area>112:
                n=5 if x<52 else 7
            elif x<0 and abs(z)<43 and p.area>131:
                n=4
            elif abs(z)>93 and p.area>136:
                n=choose([3,3,4,5])
            if -107<x<-48 and 68<z<162:
                n=int(np.interp(z,[68,87,98,108,117,124,137,158],[4,5,6,8,5,9,5,4]))
            _sai_block(b,p,n,seq,near,words[seq%len(words)])
            seq+=1
            detail.append(a)
    backdrop(b,'area_saigawa',unary_union([protected,*detail]).buffer(.19),reach=329,level=S_DECK)


def _yanagi(b,p,h,w):
    """Willow bole and leaders. Cascading leaf sprays follow individual stems."""
    with b.at(p,U(-pi,pi)):
        bark=choose(['5c483a','57453b','6b5342'])
        bend=U(-.287,.316)
        b.tube([[0,-.043,0],[-.064,.413,.08],[bend,h*.29,.208],[bend+.176,h*.444,.216],
                [-.183,h*.679,-.12],[.329,h*.901,-.126]],
               [.371,.272,.211,.184,.116,.021],bark,BARK,m=12,fac=3)
        for a in np.linspace(0,tau,7,endpoint=False):
            dr=V(cos(a),0,sin(a))
            b.tube([[0,.542,0],dr*.224+Y*.153,dr*.59-.095*Y],[.166,.121,.018],bark,BARK,m=7)
        bunches=[]
        tops=[]
        color=[]
        sway=[]
        t=np.linspace(0,1,11)
        for j in range(16):
            a=2.399964*j
            d=V(cos(a),0,sin(a));lateral=np.cross(d,Y)
            r=U(.512,1.036)*w
            base=V(bend+.147,h*(.402+.007*j),.219)
            tip=d*r+Y*h*U(.706,1.047)
            mix=base*.34+tip*.66+Y*.388+lateral*U(-.539,.635)
            b.tube([base,.67*base+.33*mix+.494*Y,mix,tip],[.113,.086,.041,.014],
                   bark,BARK,m=6,fac=3,extra=[.03,.085,.164,.348])
            for k in range(6):
                start=tip+lateral*U(-.773,.783)+d*U(-.442,.458)+Y*U(-.214,.442)
                x,z=U(.071,.274),U(.042,.174)
                length=U(start[1]*.379,start[1]*.817)
                rise=.213*np.sin(pi*t*1.52)-length*t
                pt=(start+t[:,None]**.567*d*U(.114,.693)+rise[:,None]*Y+
                    np.sin(t[:,None]*5.51+a)*lateral*x+d*np.sin(t[:,None]*6.83+j)*z)
                # Thin, swaying branchlets never obstruct the eye line at walking height.
                skin=pt[pt[:,1]>2.166]
                if len(skin)>1:
                    b.tube(np.vstack([tip,skin]),.0067,'788345',BARK,m=4,
                           extra=np.linspace(.172,.82,len(skin)+1))
                tint=C(choose(['9cba4f','8daf48','86a13e','92ac4e','79a441','6e963f']))
                for sign in TWO:
                    pos=pt+sign*(lateral*.066+d*.082)*np.sin(2.818*t[:,None])+Y*.139*sign
                    bunches.append(pos)
                    color.append((.814+.253*t[:,None])*tint)
                    sway.append(.156+t*.827)
                tops.append(start)
        pos=np.vstack(bunches)
        scatter(b,pos,np.random.uniform(.138,.244,len(pos)),np.vstack(color),LEAF,
                growth=np.hstack(sway),aspect=1.391)
        caps=np.repeat(A(tops),2,axis=0)
        scatter(b,caps+np.random.uniform(-.286,.286,caps.shape),U(.256,.357),'84a43f',LEAF,
                growth=.59,aspect=1.252)
        b.barrier(0,0,1.342,1.367)


def _pampas(b,p,r,h):
    """Tapered tawny ears and curving reed leaves at the waterline."""
    n=9
    for j in range(n):
        a=2.39*j
        d=V(cos(a),0,sin(a))
        stem=p+U(.06,r)*d
        middle=stem+Y*h*U(.328,.561)+d*.115
        end=stem+Y*h*U(.741,1.04)+d*U(.178,.352)
        b.tube([stem,middle,end],[.009,.008,.003],'a49d5b',STEM,m=4)
        q=norm(end-middle)
        b.rod(end-.165*q,end+.126*q,.023,'d5c18c',STEM,s=.008,m=4)
        for j in TWO:
            offset=np.cross(d,Y)*j*.049
            b.grid([[stem-offset*.13,middle+offset,middle+d*.372-Y*.17],
                    [stem+offset*.13,middle-offset,middle+d*.414-Y*.162]],
                   '9b9f4b',REED,n=Y,extra=[0,.46,.87,0,.46,.87])


def _saisei_lamp(b,p,turn=0):
    with b.at(p,turn):
        c='425752'
        b.lathe(O,[(0,.283),(.112,.276),(.138,.207),(.246,.182),(.34,.154),(.441,.144),
                   (1.111,.125),(1.129,.148),(1.244,.132),(1.317,.097),(3.44,.075),
                   (3.493,.102),(3.562,.067),(3.698,.008)],c,METAL,13)
        for i in range(10):
            a=i*tau/10
            b.rod([.138*cos(a),.319,.138*sin(a)],[.125*cos(a),1.106,.125*sin(a)],.011,
                  '596a61',METAL,m=5)
        for h,r in [(.138,.216),(.261,.173),(1.144,.159),(3.163,.088),(3.349,.096)]:
            b.ring([0,h,0],r,.016,S_BRONZE,BRASS,m=14,minor=5)
        for d in TWO:
            b.tube([[0,2.647,0],[.086*d,2.771,0],[d*.339,2.903,0],[d*.464,3.05,0],
                    [d*.478,3.482,0]],.048,c,METAL,m=8,fac=3)
            b.ring([d*.204,3.152,0],.155,.028,c,METAL,m=22,minor=5,ori=rx(pi*.5))
            b.ring([d*.204,3.15,0],.075,.021,c,METAL,m=14,minor=5,ori=rx(pi*.5))
            _lantern(b,[d*.478,3.418,0],'9f7950',.574)
        b.barrier(0,0,.771,.774)


def _phone_shelter(b,p):
    """Timber public telephone box and its stone Saisei waymarker."""
    with b.at(p):
        dark='463c37'
        brown='64503e'
        b.box([0,.064,0],[1.186,.131,1.146],'a89e88',GRANITE)
        b.box([0,2.144,0],[1.251,.127,1.234],dark,WOOD,bevel=.012)
        b.box([0,2.218,0],[1.367,.054,1.367],brown,WOOD)
        for j in range(4):
            with b.at(O,j*pi*.5):
                b.box([.521,1.141,.521],[.075,2.078,.079],dark,WOOD)
                b.box([0,.261,.526],[1.04,.284,.066],brown,WOOD)
                for y in [.413,1.241,1.993]:
                    b.box([0,y,.522],[1.068,.069,.068],dark,WOOD)
                for u in [-.284,0,.284]:
                    b.box([u,1.178,.523],[.033,1.817,.047],brown,WOOD)
                if j!=2:
                    b.box([0,1.212,.514],[.964,1.597,.012],'69877f',GLASS)
                b.add([[-.686,2.247,.686],[.686,2.247,.686],[0,2.716,0]],
                      [[0,1,2]],'49463b',SLATE)
                b.beam([0,2.721,0],[.682,2.247,.682],.046,.052,'74684f',METAL)
                b.box([0,1.814,.558],[.729,.231,.051],'b1a98e',SLATE)
                b.label([0,1.814,.588],.631,.156,'公衆電話','4c4d41',ts='serif')
        b.box([-.221,1,.137],[.455,.067,.518],brown,WOOD)
        b.box([-.221,1.255,.165],[.343,.41,.381],'5a8c60',METAL,bevel=.032)
        b.box([-.181,1.279,-.031],[.197,.197,.028],'dde0bb',METAL)
        for i in range(3):
            for j in range(4):
                b.box([-.234+i*.051,1.356-j*.047,-.049],[.036,.032,.013],'384545',METAL)
        b.tube([[-.328,1.118,-.046],[-.337,1.187,-.097],[-.337,1.383,-.092],[-.328,1.461,-.047]],
               [.048,.033,.033,.048],'253f42',METAL,m=7)
        b.tube([[-.334,1.134,-.084],[-.332,.944,-.168],[-.247,.851,-.127],[-.227,1.05,-.037]],
               .009,'35413a',METAL,m=5,fac=3)
        b.lathe([0,2.702,0],[(0,.105),(.051,.121),(.137,.042),(.212,.009)],'836d4e',METAL,m=9)
        b.barrier(0,0,1.613,1.569)
        b.box([0,1.024,-1.834],[.411,2.048,.364],'bbaa86',GRANITE,bevel=.033)
        b.box([0,2.043,-1.834],[.437,.058,.377],'9d8b6a',METAL)
        b.box([0,.127,-1.834],[.506,.252,.484],'8a826d',GRANITE,bevel=.027)
        b.label([0,1.32,-2.025],.235,1.21,'犀星のみち','5c5542',pi,ts='serif',vertical=True)
        b.label([.211,1.245,-1.835],.281,1.258,'犀星のみち','5c5542',pi*.5,ts='serif',vertical=True)
        b.barrier(0,-1.834,.858,.807)


def _saisei_row(b,bank):
    k=bank
    x,z=k.crest(153.35,1.117)
    _phone_shelter(b,[x,S_DECK,z])
    for j,z in enumerate(np.arange(158.,264.,8.72)):
        if abs(z-236.)<2.1:z=232.849
        x=k.top(z)+1.072
        tilt=atan2(k.top(z+.1)-k.top(z-.1),.2)
        p=V(x,S_DECK,z)
        with b.at(p,tilt):
            poly=Polygon([[-.934,-1.234],[.602,-1.234],[.978,-.879],[.978,.857],
                          [.604,1.242],[-.934,1.242]])
            b.slab(poly,0,.082,'c4b499',GRANITE)
            b.polygon(poly.buffer(-.113),.09,'798944',MOSS)
            grass(b,[0,.085,0],[.83,.978],67,'8da841',.122)
            b.barrier(-.009,0,1.493,1.756)
        bush_tree(b,p+[0,.059,0],U(6.421,8.61),U(3.313,4.318),CHERRY,
                  .976 if z<235 else .527,tint=choose(['689443','79a34a','64903e']),bend=U(-.212,.264))
        if j%2==0:
            _saisei_lamp(b,[k.top(z-3.758)+3.798,S_DECK,z-3.758],pi*.5+tilt)
    # Trimmed hedge along the street side of the upper promenade.
    for z in np.arange(147.146,261.23,1.712):
        x=k.top(z)+4.632
        hedge(b,[x,S_DECK+.426,z],[.646,.593,1.158],choose(['69843d','638147','718e3d']),.517)
        grass(b,[x-.484,S_DECK+.061,z],[.177,.812],15,'7c9d48',.142)


def _bank_garden(b,k):
    side=k.s
    # Grass breaks at drainage cuts. Fine foreground reeds remain individually
    # visible, with sparser, larger clusters only beyond walking distance.
    front=158 if side<0 else 198
    for z in np.arange(-128,front,1.19):
        x=k.x(z,1.673)
        under=abs(z)<11.5
        h=.071 if under else U(.102,.361)
        grass(b,[x,0,z],[.577,1.072],32,choose(['7f9837','889b47','98ae43','96a652']),h)
        x=k.x(z,5.977)
        if min(abs(z-v) for v in k.stairs)>2.13:
            grass(b,[x,0,z],[.522,1.114],27,'93a743',U(.087,.206) if not under else .062)
        if not under and rnd()<.283:
            q=V(k.x(z,1.36),-.017,z)
            grass(b,q,[.377,.541],28,'9ba64d',U(.329,.736))
            if rnd()<.417:
                _pampas(b,q-.721*side*X-.321*Y,.24,U(.464,.854))
            if rnd()<.39:
                hedge(b,q+Y*.144,[.342,.353,U(.356,.591)],'72933f',.416)
        # Flush moss and weathered stones on the sloping bank.
        if rnd()>.598:continue
        u=U(-.28,.747)
        x=k.x(z,u)
        y=-.997+.93*u
        r=U(.184,.563)
        rock(b,[x,y,z],[r,r*U(.404,.78),r*1.416],choose(['897f6e','837e72','87867c','878378']),
             .61,moss=U(.05,.659))
    for z in np.arange(-134,front,2.353):
        if abs(z)<12 or min(abs(z-v) for v in k.stairs)<3.012:continue
        width=side*(k.toe(z)-k.x(z,5.549))
        if width<1.78:continue
        for j in range(1+int(width*.274)):
            u=U(.57,width-.415)
            x=k.x(z,u+5.549)
            grass(b,[x,.006,z+U(-.442,.441)],[U(.473,1.14),1.016],
                  23,choose(['889b3b','869f44','839745','a2af56']),U(.107,.24))
            if rnd()<.176:
                centers=V(x,.19,z)+np.random.uniform(-1,1,(9,3))*[.454,.086,.761]
                scatter(b,centers,np.random.uniform(.083,.14,9),choose(['efc764','dfb57f','edf0d6']),
                        BLOOM,growth=.604)
        # Wild creepers break the long, dressed face near the toe of the wall.
        if rnd()<.432:
            f=U(.162,.677)
            root=V(k.toe(z),.092,z)
            u=V(k.top(z)-k.toe(z),S_DECK,0)
            delta=np.random.uniform(.0,f,(47,1))
            pos=root+u*delta+np.random.uniform(-1,1,(47,3))*[.041,.053,.593]-.121*side*X
            scatter(b,pos,np.random.uniform(.162,.415,47),'6f8638',LEAF,growth=.14)
    # Actual willow strings, growing clear of the travelling surface.
    group=[-62.329,-37.338,36.732,73.311,112.313] if side<0 else [-51.991,47.214,93.226,185.42]
    for i,z in enumerate(group):
        w=side*(k.toe(z)-k.water(z))
        x=k.x(z,min(w-1.241,8.863))
        if i%2==0 or side>0 and i==1:
            _yanagi(b,[x,0,z],U(6.12,7.758),U(2.81,3.593))
        else:
            bush_tree(b,[x,0,z],U(5.681,7.342),U(2.867,3.461),LEAF,.939)
            b.barrier(x,z,1.389,1.417)
        for j in range(4):
            hedge(b,[x+U(-.43,.546),.164,z+U(-.775,.799)],[.685,.404,.546],
                  choose(['749039','597c40','6a8831']),.614)
    for z in np.arange(-142.,front,15.26):
        if abs(z)<35 or side>0 and z>134:continue
        if min(abs(z-u) for u in k.stairs)<4.25:continue
        x=k.top(z)+side*4.379
        bush_tree(b,[x,S_DECK,z],U(7.286,8.447),U(2.255,3.586),choose([LEAF,CHERRY,LEAF]),.592)
        b.barrier(x,z,1.379,1.499)
        hedge(b,[x,S_DECK+.248,z],[.574,.495,.686],'779447',.651)
    # Overlap silhouettes outside the accessible swath to avoid a sudden cutoff.
    for z in np.r_[np.arange(-316,-128,7.69),np.arange(front+9 if side<0 else 331,383,7.583)]:
        x=k.top(z)-side*U(2.55,5.123)
        bush_tree(b,[x,0,z],U(7.72,13.772),U(3.571,6.683),choose([LEAF,CHERRY,LEAF]),.232)


def _saisei(b,banks):
    _saisei_row(b,banks[1])
    for k in banks:
        _bank_garden(b,k)
    # Round pebbles in two shallows, just below the bank.
    for k,z,r in [(banks[1],58.,1.469),(banks[0],-44.211,1.281),(banks[1],171.09,3.117)]:
        for i in range(41):
            v=z+U(-5.38,8.513)
            d=r*U(.126,1.079)
            a=U(.127,.615)
            x=k.x(v,-d)
            b.ellipsoid([x,S_WATER-.084,v],[a,a*.574,a*1.317],
                        choose(['857c6d','7b7067','827d70','a0977d']),STONE,m=8,n=4,
                        a=U(-.596,.595),irreg=.216)


def _compact(b,p,a,color):
    """Unbranded parked kei wagon. Model axis X points towards its grille."""
    with b.at(p,a):
        interior='3c4447'
        silver='879298'
        black='2e3033'
        b.box([0,.396,0],[3.092,.259,1.362],interior,METAL,bevel=.08)
        b.box([0,.674,0],[3.347,.567,1.451],color,METAL,bevel=.114)
        b.box([-.217,1.19,0],[2.76,.693,1.367],color,METAL,bevel=.126)
        b.box([-.297,1.516,0],[2.634,.123,1.355],color,METAL,bevel=.061)
        b.box([1.091,1.191,0],[.091,.635,1.221],'384f56',WINDOW,a=rz(.267),bevel=.029)
        b.box([-1.579,1.224,0],[.066,.474,1.177],'3a5053',WINDOW,a=rz(-.062))
        for d in TWO:
            z=d*.692
            for x,w in [(-1.182,.476),(-.401,.852),(.584,.786)]:
                b.box([x,1.193,z],[w,.493,.042],interior,METAL,bevel=.018)
                b.box([x,1.198,z+d*.021],[w-.048,.447,.019],'384e55',WINDOW)
            b.box([-.179,.169+.813,z+d*.045],[2.814,.039,.018],black,METAL)
            for x in [-.625,.374]:
                b.box([x,.871,.743*d],[.166,.043,.029],silver,METAL,bevel=.011)
                b.box([x-.283,.668,.732*d],[.013,.603,.008],'3e494c',METAL)
            b.rod([.902,1.022,z],[.873,1.057,d*.857],.029,interior,METAL,m=9)
            b.box([.893,1.111,d*.887],[.106,.127,.176],color,METAL,bevel=.036)
            b.box([.845,1.117,d*.889],[.022,.091,.155],silver,METAL)
            for x in [-1.049,1.077]:
                b.rod([x,.311,.557*d],[x,.311,.745*d],.311,black,m=22,cap=True)
                b.rod([x,.311,.744*d],[x,.311,.762*d],.206,silver,m=21,cap=True)
                b.ring([x,.311,.756*d],.187,.016,'b7bdb8',METAL,23,5,rx(pi*.5))
                for j in range(7):
                    t=tau*j/7
                    b.rod([x,.311,.771*d],[x+.177*cos(t),.311+.177*sin(t),.771*d],.017,interior,m=6)
                b.rod([x,.311,.764*d],[x,.311,.792*d],.057,silver,m=13,cap=True)
            b.box([1.657,.747,.514*d],[.067,.151,.302],'e7e7d9',METAL,bevel=.029)
            b.box([-1.663,.761,.557*d],[.059,.263,.182],'b74039',METAL,bevel=.021)
            b.box([1.659,.621,.592*d],[.046,.059,.123],'d59a41',METAL)
            b.box([1.674*d,.436,0],[.097,.127,1.327],'434a4e',METAL,bevel=.026)
            b.box([1.734*d,.454,0],[.026,.151,.299],'f1bf61',METAL)
            b.rod([-.941,1.641,.481*d],[.743,1.641,.481*d],.025,interior,m=8)
            for x in [-.876,.681]:
                b.box([x,1.596,.481*d],[.084,.109,.079],interior,METAL)
        for y in [.574,.637,.701,.765]:
            b.box([1.678,y,0],[.042,.033,.701],interior,METAL)
        for z in [-.211,.349]:
            b.rod([1.204,.936,z],[1.183,.994,z-.349],.012,black,m=6)
        b.barrier(0,0,3.77,1.919)


def _route_post(b,p,a):
    with b.at(p,a):
        steel='697773'
        b.lathe(O,[(0,.133),(.135,.113),(.221,.069),(3.65,.054),(3.67,.015)],steel,METAL,10)
        b.box([0,2.382,.116],[1.429,.462,.083],'4f635e',METAL,bevel=.021)
        b.label([0,2.442,.165],1.194,.173,'犀星のみち','f4ecd4',ts='serif')
        b.label([0,2.264,.165],1.033,.077,'SAISEI NO MICHI','eee2c7',ts='sans')
        with b.at([0,3.176,.097]):
            outline=[[-.136,-.411],[-.402,-.071],[-.463,.217],[-.396,.322],
                     [.396,.322],[.463,.217],[.402,-.071],[.136,-.411]]
            _plate(b,outline,.071,'ecf2ed')
            with b.at([0,0,.044]):
                _plate(b,A(outline)*.942,.018,'3f709d')
            b.label([0,.134,.062],.241,.086,'国道','f6f5ea',ts='sans')
            b.label([0,-.043,.062],.524,.197,'157','fbf7eb',ts='sans')
            b.label([0,-.231,.062],.267,.069,'ROUTE','fff9ef',ts='sans')
        b.barrier(0,0,.571,.538)


def _marquee(b):
    for side in TWO:
        for i,x in enumerate([61.671,66.315,70.76,77.691,84.724]):
            z=_rz0(x)+side*10.061
            with b.at([x,S_DECK+.024,z],pi if side>0 else 0):
                tag=['おでん','鮨','喫茶','和食','割烹'][i]
                tint=choose(['873933','344e5b','875544','506452'])
                if i%2==0:
                    # A folding stand sign with hinges, menu slats and apron.
                    with b.at([0,0,.016],.953):
                        for j in TWO:
                            for d in TWO:
                                b.beam([j*.302,.003,d*.241],[j*.302,1.179,0],
                                       .051,.051,'8d613c',WOOD)
                            b.rod([j*.279,1.156,0],[j*.341,1.156,0],.036,'767172',METAL,m=8,cap=True)
                            with b.at([0,.687,.094*j],rx(-.209*j)):
                                b.box(O,[.554,.837,.044],'805535',WOOD)
                                b.box([0,0,.034*j],[.506,.768,.023],tint,SLATE)
                                b.label([0,.224,.053*j],.423,.134,tag,'eee5d0',pi if j<0 else 0,ts='brush')
                                for q in range(4):
                                    b.box([.005,.061-.093*q,.051*j],[.356-.022*q,.015,.013],'e2cd9a',SLATE)
                        b.barrier(0,0,1.045,.863)
                else:
                    b.box([0,.215,.07],[1.114,.399,.414],'835e46',WOOD,bevel=.026)
                    for h in [.094,.347]:
                        b.box([0,h,.074],[1.161,.041,.448],'604736',METAL)
                    for j in [-1,0,1]:
                        hedge(b,[j*.326,.554,.087],[.321,.247,.263],choose(['547c3d','749c46']),.674)
                    b.barrier(0,.04,1.518,.857)
                # Suspended characters on a ribbed paper lantern.
                b.rod([.184,2.631,.247],[.184,3.272,.247],.011,'493a33',ROPE,m=6)
                with b.at([.184,2.331,.247]):
                    b.lathe(O,[(-.366,.011),(-.322,.116),(-.227,.18),(0,.208),(.227,.18),
                               (.322,.116),(.364,.008)],'e48654' if i%2 else 'f5d699',SHOJI,m=17)
                    for y in np.linspace(-.288,.288,10):
                        r=.207-.079*(y/.301)**2
                        b.ring([0,y,0],r,.005,'b7744a',METAL,m=16,minor=4)
                    for d in TWO:
                        b.rod([0,d*.324,0],[0,d*.379,0],.126,'4a3e36',METAL,m=13,cap=True)
                        b.label([d*.226,0,0],.172,.459,tag,'593f34',d*pi*.5,ts='brush',vertical=True)
        x=58.868
        z=_rz0(x)+side*9.111
        with b.at([x,S_DECK+2.976,z],-pi*.5):
            b.box([0,0,0],[2.447,.488,.092],'477071',METAL,bevel=.022)
            b.label([0,.046,.056],1.548,.206,'片町商店街','f1e4c6',ts='serif',glow=True)
            b.label([0,-.127,.056],1.261,.073,'KATAMACHI','e7d6b6',ts='sans',glow=True)
            for j in TWO:
                b.rod([j*1.031,.186,0],[j*1.031,.445,0],.027,S_DARK,METAL,m=7)


def _staging(b,banks):
    from streetside import bicycle
    # Both bicycles stand over open water, clear of the lower paths.
    bicycle(b,[-4.319,S_DECK,-10.089],.047,'496d78')
    bicycle(b,[9.409,S_DECK,10.536],-.121,'965856')
    bicycle(b,[-57.11,S_DECK+.019,11.32],.153,'6a7465',False)
    for side in TWO:
        x=31.528*side
        for j in TWO:
            p=V(x,S_DECK,10.421*j)
            with b.at(p):
                b.box([0,.244,0],[.527,.487,.521],'9d978b',GRANITE,bevel=.022)
                b.lathe(O,[(.459,.196),(.602,.203),(.653,.164),(1.422,.127),
                           (1.565,.159),(1.642,.104),(3.705,.088),(3.828,.133)],
                        '6a8785',METAL,m=12)
                _lantern(b,[0,3.76,0],'667f7e',.749)
                b.barrier(0,0,.833,.838)
        _route_post(b,[side*36.561,S_DECK,_rz0(side*36.561)+side*9.822],side*pi*.5)
    _marquee(b)
    _compact(b,[28.884,S_DECK-.017,26.667],-.166,'c7c9b9')
    _compact(b,[-41.384,S_DECK-.017,-22.681],.284,'677984')
    # The south approach retains overhead utility lines beyond the steelwork.
    for s in TWO:
        prev=None
        for x in [-43.447,-55.178,-68.451,-83.137]:
            z=_rz0(x)+s*9.965
            base=V(x,S_DECK,z)
            with b.at(base):
                b.rod(O,Y*8.53,.149,'898784',STONE,s=.088,m=11)
                for y in [6.799,7.64,8.318]:
                    b.box([0,y,0],[.123,.089,1.772],'665f59',METAL)
                    for j in TWO:
                        b.rod([0,y+.034,j*.713],[0,y+.249,j*.713],.047,'d5cab5',METAL,m=7)
                b.box([0,4.273,s*.281],[.393,.669,.316],'8f918f',METAL,bevel=.02)
                b.barrier(0,0,.627,.622)
            if prev is not None:
                for j in TWO:
                    for y in [7.047,7.881,8.567]:
                        sag=U(.278,.544)
                        q=np.linspace(prev,base,12)+[0,y,j*.715]
                        q[:,1]-=sag*np.sin(np.linspace(0,pi,12))
                        b.tube(q,.011,'444847',METAL,m=4)
            prev=base


def _sai_poles(b):
    """Repair UV-pole normals before AO and discard their collapsed fan edges.

    The riprap uses many distorted ellipsoids. At their poles the two
    parametric derivatives are collinear. Integrate the actual cap triangles,
    leaving split UV coordinates and the rest of the surface untouched.
    """
    for group in list(b.raw):
        b.collect(group)
    for group in ('stone','solid','branches','flora','cloth','far'):
        packets=b.sections.get(group,[])
        for index,(p,n,uv,c,flags,faces) in enumerate(packets):
            a,b0,c0=p[faces].transpose(1,0,2)
            weighted=np.cross(b0-a,c0-a)
            valid=np.sum(weighted*weighted,axis=1)>1.e-19
            missing=np.sum(n*n,axis=1)<.001
            if np.all(valid) and not np.any(missing):
                continue
            b.nfaces-=int((~valid).sum())
            faces=faces[valid]
            if not len(faces):continue
            if np.any(missing):
                weighted=weighted[valid]
                ii=faces.ravel()
                use=missing[ii]
                ids=ii[use]
                if len(ids):
                    _,keys=np.unique(np.rint(p[ids]*20000).astype(np.int32),axis=0,return_inverse=True)
                    votes=np.zeros((int(np.max(keys))+1,3))
                    selected=weighted[np.flatnonzero(use)//3]
                    np.add.at(votes,keys,selected)
                    final=votes[keys]
                    tiny=np.linalg.norm(final,axis=1)<1.e-9
                    final[tiny]=selected[tiny]
                    n[ids]=norm(final)
            ids,remap=np.unique(faces.ravel(),return_inverse=True)
            packets[index]=(p[ids],n[ids],uv[ids],c[ids],flags[ids],
                            remap.astype(np.int32).reshape(-1,3))


# The small fork at the right-bank weir, checked against the public location
# photograph https://holylandguide.site/wp-content/uploads/2026/05/PXL_20260510_063218156.jpg
# and the light concrete Y in the GSI aerial at about 136.6522 E 36.55644 N.
# Heights and camera pose are reconstructed, not surveyed camera metadata.
_SAI_LEDGE=1.374
_SAI_RAMP=.389
_SAI_FOOT=-18.026
_SAI_RISE=-14.156
_SAI_STEPS=269.514


def _riverside_x(k,z):
    return np.interp(z,[200,204,209,212,229,231,234,236,239,243,245,247,256,262,266],
                     [k.x(200,3.951),-18.733,-16.814,-16.432,-16.432,-15.424,-14.408,
                      -14.755,-16.854,-19.365,-19.977,-20.046,-20.162,-20.327,-20.046])


def _riverside_y(z):
    return np.interp(z,[200,212,229,247,266],[0.,0.,_SAI_RAMP,_SAI_RAMP,0.])


def _towpath(z):
    return np.interp(z,[266,270,276,283,296,311,331,364,403,441],
                     [-23.317,-22.941,-22.491,-22.007,-20.984,-19.871,-18.518,-18.94,-24.88,-31.4])


def _levee_sweep(b,z,x1,x2,y1,y2,c,k,columns=4):
    """Continuous ground profile joining the channel, ramp and raised berm."""
    t=np.linspace(0,1,columns+1)[None,:]
    x=x1[:,None]*(1-t)+x2[:,None]*t
    y=y1[:,None]*(1-t)+y2[:,None]*t
    p=np.stack([x,y,x*0+z[:,None]],2)
    b.grid(p,c,k,uv=p[:,:,[0,2]],n=normal_grid(p))


def _weir(b,banks):
    west,east=banks
    x0,x1=west.water(265),east.water(262)
    x=np.linspace(x0,x1,244)
    z=261.84-.064*(x-x1)
    y=S_WATER
    _ih(b,V(x0,y-.148,z[0]),V(x1,y-.148,z[-1]),1.102,.594,'758a8a',flange=.062)
    b.beam([x0,y-.144,z[0]],[x1,y-.144,z[-1]],1.424,.325,'677a7b',STONE,up=Y)
    for side in TWO:
        # Water streaming over each side of a low stone crest.
        t=np.linspace(0,1,12)
        u,v=np.meshgrid(x,t)
        p=np.stack([u,y+.223-.244*v**2+.021*np.sin(4.27*u+9*v),
                    z+.189*v+side*(.121+v*1.059)],2)
        b.grid(p,'90b7b4',CASCADE,uv=np.stack([u*.551,v],2),group='glass')
    for j in range(159):
        u=U(x0,x1)
        w=261.84-.064*(u-x1)
        b.ellipsoid([u,y+.031,w-U(.728,1.085)],[U(.109,.314),U(.036,.092),U(.132,.294)],
                    'b6d0cb',FOAM,m=6,n=3)
    # Four low culvert gates on the far side and their shallow spill.
    for j in range(4):
        x=x0+2.071+j*2.059
        z=261.84-.064*(x-x1)
        b.box([x,y+.266,z],[.461,1.338,3.163],'80786b',STONE)
        b.box([x,y+.986,z],[.564,.152,3.331],'9c988d',GRANITE)


def _fork_land(b,k):
    h=_SAI_LEDGE
    s0,s1=_SAI_FOOT,_SAI_RISE
    lo,hi=_SAI_STEPS-1.137,_SAI_STEPS+1.137
    # The low concrete trail bifurcates at a small river works barrier.
    z=np.unique(np.r_[np.arange(200.,266.,.56),200.,204.,209.,212.,229.,231.,234.,
                      236.,239.,243.,245.,247.,266.])
    u=_riverside_x(k,z)
    r=_riverside_y(z)
    f=np.interp(z,[200.,210.,229.,247.,266.],[1.463,1.154,1.072,1.159,1.099])
    _levee_sweep(b,z,u-f,u+f,r+.025,r+.025,'cbbfae',PAVING,7)
    zp=z[z>=212]
    x=_riverside_x(k,zp);y=_riverside_y(zp)
    east=np.maximum(y,np.interp(zp,[212.,229.],[0,h]))
    left=x-2.176
    right=x+1.765+.255*np.clip((zp-260.)/6.,0,1)
    knee=np.interp(zp,[212,247,266],[-11.323,-11.323,s1])
    # On the left the shoulder tapers to the lower bank. On the right the same
    # profile opens into the raised grass terrace beyond the pedestrian fork.
    _levee_sweep(b,zp,left-3.846,left,np.zeros_like(x)-.042,y,'829342',MOSS,6)
    _levee_sweep(b,zp,left,right,y,y,'829748',MOSS,8)
    _levee_sweep(b,zp,right,knee,y,east,'9b9f4c',MOSS,18)
    _levee_sweep(b,zp,knee,k.top(zp)-.304,east,east,'91a04a',MOSS,16)
    # Two shallow, walkable slopes with the same end heights as the raised deck.
    b.metadata['curves'].extend([
        ['slope',-16.432,220.5,1.512,8.5,0,_SAI_RAMP,pi],
        ['slope',-20.046,256.5,1.46,9.5,0,_SAI_RAMP,0]])
    # Crest walkway and the second flight through the stone wall.
    q=zp[(zp>=229)&(zp<=247)]
    ramp=k.fp(q,_riverside_x(k,q)-1.918,_riverside_x(k,q)+1.473)
    b.walk(ramp.buffer(.015),_SAI_RAMP)
    side=np.r_[229.,np.arange(230.,306.,1.271),306.]
    plateau=np.interp(side,[229.,247.,266.,306.],[-11.323,-11.323,s1,s1])
    crest=k.fp(side,plateau+.226,k.toe(side)-.35)
    crest=crest.union(rect(s1-.027,lo+.224,s1+.618,hi-.224))
    topx=k.top(236.)
    length=5.186
    lowx=topx-length
    crest=crest.difference(rect(lowx,234.396,topx,237.604))
    steps(b,[lowx,h,236.],-pi*.5,2.974,20,(S_DECK-h)/20,length/20,
          c='958574',k=GRANITE,rails=True,margin=.221,edge='b5a795',base=True)
    b.walk(crest,h)
    # Second earthen shelf at the upper side of the short steps.
    post=np.array([266.,lo,hi,273.,280.,293.,304.,306.,314.,326.])
    for u,v in [(266.,lo),(hi,326.)]:
        q=np.unique(np.r_[u,v,post[(post>=u)&(post<=v)],np.arange(u,v,.244)])
        _levee_sweep(b,q,np.full_like(q,s0),np.full_like(q,s1),q*0,
                     np.interp(q,[266,306,326],[h,h,0]),'9b9f4c',MOSS,18)
    m=np.unique(np.r_[post,k.z[(k.z>=266)&(k.z<=326)],np.arange(266.,326.,.417)])
    g=np.interp(m,[266,306,326],[h,h,0])
    _levee_sweep(b,m,np.full_like(m,s1),k.top(m)-.304,g,g,'91a04a',MOSS,22)
    steps(b,[s0,0,_SAI_STEPS],-pi*.5,hi-lo,10,h/10,(s1-s0)/10,
          c='a08d75',k=GRANITE,rails=False,margin=.198,edge='b5a792',base=True)
    # Concrete landing flares into the lower towpath and the ramp.
    xleft=-24.293
    apron=Polygon([(xleft,266),(-21.216,266),(-20.574,267.11),(-20.313,268.379),
                   (s0,lo),(s0,hi),(-20.614,hi),(-21.524,271.186),(-23.773,271.71)])
    join=Polygon([(-21.306,265.992),(-18.786,265.992),(-19.372,267.222),(-20.492,268.653),
                  (-21.622,271.571),(-22.178,270.731),(-21.716,267.178)])
    q=np.unique(np.r_[np.arange(266.,353.,.832),266.,270.,276.,283.,296.,311.,331.,364.,403.,441.])
    x=_towpath(q)
    # A single, closely tessellated top without overlapping planes. Interval
    # boundaries are internal to the concrete and use identical world UVs.
    walk=unary_union([k.fp(q,x-1.113,x+1.113),apron,join])
    levels=np.r_[265.98,np.arange(266.25,273.9,.272),np.arange(274.,329.,1.362),442.]
    for a,v in zip(levels,levels[1:]):
        slab=walk.intersection(rect(-40.,a,-6.,v))
        if 265.<a<274.:
            for i in range(31):
                left=-25.+i*.25
                b.polygon(slab.intersection(rect(left,a,left+.25,v)),.025,'cbbfae',PAVING)
        else:
            b.polygon(slab,.025,'cbbfae',PAVING)
    # Sparse transverse saw cuts stay flush with the surrounding concrete.
    for v in np.arange(269.947,325.,4.524):
        x=_towpath(v)
        b.box([x,.026,v],[2.22,.003,.009],'afa28d',STONE)
    m=np.unique(np.r_[np.arange(266,306,.932),266.,270.,276.,283.,296.,306.])
    ground=k.fp(m,np.maximum(k.water(m)+1.327,_towpath(m)-1.153),np.full_like(m,s0-.211))
    ground=ground.union(rect(s0-.591,lo+.211,s0+.043,hi-.211))
    b.walk(ground)
    # Sign spans only the dead end. The unobstructed branch passes to the east.
    with b.at([-23.318,.023,266.539]):
        b.tube([[-.615,.002,0],[-.615,.627,0],[-.539,.683,0],[.539,.683,0],
                [.615,.636,0],[.615,.002,0]],.034,'5d665c',METAL,m=8)
        for s in TWO:
            b.box([s*.615,.012,0],[.237,.034,.42],'64625a',METAL)
            b.box([s*.615,.357,0],[.079,.052,.079],'e6d99a',METAL)
        b.box([0,.456,0],[1.135,.352,.05],'465454',METAL,bevel=.011)
        b.box([0,.456,.03],[1.086,.306,.024],'e7e1d2',METAL)
        b.label([0,.467,.048],1.006,.16,'この先通行止め','465254',ts='sans')
        b.barrier(0,0,2.118,.688)
    for j in TWO:
        b.barrier(lowx,236+j*1.456,.553,.361)
        b.barrier(topx,236+j*1.456,.582,.355)
        b.barrier(s0,_SAI_STEPS+j*1.111,.463,.281)
        b.barrier(s1,_SAI_STEPS+j*1.111,.463,.281)


def _fork_plants(b,k):
    # Small patched clusters of clover in the mown strip, for the low camera.
    h=_SAI_LEDGE
    for x,z,r in [(-19.986,273.628,.304),(-18.738,273.313,.296),(-21.165,274.192,.227),
                  (-21.244,272.418,.217),(-20.741,270.826,.142),(-20.1,267.619,.197),
                  (-18.749,264.971,.116),(-18.697,263.624,.183)]:
        hedge(b,[x,.093,z],[r,.123,r*.747],'708336',.843)
        for i in range(14):
            a=i*2.4
            b.ellipsoid([x+r*.747*cos(a),U(.148,.211),z+r*.69*sin(a)],
                        [.02,.016,.021],'fff3cf',BLOOM,m=5,n=3)
    for v in np.arange(212.,325.,1.214):
        x=k.x(v,1.472)
        grass(b,[x,.001,v],[.393,.814],25,'849445',U(.148,.283))
        if 244<v<273.2 or (v<244 or v>284) and rnd()<.28:
            x=min(x,_towpath(v)-1.606)
            hedge(b,[x,U(.121,.336),v],[U(.424,.742),U(.412,.661),.799],
                  choose(['658237','6f8835','54763b']),.791)
        if v>271:
            x=_towpath(v)+1.413
            grass(b,[x,.005,v],[.256,.637],12,'8f9944',U(.082,.149))
        # Individual cobbles on the sloped riprap leading down to the water.
        if 252<v<298:
            for j in range(7):
                dx=U(.082,.976)
                s=U(.123,.234)
                b.ellipsoid([k.x(v,dx),-.977+.94*dx,v+U(-.671,.671)],[s,.67*s,1.546*s],
                            choose(['868173','98947f','7b8074','aba691']),STONE,m=7,n=4,irreg=.179)
        if v<257 and rnd()<.289:
            x=k.top(v)-3.414
            hedge(b,[x,h+.461,v],[.72,.779,1.035],'5e7836',.63)
    # Full-sized silhouettes leaning over the top of the dressed wall. Additional
    # trees are offset to the town side of the path to leave a clear walking lane.
    for z in [224.141,229.634,242.197,247.526,253.127,260.765,267.471,274.273,
              282.481,290.112,301.729,312.224,319.447]:
        x=k.top(z)+(.963 if z>263 else 4.617)
        y=S_DECK
        bush_tree(b,[x,y,z],U(7.32,9.743),U(3.828,5.226),CHERRY,.734,
                  tint=choose(['526d35','63823c','6a8b44']),bend=-.242)
        b.barrier(x,z,1.551,1.312)
    for i in range(43):
        z=U(222.,306.)
        if abs(z-236.)<2:continue
        x=k.top(z)-1.68
        y=U(2.021,3.569)
        center=V(x+.48*(y-2.68),y,z)
        scatter(b,center+np.random.uniform(-1,1,(26,3))*[.172,.375,.484],
                np.random.uniform(.164,.314,26),'5f7534',LEAF,growth=.244)


def _show_route(b,banks):
    west,k=banks
    _fork_land(b,k)
    _fork_plants(b,k)
    _weir(b,banks)
    _rockface(b,k)
    _spillway(b,west)
    points(b,episode=[-19.263,266.941,-.183,-.193,0],
           show=[-22.062,277.414,.001,-.091,0],
           weir=_aim([-21.942,0,272.917],[-47.628,-.962,263.17]),
           fork=_aim([-22.171,0,274.633],[-16.38,1.556,266.213]),
           terrace=_aim([-11.318,_SAI_LEDGE,271.882],[-25.377,1.371,265.571]))
    through=[k.lane(198.),[-18.718,204.],[-16.432,212.],[-16.432,229.],[-14.62,234.594],
             [-17.721,240.43],[-20.046,247.],[-20.046,266.],[-20.802,267.508],
             [-22.23,_SAI_STEPS],[-22.062,277.414],[-21.286,293.14],[-20.492,302.041]]
    link=[[-22.062,277.414],[-22.23,_SAI_STEPS],[-18.426,_SAI_STEPS],[-13.613,_SAI_STEPS],
          [-10.667,_SAI_STEPS],[-10.667,236.],k.crest(236.,2.765)]
    b.metadata['routes'].extend([[0,through,0],[0,link,S_DECK],[S_DECK,link[::-1],0],
                                 [0,through[::-1],0]])


def _rockface(b,k):
    """Close-set grey masonry beneath the mature cherries on the promenade."""
    h=_SAI_LEDGE
    # Each course shares its boundary with the previous one. Only the inner
    # arrises are relieved a few millimetres to catch the light.
    for lo,hi in [(215.,234.517),(237.483,314.)]:
        faces=[];colors=[];uv=[];points=[]
        for j in range(8):
            n=round((hi-lo)/.877)
            grid=np.linspace(lo,hi,n+1)
            grid[1:-1]+=np.random.uniform(-.092,.091,n-1)+.407*(j%2)
            for z1,z2 in zip(grid,grid[1:]):
                y0=h-.008+(S_DECK-h)*j/8
                y1=h-.008+(S_DECK-h)*(j+1)/8
                ring=A([[z1,y0],[z2,y0],[z2,y1],[z1,y1]])
                mid=ring.mean(0)
                cuts=np.vstack([ring,(ring-mid)*[.952,.91]+mid,mid[None]])
                relief=np.r_[[.016]*4,[.032]*4,U(.028,.048)]
                x=k.top(cuts[:,0])-k.run(cuts[:,0])*(S_DECK-cuts[:,1])/(S_DECK+.121)-relief
                piece=np.column_stack([x,cuts[:,1],cuts[:,0]])
                ind=len(points)
                points.extend(piece);uv.extend(cuts)
                for i in range(4):
                    v=(i+1)%4
                    faces.extend([[ind+i,ind+v,ind+i+4],[ind+v,ind+v+4,ind+i+4],[ind+i+4,ind+v+4,ind+8]])
                c=C(choose(['746e60','746e64','6e6d62','77726c','827870','706b67']))*U(.943,1.024)
                colors.extend([c*.862]*4+[c]*5)
        b.add(points,faces,colors,STONE,uv=uv,extra=.264)
    # Low rough grass near both edges of the sloping walk.
    for z in np.arange(224.114,265.633,.711):
        x=_riverside_x(k,z)
        y=_riverside_y(z)
        for j in TWO:
            grass(b,[x+j*1.322,y+.008,z],[.223,.455],18,'8f9846',U(.094,.194))
        if z>249 and rnd()<.667:
            hedge(b,[x-2.641,y+.178,z],[.674,.541,.654],choose(['668038','587239','72983c']),.613)
    for v in np.arange(238.2,298.37,2.17):
        x=k.top(v)-2.683
        if rnd()<.791:
            hedge(b,[x,h+.324,v],[.702,.611,.899],choose(['587037','627339','496331']),.715)
        grass(b,[x-.463,h+.021,v],[.541,1.033],38,'7a922d',.167)
        if abs(v-_SAI_STEPS)>2:
            grass(b,[_SAI_RISE+.312,h+.013,v],[.392,1.171],20,'879f4a',.137)
    for z in np.arange(270.7,302.,.632):
        x=_towpath(z)
        grass(b,[x-1.246,0,z],[.144,.433],12,'869948',U(.071,.126))
        for j in range(4):
            v=z+j*.158
            # The curved, sloped cobble gutter immediately outside the low walk.
            x=k.water(v)+1.211
            b.ellipsoid([x,.009,v],[.146,.068,.102],choose(['959181','7f7e74','8d897a']),
                        STONE,m=7,n=4,irreg=.179)
    # A low riverbank wash of reed tufts, set back from the eye point.
    for z in np.arange(273.,286.,.42):
        grass(b,[k.water(z)+.794,-.29,z],[.22,.389],14,'8da342',U(.216,.399))


def _spillway(b,k):
    """Stone river return and water from the west-bank outlet."""
    z=np.arange(146.,198.,1.)
    x=k.water(z)
    lip=np.interp(z,[146.,153.,181.,196.],[-.14,.761,.733,-.14])
    pts=k.fp(z,x-1.662,x+lip)
    b.slab(pts,S_WATER-.287,.174,'605f54',STONE)
    for v in np.arange(147.4,196.2,1.151):
        x=k.water(v)-.291
        hedge(b,[x,.233,v],[.538,.318,.722],'637739',.447)
        centers=V(x,.428,v)+np.random.uniform(-1,1,(6,3))*[.439,.17,.6]
        scatter(b,centers,.168,choose(['d4999f','de9a91','e7aa86']),BLOOM,growth=.34)
    z=168.347
    x=k.water(z)+.694
    b.box([x,-.412,z],[1.551,1.15,2.233],'737065',STONE)
    b.box([x+.836,-.432,z],[.172,.544,1.112],'414943',STONE)
    u,v=np.meshgrid(np.linspace(-.5,.5,15),np.linspace(0,1,19))
    p=np.stack([x+.92+v*.649,-.349-.761*v**1.641,z+u*(1.024+.874*v)],2)
    b.grid(p,'a7caca',CASCADE,uv=np.stack([u+.5,v],2),group='glass')
    for j in range(15):
        b.ellipsoid([x+1.608,S_WATER+.047,z+U(-.939,.941)],[.316,.079,.226],
                    'b8d6d5',FOAM,m=7,n=3)


def _sai_routes(b,banks):
    west,east=banks
    deck=S_DECK
    def both(bank,z1,z2):
        return (bank.crossing(z1,-1)+bank.section(z1,z2)+bank.crossing(z2))
    def promenade(bank):
        z=bank.stairs[-1]
        return (bank.crossing(20,-1)+bank.section(20,z)+bank.crossing(z)+bank.section(z,20,deck,1.714))
    routes=[]
    for sign in TWO:
        routes.append([deck,[[x,float(_rz0(x))+sign*8.67] for x in np.arange(-69.,70.,1.)],deck])
    routes.append([deck,[[-70,0],[70,0]],deck])
    for bank in banks:
        routes.append([deck,both(bank,-20,20),deck])
        routes.append([deck,promenade(bank),deck])
        routes.append([0,bank.section(bank.limits[0]+2,bank.limits[1]-2),0])
        routes.append([deck,bank.section(bank.upper[0]+2,bank.upper[1]-2,deck,2.765),deck])
    # A single continuous walk, crossing the deck and passing beneath it twice.
    route=(both(west,-20,20)+west.section(20,8.67,deck,1.714)+
           east.section(8.67,20,deck,1.714)+both(east,20,-20)+
           east.section(-20,-8.67,deck,1.714)+west.section(-8.67,-20,deck,1.714))
    routes.append([deck,route,deck])
    routes.append([0,[[5.046,49.42]]+east.section(49.42,20)+east.crossing(20),deck])
    b.metadata['routes']=routes


def saigawa():
    b=location('saigawa','犀川大橋・犀星のみち',_aim([5.046,0,49.42],[.17,5.37,0]),fov=54,
               shadow=36,mist=.00204,far=353)
    b.metadata.update(layered=True,water=S_WATER,waterTint=[.113,.346,.334],followShadow=True)
    data=geography('area_saigawa')
    banks=[_Saibank(data,s) for s in TWO]
    west,east=banks
    _river(b,banks)
    deck,avoid=_deck(b)
    high=[deck]
    for bank in banks:
        low,up=_sai_ground(b,bank)
        b.walk(low)
        high.append(up)
    _sai_roads(b)
    _sai_town(b,data,banks)
    _saisei(b,banks)
    _staging(b,banks)
    # The roadway sits slightly below the sidewalks. Lower walkers remain on
    # their own walk map while passing beneath this third elevation.
    carriageway=rect(-S_HALF+.075,-S_ROAD+.046,S_HALF-.075,S_ROAD-.046)
    b.walk(carriageway.difference(unary_union(avoid)),S_DECK-.126)
    b.walk(unary_union(high).difference(unary_union(avoid+[carriageway])),S_DECK)
    points(b,bank=_aim([-34.8,0,51.65],[-5.6,5.331,0]),
           deck=_aim([28.65,S_DECK,9.536],[.1,S_DECK+2.6,6]),
           gate=_aim([38.716,S_DECK,6.289],[22.117,7.032,.091]),
           lamp=_aim([7.952,S_DECK,9.859],[6.1,7.94,7.4]),
           bay=_aim([14,S_DECK,9.066],[15.57,4.6,11.2]),
           east=_aim([18.54,0,1.91],[-10,1.2,-3.01]),
           shore=_aim([9.661,0,40.824],[-1,5,0]),
           downstream=_aim([28.311,0,-46.35],[1,5.6,0]),
           west=_aim([-31.779,S_DECK,-15.3],[.1,9.71,-.06]),
           span=_aim([-37.854,S_DECK,25.6],[2,5.674,1.11]),
           stairs=_aim([13.14,0,22.7],[23.441,4.673,20.22]),
           crest=_aim([25.33,S_DECK,20.01],[-14.24,1.52,36.717]),
           sakura=_aim([-.315,S_DECK,211.51],[5.411,6.663,160]),
           promenade=_aim([4.632,S_DECK,146.578],[2.8,5.933,157.845]),
           phone=_aim([5.197,S_DECK,150.41],[3.052,5.895,152.31]),
           willow=_aim([-31.864,0,45.84],[-35.09,2.877,36.341]),
           arcade=_aim([60.019,S_DECK,6.541],[93.2,S_DECK+1.855,4.718]),
           nomachi=_aim([-53.43,S_DECK,-7.52],[-47.3,S_DECK+2.29,-12.767]),
           cycle=_aim([7.214,S_DECK,9.414],[9.72,5.369,10.528]),
           upstream=_aim([-13.32,S_DECK,10.62],[-22.2,3.256,60.2]),
           meadow=_aim([-12.25,0,177.084],[.212,5.151,135.6]))
    _sai_routes(b,banks)
    _show_route(b,banks)
    _sai_poles(b)
    return b
