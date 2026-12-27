"""The three inns. Banqueting rooms, courtyard and the atrium and suite in Kaga."""
from food import *


def iris(b,p,r,c):
    with b.at(p):
        for j in range(3):
            with b.at(O,2.094*j):
                fine_petal(b,[0,.002,0],r*.399,r,.014,.021,c)
                fine_petal(b,[0,.004,0],r*.117,r*.601,.016,.084,"f5bc65")
                fine_petal(b,[0,.006,0],r*.259,r*.758,.022,1.13,col(c,IVORY,.153))
        b.ellipsoid([0,.024,0],[r*.168,.017,r*.169],"ecaf3c",BRASS,12,6)


def gold_screen(b,p,w,h,style=0):
    """Gold-ground landscape made from overlapping bands of gold leaf and ink washes."""
    with b.at(p):
        b.box(O,[w,h,.105],"71412c",WOOD)
        b.box([0,0,.053],[w-.081,h-.072,.032],"dbb36a",WASHI)
        with b.at([0,0,.074],rx(pi/2)):
            for i in range(4):
                v=np.linspace(-.491,.491,108)
                x=v*w
                z=h*(-.19+i*.092+np.sin(6.813*v+i)*.067+np.cos(28*v+1.213*i)*.042+np.sin(65*v)*.018)
                y=v*0+i*.0012
                b.grid([np.stack([x,y,z],1),np.stack([x,y,y*0+.37*h],1)],
                       ["d8b16a","bfa666","8d9d52","687536"][i],WASHI,shade=np.repeat([1.067,.926],len(v)))
            b.box([0,.012,h*.229],[w*.984,.004,h*.493],"a9af8e",WASHI)
            # A small roof on the hill, cloud shapes and lake ripples.
            for i in range(70):
                x=U(-.453,.454)*w
                b.ellipsoid([x,.017,U(.093,.417)*h],[U(.069,.244),.0013,U(.004,.017)],
                            choose(["cec59a","878f77","d3c395"]),WASHI,9,3)
            for i in range(26):
                x=U(-.418,.418)*w
                b.ellipsoid([x,.022,U(-.417,-.221)*h],[U(.123,.5),.001,U(.013,.063)],
                            choose(["eac782","ebc67a","d9b668"]),WASHI,13,3)
            if style==1:
                b.rod([0,.025,-.493],[0,.026,-.493],.244,"cf5532",CLOTH,m=37,cap=True)
            for s in TWO:
                for j in range(11):
                    x=s*w*U(.302,.434)
                    z=h*U(-.067,.159)
                    b.ellipsoid([x,.026,z],[.186,.003,.059],"57603c",CLOTH,m=8,n=4,irreg=.147)
                for i in range(9):
                    x=s*w*U(.275,.438)
                    z=U(-.013,.343)*h
                    for j in range(3):
                        a=U(-.824,.825)
                        with b.at([x,.042,z],a):
                            fine_petal(b,[0,0,-.129],.049,.518,.009,.0,choose(["526238","657844","879455"]))
                    iris(b,[x,.046,z],U(.081,.171),choose(["704985","dda34d","80629b"]))
        _castle_screen(b)
        for x in np.linspace(-w/2,w/2,max(4,int(w/.936))+1):
            b.box([x,0,.148],[.018,h,.012],"966638",WOOD)


def _daikon(b,p,r,n):
    """Nest of julienned daikon under a serving of sashimi."""
    with b.at(p):
        for i in range(n):
            a=i*2.375
            t=np.linspace(-1,1,9)
            x=r*t
            z=r*(.123*np.sin(5.011*t+a)+.481*cos(a))
            y=.004+.014*(1-t*t)+.002*np.cos(4*t+a)
            b.tube(np.stack([x*cos(a)+z*sin(a),y,z*cos(a)-x*sin(a)],axis=1),
                   .0019,"efe5ce" if i%2 else "e1d4b9",FOOD,m=4)


def _fish_garnish(b):
    # A small sea bream head and a splayed tail tucked into the side garnish.
    with b.at([-.233,.219,.022],rot(.505)@rz(-.454)):
        u,v=np.meshgrid(np.linspace(0,tau,29),np.linspace(0,1,12))
        x=-.067+.114*v
        a=np.sin((v*.661+.063)*pi)**.852
        y=.055*a*np.sin(u)-.023*(1-v)
        z=.033*a*np.cos(u)
        tide=np.clip(.503+.471*np.sin(u)+.157*np.cos(3.237*v),0,1)
        tone=col("f1ddc4","9d5b45",tide[...,None])
        b.grid(np.stack([x,y,z],axis=2),tone,FOOD)
        b.rod([.036,0,0],[.043,0,0],.037,"edb896",FOOD,m=24,cap=True)
        for s in TWO:
            with b.at([-.018,.014,s*.028],0 if s>0 else pi):
                b.rod(-Z*.004,Z*.004,.012,"dbb17b",GLAZE,m=20,cap=True)
                b.rod(Z*.004,Z*.007,.0083,"282627",GLAZE,m=16,cap=True)
                b.ellipsoid([-.002,.003,.007],[.002]*3,IVORY,GLAZE,8,4)
            b.tube([[.018,.031,.021*s],[.023,.012,.033*s],
                    [.02,-.013,.032*s],[.003,-.039,.024*s]],.0028,"a96243",FOOD,m=6)
            b.rod([-.069,-.018,.005*s],[-.039,-.023,.023*s],.0023,"ac7753",FOOD,m=6)
        for i in range(5):
            b.rod([-.011+.006*i,.042,0],[-.003+.007*i,.059+.005*sin(i),0],
                  .003,"c38b69",FOOD,s=.001,m=6)
    with b.at([.246,.178,-.047],rz(-.392)@rot(.317)):
        t=np.linspace(-1,1,19)
        lower=np.stack([.021*t,t*0,t*0],1)
        upper=np.stack([.079*t,.092+.048*np.abs(t)**1.53,.012*np.cos(4*t)],1)
        b.grid([upper,lower],"bb7952",FOOD,shade=np.repeat([1.114,.744],len(t)))
        for i in range(0,len(t),2):
            b.rod(lower[i],upper[i],.003,"84533d",FOOD,s=.0011,m=5)


def _shellfan(b,p):
    with b.at(p,rx(.311)@rz(-.263)):
        u,t=np.meshgrid(np.linspace(-1,1,25),np.linspace(0,1,6))
        a=u*1.126
        x=.056*np.sin(a)*(.18+.82*t)
        z=.087*np.cos(a)*t-.037
        y=.016*t*t+.006*t*np.cos(u*31)
        b.grid(np.stack([x,y,z],axis=2),"b98276",FOOD)
        for i in range(0,25,3):
            b.tube(np.stack([x[:,i],y[:,i],z[:,i]],axis=1),
                   .0017,"efd6a6",FOOD,m=5)
        b.ellipsoid([0,.018,.001],[.027,.019,.031],"ead2a6",FOOD,18,7)


def _sasa(b,p,width,length,yaw,c):
    """Serrated shiso leaf with a folded midrib."""
    with b.at(p,yaw):
        v,u=np.meshgrid(np.linspace(0,1,19),np.linspace(-1,1,5),indexing="ij")
        w=width*np.sin((v*.982+.009)*pi)**.693
        x=w*u*(.935+.065*np.cos(18*pi*v))
        y=.014*u*u+.047*v**2+.006*np.cos(5*u+3*v)
        z=length*v
        b.grid(np.stack([x,y,z],axis=2),c,FOOD,shade=.922+.063*u+.077*v)
        b.tube(np.stack([0*x[:,2],y[:,2]+.001,z[:,2]],1),.0013,"a1b765",FOOD,m=5)


def _sashimi_cut(b,p,w,d,c,yaw,variant):
    """Silky tapered, folded fish slices with curved fat ribbons and a skin edge."""
    with b.at(p,rot(yaw)@rz(-.49)):
        u,v=np.meshgrid(np.linspace(-1,1,8),np.linspace(-1,1,9))
        def surface(t,q):
            x=.5*w*t*(1-.123*q*q)
            y=.004*np.cos(3.51*t+q+variant)+.008*(1-q*q)
            z=.5*d*q+.0048*np.sin(2*t+.43*variant)
            return np.stack([x,y,z],axis=2)
        pts=surface(u,v)
        underside=pts-Y*.011
        b.grid(pts,c,FOOD,shade=1.044-.077*u-.071*v*v)
        b.grid(underside[::-1],C(c)*.797,FOOD)
        for t in [0,-1]:
            b.grid([pts[t],underside[t]] if t else [underside[t],pts[t]],C(c)*.946,FOOD)
            ends=[pts[:,t],underside[:,t]]
            b.grid(ends[::-1] if t else ends,"f1d5b5" if not t else C(c)*.833,FOOD)
        for i in range(4):
            x=np.broadcast_to(np.linspace(-.938,.951,9),(2,9))
            z=(i-1.5)*.417+.153*x-.079*np.cos(3*x+variant)+np.array([[0],[.048]])
            b.grid(surface(x,z)+Y*.0009,col(c,"fff1d8",.69),FOOD)
        if variant%3==1:
            b.grid([pts[0]+Y*.0008,pts[0]-Y*.004],"826778",FOOD)


def _amaebi(b,p,variant):
    """Sweet shrimp, separate translucent tail fans, rostrum and antennae."""
    with b.at(p,rot(.116*variant)@rz(.183)):
        spine=[]
        for i in range(8):
            t=i/7
            spine.append([.076-.106*t,.014*sin(pi*t),.009*t*t])
        b.tube(spine,[.006,.011,.014,.016,.019,.02,.021,.019],
               "e9906e" if variant else "f6ab82",FOOD,m=12,cap=True)
        for i in range(1,7):
            a=A(spine[i])
            r=.008+i*.0023
            b.rod(a,a-X*.003,r,"ffceae",FOOD,s=r*1.068,m=10)
        b.ellipsoid([-.047,.002,.009],[.029,.021,.021],"d45836",FOOD,16,8)
        b.rod([-.049,.012,.009],[-.112,.027,.011],.009,"e8793c",FOOD,s=.001,m=8)
        for t in TWO:
            b.ellipsoid([-.063,.012,.01+.012*t],[.004]*3,"513731",GLAZE,9,5)
            b.tube([[-.064,.009,.012*t],[-.092,.02,.019*t],
                    [-.122,.016,.031*t],[-.137,-.002,.044*t]],.0013,"d9623a",FOOD,m=5)
            fine_petal(b,[.067,0,0],.011,.032,.017,pi*.5+t*.591,"e66238",FOOD)


def _crushed_ice(b,rng):
    # A low, cool bed and individual chipped clear facets, visible between servings.
    x,z=np.meshgrid(np.linspace(-.278,.278,14),np.linspace(-.109,.109,7))
    y=.139+.023*(1-(x/.29)**2)*(1-(z/.119)**2)+.003*np.cos(59*x+43*z)
    b.grid(np.stack([x,y,z],axis=2),"bbd1cc",GLAZE)
    for i in range(57):
        x=rng.uniform(-.277,.276)
        z=rng.uniform(-.108,.108) if i%2 else (.094 if i%4 else -.094)
        cy=.139+.021*(1-(x/.29)**2)*(1-(z/.119)**2)
        rad=rng.uniform(.009,.024)
        a=(np.arange(6)+rng.random())*tau/6
        pts=np.stack([x+rad*np.cos(a),cy+.004*np.cos(4*a),z+.771*rad*np.sin(a)],axis=1)
        top=pts*.593+[x*.407,cy*.407+.012,z*.407]
        for j in range(6):
            k=(j+1)%6
            b.add([pts[j],top[j],top[k],pts[k]],[[0,1,2],[0,2,3]],
                  "d0e8ee",GLASS)
        b.add(top,[[0,j+1,j] for j in range(1,5)],"e5f3f2",GLASS)
        if i%3==0:
            b.rod(top[1],top[2],.0015,"f4f6e7",GLAZE,m=5)


