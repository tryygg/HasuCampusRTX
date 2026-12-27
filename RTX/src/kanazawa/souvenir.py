"""Owaricho crafts, the Forus shop floor and the mystery cafe in Morinosato."""
from streetside import *
from workshops import stitch,LINENS


# Shared by the craft shop and café fittings only.
_OLD_GOLD="b48943"
_WARM_GOLD="e5be72"
_DARK_BRASS="77532c"
_IRON="4a4441"
_NICKEL="bfbdaf"


def _craft_wire(b,path,r,c,k=BRASS,m=7):
    """Bent wire, with the closing section aligned on a loop."""
    pts=A(path,dtype=float)
    t=norm(np.gradient(pts,axis=0))
    if np.linalg.norm(pts[-1]-pts[0])<1e-8:
        t[-1]=t[0]=norm(pts[1]-pts[-2])
    axes=A([X,Y,Z,norm(V(.71,.39,.48))])
    axis=axes[np.argmin(np.max(np.abs(t@axes.T),axis=0))]
    side=norm(np.cross(t,axis));up=norm(np.cross(side,t))
    a=np.linspace(0,tau,m+1)[None,:,None]
    n=side[:,None]*np.cos(a)+up[:,None]*np.sin(a)
    radius=np.broadcast_to(A(r),len(pts))
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    uv=np.stack(np.meshgrid(a.ravel()*radius.max(),d),axis=-1)
    b.grid(pts[:,None]+radius[:,None,None]*n,c,k,uv=uv,n=n)


def _fitting(b,p,r=.003,c=_WARM_GOLD):
    # Front-facing domed brass fastener with an actual screwdriver slot.
    with b.at(p):
        disc(b,[0,0,r*.54],r,r*.887,c,BRASS,m=10)
        b.box([0,0,r*.581],[r*1.375,r*.21,r*.16],_DARK_BRASS,METAL,rz(.515))


def _shop_aprons(b,w,d,length):
    # Pots, step stones and hanging signs on the two neighbouring facades.
    # Keep a narrow physical apron without blocking either end of the lane.
    edge=.5*(w-.84)
    for s in TWO:
        b.barrier(s*(edge+length*.5)*.5,d*.5+.758,length*.5-edge+.116,1.093)



def folding_fan(b,p,r,j):
    """Real pleats between the guard sticks, including the printed gold borders."""
    with b.at(p):
        a=np.linspace(1.021,-1.021,39)
        wave=np.arange(len(a))%2
        ray=np.stack([np.sin(a),np.cos(a),wave*.036],1)
        # Preserve the two original palette draws for all 24 fans.
        base=choose(["d5a24f","deb669","f6ddb1","e2b860"])
        color=choose(["366559","3d475d","883c31","e8cb82","d7d2bd","53638e"])
        for lo,hi,c,k in ((.413,.474,base,WASHI),(.474,.503,GILT,BRASS),
                          (.503,.927,color,SILK),(.927,.963,base,WASHI),(.963,.986,_WARM_GOLD,BRASS)):
            b.grid([ray*r*lo,ray*r*hi],c,k,shade=np.tile(.903+.121*wave,2))
        for i in range(0,len(a),2):
            outer=i in [0,len(a)-1]
            b.rod([0,0,-.002],ray[i]*r*(1 if outer else .518),r*(.013 if outer else .006),
                  DARK if outer else "734027",WOOD,m=7 if outer else 5,cap=outer)
        # Split every motif at the same folds as the paper. Linear interpolation
        # within a leaf keeps the painted petals on the actual accordion surface.
        def petal(u,q,width,height,slope,h,tint,n=11,flower=False):
            half=width/(q*(a[0]-a[1]))
            lo=max(.021,u-.999*half)
            hi=min(len(a)-1.021,u+.999*half)
            if hi<=lo:return
            f=np.unique(np.r_[np.linspace(lo,hi,n),np.arange(np.ceil(lo),hi)])
            v=(f-u)/half
            z=np.floor(f).astype(int)
            dir=ray[z]+(ray[z+1]-ray[z])*(f-z)[:,None]
            def line(side):
                shape=1+.217*np.cos(5*np.arccos(v)+side*.73) if flower else 1.
                d=q+slope*v+side*shape*height*np.sqrt(1-v*v)
                return r*d[:,None]*dir+[0,0,h]
            b.grid([line(-1),line(1)],tint,WASHI)
        for i,u in enumerate(np.linspace(3.904,34.096,7)):
            q=.718+.073*cos(i*2.107+j*1.308)
            size=.065*(.88+.18*cos(i))
            tint=("f7dfaa","ffc5ad","fff3db","8faa70","eacb77")[(i+j*3)%5]
            petal(u+2.637,q,.063,.022,-.037,.001,"659165",9)
            petal(u,q,size,size,.008,.0018,tint,23,True)
            petal(u,q,.014,.015,0,.0027,_WARM_GOLD,7)
        disc(b,[0,0,.013],.011,.028,GILT,BRASS,m=14)
        _fitting(b,[0,0,.013],.0057,_OLD_GOLD)


def _yao_hinge(b,x,y,z):
    with b.at([x,y,z]):
        b.rod([0,-.088,0],[0,.088,0],.008,_DARK_BRASS,BRASS,m=10,cap=True)
        for i in range(5):
            lo=.032*i-.08
            b.rod([0,lo,0],[0,lo+.03,0],.016,(_OLD_GOLD,_WARM_GOLD)[i%2],
                  BRASS,m=12,cap=True)
        for s in TWO:
            b.rod([0,s*.083,0],[0,s*.092,0],.019,_WARM_GOLD,BRASS,m=11,cap=True)


def _yao_gold_screen(b,y):
    # Match the fan arrangement and original location on the upper mat.
    # Measure along the physical leaf so hinges coincide where the yaw changes.
    pitch=.831
    yaw=.395
    r=.5*pitch/cos(yaw)
    for i in range(6):
        x=.47+(i-2.5)*pitch
        a=yaw*(-1)**i
        with b.at([x,y,-4.481],a):
            b.box([0,.981,0],[2*r-.006,1.952,.047],"45312a",WOOD,bevel=.006)
            b.box([0,.982,.024],[2*r-.034,1.903,.014],"ad7439",SILK)
            # Contiguous leaf squares, with a tiny variation in gold colour,
            # no dark cracks or texture seams at the tile boundaries.
            sx=(2*r-.056)/6
            sy=1.878/13
            for u in range(6):
                for v in range(13):
                    tint=C("e6b664")*(1+.018*sin(i*.597+u*14.931+v*1.362))
                    b.box([(u-2.5)*sx,.982+(v-6)*sy,.032],[sx,sy,.006],tint,WASHI)
            for s in TWO:
                b.box([s*(r-.031),.981,.036],[.009,1.878,.009],_WARM_GOLD,BRASS)
                b.box([0,.982+s*.933,.036],[2*r-.061,.008,.008],_WARM_GOLD,BRASS)
                b.box([s*(r-.036),.027,0],[.063,.047,.059],_OLD_GOLD,BRASS,bevel=.004)
                for u in TWO:
                    # Open L-shaped brass corners on the front and reverse.
                    for face in TWO:
                        with b.at([s*(r-.038),.982+u*.942,.037*face],0 if face>0 else pi):
                            b.box([-.036*s*face,0,0],[.106,.022,.009],_OLD_GOLD,BRASS)
                            b.box([0,-.047*u,0],[.025,.075,.009],_OLD_GOLD,BRASS)
                            _fitting(b,[0,0,.005],.006)
                            _fitting(b,[0,-.076*u,.005],.004)
            with b.at([0,.981,-.025],pi):
                # Brocade on the back is fully visible from the upper landing.
                b.box(O,[2*r-.048,1.891,.009],"a79a71",SILK)
                b.box([0,0,.006],[2*r-.129,1.792,.008],"6c6650",SILK)
                for s in TWO:
                    b.box([s*(r-.059),0,.011],[.006,1.807,.008],_WARM_GOLD,BRASS)
                    b.box([0,.899*s,.011],[2*r-.117,.007,.008],_WARM_GOLD,BRASS)
                for j in range(3):
                    with b.at([0,(j-1)*.559,.014],rx(pi/2)):
                        b.ring(O,.121,.0035,_OLD_GOLD,BRASS,m=22,minor=5)
                        for k in range(4):
                            a0=tau*k/4
                            with b.at([.053*sin(a0),0,.053*cos(a0)],a0):
                                b.ellipsoid(O,[.034,.0037,.049],"a78f53",SILK,m=9,n=5)
            for side in TWO:
                if i==0 and side<0 or i==5 and side>0:continue
                for h in (.237,.985,1.724):
                    with b.at([side*(r-.043),h,.03 if side*a>0 else -.029],
                              0 if side*a>0 else pi):
                        b.box(O,[.076,.139,.013],_OLD_GOLD,BRASS,bevel=.005)
                        for u in TWO:_fitting(b,[0,u*.046,.008],.006)
            for j in range(5):
                v=.119+.356*j+.016*sin(2.816*i+.957*j)
                b.rod([0,v,.031],[0,v,.047],.014,_DARK_BRASS,BRASS,m=11)
                if j==4:
                    with detail_scope(b,"yao.upper.fan.%d"%i):
                        folding_fan(b,[0,v,.046],.293,i+j)
                else:folding_fan(b,[0,v,.046],.298+.009*cos(i+j),i+j)
        if i<5:
            sign=1 if a>0 else -1
            for h in (.237,.985,1.724):
                _yao_hinge(b,x+pitch*.5,y+h,-4.481-r*sin(a)+.032*sign)


def _yao_applique(b,r,profile):
    # Botanical lacquer details follow the shell all around to the back.
    # Narrow contour bands use the same interpolated radii as the main body.
    def surface(a,y,lift):
        w=np.interp(y,*np.transpose(profile))+lift
        return r*np.stack([w*np.sin(a),y,w*np.cos(a)],axis=-1)
    a=np.linspace(0,tau,87)
    for y,tint in ((.068,"604329"),(.101,_WARM_GOLD),(.138,"a1382d")):
        q=y+.011*np.sin(a*16)
        b.grid([surface(a,q,.008),surface(a,q+.019,.008)],tint,URUSHI,smoothx=True)
    # Short hand-painted branches and narrow leaves fill the shoulder and sides.
    for side in TWO:
        for j in range(4):
            u=np.linspace(0,1,24)
            y0=.181+.284*j
            def vine(v):return side*(.432+.182*j+1.843*v+.109*np.sin(v*12+j))
            def level(v):return y0+.414*v+.084*np.sin(v*8+j)
            p=surface(vine(u),level(u),.014)
            _craft_wire(b,p,r*(.003+.008*(1-u)),"967138",URUSHI,m=5)
            for k in range(6):
                v=(k+.231)/6.267
                f=np.linspace(-1,1,10)
                phi=vine(v)+side*f*.118
                y=level(v)+(-1)**k*.071*(f+1)
                w=.033*(1.027-f*f)
                tint=("648657","4e7457","c05645","ad4550","80a475")[(k+j*2)%5]
                b.grid([surface(phi,y-w,.018),surface(phi,y,.026),
                        surface(phi,y+w,.018)][::side],tint,URUSHI)
    a=np.linspace(-.856,.856,41)
    y=1.071+.263*(a/.856)**2
    for c,u in (("b24832",.024),("f7cf75",.047)):
        b.grid([surface(a,y+u,.019),surface(a,y+u+.018,.019)],c,URUSHI)


def painted_gourd(b,p,r):
    """Lacquered papier-mache folk daruma with a hand-placed pine and floral pattern."""
    with b.at(p):
        h=[(0,.527),(.055,.634),(.123,.721),(.255,.849),(.429,.929),(.62,.966),(.813,.968),
           (.995,.919),(1.172,.831),(1.46,.713),(1.606,.668),(1.752,.584),(1.884,.478),
           (1.967,.317),(2.014,.171),(2.032,.04),(2.031,0)]
        b.lathe(O,[(r*y,r*w) for y,w in h],"e0a326",WASHI,88 if r>.3 else 38)
        if r>.3:_yao_applique(b,r,h)
        with b.at([0,1.536*r,.62*r],rx(-.311)):
            b.ellipsoid(O,[r*.518,r*.397,.098*r],"fff2dc",WASHI,36,22)
            # Eyebrows, satin pupils and a tapered ink moustache.
            for s in TWO:
                with b.at([s*.194*r,.05*r,.087*r],rz(-.171*s)):
                    b.ellipsoid(O,[r*.063,r*.083,r*.024],"22252c",URUSHI,16,8)
                    b.ellipsoid([r*.023,r*.037,r*.018],[r*.015,r*.014,r*.008],IVORY,PAPER,12,6)
                    b.tube([[i*.098*r,(.135+.041*cos(i*1.33))*r,0]for i in np.linspace(-1,1,15)],
                           .023*r,"2d2424",URUSHI,m=6)
                tt=np.linspace(0,1,24)
                b.tube([[s*t*r*.338,(-.178+.034*sin(t*6.41)+.052*t*t)*r,(.113-.035*t*t)*r] for t in tt],
                       [r*(.01+.052*(1-t**3)+.031*sin(t*3.26)) for t in tt],"302623",WASHI,m=10,cap=True)
        for j in range(6 if r>.3 else 3):
            n=14 if j<3 else 11
            for a in np.arange(n)*tau/n+j*.401:
                y=.342+.265*j+U(-.055,.055)
                if abs((a+pi)%tau-pi)<(.65 if j>=3 else .408):continue
                w=np.interp(y,*np.array(h).T)
                with b.at(O,a):
                    with b.at([0,y*r,w*r],rx(.476 if j==0 else -.47 if j>2 else -.071)):
                        with b.at(O,rx(pi/2)):
                            hue=choose(["a32b3a","f7d666","a82e4a","e1645f","f2e2ad","4d7968"])
                            if r>.3:medallion(b,[0,0,0],r*U(.092,.161),hue,5)
                            else:b.rod(O,Y*.002,r*.104,hue,SILK,m=7,cap=True)
        with b.at([0,.674*r,.963*r]):
            b.tube([[0,-.442*r,-.125*r],[-.087*r,-.172*r,0],[.018*r,.175*r,0],[.02*r,.312*r,-.04*r]],.036*r,"785136",WOOD,m=8)
            for x,y in [(-.271,-.046),(.241,.05),(0,.235)]:
                for i in range(6):
                    b.ellipsoid([(x+.084*cos(i))*r,(y+.06*sin(i))*r,.017*r],
                                [.122*r,.078*r,.043*r],["315837","30745a","37664b"][i%3],URUSHI,m=10,n=6)


def _yao_mizuhiki(b,p,r,colour):
    """Three parallel, braided cords. The passages alternate over and under."""
    with b.at(p):
        t=np.linspace(.156,tau-.156,67)
        x=(np.sin(t)+2*np.sin(2*t))*.338
        z=(np.cos(t)-2*np.cos(2*t))*.338
        # Separate the strands in the plane of the paper rather than stacking
        # three rings with coincident centres at each crossover.
        x=np.r_[.748,.492,x,-.492,-.748]
        z=np.r_[-1.219,-.71,z,-.71,-1.219]
        h=np.r_[.048,.081,.134+.083*np.sin(3*t),.087,.049]
        v=norm(np.stack([np.gradient(z),0*x,-np.gradient(x)],1))
        center=np.stack([x,h,z],1)
        for j,c in enumerate([colour,_WARM_GOLD,"fff3da"]):
            path=r*(center+v*.061*(j-1))
            _craft_wire(b,path,r*.029,c,BRASS if j==1 else SILK,m=6)
            for a,i in ((0,1),(-1,-2)):
                b.rod(path[a],path[a]*.757+path[i]*.243,r*.037,_OLD_GOLD,BRASS,m=7,cap=True)


def _yao_pouch(b,r,tint):
    # A cinched neck gathered in silk rather than a smooth cylinder.
    t=np.linspace(0,tau,25)
    fold=np.sin(t*8)
    rows=[]
    for y,w,f in [(0,.651,.027),(.111,.914,.047),(.433,1,.071),(.894,.865,.106),
                  (1.231,.395,.052),(1.419,.631,.128),(1.458,.551,.131),(1.223,.348,.057)]:
        width=r*(w+f*fold)
        rows.append(np.stack([width*np.cos(t),r*y+0*t,.825*width*np.sin(t)],1))
    b.grid(rows,tint,SILK,smoothx=True)
    b.rod([0,1.161*r,0],[0,1.276*r,0],r*.376,col(tint,DARK,.38),CLOTH,m=17,cap=True)
    for j in range(2):
        b.ring([0,r*(1.174+j*.067),0],.487*r,.047*r,IVORY,SILK,m=19,minor=5)
    for s in TWO:
        _craft_wire(b,r*A([[0,1.201,.474],[s*.395,1.091,.536],
                           [s*.441,.716,.687],[s*.349,.546,.862]]),.041*r,"deab58",SILK,m=6)
        b.ellipsoid(r*V(s*.349,.556,.857),r*V(.121,.151,.11),_OLD_GOLD,BRASS,m=10,n=6)


def _yao_gift(b,kind,tint,ink,id):
    # All goods sit in partitioned trays. Each table slot keeps the original
    # linen palette draw and small stamped paper seal.
    b.box([0,.006,0],[.219,.012,.234],"f3e6c7",WASHI,bevel=.004)
    if kind==0:
        b.box([0,.018,-.003],[.198,.011,.204],C(tint)*.76,WASHI,bevel=.004)
        b.box([0,.025,-.003],[.186,.005,.193],"f9f0d8",WASHI)
        _yao_mizuhiki(b,[0,.028,.002],.069,("8c292d","405773","a75b42")[id%3])
    elif kind==1:
        c=("442421","a7322a","4a2d33")[id%3]
        _yao_bowl(b,[0,.012,-.014],.091,c,id,21)
    elif kind==2:
        earthenware(b,[0,.013,-.016],.073,.098,tint,(id+1)%5,19)
    elif kind==3:
        with b.at([0,.012,-.018],.088*sin(id)):
            _yao_pouch(b,.088,tint)
    elif kind==4:
        b.box([0,.041,-.014],[.19,.058,.181],tint,WASHI,bevel=.007)
        b.box([0,.081,-.014],[.195,.021,.186],C(tint)*.916,SILK,bevel=.005)
        b.box([0,.049,-.014],[.047,.087,.188],"efe6cd",WASHI,bevel=.002)
        b.box([0,.048,-.014],[.197,.093,.015],_OLD_GOLD,SILK,bevel=.003)
        b.rod([0,.094,-.014],[0,.097,-.014],.022,"b44e3d",URUSHI,m=10,cap=True)
    else:
        for j in range(2+id%2):
            foldedcloth(b,[0,.012+j*.029,-.018],.193,.166,col(tint,IVORY,.127*j),sin(id+j)*.038)
    b.box([0,.018,.095],[.139,.013,.033],"fff9df",WASHI)
    b.box([.021,.026,.095],[.062,.003,.006],"846244",WASHI)
    medallion(b,[-.043,.026,.095],.016,ink,5)


def giftpile(b,x,z,w,d):
    table(b,[x,0,z],w,d,h=.811,c="b48a59")
    with b.at([x,.811,z]):
        # Wood and brass trim run around the apron, including the rear and sides.
        for s in TWO:
            b.box([0,-.053,s*d*.5],[w-.04,.013,.007],_OLD_GOLD,BRASS)
            b.box([s*w*.5,-.053,0],[.007,.013,d-.04],_OLD_GOLD,BRASS)
        for t in TWO:
            for s in TWO:
                with b.at([t*w*.252,0,s*d*.247]):
                    tray(b,O,w*.486,d*.478,"ba8c57",WOOD)
                    for i in range(5):
                        b.box([(i-2)*w*.109,.032,0],[.009,.038,d*.429],"996b3e",WOOD)
                    for j in range(6):
                        b.box([0,.03,(j-2.5)*d*.084],[w*.439,.031,.009],"996b3e",WOOD)
                    for i in range(4):
                        for j in range(5):
                            u=(i-1.5)*w*.109;v=(j-2)*d*.084
                            if s==1:
                                kind=(0 if (i+j)%3 else 4) if t<0 else (1,2,2,1)[i]
                            else:
                                kind=(3,5,3,4,0)[j] if t<0 else (5,4,5,3)[i]
                            with b.at([u,.014,v]):
                                _yao_gift(b,kind,choose(LINENS),choose(LINENS),i*5+j)
        # A raised center platform leaves the four innermost trays accessible.
        for s in TWO:
            for u in TWO:
                b.box([s*.057,.094,u*.068],[.037,.173,.037],"704235",WOOD)
                b.box([s*.057,.043,u*.068],[.043,.047,.043],_OLD_GOLD,BRASS)
        b.box([0,.194,0],[.507,.038,.534],"683e2b",WOOD,bevel=.009)
        b.box([0,.215,0],[.476,.007,.478],"812e31",SILK)
        b.rod([0,.219,0],[0,.232,0],.173,"30221f",URUSHI,m=36,cap=True)
        b.ring([0,.23,0],.172,.0033,_OLD_GOLD,BRASS,m=36,minor=6)
        painted_gourd(b,[0,.232,-.006],.195)
        for j,x in enumerate([-.815,.762]):
            with b.at([x,.101,d*.487],rx(-.269)):
                b.box(O,[.247,.127,.011],"5a3727",WOOD,bevel=.005)
                b.box([0,0,.008],[.229,.108,.006],"f4e6c9",WASHI)
                b.label([0,.015,.013],.202,.052,("加賀水引","九谷焼")[j],_IRON,ts="serif")
                b.box([0,-.026,.013],[.188,.004,.003],_OLD_GOLD,BRASS)
            b.box([x,.023,d*.487],[.202,.051,.059],"623d2e",WOOD,bevel=.005)


