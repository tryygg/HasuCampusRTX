"""Tableware, cuisine and front-of-house joinery for the Kanazawa stops."""
from fitout import *
from workshops import medallion,earthenware

WINE = "723d3c"
SOY = "58332a"
PALE = "e1c098"
WHITE = "fbf4e9"
MARINE = "24495e"


def bench(b,p,w,h=.436,c="784439",back=.947):
    with b.at(p):
        rectall(b,0,0,w,.482,.014,h-.099,"583732",WOOD)
        b.box([0,h-.064,0],[w,.132,.487],c,SILK,bevel=.032)
        b.box([0,back*.507,-.273],[w,back,.084],"53322a",WOOD)
        for x in np.linspace(-w*.5+.156,w*.5-.156,max(2,round(w/.336))):
            b.box([x,(h+back)*.5,-.217],[.338,back-h,.108],c,SILK,rx(-.074),bevel=.022)
        b.barrier(0,-.273,w+.114,.141)


def pedestal(b,p,w,d,c=OAK,h=.748,cloth=None,leg="241f20"):
    with b.at(p):
        rectseat(b,0,0,w,d,h,.046,c,WOOD)
        for x in ([-w*.263,w*.263] if w>=1.15 else [0]):
            b.box([x,.017,0],[.489,.034,.479],leg,METAL,bevel=.007)
            b.rod([x,.031,0],[x,h-.034,0],.039,leg,METAL,m=13)
        if cloth:
            b.box([0,h,0],[w+.017,.012,d+.017],cloth,SILK,bevel=.005)
            for side in TWO:
                for t in [0,1]:
                    with b.at(O,t*pi*.5):
                        span,depth=(w,d) if t==0 else (d,w)
                        u,v=np.meshgrid(np.linspace(-.5,.5,max(18,int(span/.041))),np.linspace(0,1,10))
                        y=h+.006-v*(.166+.07*np.abs(2*u)**5+.008*np.sin(u*11))
                        z=depth*.5+.008+v*(.016+.012*np.sin(17*u+v)+.008*np.cos(37*u+v*3))
                        b.grid(np.stack([u*span,y,side*z],2),cloth,SILK,shade=(.889+.091*np.sin(u*27+v)))


def tray(b,p,w,d,c="52292a",k=URUSHI):
    with b.at(p):
        b.box([0,.007,0],[w,.014,d],c,k,bevel=.0047)
        for s in TWO:
            b.box([s*(w*.5-.004),.014,0],[.008,.028,d],C(c)*1.18,k,bevel=.0025)
            b.box([0,.014,s*(d*.5-.004)],[w-.007,.028,.008],C(c)*1.18,k,bevel=.0025)


def chop(b,p,c=PINE,a=0):
    with b.at(p,a):
        b.box([-.064,.006,0],[.019,.012,.049],"8da49a",GLAZE,bevel=.0031)
        for s in TWO:
            b.rod([-.116,.016,s*.006],[.116,.006,.008*s],.00165,c,WOOD,s=.0039,m=9,cap=True)
            b.rod([.088,.0074,s*.008],[.092,.0072,s*.008],.00391,GILT,BRASS,m=9,cap=True)


def spoon(b,p,c="b1b2ab",a=0):
    with b.at(p,a):
        b.ellipsoid([-.061,.009,0],[.034,.008,.0215],c,METAL,17,9)
        b.tube([[-.05,.011,0],[.012,.009,0],[.039,.005,0],[.093,.006,0]],[.008,.004,.0045,.006],c,METAL,10,4,cap=True)


def jar(b,p,h,c,tag="",r=.034,top="37252a"):
    with b.at(p):
        b.lathe(O,[(0,r*.772),(.012,r),(h*.706,r),(h*.781,r*.854),(h*.82,r*.537),(h,r*.514)],c,GLAZE,m=22)
        b.rod([0,h-.016,0],[0,h,0],r*.558,top,METAL,m=18,cap=True)
        if tag:
            b.box([0,h*.4,r*.961],[r*1.18,h*.418,.003],IVORY,WASHI)
            b.label([0,h*.4,r*1.012+.001],r*.731,h*.362,tag,"41261c",ts="serif",vertical=True)


def condiments(b,p):
    with b.at(p):
        tray(b,O,.277,.124,"6b4131",WOOD)
        jar(b,[-.086,.016,0],.153,"693b21","醤油",.034,"b43b2a")
        jar(b,[.007,.016,0],.134,"dcd2b3","塩",.025)
        jar(b,[.084,.016,0],.098,"c07a3d","七味",.021)