def shellboat(b,p):
    """Noto seafood platter. Red cross battens and vented cedar sides follow
    the inn's dishes photographed at https://www.hamaduru.jp/dish.html .
    """
    with b.at(p):
        rng=detail_rng(b,"noto-boat")
        ts=np.linspace(-1,1,37)
        def profile(t,h,side):
            x=(.348+.079*h)*t
            y=.035+.117*h+(.062*h+.014)*abs(t)**5
            z=side*(.107+.047*h)*(.996-.86*abs(t)**5.2)
            return V(x,y,z)
        for side in TWO:
            def rail(h):return A([profile(t,h,side) for t in ts])
            for j in range(3):
                rows=[rail(j/3),rail((j+1)/3)]
                b.grid(rows[::-1] if side>0 else rows,["956239","b57846","d49a61"][j],WOOD)
            b.grid([rail(1),rail(1)-Z*side*.011],PINE,WOOD)
            b.grid([rail(1)-Z*side*.011,rail(.535)-Z*side*.011],"bd8049",WOOD)
            b.tube(rail(1),.006,"703822",URUSHI,m=6)
            b.tube(rail(.31),.004,"a8693e",WOOD,m=5)
            for t in np.linspace(-.806,.806,12):
                a0=profile(t,.071,side)
                a1=profile(t,.917,side)
                b.beam(a0,a1,.009,.008,"d59c5f",WOOD)
            for t in np.linspace(-.738,.738,11):
                pts=[[profile(t+u,v,side)+Z*.002*side for u in (-.041,.041)] for v in [.603,.677]]
                b.grid(pts,"50342a",WOOD)
        b.grid([[profile(t,0,side)for t in ts]for side in (1,-1)],"865831",WOOD)
        for side in TWO:
            b.box([side*.19,.024,0],[.059,.048,.236],"84522e",WOOD,bevel=.006)
            b.box([side*.19,.007,0],[.083,.014,.244],"633b2c",WOOD)
            b.grid([[profile(side,h,t)for t in TWO]for h in [0,.5,1]],"c4834b",WOOD)
            for i in range(5):
                t=.694+.061*i
                span=abs(profile(t,1,1)[2])*1.876
                b.box([side*t*.423,.151+.071*t**5,0],[.028,.012,span],
                      "ebb983",WOOD,a=rz(side*(.064+.103*i)))
            b.box([side*.295,.179,0],[.027,.032,.284],PINE,WOOD,bevel=.006)
            b.box([side*.295,.197,0],[.022,.011,.285],URUSHI_RED,URUSHI,bevel=.003)
            for t in TWO:
                b.rod([side*.295,.197,.112*t],[side*.295,.205,.112*t],.006,GILT,BRASS,m=8,cap=True)
        for i in range(-6,7):
            x=i*.0447
            b.box([x,.132,0],[.044,.014,.274-.047*abs(x/.284)**5],PINE,WOOD)
        _crushed_ice(b,rng)
        for i in range(6):
            _sasa(b,[-.219+.089*i,.145,-.008],.057,.126,pi+.261*sin(4*i),
                  "457331" if i%2 else "628d44")
        for j in range(3):
            for t in TWO:
                b.ellipsoid([-.181+.181*j,.168,t*.034],[.078,.026,.046],
                            "e8ebcc" if t==-1 else "9fad6e",FOOD,12,5)
        # Preserve fifteen original colour draws, shifting them toward a local catch.
        colours=[choose(["f3d2bd","e28b73","cb5853","ce7162"]) for _ in range(15)]
        for i,c in enumerate(["dd6d46","f0d5bf","bb4f50"]):
            x=-.228+i*.152
            for j in range(4):
                pigment=col(c,colours[i*4+j],.185)
                _sashimi_cut(b,[x+.031*j,.197+.007*sin(i+j),-.041+.002*j],
                             .048,.098,pigment,.216-.071*j,i)
        for i in range(3):
            _sashimi_cut(b,[.162+i*.036,.194,-.029],.053,.077,
                         col("ead8bc",colours[12+i],.207),.257,i)
        for i in range(2):
            _amaebi(b,[-.083+.013*i,.192+.006*i,.041+.049*i],i)
        _fish_garnish(b)
        for x in [-.168,.017,.171]:
            _daikon(b,[x,.158,.091],.049,8)
        _shellfan(b,[.151,.169,.064])
        for s in TWO:
            _sasa(b,[.061*s,.148,.014],.052,.112,.647*s,"629346")
        # Fan of lemon wedges and tucked scallops.
        for i in range(2):
            b.ellipsoid([.054+.044*i,.185,.067],[.031,.025,.039],"f5d7b7",FOOD,14,6,rz(-.372))
        with b.at([.205,.206,.063],rx(1.107)@rz(.461)):
            b.rod(-Y*.006,Y*.005,.042,"edb737",FOOD,m=28,cap=True)
            b.rod(Y*.005,Y*.006,.037,"fff09e",FOOD,m=28,cap=True)
            for a in np.linspace(0,tau,9)[:-1]:
                b.rod(Y*.007,[.035*cos(a),.007,.035*sin(a)],.001,"fff7da",FOOD,m=5)
        for i in range(3):
            floret(b,[(-.183,.012,.192)[i],.208,(-.081,-.088,-.062)[i]],
                   .031,choose(["f6de58","fbccad"]),9,.496,FOOD)


def crab(b,p,r=.072):
    """Steamed snow crab, separate shell plates, paired legs and articulated claws."""
    with b.at(p):
        b.ellipsoid([0,.025,0],[r*.94,.023,r*.824],"eea57b",FOOD,28,10)
        b.ellipsoid([0,.036,.002],[r,.033,r*.792],"c9532c",FOOD,32,13,irreg=.046)
        for j in range(37):
            t=U(0,tau);d=U(0,.899)
            b.ellipsoid([r*d*cos(t),.034+.034*sqrt(1-d*d),r*.789*d*sin(t)],
                        [.004,.0028,.004],choose(["eb7a41","a83823","e48d45"]),FOOD,7,4)
        for s in TWO:
            b.tube([[s*.011,.062,-.019],[s*.024,.064,-.006],[s*.018,.064,.019]],
                   .0022,"e2783b",FOOD,m=6,fac=3)
            for j in range(4):
                z=(j-2)*.017
                span=(.086,.115,.128,.124)[j]
                u=(j-1.84)*.033
                joints=[V(s*.041,.028,z),V(s*(span-.019),.047,u),
                        V(s*span,.032,u-.034),V(s*(span-.012),.014,u-.068)]
                for i in range(3):
                    p0,p1=joints[i:i+2]
                    rr=.0118-i*.0021
                    b.rod(p0,p1,rr,"d55832",FOOD,s=rr*.891 if i<2 else .002,m=10)
                    b.rod(p0-Y*.004,p1-Y*.004,rr*.775,"ffc090",FOOD,s=rr*.71 if i<2 else .001,m=8)
                    b.ellipsoid(p0,[rr*1.13,rr,rr],"f7a172",FOOD,10,5)
            b.rod([s*.037,.031,.023],[s*.085,.048,.043],.018,"ce502c",FOOD,m=12)
            b.ellipsoid([s*.083,.044,.067],[.024,.02,.036],"e67041",FOOD,18,8,rz(.329*s))
            for j in TWO:
                b.tube([[s*.083+.014*j,.042,.089],[s*.078+.015*j,.039,.107],
                        [s*.065+.006*j,.027,.128]],[.012,.009,.003],
                       "ffe1b4" if s==j else "ef8f5e",FOOD,m=9,fac=3,cap=True)
            b.rod([s*.021,.04,.039],[s*.023,.046,.056],.006,"d08960",FOOD,m=8)
            b.ellipsoid([s*.023,.046,.056],[.0055,.006,.006],SUMI,URUSHI,10,5)


def _rice_and_lacquer(b,p):
    """Small individual rice bowls. Grain outlines share a single indexed mesh."""
    r,h=.081,.063
    don(b,p,r,h,"4d2127",rice=False)
    with b.at(p):
        b.ellipsoid([0,h*.793,0],[r*.923,h*.306,r*.921],"e6ddc8",PASTE,32,14,irreg=.023)
        # Match the shared don() outer-grain draws, with a second local stream
        # for the centre. Set each grain tangent to the bowl's small rice mound.
        samples=[(U(0,tau),U(.61,.877),U(0,tau)) for _ in range(132)]
        rng=detail_rng(b,"steamed")
        samples.extend((rng.random()*tau,.642*sqrt(rng.random()),rng.random()*tau) for _ in range(43))
        a,l,t=A(samples).T
        up=np.sqrt(1-(l/.928)**2)
        p0=np.stack([r*l*np.cos(a),h*(.799+.303*up),r*l*np.sin(a)],axis=1)
        v=np.arange(5)*tau/5
        x=np.array([-1]+[-.437]*5+[.437]*5+[1])*.0042
        y=np.r_[0,np.cos(v),np.cos(v),0]*.00224
        z=np.r_[0,np.sin(v),np.sin(v),0]*.00209
        sn,cs=np.sin(t)[:,None],np.cos(t)[:,None]
        dr=np.stack([cs*x+sn*z,np.broadcast_to(y,(len(a),len(x))),cs*z-sn*x],axis=-1)
        f=[]
        for i in range(5):
            j=i+1
            k=(i+1)%5+1
            f.extend([[0,k,j],[j,k,j+5],[k,k+5,j+5],[11,j+5,k+5]])
        indices=A(f,dtype=np.int32)[None]+12*np.arange(len(a))[:,None,None]
        colour=col("f5eedc","d8c18b",(.081+.077*np.cos(8*a+7*l))[:,None])
        b.add(p0[:,None,:]+dr,indices,np.repeat(colour,12,axis=0),PASTE,normals=norm(dr))


def _plum_slice(b,p,r,c,turn):
    """Five-petalled carrot cut, lit from a domed centre."""
    with b.at(p,turn):
        a=np.linspace(0,tau,36)
        rad=r*(.823+.171*np.cos(a*5))
        ring=np.stack([rad*np.cos(a),np.zeros_like(a),rad*np.sin(a)],axis=1)
        b.grid([ring-Y*.005,ring,ring*.912+Y*.002,ring*.227+Y*.004],c,FOOD,
               shade=np.repeat([.778,.933,1.06,1.11],len(a)),smoothx=True)
        b.rod(Y*.002,Y*.005,r*.223,"fac56b",FOOD,m=14,cap=True)


def _shiitake(b,p,r,turn):
    with b.at(p,turn):
        a,t=np.meshgrid(np.linspace(0,tau,33),np.linspace(0,1,8))
        x=r*np.cos(a)*(1-.959*t)
        z=r*.852*np.sin(a)*(1-.959*t)
        y=r*(.454*np.sin(1.947*t)+.019*np.cos(7*a)*(1-t))
        streak=(np.minimum(abs(x*.77-z),abs(x*.77+z))<r*.081)&(t>.313)
        tint=col("6e3b25","f7c88b",streak[...,None]*.933)
        b.grid(np.stack([x,y,z],axis=2),tint,FOOD,shade=.826+.188*t,smoothx=True)
        b.rod(Y*.383*r,Y*.443*r,r*.071,"ebbf8d",FOOD,m=10,cap=True)


def _scallion(b,p,n,rng):
    for i in range(n):
        a=i*2.387
        r=.0045+sqrt(i)*.005
        with b.at(A(p)+[r*cos(a),.00083*i,r*sin(a)],rx(.274*sin(a))@rz(.209*i-.41)):
            b.lathe(O,[(-.002,.0053),(.001,.0056),(.002,.0047),(.001,.0032),(-.002,.0032)],
                    "6a9b42" if i%3 else "acd266",FOOD,m=10,a=rng.random(),scale=(1,.811))


def _jibuni(b,p,batch):
    """Kaga-style duck, shiitake, wheat gluten and a plum-cut carrot in a thick stock."""
    with b.at(p):
        # Folded duck slices with a fine skin edge, curved with the surface of the broth.
        for j in range(3):
            with b.at([-.018+j*.012,.0005+.002*j,.016],-.53+j*.103):
                u,v=np.meshgrid(np.linspace(-1,1,7),np.linspace(-1,1,7))
                x=u*.0137*(1-.228*v*v)
                z=.022*v+.0032*np.sin(u*1.961)
                y=.0041*(1-v*v)-.0048*u+.0019*np.cos(u*4+j)
                pts=np.stack([x,y,z],axis=2)
                b.grid(pts,col("a34d39","dd936e",(u*.179+.407)[...,None]),FOOD)
                b.grid([pts[:,0],pts[:,0]-Y*.0054],"f3c794",FOOD)
                b.grid([pts[0],pts[0]-Y*.005],"a95936",FOOD)
        _shiitake(b,[.022,.002,-.014],.0225,.473+batch[0][0])
        _plum_slice(b,[-.019,.006,-.019],.016,"e7722c",batch[1][0]*27)
        for i in range(2):
            with b.at([.032,.002+.001*i,.013+.012*i],-.503):
                b.lathe(O,[(-.006,.009),(.001,.011),(.006,.009),(.006,.004),(.003,.003),
                           (-.005,.003)],"eecd93",FOOD,m=14,scale=(1,.622))
        for i in range(4):
            x0=-.041+.0041*i
            b.tube([[x0,.001,.012],[x0+.011,.008,.023],[x0+.019,.007,.034]],
                   .0027,"65953c" if i%2 else "89ad45",FOOD,m=6)
        b.ellipsoid([-.006,.009,-.009],[.009,.006,.007],"a0aa42",PASTE,12,6)


