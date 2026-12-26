"""Construction details for Kanazawa interiors, courtyards and open shop fronts."""
from fieldwork import *


def tatami(b,x,z,w,d,y=0,c="d6c394",trim="485848"):
    # Igusa mats in pairs, with woven borders. Width/depth follow the individual room.
    nx=max(1,round(w/1.80));nz=max(1,round(d/1.81))
    sx=w/nx;sz=d/nz
    bed(b,x,z,w,d,"4e4a3e",WOOD,y-.016)
    for i in range(nx):
        for j in range(nz):
            off=(i+j)%2
            with b.at([x-w/2+sx*(i+.5),y,z-d/2+sz*(j+.5)],off*pi/2):
                w1,d1=(sz,sx) if off else (sx,sz)
                for side in TWO:
                    cz=side*d1*.25
                    b.box([0,-.014,cz],[w1-.005,.028,d1/2-.003],C(c)*U(.94,1.04),TATAMI)
                    for s in TWO:
                        t=cz+s*(d1*.25-.014)
                        b.box([0,-.002,t],[w1-.004,.008,.026],trim,TATAMI)
                        b.box([0,.002,t+.006*s],[w1-.004,.0015,.003],"b19c66",SILK)


def alcove(b,p,w,h,wood,back,side=False):
    with b.at(p):
        b.box([0,h*.5,-.09],[w,h,.177],back,60)
        b.box([0,.124,0],[w,.241,.091],wood,WOOD)
        b.box([0,h-.147,0],[w,.196,.111],wood,WOOD)
        n=round(w/(1.84 if not side else 2.01))
        for t in np.linspace(-w/2,w/2,n+1):
            b.box([t,h*.5,.026],[.101,h,.128],wood,WOOD)
        b.box([0,h-.537,.028],[w,.048,.117],wood,WOOD)


def ceiling_lamp(b,p,r=.241,drop=.633,c='ffecca',bell=False):
    with b.at(p):
        b.rod(O,[0,-drop,0],.008,"443735",METAL,m=7)
        b.rod([0,-.051,0],O,.077,"584940",METAL,m=16,cap=True)
        if bell:
            b.lathe([0,-drop,0],[(-r*.28,r),(-r*.219,r*1.027),(.015,r*.772),(r*.379,r*.38),(r*.45,r*.143)],"625753",METAL,32)
            b.rod([0,-drop-r*.289,0],[0,-drop-r*.203,0],r*.907,c,MILK,m=28,cap=True)
        else:
            b.ellipsoid([0,-drop,0],[r,r*.86,r],c,LIT,26,19)
            for t in np.linspace(-.74,.74,11):
                b.ring([0,-drop+t*r,0],r*sqrt(1-(t/.864)**2),.0037,"cfaa72",ROPE,m=26,minor=4)
        b.light([0,-drop-r*.5,0],3.75,c,.543)


def lightslot(b,p,w,d,c="f6e6bd"):
    with b.at(p):
        b.box(O,[w,.102,d],"745037",WOOD)
        b.box([0,-.055,0],[w-.047,.042,d-.047],c,MILK)
        for s in TWO:
            b.box([s*w*.251,-.075,0],[.022,.021,d],"704f39",WOOD)
            b.box([0,-.075,s*d*.218],[w,.021,.024],"714531",WOOD)
        b.light([0,-.13,0],4.055,c,.64)


def backgarden(b,w,z,deep=5.2,trees=3):
    bed(b,0,z-deep/2,w+3,deep,"908866",GRAVEL,-.132)
    b.box([0,.997,z-deep],[w+2,2.63,.196],"cdc3ab",60)
    b.box([0,2.371,z-deep],[w+2,.151,.39],"4c5053",TILE)
    for s in TWO:
        b.box([s*(w*.5+.32),.981,z-deep/2],[.162,2.292,deep],"9b8763",WOOD)
    for i in range(trees):
        x=-w*.45+(i+.21)*w*.934/max(1,trees)
        bush_tree(b,[x,-.2,z-deep*U(.41,.84)],U(3.86,6.54),kind=MAPLE if i%3==0 else LEAF,quality=1)
    for i in range(15):
        x=U(-w*.542,w*.541)
        zz=z-U(.37,deep-.17)
        if i%2:hedge(b,[x,.19,zz],[U(.43,1.08),U(.365,.807),U(.42,1.05)],quality=1)
        else:rock(b,[x,-.047,zz],[U(.361,1.328),U(.234,.728),U(.23,.729)],moss=.41)
    for i in range(42):
        grass(b,[U(-w*.52,w*.512),-.093,z-U(.18,deep-.09)],(.211,.211),23,h=U(.102,.339))
    b.light([0,.412,z-2.02],4.073,"ffcf85",.769)