def menu(b,p,w=.172,h=.223,words=None,c="f6edda",frame="57372f"):
    with b.at(p):
        for s in TWO:b.box([0,h*.49,.009+(s-1)*h*.158],[w,.995*h,.007],frame,WOOD,rx(-s*.34))
        with b.at([0,h*.49,.016],rx(-.34)):
            b.box(O,[w-.007,h-.012,.004],c,WASHI)
            if words:
                b.label([0,.044*h,.003],w*.913,h*.503,words,frame,ts="serif")
            else:
                for j in range(6):
                    b.box([-.014,(j-2.77)*h*.123,.003],[w*U(.34,.641),h*.032,.001],frame,PAPER)
                    b.box([w*.35,(j-2.77)*h*.123,.003],[w*.149,h*.023,.001],WINE,PAPER)


def cup(b,p,c="65a298",drink="80593a",r=.044,h=.091,handle=True,pattern=True):
    with b.at(p):
        b.lathe(O,[(0,r*.613),(.004,r*.667),(.008,r*.583),(.013,r*.812),(.026,r*.951),(h*.734,r),
                   (h*.918,r*1.019),(h,r*1.037),(h,r*.968),(h*.82,r*.946),(.014,r*.849),(.012,.0)],c,PORCELAIN,m=28)
        hoop(b,r*1.009,h-.004,.0016,col(c,"d2b376",.397),GLAZE,32)
        if pattern:hoop(b,r*.947,.024,.0021,"b59252",BRASS,26)
        if handle:
            b.tube([[r,.071,0],[r+.033,.073,0],[r+.039,.056,0],[r+.021,.034,0],[r*.904,.029,0]],.005,c,PORCELAIN,9,5)
        if drink:
            b.rod([0,h*.808,0],[0,h*.854,0],r*.954,drink,GLAZE,m=27,cap=True)
            for j in range(16):
                a=U(-2.27,-.681);s=r*U(.716,.904)
                b.ellipsoid([s*cos(a),h*.859,s*sin(a)],[U(.0004,.0028),.00084,.0013],
                            col(drink,IVORY,.363),GLAZE,7,3)


def glass(b,p,c="bd8659",level=.123,tall=.157,straw=False,ice=True,r=.041):
    with b.at(p):
        b.lathe(O,[(0,r*.76),(.008,r*.83),(tall,r),(tall,r*.972),(.016,r*.794),(.014,0)],"cedee9",GLASS,28)
        hoop(b,r,tall,.00113,"dee5df",GLAZE,30)
        b.rod([0,.016,0],[0,level,0],r*.775,c,GLAZE,s=r*(.788+level/tall*.171),m=23,cap=True)
        if ice:
            for i in range(6):
                b.box([cos(i*1.236)*.021,level+.003,sin(i*1.236)*.021],[.019,.022,.021],
                      col(c,IVORY,U(.196,.498)),GLAZE,rot(i)@rx(i*.901),bevel=.004)
        if straw:b.rod([-.023,.027,0],[.038,tall+.087,0],.0032,"333029",GLAZE,m=8)


def cakeplate(b,p,w,d,h,c,k=PORCELAIN,m=4):
    with b.at(p):
        t=np.linspace(0,tau,m+1)+pi/m
        r=1/max(.714,cos(pi/m))
        q=np.stack([.5*w*r*np.cos(t),t*0,.5*d*r*np.sin(t)],1)
        b.grid([q*.64,q+[0,h-.0027,0],q+[0,h,0],q*.97+[0,h-.001,0],q*.8+[0,.008,0],q*0+[0,.008,0]],c,k)


def swirl(b,p,r=.045,h=.124,c="fff2d8",k=PASTE):
    with b.at(p):
        t=np.linspace(.0,1,154)
        a=t*tau*4.175;radii=(1-t**1.443)*.722*r
        b.ellipsoid([0,h*.276,0],[r*.699,h*.387,r*.699],c,k,18,12)
        b.tube(np.stack([radii*np.cos(a),h*t,radii*np.sin(a)],1),r*(.374-.047*t-.325*t**11),c,k,m=11,cap=True)