def _miso(b,p,rng):
    with b.at(p):
        for i in range(3):
            a=.497+i*1.969
            with b.at([(.041+.006*i)*cos(a),.001+.001*(i%2),.042*sin(a)],a):
                # Thick-cut fu with a browned edge and an open hole.
                b.lathe(O,[(-.006,.014),(.001,.015),(.004,.013),(.005,.007),
                           (.003,.005),(-.006,.005)],
                        np.repeat([C(k) for k in ["ac7643","ddab68","f3d69e","f2d9ab","e1b66b","9b643e"]],17,axis=0),
                        FOOD,m=16,scale=(.872,1.103))
        for i in range(6):
            a=i*2.371
            with b.at([.023*sin(a),.0012,.027*cos(a)],a):
                u,v=np.meshgrid(np.linspace(-1,1,4),np.linspace(-1,1,6))
                b.grid(np.stack([u*.011+.003*np.cos(6*v),
                                 .0022*np.sin(4*u+5*v)+.003*np.sin(v*3+i),
                                 v*.019+.004*np.cos(3*u)],axis=2),"405631" if i%2 else "526035",FOOD)
        _scallion(b,O+Y*.002,7,rng)


def _kutani_lid(b,p,variant):
    """Footed, lidded chawan. Cobalt and overglaze enamels follow the porcelain."""
    with b.at(p):
        r=.065
        blue="315777" if variant else "265f65"
        b.lathe(O,[(0,.032),(.006,.036),(.011,.035),(.015,.043),(.024,.053),
                   (.045,.062),(.079,.065),(.098,.066),(.104,.069),(.108,.067),
                   (.106,.058)],"efe9d8",PORCELAIN,m=32)
        b.lathe(O,[(.103,.057),(.108,.066),(.109,.071),(.114,.07),(.121,.062),
                   (.13,.039),(.132,.016)],"f4eeda",PORCELAIN,m=32)
        b.lathe(O,[(.128,.016),(.132,.014),(.14,.012),(.144,.02),(.151,.021),
                   (.154,.018),(.154,.012),(.147,.01),(.142,.004)],
                blue,GLAZE,m=28)
        for y,r0,col0 in [(.027,.055,blue),(.101,.069,blue),(.143,.019,"c69a43")]:
            b.rod(Y*y,Y*(y+.003),r0+.0014,col0,GLAZE,m=32)
        # A continuous hand-drawn floral band, kept clear of the porcelain underneath.
        for i in range(6):
            a=tau*i/6
            phi=np.linspace(0,tau,26)
            flower=.014*(.783+.183*np.cos(5*phi))
            t=a+flower*np.cos(phi)/r
            y=.069+flower*np.sin(phi)
            rho=.0669+.045*(y-.069)
            edge=np.stack([rho*np.cos(t),y,rho*np.sin(t)],axis=1)[:-1]
            centre=V(.0669*cos(a),.069,.0669*sin(a))
            points=np.vstack([centre,edge])
            b.add(points,[[0,1+(k+1)%25,1+k]for k in range(25)],
                  "b84932" if i%2 else blue,GLAZE,normals=V(cos(a),0,sin(a)))
            b.rod(centre,centre*V(1.046,1,1.046),.0034,GILT,BRASS,m=9,cap=True)
            b.rod([.021*cos(a),.132,.021*sin(a)],[.058*cos(a+.061),.123,.058*sin(a+.061)],
                  .0018,blue,GLAZE,m=6)


def _pickles(b,p):
    with b.at(p):
        for i in range(6):
            a=i*tau/6
            colour=choose(["af6446","b38a5b","e0b853","7c9749"])
            with b.at([.045*cos(a),.008+.002*(i%2),.045*sin(a)],a+.45):
                b.ellipsoid([0,0,0],[.025,.006,.018],colour,FOOD,14,5,irreg=.129)
                for j in range(2):
                    b.ellipsoid([-.004*j,.005+j*.005,.004*j],[.023,.004,.016],
                                ("f7c45d" if i%3==1 else "93ad49" if i%3 else "e7a495"),FOOD,10,4,rz(.187))
        b.ellipsoid([0,.007,0],[.018,.007,.017],"814337",FOOD,14,7)


def feast(b,p,mode=0):
    # https://www.chayaryokan.co.jp/cuisine/course.php and Hamaduru's seasonal menu.
    # The service rests on the tray's 14 mm deck, below its raised lacquer rim.
    with b.at(p):
        rng=detail_rng(b,"kaiseki")
        tray(b,O,.941,.672,"49232a")
        with b.at([-.215,.014,-.121]):
            plate(b,O,.15 if mode==1 else .142,.026,"e9e1c7")
            if mode==1:crab(b,[0,.013,0],.068)
            else:
                for j in range(6):
                    ribbon(b,[(j-2.5)*.031,.028+.0016*j,0],.046,.111,
                           choose(["f3e1c5","d55751","efa890"]),rx(-.096)@rz(-.34))
                _daikon(b,[-.041,.011,.019],.063,9)
                _daikon(b,[.049,.011,-.02],.059,8)
                for s in TWO:
                    _sasa(b,[.033*s,.012,-.012],.043,.086,pi+.381*s,"507f39")
                b.ellipsoid([.092,.024,.046],[.019,.014,.014],"a5ad42",PASTE,16,7)
                floret(b,[-.089,.036,-.031],.029,"e5bd53",7,.338,FOOD)
                for i in range(3):
                    fine_petal(b,[-.036,.014,.016],.028,.083,.013,2.44+i*.637,"4b7432",FOOD)
        matcha(b,[.116,.014,.149],"522727",.081,"ab8051")
        _miso(b,[.116,.068,.149],rng)
        table_vapour(b,[.116,.071,.149],.059,.184)
        cup(b,[-.371,.014,.173],"af9297","927e52",.041,.083,False)
        chop(b,[-.031,.014,.278],PINE)
        plate(b,[-.139,.014,.139],.092,.024,"597178")
        _pickles(b,[-.139,.022,.139])
        for j in [0,1]:
            x=.029+.161*j
            matcha(b,[x,.014,-.145],"7f8861" if j==0 else "2d4b5a",.071,"94512f" if j==0 else "ce9656")
            # Keep the eight ingredient placements in the same global stream.
            batch=[(U(-.024,.024),U(-.183,-.113),choose(["b5653c","b8c672","f5d2a3"]))for i in range(8)]
            if j==0:
                _jibuni(b,[x,.069,-.145],batch)
            else:
                with b.at([x,.069,-.145]):
                    for i,(dx,z,c) in enumerate(batch):
                        with b.at([dx,.003+.0013*i,(z+.145)*.782],.613*i):
                            b.ellipsoid(O,[.017,.006,.012],c,FOOD,12,5,rx(.131))
                    _plum_slice(b,[.021,.013,-.016],.019,"f2b03f",rng.random())
                    _scallion(b,[-.017,.006,.022],4,rng)
        _rice_and_lacquer(b,[.356,.014,-.112])
        _kutani_lid(b,[.318,.014,.139],mode)


def _castle_screen(b):
    """Gilded clouds, white plaster turret and the two-legged garden lantern.
    Original landscape in low relief. The hall palette follows the inn's
    https://www.chayaryokan.co.jp/banquet/meetingplace.php photographs.
    """
    def patch(x,y,z,w,h,c):
        b.grid([[[x-w/2,y+h/2,z],[x+w/2,y+h/2,z]],
                [[x-w/2,y-h/2,z],[x+w/2,y-h/2,z]]],c,WASHI)
    def bank(x,y,z,w,h,c,phase):
        t=np.linspace(-1,1,39)
        amp=np.maximum(.003,np.sqrt(1.007-t*t))
        cap=y+h*amp*(.869+.113*np.sin(16*t+phase)+.146*np.cos(11*t-phase))
        b.grid([np.stack([x+t*w,cap,0*t+z],1),
                np.stack([x+t*w,y-.063*amp,0*t+z],1)],c,WASHI,
               shade=np.repeat([1.068,.863],len(t)))
    def roof(x,y,z,w,h,c):
        t=np.linspace(-1,1,19)
        e=h*(.076+.163*t**4)+y
        b.grid([np.stack([x+.447*w*t,0*t+y+h,0*t+z],1),
                np.stack([x+w*t,e,0*t+z],1)],c,WASHI)
        b.tube(np.stack([x+w*t,e-.005,0*t+z+.002],1),.008,"473f39",WASHI,m=5)
    for j in range(4):
        bank(-.467+j*.521,.511-.079*j,.107+j*.0015,1.29-.153*j,.184,
             ("939980","8e8b71","748355","c6a847")[j],j)
    for x,y,w,n in [(-.963,.353,.169,1),(-.474,.386,.242,2),(.061,.417,.267,2)]:
        base=.117
        patch(x,y+.038,base,w*1.623,.14,"eaddb8")
        for j in range(n):
            xx=w*(1-.287*j)
            yy=y+.179*j
            patch(x,yy+.056,base+.003*j,xx*1.604,.142,"f2e4c3")
            for t in [-.44,0,.44]:
                patch(x+xx*t,yy+.033,base+.002+.003*j,.023,.056,"655748")
            roof(x,yy+.107,base+.004+.003*j,xx,.097,"576273")
    for i in range(8):
        bank(-1.782+i*.483,.201-.034*i,.125+.001*i,.495,.142,
             ("809143","c2ab47","b97f35","7a8944")[i%4],.7*i)
    for s in TWO:
        for j in range(4):
            x=s*(1.161+.293*j)
            y=-.174+.082*j
            bank(x,y,.134,.301,.067,'76834a',.912*j)
            b.tube([[x,y,.135],[x+.011*s,y+.185,.135],
                    [x+.079*s,y+.274,.135],[x+.048*s,y+.434,.135]],
                   [.019,.015,.011,.008],"725637",WASHI,m=6)
            for i in range(4):
                bank(x+.062*(-1)**i+.026*s,y+.196+.075*i,.137+i*.001,
                     .198-i*.016,.062,"566837" if (i+j)%2 else "617232",i*.7)
    for j in range(3):
        bank(.418+j*.24,-.514+.028*j,.133+.002*j,.57-j*.064,.115,
             ["96974e","917342","c4ac70"][j],j)
    for s in TWO:
        b.tube([[.783+s*.154,-.613,.139],[.791+s*.104,-.458,.139],
                [.806+s*.068,-.282,.139]],.021,"817259",WASHI,6)
    bank(.83,-.618,.138,.347,.053,'857153',.815)
    patch(.804,-.269,.143,.355,.06,"9a845a")
    patch(.804,-.169,.142,.137,.154,"e4c891")
    for s in TWO:patch(.804+.066*s,-.166,.144,.023,.161,"6c5e48")
    roof(.804,-.106,.145,.221,.113,"897852")
    patch(.804,.035,.143,.051,.062,"796340")
    for t in TWO:
        b.box([0,t*1.153,.087],[5.038,.032,.019],"b79758",BRASS)
        b.box([t*2.493,0,.087],[.034,2.331,.021],"b79758",BRASS)
        for u in TWO:
            b.box([t*2.447,u*1.103,.095],[.088,.089,.016],"68422d",METAL,bevel=.006)
            b.rod([t*2.447,u*1.103,.102],[t*2.447,u*1.103,.115],.021,GILT,BRASS,m=14,cap=True)