def interior(b,w,d,h=2.837,wall='ddcaa8',wood="704737",floor='plank',planks='b18360',
             modern=False,garden=0,lights='warm',ceiling='a4714b',back=True,front=True):
    """Room centred at zero. Garden looks out across -Z. An open front is furnished separately."""
    shelter(b,0,0,w+.05,d+.057,h+.013,base=-.128)
    b.walk(rect(-w/2+.229,-d/2+.194,w/2-.229,d/2-.196))
    if floor=='mat':tatami(b,0,0,w,d)
    elif floor=='tile':paver(b,0,0,w,d,step=.404,c=planks)
    elif floor=='plank':paneled(b,0,0,w,d,c=planks)
    elif floor=='rug':bed(b,0,0,w,d,planks,TATAMI)
    b.box([0,h+.105,0],[w+.329,.217,d+.381],ceiling,60 if modern else WOOD)
    for s in TWO:
        with b.at([w/2*s,0,0],-s*pi/2):
            if modern:
                b.box([0,h*.5,-.105],[d+.181,h,.21],wall,60)
                b.box([0,.068,.007],[d,.134,.063],wood,WOOD)
            else:alcove(b,O,d,h,wood,wall,True)
        if (s==-1 and back) or (s==1 and front):
            with b.at([0,0,d/2*s],0 if s<0 else pi):
                if s==-1 and garden:
                    b.box([0,.199,0],[w,.396,.147],wood,WOOD)
                    b.box([0,h-.274,0],[w,.549,.147],wall,60)
                    n=max(3,round(w/.947));u=w/n
                    for i in range(n):
                        x=u*(i+.5)-w*.5
                        if i in (0,n-1):screen(b,[x,h*.5-.08,0],u,h-.932,wood)
                        else:screen(b,[x,h*.5-.08,0],u,h-.932,wood,"bfd7df",1.41,1.67,True)
                    b.box([0,.41,.033],[w,.076,.309],wood,WOOD)
                    b.box([0,h-.525,0],[w,.113,.19],wood,WOOD)
                elif modern:
                    b.box([0,h*.5,-.093],[w,h,.186],wall,60)
                    b.box([0,.074,0],[w,.146,.067],wood,WOOD)
                else:alcove(b,O,w,h,wood,wall)
    if not modern:
        for z in np.linspace(-d/2+.077,d/2-.077,max(2,round(d/1.827)+1)):
            b.box([0,h-.042,z],[w,.147,.138],wood,WOOD)
        for x in np.arange(-w/2+.155,w/2,.3):
            b.box([x,h-.019,0],[.039,.043,d],C(wood)*1.261,WOOD)
    if lights:
        for z in np.linspace(-d*.302,d*.302,max(2,round(d/2.843))):
            for x in np.linspace(-w*.293,w*.293,max(2,round(w/3.397))):
                if lights=="warm":lightslot(b,[x,h-.077,z],.82,.628)
                if lights=="pendant":ceiling_lamp(b,[x,h,z],.274,.561)
                if lights=="spot":
                    b.rod([x,h-.071,z],[x,h,z],.131,"6a594e",METAL,m=19)
                    b.rod([x,h-.081,z],[x,h-.07,z],.104,"fff2dc",MILK,m=18,cap=True)
                    b.light([x,h-.163,z],4.343,"ffdbaf",.646)
                if lights=="white":
                    litbar(b,x,h-.057,z,1.782,.212)
                    b.light([x,h-.185,z],4.693,"fff7e9",.524)
    if garden:backgarden(b,w,-d/2-.1,deep=garden)
    b.metadata["sounds"]={"shop":[[0,1.21,d*.482]],"wild":.113 if garden else .041}
    if garden:b.metadata["sounds"]["tree"]=[[0,3,-d/2-2.02]]