def ribbon(b,p,w,l,c,tilt=0,veins=True):
    # Soft folds in sashimi or a slice of roast. The streaks follow the bend.
    with b.at(p,tilt):
        u,t=np.meshgrid(np.linspace(-.5,.5,15),np.linspace(-.5,.5,20))
        def q(x,z):
            y=.009*np.sin(x*6.8+z*3.11)+.003*np.cos(z*9.13)+.002*np.cos(11*x-z)
            return np.stack([w*(x+.034*np.sin(z*9.313)),y,l*(z+.066*np.cos(7.64*x))],2)
        points=q(u,t)
        b.grid(points,c,FOOD,shade=.934+.104*np.sin(t*24+u*7.721))
        b.grid(points-[0,.006,0],C(c)*.984,FOOD)
        for s in [0,-1]:
            for edge in [points[s],points[:,s]]:
                b.grid([edge,edge-[0,.006,0]],C(c)*.914,FOOD)
        if veins:
            for z in np.linspace(-.391,.377,5):
                line=np.linspace(-.477,.474,13)[None,:]
                x=np.vstack([line,line])
                y=z+.189*x+np.array([[0],[.027]])
                b.grid(q(x,y)+[0,.00068,0],col(c,"ffe4ca",.569),FOOD)


def don(b,p,r=.151,h=.102,c="4d2925",rice=True):
    with b.at(p):
        b.lathe(O,[(0,r*.382),(.013,r*.429),(.019,r*.389),(h*.32,r*.644),(h*.69,r*.896),
                   (h*.936,r),(h,r*1.015),(h,r*.964),(h*.689,r*.854),(.028,r*.427),(.027,0)],c,URUSHI,m=46)
        hoop(b,r*1.005,h,.0026,"b3462a" if c!="f8f2ec" else MARINE,GLAZE,46)
        if rice:
            b.ellipsoid([0,h*.806,0],[r*.923,h*.296,r*.921],"efe6d3",PASTE,27,13,irreg=.023)
            for i in range(132):
                a=U(0,tau);l=U(.61,.877)
                b.ellipsoid([cos(a)*r*l,h*(.832+.259*sqrt(1-l*l)),sin(a)*r*l],[.004,.002,.002],IVORY,PASTE,6,3,U(0,tau))


def tuna(b,p,variant=0):
    with b.at(p):
        don(b,O)
        for j in range(11):
            a=j*tau/11
            c=choose(["b73437","d24b47","d0635a"]) if variant else [
                "ea8d6c","e89177","f6d4b4","ea9e7a","a83b3f","d47174","e59e79","ebccb8","ead4bd","c86357","a6454f"][j]
            with b.at(O,a):ribbon(b,[0,.119,.087],.064,.105,c,rx(.236)@rz(.149),j!=4)
        for j in range(9):
            a=j*tau/9
            b.ellipsoid([.037*sin(a),.128,.037*cos(a)],[.019,.012,.044],C("588146")*U(.852,1.174),FOOD,11,5,a)
        if not variant:
            for i in TWO:
                with b.at([.035*i,.147,-.007],rot(-i*.431)@rx(-.419)):
                    b.ellipsoid([0,.0,-.073],[.018,.021,.061],"d6714b",FOOD,19,9)
                    for j in range(7):
                        b.ellipsoid([0,0,j*.013-.014],[.018-.001*j,.022-.0015*j,.012],"eea297",FOOD,12,7)
                    for s in TWO:
                        b.ellipsoid([s*.011,.006,-.117],[.0031,.0045,.005],SUMI,URUSHI,8,4)
                        b.tube([[s*.01,.015,-.11],[s*.023,.069,-.176],[s*.061,.093,-.146]],.0011,"df9672",ROPE,6,4)
        for i in range(28):
            b.ellipsoid([U(-.044,.044),U(.138,.159),U(.018,.038)],[.0061,.005,.0056],"ed6721",GLAZE,9,5)
        for i in range(3):floret(b,[U(-.026,.026),.159+i*.004,.048],.021,choose(["f9caca","ddb7d5","f6ddd7"]),5,.39,FOOD)
        b.ellipsoid([.076,.134,.06],[.016,.011,.016],"94b553",PASTE,16,7,irreg=.226)
        for i in range(8):
            b.box([U(-.066,-.048),.123,U(.073,.099)],[.006,.001,.005],GILT,BRASS,U(0,tau))