def _tokonoma(b):
    """A seasonal plum hanging scroll in a shallow recess, clear of the aisle."""
    b.box([0,1.314,0],[1.948,2.617,.052],"783e32",WOOD,bevel=.009)
    b.box([0,1.323,.024],[1.824,2.455,.031],"b68957",WASHI)
    for s in TWO:
        b.box([s*.935,1.339,.042],[.078,2.641,.058],"523325",WOOD,bevel=.006)
        b.box([0,1.314+s*1.222,.047],[1.865,.106,.067],"5a3726",WOOD,bevel=.006)
    b.box([0,1.419,.047],[.872,1.907,.019],"647455",SILK)
    b.box([0,1.456,.061],[.747,1.529,.016],"e9d6af",WASHI)
    for s in TWO:
        y=1.424+s*.95
        b.rod([-.536,y,.062],[.536,y,.062],.025,DARK,WOOD,m=24,cap=True)
        for t in TWO:b.rod([t*.476,y,.062],[t*.536,y,.062],.027,GILT,BRASS,m=18,cap=True)
    b.rod([.135,1.946,.07],[.135,1.946,.076],.106,"bb573a",WASHI,m=36,cap=True)
    b.tube([[-.327,.732,.079],[-.142,1.061,.079],[-.069,1.362,.079],
            [.165,1.551,.079],[.339,1.828,.079]],[.033,.026,.018,.009,.004],"563829",WOOD,m=7,fac=3)
    with detail_scope(b,"plum"):
        for x,y,dx,dy in [(-.156,1.083,.398,.092),(-.087,1.318,-.21,.363),
                          (.144,1.552,-.137,.233),(.222,1.642,.102,.058)]:
            b.rod([x,y,.079],[x+dx,y+dy,.079],.009,"533728",WOOD,m=7,s=.003)
            for j in range(4):
                u=.234+j*.241
                with b.at([x+dx*u,y+dy*u,.085],rx(pi/2)):
                    floret(b,O,.036+j*.002,"b84934" if j%2 else "f7e8c5",5,.146,WASHI)
    b.box([.232,.824,.078],[.073,.096,.005],"a5402d",WASHI)


def _flower_stand(b,x,z):
    """Corner pedestal, glazed vase and an asymmetrical arrangement."""
    with b.at([x,0,z]):
        b.barrier(math.copysign(.083,x),0,.851,.688)
        b.box([0,.507,0],[.457,.974,.452],"75503a",WOOD,bevel=.017)
        b.box([0,.066,0],[.541,.113,.531],"563322",WOOD,bevel=.014)
        b.box([0,1.029,0],[.587,.082,.576],"733d2d",WOOD,bevel=.012)
        piping(b,.561,.565,1.067,.027,.004,"ac823c",BRASS)
        for j in range(4):
            with b.at(O,j*pi/2):
                b.box([0,.56,.226],[.346,.719,.016],"563429",WOOD)
                for t in TWO:b.box([.159*t,.56,.236],[.009,.691,.006],"b38644",BRASS)
                for dx in np.linspace(-.117,.117,5):
                    b.box([dx,.557,.238],[.018,.702,.019],"996542",WOOD)
        small_vase(b,[0,1.071,0],.164,"4f5647",.781)
        with detail_scope(b,"ikebana"):
            for i in range(5):
                a=tau*i/5
                head=V(.171*cos(a),1.831+.068*i,.146*sin(a))
                b.tube([[0,1.663,0],head*.54+Y*.734,head],.004,"638447",WOOD,m=6,fac=2)
                with b.at(head,rx(.821)@rot(a)):
                    floret(b,O,.058,"bf573e" if i%2 else "ead8b7",6,.59,SILK)


def chaya():
    b=location("chaya","料理旅館　金沢茶屋",[.864,2.738,.225,-.121,0],fov=54)
    w,d,h=12.061,11.927,3.186
    interior(b,w,d,h,wall="ac5140",wood="633d2b",floor="mat",lights="warm",ceiling="ba8961")
    gold_screen(b,[0,1.531,-5.954],5.086,2.389)
    b.barrier(0,-5.894,5.323,.429)  # Embossed petals project beyond the folding screen.
    b.barrier(0,5.893,2.132,.421)
    for x in [-3.92,0,3.92]:
        for z in [-4.444,-2.223,0,2.223,4.444]:litbar(b,x,2.994,z,.526,2.191,h=.066)
    for s in TWO:
        with b.at([s*5.906,0,0],-s*pi/2):
            for i in range(9):
                screen(b,[(i-4)*1.233,1.249,0],1.239,2.473,"6d4335","ebdfcb",.291,.283)
        for i in range(3):
            x=s*(3.147+i*1.102)
            b.box([x,1.358,-5.922],[1.113,2.671,.116],DARK,WOOD)
            b.box([x,1.361,-5.857],[1.064,2.597,.051],"eddfc5",WASHI)
            b.rod([x+s*.398,1.077,-5.841],[x+s*.398,1.077,-5.806],.041,"3f2925",METAL,m=14,cap=True)
        for z in [-4.861,4.843]:
            _flower_stand(b,s*5.309,z)
    table(b,[0,0,-2.614],8.253,1.279,.626,"a33e2a",URUSHI)
    for j in range(6):
        x=(j-2.5)*1.326
        with b.at([x,0,-3.631],pi):
            stool(b,O,.507,.469,.344,"423430","44333a",hit=False)
            b.barrier(0,.038,.641,.659)
            b.box([0,.575,.218],[.482,.439,.098],"3f3037",SILK,a=rx(.113),bevel=.041)
        feast(b,[x,.626,-2.589],j%2)
    for s in TWO:
        table(b,[s*3.762,0,2.733],1.826,2.183,.637,"92352e",URUSHI)
        for j in TWO:
            feast(b,[s*3.751,.637,2.747+j*.528])
            for i in TWO:stool(b,[s*3.762+1.211*i,0,2.722+j*.487],.486,.434,.344,DARK,WINE,False)
    with b.at([0,0,5.905],pi):
        for j in range(5):
            x=(j-2)*1.972
            if j==2:_tokonoma(b)
            else:screen(b,[x,1.285,0],1.97,2.475,DARK,"dfcdb0",.342,.221)
    points(b,table=[-.434,-1.461,.196,-.624,0],iris=[-.667,-4.531,.752,-.163,0],
           banquet=[-4.618,-.894,-1.187,-.272,0])
    return b


def _noto_speaker(b,x):
    with b.at([x,0,0]):
        rectall(b,0,0,.581,.581,0,1.196,"2e2727",METAL,.026)
        for y in [.316,.878]:
            with b.at([0,y,.297],rx(pi/2)):
                b.rod(-Y*.012,Y*.018,.228,"171c24",METAL,m=40,cap=True)
                b.ring(Y*.026,.197,.017,"72605b",GLAZE,36,7)
                b.lathe(O,[(.026,.198),(.036,.183),(.041,.167),(.021,.116),
                           (.017,.084),(.042,.059),(.053,.022),(.054,.003)],
                        "373035",GLAZE,m=36)
                b.ring(Y*.035,.166,.006,"5a5151",PLAIN,36,6)
                for i in range(8):
                    a=i*pi/4
                    p=V(.218*cos(a),.019,.218*sin(a))
                    b.rod(p,p+Y*.006,.007,"999086",METAL,m=10,cap=True)
        b.box([0,.598,.295],[.115,.041,.009],"9a7955",BRASS,bevel=.003)


def _karaoke_desk(b):
    """Two charging cradles, receiver with twin controls and an angled remote."""
    b.box([0,.391,.329],[1.594,.181,.048],"2f3438",METAL,bevel=.014)
    b.box([0,.391,.352],[1.04,.104,.016],"1c2c38",GLAZE)
    for j in range(25):
        h=.027+.045*(.5+.5*sin(.724*j))
        b.box([.033*(j-12),.352+h*.5,.364],[.016,h,.008],"7daca1" if j<18 else "cda469",GLAZE)
    for s in TWO:
        b.rod([s*.65,.386,.345],[s*.65,.386,.39],.064,"987e69",METAL,m=32,cap=True)
        b.rod([s*.65,.386,.39],[s*.65,.386,.401],.048,"514b49",GLAZE,m=24,cap=True)
        b.box([s*.637,.421,.402],[.009,.02,.006],IVORY,PLAIN)
    for i,x in enumerate([-.579,-.317]):
        with b.at([x,.531,.181],.12-i*.218):
            b.box([0,.016,0],[.158,.032,.137],"47413b",METAL,bevel=.012)
            b.lathe(O,[(.023,.053),(.049,.047),(.067,.032),(.069,.026)],"242833",METAL,m=24)
            with b.at([0,.057,0],rx(-.27)):
                b.rod(O,Y*.174,.021,"2b3237",METAL,s=.025,m=24)
                b.rod(Y*.097,Y*.126,.024,"d3a751" if i else "7593a8",METAL,m=24)
                b.rod(Y*.166,Y*.179,.03,"a29884",METAL,m=24)
                b.ellipsoid(Y*.198,[.038,.042,.038],"726d67",METAL,24,12)
                b.ring(Y*.198,.038,.0035,"474646",METAL,24,5)
                for j in range(-2,3):
                    b.ring(Y*(.198+j*.011),.0385*sqrt(1-(j*.011/.042)**2),.0012,
                           "a49986",METAL,24,4)
    with b.at([.167,.585,.166],rx(.349)):
        b.box(O,[.361,.041,.215],"746963",METAL,bevel=.013)
        b.box([-.039,.023,0],[.238,.009,.172],"344856",GLAZE)
        for k in range(5):
            b.box([-.061,.031,.026*(k-2)],[.155+.021*(k%2),.005,.012],"84a09d",GLAZE)
        for i in range(3):
            for j in range(4):
                b.box([.096+.024*i,.029,.028*(j-1.5)],[.017,.011,.017],
                      "cb8551" if i==j else "cac3ac",PLAIN,bevel=.003)


def _noto_display(b):
    """Local ceramics at the head of the tatami hall."""
    for s in TWO:
        with b.at([s*.556,.506,-5.551],-.181*s):
            b.box([0,.026,0],[.447,.052,.348],"5e3526",WOOD,bevel=.009)
            for t in TWO:
                b.beam([.107*t,.039,-.111],[.092*t,.313,-.058],.024,.024,"67402b",WOOD,bevel=.004)
                b.box([t*.119,.087,.056],[.034,.104,.037],"68412c",WOOD,bevel=.005)
            with b.at([0,.264,0],rx(1.376)):
                plate(b,O,.207,.043,"bdd3cc",PORCELAIN,40)
                b.ring([0,.041,0],.197,.0047,"335c71",GLAZE,40,5)
                for i in range(10):
                    with b.at(O,i*tau/10):
                        b.tube([[0,.015,.052],[-.035,.022,.125],[.009,.038,.175]],
                               [.003,.012,.003],"416f77",GLAZE,m=6,fac=3)
                b.rod(Y*.013,Y*.017,.044,"965231",GLAZE,m=32,cap=True)


