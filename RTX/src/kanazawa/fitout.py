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


def round_stool(b,p,h=.45,r=.17,c=WALNUT,hit=True,pad=None):
    with b.at(p):
        b.lathe(O,[(h-.048,0),(h-.048,.917*r),(h-.041,.981*r),(h-.022,r),
                   (h-.009,.991*r),(h-.002,.942*r),(h,.797*r),(h,0)],c,WOOD,m=36)
        if pad:
            b.lathe(O,[(h-.001,.84*r),(h+.006,.915*r),(h+.024,.892*r),
                       (h+.032,.816*r),(h+.036,0)],pad,SILK,32)
            b.ring([0,h+.016,0],r*.912,.0027,C(pad)*.78,SILK,32,6)
        for j in range(4):
            with b.at(O,j*pi*.5+pi*.25):
                b.beam([0,.009,.949*r],[0,h-.033,.621*r],.037,.038,c,WOOD,bevel=.005)
                b.rod([0,.001,r*.949],[0,.012,r*.949],.022,"41372f",PLAIN,m=14,cap=True)
                b.beam([0,h-.078,.655*r],[.655*r,h-.078,0],.026,.051,C(c)*.87,WOOD,up=Y,bevel=.003)
                b.rod([0,h*.386,r*.816],[r*.816,h*.386,0],.011,C(c)*.9,WOOD,m=14)
        if hit:b.barrier(0,0,2*r+.105,2*r+.105)


def wall_details(b,w,d,h,modern=False):
    """Small fittings on the side walls. Stay clear of storefronts and garden windows."""
    for s in TWO:
        with b.at([s*w/2,0,0],-s*pi/2):
            trim="b4a697" if modern else "69442e"
            if modern:
                b.box([0,h-.045,.023],[d,.091,.052],trim,METAL,bevel=.005)
            else:
                b.box([0,.841,.028],[d,.052,.063],trim,WOOD,bevel=.007)
            for x,y in [(-.223*d,.328),(.316*d,.328),(.428*d,1.263)]:
                b.box([x,y,.011],[.08,.127,.022],"e1d8c4",PLAIN,bevel=.005)
                for side in TWO:
                    b.box([x,y+side*.025,.023],[.053,.034,.008],"bab2a1",PLAIN,bevel=.003)
                    if y<1:
                        for t in TWO:b.box([x+t*.009,y+side*.025,.028],[.003,.012,.002],"46403b",PLAIN)
            if modern:
                with b.at([.344*d,h-.309,.031]):
                    b.box(O,[.641,.251,.053],"c5bfb1",METAL,bevel=.009)
                    b.box([0,0,.029],[.602,.214,.011],"4a4441",METAL)
                    for y in np.linspace(-.09,.09,8):
                        b.box([0,y,.041],[.596,.011,.022],"c9c6b9",METAL,rx(.338),bevel=.002)
                    b.rod([.446,-.006,-.024],[.446,-.006,.029],.046,"ddd2c4",PLAIN,m=24,cap=True)
                    b.ellipsoid([.446,-.006,.029],[.032,.032,.021],"c74a36",GLAZE,m=16,n=6)
            else:
                for j in range(3):
                    x=(-.354+j*.025)*d
                    b.box([x,1.72,.021],[.053,.1,.047],trim,WOOD,bevel=.007)
                    b.tube([[x,1.72,.036],[x,1.709,.09],[x,1.723,.119],[x,1.766,.119]],
                           .0074,"ac9059",BRASS,9,3,cap=True)