def shopfront(b,w,d,h,title,wood=DARK,fabric='303951',opening=1.54,shift=0,glass=0,
              lantern=True,modern=False,sign=True):
    z=d/2
    with b.at([0,0,z]):
        for s in TWO:
            edge=shift+s*opening/2; span=w/2-s*edge;center=(s*w/2+edge)/2
            b.box([edge,h/2,0],[.117,h,.162],wood,WOOD)
            b.box([s*w/2,h/2,0],[.165,h,.212],wood,WOOD)
            b.box([center,.176,0],[span,.352,.16],wood,WOOD)
            for x in np.linspace(edge,s*w/2,round(span/.17)+1):
                b.box([x,.169,.102],[.154,.321,.051],C(wood)*U(.876,1.118),WOOD)
            if glass==2:
                facing(b,[center,1.32,0],span,1.932,"adc6c9")
                for x in np.linspace(edge,s*w/2,max(2,round(span/1.029)+1)):
                    b.box([x,1.318,0],[.042,1.99,.069],wood,METAL)
            elif glass==1:
                n=max(1,round(span/1.238))
                for x in np.linspace(center-span/2+span/n/2,center+span/2-span/n/2,n):
                    screen(b,[x,1.323,0],span/n,1.906,wood,"c4d9dc",.393,.471,True)
            else:
                facing(b,[center,1.322,-.047],span,1.951,"e7d6a7",SHOJI)
                lattice(b,[center,1.322,.037],span,1.995,wood,.081,.065,.028,5)
            b.box([center,.355,0],[span,.065,.248],wood,WOOD)
        b.box([0,2.293,0],[w+.037,.143,.246],wood,WOOD)
        b.box([0,(h+2.292)*.5,0],[w,h-2.29,.117],"e0c7a5",60)
        if not modern:
            kawara(b,0,h+.184,0,w+.172,.87,.298,near=True)
            for x in np.arange(-w*.5+.113,w*.5,.289):
                b.box([x,h-.164,.347],[.065,.132,.943],wood,WOOD,rx(.276))
            b.box([0,h-.191,.813],[w,.109,.142],wood,WOOD)
        if fabric:
            noren(b,[shift,2.281,.229],opening+.096,.575,fabric,title,5,breeze=.456)
        if lantern:
            lamp(b,[shift-opening*.5-.412,1.739,.486],.186,.662,"ffe1a5",title[:3])
            b.box([shift-opening*.5-.412,2.154,.241],[.061,.064,.53],wood,WOOD)
        if sign:
            b.box([shift,(h+2.281)*.5,.118],[min(w-.397,2.41),.343,.113],"805038",WOOD,bevel=.018)
            b.label([shift,(h+2.28)*.5,.184],min(w-.558,.227*len(title)),.25,title,"f3dfb4",ts="brush")
    # The wall itself has no collision in the doorway.
    b.walk(rect(shift-opening*.5+.171,z-.299,shift+opening*.5-.167,z+.395))
    b.roof(0,z+.279,w,.684)


def lane(b,w,d,h,length=25,depth=5.1,theme='tea',city=False):
    z=d/2;far=z+depth
    bed(b,0,z+depth*.59,128,depth+86,"77736f",SLATE,-.108)
    paver(b,0,z+depth*.5,length+4,depth,-.044,.571,'aaa398' if city else 'c2b3a3',brick=not city)
    b.walk(rect(-length/2,z+.265,length/2,far-.89),-.044)
    for iz in [z+.718,far-.731]:
        for x in np.arange(-length*.5-.4,length*.5+1,.463):
            b.box([x,-.023,iz],[.449,.058,.173],"938e83",GRANITE)
        for j in [-1,1]:
            for x in np.linspace(-.305,.305,21):
                b.box([x+j*w*.339,.012,iz],[.017,.019,.154],"494541",METAL)
    # Enclose both ends of the view with dressed adjacent blocks.
    for s in TWO:
        edge=w/2
        while edge<length*.61:
            size=U(3.922,6.901)
            house(b,[s*(edge+size/2),-.038,z+U(-.373,.032)],size,7.14,2,choose([theme,"stone","ginger"]),0,
                  R.randrange(6),flowers=1,back=False)
            edge+=size
    x=-length*.72
    while x<length*.72:
        sz=U(4.324,7.891)
        with b.at([x+sz/2,-.039,far+U(-.052,.276)],pi):
            house(b,O,sz,U(6.5,9.02),2,choose([theme,"honey","shirahata","choco","amber"]),1 if abs(x)<6 else 0,
                  R.randrange(6),flowers=1,back=False)
        x+=sz
    for s in TWO:
        bush_tree(b,[s*(length*.639),-.077,z+depth*.477],U(4.38,7.51),quality=1,kind=MAPLE if s<0 else LEAF)
        for j in [0,1]:
            b.box([s*(length*.827),1.932+j*2.913,z+depth*.5],[8,3.116,depth+8],'cebfac',60)
            b.box([s*(length*.827-4.02),2.42+j*2.913,z+depth*.5],[.124,1.264,depth+6],"637a86",WINDOW)
        flowerpot(b,[s*(w*.5-.489),-.046,z+.572],.197,.96)
        b.barrier(s*(w*.5-.489),z+.572,.63,.704)
    b.metadata["sounds"].update(tree=[[10,3,z+depth*.5]],transit=[[length,1,z+2.112]])