def hamazuru():
    b=location("hamazuru","和倉温泉　はまづる",[1.576,3.416,.287,-.114,0],fov=55,
               sun="dusk",ambient=(1.054,.981,.898))
    w,d,h=11.047,13.74,3.011
    interior(b,w,d,h,wall="ccae82",wood="73422f",floor="mat",lights="warm",ceiling="c8a176")
    b.barrier(5.396,0,.35,d)  # Inner face and recessed door handles.
    # The tatami hall and gridded gold panels follow https://www.hamaduru.jp/room.html .
    # Ceramics, banquet service and sound equipment are an interpretation for the walk.
    for s in TWO:
        for j in range(5):
            with b.at([s*5.427,0,(j-2)*2.638],-s*pi/2):
                screen(b,[0,1.296,0],2.591,2.497,DARK,"ebe2ca",.476,.296)
                if s==1 or j==0 or j==4:
                    b.box([0,1.29,.028],[2.485,2.382,.094],"ede1c7",WASHI)
                    b.rod([-.981,1.086,.074],[-.981,1.086,.111],.041,"34231e",METAL,m=14)
    b.box([0,1.352,-6.835],[w-.31,2.713,.081],"d7b771",WASHI)
    for x in np.arange(-5.264,5.44,.318):
        b.box([x,1.439,-6.788],[.004,2.645,.006],"c29e62",WOOD)
    for y in np.arange(.031,2.659,.319):
        b.box([0,y,-6.787],[10.864,.004,.009],"c6a163",WOOD)
    with b.at([.137,1.438,-6.789]):
        b.box(O,[1.222,2.243,.021],"bb9a61",WOOD)
        b.box([0,.013,.013],[1.178,2.133,.013],"ebc579",WASHI)
        with b.at([0,0,.024],rx(pi/2)):
            b.rod([0,0,-.514],[0,.008,-.514],.226,"ce572c",FOOD,m=45,cap=True)
            for i in range(18):
                x=np.linspace(-.553,.556,35)
                z=.131+i*.041+.034*np.cos(x*(5+i%3)+i+.378)
                b.tube(np.stack([x,x*0+.013,z],1),.014 if i%3==1 else .009,
                       choose(["4a816b","679084","e4b971","d0b078"]),CLOTH,m=7)
    _noto_display(b)
    table(b,[0,0,-5.529],8.824,.694,.506,"7c5133")
    for s in TWO:
        small_vase(b,[s*3.828,.511,-5.553],.179,"607065",.602)
        for i in range(5):
            jar(b,[s*(1.213+i*.316),.511,-5.531],U(.36,.466),choose(["473e30","56643c","563438"]),"能登",.089)
    for j in [-1,0,1]:
        x=j*2.97
        table(b,[x,0,-2.72],2.88,1.294,.714,"412725")
        for s in TWO:
            x1=x+.622*s
            with b.at([x1,0,-3.761],pi):
                stool(b,O,.489,.43,.424,DARK,"603531",hit=False)
                b.barrier(0,.028,.619,.624)
            feast(b,[x1,.714,-2.528],1)
            shellboat(b,[x1,.714,-3.17])
    for s in TWO:
        x=s*3.412
        table(b,[x,0,1.726],1.561,4.779,.699,"3a2524")
        for j in [-1,0,1]:
            z=1.761+j*1.496
            with b.at([x,0,z],-s*pi/2):
                feast(b,[0,.699,.271],1)
                shellboat(b,[0,.699,-.368])
                with b.at([0,0,-1.131],pi):
                    stool(b,O,.444,.438,.417,DARK,"7b4d36",hit=False)
                    b.barrier(0,.025,.607,.628)
    # Karaoke corner, wireless microphones and the controller used after the meal.
    with b.at([0,0,5.969],pi):
        rectall(b,0,0,1.786,.66,0,.531,SUMI,METAL)
        _karaoke_desk(b)
        for x in [-1.441,1.441]:
            _noto_speaker(b,x)
            b.barrier(x,0,.786,.912)
        b.barrier(0,-.239,2.186,1.262)
        b.box([0,1.347,0],[1.839,1.044,.116],"302a29",METAL,bevel=.022)
        b.box([0,1.347,.063],[1.779,.991,.017],"455970",GLAZE)
        b.label([0,1.394,.084],1.166,.214,"和倉温泉",IVORY,ts="brush")
        b.box([0,.771,-.018],[.131,.521,.122],"443937",METAL)
        menu(b,[.683,.538,.13],words="能登")
    points(b,boat=[-.911,-1.921,-.248,-.653,0],sashimi=[2.579,-1.401,.195,-.609,0],
           room=[-1.438,-4.646,2.835,-.162,0],stage=[1.517,3.884,2.632,-.12,0])
    return b


def armchair(b,p,a=0,c="8e5745"):
    with b.at(p,a):
        b.box([0,.171,0],[.726,.317,.768],"684437",WOOD,bevel=.069)
        b.box([0,.364,0],[.779,.194,.751],c,SILK,bevel=.073)
        piping(b,.783,.755,.372,.069,.0046,col(c,DARK,.368))
        for s in TWO:
            b.box([s*.39,.424,-.066],[.171,.376,.728],c,SILK,bevel=.069)
            b.box([s*.39,.622,-.066],[.17,.053,.723],"765033",WOOD,bevel=.023)
        b.box([0,.652,-.367],[.893,.723,.215],c,SILK,rx(-.159),bevel=.08)
        b.barrier(0,0,1.057,1.106)


def roofbeam(b,x,z,span,y,rise,depth,i):
    with b.at([x,y,z]):
        for s in TWO:
            b.beam([0,rise,0],[s*span/2,0,0],.109,.117,"554b42",METAL)
            for j in range(4):
                l=s*span*j/8
                b.rod([l,0,0],[l,rise*(1-j/4),0],.021,"746b61",METAL,m=7)
                b.rod([l,0,0],[l+s*span/8,rise*(.75-j/4),0],.019,"847870",METAL,m=7)
        b.box(O,[span,.129,.116],"665e52",METAL)
        for j in [-1,0,1]:
            b.box([span*.25*j,-.077,0],[.713,.035,.073],"fff2c5",MILK)


def _gallery_insert(b,p):
    # A shallow kumiko lozenge on both faces of the short handrail panel.
    with b.at(p,pi/2):
        for s in TWO:
            with b.at(O,0 if s>0 else pi):
                b.box([0,.002,.069],[.741,.136,.013],"865330",WOOD)
                for q in TWO:
                    b.box([0,q*.054,.079],[.711,.006,.006],"c48a49",BRASS)
                edge=A([[-.143,0,.08],[0,.051,.08],[.143,0,.08],[0,-.051,.08],[-.143,0,.08]])
                b.grid([edge,edge*V(.816,.768,1.036)],"d7a459",WOOD,smoothx=True)


def atrium(b):
    shelter(b,0,0,20.53,29.35,12.38,wood=False)
    bed(b,0,0,20.2,29.51,"aa7252",WOOD,-.011)
    paver(b,0,0,20.181,29.451,step=.779,c="e1c7a0")
    b.walk(rect(-9.736,-14.157,9.736,14.156))
    for j in range(3):
        y=j*3.715
        for s in TWO:
            with b.at([s*10.111,y,0],-s*pi/2):
                b.box([0,1.794,-.093],[29.462,3.768,.19],"b48554" if j else "ad7746",60)
                b.box([0,3.245,1.896],[29.33,.713,4.076],"d0ab76",WOOD)
                for x in np.arange(-14.101,14.23,1.191):
                    b.box([x,3.284,3.937],[.048,.771,.026],"865b41",WOOD)
                for i in range(9):
                    x=(i-4)*3.227
                    b.box([x,1.371,.061],[3.057,2.471,.156],"60392d",WOOD)
                    if i%4 or j==0:
                        for u in TWO:screen(b,[x+u*.72,1.372,.154],1.433,2.366,"754f38","f5d79c",.266,.318)
                    else:
                        lattice(b,[x,1.331,.182],2.797,2.566,"af6f40",.109,.072,.066,2)
                    b.box([x+1.572,1.771,.147],[.151,3.527,.283],"784b30",WOOD)
                    litbar(b,x,2.842,2.397,1.872,.189)
                    lamp(b,[x+1.511,1.921,.522],.107,.378,"ffdb91")
                for z in np.arange(-13.773,13.79,4.591):
                    b.box([z,1.846,3.561],[.337,3.724,.401],"a06843",WOOD,bevel=.024)
                    b.barrier(z,3.561,.606,.579)
            if j>0:
                x=s*6.341
                bed(b,s*8.221,0,3.824,29.07,"bd9e7a",WOOD,y)
                rail(b,[x,y,-9.617 if (j==1 and s==1) else -11.946],[x,y,11.942],1.121,1.184,"9c8151","8d592a",True)
                for z in np.linspace(-11.828,11.832,22):
                    if j==1 and s==1 and z<-9.748:continue
                    b.box([x,y+.992,z],[.131,.184,.809],"a47345",WOOD)
                    _gallery_insert(b,[x,y+.992,z])
                for z in [-13.365,13.365]:
                    bed(b,0,z,12.75,3.063,"b69972",WOOD,y)
            with b.at([0,y,s*14.693],pi if s>0 else 0):
                for side in TWO:
                    b.box([side*6.081,1.888,0],[8.182,3.736,.181],"a76942",WOOD)
                    for t in range(4):
                        xx=side*(t*1.959+3.011)
                        screen(b,[xx,1.58,.139],1.756,2.571,"76432c","ffdfa8",.247,.243)
                if s>0 or j>=1:
                    b.box([0,1.913,0],[4.119,3.812,.201],"966342",WOOD)
                    lattice(b,[0,1.574,.118],3.988,2.796,"734926",.125,.063,.046,4)
                else:
                    b.box([0,3.159,0],[4.014,1.162,.218],"966342",WOOD)
                    b.box([0,2.923,.138],[2.446,.416,.111],"694127",WOOD)
                    b.label([0,2.923,.207],1.883,.328,"天祥の館",IVORY,ts="brush")
                if j>=1:rail(b,[-6.34,0,2.796],[6.343,0,2.796],1.12,1.311,"886541","9f6635",True)
    # Cross-beams, individual clerestory panels and natural light from the roof.
    for j in range(15):
        roofbeam(b,0,j*2.022-14.16,13.16,10.821,1.878,1.962,j)
    for s in TWO:
        for i in range(7):
            x=s*6.595*(i+.5)/7
            b.box([x,12.685-abs(x)*.283,0],[.976,.047,29.41],"99b4c7",GLASS,rz(-s*.277))
            b.box([x+s*.478,12.689-abs(x+s*.478)*.282,0],[.045,.077,29.47],"776957",METAL)
    b.box([0,12.934,0],[20.533,.377,29.963],"738fa2",WINDOW)
    # Luminous central landscaped promenade, flanked by seating.
    rectall(b,.024,2.851,3.384,14.777,0,.237,"775943",GRANITE)
    bed(b,.024,2.851,3.207,14.532,"87704a",GRAVEL,.259)
    for i in range(6):
        z=-3.246+i*2.398
        bush_tree(b,[.05,.263,z],U(2.732,4.39),w=U(.743,1.042),kind=HEDGE,quality=.872,tint="658442")
        for j in TWO:
            lamp(b,[j*1.236,.713,z],.143,.427,"ffd2a2")
            b.rod([j*1.236,.248,z],[j*1.236,.59,z],.029,DARK,METAL,m=9)
            b.light([j*1.236,.996,z],3.603,"ffca67",1.09)
            hedge(b,[j*.642,.445,z],[.669,.633,1.204],quality=.813)
        for j in range(8):grass(b,[U(-1.496,1.53),.25,z+U(-1.1,1.11)],(.39,.38),29,h=.31)
    for s in TWO:
        for j in range(4):
            if s>0 and j==3:continue
            z=8.412-3.838*j
            for t in TWO:armchair(b,[s*4.013,0,z+t*1.117],pi if t>0 else 0,"a96f51" if s>0 else "ad854d")
            pedestal(b,[s*4.013,0,z],1.341,.79,"87523e",.479)
            small_vase(b,[s*4.114,.482,z],.058,"9e7847",.171)
            b.light([s*4.014,2.978,z],5.647,"ffe48f",.89)
    for s in TWO:
        if s<0:cafe_fixture(b,[s*4.519,0,-10.254],4.452,"a56641","ゆのくに天祥")
        ceiling_lamp(b,[s*3.332,10.756,-9.414],.553,6.823,"ffd875")


def _knot(b,p):
    # Dark cross-lashings and two short loose ends.
    with b.at(p):
        for s in TWO:
            b.tube([[-.052,.046*s,-.024],[-.029,.026*s,.016],[.021,-.022*s,.019],
                    [.054,-.047*s,-.021]],.006,"3a2921",ROPE,5)
            b.rod([0,0,.014],[s*.033,-.079,.018],.007,"453124",ROPE,s=.004,m=5)
        b.rod([-.013,.01,.019],[.013,-.013,.019],.012,"37241d",ROPE,m=6,cap=True)


def _zaisu(b,p,back):
    # Bent lacquer back with individual open slats, and gold-and-black zabuton.
    with b.at(p,0 if back>0 else pi):
        b.barrier(0,.034,.796,.811)
        b.box([0,.023,0],[.628,.042,.597],"3d2824",URUSHI,bevel=.012)
        for s in TWO:b.box([s*.311,.035,.02],[.039,.049,.651],"352226",URUSHI)
        t=np.linspace(0,1,8)
        for j in range(7):
            x=(j-3)*.101
            z=.285+.083*t*t-.041*t+.031*(1-(x/.303)**2)
            y=.04+.457*t
            rows=[np.stack([x+t*0+dx,y,z+dz],1) for dx,dz in
                  [(-.021,-.01),(.021,-.01),(.021,.01),(-.021,.01),(-.021,-.01)]]
            b.grid(rows,"35262a",URUSHI)
        x=np.linspace(-.335,.335,17)
        z=.327+.031*(1-(x/.303)**2)
        b.grid([np.stack([x,x*0+.497+dy,z+dz],1) for dy,dz in
                [(-.032,-.014),(-.029,-.017),(.023,-.017),(.03,-.012),(.03,.012),
                 (.025,.017),(-.027,.017),(-.032,-.014)]],"362426",URUSHI)
        b.box([0,.503,.338],[.67,.041,.032],"372526",URUSHI,bevel=.009)
        b.box([0,.103,-.017],[.648,.122,.584],"d19844",SILK,bevel=.061)
        with b.at([0,.117,-.017]):
            piping(b,.647,.582,0,.056,.0036,"e5b974",SILK)
            b.box([0,.048,0],[.224,.006,.483],"694127",SILK)
            b.box([0,.021,-.279],[.224,.017,.061],"694127",SILK,rx(.679))
            for j in range(5):
                with b.at([.042*(-1)**j,.052,(j-2)*.086],j*.535):
                    for i in range(5):
                        with b.at(O,i*tau/5):
                            b.rod([0,0,.006],[0,0,.035],.006,"d09147",SILK,s=.011,m=5)