def shop_props(b,p,style="traditional",text="本日のおすすめ",sign=True,umbrellas=True,board_x=1.363):
    """Local front faces +Z. Keep the passage open between board and umbrella crock."""
    with b.at(p):
        modern=style=="modern"
        wood="554940" if modern else WALNUT
        b.box([0,.006,0],[1.19,.012,.611],"685749" if modern else "947759",CLOTH,bevel=.005)
        for z in np.linspace(-.269,.269,22):
            b.box([0,.013,z],[1.133,.003,.008],"83715d" if modern else "af9266",CLOTH)
        if sign:
            with b.at([board_x,0,.063],-.152):
                for s in TWO:
                    with b.at([0,.497,s*.118],rx(-s*.237)):
                        b.box(O,[.489,.834,.042],wood,WOOD,bevel=.009)
                        b.box([0,0,s*.024],[.436,.77,.013],"384443",SLATE,bevel=.005)
                        for t in TWO:b.box([t*.254,.008,0],[.048,1.032,.064],wood,WOOD,bevel=.007)
                        if s<0:continue
                        b.label([0,.24,.034],.366,.188,text,"fcf1cf",ts="serif")
                        for j in range(5):
                            b.box([-.052,.029-j*.071,.033],[.19+.043*sin(4*j),.007,.003],"e5cda3",PAPER)
                            b.box([.117,.029-j*.071,.033],[.066,.006,.003],"e2a583",PAPER)
                b.rod([-.297,.992,0],[.297,.992,0],.017,"b99462",BRASS,m=24,cap=True)
                b.barrier(0,0,.695,.636)
        if umbrellas:
            with b.at([-1.212,0,0]):
                b.lathe(O,[(.001,.117),(.036,.142),(.278,.126),(.396,.147),(.414,.147),(.414,.136),
                           (.399,.133),(.054,.121),(.052,0)],"444545" if modern else "726350",PORCELAIN,32)
                for j,tint in enumerate(["2d4054","9c4742","b7ae8b"]):
                    with b.at([(j-1)*.043,.054,.021*(-1)**j],rz((1-j)*.152)@rx(.085*(-1)**j)):
                        h=.681+j*.052
                        b.rod(O,[0,h,0],.006,"969089",METAL,m=12)
                        b.lathe(O,[(.059,.007),(.397,.03),(.432,.041),(.545,.028),(h-.062,.045),(h-.06,.008)],
                                tint,CLOTH,24)
                        for i in range(8):
                            a=i*pi/4
                            b.beam([.026*cos(a),.546,.026*sin(a)],[.046*cos(a),h-.063,.046*sin(a)],
                                   .003,.005,C(tint)*.77,CLOTH)
                        b.tube([[0,h-.02,0],[0,h+.07,0],[.035,h+.103,0],[.077,h+.074,0],[.077,h+.046,0]],
                               .012,wood,WOOD,m=12,fac=4,cap=True)
                b.barrier(.048,0,.592,.46)