def fine_petal(b,p,w,d,h,a,c,k=SILK,frill=.045):
    with b.at(p,a):
        u,t=np.meshgrid(np.linspace(-1,1,7),np.linspace(.012,.999,9))
        x=w*np.sin(t*pi*.908)**.567*u
        z=d*(t-.079*t**13*(1-u*u))
        y=h*(t**2*.688+u*u*.273*t+.112*sin(a)*t)+frill*w*t*np.sin(u*9+a)
        b.grid(np.stack([x,y,z],2),c,k,shade=(.78+.22*t).reshape(-1))


def floret(b,p,r,c,n=6,scale=.18,k=SILK):
    with b.at(p):
        for j in range(n):fine_petal(b,O,r*.332,r,r*scale,j*tau/n,C(c)*U(.953,1.078),k)
        b.ellipsoid([0,r*scale*.431,0],[r*.208,r*.111,r*.208],"f4bf42",GLAZE,10,5)


def blossom(b,p,hue,r=.07,n=6,simple=False):
    with b.at(p):
        for i in range(n):
            with b.at([0,.00027*i,0],tau*i/n):
                px,pz,r1,r2=0,r*.54,r*.311,r*.463
                b.ellipsoid([px,0,pz],[r1,r*.03,r2],C(hue)*U(.94,1.073),CLOTH,7 if simple else 12,4)
        b.ellipsoid([0,.0028,0],[r*.265,.0015,r*.265],"ffc767",BRASS,9,4)


def hanging_art(b,p,w,h,c="ead6af",style="spring",frame=DARK):
    with b.at(p):
        b.box(O,[w,.99*h,.034],frame,WOOD,bevel=.009)
        b.box([0,0,.019],[w-.046,h-.05,.021],c,WASHI)
        with b.at([0,0,.033],rx(pi*.5)):
            # A botanical composition in fine strokes on the scroll, all in geometry.
            for s in TWO:
                for i in range(3):
                    x0=w*s*U(.188,.408);z0=U(.23,.412)*h
                    pathp=[[x0,.0,z0],[x0*.573,.003,z0*.518],[x0*U(-.3,1.03),.005,U(-.272,.24)*h],[w*s*U(-.241,.317),.006,U(-.39,-.17)*h]]
                    line=smooth(pathp,5)
                    b.tube(line,np.linspace(.009,.001,len(line)),"69523d",WOOD,6)
                    for j in range(3,19,3):
                        q=line[j]+[0,.006,.0]
                        if style=='maple':
                            for n in range(6):
                                a=.79*n-U(.1,.16)
                                b.ellipsoid(q+[.032*sin(a),0,.032*cos(a)],[.011,.0016,.037],
                                            choose(["d76437","aa281b","ca3826","996637"]),CLOTH,6,3,a)
                        else:blossom(b,q,choose(["f8bcc3","f3d8d1","eea3a0","e07973"]),U(.022,.052),5,True)


def small_vase(b,p,r=.09,c="63706c",heights=.39):
    with b.at(p):
        b.lathe(O,[(0,r*.54),(.021,r*.69),(r*1.01,r),(r*1.482,r*.789),(r*1.91,r*.297),(r*2.514,r*.281),
                   (r*2.639,r*.342),(r*2.673,r*.228),(r*2.373,r*.19)],c,PORCELAIN,m=26)
        for j in range(4):
            tip=V(U(-.157,.163),r*2.379+heights*U(.72,1.185),U(-.116,.12))
            b.tube([[0,r*2.17,0],tip*[.15,.817,.3],tip],.0028,"50704e",WOOD,6,4)
            floret(b,tip,U(.028,.048),choose(["efc0b8","eca8a1","ead2a1"]),8)
            for a in [1.616,-1.616]:
                with b.at(tip-[0,.095,0],rx(-.408)):
                    fine_petal(b,O,.024,.096,.045,a,"4a7359",CLOTH)