def _bedhead(b,x):
    with b.at([x,0,2.735],pi):
        b.box([0,.617,-1.112],[2.203,1.211,.115],"75452f",WOOD,bevel=.012)
        b.box([0,1.179,-1.029],[2.181,.049,.124],"bd883e",WOOD,bevel=.006)
        for j in range(21):
            b.box([(j-10)*.101,.988,-1.047],[.038,.313,.033],"58362e",WOOD)
        b.box([0,.398,0],[2.223,.112,2.146],"f2e4c9",SILK,bevel=.053)
        b.box([0,.453,.333],[2.219,.124,1.547],"e5c08b",SILK,bevel=.054)
        b.box([0,.514,-.353],[2.113,.02,.146],"fbebd4",SILK,bevel=.01)
        b.box([0,.515,.793],[2.132,.018,.389],"714330",SILK,bevel=.009)
        for j in TWO:
            x0=j*.476
            b.box([x0,.534,-.735],[.837,.184,.51],"fff0d9",SILK,rx(.091),bevel=.088)
            b.box([x0,.677,-.794],[.517,.363,.175],"543634",SILK,rx(-.425),bevel=.081)
            with b.at([x0,.582,.783],rz(pi/2)):
                b.lathe(O,[(-.284,.009),(-.284,.067),(-.271,.079),(-.257,.085),
                           (.255,.085),(.271,.077),(.282,.058),(.282,.009)],"c89b58",SILK,16)
                b.rod([0,-.149,0],[0,.149,0],.087,"705042",SILK,m=16)
                for s in TWO:
                    b.ring([0,s*.139,0],.086,.004,"e0aa56",SILK,16,5)
            b.box([j*.905,.865,-.984],[.211,.374,.136],"ffdba1",LIT,bevel=.009)
            for y in (.671,1.061):b.box([j*.905,y,-.984],[.221,.021,.144],"533328",WOOD)
            b.box([j*.905,.862,-.912],[.009,.362,.011],"ac733c",WOOD)
        b.light([0,1.213,-.841],2.156,"ffc577",.791)
        # Screen attaches to the outside edge, leaving both bed aisles open.
        with b.at([-.999*np.sign(x),0,.034],pi/2):
            for j in range(17):
                b.box([(j-8)*.112,1.647,0],[.041,2.764,.064],"774631",WOOD)
            for h in [.478,1.306,2.235,2.926]:
                b.box([0,h,0],[1.935,.047,.063],"69432d",WOOD)


def _rocker(b,p,yaw):
    # Curved rockers, spindles, an open headboard and separate head/seat cushions.
    with b.at(p,yaw):
        for s in TWO:
            x=s*.349
            z=np.linspace(-.45,.434,13)
            y=.018+.433*z*z
            b.grid([np.stack([x+z*0+dx,y+dy,z],1) for dx,dy in
                    [(-.022,-.016),(.022,-.016),(.022,.016),(-.022,.016),(-.022,-.016)]],
                   "844f32",WOOD)
            for u in TWO:b.beam([x,.043,u*.226],[x,.669,u*.261],.039,.042,"794832",WOOD)
            b.beam([x,.674,-.342],[x,.648,.328],.068,.038,"a36d3f",WOOD,up=Y,bevel=.013)
            b.beam([x,.401,-.179],[x,1.161,-.436],.036,.042,"875435",WOOD)
        for j in range(9):
            x=(j-4)*.072
            b.rod([x,.382,-.174],[x,1.157,-.437],.013,"91613b",WOOD,m=7)
        b.box([0,1.134,-.422],[.735,.115,.051],"925c33",WOOD,a=rx(-.321),bevel=.009)
        b.box([0,.374,.043],[.704,.049,.575],"74422a",WOOD,a=rx(-.109),bevel=.014)
        b.box([0,.431,.056],[.674,.094,.585],"895338",SILK,a=rx(-.104),bevel=.044)
        for y,z,w in ((.553,-.164,.633),(.981,-.32,.492)):
            b.box([0,y,z],[w,.176,.093],"844b32",SILK,a=rx(-.327),bevel=.041)
        b.barrier(0,0,1.057,1.106)


def _wicker_lounge(b,p):
    # The curved outdoor shell has a woven back and canopy, open sides and a steel sled.
    with b.at(p):
        for s in TWO:
            b.tube([[s*.533,.401,.281],[s*.533,.049,.281],[s*.533,.023,.247],
                    [s*.533,.023,-.356],[s*.533,.046,-.38],[s*.533,.478,-.38]],
                   .018,"b2a088",METAL,8)
            b.beam([s*.533,.08,-.38],[s*.533,.416,.205],.019,.023,"b7a995",METAL)
        for z in [-.315,.263]:
            b.rod([-.578,.369,z],[.578,.369,z],.023,"807164",METAL,m=9,cap=True)
        # Loft measured by section from the front lip, through the low back to the overhanging brow.
        q=smooth([[.458,.427],[.382,.274],[.35,.068],[.363,-.186],[.427,-.354],[.551,-.438],
                  [.822,-.477],[1.098,-.469],[1.258,-.356],[1.353,-.227],
                  [1.423,-.039],[1.445,.144],[1.414,.271]],2)
        y,z=q.T
        u=np.linspace(-1,1,25)
        end=u**4
        x=(.732-.099*(y[:,None]-.374))*u
        yy=y[:,None]+end*np.clip(.56-y[:,None],-.1,.089)
        zz=z[:,None]+end*np.clip(-z[:,None]*.459,-.093,.117)
        shell=np.stack([x,yy,zz],2)
        n=normal_grid(shell)
        b.grid(shell,"5e4239",SILK,n=n)
        for j in range(25):
            b.tube(shell[:,j],.014 if j in (0,24) else .0075,
                   "402e2c" if j%3 else "7a5641",ROPE,5)
        for j in range(len(q)):
            b.tube(shell[j]+n[j]*np.where(np.arange(25)%2,.005,-.005)[:,None],
                   .012 if j in (0,len(q)-1) else .006,"3b2b2b",ROPE,5)
        b.box([0,.454,-.006],[1.238,.111,.565],"50373a",SILK,bevel=.047)
        for s in TWO:
            with b.at([s*.246,.603,-.148],rot(-.176*s)@rx(-.52)@rz(.118*s)):
                b.box(O,[.506,.311,.145],"9b7a61",SILK,bevel=.068)
                with b.at(O,rx(pi/2)):piping(b,.505,.312,.002,.069,.004,"be9c7d")
        b.barrier(0,0,1.602,1.156)


def _suite_decor(b):
    for s in TWO:
        with b.at([s*5.841,0,-5.287]):
            # Drawn curtains at either side of the terrace glazing.
            for j in range(10):
                x=(j-4.5)*.041
                b.tube([[x,.052,.163],[x*.971,.533,.145],[.61*x,1.16,.135],
                        [x*.964,2.176,.134],[x,2.658,.134]],
                       [.042,.038,.027,.039,.042],"93613c",SILK,8,2)
            b.box([0,1.163,.138],[.317,.092,.118],"bb8e57",SILK,bevel=.018)
        _paper_lamp(b,[s*1.436,.006,-4.951],.519,.196)
        b.barrier(s*1.436,-4.951,.348,.348)
        for z in [-5.067,-1.984,1.243,4.497]:
            b.box([s*3.071,2.991,z],[6.112,.085,.078],"794631",WOOD)
        b.box([s*6.019,2.863,0],[.136,.208,10.411],"774935",WOOD)
        b.box([s*5.946,.048,0],[.071,.088,10.408],"764434",WOOD)
    b.box([0,2.843,-5.239],[2.064,.484,.203],"795038",WOOD)
    for j in range(3):
        b.box([0,.004,-5.306+.067*j],[2.156,.008,.022],"795138",BRASS)
    b.box([0,2.614,-5.239],[12.17,.064,.243],"593829",WOOD)


def _bamboo_blind(b,p,w,h,cols,rows,shades,openwork=False):
    with b.at(p):
        for s in TWO:
            b.box([s*w/2,0,-.043],[.068,h+.072,.086],"5c392a",WOOD)
            b.box([0,s*h/2,-.034],[w,.069,.096],"613e2d",WOOD)
        if not openwork:b.box([0,0,-.052],[w,h,.048],"806040",WOOD)
        for j in range(rows):
            y=h*((j+.5)/rows-.5)
            v=shades[j%len(shades)]
            # Individual split canes with a narrow open band in the upper half.
            if openwork and j in (rows-6,rows-5,rows-11):continue
            b.rod([-.5*w,y,0],[.5*w,y,0],h/rows*(.369 if openwork else .512),
                  C("d2ae74" if openwork else "bd955e")*v,CEDAR,m=8)
        for x in np.linspace(-w*.49,w*.49,cols+1):
            for s in TWO:
                xx=x+s*.014
                b.rod([xx,-h*.5,.034],[xx,h*.5,.034],.016,"bd8d53",CEDAR,m=8,cap=True)
            for i,y in enumerate(np.linspace(-h*.44,h*.44,4)):
                if i in (1,2):
                    b.box([x,y,0],[.028,.037,.084],"835d34",CEDAR)
                _knot(b,[x,y,.052])


def _paper_lamp(b,p,h=.594,w=.237):
    # Lattice shade cut as strips crossing the four faces of a warm paper sleeve.
    with b.at(p):
        b.box([0,.5*h,0],[w*.888,h-.073,w*.888],"ffd78c",LIT)
        for y in (.037,h-.023):b.box([0,y,0],[w,.043,w],"57372a",WOOD,bevel=.004)
        for i in range(4):
            with b.at(O,i*pi/2):
                b.box([w*.46,h/2,w*.46],[.021,h,.021],"57342a",WOOD)
                for s in TWO:
                    for dy in np.arange(.087-w/2,h+w/2,.079):
                        x1=max(-.44*w,.053-dy)
                        x2=min(.44*w,h-.039-dy)
                        if x2-x1<.012:continue
                        b.beam([x1*s,dy+x1,w*.452],[x2*s,dy+x2,w*.452],.009,.006,"81512d",WOOD)
        b.light([0,.56*h,0],2.145,"ffd592",.796)