def register(b,p,modern=False):
    with b.at(p):
        body="423e38" if modern else "c5bba7"
        b.box([0,.041,0],[.364,.082,.293],body,METAL,bevel=.013)
        b.box([0,.039,-.144],[.336,.052,.017],"4b4440",METAL,bevel=.006)
        b.box([0,.046,-.156],[.168,.009,.012],"b3a998",METAL,bevel=.004)
        b.rod([0,.084,.026],[0,.312,.026],.032,body,METAL,m=24)
        for s in TWO:
            with b.at([0,.282,.026+s*.067],rx(-s*.251) if s>0 else rot(pi)@rx(-.251)):
                w,h=(.236,.126) if s==1 else (.361,.227)
                b.box(O,[w,h,.031],body,PLAIN,bevel=.009)
                b.box([0,0,.016],[w-.023,h-.023,.004],"253234",GLAZE,bevel=.002)
                for j in range(3):
                    b.box([-.042,h*(.237-.215*j),.019],[w*(.354+.067*j),.005,.001],"8fbeb2",PLAIN)
                    b.box([w*.311,h*(.237-.215*j),.019],[w*.136,.006,.001],"d0b987",PLAIN)
        with b.at([.293,.038,.032],rx(-.251)):
            b.box(O,[.121,.067,.192],body,PLAIN,bevel=.012)
            b.box([0,.034,-.044],[.094,.005,.066],"2a494a",GLAZE,bevel=.002)
            for i in range(12):
                b.box([.029*(i%3-1),.036,.016+.02*(i//3)],[.022,.009,.016],
                      "5a8b77" if i==11 else "554d45",PLAIN,bevel=.003)
        b.box([-.256,.059,0],[.118,.118,.176],body,PLAIN,bevel=.009)
        b.box([-.256,.119,0],[.087,.003,.018],"372f2a",PLAIN)
        b.box([-.256,.159,.019],[.077,.091,.002],IVORY,PAPER,rx(.447))


def cash_counter(b,p,w,d,h=.95,modern=False):
    with b.at(p):
        wood="796558" if modern else "75442a"
        rectall(b,0,0,w-.076,d-.044,.023,h-.049,wood,WOOD,.014)
        b.box([0,.042,0],[w-.127,.084,d-.099],"493226",WOOD,bevel=.008)
        over(b,[0,h,0],w,d,"c3b29a" if modern else PINE,WOOD,.053,.012)
        for x in np.linspace(-w/2+.077,w/2-.077,max(3,int(w/.094))):
            b.box([x,h*.47,d/2-.014],[.044,h-.168,.031],C(wood)*(1.134+.05*cos(x*23)),WOOD,bevel=.005)
        for x in (-w*.235,w*.235):
            for y in (.326,.688):
                b.box([x,h*y,-d/2+.016],[w*.439,h*.327,.028],C(wood)*.91,WOOD,bevel=.005)
                b.rod([x-.073,h*y+.075,-d/2-.017],[x+.073,h*y+.075,-d/2-.017],.008,"c1a16e",BRASS,m=12)
        register(b,[-.114*w,h,-.048],modern)
        b.lathe([.297*w,h,.171],[(0,.089),(.019,.116),(.022,.114),(.012,.093),(.008,0)],
                "455642",GLAZE,32,scale=(1,.68))
        with b.at([.328*w,h,-.136]):
            b.box([0,.008,0],[.189,.016,.116],"d3e4e0",GLASS,bevel=.004)
            b.box([0,.132,0],[.18,.254,.008],"deedea",GLASS,rx(-.157),bevel=.003)
            b.box([0,.127,.006],[.164,.222,.003],"eadbbd",WASHI,rx(-.157))
            b.label([0,.122,.011],.148,.085,"お会計","57372a",rx(-.157),ts="serif")
        for j in range(4):
            x=-.391*w
            z=-d*.5-.067-j*.026
            b.box([x,h*.514,z],[.189,.259,.024],C("cca770")*(.917+.026*j),WASHI,bevel=.004)
            b.tube([[x-.052,h*.632,z],[x-.049,h*.739,z],[x,h*.77,z],[x+.049,h*.739,z],
                    [x+.052,h*.632,z]],.0032,"68513b",ROPE,m=6,fac=3)
        b.rod([-.391*w,h*.768,-.151],[-.391*w,h*.768,-d*.5-.173],.008,"9f855f",METAL,m=16,cap=True)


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
    wall_details(b,w,d,h,modern)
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
        trim="95897b" if modern else "634633"
        b.box([shift,.004,0],[opening,.012,.19],trim,METAL,bevel=.004)
        for s in TWO:
            b.box([shift,.011,.043*s],[opening,.004,.012],"51483a",METAL)
            b.box([shift,2.214,.044*s],[opening+.035,.024,.029],trim,METAL,bevel=.003)
            edge=shift+s*opening/2
            for face in TWO:
                with b.at([edge,1.026,.079*face],0 if face>0 else pi):
                    for y in (-.122,.122):
                        b.rod([0,y,0],[0,y,.051],.012,trim,METAL,m=16,cap=True)
                        b.rod([0,y,0],[0,y,.006],.023,trim,BRASS,m=20,cap=True)
                    b.rod([0,-.134,.05],[0,.134,.05],.014,trim,BRASS,m=20,cap=True)
            for y in (.278,1.862):
                b.rod([edge,.0+y,.092],[edge,.116+y,.092],.017,trim,METAL,m=16,cap=True)
        b.box([shift,.014,-.407],[min(opening-.105,1.346),.022,.541],
              "6d6861" if modern else "ad8862",CLOTH,bevel=.007)
        for i in range(15):
            b.box([shift,.026,-.62+.031*i],[min(opening-.16,1.308),.003,.012],
                  "55534d" if modern else "97714b",CLOTH)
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


def storefront_clearance(b,w,d,length,opening,shift=0,pots=1.28,edge=.617):
    """Shield the recessed street façades and projecting planters; leave the actual doorway clear."""
    z=d/2
    for s in TWO:
        end=shift+s*(opening*.5-.073)
        outer=s*(length/2+.05)
        b.barrier((end+outer)*.5,z+.197,abs(outer-end),edge+.037)
        b.barrier(s*(w*.5-.489),z+.602,pots,pots+.202)


def lane(b,w,d,h,length=25,depth=5.1,theme='tea',city=False,planters=None):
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
            # Return faces of the buildings at either end of the lane.
            with b.at([s*(length*.827-4.06),j*2.913,z+depth*.5],-s*pi/2):
                b.box([0,1.924,.031],[depth+7.92,3.111,.106],"a88d73" if j else "705848",60)
                for bay in range(-3,4):
                    with b.at([bay*1.721,0,.094]):
                        b.box([0,1.876,0],[1.374,1.483,.094],"554033",WOOD,bevel=.012)
                        b.box([0,1.886,.051],[1.272,1.361,.039],"7d8a8c" if (bay+j)%3 else "a09f89",WINDOW)
                        for u in range(-3,4):
                            b.box([u*.18,1.881,.082],[.028,1.388,.036],"543c2c",WOOD)
                        b.box([0,1.126,.122],[1.489,.077,.243],"5f4c40",WOOD,bevel=.005)
                b.box([0,2.912,.236],[depth+7.944,.121,.66],"504842",SLATE,rx(.214))
        px=s*(w*.5-.489) if planters is None else planters[int(s>0)]
        flowerpot(b,[px,-.046,z+.572],.197,.96)
        b.barrier(px,z+.572,.63,.704)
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
            # Anchor each blade on the actual bent stem, including in very short bud vases.
            tip[[0,2]]*=min(1.,heights/.204)
            stem=smooth([[0,r*2.274,0],[.0,r*2.717,.0],
                         [tip[0]*.411,r*2.717+(tip[1]-r*2.717)*.621,tip[2]*.393],tip],4)
            b.tube(stem,.0028,"50704e",WOOD,6)
            floret(b,tip,U(.028,.048)*min(1.,heights/.138),choose(["efc0b8","eca8a1","ead2a1"]),8)
            size=min(1.,heights/.183)
            for i,a in enumerate((1.616,-1.616)):
                with b.at(stem[9+i*3],rx(-.408)):
                    fine_petal(b,O,.024*size,.096*size,.045*size,a,"4a7359",CLOTH)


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
                    elif goods in ("confection","castella"):
                        # Lacquer shelving and wrapped retail boxes, including the end faces.
                        # Keep the number of parcels and the surrounding street layout stable.
                        count=R.randrange(2,5)
                        palette=(("98352f","c64a37","eee4ce","e6bf7e","a72626","eccb9c") if goods=="castella"
                                 else ("9d565c","b97c6b","b6b67b","c8a966","ecd8af","679a8e"))
                        box_color=palette[(i+2*j+k)%len(palette)]
                        span=sx*(.238+.008*((i+j+k)%4))
                        for t in range(count):
                            ht=.067+.003*((i+k+j)%4)
                            with b.at([x1,y+ht*(t+.5),-.169+.009*sin(j*2+i+t)],.012*cos(i+j+t)):
                                b.box(O,[span,ht-.003,.288],C(box_color)*(.961+.056*cos(t+j)),WASHI,bevel=.004)
                                b.box([0,.014,0],[span+.003,.005,.292],C(box_color)*.683,PAPER)
                                b.box([.019,0,0],[.061,ht-.001,.294],"efe3c5",WASHI)
                                b.box([.019,0,.149],[.039,.033,.002],"a13528",PAPER)
                                if (j+i+t)%3==0:
                                    b.label([.019,0,.151],.032,.021,"卵" if goods=="castella" else "菓",
                                            "fff6ca",ts="brush")
                        if k==0:
                            b.label([x,y-.02,.029],.111,.024,
                                    ("かすていら" if goods=="castella" else "季節の菓子"),"4b3026",ts="serif")
                    else:
                        for t in range(R.randrange(2,5)):
                            b.box([x1,y+.032+t*.065,-.166],[sx*.264,.063,.28],tint,WASHI)
                            b.box([x1,y+.033+t*.065,-.166],[.064,.065,.284],"eedbbc",PAPER)
                            b.box([x1,y+.033+t*.065,-.021],[.027,.025,.004],"b24538",PAPER)
                b.box([x,y-.02,.018],[.127,.041,.014],"f5e5bf",WASHI)
                if goods not in ("confection","castella"):
                    b.box([x,y-.02,.026],[.07,.013,.003],"594137",PLAIN)


def brush_tool(b,p,length=.19,tip_color="4d392d",rest=False):
    with b.at(p):
        s=length/.19
        if rest:
            b.box([0,.006*s,-.001],[.058*s,.012*s,.023*s],"75928d",PORCELAIN,bevel=.004*s)
            for x in (-.021,.021):
                b.ellipsoid([x*s,.011*s,-.001],[.008*s,.007*s,.011*s],"85a09a",PORCELAIN,16,6)
        with b.at([0,(.017 if rest else .006)*s,0],rx(pi*.5)):
            b.lathe(O,[(s*y,s*r) for y,r in [(-.095,0),(-.095,.003),(-.093,.0044),(-.077,.0042),
                                              (-.064,.0051),(-.061,.0046),(-.007,.0051),(-.003,.0056),
                                              (.001,.005),(.045,.0057),(.06,.0053)]],"aa7139",WOOD,24)
            for i,y in enumerate([-.079,-.064,-.004,.039,.045]):
                b.ring([0,s*y,0],s*(.0046 if i<2 else .00545),s*.00072,"674120",WOOD,22,4)
            b.rod([0,.047*s,0],[0,.065*s,0],.00591*s,"c79f67",BRASS,m=24,cap=True)
            for y in (.048,.052,.064):b.ring([0,y*s,0],s*.00593,s*.00064,"76512e",BRASS,24,5)
            shape=[(.065,.0053),(.069,.0058),(.078,.00447),(.084,.00324),(.092,.0012),(.095,.00021)]
            pigment=[col("e2c9a4",tip_color,t) for t in (.119,.172,.415,.796,.956,1)]
            b.lathe(O,[(y*s,r*s) for y,r in shape],np.repeat(pigment,25,axis=0),CLOTH,24)


def brush(b,p,a=0,size=1):
    with b.at(p,a):
        brush_tool(b,[0,-.006*size,0],.219*size)


def plate(b,p,r,h,c="ebe2d3",k=PORCELAIN,m=34):
    with b.at(p):
        m=max(32,m)
        b.lathe(O,[(.001,0),(0,r*.437),(.001,r*.504),(h*.197,r*.52),(h*.297,r*.678),
                   (h*.559,r*.861),(h*.916,r*.998),(h,r),(.99*h,r*.976),(.876*h,r*.93),
                   (.474*h,r*.778),(.339*h,r*.575),(.31*h,.0)],c,k,m=m)
        b.ring([0,h*.963,0],r*.989,.00113,"b09453",BRASS,m=m,minor=6)


def matcha(b,p,c="65524b",r=.062,tea='789030',height=.073):
    with b.at(p):
        b.lathe(O,[(0,r*.35),(.004,r*.442),(.009,r*.419),(.014,r*.64),(.028,r*.874),(.048,r*.959),
                   (height-.004,r),(height,r*.975),(height-.003,r*.926),(.044,r*.909),(.026,r*.71),(.019,r*.277),(.017,0)],c,PORCELAIN,m=36)
        if tea:
            b.rod([0,height*.718,0],[0,height*.752,0],r*.964,tea,GLAZE,m=36,cap=True)
            for i in range(18):
                a=U(1.8,4.72);r1=r*U(.721,.892)
                b.ellipsoid([cos(a)*r1,height*.75,sin(a)*r1],[U(.001,.003),.0008,.0016],C(tea)*1.383,GLAZE,m=7,n=4)