def _yao_bowl(b,p,r,c,style,m=24):
    """Turned lacquer bowl. Both inside and foot remain visible in a stack."""
    profile=[(.004,0),(.004,.312),(0,.316),(0,.371),(.061,.378),(.089,.456),
             (.148,.623),(.244,.756),(.362,.873),(.521,.953),(.647,.989),
             (.743,1),(.758,.995),(.763,.976),(.755,.957),(.636,.942),(.496,.891),
             (.374,.803),(.264,.687),(.174,.505),(.132,.261),(.121,0)]
    with b.at(p):
        b.lathe(O,[(r*y,r*x) for y,x in profile],c,URUSHI,m=m)
        b.ring([0,.753*r,0],.981*r,.015*r,"bc9050" if style%3 else "372721",BRASS,m=m,minor=5)
        if style%2:
            for y,x in profile[6:11]:
                b.ring([0,y*r,0],x*r,.009*r,C(c)*.735,URUSHI,m=m,minor=4)
        else:
            b.ring([0,.064*r,0],.388*r,.013*r,_OLD_GOLD,BRASS,m=m,minor=4)


def _yao_kutani(b,x,y,tint,i,j):
    # A small hinged stand touches both the rim and the back of each plate.
    r=(.137,.129,.143,.132)[(3*i+j)%4]
    with b.at([x,y,-.267]):
        for s in TWO:
            u=.561*r*s
            _craft_wire(b,[[u,.004,-.164],[u,.151,-.072],[u,.011,.058],
                           [u,.009,.097],[u,.042,.096]],.0053,_OLD_GOLD,BRASS,m=7)
            b.rod([u,.002,.041],[u,.002,.108],.006,DARK,WOOD,m=7,cap=True)
        b.rod([-.59*r,.147,-.07],[.59*r,.147,-.07],.006,_DARK_BRASS,BRASS,m=9,cap=True)
        with b.at([0,.973*r,0],rx(1.233)):
            glaze=("faf3da","f0eeeb","1a667a","336d85","e3d1b2","e3e0d7")[(j+i)%6]
            ink="96d9d8" if glaze in ("1a667a","336d85") else tint
            # The center cartouche rests on the actual flat well, not on the rim.
            inner=[(0,.062),(.456,.062),(.596,.071),(.747,.108),(.867,.164),
                   (.973,.216),(.992,.228)]
            outside=[(.009,0),(.007,.331),(0,.347),(0,.411),(.038,.421),(.045,.574),
                     (.071,.738),(.125,.862),(.196,.989),(.216,1)]
            b.lathe(O,[(h*r,t*r) for h,t in outside]+[(h*r,t*r) for t,h in inner[::-1]],
                    glaze,PORCELAIN,m=34)
            b.ring([0,.215*r,0],r*.993,.0015,_WARM_GOLD,BRASS,m=33,minor=5)
            f=np.linspace(0,tau,56)
            wave=.036*np.cos((5+j%5)*f+.94*i)
            def band(u):
                v=np.interp(u,*np.transpose(inner))
                return r*np.stack([u*np.sin(f),v+.005,u*np.cos(f)],axis=1)
            motif=(i//2+j)%4
            if motif==0:
                # Indigo checker pattern, including the glazed valleys.
                for y0,y1 in ((.561,.679),(.679,.792),(.792,.921)):
                    t=np.arange(33)*tau/32
                    ids=np.arange(0,32,2)+(1 if y0==.679 else 0)
                    v=np.array([y0,y1])[:,None]*np.ones((1,33))
                    h=np.interp(v,*np.transpose(inner))+.006
                    xy=np.stack([v*np.sin(t),h,v*np.cos(t)],axis=-1)
                    b.add(r*xy,[(i,i+33,i+1) for i in ids]+[(i+1,i+33,i+34) for i in ids],
                          ink,GLAZE,normals=Y)
            elif motif==1:
                # Scalloped gold and blue rings.
                b.grid([band(u+wave*t) for u,t in [(.528,.2),(.647,1),(.729,1)]],ink,GLAZE)
                b.grid([band(.796+wave),band(.819+wave)],_WARM_GOLD,BRASS)
                b.grid([band(.848-wave*.3),band(.919-wave*.3)],ink,PORCELAIN)
            elif motif==2:
                u=.719+.121*np.sin(8*f+.248*j)
                b.grid([band(.469+wave*.1),band(.571+wave*.1),band(u)],ink,GLAZE)
                b.grid([band(u+.018),band(u+.042)],_OLD_GOLD,BRASS)
                b.grid([band(.901+.3*wave),band(.931+.3*wave)],ink,GLAZE)
            else:
                for n in range(11):
                    a0=f[:4]+n*tau/11
                    strip=[]
                    for u in (.533,.596,.715,.828,.911):
                        a1=a0+u**2*.79
                        h=np.interp(u,*np.transpose(inner))+.006
                        strip.append(r*np.stack([u*np.sin(a1),0*a1+h,u*np.cos(a1)],1))
                    b.grid(strip,ink,GLAZE)
            medallion(b,[0,r*.063,0],r*.417,ink,5+j%3,PORCELAIN)


def _yao_tag(b,x,y,z,i,j):
    with b.at([x,y,z],rx(-.302)):
        b.box(O,[.096,.048,.007],"eee8d6",WASHI)
        b.box([-.031,0,.004],[.017,.029,.003],("86534b","537481","9a7440")[i%3],SILK)
        for t in range(2):
            b.box([.011,.006-.012*t,.004],[.047-.005*((i+j+t)%3),.003,.003],"595249",PAPER)


def _yao_wares(b):
    with b.at([3.974,0,-1.67],-pi*.5):
        b.barrier(0,-.36,5.469,.914)
        b.box([0,.274,-.347],[5.147,.55,.714],"664231",WOOD)
        b.box([0,1.502,-.663],[5.177,1.969,.073],"504842",WOOD)
        for j in range(9):
            with b.at([(j-4)*.567,.289,.014]):
                b.box(O,[.558,.464,.029],"956b4e",WOOD,bevel=.007)
                b.box([0,0,.014],[.503,.406,.009],"836047",WOOD)
                for y in (-.17,.17):
                    b.box([0,y,.02],[.475,.021,.013],"ab7851",WOOD)
                for s in TWO:_fitting(b,[s*.061,.08,.021],.013,_OLD_GOLD)
                _craft_wire(b,[[-.061,.079,.022],[-.061,.038,.046],[0,.013,.047],
                               [.061,.038,.046],[.061,.079,.022]],.007,_IRON,METAL,m=7)
        for i in range(5):
            lev=.563+.396*i
            b.box([0,lev-.019,-.32],[5.219,.044,.643],"d2a577",WOOD)
            b.box([0,lev-.022,.002],[5.236,.041,.032],"7e553c",WOOD,bevel=.005)
            b.box([0,lev-.014,.019],[5.211,.004,.006],_OLD_GOLD,BRASS)
            for j in range(15):
                x=(j-7)*.333
                if i==3 and j%3==1:
                    painted_gourd(b,[x,lev+.003,-.214],.13)
                else:
                    tint=choose(["5f8e99","e5d8be","e5bc71","d4917e","968063","546e8b"])
                    if i%2==0:
                        _yao_kutani(b,x,lev+.003,tint,i,j)
                    elif (j+i)%3:
                        c=("8c211f","492221","ad3b31","272427")[(j+2*i)%4]
                        for t in range(2+j%2):
                            _yao_bowl(b,[x,lev+.003+t*.046,-.235],.121,c,t+j)
                    else:
                        earthenware(b,[x,lev+.003,-.234],.089,.164,tint,(j+i//2)%8,24)
                _yao_tag(b,x,lev+.029,-.042,i,j)
        for j in range(6):
            x=(j-2.5)*.999
            b.box([x,1.493,-.593],[.041,1.934,.082],"bda078",WOOD)
            for i in range(5):
                y=.563+.396*i
                b.box([x,y+.137,-.577],[.061,.109,.066],"805031",WOOD,bevel=.006)
                _fitting(b,[x,y+.144,-.541],.007)
                b.beam([x,y+.116,-.543],[x,y+.347,-.314],.033,.028,_OLD_GOLD,BRASS)
                b.box([x,y+.326,-.315],[.038,.037,.511],"673e31",WOOD)
        b.box([0,2.488,-.357],[5.226,.276,.481],"644330",WOOD)
        b.box([0,2.488,-.11],[5.154,.237,.029],"453936",WOOD)
        b.label([0,2.492,-.09],1.487,.176,"加賀のうつわ",IVORY,ts="serif")
        for x in (-1.804,-.696,.696,1.804):
            b.rod([x,2.341,-.211],[x,2.359,-.211],.066,_WARM_GOLD,MILK,m=16,cap=True)


def _yao_drawer(b,p,width,tint):
    # Tansu drawers below the upper glass-free display shelves.
    with b.at(p):
        b.box([0,.157,-.164],[width-.029,.302,.327],"573d30",WOOD,bevel=.006)
        b.box([0,.154,.008],[width-.022,.294,.045],"895339",WOOD,bevel=.009)
        b.box([0,.155,.031],[width-.064,.257,.009],"764831",WOOD)
        b.box([0,.222,.038],[.123,.057,.009],_DARK_BRASS,BRASS)
        b.box([0,.223,.046],[.112,.041,.012],"eddec1",WASHI)
        b.box([0,.223,.053],[.066,.008,.002],tint,PAPER)
        for s in TWO:
            disc(b,[s*.051,.149,.041],.019,.009,_OLD_GOLD,BRASS,m=11)
            _fitting(b,[s*.051,.15,.042],.006)
        t=np.linspace(-pi/2,pi/2,13)
        _craft_wire(b,np.stack([.052*np.sin(t),.149-.052*np.cos(t),.041+.029*np.cos(t)],1),
                    .006,"524337",METAL,m=7)
        for s in TWO:
            for d in TWO:
                x=s*(.5*width-.039);y=.157+d*.118
                b.box([x,y,.036],[.041,.038,.01],_DARK_BRASS,BRASS)
                _fitting(b,[x,y,.042],.005)


def _yao_open_drawer(b,p,w,tint):
    # In the restored tansu several drawers are pulled out, with a porcelain
    # dish standing just behind the brass handle.
    with b.at(p):
        b.box([0,.033,-.066],[w-.013,.036,.291],"613a28",WOOD)
        for sign in TWO:
            b.box([sign*(w*.5-.021),.084,-.071],[.024,.114,.27],"72472d",WOOD)
        b.box([0,.083,.079],[w-.021,.139,.026],"814f32",WOOD,bevel=.009)
        for s in TWO:
            b.box([s*.057,.103,.099],[.038,.055,.014],_DARK_BRASS,BRASS)
            _fitting(b,[s*.057,.122,.108],.004)
        _craft_wire(b,[[-.057,.095,.098],[-.057,.063,.123],[.057,.063,.123],
                       [.057,.095,.098]],.008,"473525",METAL,m=6)
        with b.at([0,.164,-.031],rx(1.229)):
            b.lathe(O,[(0,.001),(.005,.061),(.011,.092),(.022,.112),(.026,.109),
                       (.017,.089),(.011,.073),(.009,.001)],IVORY,PORCELAIN,m=24)
            b.ring([0,.023,0],.109,.0035,_WARM_GOLD,BRASS,m=20,minor=5)
            for t in range(9):
                with b.at(O,t*tau/9):
                    b.rod([0,.012,.076],[0,.017,.076],.009,tint,GLAZE,m=9,cap=True)


def _yao_shelves(b,p,a,w,rows,fabric,wood,title):
    # The same column pitch and palette sequence as the original furniture.
    with b.at(p,a):
        cols=round(w/.916)
        span=w/cols
        h=rows*.347
        tansu=not fabric and rows==6
        if tansu:
            for s in TWO:
                screen(b,[w*.25*s,1.041,.03],w*.5,.682,"67412b","c9dfdc",1.104,.767,True)
                b.box([s*.068,1.061,.073],[.031,.188,.027],_OLD_GOLD,BRASS,bevel=.007)
        cubbies(b,O,cols,rows,span,.347,.391,wood,C(wood)*.668)
        b.barrier(0,-.168,w+.264,.662)
        b.box([0,h+.034,-.191],[w+.083,.056,.459],"47332d",WOOD,bevel=.008)
        b.box([0,h+.117,-.196],[w-.03,.162,.101],"63412c",WOOD)
        b.label([0,h+.119,-.14],min(w-.117,.193*len(title)),.115,title,"f2cd93",ts="serif")
        for s in TWO:
            with b.at([s*w*.5,0,-.184],s*pi/2):
                b.box([0,h*.505,.014],[.391,h,.035],"67402b",WOOD)
                b.box([0,h*.505,.037],[.292,h-.159,.016],"865234",WOOD)
                for upright in TWO:
                    b.box([upright*.151,h*.507,.042],[.017,h-.14,.017],_OLD_GOLD,BRASS)
            for side in TWO:
                y=.084 if side<0 else h-.078
                b.box([s*(w*.5-.041),y,.027],[.117,.162,.018],"544235",METAL)
                for t in TWO:_fitting(b,[s*(w*.5-.043),y+t*.051,.037],.009)
        for j in range(rows+1):
            b.box([0,j*.347,.005],[w-.018,.014,.016],_OLD_GOLD,BRASS)
        for i in range(cols):
            x=(i-cols*.5+.5)*span
            for j in range(rows):
                y=.347*j+.019
                for k in range(-1,2):
                    tint=choose(["b46362","e9ca8c","b39a75","4d636c","6e4848","8a9882","c68347","7e4160"])
                    u=x+k*span*.296
                    if fabric and (i+j)%4!=1:
                        for t in range(R.randrange(3,8)):
                            foldedcloth(b,[u,y+t*.029,-.177],span*.257,.286,
                                        col(tint,IVORY,U(.025,.451)),U(-.053,.062))
                        b.box([u,y+.029*(t+1)+.002,-.093],[.055,.005,.041],tint,CLOTH)
                        continue
                    if not fabric and (j<2 or (tansu and j>3)):
                        q=[x+k*(span-.038)/3,y,0]
                        if tansu and (i*3+k+2*j)%4==1:
                            _yao_open_drawer(b,q,(span-.038)/3,tint)
                        else:_yao_drawer(b,q,(span-.038)/3,tint)
                        continue
                    if tansu:
                        _yao_bowl(b,[u,y,-.185],.126,"9a3329" if j==2 else "562520",k+i,21)
                        continue
                    kind=(k+2*i+j*3)%7
                    if fabric or kind==0:
                        with b.at([u,y,-.18],k*.238):
                            _yao_pouch(b,.106,tint)
                    elif kind in (1,3,6):
                        earthenware(b,[u,y,-.181],.094,.182+.03*(k+1),tint,(kind+i)%8,24)
                    elif kind==4:
                        b.box([u,y+.014,-.186],[span*.258,.021,.213],tint,WASHI)
                        with b.at([u,y+.124,-.208],rx(1.315)):
                            b.box(O,[.204,.014,.205],"ede3cc",WASHI,bevel=.004)
                            _yao_mizuhiki(b,[0,.011,0],.072,tint)
                    else:
                        _yao_bowl(b,[u,y,-.187],.116,"942c29" if kind==5 else "2d2323",i+k,20)
                if not tansu and (j>1 or fabric):
                    b.box([x,y-.021,.018],[.129,.038,.017],"efe3c7",WASHI)
                    b.box([x,y-.021,.027],[.08,.008,.003],"524135",PLAIN)


def _yao_joinery(b,length,h,side,upper):
    """Stepped shoulders, metal straps and pinned tenons on the visible posts."""
    n=round(length/(2.01 if side else 1.84))
    for u in np.linspace(-length/2,length/2,n+1)[1:-1]:
        with b.at([u,0,.086]):
            b.box([0,h-.212,.008],[.157,.309,.051],"54392c",WOOD,bevel=.006)
            b.box([0,h-.16,.032],[.281,.121,.058],"66422c",WOOD,bevel=.006)
            b.box([0,h-.242,.058],[.167,.056,.016],_DARK_BRASS,BRASS)
            for s in TWO:
                _fitting(b,[s*.058,h-.242,.068],.008)
                b.box([s*.114,h-.161,.055],[.027,.048,.039],"936442",WOOD)
            if not upper:
                b.box([0,.16,.006],[.139,.293,.072],"503528",WOOD,bevel=.005)
                for y in [.077,.257,2.31]:
                    b.box([0,y,.027],[.119,.081,.029],"534033",METAL)
                    for s in TWO:_fitting(b,[s*.039,y,.045],.008)
    if upper:
        b.box([0,2.489,.111],[length,.079,.12],"493128",WOOD)
        b.box([0,2.365,.141],[length,.049,.087],"674532",WOOD)
        if side:
            for x in (-3.577,-1.572,1.572,3.577):
                screen(b,[x,2.623,.133],1.481,.212,DARK,"e4ded4",.256,.104)
        b.box([0,.211,.132],[length,.336,.085],"745030",WOOD)
        b.box([0,.378,.17],[length,.039,.037],"4a2e24",WOOD)


def _yao_walls(b,w,d,h,y):
    for side in TWO:
        for i in range(2):
            with b.at([side*w/2,y*i,0],-side*pi/2):
                alcove(b,O,d,h,DARK,"284155" if not i else "913934",True)
                _yao_joinery(b,d,h,True,i)
                if i:
                    for z in np.arange(-5.069,5.11,1.017):
                        screen(b,[z,1.349,.116],1.017,2.031,DARK,"f6ebdb",.262,.228)
    with b.at([0,0,-d*.5]):
        alcove(b,O,w,h,DARK,"334959")
        _yao_joinery(b,w,h,False,False)
        for i in range(4):
            screen(b,[i*1.011-1.513,1.136,.166],1.011,2.196,DARK,"e7dfcb",.241,.448)
    for t in TWO:
        with b.at([0,y,t*d*.5],pi if t==1 else 0):
            alcove(b,O,w,h,DARK,"913834")
            _yao_joinery(b,w,h,False,True)
            for i in range(7):
                if t==1 or i in (0,6):
                    screen(b,[(i-3)*1.198,1.366,.127],1.198,2.084,DARK,"fff1d2",.244,.239)
            if t<0:
                # The red plaster and the small air conditioner above the gold screen.
                with b.at([-.734,2.324,.151]):
                    b.box(O,[1.534,.378,.246],"dfd7c5",METAL,bevel=.041)
                    b.box([0,-.107,.118],[1.418,.097,.019],"796d5e",METAL)
                    for j in range(3):
                        b.box([0,-.121+.022*j,.128],[1.371,.011,.029],"e9dcc3",METAL,rx(.11))
                    b.box([.606,-.011,.128],[.117,.023,.004],"899378",METAL)


def _yao_spots(b,h,y):
    # Track fittings on the lower sales floor, small flush lamps upstairs.
    for s in TWO:
        with b.at([.857+s*2.081,h-.098,0]):
            b.box(O,[.064,.053,11.433],"3b3432",METAL,bevel=.007)
            for i in range(6):
                with b.at([0,-.012,(i-2.5)*2.008],rz(.47*s)):
                    b.rod(O,[0,-.103,0],.019,_IRON,METAL,m=10)
                    b.rod([0,-.082,0],[0,-.221,0],.062,"302c2c",METAL,m=14,cap=True)
                    b.rod([0,-.213,0],[0,-.24,0],.059,_DARK_BRASS,BRASS,m=14,cap=True)
                    b.rod([0,-.239,0],[0,-.242,0],.05,"ffe7bd",MILK,m=14,cap=True)
        for j in range(5):
            with b.at([s*2.36+.23,y+h-.026,(j-2)*2.622]):
                b.rod([0,.036,0],[0,-.023,0],.089,"b6a584",METAL,m=15,cap=True)
                b.rod([0,-.021,0],[0,-.032,0],.063,"ffeacd",MILK,m=14,cap=True)
        b.box([s*3.359+.472,y+h-.077,0],[.138,.173,12.973],"473025",WOOD)
    for x in np.arange(-4.318,4.61,.547):
        b.box([x,y+h-.013,0],[.023,.021,12.924],"422d25",WOOD)


def _yao_stair(b,dx,start,end,y):
    # Original seventeen tread centers and the full two-way route are retained.
    with b.at([dx+.817,0,(start+end)*.5],pi/2):
        width=start-end
        for side in TWO:
            u=side*(width*.5-.061)
            b.box([u,1.437,.019],[.113,2.857,.117],"422d24",WOOD)
            for h in (.214,2.427):
                b.box([u,h,.077],[.126,.131,.025],_DARK_BRASS,METAL)
                for d in TWO:
                    _fitting(b,[u+.031*d,h,.093],.008)
        for h in (.117,2.482,2.714):
            b.box([0,h,.041],[width-.049,.082,.069],"623e2c",WOOD)
        for u in (-.932,.921):
            b.rod([u-.463,.65,.113],[u+.463,.65,.113],.029,"6d452f",WOOD,m=12,cap=True)
            b.rod([u-.463,2.316,.113],[u+.463,2.316,.113],.029,"6d452f",WOOD,m=12,cap=True)
            for s in TWO:
                for h in (.65,2.316):
                    b.rod([u+s*.461,h,.113],[u+s*.494,h,.113],.031,_OLD_GOLD,BRASS,m=12,cap=True)
                b.rod([u+s*.324,2.326,.105],[u,2.483,.075],.004,_WARM_GOLD,SILK,m=6)
    b.barrier(dx+.858,-.461,.204,4.824)
    for i in range(17):
        # Half a millimetre of overlap seals the riser after chunk quantisation.
        z=start-.282*i
        lev=(i+1)*y/17
        b.box([dx,lev-.006,z-.023],[1.464,.016,.047],"af9267",BRASS)
        for j in range(2):
            b.box([dx,lev-.001,z-.063-.018*j],[1.449,.004,.011],"4c3628",SLATE)
        for s in TWO:
            b.rod([dx+s*.584,lev,z-.029],[dx+s*.584,lev+.004,z-.029],
                  .007,_DARK_BRASS,METAL,m=9,cap=True)
    for s in TWO:
        x=dx+s*.708
        for i in np.linspace(.5,16.5,5):
            with b.at([x,i*y/17,start-i*.282]):
                b.rod([0,.078,0],[0,.133,0],.042,"594334",METAL,m=12,cap=True)
                for h in (.137,.58,.857):
                    b.rod([0,h-.018,0],[0,h+.019,0],.027,_OLD_GOLD,BRASS,m=12,cap=True)
        for i in range(17):
            b.box([x-s*.052,(i+1)*y/17-.088,start-.282*i+.002],
                  [.086,.038,.009],_DARK_BRASS,BRASS)
            _fitting(b,[x-s*.052,(i+1)*y/17-.088,start-.282*i+.008],.007)
    for x0,z0,x1,z1 in ((dx+.827,end,dx+.827,start),(dx-.758,start,dx+.827,start)):
        n=max(2,int(np.hypot(x0-x1,z0-z1)/1.36)+2)
        for x,z in np.linspace([x0,z0],[x1,z1],n):
            with b.at([x,y,z]):
                b.rod([0,.051,0],[0,.13,0],.043,"633b25",WOOD,m=12,cap=True)
                for h in (.157,.913):
                    b.rod([0,h-.028,0],[0,h+.034,0],.029,_OLD_GOLD,BRASS,m=12,cap=True)
        b.beam([x0,y+.024,z0],[x1,y+.024,z1],.089,.05,DARK,WOOD,bevel=.006)


def _yao_drum(b,y):
    # Roped drum and beaters beside the applique on the display mat.
    with b.at([1.271,y+.047,-2.018],-.268):
        for s in TWO:
            b.box([0,.024,s*.128],[.419,.042,.038],"663720",WOOD,bevel=.006)
            for side in TWO:
                b.rod([s*.151,.039,.138*side],[s*.154,.197,.14*side],.02,"733b22",WOOD,m=11,cap=True)
        b.lathe(O,[(.072,.136),(.101,.175),(.213,.183),(.291,.17),(.303,.156)],
                "8a371f",URUSHI,m=40)
        b.rod([0,.287,0],[0,.318,0],.165,"e8be82",WASHI,m=36,cap=True)
        for h in (.112,.287):
            b.ring([0,h,0],.194,.014,"443027",URUSHI,m=36,minor=7)
            b.ring([0,h+.013,0],.192,.006,"bc9a58",SILK,m=36,minor=6)
        for i in range(16):
            with b.at(O,i*tau/16):
                b.rod([0,.292,.179],[0,.309,.179],.009,_WARM_GOLD,BRASS,m=8,cap=True)
                for s in TWO:b.rod([0,.286,.195],[s*.039,.107,.191],.0048,"cf8d4b",SILK,m=7)
        for j in range(2):
            z=.251+j*.048
            b.rod([-.302,.015,z],[-.02,.015,z],.014,"ce9149",WOOD,m=13,cap=True)
            b.rod([-.078,.015,z],[-.028,.015,z],.017,"592820",SILK,m=10,cap=True)


def _yao_curtain(b):
    # Six groups of three hand-sewn drops on the eaves of the Owaricho shop.
    # Interpolate the former 13 brightness samples over the new cloth width.
    tones=[U(.955,1.011) for i in range(13)]
    def strip(i,x,v):
        return np.stack([x*.254+v*.008*sin(.419*i),
                         2.597-.424*v-.012*(1-x*x)*v,
                         .454+v*(.016*np.sin(6*x+1.429*i)+.017*np.cos(4*x+i*.83))],-1)
    b.rod([-4.802,2.596,.449],[4.802,2.596,.449],.027,"483025",WOOD,m=14,cap=True)
    for i in range(18):
        with b.at([(i-8.5)*.524,0,0]):
            x,v=np.meshgrid(np.linspace(-1.,1.,15),np.linspace(0.,1.,10))
            points=strip(i,x,v)
            tint=C("f6eee6")*np.interp(i*12/17,np.arange(13),tones)
            b.grid(points,tint,CLOTH)
            for idx in (-1,0):
                _craft_wire(b,points[:,idx],.0043,"e7d8cd",SILK,m=5)
                b.box([x[0,idx]*.196,2.599,.441],[.063,.098,.047],"f5ebe2",CLOTH,bevel=.007)
            _craft_wire(b,points[-1],.006,"dbcbc2",CLOTH,m=5)
            if i%3==1:
                # Small navy shop-house emblem worked in the hem of the cloth.
                for line in ([[-.58,.738],[-.58,.607],[-.411,.607],[-.411,.521],
                              [.411,.521],[.411,.607],[.58,.607],[.58,.738]],
                             [[-.591,.714],[-.357,.714],[0,.714],[.357,.714],[.591,.714]]):
                    p,v=np.transpose(line)
                    _craft_wire(b,strip(i,p,v)+[0,0,.007],.009,"2d3641",SILK,m=5)
                for q in np.linspace(-.33,.33,5):
                    _craft_wire(b,strip(i,np.full(2,q),np.array([.568,.681]))+[0,0,.008],
                                .007,"2d3641",SILK,m=5)


def _yao_facade(b,w):
    _yao_curtain(b)
    b.box([0,4.553,0],[w+.186,3.022,.144],"efe9da",PAVING)
    for h in (3.19,3.672,5.266,5.93):b.box([0,h,.121],[w+.31,.134,.201],SUMI,WOOD)
    for x in np.linspace(-w*.472,w*.472,7):
        b.box([x,4.467,.118],[.113,2.411,.213],SUMI,WOOD)
    for s in TWO:
        b.box([s*2.219,4.441,.089],[1.358,1.539,.016],"b89874",SHOJI)
        for y in (3.991,4.417,4.997):
            b.box([s*2.219,y,.126],[1.398,.063,.096],"453029",WOOD)
        b.box([s*2.295,4.434,.116],[.054,1.403,.085],"3b302b",WOOD)
        # Front window slots and side jambs, viewed from both the street and shop.
        for edge in (.861,1.819,2.898,4.704):
            x=s*edge
            b.box([x,1.338,-.197],[.089,1.976,.084],"49322a",WOOD)
            for k in (.429,2.2):
                b.box([x,k,-.146],[.112,.119,.031],_DARK_BRASS,METAL)
                _fitting(b,[x,k,-.129],.011)
        b.box([s*1.854,.973,-.184],[1.939,.061,.108],"593b28",WOOD)
        b.box([s*1.854,1.951,-.186],[1.939,.071,.089],"583b28",WOOD)
        for x in (1.119,1.661):
            b.box([s*x,1.566,-.131],[.361,.369,.024],"efdfbc",WASHI)
            b.box([s*x,1.581,-.113],[.317,.168,.007],"725344",WASHI)
            b.label([s*x,1.581,-.106],.237,.083,"工芸" if x<1.3 else "金沢",IVORY,ts="serif")
    b.box([0,4.261,.281],[4.354,1.373,.169],"352721",WOOD,bevel=.021)
    b.box([0,4.261,.371],[4.207,1.236,.029],"354743",SLATE)
    for s in TWO:
        b.box([s*2.119,4.261,.38],[.071,1.286,.054],"584739",WOOD,bevel=.009)
        b.box([0,4.261+s*.618,.386],[4.147,.018,.021],_DARK_BRASS,BRASS)
        for u in TWO:_fitting(b,[2.116*u,4.261+s*.591,.412],.018)
    b.label([.017,4.22,.391],3.55,.731,"八百萬本舗","342119",ts="brush")
    b.label([0,4.25,.402],3.55,.731,"八百萬本舗","efbd57",ts="brush")
    for s in TWO:
        # Adjustable upward facing lamps on the sill.
        with b.at([s*.929,3.539,.285]):
            _craft_wire(b,[[0,.054,0],[0,-.083,.071],[0,-.148,.355],[0,-.096,.468]],
                        .022,_IRON,METAL,m=8)
            with b.at([0,-.083,.455],rx(-.578)):
                b.rod([0,-.024,0],[0,.123,0],.081,"342d2b",METAL,m=16,cap=True)
                b.rod([0,.123,0],[0,.135,0],.064,"ffd590",MILK,m=16,cap=True)
    # Suspended cast-bronze marker and its little copper gable.
    with b.at([3.18,4.664,.526],pi*.5):
        b.box([0,.471,-.059],[.078,.097,.756],"3b302a",WOOD)
        for s in TWO:
            b.beam([0,.611,0],[s*.317,.381,0],.059,.146,"8b6743",BRASS,bevel=.007)
            b.rod([s*.164,.427,0],[s*.164,.183,0],.012,_DARK_BRASS,METAL,m=8)
            with b.at(O,0 if s>0 else pi):
                disc(b,[0,0,.041],.246,.053,"6c5231",BRASS,m=32)
                disc(b,[0,0,.048],.205,.039,"403328",WOOD,m=31)
                b.label([0,0,.051],.243,.251,"八",_WARM_GOLD,ts="brush")
    # Shallow illuminated showcase behind the left glazing.
    with b.at([-3.781,0,-.429]):
        b.barrier(0,-.084,1.911,.602)
        b.box([0,1.312,-.146],[1.681,1.836,.041],"583924",WOOD)
        for s in TWO:b.box([s*.827,1.299,0],[.061,1.881,.254],"65472f",WOOD)
        for i in range(4):
            y=.415+i*.585
            b.box([0,y,0],[1.655,.047,.266],"986442",WOOD,bevel=.007)
            if i==3:break
            b.box([0,y+.552,-.027],[1.549,.023,.107],"ffeac7",MILK)
            for j in range(5):
                x=.312*(j-2)
                t=("eeebde","597475","cbc7a2","957143","865844")[(i+j)%5]
                if (i+j)%3:
                    earthenware(b,[x,y+.023,-.006],.103,.199+.041*(j%3),t,(2*i+j)%8,21)
                else:_yao_bowl(b,[x,y+.024,0],.114,"9a352a",j,21)
    with b.at([3.761,0,-.286]):
        for j in TWO:
            screen(b,[j*.45,1.313,0],.909,1.866,"3b2c24","e7d7bc",.876,1.977)
        b.box([-.333,1.497,.086],[.419,.574,.026],"e0d3bc",WASHI)
        b.label([-.329,1.476,.103],.206,.412,"加賀",_IRON,ts="brush",vertical=True)


def _yao_prints(b,x,shirt):
    """The two samples over the worktable: a cloth tote and a cotton tee."""
    with b.at([x,1.823,-2.744]):
        if shirt:
            # Wooden hanger, brass hook and a folded collar.
            _craft_wire(b,[[.031,.504,0],[.027,.54,0],[-.004,.556,0],[-.038,.527,0],
                           [-.033,.482,0],[0,.456,0],[0,.302,0]],.006,_OLD_GOLD,BRASS,m=8)
            for s in TWO:
                b.beam([0,.318,0],[s*.224,.233,0],.021,.017,"a2754d",WOOD,bevel=.004)
            u=np.linspace(-1,1,33)
            front=[]
            for side in TWO:
                rows=[]
                for t in np.linspace(0,1,10):
                    width=.203+.013*cos(t*6.284)
                    y=-.381+t*.698+.011*np.cos(8*u)*(1-t)
                    y-=t**4*(.092*u*u+(.077 if side>0 else .028)*np.maximum(0,1-(u/.472)**2))
                    z=.061-.027*u**8+.013*np.sin(9*u+t*2)*u**4
                    rows.append(np.stack([width*u,y,side*z],1))
                rows=A(rows)
                b.grid(rows[:,::-side],"f4eadc",CLOTH)
                front.append(rows)
                _craft_wire(b,rows[-1],.008,"d3c3a8",CLOTH,m=6)
                _craft_wire(b,rows[0],.0035,"d8cbb7",SILK,m=5)
            for s in TWO:
                i=0 if s<0 else -1
                b.grid([p[:,i,:] for p in front[::s]],"e7dac8",CLOTH)
                with b.at([s*.181,.206,0],rz(.914*s)):
                    theta=np.linspace(0,tau,29)
                    rows=[np.stack([w*np.cos(theta),0*theta+v,.056*np.sin(theta)],1)
                          for v,w in ((-.17,.083),(-.158,.086),(-.021,.092),(.042,.071))]
                    b.grid(rows,"f4eadc",CLOTH,smoothx=True)
                    _craft_wire(b,rows[0],.004,"d8cbb7",SILK,m=5)
            b.grid([p[-1] for p in front],"f0e3ce",CLOTH)
            for i in range(6):
                with b.at([.062*cos(i*tau/6),.067+.062*sin(i*tau/6),.063],rx(pi/2)):
                    medallion(b,O,.026,SUMI,5)
            with b.at([0,.132,-.063],pi):
                b.label(O,.133,.022,"KANAZAWA",_DARK_BRASS,ts="serif")
            b.barrier(0,0,.936,.382)
            return
        for z in (-.061,.059):
            _craft_wire(b,[[-.144,.192,z],[-.109,.482,z],[-.093,.535,0],[.093,.535,0],
                           [.109,.482,z],[.144,.192,z]],.014,"b09160",CLOTH,m=8)
        b.box(O,[.481,.533,.137],"efe1c6",CLOTH,bevel=.038)
        b.box([0,.235,0],[.485,.057,.141],"b29874",SILK,bevel=.014)
        b.box([0,.262,0],[.429,.014,.093],"715941",CLOTH,bevel=.006)
        for s in TWO:
            with b.at(O,0 if s>0 else pi):
                for t in TWO:
                    b.rod([t*.203,-.224,.068],[t*.203,.23,.068],.004,"b6a181",CLOTH,m=6)
                    _fitting(b,[t*.143,.222,.07],.009)
                b.box([0,-.204,.067],[.388,.029,.007],"3c5161",CLOTH)
        for i in range(6):
            with b.at([.142*cos(i*tau/6),.019+.141*sin(i*tau/6),.07],rx(pi/2)):
                medallion(b,O,.047,SUMI,5)
        with b.at([0,.01,-.071],pi):
            b.box(O,[.282,.287,.008],"435966",CLOTH,bevel=.004)
            b.box([0,.116,.007],[.278,.015,.006],"eed6ac",SILK)
            with b.at([0,-.008,.011],rx(pi/2)):
                _yao_mizuhiki(b,O,.109,"c24545")
        b.barrier(0,0,.708,.418)


def _yao_street(b,d):
    # Road between the original pavement and far curb. The surface is
    # continuous across the entire street, including the shop approaches.
    z=d*.5
    bed(b,0,z+5.369,39.81,6.693,"716761",SLATE,-.035,.036)
    for side in TWO:
        edge=z+5.369+side*3.302
        b.box([0,-.031,edge],[39.768,.013,.144],"847c71",GRANITE)
        b.box([0,-.027,edge-side*.377],[39.742,.006,.068],"e7e1d2",SLATE)
        for i in range(9):
            x=(i-4)*4.273+.681*side
            b.box([x,-.019,edge-side*.164],[.595,.016,.253],"4d4947",METAL)
            for j in range(12):
                b.box([x+.046*(j-5.5),-.008,edge-side*.164],[.022,.008,.204],"292b2e",METAL)
    for i in range(13):
        b.box([(i-6)*3.03,-.028,z+5.418],[1.427,.005,.095],"d9d4c8",SLATE)
    for x in (-15.417,-2.321,10.733):
        with b.at([x,-.026,z+6.516]):
            b.rod([0,-.012,0],[0,.011,0],.316,"4c4946",METAL,m=28,cap=True)
            for j in range(3):
                b.ring([0,.011,0],.146+j*.076,.005,"827567",METAL,m=26,minor=4)
            for i in range(12):
                with b.at(O,i*tau/12):
                    b.box([0,.013,.214],[.009,.007,.165],"75695c",METAL)
    # Dark posts with reflective cuffs stand just beyond the walkable curb.
    for i in range(15):
        with b.at([(i-7)*2.397,-.044,z+9.081]):
            b.rod(O,[0,.696,0],.044,"393b3b",METAL,m=12,cap=True)
            b.rod(O,[0,.075,0],.073,_IRON,METAL,m=12,cap=True)
            for v in (.467,.541,.619):
                b.rod([0,v,0],[0,v+.033,0],.046,"d4cabb",METAL,m=12)
    b.barrier(0,z+9.116,36.214,.687)


def _yao_flowers(b,s,z):
    """Two small orchid stands beside the shop window."""
    with b.at([s*3.911,-.044,z+.984],s*.073):
        b.lathe(O,[(0,.091),(.039,.127),(.237,.164),(.276,.164),(.284,.151),(.231,.139)],
                "ac794d",PORCELAIN,m=22)
        b.rod([0,.23,0],[0,.254,0],.147,"52402e",STONE,m=17,cap=True)
        for j in range(14):
            with b.at([0,.255,0],j*2.399):
                t=np.linspace(0,1,11)
                y=(.379+.049*cos(j))*np.sin(t*2.04+.041)
                x=(.218+.068*cos(j*1.733))*t+.018
                w=.042*np.maximum(.063,np.sin(t*pi))
                b.grid([np.stack([x,y-.022*abs(v)*w/.042,v*w],1) for v in (-1,0,1)],
                       ("416740","5a8047","385736")[j%3],SILK)
        for j in range(3):
            with b.at([0,.246,0],s*(j-1)*1.24):
                def stem(t):
                    return np.stack([.022*np.sin(3*t+j),(.653+.058*j)*np.sin(t*1.894),.243*t**2],-1)
                _craft_wire(b,stem(np.linspace(0,1,21)),.005,"527039",WOOD,m=6)
                for k in range(6):
                    u=.614+.071*k
                    with b.at(stem(u),(-1)**k*.621):
                        hue=("f7e5de","f6d9ea","efaccb")[(k+j+(s>0))%3]
                        for i in range(5):
                            with b.at(O,rz(i*tau/5)):
                                v=np.linspace(0,1,6)
                                b.grid([np.stack([t*.023*np.sin(.041+v*3.05),
                                        v*.053,.017*v*v+.006*abs(t)*np.sin(pi*v)],1) for t in (-1,0,1)],
                                       hue,SILK)
                        b.ellipsoid([0,0,.013],[.011,.013,.012],"d28349",GLAZE,m=8,n=5)


def yaoyorozu():
    w=9.68;d=13.04;h=2.874;y=3.052
    b=location("yaoyorozu","八百萬本舗",[.629,4.803,.146,-.135,0],shadow=22,fov=54)
    b.metadata.update(layered=True,sounds={"wild":.023,"shop":[[0,1.51,2.066]]})
    shelter(b,0,0,w,d,y+h)
    dx=-3.733;start=1.936;end=start-17*.282
    cut=rect(dx-.798,end,dx+.798,start+.009)
    walk=rect(-w/2+.268,-d/2+.236,w/2-.268,d/2-.252)
    b.walk(walk.difference(cut.buffer(.116)).union(rect(dx-.486,start-.147,dx+.486,start+.473)))
    paneled(b,0,0,w,d,c="77503a")
    _yao_walls(b,w,d,h,y)
    # Stairwell is open through the second storey. No painted or teleporting stair.
    for x,z,sx,sz in [((dx+.798+w/2)*.5,0,w*.5-dx-.798,d),((dx-.798-w/2)*.5,0,w*.5+dx-.798,d),
                      (dx,(end-d/2)/2,1.602,end+d*.5),(dx,(start+d/2)/2,1.602,d*.5-start)]:
        b.box([x,h+.078,z],[sx,.166,sz],"724533",WOOD)
        if sx<3:paneled(b,x,z,sx,sz,y,c="9a663c")
        else:tatami(b,x,z,sx,sz,y,c="eddaaa",trim="383038")
    b.box([0,y+h+.114,0],[w,.223,d],"76452d",WOOD)
    for z in np.linspace(-6.324,6.33,10):
        b.box([.929,h-.02,z],[7.682,.121,.115],DARK,WOOD)
        b.box([0,y+h-.01,z],[w,.141,.23],DARK,WOOD)
    gable(b,[0,y+h+.207,0],w+.572,d+.646,1.924,wood=DARK)
    shopfront(b,w,d,h,"八百萬本舗",wood="402d2a",fabric=None,opening=1.714,glass=2,lantern=False,sign=False)
    with b.at([0,0,d*.5+.252]):
        _yao_facade(b,w)
    lane(b,w,d,h,length=36,depth=9.832,city=True)
    _shop_aprons(b,w,d,36)
    _yao_street(b,d)
    for s in TWO:
        _yao_flowers(b,s,d*.5)
        b.barrier(s*(w*.5-.56),d*.5+.774,1.49,1.163)
    steps(b,[dx,0,start],0,1.48,17,y/17,.282,c="935c39",k=WOOD,rails=True,base=True,edge=None)
    b.box([dx+.817,1.424,(start+end)*.5],[.092,2.859,start-end],"314855",60)
    rail(b,[dx+.827,y,end],[dx+.827,y,start],c=DARK,top=OAK)
    rail(b,[dx-.758,y,start],[dx+.827,y,start],c=DARK,top=OAK)
    _yao_stair(b,dx,start,end,y)
    _yao_spots(b,h,y)
    giftpile(b,.225,.206,2.343,3.214)
    _yao_shelves(b,[4.284,0,3.727],-pi/2,4.017,6,True,OAK,"加賀小物")
    _yao_shelves(b,[-4.27,0,4.346],pi/2,3.058,6,False,"6a452e","工芸")
    _yao_shelves(b,[.391,0,-5.916],0,3.792,4,False,WALNUT,"金沢の贈り物")
    b.barrier(0,-6.389,4.508,.436)
    _yao_wares(b)
    b.rod([-.98,h,-2.749],[-.98,2.321,-2.749],.012,"c7b889")
    b.rod([-1.855,2.321,-2.748],[1.732,2.321,-2.748],.022,DARK,WOOD)
    b.rod([.978,h,-2.749],[.978,2.321,-2.749],.012,_OLD_GOLD,BRASS,m=9)
    for x in (-.98,.978):
        b.rod([x,2.298,-2.749],[x,2.343,-2.749],.033,_OLD_GOLD,BRASS,m=12,cap=True)
    _yao_prints(b,-1.103,False)
    _yao_prints(b,1.244,True)
    b.barrier(dx+.873,-.477,.255,2.795)
    b.metadata["lowBlocks"]=[[ *c, 2.27 ] for c in b.metadata["collision"]]
    b.metadata["collision"]=[]
    # The upstairs display sits on a mat in front of a gold fan screen.
    upper=walk.difference(cut.buffer(.231)).union(rect(dx-.579,end-.532,dx+.579,end+.168))
    upper=upper.difference(rect(-2.187,-4.982,3.267,-3.881)).difference(Point(.472,-2.661).buffer(1.347))
    b.walk(upper,y)
    _yao_gold_screen(b,y)
    b.box([.472,y+.021,-2.657],[2.18,.046,2.215],"edc278",TATAMI)
    for s in TWO:
        b.box([.472+s*1.062,y+.044,-2.657],[.055,.008,2.208],"543933",SILK)
        b.box([.472+s*1.039,y+.049,-2.657],[.004,.005,2.199],_OLD_GOLD,BRASS)
    b.rod([.472,y+.043,-2.657],[.472,y+.075,-2.657],.487,"472421",URUSHI,m=51,cap=True)
    b.ring([.472,y+.068,-2.657],.487,.005,_OLD_GOLD,BRASS,m=51,minor=6)
    painted_gourd(b,[.472,y+.075,-2.657],.791)
    _yao_drum(b,y)
    for i in range(2):
        x=-.812+i*2.417
        for j in range(2):
            b.box([x,y+.059,1.657+1.137*j],[.696,.093,.698],choose(LINENS),SILK,bevel=.041)
    for side in TWO:
        with b.at([dx+.877,0,side*.921-.477],pi*.5):
            b.box([0,1.481,0],[.841,1.619,.059],"593e31",WOOD)
            b.box([0,1.487,.04],[.78,1.555,.028],"f5e2b6",WASHI)
            for i in range(9):
                x=.21*sin(i*1.31)
                with b.at([x,.995+i*.134,.056],rx(.5*pi)):
                    medallion(b,O,.057+(i%3)*.031,choose(LINENS))
            b.label([0,1.974,.061],.32,.11,"加賀","583a26",ts="brush")
    for x in [-1.701,1.947]:
        for z in [-4.736,-1.889,1.132,4.221]:
            b.rod([x,h-.09,z],[x,h-.024,z],.124,"3f322f",m=12,cap=True)
            disc(b,[x,h-.06,z],.02,.02,"776257")
            b.rod([x,h-.102,z],[x,h-.09,z],.096,"fff1cf",MILK,m=14,cap=True)
            b.light([x,h-.149,z],4.71,"ffdeac",.713)
    for z in [-2.927,1.674]:
        lightslot(b,[.671,h+y-.316,z],1.275,1.179)
    points(b,front=[-1.41,13.458,-.209,.219,-.044],wares=[2.614,-2.711,-1.598,-.156,0],
           gifts=[.072,2.805,-.071,-.419,0],room=[.351,.612,-.052,-.197,y],daruma=[.774,-.506,.168,-.32,y])
    route=[[.063,8.921],[0,5.111],[-2.196,3.249],[dx,2.669],[dx,-5.329],[-2.491,-5.369],[-2.49,.364],[.631,.441]]
    b.metadata["routes"]=[[0,route,y],[y,route[::-1],-.044]]
    return b


# No character silhouettes or artwork. The shop uses original colour swatches and botanical emblems.
PALETTE=["e7a199","a65065","e6b361","a09dc9","6084b2","80bdd3","acc787","d593c3","cfa496","8a6f99","dd6a86","76b9a6"]


def flower_pin(b,p,r,j,quality=0):
    color=PALETTE[j%len(PALETTE)]
    with b.at(p):
        m=24+quality*8
        disc(b,O,r,.011,"c5b6a2",METAL,m)
        disc(b,[0,0,.002],r*.963,.007,IVORY,PAPER,m)
        disc(b,[0,0,.004],r*.914,.005,color,SILK,m)
        if quality:
            with b.at([0,0,.006],rx(pi/2)):
                medallion(b,O,.828*r,col(color,"fffaf1",.609),j%3+5)
            b.ring([0,0,.006],r*.961,.0016,"ddd6cd",METAL,32,5,rx(pi/2))
        else:
            disc(b,[0,0,.005],r*.49,.002,col(color,IVORY,.592),PAPER,m=7)


def hanging_goods(b,p,width,kind=0,full=False):
    with b.at(p):
        # A perforated wall with hooks, top header and two depths of packaged goods.
        b.box([0,1.011,-.049],[width,2.027,.09],"dcd9d2",METAL,bevel=.006)
        for s in TWO:b.box([s*(width*.5-.017),1.013,.036],[.034,2.022,.229],"958373",METAL,bevel=.004)
        for j in range(8):
            b.box([0,.281+j*.219,.012],[width-.012,.019,.036],"918a8c",METAL)
        b.box([0,1.937,.042],[width-.051,.264,.069],PALETTE[(kind*2+3)%12],WASHI)
        title=["ACCESSORIES","TRADING CARDS","缶バッジ","ACRYLIC","新着グッズ","ご当地限定","MUSIC"][kind%7]
        b.label([0,1.934,.093],min(width*.718,len(title)*.132),.122,title,"fff4ed",ts="sans")
        n=round(width/(.152 if full else .273))
        m=6 if full else 5
        for i in range(n):
            x=width*((i+.5)/n-.5)
            for j in range(m):
                y=(1.431/m)*(j+.5)+.294
                k=(i+j*3+kind)%12;c=PALETTE[k]
                w=min(width/n*.91,.195);h=min(.293,1.386/m*.895)
                b.rod([x,y+h*.431,-.006],[x,y+h*.431,.167],.0049,"b7b7b2",m=8)
                b.rod([x,y+h*.431,.166],[x,y+h*.431+.021,.177],.0049,"a8a098",m=8,cap=True)
                if (i+j)%3==0:
                    b.box([x,y-h*.463,.151],[w*.614,.019,.006],"f9edd2",PAPER)
                    b.label([x,y-h*.463,.155],w*.487,.012,["缶バッジ","新商品","ご当地"][i%3],DARK,ts="sans")
                b.box([x,y,.064],[w*.924,h,.087],col(c,"faf5f0",.718),WASHI)
                if full and i%3==1:
                    b.box([x,y,.107],[w*.981,h*.922,.006],"ba9682",PAPER,rz(.039))
                b.box([x,y,.119],[w,h,.016],col(c,"faf5f0",.602),PAPER)
                b.box([x,y+h*.316,.131],[w-.011,h*.092,.009],c,SILK)
                b.box([x,y-h*.377,.131],[w*.643,.008,.011],"ffffed",PAPER)
                if full:
                    b.box([x,y,.134],[w*.959,h-.007,.019],"f2ffff",GLASS)
                    b.box([x-.009,y-.009,.133],[w*1.002,h+.011,.009],"ebf6ff",GLASS)
                if kind%3==1:
                    b.box([x,y-.004,.141],[w*.674,w*.789,.012],c,SILK)
                    if full:
                        with b.at([x,y-.004,.149],rx(pi/2)):medallion(b,O,.04,IVORY,7)
                else:flower_pin(b,[x,y-.004,.142],w*.373,k,1 if full else 0)
                if full:
                    disc(b,[x,y+h*.43,.148],.007,.006,"45484e",m=12)
                    if (i+j)%4==0:
                        b.ring([x,y+h*.268,.152],.0137,.00194,"e8c981",BRASS,16,5,rx(pi/2))
                        b.box([x,y+.042,.151],[.005,.021,.003],GILT,BRASS)
                if kind in (1,4,6):
                    b.label([x,y-.009,.156],w*.559,h*.281,["金沢","星","花","旅","杜"][k%5],IVORY,ts="serif")
        b.box([0,.139,.13],[width,.25,.384],"d7d3cf",METAL)
        b.box([0,.063,.134],[width,.082,.397],"847c77",METAL,bevel=.005)
        price_rail(b,[0,.237,.329],width-.032,round(width/.447),"金沢限定")


def surprise_box(b,p,a,i):
    with b.at(p,a):
        b.box([0,.843,0],[.575,1.686,.669],"eceae6",METAL,bevel=.021)
        for n in range(2):
            with b.at([0,n*.785,0]):
                hue=PALETTE[(n+i)%12]
                b.box([0,.586,.353],[.519,.448,.096],"39383d",METAL,bevel=.019)
                b.box([0,.586,.405],[.491,.408,.014],hue,SILK)
                for j in range(5):flower_pin(b,[(j%3-1)*.144,.518+(j//3)*.137,.419],.061,j+i,0)
                b.box([0,.586,.42],[.51,.419,.036],"e6f8ff",GLASS,bevel=.016)
                b.box([0,.254,.353],[.522,.206,.112],hue,METAL,bevel=.021)
                disc(b,[-.108,.253,.422],.079,.054,"504e4a")
                disc(b,[-.108,.253,.449],.061,.048,IVORY)
                b.box([-.108,.253,.451],[.021,.132,.04],"eee8db",METAL,rz(-.821),bevel=.009)
                b.box([.118,.256,.417],[.141,.068,.017],"241f26",METAL,bevel=.005)
                b.box([.118,.25,.438],[.153,.071,.011],"88968e",GLASS,rx(-.331),bevel=.004)
                b.box([.117,.201,.435],[.161,.017,.052],"48443d",METAL,bevel=.005)
                disc(b,[.113,.321,.427],.029,.021,"c1bba7",METAL,24)
                b.box([.113,.32,.428],[.007,.042,.003],"423e38",METAL,rz(.181))
                b.box([.015,.746,.439],[.381,.074,.007],"f9ecda",PAPER)
                b.label([.017,.744,.444],.343,.049,["缶バッジ","花みくじ","旅のしおり","花暦","小さな庭"][(n+i)%5],
                        "533b34",ts="sans")
                for j in range(3):
                    x=(j-1)*.132
                    with b.at([x,.461,.437],rz(.201*j)):
                        tint=PALETTE[(j+3*i+n)%12]
                        b.ellipsoid(O,[.046,.045,.037],tint,GLAZE,14,8)
                        b.ring(O,.045,.0026,"ddd7ca",PLAIN,14,5)
                        b.ellipsoid([0,.017,0],[.045,.035,.037],"cfe6ee",GLASS,14,6)
        b.barrier(0,0,.578,1.133)


def mall_rail(b,p,q):
    """Segmented glass balustrade with clamped panels and stainless cap rails."""
    p=A(p,float);q=A(q,float)
    length=np.linalg.norm(p-q)
    n=max(2,int(length/1.29)+1)
    v=(q-p)/n
    b.rod(p+Y*1.059,q+Y*1.059,.037,"b8b7b0",METAL,m=24,cap=True)
    b.beam(p+Y*.077,q+Y*.077,.117,.091,"736e68",METAL,up=Y,bevel=.008)
    for i in range(n+1):
        o=p+i*v
        b.rod(o,o+Y*1.05,.023,"98988f",METAL,m=24,cap=True)
        b.rod(o,o+Y*.048,.061,"646460",METAL,m=24,cap=True)
        if i==n:continue
        start=o+v*.027;end=o+v*.973
        b.grid([[start+Y*.125,end+Y*.125],[start+Y*1.011,end+Y*1.011]],"bbd7db",GLASS)
        for f in (.039,.961):
            for y in (.241,.918):
                at=o+v*f+Y*y
                b.box(at,[.062,.043,.048],"a49f95",METAL,bevel=.005)


def price_rail(b,p,w,n,tag="新着"):
    with b.at(p):
        b.box(O,[w,.044,.016],"736863",METAL)
        b.box([0,.007,.009],[w-.013,.031,.006],"f1e6cf",WASHI)
        b.box([0,.016,.018],[w,.052,.006],"cfe0df",GLASS)
        for j in range(n):
            x=((j+.5)/n-.5)*w
            b.box([x,.0,.014],[.08,.026,.003],"fffaf0",PAPER)
            b.label([x,.001,.016],.067,.02,tag if j%3==0 else ["限定","入荷","新刊"][j%3],"61443b",ts="sans")


def book_row(b,p,w,count,seed,high=False):
    with b.at(p):
        rng=detail_rng(b,seed)
        step=w/count
        series=("本棚","工芸","北陸","季節","紀行","旅","花暦","金沢")
        for i in range(count):
            x=step*(i+.5-count*.5)
            h=rng.uniform(.173,.243)+(.067 if high else 0)
            z=rng.uniform(-.024,.014)
            hue=PALETTE[(i+seed*3)%12]
            c=col(hue,"fbefdd",.48 if i%3 else .127)
            b.box([x,h*.5,z-.076],[step*.938,h,.152],c,WASHI)
            b.box([x,h*.772,z+.002],[step*.895,h*.213,.005],C(hue)*.69,PAPER)
            b.box([x,.032,z+.002],[step*.783,.018,.005],"f7ecd9",WASHI)
            if i%3==0:b.label([x,h*.403,z+.004],min(.031,step*.74),.076,series[(seed+i)%8],DARK,vertical=True)
            else:
                b.box([x,h*.389,z+.002],[step*.142,.071,.005],C(hue)*.523,PAPER)
            if i%5==1:
                b.box([x,h+.002,z-.073],[step*.797,.005,.146],IVORY,PAPER)


def mall_window(b,p,w,theme,index):
    """Shop fronts are separate recessed bays, including side returns, shelves and clerestories."""
    with b.at(p):
        dark=["5d5148","514c46","774d42","435863","453830"][index%5]
        light=["f2e7d8","ddd8cf","f5ead0","eee6dd","dbd1bc"][index%5]
        header=["d8ad3f","425661","86514a","698a8c","714f5d"][index%5]
        b.light([0,2.37,-.436],3.413,"ffefd9",.74)
        b.box([0,1.664,-1.511],[w,3.329,.107],light,60)
        b.box([0,.061,-.667],[w,.143,1.617],C(dark)*1.28,WOOD,bevel=.009)
        b.box([0,3.101,-.461],[w,.623,2.204],dark,METAL,bevel=.015)
        b.box([0,3.109,.65],[w-.096,.461,.063],header,METAL,bevel=.011)
        b.label([0,3.108,.691],min(w*.693,3.076),.26,theme,IVORY,ts="sans")
        for s in TWO:
            b.box([s*(w/2-.052),1.514,-.551],[.104,3.026,2.02],dark,WOOD,bevel=.008)
            b.box([s*w*.343,1.462,.101],[w*.294,2.612,.025],"bad1d4",GLASS)
            b.box([s*w*.202,1.458,.109],[.046,2.741,.061],"958c7c",METAL,bevel=.003)
            b.box([s*w*.203,.814,.166],[.013,.446,.03],"ad9b79",BRASS,bevel=.005)
            b.box([s*w*.34,1.251,.119],[w*.288,.041,.005],"ebe7d2",PAPER)
            b.rod([s*w*.292,2.721,-.293],[s*w*.292,2.839,-.293],.094,
                  "fef3cf",MILK,m=24,cap=True)
        for row in range(4):
            y=.479+.514*row
            b.box([0,y,-1.217],[w-.181,.051,.428],dark,WOOD,bevel=.005)
            if index%4==1 or theme=="BOOKS & MUSIC":
                book_row(b,[0,y+.023,-1.051],w-.244,round(w/.135),index+row,True)
            else:
                n=max(4,round(w/.473))
                for j in range(n):
                    x=(w-.221)*((j+.5)/n-.5)
                    hue=PALETTE[(j+3*row+index)%12]
                    variant=(row+j+index)%3
                    if variant==0:
                        for i in range(3):
                            b.box([x,y+.066+.059*i,-1.202],[.319-.024*i,.063,.282],
                                  col(hue,light,.289*i),CLOTH,.04*sin(j+i))
                        b.box([x,y+.139,-1.055],[.049,.191,.012],"e9dfcc",WASHI)
                    elif variant==1:
                        b.box([x,y+.148,-1.186],[.313,.252,.152],hue,CLOTH)
                        b.tube([[x-.079,y+.247,-1.109],[x-.081,y+.339,-1.132],[x,y+.384,-1.173],
                                [x+.081,y+.336,-1.14],[x+.079,y+.251,-1.109]],.0093,dark,ROPE,6,3)
                    else:
                        b.rod([x,y+.026,-1.192],[x,y+.207,-1.192],.093,hue,GLAZE,s=.118,m=24,cap=True)
                        b.rod([x,y+.203,-1.192],[x,y+.241,-1.192],.119,light,WOOD,m=24,cap=True)
        for s in TWO:
            with b.at([s*w*.327,0,-.357]):
                b.box([0,.406,0],[w*.223,.569,.653],C(light)*.807,WOOD,bevel=.014)
                b.box([0,.7,0],[w*.233,.045,.686],dark,WOOD,bevel=.011)
                for i in range(3):
                    hue=PALETTE[(index*3+i+s)%12]
                    with b.at([w*.063*(i-1),.729,-.132+.177*(i%2)],.188*cos(i+index)):
                        if (index+s)%3==0:
                            b.box([0,.176,0],[.23,.351,.083],hue,PAPER,bevel=.005)
                            b.box([0,.229,.044],[.19,.138,.007],light,WASHI)
                            b.label([0,.227,.049],.141,.087,"北陸",DARK)
                        elif (index+s)%3==1:
                            b.lathe(O,[(0,.068),(.033,.072),(.147,.104),(.232,.071),(.343,.046),
                                       (.349,.051),(.353,.042),(.33,.034)],hue,PORCELAIN,m=24)
                        else:
                            b.box([0,.12,0],[.224,.227,.107],hue,SILK,bevel=.014)
                            b.tube([[-.064,.211,0],[-.067,.313,0],[0,.351,0],[.069,.311,0],[.064,.211,0]],
                                   .008,dark,CLOTH,7,3)
                            b.box([0,.134,.055],[.055,.032,.006],GILT,BRASS)


def model_train(b,p,seed):
    with b.at(p):
        for s in TWO:b.box([0,.019,s*.038],[2.858,.016,.012],"817771",METAL)
        for i in range(32):b.box([(i-15.5)*.089,.008,0],[.019,.016,.141],DARK,WOOD)
        for i in range(5):
            with b.at([.545*(i-2),.0,0]):
                b.box([0,.116,0],[.52,.127,.135],"f0eadd",GLAZE,bevel=.013)
                b.box([0,.181,0],[.481,.03,.125],"87888d",METAL,bevel=.008)
                b.box([0,.071,0],[.516,.021,.139],["33638a","cf7034"][seed],METAL)
                for j in range(6):
                    b.box([.077*(j-2.5),.132,0],[.06,.053,.138],"44535b",GLAZE,bevel=.003)
                for x in [-.192,-.127,.127,.192]:
                    b.rod([x,.047,-.058],[x,.047,.058],.026,"453e39",METAL,m=16,cap=True)


def rail_shop(b):
    # Floor 5, unit 14. The two working sides are modelled through the glass.
    with b.at([9.237,0,-.061],-pi/2):
        for s in TWO:
            with b.at([0,0,s*1.502],pi if s<0 else 0):
                b.box([0,.441,0],[9.971,.883,.588],"66594d",WOOD,bevel=.012)
                b.box([0,.911,0],[9.996,.065,.668],"dfd0b1",WOOD,bevel=.009)
                for y in (.989,1.483,1.968):
                    b.box([0,y,0],[9.958,.023,.469],"aeccc8",GLASS)
                    for j in range(3):model_train(b,[3.17*(j-1),y+.014,.004],int((j+y*2)%2))
                for j in range(7):
                    b.box([(j-3)*1.647,1.763,.203],[.043,1.653,.057],"817a6d",METAL,bevel=.004)
                b.box([0,1.743,.252],[9.938,1.593,.018],"c1d7da",GLASS)
                b.box([0,2.652,0],[9.991,.248,.556],"324c65",METAL,bevel=.016)
                b.label([0,2.645,.283],3.175,.153,"鉄道模型　MODEL TRAINS",IVORY,ts="sans")
            with b.at([s*4.804,0,0],s*pi/2):
                b.box([0,1.303,.0],[2.526,2.617,.342],"354e63",METAL,bevel=.015)
                b.box([0,1.453,.18],[2.241,1.912,.043],"ece6d7",WASHI)
                b.label([0,2.173,.207],1.753,.225,"鉄道模型","304760",ts="sans")
                for j in range(3):
                    b.box([0,.886+.443*j,.214],[2.078,.215,.041],"cfc9bf",METAL,bevel=.017)
                    for k in range(12):
                        b.box([(k-5.5)*.153,.922+.443*j,.238],[.119,.091,.014],"294763",GLAZE)
                    b.box([0,.841+.443*j,.237],[2.035,.043,.019],PALETTE[j*2],METAL)
        for j in range(4):
            b.box([(j-1.5)*2.529,1.231,0],[.157,2.463,2.517],"eeead7",60)
        b.box([0,2.937,0],[9.965,.354,3.653],"383e46",METAL,bevel=.016)
        for s in TWO:
            b.label([s*4.363,2.952,1.833],.716,.208,"5F・14",IVORY)


def travel_island(b):
    """Unit 12 beside the down escalators. A real counter and chairs, open at both ends."""
    with b.at([-12.561,0,3.427]):
        b.box([0,.0,0],[8.501,.038,3.26],"847e74",CLOTH,bevel=.007)
        b.box([0,1.119,-1.362],[8.103,2.237,.224],"d0c6b4",60,bevel=.017)
        b.barrier(0,-1.439,8.418,.805)
        b.box([0,2.46,0],[8.474,.47,3.128],"275777",METAL,bevel=.024)
        b.box([0,2.723,0],[8.523,.071,3.201],"eee8d8",PLAIN,bevel=.014)
        for i in range(4):
            with b.at(O,i*pi/2):
                depth=1.564 if i%2==0 else 4.237
                b.label([0,2.46,depth+.006],3.12 if i%2==0 else 2.475,.246,
                        "TRAVEL   ・   旅行相談" if i%2==0 else "TRAVEL",IVORY,ts="sans")
                if i%2:
                    b.box([0,1.194,depth-.147],[2.962,2.097,.115],"b1b7b2",METAL,bevel=.008)
                    for j in [-1,0,1]:
                        gallery_print(b,[j*.937,1.511,depth-.066],.789,.879,j+3*i)
                        with b.at([j*.913,.556,depth+.012],rx(-.124)):
                            b.box([0,0,0],[.749,.341,.143],"aac5c7",GLASS,bevel=.009)
                            for k in range(4):
                                b.box([(k-1.5)*.174,.068,.009],[.151,.302,.071],PALETTE[k+j+i],WASHI,bevel=.003)
                                b.box([(k-1.5)*.174,.116,.048],[.122,.063,.006],"fffcea",WASHI)
        for s in TWO:
            b.barrier(4.107*s,0,.582,3.223)
            for z in [-1.341,1.298]:
                b.box([s*4.058,1.156,z],[.199,2.307,.214],"d4c8b6",WOOD,bevel=.012)
                b.rod([s*4.058,2.61,z],[s*4.058,3.473,z],.044,"978674",METAL,m=24)
        for i in range(6):
            x=(i-2.5)*1.303
            with b.at([x,0,-1.491],pi):
                gallery_print(b,[0,1.411,.031],1.153,.894,9+i)
                b.box([0,.603,.081],[1.238,.537,.172],"dfe2e1",METAL,bevel=.013)
                for j in range(6):
                    b.box([.184*(j-2.5),.702,.178],[.169,.378,.064],PALETTE[(j+i*2)%12],WASHI,rx(-.128))
                    b.box([.184*(j-2.5),.819,.203],[.136,.053,.007],"f5f1e1",WASHI,rx(-.128))
                b.box([0,.669,.235],[1.163,.14,.011],"a9c2ce",GLASS)
        for i in range(3):
            with b.at([(i-1)*2.445,.021,.27]):
                b.box([0,.401,0],[2.32,.801,.677],"d4b998",WOOD,bevel=.017)
                b.box([0,.801,0],[2.411,.051,.746],"f3f0e4",SLATE,bevel=.008)
                b.box([0,.401,.342],[2.17,.544,.021],"e4d3ba",WASHI)
                b.barrier(0,0,2.456,.886)
                with b.at([-.434,.827,.022],.133):
                    b.box([0,.012,0],[.28,.024,.185],"696564",PLAIN,bevel=.004)
                    b.rod([0,.012,0],[0,.307,0],.024,"67625f",METAL,m=18)
                    b.box([0,.306,0],[.55,.347,.051],"393838",METAL,rx(-.157),bevel=.011)
                    b.box([0,.309,-.027],[.507,.306,.006],"5b8396",GLAZE,rx(-.157))
                for j in range(5):
                    b.box([.476,.834+j*.02,.031],[.277,.017,.253],PALETTE[j+i],PAPER,.064*sin(j+i))
                for t in TWO:
                    stool(b,[.376*t,0,.776],.462,.421,.431,"8f8782","668696",True,hit=False)
                    b.barrier(.376*t,.81,.629,.629)
                with b.at([-.33,0,-.747],pi):stool(b,O,.472,.443,.448,"464747","73685d")
                lightslot(b,[0,2.226,0],1.57,.35)
                b.label([0,1.618,-1.514],1.819,.341,["国内旅行","海外旅行","旅のご相談"][i],DARK)
        # Desk side panels and storage. The rear lane is too narrow for the visitor.
        b.barrier(0,-.712,7.881,1.48)


def mall_lounge(b,p,yaw=0):
    with b.at(p,yaw):
        b.box([0,.354,0],[2.427,.139,.748],"ae825c",WOOD,bevel=.03)
        b.box([0,.418,0],[2.403,.083,.734],"806551",SILK,bevel=.031)
        for i in range(7):
            b.box([(i-3)*.337,.462,0],[.012,.004,.693],"543d32",CLOTH)
        for s in TWO:
            for z in [-.226,.226]:
                b.box([s*.944,.183,z],[.082,.342,.081],"625c54",METAL,bevel=.007)
            b.tube([[s*1.133,.38,-.253],[s*1.133,.657,-.251],[s*1.133,.702,.0],[s*1.133,.657,.251],
                    [s*1.133,.38,.253]],.022,"a09383",METAL,m=18,fac=4)
        b.barrier(0,0,2.681,1.006)
        with b.at([1.729,0,0]):
            b.box([0,.47,0],[.612,.941,.558],"7b7d78",METAL,bevel=.029)
            for s in TWO:
                b.rod([s*.147,.931,0],[s*.147,.96,0],.106,"bbb9a9",METAL,m=24,cap=True)
                b.rod([s*.147,.956,0],[s*.147,.962,0],.082,"3f403f",PLAIN,m=24,cap=True)
                b.box([0,.656,.279*s],[.517,.153,.014],"dedbcb",WASHI)
                b.label([0,.661,.292*s],.414,.081,"リサイクル","504d47",0 if s>0 else pi,ts="sans")
            b.barrier(-.063,0,.937,.763)


def mall_details(b,h):
    for x,z in [(-18.107,-5.322),(-7.123,2.648),(-16.973,6.821),(5.137,-6.183)]:
        with b.at([x,0,z]):
            b.box([0,h*.5,0],[.684,h,.673],"ded6c6",60,bevel=.022)
            for y in [.078,2.351,h-.102]:
                b.box([0,y,0],[.709,.103,.701],"9d8f7c",METAL,bevel=.009)
            for i in range(4):
                with b.at(O,i*pi/2):
                    b.box([0,1.786,.345],[.536,.97,.038],"34485a",METAL,bevel=.007)
                    b.label([0,2.036,.372],.451,.241,"5F","f6dfac",ts="sans")
                    for j,t in enumerate(["←  BOOKS","→  HOBBY","↑  LIFT"]):
                        b.label([0,1.762-j*.139,.372],.409,.086,t,IVORY,ts="sans")
            b.barrier(0,0,.931,.903)
    for x in [-16.57,-9.631,-3.449,2.556,10.363,16.663]:
        for z in [-6.762,-.177,6.802]:
            with b.at([x,h-.033,z]):
                b.box(O,[1.231,.059,.617],"c3bfb6",METAL,bevel=.006)
                for j in range(13):
                    b.box([0,-.033,.039*(j-6)],[1.163,.013,.018],"726d67",METAL)
                for i in TWO:b.box([i*.446,-.042,0],[.024,.018,.546],"c8c3b5",METAL)
    for x,z in [(-5.123,6.046),(-10.917,-5.792),(2.334,-6.273)]:
        with b.at([x,h-.451,z]):
            b.box(O,[2.407,.347,.096],"344354",METAL,bevel=.011)
            for s in TWO:
                b.label([0,0,s*.053],2.146,.147,"5F   ↑  HOBBY   ・   LIFT  →",IVORY,0 if s>0 else pi,ts="sans")
                b.rod([s*.949,.157,0],[s*.949,.453,0],.008,"81776b",METAL,m=12)
    mall_lounge(b,[-13.871,0,-5.764])
    mall_lounge(b,[-9.361,0,6.429],pi)
    for x,z,yaw in [(-5.992,-3.109,pi/2),(-6.816,6.614,.47)]:
        with b.at([x,0,z],yaw):
            for s in TWO:
                b.box([s*.341,.906,0],[.036,1.813,.052],"71645a",METAL,bevel=.005)
                b.box([s*.341,.027,0],[.064,.039,.482],"71645a",METAL,bevel=.006)
                with b.at([0,1.154,s*.028],0 if s>0 else pi):
                    b.box(O,[.692,1.319,.039],"eee7cc",WASHI,bevel=.004)
                    gallery_print(b,[0,.116,.047],.611,.606,4+s)
                    b.label([0,-.342,.029],.561,.092,"金沢フェア",WINE)
                    b.box([0,-.501,.027],[.53,.043,.011],"5a706b",WASHI)
            b.barrier(0,0,.896,.656)


def forus_surround(b,h):
    # Relative arrangement follows FORUS 5F. Side bays compress the rest of this floor.
    for sign in TWO:
        with b.at([-.491,0,sign*9.489],pi if sign==1 else 0):
            deck="d8d3c9"
            b.box([0,-.061,-1.204],[42.933,.092,3.567],deck,SLATE)
            for i in range(9):
                x=(i-4)*4.679
                titles=(["LIVING","TRAVEL GOODS","STATIONERY","PAPER","雑貨","手帳","CRAFT","文具","LIVING"]
                        if sign>0 else ["日用品","生活雑貨","GIFT","ACCESSORIES","BOOKS & MUSIC",
                                        "RECORDS","HOBBY","TOYS","EYEWEAR"])
                mall_window(b,[x,0,0],4.679,titles[i],i+(1 if sign>0 else 3))
    for s in TWO:
        with b.at([-20.211 if s<0 else 19.082,0,0],-s*pi*.5):
            b.box([0,-.073,-1.02],[19.117,.119,3.156],"d3cac0",SLATE)
            for i in range(4):mall_window(b,[(i-1.5)*4.712,0,0],4.712,
                                          ["生活雑貨","CLOTHING","文具","LIVING"][i] if s<0 else
                                          ["STATION","GOODS","HOBBY","旅行案内"][i],i+8)
    # Recessed lower landing below the two flights. No opening to the void.
    with b.at([-13.012,0,-2.302]):
        b.box([0,-3.867,.0],[12.886,.241,7.191],"bfb6aa",SLATE)
        for s in TWO:
            b.box([s*5.546,-1.943,0],[.134,3.866,6.874],"c9c0b0",60)
            b.box([0,-1.943,s*2.43],[11.181,3.866,.137],"cdc5b9",60)
            b.box([0,-1.617,s*2.348],[10.921,.083,.061],"888070",METAL)
        for i in range(2):escalator(b,[0,-.016,.676-i*1.33],pi)
    mall_rail(b,[-17.847,0,-.899],[-8.65,0,-.899])
    mall_rail(b,[-17.846,0,-3.756],[-8.651,0,-3.756])
    mall_rail(b,[-17.803,0,-3.756],[-17.803,0,-.899])
    travel_island(b)
    rail_shop(b)
    mall_details(b,h)
    # Capsule machines line the west end of the railway unit; keep the layout of the original aisle.
    for i in range(9):surprise_box(b,[7.113,0,(i-4)*.621],-pi/2,i)


def stockroom(b,p,w):
    """The butt ends of the gondolas and the full-height back are visible from the concourse."""
    with b.at(p):
        b.box([0,1.072,0],[w,2.151,.131],"a4704c",WOOD,bevel=.015)
        for j in range(4):
            y=.246+j*.417
            b.box([0,y,.172],[w-.069,.046,.286],"ebe6d8",METAL,bevel=.007)
            book_row(b,[0,y+.024,.273],w-.164,round(w/.088),j,True)
            price_rail(b,[0,y,.32],w-.127,5,"新刊" if j%2 else "文庫")
        b.label([0,1.956,.079],min(w*.736,2.856),.178,"BOOKS   ・   金沢",IVORY,ts="sans")
        for s in TWO:b.box([s*(w*.5-.042),1.011,.176],[.077,2.021,.321],"765442",WOOD,bevel=.007)
        b.barrier(0,.163,w+.113,.613)


def shop_checkout(b):
    with b.at([-3.431,0,2.391],-pi/2):
        cash_counter(b,O,1.633,.699,.954,True)
        b.label([0,.557,.37],.837,.206,"お会計","fbecd2")
        b.barrier(0,-.073,1.911,1.073)
    with b.at([-4.341,0,1.812]):
        for i in range(7):
            y=.044+i*.037
            b.box([0,y,0],[.478,.033,.311],"b64a38",PLAIN,bevel=.007)
            for s in TWO:
                b.box([s*.224,y+.107,0],[.023,.191,.314],"bd523f",PLAIN,bevel=.004)
                b.box([0,y+.107,s*.149],[.472,.184,.018],"af4838",PLAIN)
            piping(b,.484,.329,y+.204,.021,.009,"de7250",PLAIN)
        for s in TWO:
            b.tube([[.217*s,.451,0],[.234*s,.487,.156],[0,.504,.193],[-.221*s,.487,.156],
                    [-.214*s,.451,0]],.009,"534942",PLAIN,m=8,fac=2)
        b.barrier(0,0,.713,.588)
    with b.at([-4.154,0,3.176]):
        b.rod([0,.024,0],[0,.64,0],.181,"744b40",WOOD,m=32,cap=True)
        for j in range(8):
            a=j*tau/8
            with b.at([.124*cos(a),.428,.124*sin(a)],rot(-a)@rz(-.087)):
                r=.038
                h=.55+.093*sin(j)
                b.rod(O,[0,h,0],r,PALETTE[(j*5)%12],PAPER,m=24,cap=True)
                b.rod([0,h-.094,0],[0,h-.052,0],.039,IVORY,PAPER,m=24)
                b.rod([0,h,0],[0,h+.003,0],.031,"8b6c5b",PAPER,m=24,cap=True)
                b.ring([0,h,0],r,.0024,"ece1c6",PAPER,24,5)
        b.barrier(0,0,.561,.562)
    # A continuous queue belt runs parallel to the checkout, outside the album camera.
    for k in range(3):
        z=1.484+k*.781
        with b.at([-5.366,0,z]):
            b.lathe(O,[(0,.153),(.022,.157),(.043,.124),(.067,.027),(.85,.024),
                       (.879,.051),(.981,.051),(.989,0)],"605e59",METAL,28)
            if k<2:
                t=np.linspace(0,1,14)
                q=np.stack((t*0,.944-.081*np.sin(t*pi),.781*t),1)
                b.grid([q,q-[0,.048,0]],"864346",CLOTH)
    b.barrier(-5.366,2.263,.449,2.012)


def flower_display(b,h):
    # The pin wall is shared by the real decal view and the corridor-facing shopfront.
    with b.at([2.003,0,4.896]):
        b.box([0,2.394,0],[4.346,.083,.168],"6f543d",WOOD,bevel=.009)
        for s in TWO:b.box([s*2.137,1.199,0],[.087,2.404,.153],"82603e",WOOD,bevel=.009)
        b.box([0,h-.094,.794],[4.438,.064,.057],"5d5952",METAL,bevel=.009)
        for i in range(6):
            x=(i-2.5)*.729
            with b.at([x,h-.117,.794],rx(.56)):
                b.rod(O,[0,-.206,0],.065,"655a50",METAL,m=24,cap=True)
                b.rod([0,-.211,0],[0,-.202,0],.056,"fff2ca",MILK,m=24,cap=True)
        for i in range(3):
            with b.at([(i-1)*1.369,0,.219]):
                b.box([0,.171,0],[1.337,.335,.487],"d5c1ac",WOOD,bevel=.011)
                for j in range(2):
                    b.box([0,.351+j*.102,.117-.209*j],[1.29,.041+j*.174,.211],"eee3d2",WOOD,bevel=.005)
                    for k in range(5):
                        x=(k-2)*.232
                        y=.373+.188*j
                        with b.at([x,y,.117-.211*j],.047*sin(i+k)):
                            b.rod(O,[0,.011,0],.071,"9fbaa9",GLASS,m=24,cap=True)
                            b.box([0,.063,.0],[.018,.12,.009],"adc9c6",GLASS)
                            flower_pin(b,[0,.139,.008],.074+(k%2)*.009,i*3+j+k,1 if j else 0)
                price_rail(b,[0,.283,.249],1.231,4,"限定")
        b.barrier(0,.228,4.524,.687)
        # A narrow line of pendants, matching the small hanging cylinders at unit 13.
        for x in [-3.076,-1.316,.094,1.615]:
            y=h-.467-.131*sin(x*3)
            b.rod([x,y,.155],[x,h,.155],.008,"746959",METAL,m=9)
            b.rod([x,y-.184,.155],[x,y,.155],.034,"fff2d9",MILK,m=24,cap=True)


def retail_island(b,p,w,d):
    with b.at(p):
        rectall(b,0,0,w,d,.0,.776,"69544f",METAL)
        b.box([0,.769,0],[w+.041,.073,d+.042],"f0e4d7",SLATE,bevel=.008)
        for s in TWO:
            b.box([s*(w*.5-.046),.491,0],[.079,.454,d+.011],"846959",WOOD,bevel=.007)
        for j in range(3):
            z=d*(.31-.272*j)
            high=.843+j*.119
            b.box([0,(high+.774)/2,z],[w-.086,high-.774,d*.261],"cfbcac",WASHI,bevel=.006)
            n=round((w-.062)/.169)
            for i in range(n):
                x=(w-.139)*((i+.5)/n-.5)
                col1=PALETTE[(i+3*j)%12]
                with b.at([x,high+.097,z],rx(-.282)):
                    b.box([0,0,0],[.135,.172,.049],col1,WASHI)
                    b.box([0,.021,.027],[.119,.091,.005],"f9e7d7",WASHI)
                    b.box([0,-.051,.026],[.112,.012,.007],"6e4a47",PAPER)
                    b.label([0,.022,.031],.093,.06,["花暦","金沢","北陸","手帳","記念"][(i+j)%5],"534238")
                    if i%3==0:b.box([0,.0,.034],[.141,.179,.009],"c0dcdf",GLASS)
            price_rail(b,[0,high-.006,z+d*.138],w-.084,max(3,n//3))
        for s in TWO:
            b.box([0,.866,s*d*.477],[w-.077,.151,.012],"dff2f6",GLASS)
            b.box([0,.813,s*d*.477],[w-.077,.027,.019],"a3947e",METAL,bevel=.004)
        book_row(b,[0,.809,-d*.309],w-.295,round(w/.066),3)
        b.box([0,.348,-d*.501],[w-.294,.416,.025],"9a7d62",WOOD,bevel=.007)
        b.label([0,.358,-d*.516],w*.741,.189,"新刊・コミック",IVORY,pi)


def escalator(b,p,tr):
    with b.at(p,tr):
        # Escalator down to 4F, outside the playable deck.
        for i in range(24):
            x=-3.842+.353*i
            y=-.041-.179*max(0,i-3)
            b.box([x,y-.153,0],[.353,.306,1.128],"77767b",METAL,bevel=.003)
            b.box([x+.163,y+.001,0],[.029,.015,1.1],"cfb054",BRASS)
            for j in range(25):b.box([x,y,(j-12)*.042],[.342,.017,.016],"565556",METAL)
        for s in TWO:
            q=[[-4.77,.011,s*.609],[-4.735,.595,s*.609],[-4.318,.929,s*.609],
               [-3.042,.952,s*.609],[-2.392,.816,s*.609],[4.439,-2.564,s*.609]]
            b.tube(q,.047,"383139",URUSHI,m=24,fac=4)
            b.tube(q[1:],.016,"aa9d85",METAL,m=12,fac=4)
            b.beam([-2.509,-.131,s*.607],[4.397,-3.578,s*.607],.173,.192,"877f74",METAL,up=Y,bevel=.009)
            b.grid([q[1:],A(q[1:])-[0,1,0]],"bcd4d3",GLASS)
            b.beam([-4.861,-.012,s*.606],[-2.542,-.012,s*.606],.248,.164,"7b7a75",METAL,up=Y)


def gamers():
    # FORUS 5F unit 13 is an island between unit 14 and the escalators.
    b=location("gamers","金沢ゲーマーズ",[3.937,7.771,.719,-.059,0],fov=61,shadow=26,ambient=[1.103,1.062,1.019])
    b.metadata["sounds"]={"shop":[[0,2.11,.941]],"wild":0}
    w,d,h=9.74,10.24,3.473
    hall=rect(-21,-9.442,19.5,9.588)
    cut=rect(-17.647,-3.647,-8.27,-.977)
    shelter(b,-1.053,0,41.183,19.44,h+.06,wood=False)
    b.polygon(hall.difference(cut),-.029,"ccc9bf",SLATE)
    for j in range(-13,13):
        z=(j+.5)*.728
        for i in range(-29,27):
            x=(i+.5)*.728
            if not cut.intersects(rect(x-.361,z-.361,x+.361,z+.361)):rnd()
            tile=rect(i*.728,j*.728,(i+1)*.728,(j+1)*.728)
            b.polygon(tile.difference(cut),-.007,"e4e0d8",FLAGSTONE,s=1/.728)
    paneled(b,0,0,w,d,c="d8b991",angle=pi/2,k=WOOD)
    b.walk(rect(-7.996,-8.734,5.959,8.797))
    b.walk(rect(-18.731,-8.116,-7.22,-3.961))
    b.walk(rect(-18.731,-.57,-7.712,8.154))
    b.box([-1.0,h+.121,0],[41.94,.246,19.449],"f6f0e7",60)
    for x in np.arange(-20.,19.111,1.62):
        b.box([x,h-.006,0],[.017,.008,19.48],"e2d8cb",60)
    for z in np.arange(-9,9.21,1.906):
        b.box([-1.03,h-.007,z],[41.619,.009,.019],"dbd3ca",60)
    for z in np.arange(-8.11,8.77,1.63):
        for x in np.arange(-19,19.762,1.919):
            b.rod([x,h-.021,z],[x,h+.017,z],.094,"c0b8ad",METAL,m=24,cap=True)
            b.rod([x,h-.031,z],[x,h-.02,z],.074,"fff4de",MILK,m=24,cap=True)
    for x in [-12,-4,0,4]:
        for z in [-6.311,-2.106,2.179,6.431]:
            b.light([x,h-.387,z],5.134,"fff9ef",.514)
    # Preserve the existing pin and pendant variations while replacing the placeholder wings.
    for _ in TWO:
        for i in range(-5,5):
            choose(range(5))
            for _ in range(75):
                choose(range(12 if i%2 else 4))
                rnd();rnd()
    with detail_scope(b,"5F-concourse"):
        forus_surround(b,h)

    # Central shop. One open corner faces the mall, the hanging sign is visible from both approaches.
    for x in [-4.48,4.48]:
        for z in [-4.713,4.713]:
            if z>0 and x<0:continue
            rectall(b,x,z,.606,.688,0,h,"ad8660",WOOD)
            for y in np.arange(.288,3.39,.441):b.box([x,y,z],[.614,.013,.695],"987150",WOOD)
    for j in [0,1]:
        with b.at([4.393 if j else -1.686,0,1.231 if j else 4.591],pi/2 if j else 0):
            b.box([0,2.862,0],[3.778,.521,.102],"f8f1e6",METAL,bevel=.022)
            b.label([0,2.874,.057],3.082,.282,"金沢ゲーマーズ","734838",ts="sans")
            for s in TWO:b.rod([1.518*s,3.119,0],[1.518*s,h,0],.009,"75736e",m=7)
    b.box([2.01,1.196,4.757],[4.384,2.397,.142],"ad9772",WOOD)
    b.box([2.01,1.123,4.832],[4.262,2.045,.021],"d9bb79",SILK)
    for i in range(12):
        x=.044+i*.353
        b.rod([x,.13,4.877],[x,1.071+.328*sin(i*.6),4.878],.009,"85733b",BRASS,m=6)
        with b.at([x,.914+.325*sin(i*.6),4.89],rx(pi/2)):
            medallion(b,O,.211+U(0,.043),PALETTE[i],5+i%3)
    b.label([2.007,1.857,4.875],3.557,.211,"金沢  ・  花のたより",IVORY,ts="serif")
    b.barrier(2.01,4.753,4.639,.474)
    with detail_scope(b,"flower-stage"):flower_display(b,h)
    for side in TWO:
        z=4.42 if side>0 else -4.742
        for i in [0,1]:
            with b.at([1.039+2.025*i if side>0 else -2.041+4.083*i,0,z],pi if side>0 else 0):
                width=1.966 if side>0 else 4.018
                hanging_goods(b,O,width,i+int(side<0)*2,i==1 and side<0)
                b.barrier(0,.173,width+.183,.698)
    for s in TWO:
        with b.at([4.489,0,-1.787],s*pi*.5):
            hanging_goods(b,O,4.819,3 if s==1 else 5)
        b.barrier(4.462,-1.783,.935,4.973)
    with b.at([-4.456,0,-.712],pi*.5):
        hanging_goods(b,O,3.979,2,True)
        b.barrier(0,.132,4.198,.803)
    for j in [-1,1]:
        with b.at([j*1.672,0,-.523]):
            for i in range(2):
                with b.at([0,0,(i-.5)*.119],(1-i)*pi):
                    hanging_goods(b,O,2.957,6 if i==1 else 1)
            b.barrier(0,0,3.078,1.144)
            retail_island(b,[0,0,1.992],2.917,.86)
    retail_island(b,[-1.711,0,3.938],3.637,1.211)
    with b.at([0,0,-4.946],pi):
        stockroom(b,O,8.046)
    with b.at([-4.717,0,-.713],-pi/2):
        stockroom(b,O,3.817)
    shop_checkout(b)
    b.box([-4.376,1.394,3.877],[.135,2.788,.654],"cea373",WOOD)
    b.barrier(-4.376,3.877,.397,.862)
    for z in np.arange(2.284,4.517,.416):
        for x in [-3.497,-2.931]:
            w0=U(.256,1.094)
            b.rod([x,h,z],[x,h-w0,z],.006,"bab9b4",m=6)
            b.rod([x,h-w0,z],[x,h-w0-.269,z],.044,"fff2d3",MILK,m=24,cap=True)
    points(b,shop=[-3.927,6.971,-.572,-.077,0],aisle=[-.421,-3.346,-2.289,-.104,0],
           badges=[-3.591,-.562,1.571,-.313,0],counter=[-1.309,2.875,.197,-.193,0],
           capsules=[5.74,1.025,-1.129,-.187,0],hall=[-6.127,-6.94,.907,-.053,0])
    return b


# Morinosato branch.
def _nazo_lens(b):
    # Double convex crown glass. Rim to centre sag is 7.1 mm on each face.
    # Give each side its own outward normals, including the pole and edge.
    radius=.073
    sag=.0071
    cap=(radius*radius+sag*sag)/(2*sag)
    for side in TWO:
        phi,rad=np.meshgrid(-side*np.linspace(0,tau,57),radius*np.linspace(.077,1,11))
        x=rad*np.cos(phi);z=rad*np.sin(phi)
        dy=np.sqrt(cap*cap-rad*rad)
        y=side*(dy-cap+sag+.00145)
        p=np.stack([x,y,z],axis=2)
        n=norm(np.stack([x,side*dy,z],axis=2))
        b.grid(p,"c4e6eb",GLASS,uv=.5+p[:,:,[0,2]]/(radius*2),n=n)
        pole=np.vstack([[0,side*(sag+.00145),0],p[0]])
        b.add(pole,[(0,i+1,i+2) for i in range(56)],"c4e6eb",GLASS,
              np.vstack([side*Y,n[0]]),.5+pole[:,[0,2]]/(radius*2))
    b.lathe(O,[(-.008,.072),(-.008,.077),(-.005,.079),(.005,.079),(.008,.077),
               (.008,.071),(.005,.07),(-.006,.07),(-.008,.072)],_OLD_GOLD,BRASS,m=56)
    b.ring([0,.007,0],.0757,.0026,_WARM_GOLD,BRASS,56,7)
    b.ring([0,-.006,0],.076,.0029,"855e3d",BRASS,56,7)
    b.ring([0,.004,0],.0703,.0015,_DARK_BRASS,BRASS,56,6)
    for j in range(3):
        with b.at(O,2*pi*(j+.5)/3):
            b.rod([0,0,.078],[0,0,.081],.0033,_WARM_GOLD,BRASS,m=8,cap=True)
    # Turned walnut, a stepped ferrule and a polished brass end cap.
    with b.at(O,rx(pi/2)):
        b.lathe(O,[(.074,.007),(.082,.012),(.09,.011),(.096,.008),(.101,.009),
                   (.106,.014),(.112,.014),(.116,.012),(.123,.013)],_WARM_GOLD,BRASS,m=24)
        b.lathe(O,[(.119,.012),(.124,.014),(.13,.0135),(.14,.0098),(.151,.01),
                   (.18,.013),(.208,.017),(.221,.017),(.228,.015),(.231,.011)],
                "6a3926",WOOD,m=28)
        b.lathe(O,[(.23,.012),(.232,.0125),(.237,.01),(.239,.0035),(.24,.001)],_OLD_GOLD,BRASS,m=24)
        for h,r in ((.08,.012),(.108,.014),(.115,.013),(.131,.013),(.22,.017),(.227,.015)):
            b.ring([0,h,0],r,.00136,_WARM_GOLD,BRASS,24,5)


def _nazo_key(b):
    for j in range(3):
        with b.at(O,j*tau/3):
            b.ring([0,0,.0144],.0129,.0034,_WARM_GOLD,BRASS,23,7)
    b.ring(O,.0078,.0022,_OLD_GOLD,BRASS,16,6)
    with b.at(O,rx(-pi/2)):
        b.lathe(O,[(.013,.006),(.021,.0085),(.024,.006),(.029,.005),(.032,.0055),
                   (.034,.0047),(.113,.0047),(.118,.0037),(.119,.0007)],_OLD_GOLD,BRASS,m=16)
        for h,r in ((.022,.008),(.028,.0068),(.035,.006),(.081,.0056)):
            b.ring([0,h,0],r,.0017,_WARM_GOLD,BRASS,18,6)
        for j,(x,w) in enumerate(((.014,.006),(.019,.005),(.011,.005),(.016,.007))):
            y=.086+.0085*j
            b.box([x*.5,y,0],[x,w,.006],_WARM_GOLD,BRASS)
        b.box([.005,.101,0],[.006,.032,.007],_OLD_GOLD,BRASS)


def _nazo_lock(b):
    # Shackle emerging from two drilled top bezels. The lock is small
    # enough to hang clear of the box's bottom rail.
    b.box([0,.032,0],[.078,.064,.036],_OLD_GOLD,BRASS,bevel=.006)
    b.box([0,.033,.017],[.072,.054,.006],"a87d42",BRASS,bevel=.002)
    for x in (-.023,.023):
        b.rod([x,.063,0],[x,.066,0],.009,_IRON,METAL,m=16,cap=True)
        b.ring([x,.065,0],.008,.0016,_WARM_GOLD,BRASS,18,6)
    arc=np.linspace(0,pi,20)
    _craft_wire(b,[[.023,.061,0],[.023,.081,0]]+
        [[.023*cos(a),.086+.023*sin(a),0] for a in arc]+[[-.023,.082,0],[-.023,.06,0]],
        .0049,"d4d2c4",METAL,m=12)
    # Cast dial recess and individual knurled drums, with contrasting ticks.
    b.box([0,.04,.021],[.058,.026,.007],"3c332b",METAL)
    for j,x in enumerate((-.018,0,.018)):
        with b.at([x,.04,.024],rz(-pi/2)):
            b.rod([0,-.007,0],[0,.007,0],.011,"483a30",METAL,m=20,cap=True)
            for t in range(10):
                a=tau*t/10
                with b.at(O,a):
                    b.box([0,0,.011],[.0013,.013,.0018],_WARM_GOLD,BRASS)
            for s in TWO:b.ring([0,s*.006,0],.011,.0012,_NICKEL,METAL,18,5)
        b.label([x,.04,.0368],.0089,.0102,str((j*4+3)%10),IVORY,ts="sans")
    with b.at([0,.014,.021],rx(pi/2)):
        eye=Point(0,.001).buffer(.0044,quad_segs=8).union(Polygon([(-.002,.001),(-.0035,-.006),
                                                                     (.0035,-.006),(.002,.001)]))
        plate=Point(0,0).buffer(.0092,quad_segs=8)
        b.polygon(plate,.001,_IRON,METAL)
        b.slab(plate.difference(eye),.001,.003,_WARM_GOLD,BRASS)
    for x in (-.029,.029):_fitting(b,[x,.012,.02],.0025)


def _nazo_case(b):
    forest="295440"
    # Recessed hardwood boards and a narrow dark reveal between lid and box.
    b.box([0,.067,0],[.285,.134,.181],"674033",WOOD,bevel=.005)
    b.box([0,.136,0],[.28,.006,.176],"302924",WOOD)
    b.box([0,.155,0],[.289,.034,.185],forest,URUSHI,bevel=.005)
    b.box([0,.171,0],[.271,.008,.164],"43604a",URUSHI,bevel=.003)
    for s in TWO:
        with b.at([0,0,s*.09],0 if s>0 else pi):
            b.box([0,.068,.001],[.256,.109,.006],forest,URUSHI,bevel=.002)
            for y in (.015,.121,.143):
                b.box([0,y,.004],[.259,.003,.005],_OLD_GOLD,BRASS)
            for t in TWO:
                x=.13*t
                for h,w in ((.017,.026),(.118,.024),(.155,.021)):
                    b.box([x,h,.005],[w,.026,.004],_OLD_GOLD,BRASS,bevel=.0014)
                    b.box([x+t*.012,h,-.006],[.006,.026,.022],_OLD_GOLD,BRASS)
                    _fitting(b,[x,h,.008],.0034)
                    with b.at([x+t*.015,h,-.007],t*pi/2):_fitting(b,O,.0031)
        for u in TWO:
            b.box([s*.143,.068,u*.042],[.003,.098,.076],forest,URUSHI)
        b.box([s*.093,.175,0],[.014,.007,.182],"705039",WOOD)
        for t in TWO:
            b.box([s*.093,.15,t*.093],[.014,.043,.006],"735338",WOOD)
            b.rod([s*.093,.177,t*.066],[s*.093,.18,t*.066],.0037,_WARM_GOLD,BRASS,m=9,cap=True)
    with b.at([0,0,-.095],pi):
        for s in TWO:
            x=s*.085
            for u in TWO:
                y=.135+u*.0155
                b.box([x,y,.003],[.041,.026,.008],_OLD_GOLD,BRASS,bevel=.002)
                for t in TWO:_fitting(b,[x+t*.011,y,.007])
            for i in range(3):
                b.rod([x-.022+i*.015,.136,.01],[x-.008+i*.015,.136,.01],
                      .0056,_WARM_GOLD,BRASS,m=10,cap=True)
    with b.at([0,0,.094]):
        b.box([0,.105,.003],[.061,.046,.007],_DARK_BRASS,BRASS,bevel=.002)
        b.box([0,.146,.006],[.049,.041,.007],_WARM_GOLD,BRASS,bevel=.002)
        for s in TWO:_fitting(b,[s*.014,.153,.011],.0032)
        b.rod([-.028,.132,.014],[.028,.132,.014],.0054,_OLD_GOLD,BRASS,m=16,cap=True)
        # The staple curves through an opening in the hinged strap.
        b.box([0,.122,.013],[.031,.016,.006],_WARM_GOLD,BRASS)
        for s in TWO:b.box([s*.012,.102,.013],[.007,.031,.006],_WARM_GOLD,BRASS)
        b.box([0,.088,.013],[.025,.006,.006],_WARM_GOLD,BRASS)
        _craft_wire(b,[[0,.095,.001],[0,.095,.033],[0,.099,.038],[0,.116,.038],
                       [0,.121,.029],[0,.121,.008]],.0039,_NICKEL,METAL,m=9)
        with b.at([0,.001,.025]):_nazo_lock(b)
    # Inlaid key escutcheon and two bands on the lid.
    for s in TWO:b.box([0,.1753,s*.061],[.162,.0018,.003],_WARM_GOLD,BRASS)
    b.ring([0,.176,0],.034,.0015,_WARM_GOLD,BRASS,36,6)
    with b.at([0,.176,0],rx(-pi/2)):
        b.label([0,0,.002],.033,.045,"？",_WARM_GOLD,ts="serif")


def _nazo_pad(b):
    b.box([0,.004,0],[.259,.008,.321],"916236",WOOD,bevel=.003)
    for j in range(4):
        with b.at([-.002+j*.0011,.0089+.0015*j,.001*(j%3)],.0165-.006*j):
            b.box(O,[.242,.00163,.296],("cec7a9","fff2d5","e2dcbd","faf2df")[j],WASHI)
    with b.at([0,.015,.014],rx(-pi/2)):
        b.label([0,.098,0],.171,.024,"小さな挑戦",SUMI,ts="serif")
        for j in range(3):
            for i in range(3):
                x=.071*(i-1);y=.044-j*.058
                text=("1","4","9","4","9","16","9","16","？")[3*j+i]
                b.box([x,y,0],[.063,.05,.0015],("efdfc1","d4dfc8","c8dad9")[(i+j)%3],PAPER)
                b.label([x,y,.002],.026 if len(text)==2 else .021,.026,text,"472c27",ts="serif")
        for k in range(3):b.box([0,-.108-.007*k,0],[.207,.0013,.0015],"b99477",PAPER)
        for j in range(3):
            with b.at([.014+.033*j,-.113,.001]):
                b.ring(O,.011,.0011,"8a4633",PAPER,18,5,rx(pi/2))
    # Folded nickel retaining plate, sliding tab, a wire spring around a real axle.
    with b.at([0,0,-.142]):
        b.box([0,.015,0],[.102,.004,.041],_NICKEL,METAL,bevel=.0017)
        for s in TWO:
            b.box([s*.043,.023,.002],[.006,.016,.015],_IRON,METAL)
            for x in (-.024,.024):
                b.rod([x,.016,s*.012],[x,.02,s*.012],.0038,_WARM_GOLD,BRASS,m=9,cap=True)
        b.rod([-.053,.03,.001],[.053,.03,.001],.0027,_NICKEL,METAL,m=10,cap=True)
        for s in TWO:
            t=np.linspace(0,tau*4.5,60)
            spring=np.stack([s*(.015+t*.00074),.03+.0055*np.cos(t),.001+.0055*np.sin(t)],1)
            _craft_wire(b,spring,.0017,_IRON,METAL)
            _craft_wire(b,[[s*.036,.034,0],[s*.04,.029,.019],[s*.043,.018,.038],
                           [s*.033,.018,.043],[0,.018,.043]],.0026,_NICKEL,METAL,m=8)
        b.box([0,.017,.043],[.064,.005,.007],_IRON,METAL)
        b.box([0,.035,-.011],[.051,.004,.024],_NICKEL,METAL,rx(.291))
        b.box([0,.04,-.025],[.046,.004,.013],_IRON,METAL,rx(.167))


def _nazo_pencil(b):
    # Six flats continue through the end ferrule, the point tapers in two materials.
    for a,d,r,s,c,k,m in ((0,.013,.005,.0055,"ca8574",CLOTH,14),
                         (.013,.031,.0057,.0057,_WARM_GOLD,BRASS,14),
                         (.031,.167,.0058,.0058,"324236",URUSHI,6),
                         (.167,.181,.0058,.0013,"dfb67d",WOOD,6),
                         (.181,.186,.0014,.0003,"393536",PLAIN,9)):
        b.rod([a,0,0],[d,0,0],r,c,k,m=m,s=s,cap=True)
    for x in (.015,.019,.025,.029):
        b.ring([x,0,0],.0057,.00086,"865c33",BRASS,14,4,rz(pi/2))
    b.box([.064,.0052,.001],[.044,.0012,.0021],_WARM_GOLD,BRASS)


def _nazo_cup(b,c):
    b.lathe(O,[(.001,.001),(0,.045),(.001,.052),(.004,.055),(.007,.076),
               (.014,.098),(.016,.103),(.017,.102)],IVORY,PORCELAIN,m=48)
    b.lathe(O,[(.017,.102),(.015,.096),(.0088,.081)],c,GLAZE,m=48)
    b.lathe(O,[(.0088,.081),(.006,.061),(.0054,.001)],IVORY,PORCELAIN,m=48)
    for y,r in ((.017,.102),(.009,.081)):b.ring([0,y,0],r,.0015,_WARM_GOLD,BRASS,48,6)
    cup(b,[0,.0054,0],IVORY,"35221e",.057,.09)
    b.lathe(O,[(.066,.0578),(.086,.0589),(.093,.0594)],c,GLAZE,m=44)
    for h,r in ((.068,.0578),(.093,.0594)):b.ring([0,h,0],r,.00145,_WARM_GOLD,BRASS,42,6)
    spoon(b,[.003,.015,.082],a=.071)


def clue_kit(b,p):
    """An original paper puzzle. Each object rests on the same table datum."""
    with b.at(p):
        with b.at([-.038,0,.133],-.093):_nazo_pad(b)
        with b.at([-.162,0,-.209],-.071):_nazo_case(b)
        with b.at([.224,.011,.097],rot(-.362)@rx(-.03)):_nazo_lens(b)
        with b.at([-.312,.005,.194],.221):_nazo_key(b)
        with b.at([.329,0,-.166]):_nazo_cup(b,"487c81" if p[2]>0 else "853d42")
        with b.at([.018,.0058,-.159],-.162):_nazo_pencil(b)


def bistro_seat(b,p,a=0):
    # Dark timber spindles, scalloped top rail and pale upholstered seat,
    # as seen on the window side in the Morinosato branch.
    with b.at(p,a):
        timber="462b24"
        stool(b,O,.397,.399,.442,c=timber,seat="d8c7ae",back=False,hit=False)
        b.barrier(0,0,.554,.555)
        for s in TWO:
            _craft_wire(b,[[s*.171,.053,.164],[s*.179,.409,.16],[s*.178,.552,.177],
                           [s*.183,.722,.191],[s*.207,.92,.211]],
                        [.014,.017,.016,.015,.018],timber,WOOD,m=10)
            b.rod([s*.185,.448,.184],[s*.197,.454,.19],.007,_WARM_GOLD,BRASS,m=8,cap=True)
        for j in range(5):
            x=(j-2)*.061
            _craft_wire(b,[[x,.427,.176],[x,.651,.182],[x*1.112,.883,.217-.003*(j-2)**2]],
                        [.009,.013,.011],timber,WOOD,m=8)
        # A shallow return across the shoulder follows the curve of the chair.
        x=np.linspace(-.221,.221,19)
        z=.22-.021*(x/.221)**2
        y=.911-.025*(x/.221)**2
        rim=A([[0,-1],[.837,-1],[1,-.717],[1,.531],[.849,1],[-.845,1],[-1,.56],[-1,-.786],[0,-1]])
        b.grid([np.stack([x,y+.038*dy,z+.015*dz],1) for dy,dz in rim],timber,WOOD)
        for i in (0,-1):
            p0=np.column_stack([x[i]+rim[:-1,0]*0,y[i]+.038*rim[:-1,0],z[i]+.015*rim[:-1,1]])
            b.add(p0,[(0,j,j+1) for j in range(1,7)],timber,WOOD,X if i==-1 else -X)
        _craft_wire(b,np.stack([x,y+.023,z+.015],1),.0032,"825636",WOOD,m=6)


def _nazo_booth(b):
    bench(b,O,1.62,c="60789c",back=1.074)
    b.barrier(0,-.279,1.762,.245)
    # Laminated privacy screen and brass end catches. The screen stays
    # between the existing seat and its back plate.
    b.box([0,1.265,-.278],[1.563,.392,.041],"efe9dc",SLATE,bevel=.009)
    b.box([0,1.079,-.282],[1.598,.047,.069],"754935",WOOD,bevel=.011)
    for s in TWO:
        b.box([s*.747,1.116,-.278],[.043,.164,.058],_OLD_GOLD,BRASS)
        _fitting(b,[s*.747,1.162,-.248],.009)
        b.box([s*.763,.226,.001],[.023,.207,.371],"583831",WOOD)
    for j in range(8):
        x=(j-3.5)*.188
        b.rod([x,.162,.244],[x,.318,.244],.004,"372922",METAL,m=6)


def _nazo_book(b,x,y,h,c,i):
    # Keep procedural spine print but carry each cover around all three
    # visible edges. The book block is set back under the cloth binding.
    with b.at([x,y,-.115+.01*sin(i*3.127)]):
        b.box([0,h*.495,0],[.031,h*.972,.173],"e8dcc6",PAPER)
        for s in TWO:
            b.box([s*.0165,h*.5,0],[.003,h,.186],c,83)
        b.box([0,h*.5,.091],[.035,h,.009],c,83)
        b.box([0,.053,.096],[.033,.019,.003],IVORY,PAPER)
        if i%3:
            b.box([0,h-.026,.096],[.034,.005,.003],_WARM_GOLD,BRASS)
            b.box([0,.048,.098],[.016,.003,.002],_IRON,PAPER)
        if i%5==0:b.box([.006,h+.001,-.017],[.008,.002,.102],_OLD_GOLD,SILK)


def _nazo_reading_shelf(b):
    # A few face-out books on brass rests above the staggered library.
    for j,title in enumerate(("書斎","夜行","探偵手帖","密室","鍵")):
        with b.at([-.684+.341*j,1.346,-.047],rx(-.184)):
            c=("a57b53","364b53","744342","5d6659","242939")[j]
            b.box([0,.101,-.012],[.162,.211,.037],"decdb2",PAPER)
            b.box([0,.101,.009],[.168,.22,.009],c,CLOTH)
            b.label([0,.122,.015],.125,.029,title,IVORY,ts="serif")
            for y in (.029,.18):b.box([0,y,.015],[.147,.003,.002],_WARM_GOLD,BRASS)
            b.box([0,.007,.014],[.178,.017,.038],_OLD_GOLD,BRASS)
            for s in TWO:
                b.rod([s*.053,.009,.014],[s*.053,.014,-.163],.004,_OLD_GOLD,BRASS,m=7)
                b.rod([s*.053,.014,-.147],[s*.053,.143,-.028],.004,_OLD_GOLD,BRASS,m=7)
    b.box([0,1.753,-.224],[1.352,.298,.031],"624535",WOOD,bevel=.013)
    for s in TWO:
        b.box([s*.661,1.751,-.201],[.013,.283,.014],_WARM_GOLD,BRASS)
        _fitting(b,[s*.606,1.752,-.204],.009)
    b.label([0,1.754,-.202],1.017,.169,"ミステリー文庫",IVORY,ts="serif")


def detective(b,p):
    """An empty coat stand, bent brass hooks, belted coat and felt hat."""
    with b.at(p):
        b.lathe(O,[(.002,.231),(.024,.248),(.042,.235),(.063,.175),(.084,.103),
                   (.117,.064),(.176,.036),(.719,.031),(1.513,.027),(1.769,.025)],DARK,WOOD,m=32)
        for y,r in ((.077,.11),(.171,.041),(1.409,.038),(1.741,.036)):
            b.ring([0,y,0],r,.006,_OLD_GOLD,BRASS,28,6)
        for i in range(5):
            with b.at(O,tau*i/5):
                _craft_wire(b,[[0,1.412,0],[0,1.501,.077],[0,1.557,.147],[0,1.624,.171],
                               [0,1.651,.159]],.011,"a5824a",BRASS,m=9)
                b.ellipsoid([0,1.654,.159],[.019,.021,.019],_WARM_GOLD,BRASS,m=12,n=7)
        with b.at([0,1.753,.002],rx(.127)@rz(.118)):
            b.lathe(O,[(.001,.003),(.017,.123),(.021,.16),(.027,.192),(.033,.193),(.038,.177),
                       (.036,.128),(.074,.122),(.124,.111),(.153,.091),(.134,.069),(.132,.001)],
                    "44362f",CLOTH,m=48,scale=(.974,1.118))
            b.lathe([0,.049,0],[(0,.131),(.036,.123)],"2f2727",SILK,m=48,scale=(.977,1.112))
            b.box([-.118,.064,.038],[.016,.038,.086],"2e2523",CLOTH,bevel=.006)
            b.box([-.127,.064,.039],[.011,.037,.021],_OLD_GOLD,BRASS)
        # A flared hem and stitched, overlapping lapels read from the entrance.
        theta=np.linspace(0,tau,37)
        rows=[]
        for height,w,depth,pleat in ((.641,.209,.093,.094),(.663,.21,.094,.113),
                                      (1.019,.174,.082,.047),(1.222,.15,.081,.022),
                                      (1.413,.199,.087,.021),(1.548,.193,.064,.017),
                                      (1.587,.084,.039,.008)):
            r=1+pleat*np.sin(theta*7+.44*height)
            rows.append(np.stack([w*np.cos(theta)*r,height+.018*pleat*np.sin(theta*3),
                                  .142+depth*np.sin(theta)*r],1))
        b.grid(rows,"997752",CLOTH,smoothx=True)
        for s in TWO:
            _craft_wire(b,[[s*.161,1.506,.13],[s*.214,1.442,.146],[s*.24,1.172,.133],
                           [s*.239,.992,.144],[s*.221,.951,.164]],
                        [.054,.068,.056,.05,.044],"8d694e",CLOTH,m=14)
            b.box([s*.225,.99,.178],[.089,.044,.034],"654633",CLOTH,bevel=.008)
            b.grid([[[s*.019,1.55,.204],[s*.13,1.562,.17]],
                    [[s*.024,1.467,.231],[s*.143,1.463,.214]],
                    [[s*.015,1.306,.237],[s*.088,1.385,.226]],
                    [[s*.01,1.221,.232],[s*.025,1.251,.233]]],"c19b6d",CLOTH,n=Z)
            for y in (1.346,1.27,1.068,.983):
                disc(b,[s*.046,y,.242],.012,.023,"4e3326",WOOD,m=12)
        b.lathe([0,1.152,.142],[(0,.166),(.051,.161)],"745036",CLOTH,m=24,scale=(1,.548))
        b.box([.028,1.173,.235],[.067,.049,.017],_OLD_GOLD,BRASS,bevel=.006)
        b.box([.03,1.174,.245],[.047,.03,.008],"654534",CLOTH)
        b.barrier(0,.071,.734,.683)


def _nazo_beans(b,index,tint):
    """Square-sided glass hopper: threaded cap, curved paper label and a
    broken surface of roasted beans behind the glass."""
    rng=detail_rng(b,("bean",index))
    t=np.linspace(0,tau,29)
    def layer(y,r,rounding):
        x=np.cos(t);z=np.sin(t)
        return np.stack([np.sign(x)*np.abs(x)**rounding*r,y+0*t,
                         np.sign(z)*np.abs(z)**rounding*r],1)
    def body(rows,c,k):
        b.grid([layer(*row) for row in rows],c,k,smoothx=True)
    body([(.001,.087,.53),(.006,.098,.467),(.018,.103,.455),
          (.235,.103,.455),(.248,.098,.49),(.263,.079,.76),(.266,.074,1),
          (.284,.074,1),(.285,.069,1),(.262,.068,1)],"cadad7",GLASS)
    h=rng.uniform(.168,.234)
    body([(.013,.083,.495),(.022,.094,.464),(h,.094,.465),
          (h+.004,.059,.661),(h+.001,.001,.98)],tint,GLAZE)
    for i in range(47):
        a=i*2.399963
        if i<17:
            v=V(.019*sqrt(i)*cos(a),h+.003,.019*sqrt(i)*sin(a))
        else:
            x,z=cos(a),sin(a)
            v=V(.092*np.sign(x)*abs(x)**.481,rng.uniform(.026,h-.006),.092*np.sign(z)*abs(z)**.481)
        b.ellipsoid(v,[.011,.0067,.0081],C(tint)*rng.uniform(.687,1.343),GLAZE,
                    m=7,n=4,a=rot(a)@rz(rng.uniform(-.87,.79)))
    lid=_IRON if index>2 else "e5d7ba"
    b.lathe(O,[(.272,.076),(.277,.083),(.301,.083),(.307,.076),(.31,.001)],
            lid,METAL,m=24)
    b.ring([0,.269,0],.074,.0031,_WARM_GOLD,BRASS,24,6)
    for i in range(24):
        with b.at(O,i*tau/24):
            b.box([0,.289,.082],[.0037,.018,.006],C(lid)*1.236,METAL)
    with b.at([0,.136,.106]):
        b.box(O,[.158,.137,.004],"efe6d0",WASHI,bevel=.0018)
        for s in TWO:
            b.box([s*.071,0,.003],[.0017,.12,.0016],_DARK_BRASS,PAPER)
            b.box([0,.06*s,.003],[.143,.0017,.0016],_DARK_BRASS,PAPER)
        b.label([0,.035,.004],.109,.016,"珈琲豆",_IRON,ts="serif")
        b.label([0,-.011,.004],.061,.031,"%02d"%(index+1),_IRON,ts="serif")
        for a in (-1,1):
            b.box([0,a*.045-.003,.004],[.091,.0016,.0014],"87624b",PAPER)


def _nazo_slate(b,p,w,h,ink,wood,items):
    """Recessed chalk panel with mitred timber surround, menu and ornaments."""
    with b.at(p):
        b.box(O,[w,h,.058],wood,WOOD,bevel=.014)
        b.box([0,0,.03],[w-.086,h-.09,.014],"313934",SLATE)
        for s in TWO:
            b.box([s*(w*.5-.034),0,.041],[.018,h-.036,.027],wood,WOOD,bevel=.006)
            b.box([0,s*(h*.5-.037),.041],[w-.054,.022,.027],wood,WOOD,bevel=.006)
            for u in TWO:_fitting(b,[u*(w*.5-.037),s*(h*.5-.038),.056],.006)
        b.label([0,.311*h,.041],w*.742,h*.118,ink,"fff5d4",ts="serif")
        b.box([0,.211*h,.042],[w*.763,.006,.006],"b9c9a7",PAPER)
        for i,name in enumerate(items):
            y=h*(.11-.434*i/max(1,len(items)-1))
            b.label([0,y,.041],min(w*.71,.079*len(name)),h*.067,name,
                    ("ffe7cc","c9d6b4","ead3a3","f5d6bf")[i%4],ts="serif")
            for s in TWO:
                disc(b,[s*.391*w,y,.046],.009,.008,_WARM_GOLD,BRASS,m=10)
        b.box([0,-h*.5+.031,.076],[w-.027,.032,.118],wood,WOOD,bevel=.009)


def _nazo_grinder(b,x,y,z):
    with b.at([x,y,z]):
        b.box([0,.047,0],[.361,.093,.377],"30333b",METAL,bevel=.031)
        b.lathe([0,0,-.074],[(.086,.129),(.308,.102),(.402,.144),(.465,.129),(.511,.071)],
                "8a4134",METAL,m=22)
        b.lathe([0,.511,-.074],[(0,.072),(.178,.161),(.296,.163),(.298,.147),(.18,.141)],
                "c2d3d9",GLASS,m=24)
        b.lathe([0,.511,-.074],[(0,.063),(.183,.147),(.218,.145),(.224,.001)],"4e342d",GLAZE,m=20)
        b.rod([0,.791,-.074],[0,.818,-.074],.168,_IRON,METAL,m=24,cap=True)
        b.box([0,.375,.094],[.135,.113,.161],"55565b",METAL,bevel=.013)
        disc(b,[0,.391,.193],.073,.063,_IRON,METAL,m=24)
        b.ring([0,.391,.197],.061,.004,_NICKEL,METAL,20,6,rx(pi/2))
        b.rod([0,.36,.139],[0,.267,.139],.036,_NICKEL,METAL,m=14)
        b.lathe([0,.091,.119],[(0,.061),(.106,.074),(.11,.067),(.067,.065)],
                "d0c6ac",METAL,m=18)


def _nazo_bar(b):
    # Structural shelf, serving hatch and the raised counter ledge. These are
    # derived from the Morinosato photos; the service side is extrapolated.
    b.box([.144,.727,-7.592],[8.622,1.456,.691],"79533d",WOOD)
    b.box([.144,2.137,-7.751],[8.622,1.322,.106],"514842",METAL)
    b.box([.144,1.568,-7.526],[8.622,.058,.688],"af8359",WOOD)
    b.box([.486,2.219,-7.526],[3.472,.058,.688],"96877a",METAL)
    b.barrier(.144,-7.498,8.996,.927)
    for x in np.linspace(-3.774,4.06,10):
        b.box([x,.766,-7.231],[.837,1.294,.043],"896548",WOOD)
        b.box([x+.321,.983,-7.187],[.027,.321,.057],_NICKEL,METAL)
    for x in (-4.049,-1.402,1.287,4.382):
        b.box([x,2.133,-7.674],[.049,1.557,.069],"2b3435",METAL)
        b.box([x,1.51,-7.445],[.041,.041,.526],_NICKEL,METAL)
    _nazo_slate(b,[-2.671,2.188,-7.474],2.255,1.041,"C O F F E E","664634",
                ("名探偵ブレンド","自家焙煎珈琲","ガトーショコラ","本日のデザート"))
    b.label([.68,2.733,-7.632],2.423,.231,"自家焙煎　謎屋珈琲店","efe2c3",ts="serif")
    for j,x in enumerate((-.698,.413,1.612)):
        litbar(b,x,2.158,-7.313,.867,.083,h=.043)
    for i in range(23):
        tint=choose(["503128","402923","48312a"])
        if i<14:
            with b.at([.111+i*.266,1.152,-5.897]):_nazo_beans(b,i,tint)
        else:
            jar(b,[-.467+(i-14)*.322,1.6,-7.45],.314,tint,str(i+1),.1,"342d28")
        if i>=14:continue
        x=-1.086+i*.234
        if i%3==0:dripper(b,[x,2.248,-7.432])
        else:cup(b,[x,2.248,-7.432],IVORY,None,.084,.118)
    for x in (2.714,3.387):_nazo_grinder(b,x,1.598,-7.459)
    b.box([.473,.961,-5.89],[6.757,.367,.265],"996035",WOOD)
    b.box([.473,1.128,-5.889],[6.813,.048,.341],"c99258",WOOD,bevel=.009)
    b.barrier(.452,-5.588,6.931,1.139)
    for i in range(6):
        x=-2.006+.949*i
        b.box([x,.427,-5.149],[.927,.692,.051],"a96c40",WOOD)
        with b.at([x,.841,-5.703]):
            if i==2:continue
            b.box([0,.029,0],[.431,.058,.083],"8d623e",WOOD,bevel=.008)
            b.box([0,.146,-.005],[.291,.253,.028],"802f35",CLOTH,rx(-.089))
            b.box([0,.155,.008],[.263,.217,.016],"f3e4da",WASHI,rx(-.089))
            b.box([0,.19,.021],[.215,.032,.005],"8b4830",PAPER)
            disc(b,[-.062,.124,.027],.042,.013,"b98752",GLAZE,m=16)
            for j in range(4):
                b.box([.054,.096+j*.018,.031],[.097,.006,.003],_IRON,PAPER)
    # Foot rail and timber end returns.
    b.rod([-2.859,.213,-5.139],[3.813,.213,-5.139],.022,_OLD_GOLD,BRASS,m=14,cap=True)
    for x in np.linspace(-2.639,3.786,6):
        b.rod([x,.211,-5.239],[x,.211,-5.116],.019,_OLD_GOLD,BRASS,m=9,cap=True)
    for s in TWO:
        x=.473+s*3.341
        b.box([x,.889,-5.582],[.064,.713,.785],"b07a45",WOOD,bevel=.016)
        b.box([x,1.203,-5.581],[.071,.062,.781],"e1a866",WOOD,bevel=.012)
    with b.at([3.129,2.272,-7.296]):
        for s in TWO:
            b.rod([s*.492,.069,0],[s*.492,.588,0],.014,_NICKEL,METAL,m=8)
        b.box([0,.563,0],[1.139,.167,.572],"57575d",METAL,bevel=.021)


def _nazo_window(b,side,w,z):
    # The Morinosato storefront uses pale small-format tile, a recessed
    # entrance, square blue door muntins and a wide dining-room window.
    with b.at([side*(w*.25+.387),0,z]):
        span=w*.5-.734
        x=-side*.227;u=1.034
        face="d8d3c9"
        b.box([0,.352,0],[span,.724,.215],face,BRICK)
        b.box([0,2.838,0],[span,.632,.215],face,BRICK)
        for left,right in ((-span*.5,x-u),(x+u,span*.5)):
            b.box([.5*(left+right),1.614,0],[right-left,1.827,.214],face,BRICK)
        screen(b,[x,1.61,.029],2.104,1.835,"575e66","bed0d8",1.053,2.03,True)
        b.box([x,.691,-.018],[2.217,.083,.391],"795136",WOOD,bevel=.012)
        for v in np.linspace(-1.008,1.008,17):
            b.box([x+v,2.341,.012],[.112,.293,.032],"d5c4a5",CLOTH,rx(.079))
        b.box([x,2.476,.004],[2.171,.081,.129],"5b493d",METAL)
        # A shallow return inside the glazing makes the masonry depth clear.
        for s in TWO:
            b.box([x+s*1.034,1.613,-.034],[.054,1.771,.184],"887767",METAL)
        for edge in (-1.638,1.698):
            b.box([edge,1.581,.109],[.023,3.106,.019],"aca79f",METAL)
        b.box([0,.084,.124],[span,.18,.079],"847f79",GRANITE)
        if side<0:
            # Small checkered tile panel at the menu end of the recess.
            with b.at([1.454,0,.111]):
                for j in range(14):
                    for k in range(6):
                        b.box([.17*(k-2.5),.246+.169*j,.011],[.165,.166,.03],
                              "615250" if (j+k)%2 else "e7dec9",TILE)
                b.box([0,1.66,.053],[.837,1.133,.051],"633e32",WOOD)
                b.box([0,1.659,.085],[.784,1.08,.015],"f5eed3",PAPER)
                b.label([0,2.019,.096],.615,.129,"ミステリー",_IRON,ts="sans")
                for j,c in enumerate(("955841","39626a","896042")):
                    b.box([0,1.754-.227*j,.096],[.646,.187,.009],c,PAPER)
                    b.label([0,1.748-.227*j,.104],.527,.073,
                            ("自家焙煎","謎解き","デザート")[j],IVORY,ts="serif")
        else:
            b.box([-1.722,1.116,.201],[.391,.521,.221],"557379",METAL,bevel=.023)
            b.box([-1.722,1.218,.308],[.315,.059,.041],"2f3f44",METAL)
            b.box([-1.722,1.24,.328],[.339,.041,.074],_NICKEL,METAL,rx(.233))
            disc(b,[-1.728,.986,.334],.028,.039,_NICKEL,METAL,m=14)
    with b.at([side*3.934,0,z+2.29]):
        # The exposed forward columns have actual tiled returns.
        for i in range(36):
            for j in range(3):
                b.box([(j-1)*.163,.021+i*.151,.004],[.157,.147,.018],
                      C("cdc9c3")*(.984+.029*sin(i*2.07+j*1.336)),TILE)
        b.box([0,.117,.031],[.526,.239,.069],"777676",STONE)


def _nazo_threshold(b,z):
    for u in (-2.166,0,2.166):
        b.box([u,3.278,z+1.876],[.121,.496,.591],"55483a",METAL)
        b.rod([u,3.754,z+2.189],[u,3.756,z+2.518],.038,"453f38",METAL,m=8)
        b.rod([u,3.818,z+2.464],[u,3.635,z+2.464],.089,"454646",METAL,m=14,cap=True)
        b.rod([u,3.62,z+2.464],[u,3.643,z+2.464],.067,"fff3c9",MILK,m=14,cap=True)
    b.box([0,3.734,z+2.164],[5.011,.113,.119],"6e675c",METAL)
    for s in TWO:
        b.box([s*2.501,3.436,z+2.183],[.046,.616,.161],_OLD_GOLD,BRASS)
        b.box([0,3.361+s*.249,z+2.251],[4.928,.024,.024],_WARM_GOLD,BRASS)
        litbar(b,1.884*s,2.726,z+1.154,.177,.743,h=.046)
    for y in (.288,1.292,2.286):
        b.rod([.684,y,z+.162],[.684,y+.137,z+.162],.022,_NICKEL,METAL,m=10,cap=True)
    # Two menu boards in the alcove, kept to the same side as the OPEN sign.
    with b.at([-1.971,-.042,z+.524],-.071):
        with b.at([0,.653,.118],rx(-.146)):
            _nazo_slate(b,O,.872,1.144,"C A F E","744733",("珈琲豆","ブレンド","トースト","謎解き"))
        for s in TWO:
            b.rod([s*.358,.012,.224],[s*.358,1.184,.041],.023,"613b2d",WOOD,m=8)
            b.rod([s*.358,.003,-.214],[s*.358,1.184,.047],.024,"613b2d",WOOD,m=8)
            b.rod([s*.358,.492,-.118],[s*.358,.492,.154],.014,"ad9570",BRASS,m=7)
        b.barrier(0,.04,1.026,.721)
    b.barrier(1.067,z+.237,.529,.413)
    b.barrier(-.953,z+.218,.437,.331)
    b.barrier(-1.225,z+.181,.788,.292)
    for side in TWO:b.barrier(side*4.453,z-.171,.523,.192)
    b.box([0,-.009,z+.026],[1.352,.024,.944],"515965",PLAIN)
    for i in range(16):
        b.box([0,.002,z-.37+i*.051],[1.306,.008,.009],"7a7c79",METAL)
    for i in range(9):
        b.box([-3.34,-.038,z+3.867+.642*i],[1.448,.008,.313],"e9e2d5",PAVING)
    for x in (-1.219,3.616):
        b.box([x,-.034,z+8.307],[.522,.014,.639],"65696a",METAL)
        for i in range(11):
            b.box([x+(i-5)*.044,-.022,z+8.306],[.018,.009,.566],"3c4344",METAL)


def _nazo_pastry(b,p):
    # Square chocolate torte and whipped cream, served on a square plate.
    with b.at(p):
        b.box([0,.01,0],[.229,.017,.187],"f0e9dc",PORCELAIN,bevel=.008)
        for s in TWO:
            b.box([0,.017,s*.088],[.222,.013,.009],IVORY,PORCELAIN,bevel=.003)
            b.box([s*.107,.017,0],[.009,.013,.174],IVORY,PORCELAIN,bevel=.003)
        for j in range(7):
            x=np.linspace(-.081,.052,13)
            _craft_wire(b,np.stack([x,x*0+.021,.016*j-.048+x*.193],1),.0021,
                        "55332b",GLAZE,m=6)
        with b.at([-.019,.02,0],.116):
            b.box([0,.02,0],[.097,.041,.059],"4b261f",FOOD,bevel=.004)
            b.box([0,.041,0],[.094,.005,.058],"633023",GLAZE,bevel=.002)
            for i in range(67):
                x=.041*sin(i*3.7);z=.024*sin(i*4.539)
                b.ellipsoid([x,.044,z],[.0014,.0011,.0016],"f7dabf",FOOD,5,3)
        t=np.linspace(0,tau*2.57,46)
        u=np.linspace(.016,.001,len(t))
        _craft_wire(b,np.stack([.073+u*np.sin(t),.027+t*.002,.013+u*np.cos(t)],1),
                    np.linspace(.011,.001,len(t)),IVORY,FOOD,m=9)


def _nazo_tables(b):
    for i in range(3):
        z=2.992-i*2.731
        with b.at([-3.836,.745,z-.134]):
            b.box([0,.012,0],[.19,.019,.154],"ac804f",WOOD,bevel=.006)
            b.lathe([-.021,.021,.013],[(0,.046),(.024,.057),(.073,.055),(.079,.048),
                    (.089,.039),(.102,.017),(.11,.01),(.111,.001)],"f0ece1",PORCELAIN,m=20)
            b.ring([-.021,.096,.013],.054,.002,_OLD_GOLD,BRASS,20,6)
            b.rod([.059,.023,0],[.059,.111,0],.017,"dfd5b7",GLASS,m=14,cap=True)
            b.rod([.059,.107,0],[.059,.122,0],.019,_NICKEL,METAL,m=14,cap=True)
        if i>0:_nazo_pastry(b,[-2.996,.745,z+.063])
    for x,z in ((1.276,-1.985),(1.245,1.191),(3.471,-2.813),(3.466,2.311)):
        with b.at([x,.748,z],-.19):
            b.box([0,.005,0],[.17,.009,.227],"833731",URUSHI,bevel=.004)
            b.box([0,.011,0],[.159,.004,.211],"ebdfc6",WASHI)
            with b.at([0,.014,0],rx(-pi/2)):
                b.label([0,.067,.001],.126,.022,"お客様への挑戦",_IRON,ts="serif")
                b.label([0,.002,.001],.08,.036,"Q.1",_IRON,ts="serif")
                for j in range(3):b.box([0,-.043-.012*j,0],[.134,.002,.002],_DARK_BRASS,PAPER)


def _nazo_ceiling(b,h):
    for x,z in ((-.152,.824),(.17,-4.66)):
        with b.at([x,h-.019,z]):
            b.box([0,-.021,0],[1.148,.058,1.062],"dfd8ca",METAL,bevel=.021)
            b.box([0,-.061,0],[.971,.034,.907],"908c82",METAL)
            b.box([0,-.084,0],[.752,.027,.693],"efe9dc",METAL)
            for s in TWO:
                for k in range(3):
                    b.box([0,-.081,s*(.383+k*.029)],[.874,.016,.009],"ded4c2",METAL)
                    b.box([s*(.407+k*.029),-.082,0],[.009,.016,.714],"ded4c2",METAL)
    for z in (-6.731,.952,6.703):
        b.rod([-2.673,h-.039,z],[-2.673,h,z],.086,"dbd8d3",METAL,m=14,cap=True)
        b.rod([-2.673,h-.061,z],[-2.673,h-.037,z],.062,"c1bbb2",METAL,m=14,cap=True)


def _nazo_art(b,w,d):
    # Posters sit flush to the plaster above the dark right-hand tables.
    for j,z in enumerate((-2.791,-.218,2.355,4.928)):
        with b.at([w/2-.024,1.822,z],-pi/2):
            tint=("875642","7d3742","375961","5d6f56")[j]
            b.box(O,[.516,.677,.049],"573832",WOOD,bevel=.009)
            b.box([0,0,.026],[.471,.631,.012],"f1e0bf",WASHI)
            b.box([0,.178,.033],[.408,.208,.006],tint,WASHI)
            b.label([0,.173,.038],.361,.088,("自家焙煎","珈琲時間","今月の謎","おすすめ")[j],IVORY,ts="serif")
            with b.at([-.052,-.064,.038],rz(j*.358-.275)):
                for i in range(2):
                    with b.at([i*.103,0,0],rz(-.339+i*.807)):
                        b.ellipsoid(O,[.042,.077,.008],("80452d","623a2b")[i],URUSHI,12,7)
                        _craft_wire(b,[[.006*sin(t*4.6),.058*t,.008] for t in np.linspace(-1,1,11)],
                                    .003,"f1cc84",WASHI,m=5)
            for k in range(3):
                b.box([0,-.191-.027*k,.033],[.341-.039*(k%2),.007,.005],tint,WASHI)
            for side in TWO:
                b.box([side*.213,-.017,.034],[.004,.548,.005],_OLD_GOLD,BRASS)
    # Trim and outlets under the wall posters, as on the opposite wall.
    for s in TWO:
        with b.at([s*w/2,0,0],-s*pi/2):
            b.box([0,1.86,.002],[d-.215,2.316,.009],"f4eada",60)
            b.box([0,.407,.011],[d-.23,.642,.025],"724e38",WOOD)
            b.box([0,.739,.027],[d-.23,.034,.059],"503830",WOOD,bevel=.006)
            for z in (-4.249,-1.724,1.681,4.227):
                b.box([z,.413,.028],[.134,.089,.019],"f0e4cb",SLATE,bevel=.007)
                for i in [-1,1]:
                    for k in [-1,1]:
                        b.box([z+i*.029+k*.008,.414,.039],[.004,.019,.004],"604940",METAL)
    with b.at([w*.5-.027,0,-5.684],-pi/2):
        b.box([0,1.142,0],[1.105,2.279,.054],"88664e",WOOD)
        b.box([0,1.104,.026],[.968,2.207,.024],"b08b69",WOOD)
        b.box([.34,1.047,.047],[.061,.183,.029],_NICKEL,METAL,bevel=.007)
        b.rod([.34,1.079,.061],[.34,1.079,.102],.017,_NICKEL,METAL,m=9)
        b.rod([.34,1.079,.102],[.203,1.079,.102],.014,_NICKEL,METAL,m=10,cap=True)
        b.box([0,1.551,.049],[.256,.105,.016],"625145",WOOD)
        b.label([0,1.551,.059],.218,.056,"STAFF",IVORY,ts="serif")


def nazoya():
    w=9.634;d=15.698;h=3.08
    b=location("nazoya","謎屋珈琲店　金沢杜の里店",[-.034,5.795,.044,-.133,0],fov=56,shadow=23)
    interior(b,w,d,h,wall="f4eada",wood="674532",planks="a5764c",modern=True,lights=None,ceiling="f9f3e8",front=False)
    # Three four-place tables and four pairs of spindle-back chairs.
    for i in range(3):
        z=2.992-i*2.731
        x=-3.213
        pedestal(b,[x,0,z],1.531,.794,c="734132",h=.745)
        for s in TWO:
            for k in TWO:
                if i==0 and s>0 and k>0:continue
                with b.at([x+k*(.479 if i==0 and s>0 else .401),0,z+s*.589],0 if s>0 else pi):
                    bistro_seat(b,O)
        if i==0:
            bistro_seat(b,[x+1.256,0,z-.668],-.712)
            clue_kit(b,[x+.16,.745,z])
        else:
            coffee(b,[x-.192,.745,z+.081],i%2)
            menu(b,[x+.531,.745,z-.058],words="珈琲")
        with b.at([-w/2+.016,1.742,z],pi*.5):
            handbill(b,O,.532,.627,["名探偵","珈琲","秘密"][i],["744535","8b744d","505953"][i])
    for i in range(4):
        z=-2.791+i*2.573
        x=3.677
        pedestal(b,[x,0,z],.881,.723,c="72432f")
        for s in TWO:
            bistro_seat(b,[x,0,z+s*.569],0 if s>0 else pi)
        if i in (0,2):coffee(b,[x+.116,.748,z-.035],i==2)
        else:
            menu(b,[x-.061,.748,z-.115],words="ブレンド")
            glass(b,[x+.234,.75,z+.127],"cfc7ae",.081,.123)
    _nazo_tables(b)
    _nazo_art(b,w,d)
    _nazo_ceiling(b,h)
    # Two small booths, the bookshelf and the stand for the detective hat by the entrance.
    for i in range(2):
        x=1.742;z=-1.787+i*2.957
        with b.at([x,0,z]):
            pedestal(b,O,1.361,.654,c="945737")
            for s in TWO:
                with b.at([0,0,s*.669],0 if s==-1 else pi):
                    _nazo_booth(b)
            if i==1:coffee(b,[.298,.748,.07])
            else:menu(b,[-.27,.748,.03],words="挑戦")
    b.box([2.695,.657,-.298],[.077,1.314,6.086],"dcc39f",WOOD)
    b.barrier(2.695,-.299,.393,6.311)
    b.box([2.695,1.337,-.298],[.128,.067,6.177],"895b39",WOOD)
    with b.at([-4.361,0,5.533],pi/2):
        cubbies(b,O,3,4,.585,.331,.262,"9d6b46")
        b.barrier(0,-.133,1.918,.597)
        for i in range(3):
            for j in range(4):
                for k in range(13):
                    x=(i-1)*.585+(k-6)*.039
                    ht=U(.181,.267)
                    y=.331*j+.026
                    _nazo_book(b,x,y,ht,choose(PALETTE+LINENS),i*52+j*13+k)
        _nazo_reading_shelf(b)
    detective(b,[-2.455,0,7.254])
    sprig(b,[-3.758,0,6.848],1.685)
    b.barrier(-3.48,6.994,2.071,1.766)
    b.barrier(-3.831,6.629,1.606,2.057)
    # Six counter seats with jars, grinders and the copper filters.
    z=-5.532
    rectall(b,.529,z,6.631,.762,0,.774,"98653e",WOOD)
    over(b,[.473,.841,z],6.811,.97,"c38b55",WOOD,.077)
    for i in range(6):
        x=-2.006+.949*i
        bistro_seat(b,[x,0,z+.732],0)
        if i==2:clue_kit(b,[x,.841,z+.034])
        elif i in (0,5):coffee(b,[x+.171,.842,z+.141],i)
        else:menu(b,[x,.841,z-.242],.229,.31,"名探偵")
    _nazo_bar(b)
    with b.at([-4.689,2.415,.224],pi/2):watch(b,O,.31,"313840","b08355",True)
    for x in [-3.371,.407,3.357]:
        for z in [-6.286,-3.48,-.429,2.682,5.694]:
            b.rod([x,h-.039,z],[x,h,z],.113,"ddd7cd",m=12,cap=True)
            b.rod([x,h-.048,z],[x,h-.033,z],.088,"fff1df",MILK,m=12,cap=True)
            b.light([x,h-.181,z],4.084,"ffeac5",.531)
    # The recessed blue doorway and parking forecourt.
    z=d/2
    for s in TWO:
        x=s*(w*.25+.387)
        _nazo_window(b,s,w,z)
        b.box([x,2.941,z+1.114],[w*.5-.431,.247,2.279],"b6afa8",PAVING)
        for r in range(2):
            xx=s*(.704+r*3.958)
            b.box([xx,1.403,z+.042],[.103,2.816,.314],"1f457a",METAL)
        b.box([s*3.932,2.782,z+1.149],[.497,5.588,2.274],"aaa399",BRICK)
        b.barrier(s*3.932,z+1.149,.812,2.674)
    b.box([0,2.905,z+.693],[w+.091,.334,2.94],"848383",PAVING)
    b.box([0,5.359,z-3.622],[w,4.726,7.396],"a9a098",BRICK)
    for x in [-3.24,0,3.24]:
        screen(b,[x,4.568,z+.177],2.876,2.379,"686467","7798b0",.917,1.131)
    b.box([0,3.366,z+2.175],[4.98,.531,.137],"b4a48e",METAL)
    b.label([0,3.341,z+2.259],4.471,.309,"謎屋珈琲店　　MYSTERY CAFE","efe2cc",glow=True)
    with b.at([.734,0,z],1.397):
        for y in [.379,2.481,1.029]:
            b.box([-.685,y,0],[1.376,.136,.107],"1f4988",WOOD)
        b.box([-.692,.478,0],[1.36,.913,.09],"123777",WOOD)
        screen(b,[-.695,1.733,0],1.355,1.484,"184484","bacdd6",.436,.37,True)
        for y in (1.042,1.339):
            b.rod([-1.251,y,.027],[-1.251,y,.104],.019,_OLD_GOLD,BRASS,m=10)
        b.rod([-1.251,1.035,.103],[-1.251,1.351,.103],.023,GILT,BRASS,m=12)
    b.barrier(.751,z+.636,.781,1.716)
    b.box([0,2.583,z],[1.629,.117,.233],"1c4676",WOOD)
    b.box([0,2.789,z],[1.579,.351,.157],"c6c3bb",BRICK)
    _nazo_threshold(b,z)
    b.box([-.961,.523,z+.171],[.349,1.052,.097],"68362d",WOOD,rx(-.179))
    b.label([-.961,.532,z+.238],.279,.828,"OPEN",IVORY,a=rx(-.179),ts="sans",vertical=True)
    lane(b,w,d,h,length=25,depth=10.562,city=True)
    _shop_aprons(b,w,d,25)
    for i in [-2,-1,1,2]:
        x=i*2.41
        b.box([x,-.041,z+6.411],[.093,.014,5.78],IVORY,PAVING)
        for dx in [-.478,.43]:
            b.box([x-1.197+dx,.044,z+3.411],[.508,.157,.237],"8e8a86",GRANITE,bevel=.037)
            b.barrier(x-1.197+dx,z+3.411,.761,.493)
    b.walk(rect(-.483,z-.292,.458,z+.481))
    points(b,door=[-2.136,14.942,-.299,.103,-.044],case=[-2.894,3.845,.117,-.803,0],
           counter=[-.871,-3.484,.014,-.113,0],jar=[3.546,-4.743,.295,.053,0],
           study=[-2.457,5.591,1.577,-.256,0])
    return b