def eatset(b,p,mode=0):
    with b.at(p):
        tuna(b,[0,0,.006],mode)
        don(b,[.251,0,.098],.076,.068,"3c2828",False)
        b.rod([.251,.04,.098],[.251,.054,.098],.065,"bea16d",GLAZE,m=27,cap=True)
        for i in range(8):
            b.box([.251+U(-.032,.034),.054,.098+U(-.036,.032)],[.021,.004,.011],"404a31",FOOD,U(0,tau))
        chop(b,[0,0,.218],DARK)
        cup(b,[.25,.002,-.118],"aa926b","948950",handle=False)


def backwall(b,w,d,h,titles,wood="694733",paper="f6ead2",kitchen=True):
    """Open pass, kitchen cupboards, sinks, bottles and handwritten menu slats."""
    n=len(titles)
    with b.at([0,0,-d/2]):
        for s in TWO:
            b.box([s*w*.459,1.41,1.539],[w*.082,2.821,.164],wood,WOOD)
        rectall(b,0,1.629,w,.646,0,1.017,wood,WOOD)
        over(b,[0,1.089,1.873],w,.751,PINE,WOOD,.076)
        for x in np.linspace(-w*.443,w*.442,round(w/.133)):
            b.box([x,.46,1.967],[.061,.904,.032],C(wood)*1.241,WOOD)
        b.box([0,(1.964+h)*.5,1.526],[w,h-1.964,.348],"e5d8bd",60)
        for s in TWO:
            b.box([0,1.982+.662*(s>0),1.719],[w,.079,.127],wood,WOOD)
        for i,t in enumerate(titles):
            with b.at([(i-(n-1)/2)*min(.582,(w-1.454)/n),2.323,1.767]):
                b.box(O,[.272,.533,.057],paper,WASHI)
                b.label([0,.0,.031],.209,.497,t,SOY,ts='brush',vertical=True)
        if kitchen:
            b.box([0,.419,.324],[w,.839,.652],"958f88",METAL)
            b.box([0,.871,.326],[w,.081,.682],"bfb8ae",METAL)
            for i,x in enumerate(np.linspace(-w*.5+.337,w*.5-.337,max(4,int(w/.727)))):
                b.box([x,1.559,.209],[.724,.039,.412],PINE,WOOD)
                if i%3==1:
                    for j in range(7):plate(b,[x,.934+j*.021,.353],.149,.021)
                else:
                    b.box([x,.921,.309],[.425,.031,.391],"5a504e",METAL)
                    b.tube([[x,.934,.143],[x,1.233,.166],[x,1.203,.364]],.011,"a9aaa6",METAL,m=9,fac=4)
                for j in range(6):jar(b,[x+(j-2.5)*.109,1.581,.237],U(.136,.257),choose([SOY,MINT,IVORY,CINNABAR]),r=.044)
        for x in np.arange(-w*.5+.411,w*.5-.011,.782):
            with b.at([x,0,2.574],0):stool(b,O,.427,.383,.716,wood,"785948",False)
            b.box([x,1.093,1.891],[.538,.005,.359],IVORY,WASHI)
            chop(b,[x,1.098,2.013],WALNUT)
        for x in np.arange(-w*.5+.863,w*.5,.982):condiments(b,[x,1.091,1.609])


def eatrow(b,x,z,n=3,step=1.693,w=1.627,d=.818,c="bc8759",cloth=None,seat="8a6b5b",frame=DARK,service=True,angle=0):
    with b.at([x,0,z],angle):
        for j in range(n):
            z0=(j-(n-1)*.5)*step
            pedestal(b,[0,0,z0],w,d,c,cloth=cloth)
            for s in TWO:
                for x1 in ([-.361,.361] if w>1.21 else [0]):
                    with b.at([x1,0,z0+(d*.5+.25)*s],0 if s==1 else pi):
                        stool(b,O,.406,.423,.432,frame,seat)
            if service:
                condiments(b,[-w/2+.184,.756,z0])
                menu(b,[-w/2+.189,.756,z0-.152])
            if j==1 and n>2:small_vase(b,[w/2-.144,.755,z0],.047,"a18862",.158)


def diner(b,p,w,d,c="a97558",h=.746,seat="aa704a",cloth=None):
    with b.at(p):
        pedestal(b,O,w,d,c,h,cloth=cloth)
        for s in TWO:
            for j in range(max(1,int(w/.644))):
                with b.at([(j-(int(w/.644)-1)*.5)*.65,0,s*(d/2+.238)],0 if s>0 else pi):
                    stool(b,O,c=DARK,seat=seat)