def _pavilion(b):
    # Open roof over the bath and an unroofed slatted trellis over the reading terrace.
    with b.at([1.846,0,-32.891]):
        b.roof(1.846,-32.956,3.201,4.294)
        for s in TWO:
            x=1.098*s
            # Keep the existing routes open around the raised apron.
            for z in [-.712,-1.982]:
                base=.566 if z> -1 else 0
                b.box([x,1.292+base*.5,z],[.123,2.599-base,.129],"704732",WOOD,bevel=.006)
                b.box([x,base+.092,z],[.138,.186,.144],"584534",METAL)
                b.beam([x,2.012,z],[x-s*.587,2.557,z],.085,.081,"775033",WOOD)
                b.beam([x,2.012,z],[x,2.569,z+.565],.074,.081,"744a32",WOOD)
                b.box([x,2.304,z],[.133,.059,.139],"895738",WOOD)
                b.rod([x,2.237,z-.079],[x,2.237,z+.079],.012,"9b7c4f",BRASS,m=8,cap=True)
            b.box([x,2.543,.248],[.123,.151,4.921],"623e2c",WOOD)
            b.beam([0,3.031,-.066],[s*1.653,2.616,-.066],4.305,.076,"b08c65",CEDAR,up=Y)
            b.box([1.617*s,2.574,-.066],[.094,.178,4.376],"56362b",WOOD)
            for z in np.linspace(-2.211,2.076,13):
                b.beam([0,2.944,z],[s*1.655,2.529,z],.071,.095,"744c33",WOOD,up=Y)
        b.box([0,2.964,-.069],[.151,.164,4.394],"5f3b26",WOOD)
        for z in [-1.982,-.712]:
            b.box([0,2.545,z],[2.334,.142,.141],"714632",WOOD)
            b.box([0,2.744,z],[.133,.323,.128],"754e32",WOOD)
        for s in TWO:
            for i in range(7):
                b.box([s*1.001,1.312+i*.112,-1.978],[.323,.107,.078],"916544",WOOD)
        _bamboo_blind(b,[0,1.593,-1.989],1.783,1.221,4,22,
                      [1,.938,1.04,1.02,.988,1.05,.96],True)
        b.box([0,.955,-1.979],[2.266,.106,.117],"60442d",WOOD)
        # A narrow transverse screen behind the tap, outside the walk edge.
        b.box([0,.171,-1.997],[2.297,.367,.124],"775638",WOOD)
    for s in TWO:
        x=5.955*s
        b.box([x,1.423,-30.202],[.139,2.888,.141],"714833",WOOD)
    b.box([0,2.572,-30.209],[12.012,.138,.119],"6d4633",WOOD)
    b.box([-2.617,2.572,-32.173],[6.651,.138,.119],"6d4633",WOOD)
    for j in range(46):
        x=-5.947+j*.147
        b.box([x,2.712,-31.358],[.061,.147,2.76],"96603b" if j%3 else "805133",WOOD)
    for s in TWO:
        with b.at([6.013*s,.001,-33.735],-s*pi/2):
            b.box([0,1.031,-.116],[7.72,2.215,.107],"8e6744",WOOD)
            b.box([0,1.145,-.084],[7.7,.092,.103],"503122",WOOD)
            for x in [-3.735,-1.245,1.245,3.735]:
                b.box([x,1.283,-.036],[.094,2.578,.115],"623f2a",WOOD)
            # Preserve the 119 paired draws on each side of the former fence.
            variation=[(U(1.864,2.258),U(.891,1.079)) for j in range(119)]
            for j in range(3):
                palette=[.5*v+.5*h/2.06 for h,v in variation[j*39:][:41]]
                _bamboo_blind(b,[(j-1)*2.49,1.257,0],2.457,2.413,3,54,palette)
    for x in [-5.915,5.915]:
        b.box([x,1.193,-34.959],[.134,2.414,.153],"533529",WOOD)
    for x in [-5.137,4.751]:
        w=1.573 if x<0 else 2.287
        with b.at([x,0,-34.977]):
            for u in np.linspace(-w/2,w/2,round(w/.144)):
                b.box([u,1.161,0],[.071,2.318,.086],"543327",WOOD)
            for y in [.214,1.323,2.203]:b.box([0,y,-.018],[w,.066,.081],"5e3d2b",WOOD)


def _yukimi(b,p):
    # Low four-footed snow lantern, visible from both the rail and the tea corner.
    with b.at(p,.18):
        for s in TWO:
            for t in TWO:
                b.beam([.172*s,.012,.172*t],[.092*s,.347,.092*t],.085,.103,"8f8874",STONE,bevel=.014)
                b.box([.174*s,.041,.174*t],[.124,.073,.13],"777165",STONE,bevel=.017)
        b.lathe(O,[(.301,.174),(.342,.227),(.369,.288),(.405,.288),(.428,.24),(.441,.226)],
                "999280",STONE,8,pi/8,False)
        b.lathe(O,[(.435,.185),(.452,.193),(.474,.163),(.737,.164),(.758,.185)],
                "ffdd98",LIT,6,pi/6,False)
        for i in range(6):
            with b.at(O,i*pi/3):
                b.box([0,.596,.169],[.069,.326,.06],"766d5f",STONE,bevel=.006)
                for y in [.515,.698]:
                    b.beam([0,y,.172],[.146,y,.086],.017,.024,"665040",WOOD)
        b.lathe(O,[(.741,.16),(.759,.263),(.777,.407),(.806,.428),(.834,.392),
                   (.877,.273),(.925,.158),(.968,.093)],"878473",STONE,24)
        for i in range(6):
            with b.at(O,i*pi/3):
                b.tube([[0,.944,.106],[0,.898,.207],[0,.856,.336],[0,.839,.401]],
                       [.015,.022,.019,.007],"9a947c",STONE,6)
        b.lathe(O,[(.95,.085),(.982,.114),(1.013,.069),(1.061,.079),
                   (1.114,.045),(1.147,.009)],"827c6c",STONE,16)
        b.light([0,.599,0],2.632,"ffcb76",1.018)


def _onsen_garden(b):
    # Warm irregular facing stones between the open lattice sections. The small
    # rockery beyond the parapet is the walk's garden interpretation of the suite.
    rng=detail_rng(b,"onsen.ishigaki")
    with b.at([0,0,-35.047]):
        b.box([0,.201,0],[12.01,.574,.202],"675f51",GRANITE)
        b.box([0,.503,0],[12.027,.062,.251],"826c50",GRANITE)
        b.box([0,.541,0],[12.068,.038,.258],"54402c",WOOD)
        for j in range(2):
            x=-5.991
            while x<5.98:
                w=min(5.991-x,rng.uniform(.267,.584))
                if 5.991-x-w<.18:w=5.991-x
                y=.126+j*.231
                a=w*.5
                h=rng.uniform(.095,.116)
                poly=A([[-a,-.083],[-a+.048,-h],[a-.042,-h],[a,-.067],[a-.011,.054],
                        [a-.049,h],[-a+.061,h],[-a+.003,.048]])
                poly[:,1]+=np.array([rng.uniform(-.018,.018) for _ in poly])
                d=rng.uniform(.135,.165)
                color=rng.choice(["bf9a6d","ab926d","c6a683","b69469","a78c72","caaf88"])
                # A broad middle facet and an inset irregular limestone border.
                face=np.c_[x+a+poly[:,0]*.89,y+poly[:,1]*.89,np.full(8,d)]
                root=np.c_[x+a+poly[:,0]*.983,y+poly[:,1],np.full(8,.093)]
                b.grid([np.vstack((face,face[0])),np.vstack((root,root[0]))],color,STONE,
                       shade=np.repeat([.983,.73],9),smoothx=True)
                b.add(face,[[0,i,i+1] for i in range(1,7)],color,STONE,Z)
                x+=w
        for x in [-5.37,-4.23,-.073,.718,2.988,3.641,5.773]:
            b.box([x,.758,-.031],[.079,.609,.094],"5a4134",WOOD)
        b.box([0,1.055,-.037],[11.966,.069,.102],"684633",WOOD)
    # Moss, fractured outcrops and clumps of narrow leaves above the stones.
    with detail_scope(b,"onsen.rockery"):
        for j in range(27):
            x=-5.842+.453*j+U(-.13,.094)
            z=U(-36.056,-35.69)
            size=U(.262,.469)
            rock(b,[x,.293,z],[size,size*U(.723,1.53),size*.799],
                 choose(["737669","858471","827765","777469"]),detail=.76,moss=U(.464,.874))
            if j%3:
                with b.at([x+.078,.437,z+.271]):
                    for k in range(11):
                        a=2.398*k
                        t=np.linspace(0,1,6)
                        w=.024*np.sin(.35+2.709*t)
                        p=np.stack([t*.082*np.sin(a),U(.372,.556)*(2*t-1.38*t*t),t**1.5*U(.174,.331)],1)
                        with b.at(O,a):
                            b.grid([p-X*w[:,None],p+Y*.006,p+X*w[:,None]],
                                   choose(["76904b","507641","869446"]),SILK)
        for j in range(31):
            x=U(-5.834,5.834)
            rock(b,[x,.516,U(-35.508,-35.306)],[.121,.087,.119],"91856d",detail=.6,moss=.591)
    b.box([-1.556,.24,-35.378],[.671,.594,.622],"75766c",STONE,bevel=.06)
    _yukimi(b,[-1.556,.521,-35.378])
    _paper_lamp(b,[1.152,.569,-33.906],.548,.219)
    _paper_lamp(b,[-4.725,.002,-33.56],.679,.246)
    b.barrier(-4.725,-33.56,.404,.404)


def _spring_spout(b):
    # A pitched hollow culm, splayed end grain, the two nodes and a dark bore.
    with b.at([-.262,.573,-.992]):
        b.box([0,.147,0],[.241,.331,.223],"815434",CEDAR,bevel=.012)
        b.box([0,.321,0],[.256,.035,.235],"af8655",CEDAR,bevel=.006)
        b.box([0,.035,0],[.254,.073,.241],"594437",METAL,bevel=.005)
        with b.at([0,.228,.043],rx(1.661)):
            ang=np.linspace(0,tau,31)
            def layer(h,r,cut=0):
                cs,sn=np.cos(ang),np.sin(ang)
                return np.stack([r*cs,h+sn*cut,r*sn],1)
            b.grid([layer(.026,.062),layer(.303,.059),layer(.332,.058,.026)],
                   "c5a05e",CEDAR,smoothx=True)
            b.grid([layer(.332,.058,.026),layer(.335,.055,.025),layer(.334,.043,.022)],
                   "f9df9f",WOOD,smoothx=True)
            b.grid([layer(.334,.043,.022),layer(.139,.043),layer(.051,.041)],"704e2b",WOOD,
                   smoothx=True,shade=np.repeat([.98,.69,.44],len(ang)))
            for h,r in ((.084,.062),(.263,.059)):
                b.ring([0,h,0],r,.005,"987039",CEDAR,26,5)
                b.ring([0,h+.007,0],r,.003,"dac283",CEDAR,26,4)
            for j in range(3):b.ring([0,.113+j*.009,0],.062,.005,"634328",ROPE,24,5)
        t=np.linspace(0,1,14)
        for j in range(8):
            x=(j-3.5)*.0077
            stream=np.stack([x*(1-.34*t)+.003*t*np.sin(8*t+j),.183-.039*t-.211*t*t,
                             .336+(.252+.005*sin(j*3))*t],1)
            b.tube(stream,.0067-.002*t,"bcdfd7" if j%3 else "98c5c1",57,5)
        # Broken rings of aerated water at the end of the jet.
        for j in range(6):
            a=np.linspace(j*2.27,j*2.27+1.53,11)
            r=.045+.041*(j%2)+.004*np.sin(4*a)
            b.tube(np.stack([r*np.cos(a),-.044+.002*np.sin(a),.579+r*.74*np.sin(a)],1),
                   np.sin(np.linspace(0,pi,11))*.0032+.0014,"c8e6d9",57,5)
        # Stainless mixing tap and two fluted escutcheons behind the bath.
        b.tube([[.394,0,.016],[.394,.134,.016],[.394,.183,.067],[.394,.181,.168],
                [.394,.149,.183]],.013,"b9aa92",METAL,9,3)
        for s in TWO:
            x=.394+s*.089
            b.lathe([x,0,.017],[(0,.032),(.019,.032),(.024,.019),(.062,.016),(.063,.03),(.084,.03)],
                    "ccba9c",METAL,12)
            b.rod([x,.082,.017],[x,.089,.017],.024,"a9453c" if s<0 else "3c8298",GLAZE,m=12,cap=True)


def _oke(b,p):
    # Hinoki wash bowl and hishaku. Both have a recessed base and a real inner wall.
    with b.at(p,-.415):
        b.lathe(O,[(.006,.104),(.139,.119),(.151,.119),(.154,.117),(.154,.108),
                   (.151,.107),(.024,.093),(.02,.091),(.02,.008)],"e1b574",WOOD,32)
        b.rod([0,.003,0],[0,.02,0],.093,"cc9858",CEDAR,m=21,cap=True)
        for j in range(18):
            with b.at(O,j*tau/18):
                b.beam([0,.007,.104],[0,.149,.119],.003,.0026,"a2713e",WOOD)
        for y,r in ((.028,.107),(.114,.117)):
            b.ring([0,y,0],r,.0046,"816344",BRASS,31,6)
            b.ring([0,y+.007,0],r,.0032,"b08c57",BRASS,31,5)
        with b.at([.048,.086,-.014],rz(-.301)):
            b.lathe(O,[(0,.044),(.006,.047),(.061,.048),(.064,.047),(.064,.041),
                       (.006,.041),(.006,.005)],"d5a359",WOOD,22)
            b.rod([0,.002,0],[0,.007,0],.041,"bc904c",WOOD,m=16,cap=True)
            b.ring([0,.017,0],.046,.0034,"9c733e",CEDAR,21,5)
            b.beam([-.04,.049,0],[-.363,.088,0],.022,.016,"c99b5d",WOOD,bevel=.004)
            b.rod([-.34,.07,0],[-.34,.102,0],.004,"865a33",WOOD,m=9,cap=True)