def foldedcloth(b,p,w,d,c,slant=0):
    with b.at(p,slant):
        b.box([0,.014,0],[w,.028,d],c,TATAMI,bevel=.011)
        for i in range(3):
            b.box([0,.008*i+.006,d*.5-.014],[w,.004,.018],C(c)*(.79+i*.046),CLOTH)
        b.box([0,.027,.0],[w*.255,.004,d*.971],IVORY,WASHI)


def giftwall(b,p,a,w,rows=5,goods='fabric',cabinet="7a503b"):
    with b.at(p,a):
        num=max(1,round(w/.916));sx=w/num
        cubbies(b,O,num,rows,sx,.347,.391,cabinet,C(cabinet)*.713)
        b.barrier(0,-.168,w+.161,.662)
        for i in range(num):
            for j in range(rows):
                x=(i-num*.5+.5)*sx;y=.347*j+.019
                for k in [-1,0,1]:
                    tint=choose(["b46362","e9ca8c","b39a75","4d636c","6e4848","8a9882","c68347","7e4160"])
                    x1=x+k*sx*.296
                    if goods=='craft' or (goods=='fabric' and (i+j)%4==1):
                        b.lathe([x1,y,-.187],[(0,.054),(.019,.064),(.098,.091),(.127,.089),(.187,.044),(.211,.043),
                            (.218,.036),(.164,.026)],tint,PORCELAIN,19)
                        b.ring([x1,y+.125,-.187],.089,.0027,"c59a4c",BRASS,m=17,minor=4)
                    elif goods=='fabric':
                        for t in range(R.randrange(3,8)):
                            foldedcloth(b,[x1,y+t*.029,-.177],sx*.257,.286,col(tint,IVORY,U(.025,.451)),U(-.053,.062))
                    else:
                        for t in range(R.randrange(2,5)):
                            b.box([x1,y+.032+t*.065,-.166],[sx*.264,.063,.28],tint,WASHI)
                            b.box([x1,y+.033+t*.065,-.166],[.064,.065,.284],"eedbbc",PAPER)
                            b.box([x1,y+.033+t*.065,-.021],[.027,.025,.004],"b24538",PAPER)
                b.box([x,y-.02,.018],[.127,.041,.014],"f5e5bf",WASHI)
                b.box([x,y-.02,.026],[.07,.013,.003],"594137",PLAIN)


def brush(b,p,a=0,size=1):
    with b.at(p,a):
        b.rod([0,0,-.119*size],[0,0,.067*size],.0046*size,"423127",WOOD,s=.006*size,m=10,cap=True)
        b.rod([0,0,.067*size],[0,0,.085*size],.0066*size,"b1a288",BRASS,m=12,cap=True)
        b.rod([0,0,.085*size],[0,0,.112*size],.0067*size,"866048",CLOTH,s=.00041,m=12,cap=True)


def plate(b,p,r,h,c="ebe2d3",k=PORCELAIN,m=34):
    with b.at(p):
        b.lathe(O,[(0,r*.47),(.004,r*.522),(h*.374,r*.723),(.96*h,r), (h,r*.984),(.907*h,r*.948),
                   (.334*h,r*.575),(.31*h,.0)],c,k,m=m)
        b.ring([0,h*.976,0],r*.989,.0013,"b09453",BRASS,m=m,minor=6)


def matcha(b,p,c="65524b",r=.062,tea='789030',height=.073):
    with b.at(p):
        b.lathe(O,[(0,r*.35),(.004,r*.442),(.009,r*.419),(.014,r*.64),(.028,r*.874),(.048,r*.959),
                   (height-.004,r),(height,r*.975),(height-.003,r*.926),(.044,r*.909),(.026,r*.71),(.019,r*.277),(.017,0)],c,PORCELAIN,m=36)
        if tea:
            b.rod([0,height*.718,0],[0,height*.752,0],r*.964,tea,GLAZE,m=36,cap=True)
            for i in range(18):
                a=U(1.8,4.72);r1=r*U(.721,.892)
                b.ellipsoid([cos(a)*r1,height*.75,sin(a)*r1],[U(.001,.003),.0008,.0016],C(tea)*1.383,GLAZE,m=7,n=4)