def _yubune(b,shades):
    # Suite 366: a moulded ivory basin with an offset dip on the entry side.
    a=np.linspace(0,tau,97)
    dx,dz=np.cos(a),np.sin(a)
    px=.946*np.sign(dx)*np.abs(dx)**.77
    pz=.722*np.sign(dz)*np.abs(dz)**.81
    pz-=.078*np.exp(-((px+.128)/.173)**4)*np.maximum(0,dz)**3
    def level(scale,h):
        return np.stack([px*scale+.039,dx*0+h,pz*scale-.104],1)
    def footprint(scale):
        return Polygon(level(scale,0)[:-1,[0,2]])
    ring=[(1.097,.563),(1.094,.579),(1.085,.593),(1.068,.601),(1.029,.607),
          (.997,.602),(.981,.594),(.973,.582),(.964,.529),(.956,.487),(.928,.347),
          (.897,.197),(.851,.153),(.774,.134),(.702,.127)]
    b.grid([level(*v) for v in ring],"f3e5c9",PORCELAIN,smoothx=True)
    b.polygon(footprint(.705),.127,"d7d2b4",PORCELAIN)
    b.polygon(footprint(.966),.524,"86a39e",WATER)
    # Tile reveals use millimetre grout. The lip covers all cut ends, with no slab across the bath.
    left,right,rear,front=-1.174,1.174,-1.145,.821
    hole=footprint(1.042)
    b.polygon(rect(left,rear,right,front).difference(hole),.558,"bea78c",STONE)
    b.box([0,.063,-.162],[2.332,.121,1.952],"927557",GRANITE)
    def tile(j):
        return C("e6d3b6")*(.73+.27*shades[j%56])
    for j in range(10):
        x=left+j*.2348
        for i in range(8):
            z=rear+i*.24575
            part=rect(x+.0016,z+.0016,x+.2332,z+.24415).difference(hole)
            if not part.is_empty:
                b.polygon(part,.566,tile(8*j+i),GLAZE)
    for s in TWO:
        with b.at([s*1.164,0,-.162],s*pi/2):
            b.box([0,.279,-.014],[1.955,.552,.033],"a9967d",STONE)
            for j in range(8):
                for i in range(3):
                    b.box([(j-3.5)*.24575,.094+i*.188,.006],[.242,.184,.013],
                          tile(8*i+j+3),GLAZE)
        with b.at([0,0,front-.01 if s>0 else rear+.01],0 if s>0 else pi):
            b.box([0,.279,-.014],[2.321,.552,.033],"a9967d",STONE)
            for j in range(10):
                for i in range(3):
                    b.box([(j-4.5)*.2348,.094+i*.188,.006],[.231,.184,.013],
                          tile(10*i+j+26),GLAZE)
    for j in range(2):
        z=1.135-j*.209
        y=.186*(j+1)
        b.box([.023,.5*y,z],[1.641,y,.21],"925d3a",WOOD,bevel=.006)
        for i in TWO:
            b.box([.023,y,z+i*.05],[1.613,.019,.097],"c99159",CEDAR,bevel=.004)
            b.box([.023+i*.818,.5*y,z],[.016,y+.016,.206],"765134",METAL)
    # Raked entrance rail, braces and flanges. The whole assembly stays within the old walk exclusion.
    x=-.899
    for z,y,low in ((1.105,.878,0),(.503,1.089,.565),(-.187,1.2,.566)):
        b.rod([x,low,z],[x,y,z],.022,"ae946f",METAL,m=12,cap=True)
        b.lathe([x,low,z],[(0,.058),(.009,.058),(.015,.049),(.021,.038),(.032,.029)],"9d886b",METAL,16)
    rail=[[x,.797,1.18],[x,.865,1.143],[x,1.091,.503],[x,1.21,-.167],[x,1.181,-.253],[x,.932,-.253]]
    b.tube(rail,.036,"c8aa83",METAL,12,4,cap=True)
    b.beam([x,.767,.504],[x,.949,-.247],.037,.039,"978064",METAL,bevel=.006)
    b.beam([x,.58,.714],[x,.782,.487],.03,.029,"928064",METAL)
    _spring_spout(b)
    _oke(b,[.664,.383,.923])


def bath(b,x,z,w=1.168):
    with b.at([x,0,z]):
        # Use the former stave variation for the ceramic courses, preserving all downstream trees.
        _yubune(b,[U(.916,1.061) for _ in range(56)])
        b.barrier(0,0,2*w+.201,2*w+.201)
        for i in range(6):
            with b.at([U(-.525,.532),.513,U(-.516,.504)],i*.739):
                t,y=np.meshgrid(np.linspace(-.613,.613,5),np.linspace(0,1.435,9))
                b.grid(np.stack([t,y,t*.111+y*y*.079],2),"fff8e8",88,group="glass")
        b.light([0,.927,-.361],3.42,"ffd993",.773)


def yunokuni():
    # Suite 366, terrace and bedroom: https://yunokunitensyo.jp/room/suite_openbath366/ .
    # Bath fittings, snow lantern and the garden beyond the parapet are original additions.
    b=location("yunokuni","山代温泉　ゆのくに天祥",[-1.388,13.671,-.072,.184,0],
               fov=64,ambient=(1.132,1.017,.888),shadow=[0,-8,42],mist=.00113,sun="dusk")
    b.metadata.update(layered=True,water=.524,waterTint=[.174,.401,.343],sounds={"wild":.08,"tree":[[0,1,-37]],"shop":[[-5,1.42,-9.46]]})
    atrium(b)
    # West landing and two connected galleries. Avoid any isolated upper-deck spawn.
    steps(b,[4.294,0,-4.036],0,2.124,20,3.715/20,.284,c="c9a97f",k=WOOD,rails=True,base=True)
    b.box([5.054,3.579,-10.907],[3.051,.268,2.42],"a67345",WOOD)
    rail(b,[3.273,3.715,-11.889],[3.273,3.715,-9.739],1.077,.984,glass=True)
    rail(b,[5.33,3.715,-9.752],[6.358,3.715,-9.752],1.077,.872,glass=True)
    b.walk(unary_union([rect(3.491,-12.109,6.747,-9.694),rect(6.579,-13.891,9.681,13.89),rect(-9.618,-13.891,-6.496,13.89),
                        rect(-8.728,12.229,8.744,14.026),rect(-8.731,-14.022,8.894,-12.216)]),3.715)
    # An axial connection to the suite and its private garden. The on-screen trip is a composition
    # of the visited spaces. The resort's intervening floors are omitted.
    shelter(b,0,-17.098,4.214,5.148,3.046)
    paneled(b,0,-16.921,4.156,5.2,c="976540")
    b.walk(rect(-1.611,-19.772,1.698,-14.018))
    for s in TWO:
        b.box([s*2.061,1.552,-17.051],[.172,3.132,4.932],"ad7951",WOOD)
        for j in range(36):
            b.box([s*1.944,1.51,-14.733-j*.133],[.051,3.044,.046],"76432d",WOOD)
    b.box([0,3.097,-17.136],[4.311,.165,4.983],"975634",WOOD)
    for z in [-15.531,-17.728]:lightslot(b,[0,2.889,z],1.611,.397)
    for s in TWO:
        lattice(b,[s*1.506,1.227,-19.333],1.078,2.54,"a7784c",.098,.058,.053,1)
        b.barrier(s*1.506,-19.321,1.302,.334)
    b.box([0,2.715,-19.332],[4.071,.46,.181],"744333",WOOD)
    b.box([-1.376,1.318,-19.24],[.439,1.816,.083],"845331",WOOD)
    b.label([-1.376,1.288,-19.187],.373,.251,"366","fff2c4",ts="sans",glow=True)
    b.light([-1.393,1.526,-19.064],1.751,"ffda81",1.01)
    shelter(b,0,-24.668,12.476,10.67,3.111)
    tatami(b,0,-24.579,12.316,10.581,c="d9c68a")
    b.walk(rect(-5.861,-29.818,5.862,-19.641))
    with b.at([0,0,-24.616]):
        b.box([0,3.096,0],[12.506,.127,10.74],"9c6846",WOOD)
        for s in TWO:
            b.box([s*4.064,1.513,5.247],[4.226,3.091,.198],"d7bb96",60)
            b.box([s*6.201,1.482,.009],[.181,3.126,10.663],"c49b70",60)
            with b.at([s*6.028,0,0],-s*pi/2):
                for x in range(-4,5,2):
                    screen(b,[x,1.441,0],1.953,2.782,"795237","f2ddbf",.236,.263)
            for j in range(3):
                screen(b,[s*(1.93+j*1.719),1.314,-5.241],1.737,2.611,"926440","dee1cd",.467,.713,True)
                b.barrier(s*(1.93+j*1.719),-5.241,1.862,.381)
            b.box([s*3.61,2.81,-5.239],[5.136,.481,.196],"7d4621",WOOD)
            for z in [-3.629,-.353,3.173]:lightslot(b,[s*2.419,2.914,z],1.471,.819)
        _suite_decor(b)
        table(b,[-1.909,0,-1.517],3.717,1.468,.461,"3f2721",URUSHI)
        for j in range(5):
            for i in range(2):
                b.box([-1.909+(j-2)*.742,.468,-1.517+(i-.5)*.731],[.739,.016,.728],
                      "d59a37" if (j+i)%2 else "f3d6a1",URUSHI,bevel=.005)
        for j in range(3):
            x=-1.959+(j-1)*1.117
            feast(b,[x,.476,-1.517],j%2)
            for s in TWO:_zaisu(b,[x,0,-1.517+s*1.228],s)
        for i in TWO:
            _rocker(b,[3.466,0,-2.251+i*1.372],0 if i==-1 else pi)
        table(b,[3.453,0,-2.272],1.151,1.177,.473,"846049")
        matcha(b,[3.316,.48,-2.267])
        for i in TWO:
            x=i*3.496
            rectall(b,x,2.735,2.212,2.387,.032,.381,"cfba9d",SILK,.093)
            _bedhead(b,x)
    b.walk(rect(-.924,-30.461,.912,-29.414))
    b.walk(rect(-5.743,-34.738,5.789,-30.062))
    paneled(b,0,-32.387,12.127,5.101,c="9a6a42")
    bath(b,1.846,-32.891)
    b.box([0,-.132,-36.117],[24,.118,7.231],"85865e",MOSS)
    for x in [-6.557,-4.192,-.374,4.338,6.544]:
        pine(b,[x,-.081,-38.752],U(4.38,8.17),detail=.718)
        rock(b,[x,-.018,-36.277],[1.223,1.117,.831],moss=.433)
        hedge(b,[x+.703,.457,-36.554],[1.333,.783,.989],quality=.727)
    _pavilion(b)
    _onsen_garden(b)
    for s in TWO:
        if s<0:b.box([0,.831,-39.314],[29,2.48,.33],"957252",WOOD)
        if s<0:_wicker_lounge(b,[-3.362,0,-33.564])
        else:_rocker(b,[-3.362,0,-31.182],pi)
    for i in range(11):
        bush_tree(b,[(i-5)*1.881,-1.034,-40.706],U(4.419,8.942),kind=MAPLE,quality=.82)
    for x in np.linspace(-11.71,11.71,124):
        b.rod([x,-.132,-39.088],[x,2.081,-39.088],.093,"aa8153",WOOD,m=8,cap=True)
    for x in [-.421,3.343]:
        _paper_lamp(b,[x,.56,-34.982],.435,.157)
    table(b,[-3.392,0,-32.37],1.082,.771,.459,"4d3634")
    for j in TWO:
        b.box([-3.392+j*.461,.214,-32.37],[.089,.409,.681],"60473e",SILK,bevel=.016)
        for i in range(15):
            b.box([-3.392+j*.505,.221,-32.37+(i-7)*.044],[.011,.392,.012],"4a342d",ROPE)
    small_vase(b,[-3.453,.467,-32.416],.088,"a57649",.267)
    points(b,lobby=[-3.237,-8.196,2.716,.202,0],upstairs=[-6.936,5.808,-1.138,-.321,3.715],
           room=[0,-20.069,.263,-.162,0],bath=[-.717,-31.223,-.986,-.279,0],door=[.563,-16.656,.26,-.104,0])
    b.metadata["routes"]=[
      [0,[[4.294,-3.752],[4.294,-10.991],[7.705,-10.991],[7.826,12.884],[-7.442,12.885]],3.715],
      [0,[[0,-11.034],[0,-16.786],[0,-20.618],[.397,-21.141],[.397,-32.16]],0]]
    return b
