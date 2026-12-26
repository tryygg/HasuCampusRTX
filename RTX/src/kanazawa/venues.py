"""Three visits from 104 #37. The skating floor is the local zero on level two."""
from fieldwork import *


def perforated(b,x,y,z,w,h,n,c):
    # Build actual cellular girders, including the rear web, cutouts and welded collars.
    with b.at([x,y,z],pi/2):
        for side in TWO:
            b.box([0,side*h*.5,0],[w,.035,.342],c,METAL)
            b.box([0,side*(h*.5-.028),.003],[w,.045,.103],C(c)*.87,METAL)
        step=w/n; r=h*.304
        a=np.linspace(0,tau,41);u=np.cos(a);v=np.sin(a)
        inner=np.stack([r*u,r*v,np.zeros_like(u)],-1)
        outer=inner/np.maximum(np.abs(u*r/(step*.5)),np.abs(v*r/(h*.5)))[:,None]
        # corners on both rails
        for j in range(n):
            with b.at([-w/2+(j+.5)*step,0,0]):
                for sign in TWO:
                    b.grid([outer+[0,0,sign*.023],inner+[0,0,sign*.023]],c,METAL,
                           n=np.broadcast_to(Z*sign,(2,len(u),3)))
                b.grid([inner-[0,0,.025],inner+[0,0,.025]],"538787",METAL)
                b.rod([0,0,-.026],[0,0,.026],r*.928,"b4c6c3",METAL,m=36,cap=True)
                for sign in TWO:
                    b.ring([0,0,.032*sign],r*.984,.017,"628f8a",METAL,32,5,rx(pi/2))
                    b.rod([0,-r*.93,.032*sign],[0,r*.93,.032*sign],.007,"859692",METAL,m=6)


def rink_board(b,p,w,angle,glass=True,back=True):
    with b.at(p,angle):
        b.box([0,.575,0],[w,1.149,.102],"fbfbfa",86)
        b.box([0,.087,.055],[w,.174,.023],"dcbc34",METAL)
        b.box([0,1.136,0],[w,.054,.211],"e5b52b",GLAZE,bevel=.009)
        if back:
            b.box([0,.237,-.069],[w,.46,.042],"df8737",METAL)
            b.box([0,.493,-.072],[w,.053,.061],"79756b",METAL)
            b.box([0,.035,-.074],[w,.057,.059],"635c52",METAL)
        for t in TWO:
            b.box([t*w*.493,.59,-.072],[.045,1.15,.075],"969992",METAL)
            for h in [.293,.872]:
                b.rod([t*w*.465,h,.049],[t*w*.465,h,.056],.012,"bdbbad",METAL,m=7,cap=True)
        if glass:
            facing(b,[0,1.94,.003],w,1.589,'d5efea')
            b.box([0,2.737,.001],[w,.033,.06],"919894",METAL)
            b.box([-w*.496,1.937,0],[.029,1.574,.06],"98a4a2",METAL)


def skateboot(b,p,c,a):
    with b.at(p,a):
        b.ellipsoid([0,.064,.025],[.049,.043,.115],c,SILK,m=14,n=7)
        b.lathe([0,0,-.035],[(.031,.038),(.097,.046),(.151,.053),(.165,.05),(.167,.045),(.123,.04)],c,SILK,16,scale=(1,1.14))
        b.ellipsoid([0,.144,-.031],[.041,.006,.049],"4a3939",CLOTH,m=12,n=4)
        for j in range(6):
            b.rod([-.023,.097+j*.009,.074-j*.011],[.023,.097+j*.009,.074-j*.011],.0025,"ede4db",ROPE,m=6)
        b.box([0,.025,.025],[.076,.013,.194],"57342c",URUSHI,bevel=.005)
        b.box([0,.005,.027],[.003,.01,.226],"bdc8d3",METAL)
        for z in [.072,-.039]:
            b.box([0,.016,z],[.003,.016,.029],"afbcc8",METAL)


def ice():
    b=location("ice","健民スポレクプラザ · アイスリンク",[9.27,7.22,1.231,.071,0],fov=56,shadow=[3,0,41],mist=.00079,ambient=[1.066,1.09,1.11])
    m=b.metadata
    m.update(water=0,sounds={"shop":[[31,1.4,-3],[25,1.1,7]],"wild":0})
    points(b,boards=[26.84,-6.52,2.536,-.113,.047],rink=[15.9,.32,1.564,.086,0],
           shoes=[26.451,5.424,-1.142,-.13,.047],entry=[30.95,5.125,1.35,-.065,.047])
    shelter(b,3,0,62,27,7.37,wood=False)
    # Perimeter with 4 metre corner arcs. Keep a real gap from the bench to the rink.
    ice=rect(-21,-7,21,7).buffer(4,quad_segs=24)
    b.polygon(ice,0,"dae4f2",ICE,group="water")
    b.polygon(rect(-27,-12.8,34,12.8).difference(ice),-.009,'6b6864',69)
    b.walk(ice.buffer(-.33))
    b.walk(unary_union([rect(25.27,-10.84,33.5,10.84),rect(20.65,-12.11,32.8,12.14).difference(ice.buffer(.34))]),.047)
    b.walk(rect(24.46,3.56,26.17,5.28),.019)
    paver(b,29.43,0,8.45,24.62,.043,.55,'615e63',SLATE)
    for s in TWO:
        for x in np.arange(-20.25,21,1.5):
            rink_board(b,[x,0,s*11],1.505,0 if s<0 else pi,abs(x)>13.45,False)
        for z in np.arange(-6.125,7,1.75):
            if s>0 and 3.5<z<5.25:continue
            rink_board(b,[s*25,0,z],1.75,-s*pi/2,True,True)
        for t in TWO:
            for i in range(10):
                a=pi*(i+.5)/20
                x=s*(21+3.995*cos(a));z=t*(7+3.995*sin(a))
                rink_board(b,[x,0,z],.632,atan2(-s*cos(a),-t*sin(a)),True,False)
    # Gate, low mat and a line of safety fasteners.
    bed(b,25.431,4.373,1.13,1.74,'3c4144',PLAIN,.047,.064)
    for z in [3.51,5.22]:
        b.box([25.02,.681,z],[.156,1.354,.111],"899b9f",METAL,bevel=.026)
        b.box([25.02,1.355,z],[.16,.049,.116],"ded365",GLAZE)
    for z in [-5.36,-1.49,1.424,6.294]:
        rectseat(b,27.37,z,.443,2.54,.433,.089,"b7d7c1",SILK,.022)
        for v in TWO:
            b.box([27.37,.195,z+v*.914],[.312,.39,.056],"63666c",METAL)
            b.box([27.37,.044,z+v*.914],[.412,.052,.106],"50525c",SLATE)
        b.box([27.37,.224,z],[.054,.046,1.85],"6e7a7f",METAL)
    for i,z in enumerate([-4.914,-5.036]):
        skateboot(b,[27.44,.434,z],"f1e8d8",-.8-i*.232)
    for s in TWO:
        b.box([3,3.612,12.52*s],[60.84,7.241,.191],"e0d8be",WASHI)
        for j,x in enumerate(np.arange(-26.791,33,1.243)):
            b.box([x,3.05,s*12.413],[.021,6.08,.024],"aea99a",METAL)
        for h in [.48,2.71,5.347]:
            b.box([3,h,12.403*s],[60.5,.028,.029],"b0ada1",METAL)
        for j,x in enumerate(np.arange(-26.79,29,4.45)):
            b.box([x,3.294,12.22*s],[.37,6.596,.244],"497e80",METAL)
            b.box([x,.081,12.19*s],[.42,.162,.308],"699293",METAL)
            if j%3==1:
                with b.at([x+2.11,0,s*12.381],0 if s<0 else pi):
                    b.box([0,1.077,0],[1.208,2.178,.092],"8d9395",METAL)
                    b.box([0,2.324,0],[.53,.194,.114],"297e67",LIT)
                    b.label([0,2.323,.061],.371,.13,"出口",IVORY,ts="sans")
                    b.box([-.494,1.033,.071],[.162,.044,.06],"d4d5cd",METAL)
        for j in range(22):
            x=j*2.51-26.12
            litbar(b,x,6.163,s*6.72,1.194,.21)
            if j%4==2:b.light([x,5.92,s*6.7],10.8,"f7fff9",.435)
    # Ceiling, cable trays and armoured air ducts.
    b.box([3,6.758,0],[60.89,.159,25.24],"c5c7bf",METAL)
    for j in range(124):
        b.box([-27+j*.489,6.644,0],[.037,.07,24.93],"acaea7",METAL)
    for x in np.arange(-24.613,26,4.45):
        perforated(b,x,5.98,0,24.41,1.063,14,"378787")
        b.box([x,5.42,0],[.338,.046,24.69],"296d75",METAL)
        for s in TWO:
            for i in range(3):
                b.box([x,5.42-.141*i,s*(11.737+.09*i)],[.381,.171,1.05-i*.252],"468484",METAL)
    for z in [-9.72,-3.9,3.9,9.72]:
        b.rod([-26,5.192,z],[25.982,5.192,z],.078,"c8ccbd",METAL,m=18)
        for x in np.arange(-23,25,2.1):
            b.rod([x,5.182,z],[x,5.509,z],.021,"a3afa7",METAL,m=7)
    for z in [-7.31,0,7.31]:
        for x in np.arange(-22.4,25,4.45):
            litbar(b,x,6.25,z,.229,1.71,color="f7ffff")
            for s in TWO:
                b.rod([x,6.25,z+s*.58],[x,6.691,z+s*.58],.014,"828584",METAL,m=6)
            if z==0:b.light([x,5.68,z],7.49,"f1fffd",.322)
    for x in [-27.02,33.92]:
        b.box([x,3.33,0],[.167,6.66,25.02],"b6afa1",WASHI)
        for z in np.arange(-12,12.21,1.5):
            b.box([x+(.133 if x<0 else -.133),3.14,z],[.24,6.28,.089],"8b9597",METAL)
    for z in [-9.34,9.34]:
        with b.at([-26.78,0,z],pi/2):
            b.box([0,1.687,0],[4.92,3.37,.275],"6c7d81",METAL)
            for y in np.arange(.25,3.4,.13):
                b.box([0,y,.14],[4.899,.029,.044],"91a4a6",METAL)
    with b.at([-26.82,2.98,0],pi/2):
        b.box(O,[11.331,1.395,.122],"fcfaf1",WASHI)
        b.label([0,.187,.065],9.97,.57,"健民スポレクプラザ","256e72",ts="sans")
        b.label([0,-.346,.066],6.194,.293,"ISHIKAWA   ICE   SKATING   RINK","508a92",ts="sans")
    # The polished air handling pipe turns down beside the last bench.
    b.tube([[12.7,4.66,11.4],[24,4.66,11.4],[26.8,4.39,11.4],[27.32,3.54,11.4],
            [27.322,1.03,11.4],[27.82,.331,11.4],[30.1,.331,11.4]],.245,"a7b5b5",METAL,m=26,fac=5)
    for y in np.arange(1.2,3.36,.123):
        b.ring([27.32,y,11.4],.248,.011,"d1d5ca",METAL,m=18,minor=4)
    for z in [-8.07,1.19,8.04]:
        with b.at([31.73,.045,z],-pi/2):
            cubbies(b,O,12,6,.279,.251,.384,"b09b7d","6d5d4e")
            b.barrier(0,-.167,3.517,.63)
            for i in range(12):
                for j in range(6):
                    x=(i-5.5)*.279;y=j*.251+.024
                    if rnd()<.28:
                        col=choose(["3b4252","ede4d6","a7775c","59545d"])
                        for dir in TWO:skateboot(b,[x+dir*.058,y,-.187],col,U(-.17,.17))
            b.box([0,1.659,-.129],[3.418,.25,.245],"496775",METAL)
            b.label([0,1.644,.001],1.26,.175,"貸靴返却口" if z>5 else "下足箱",IVORY,ts="sans")
    with b.at([31.729,.04,-3.47],-pi/2):
        rectall(b,0,-.731,4.32,1.5,0,1.011,"c38d53",WOOD)
        b.box([0,1.01,0],[4.36,.057,.338],"ede3ca",VARNISH)
        b.box([0,2.19,-.167],[4.49,.468,.357],"af514a",METAL)
        b.label([0,2.189,.018],2.637,.282,"フィギュア ・ ホッケー",IVORY,ts="sans")
        for i in range(9):
            b.box([i*.454-1.832,.41,.028],[.386,.563,.099],"826245",WOOD)
            b.box([i*.454-1.832,.779,.042],[.369,.145,.112],"f8eedb",WASHI)
            b.label([i*.454-1.832,.779,.106],.21,.093,str(i+19)+" cm",SUMI,ts="sans")
    for x in (26.62,29.48,32.71):
        for z in np.arange(-10.14,11,3):
            litbar(b,x,3.453,z,.198,1.514)
            b.light([x,3.322,z],4.12,"fff4df",.493)
    b.box([29.68,3.61,0],[8.11,.248,24.852],"dedfce",WASHI)
    for z in [-6.805,-2.025,2.678,6.8]:
        with b.at([25.083,1.839,z],pi/2):
            b.label(O,1.483,.241,"←　滑走方向","d5814d",ts="sans")
            b.label([0,-.235,0],1.427,.076,"SKATING  DIRECTION","b47b55",ts="sans")
    # Hit-stop wall at the far end and safety posters on the protective glass.
    with b.at([25.108,1.927,-4.32],pi/2):
        b.box(O,[.741,.805,.009],"f6f0db",WASHI)
        for i,t in enumerate(["リンク利用案内","滑走方向を守ってください","　手袋を着用してください","休憩中はリンクの外へ"]):
            b.label([0,.317-.124*i,.007],.632,.084 if i==0 else .044,t,MINT if i==0 else SUMI,ts="sans")
        for j in range(3):
            b.rod([(j-1)*.208,-.219,0],[(j-1)*.208,-.219,.01],.073,["ecb63e","65acb5","e08868"][j],GLAZE,m=20,cap=True)
    for s in TWO:
        for j in range(6):
            x=-19.9+7.89*j
            b.box([x,2.228,s*12.156],[2.037,.572,.127],"e9ece5",VARNISH)
            with b.at([x,2.235,s*12.074],pi if s==1 else 0):
                b.label(O,1.903,.21,["←　滑走方向","健民スポレクプラザ","ＩＣＥ　ＲＩＮＫ"][j%3],"487470",ts="sans")
            b.light([x,4.29,s*10.61],6.73,"fdfff7",.61)
    for zz in [-9.36,9.36]:
        with b.at([30.49,.04,zz],-pi/2):
            for j in range(2):
                x=(j-.5)*1.274
                rectall(b,x,-.442,1.24,.72,.03,1.954,'ae403a' if j==0 else 'dbddd3',METAL,.021)
                b.box([x,1.311,-.07],[1.133,1.089,.07],"fff5d7",SHOJI)
                for row in range(3):
                    for i in range(8):
                        t=x+(i-3.5)*.131
                        b.rod([t,.889+row*.319,-.022],[t,1.072+row*.319,-.022],.045,choose(["d84545","c7bd89","4f8554","758fa7"]),GLAZE,m=11,cap=True)
                        b.box([t,.828+row*.319,-.017],[.074,.03,.017],"343945",METAL)
                b.box([x,.253,-.062],[.87,.136,.074],"343534",METAL)
    for z in [-9.13,9.13]:
        b.box([26.16,.525,z],[.413,1.063,.315],"bb4734",VARNISH,bevel=.035)
        b.label([26.16,.647,z+.164],.105,.562,"消火器","f1deda",ts="sans",vertical=True)
        b.barrier(26.16,z,.572,.482)
    return b


# Ishikawa Prefectural Library. The reading terraces face the footbridge.
BOOKS = ["a74735","524850","e3c8a2","d09849","c6aa69","cebfc2","eff0d6","f5e3cf","9f6b4a","69828a",
         "913a38","58808b","567263","bcc3aa","f5efe0","f3e6d9","6d5040","53414a","dbcb9c","934439"]


def shelves(b,p,a,length,levels=4,display=False,detailed=True):
    with b.at(p,a):
        w=length
        b.box([0,levels*.18,-.157],[w+.009,levels*.36+.086,.35],"593c31",WOOD)
        for j in range(levels+1):
            y=.058+j*.36
            b.box([0,y,-.067],[w,.029,.402],"a3794d",WOOD)
            b.box([0,y-.019,.142],[w,.058,.028],"68442e",WOOD)
            if j:b.box([0,y-.038,.113],[w-.019,.013,.045],"ffe6af",MILK)
        for x in [-w/2,0,w/2]:
            b.box([x,levels*.18+.049,-.08],[.032,levels*.36+.09,.428],"6d4731",WOOD)
        if not detailed:return
        for k in range(levels):
            y=.074+k*.36
            for side in TWO:
                x=-w*.5+.023 if side<0 else .022
                end=x+w*.5-.053
                show=display and (rnd()<.641 or k==0)
                while x < end-.028:
                    if rnd()<.075:x+=.019
                    ww=min(U(.134,.217) if show else U(.018,.052),end-x)
                    if ww<.013:break
                    hh=U(.199,.287) if not show else U(.211,.29)
                    tint=choose(BOOKS)
                    if show:
                        cx=x+.5*ww
                        with b.at([cx,y+.5*hh,.072],rx(-.152)):
                            b.box(O,[ww-.002,hh,.035],tint,PAPER)
                            b.box([0,hh*.387,.019],[ww*.817,.018,.004],choose([SUMI,IVORY]),PAPER)
                            if rnd()>.35:
                                b.box([0,-.014,.019],[ww*.69,.132,.003],choose(BOOKS),PAPER)
                                b.rod([0,.012,.021],[0,.012,.025],min(.034,ww*.267),choose(BOOKS),PAPER,m=15,cap=True)
                            for i in range(2):
                                b.box([0,-hh*.343-i*.012,.021],[ww*U(.32,.8),.005,.004],choose([SUMI,IVORY]),PAPER)
                        x+=ww+.037
                    else:
                        # Each spine has real thickness, a paper top and a small setback.
                        b.box([x+ww*.5,y+hh*.5,-.039+U(.002,.036)],[ww-.0016,hh,U(.192,.223)],tint,SPINE)
                        x+=ww
            if k in (1,3):
                b.box([.213,y-.033,.161],[.157,.031,.011],"f9e6b3",PAPER)
                b.box([.21,y-.031,.169],[.112,.012,.003],"886749",WOOD)


def stack_terrace(b,j):
    r=10.31+3.48*j; h=2.475+1.65*j
    inner=r;outer=r+3.48
    # Walkways and shelves on either side of a central staircase.
    for s in TWO:
        a0=pi+s*.0;a1=pi+s*1.53
        def shell(t0,t1,ri,ro,y,c,k):
            band(b,ri,ro,y,pi+s*t0,pi+s*t1,c,k,m=68)
        gap=math.asin(1.071/r)
        shell(gap,1.563,r,outer,h,"c7b396",WOOD)
        arc(b,r,0,h,pi+s*gap,a1,"835538",WOOD,58)
        arc(b,r,h-.185,h,pi+s*gap,a1,"c39054",WOOD,60)
        if j==0:
            arc(b,r-.024,.071,2.071,pi+s*gap,a1,"ead4b1",WASHI,63)
            arc(b,r-.029,2.0,2.094,pi+s*gap,a1,"ffd17d",MILK,63)
            for i in range(10):
                a=gap+.066+i*.138
                with b.at([0,0,0],pi+s*a),b.at([0,0,-0.0]):
                    b.box([0,1.153,r-.132],[1.047,1.317,.049],"765240",WOOD)
                    b.box([0,1.153,r-.159],[.996,1.272,.014],"f7e3b3",WASHI)
                    b.box([0,1.154,r-.177],[.857,.996,.024],choose(["739ba5","658082","be7657","8b9a72","d0b67d"]),SILK)
                    b.rod([-.118,1.36,r-.196],[-.118,1.36,r-.205],.193,"f0c77b",MILK,m=31,cap=True)
                    for m in range(7):
                        b.box([U(-.18,.18),.8+m*.081,r-.202-m*.003],[U(.21,.38),.073,.009],choose(["62727d","4c655c","594a42"]),WOOD,a=rz(U(-.76,.76)))
        for i in range(14+j*3):
            a=(i+.56)/(14+j*3)
            t=pi+s*(gap+a*(1.528-gap))
            with b.at([0,h,0],t):
                b.rod([0,0,r+.072],[0,.948,r+.072],.019,"3b3536",METAL,m=7)
        for t in (.18,.495,.934):
            hoop(b,r+.071,h+t,.032 if t==.934 else .011,"624334" if t>.7 else "3a3132",WOOD if t>.7 else METAL,64,pi+s*gap,a1)
        bookR=outer-.405
        count=round((1.54-gap)*bookR/2.13)
        for i in range(count):
            theta=pi+s*(gap+(i+.5)*(1.541-gap)/count)
            sx=(1.541-gap)/count*bookR
            with b.at([0,0,0],theta):
                shelves(b,[0,h,bookR],pi,sx-.034,4,display=(i+j)%3==1 or j==0)
                b.light([0,h+1.548,bookR-.394],3.29,"ffcd83",.68)
                if i%3==1:
                    b.box([0,h+1.621,bookR-.094],[sx,.237,.17],"704b35",WOOD)
                    b.label([0,h+1.632,bookR-.185],.821,.141,f'{["E","W"][s>0]}  {j+1}{i:02}',IVORY,a=pi,ts='sans')
        mid=(r+outer)*.5
        seg=Polygon([(u*sin(pi+s*a),u*cos(pi+s*a)) for u,t in [(r+.264,False),(outer-.74,True)]
                      for a in (np.linspace(math.asin(1.03/u),1.513,54)[::-1] if t else np.linspace(math.asin(1.03/u),1.513,54))])
        b.walk(seg.buffer(.009),h)
        # Access from the landing to either curved aisle.
        b.walk(rect(-1.75,-r-.64,1.75,-r-.077),h)
        if j==3:
            b.walk(rect(min(s*20.94,s*25.916),-1.88,max(s*20.94,s*25.916),.237),h)
    b.box([0,h-.129,-r-.046],[2.16,.257,.816],'ae8a65',WOOD)
    if j==0:
        steps(b,[0,0,-4.464],0,2.094,15,.165,.397,"a69a8c",PAVING,True,base=True)
    else:
        steps(b,[0,h-1.65,-r+3.09],0,2.092,10,.165,.328,'a99983',PAVING,True,base=True)
    b.box([0,h-.35,-r],[2.128,.381,.414],'885f49',WOOD)


def reading_booth(b,angle,r,y,index):
    with b.at([0,y,0],angle),b.at([0,0,r],pi):
        b.box([0,.79,-.433],[2.07,1.578,.172],C("926447")*U(.89,1.12),WOOD)
        for s in TWO:
            b.box([s*.97,.694,.148],[.074,1.398,1.24],"a8744a",WOOD)
            b.box([s*.949,1.393,.156],[.09,.029,1.245],"cf9f65",WOOD)
        over(b,[0,.723,.041],1.85,.713,"d0a870")
        b.box([0,1.394,-.316],[1.86,.036,.082],"ffe2b0",MILK)
        b.label([.723,1.172,-.342],.226,.099,index,"fce6b0",ts="sans")
        with b.at([0,0,.847],0):
            stool(b,O,c="483842",seat=choose(["c49858","70939b","a96a55"]),hit=False)
            b.box([0,.663,.206],[.48,.472,.074],"a4805e",CLOTH,bevel=.035)


def library():
    b=location('library','石川県立図書館 · ブックコロシアム',[-6.412,4.069,-.324,-.092,7.425],fov=67,shadow=44,
               mist=.00083,ambient=[1.07,.964,.824])
    points(b,ring=[-4.831,24.117,-.17,-.167,11.055],compass=[-4.9,-1.6,-.506,.326,0],
           stacks=[-6.123,-10.321,-1.009,-.04,2.475],deck=[-13.442,4.098,-.524,-.071,7.425])
    b.metadata.update(layered=True,sounds={"wild":0})
    shelter(b,0,0,75.5,65.7,18.55)
    bed(b,0,0,76,66.5,"b5896c",WOOD,y=-.053)
    paneled(b,0,5.12,48,42.7,c="c79069",step=.163,length=2.83)
    b.walk(Point(0,0).buffer(10.02,quad_segs=52).union(rect(-10,-.02,10,19.72)).difference(rect(-1.31,-12,1.31,-4.423)))
    b.walk(rect(-.902,-4.517,.902,-3.873))
    # Compass rose and five Kaga Yuzen colours inlaid into the floor.
    cols=["944553","9f8763","465185","5a917e","beb35a"]
    b.rod([0,-.033,0],[0,.007,0],1.683,"454550",SLATE,m=94,cap=True)
    for i in range(5):
        band(b,1.528,1.683,.012,i*tau/5,(i+1)*tau/5,cols[i],BRASS,16)
    for i in range(8):
        with b.at(O,i*pi/4):
            r=1.31 if i%2==0 else .863
            for s in TWO:
                b.add([[0,.014,0],[.196*s,.014,.183],[0,.014,r]],[[0,1,2]],"e9d6af" if s<0 else "a79b8b",BRASS,normals=Y)
    for j in range(4):stack_terrace(b,j)
    # Two opposing lifts and reading pods under the glass bridge.
    for s in TWO:
        for i in range(10):
            reading_booth(b,s*(.251+i*.133),16.4,0,('W' if s<0 else 'E')+" · "+str(i+1).zfill(2))
        for i in range(4):
            x=s*(9.654+i*3.142)
            shelves(b,[x,.025,19.937],pi,3.064,6,True)
        for i in range(9):
            x=s*(5.332+i*2.213)
            shelves(b,[x,0,23.14],pi,2.134,7,False)
        for i in range(2):
            x=s*(3.72+1.213*i)
            b.box([x,.325,5.848],[.948,.65,1.188],"a78161",WOOD,bevel=.029)
            for j in range(10):
                b.box([x+U(-.35,.35),.685+j*.016,5.848+U(-.315,.315)],[.16,.028,.222],choose(BOOKS),PAPER,U(-.4,.4))
            # Keep the bridge above free of obstructions.
            b.metadata.setdefault("lowBlocks",[]).append([x,5.848,1.17,1.389,0,1.19])
    # Upper connecting bridge and glass balustrades.
    h=7.425
    b.box([0,h-.336,5.5],[52,.67,3.526],"75452f",WOOD)
    paneled(b,0,5.5,51.99,3.446,h,"bd9273",.183,2.21)
    b.walk(rect(-26.203,3.967,26.203,7.054),h)
    for s in TWO:
        z=5.5+s*1.691
        rail(b,[-24.075,h,z],[24.075,h,z],1.151,c="413839",top="593a2b",glass=True)
        for y in [.41,.929]:
            b.box([0,h-y,z],[50,.309,.061],"774636",WOOD)
        for x in np.arange(-21,23,2.53):
            b.rod([x,h-.708,z-s*.603],[x,h-.641,z-s*.603],.115,"ffe2b2",MILK,m=18,cap=True)
            if s==1:b.light([x,h-.819,z-.817],11.55,'ffdfb1',.453)
    for j in range(2):
        R1=24.051;R2=28.502 if j else 29.168
        y=h+3.63*j
        if j:
            band(b,R1,R2,y,0,tau,'916645',WOOD,152)
            band(b,R1,R2,y-.511,0,tau,'885834',WOOD,152)
            arc(b,R1,y-.513,y,0,tau,'9b704e',WOOD,156)
            arc(b,R1+.033,y+.061,y+1.08,0,tau,'9bced7',GLASS,154)
            hoop(b,R1+.034,y+1.127,.045,"59412c",WOOD,184)
            for a in np.linspace(0,tau,116,endpoint=False):
                b.rod([24.09*sin(a),y,24.09*cos(a)],[24.09*sin(a),y+1.121,24.09*cos(a)],.025,"473939",METAL)
        else:
            band(b,R1,R2,y,0,tau,"ac8464",WOOD,142)
            band(b,R1,R2,y-.4,0,tau,"916746",WOOD,142)
            arc(b,R1,y-.402,y,0,tau,"674031",WOOD,142)
            for side in TWO:
                for a0,a1 in [(0.,1.253),(1.411,1.566)]:
                    hoop(b,R1,y+1.04,.034,"623d31",WOOD,42,side*a0,side*a1)
                    arc(b,R1,y+.051,y+1.033,side*a0,side*a1,"659494",GLASS,44)
        b.walk(Point(0,0).buffer(26.99,quad_segs=56).difference(Point(0,0).buffer(R1+.186,quad_segs=56)),y)
        for i in range(74):
            a=i*tau/74
            if abs(a-pi/2)<.411:continue
            with b.at(O,a):
                shelves(b,[0,y,27.878],pi,2.346,5,detailed=(i%4==2))
    # Stair at the east end of the bridge connects both rings.
    # The landing sits beyond the outer gallery, clear of the books.
    steps(b,[28.991,h,5.55],0,2.24,22,.165,.331,"a09285",PAVING,True)
    b.walk(rect(25.348,5.546,29.955,7.33),h)
    b.walk(rect(25.057,-3.423,29.942,-1.701),h+3.63)
    for z,y in [(6.509,h),(-2.674,h+3.63)]:
        b.box([27.957,y-.137,z],[4.856,.272,1.941],"a67757",WOOD)
    for i in range(16):
        a=tau*i/16
        with b.at(O,a):
            b.rod([0,0,23.48],[0,11.344,23.48],.234,"694331",WOOD,m=22)
            for s in TWO:
                b.beam([0,10.69,23.48],[s*3.547,14.7,22.326],.224,.341,"855238",WOOD)
                b.beam([0,11.889,23.47],[s*3.55,14.715,19.283],.196,.236,"9e6646",WOOD)
            if i%4==0:
                with b.at([0,12.59,20.43],pi):
                    b.box([0,0,0],[1.553,1.99,.039],["a33852","578371","d1a830","424c89"][i//4],SILK)
                    b.label([0,.19,-.024],1.053,1.16,"SWNE"[i//4],IVORY,a=pi)
                    b.label([0,.19,.024],1.053,1.16,"SWNE"[i//4],IVORY)
                    b.label([0,-.679,.024],1.148,.228,["SOUTH","WEST","NORTH","EAST"][i//4],IVORY,ts="sans")
            else:
                b.box([0,9.13,26.993],[3.82,.927,.063],"855b39",WOOD)
                b.label([0,9.11,26.942],3.7,.357,["石川コレクション","日本を知る","旅に出る","世界と出会う"][i%4],IVORY,pi)
    # Radial slatted ceiling and skylight truss. Daylight passes between the ribs.
    band(b,12.51,41.12,15.033,0,tau,"4e3329",WOOD,160)
    for i in range(424):
        a=tau*i/424
        with b.at(O,a):
            b.box([0,14.791,23.948],[.104,.373,22.82],"ae7447",WOOD)
            if i%5==0:b.box([.064,14.685,22.02],[.022,.049,18.735],"df9e63",MILK)
            if i%12==0:
                b.rod([0,14.43,16.672],[0,14.72,16.672],.143,"f8dea2",MILK,m=14,cap=True)
                b.light([0,13.92,17.321],12.83,"fff1d2",.51)
    arc(b,12.514,14.51,15.118,0,tau,"885337",WOOD,114)
    hoop(b,12.508,14.51,.113,"bb885d",WOOD,132)
    for i in range(28):
        a=i*tau/28
        with b.at(O,a):
            b.beam([0,15,12.572],[0,17.311,3.172],.176,.169,"8f6048",WOOD,up=Y)
            b.beam([0,14.741,12.52],[0,14.368,3.22],.151,.139,"98694a",WOOD,up=Y)
            for j in range(5):
                b.beam([0,14.524,3.21+j*1.835],[0,17.301-(j+.835)*.466,3.267+(j+1)*1.835],.085,.104,"82593d",WOOD,up=X)
            for u in range(3):
                b.rod([.276,14.58,6.13+2.25*u],[.276,14.437,6.13+2.25*u],.064,"fff0cd",MILK,m=11,cap=True)
    for r in (3.18,6.162,9.513,12.49):
        hoop(b,r,14.382+r*.027,.139,"96583d",WOOD,110)
        hoop(b,r,18.05-r*.24,.102,"b8956c",WOOD,110)
    band(b,.023,12.5,18.012,0,tau,"8ecce2",GLASS,128,y2=15.081)
    for s in TWO:
        for a in [pi/2*s,0 if s<0 else pi]:
            with b.at(O,a):
                dist=33.2 if a in (0,pi) else 37.72
                b.box([0,7.56,dist],[78,15.21,.21],"8a6045",WOOD)
                for x in np.arange(-24,25,3.29):
                    b.box([x,6.511,dist-.17],[3.137,11.93,.112],"b7cfc7",SHOJI)
    # Close the stepped end walls and add the low discovery islands and information desks.
    for s in TWO:
        for j in range(4):
            r=10.31+3.48*j
            y=2.475+1.65*j
            b.box([s*(r+1.64),y*.5,-.467],[3.52,y,.77],"936441",WOOD)
            for x in np.arange(r+.063,r+3.441,.112):
                b.box([s*x,y*.5,-.069],[.057,y+.014,.093],"ba8961",WOOD)
            if j>0:shelves(b,[s*(r+1.446),0,.468],0,2.724,6,True)
        for i in range(4):
            x=s*(3.23+2.34*i)
            z=12.185 if i%2 else 15.201
            with b.at([x,0,z]):
                table(b,O,1.79,1.11,c="8e5335",hit=False)
                for t in TWO:
                    for j in TWO:
                        with b.at([j*.449,.0,t*.921],0 if t==1 else pi):
                            stool(b,O,seat=choose(["895c51","95713d","966947","707f68"]),hit=False)
                    b.box([t*.413,.747,0],[.293,.046,.218],choose(BOOKS),PAPER,a=U(-.252,.252))
                b.metadata["lowBlocks"].append([x,z,1.968,2.527,0,2.])
        for i in range(3):
            a=s*(.823+i*.925)
            with b.at([s*7.549,0,-2.371+i*2.26],a):
                cubbies(b,O,3,2,.42,.365,.384,"915e3a")
                b.box([0,.811,-.178],[1.41,.13,.506],"bb9269",WOOD)
                for j in range(8):
                    b.box([j*.153-.551,.932,-.159],[.122,.113,.178],choose(BOOKS),SPINE,rx(-.361))
            b.metadata["lowBlocks"].append([s*7.55,-2.371+i*2.26,1.213,1.58,a,1.183])
    for side in TWO:
        for j in range(13):
            x=side*(2.973+j*2.218)
            y=7.425
            shelves(b,[x,y,27.8],pi,2.217,7,detailed=j%2==0)
        for j in range(9):
            x=side*(4.631+j*2.523)
            r=max(0,28.1-x*x/94.)
            b.box([x,13.28,r+2.79],[2.409,2.131,.14],"8a9994",SHOJI)
            for shift in range(-3,4):
                b.box([x+.331*shift,13.274,r+2.616],[.042,2.146,.115],"5b3d30",WOOD)
    return b


def pitching_net(b,x,y,z,w,h,angle=0,light=False):
    with b.at([x,y,z],angle):
        if not light:
            for s in TWO:
                b.box([s*w*.5,h*.5,0],[.067,h,.067],"277345",METAL)
                b.box([0,h*.5*(1+s),0],[w,.079,.079],"23674d",METAL)
        # Knotted cord, not a grid painted onto the scenery.
        for i in np.linspace(0,w,int(w/.066)+1):
            b.rod([i-w*.5,0,0],[i-w*.5,h,0],.0025,"165a3a",ROPE,m=4)
        for i in np.linspace(.012,h,int(h/.066)+1):
            b.rod([-w*.5,i,.001],[w*.5,i,.001],.0022,"277147",ROPE,m=4)


def apina(bat_speed=(95,120,135,110,95,75,65)):
    b=location('apina','アピナ野々市 · 4番打席',[.025,2.514,-.044,-.09,0],fov=56,shadow=[0,-1,32])
    points(b,gate=[-1.46,7.516,-.39,-.14,0],hall=[10.12,7.22,1.611,-.105,0],counter=[-10.281,8.194,-2.406,-.091,0])
    shelter(b,0,8.51,29,9.176,4.291,wood=False)
    shelter(b,0,1.884,28.8,4.45,3.89,wood=False)
    b.metadata["sounds"]={"wild":.034,"transit":[[-15.53,1,-12.721],[10,1,-25]],"shop":[[-12,1,9.19]]}
    b.walk(unary_union([rect(-13.841,4.53,13.881,11.925)]+[unary_union([
        rect(i*4-1.732,.71,i*4+1.732,3.857),rect(i*4-.54,3.07,i*4+.54,5.239)]) for i in range(-3,4)]))
    bed(b,0,8.25,29.42,8.5,"aaa297",SLATE,-.017)
    for i in range(-24,24):
        for j in range(14):
            bed(b,(i+.5)*.6,4.15+(j+.5)*.6,.595,.595,C("c95045" if (i+j)%2 else "eee3d7")*U(.962,1.015),VARNISH)
    bed(b,0,-9.1,30,26.8,"396244",MOSS,-.041)
    for j in range(19):
        bed(b,0,-20.61+j*1.194,28.778,1.1945,"509a6c" if j%2==0 else "86c59b",MOSS,-.016)
    # Repeated bays with individual right/left marking plates, rubber mats, and catching cages.
    for i,speed in enumerate(bat_speed):
        x=(i-3)*4.002
        with b.at([x,0,0]):
            bed(b,0,2.173,3.982,4.19,"4d9468",PLAIN)
            bed(b,0,1.979,3.2,2.812,"b48773",SLATE,.013)
            for s in TWO:
                for q in TWO:
                    b.box([s*1.025+q*.513,.018,1.994],[.031,.006,1.997],"e1d8cc",VARNISH)
                    b.box([s*1.03,.018,1.994+q*.997],[1.054,.005,.029],"e1d8cc",VARNISH)
                b.box([s*1.815,1.881,4.056],[.096,3.822,.24],"e4b631",METAL)
                b.box([s*.729,1.79,4.178],[.069,3.521,.169],"e4b631",METAL)
                pitching_net(b,s*1.323,0,4.123,1.18,2.854)
            b.slab(floorplan([[-.196,1.712],[.196,1.712],[.196,1.966],[0,2.116],[-.196,1.966]]),.019,.028,"ffead0",PLAIN)
            for j in range(7):
                xx=U(-1.88,1.903);zz=U(-14.184,-.126)
                b.ellipsoid([xx,.025,zz],[.0365]*3,'efe3ce',SILK,14,9)
                b.ring([xx,.025,zz],.035,.0018,'c06b55',ROPE,18,4,rx(U(-1.44,1.44)))
            b.box([0,3.177,4.147],[3.923,.682,.165],"e3ab23",METAL)
            b.box([0,3.127,4.237],[3.6,.406,.025],"fff4dc",MILK)
            b.label([0,3.129,4.251],2.194,.317,f"{i+1}　打席　　{speed} km/h","9f2e21",ts="sans")
            b.box([1.011,1.82,4.221],[.547,.83,.064],"b3372f",VARNISH)
            b.label([1.005,1.974,4.256],.439,.237,f'{i+1}　　{speed}',"fff2ad",ts="sans")
            for j,t in enumerate(["ストレート","両打席" if i>=2 else "右打席"]):
                b.label([1.011,1.765-j*.14,4.256],.414,.078,t,IVORY,ts='sans')
            for t in range(3):
                with b.at([-1.597+t*.167,.084,4.389],rz(-.126)):
                    b.lathe(O,[(0,.024),(.023,.024),(.038,.017),(.292,.016),(.604,.034),(.811,.036),(.839,.026),(.845,.001)],
                            choose(["364059","c8bba2","4a4942"]),METAL,17)
            rectall(b,-1.472,4.394,.718,.37,0,.264,"3e5950",METAL,pad=.11)
            # Electronic selector and three pushbuttons on the right.
            rectall(b,1.821,2.871,.304,.465,.019,1.328,"747478",METAL,pad=.107)
            with b.at([1.651,1.127,2.871],-pi/2):
                b.box(O,[.41,.551,.169],"ecbd21",METAL,bevel=.017)
                b.box([0,.135,.091],[.341,.14,.021],"232a2d",GLAZE)
                b.label([0,.133,.104],.219,.121,str(speed),"ff845a",ts="sans")
                for j,t in enumerate(["bf4940","5baf86","6491c3"]):
                    b.rod([j*.112-.112,-.095,.067],[j*.112-.112,-.095,.125],.037,t,LIT,m=16,cap=True)
            # Mesh-protected pitching machines, pitch windows and circular targets.
            z=-17.97
            b.box([0,1.704,z-1.218],[4.007,3.15,.24],"1e312d",METAL)
            b.box([0,3.361,z-.549],[4.003,.13,1.684],"526960",METAL)
            b.box([0,.51,z],[3.987,.373,.106],"2d5645",METAL)
            for s in TWO:
                b.box([s*1.903,1.64,z],[.177,3.294,.169],"30594a",METAL)
                b.rod([s*.251,1.542,z-.762],[s*.251,1.552,z-.21],.204,"313539",SLATE,m=20,cap=True)
                b.rod([s*.267,1.534,z-.207],[s*.267,1.542,z-.159],.135,'8c9494',METAL,m=20,cap=True)
            for j in range(3):
                b.rod([1.022,2.288,z-.25+j*.013],[1.022,2.288,z-.239+j*.013],.544-.117*j,
                      ["c14d23","ffe0a5","f7e9d5"][j],PAPER,m=32,cap=True)
            b.label([1.022,2.288,z-.19],.529,.143,"ヒット","9a4134",ts="sans")
            b.box([0,1.13,z-.416],[.27,1.211,.381],"4a7c85",METAL)
            for q in [-1.07,1.08]:
                pitching_net(b,q,.62,z,.99,2.506,light=True)
            b.light([0,3.387,2.376],4.22,"f3ffec",.652)
    for x in np.arange(-14.015,14.41,4.003):
        pitching_net(b,x,.066,1.086,5.851,3.524,pi/2)
        b.box([x,2.196,0],[.164,4.499,.184],"f4ba2d",METAL)
        b.rod([x-.545,3.457,.18],[x+.545,3.457,.18],.028,'606852',METAL,m=12)
        b.rod([x,3.71,.12],[x,3.763,-18.39],.012,'2b5538',METAL,m=5)
    for s in TWO:
        pitching_net(b,14.546*s,.032,-9.112,20.515,10.26,pi/2)
        for z in [-19.11,-14.07,-7.677,-1.081]:
            b.rod([14.746*s,0,z],[14.746*s,11.13,z],.126,"4d795f",METAL,m=13)
        b.box([s*14.54,2.037,8.382],[.195,4.163,8.86],"ebb831",WASHI)
    pitching_net(b,0,3.422,-18.73,29.7,7.696)
    for r in [-14,-7,0,7,14]:b.rod([r,0,-18.695],[r,11.237,-18.695],.109,"379768",METAL,m=12)
    # Warm arcade corridor, bat lockers and a bank of original, non-character cabinets.
    b.box([0,2.142,12.629],[29,4.384,.193],"edc140",WASHI)
    b.box([0,4.205,6],[29,.169,13.405],"e2ded5",WASHI)
    for x in np.arange(-13.822,14.2,3.962):
        for z in [2.176,6.388,10.193]:
            litbar(b,x,3.998,z,1.667,.129)
            b.light([x,3.912,z],5.61,"fff8dc",.77)
        b.box([x,3.877,9.265],[.123,.209,6.921],"ab6342",METAL)
    with b.at([0,0,11.166],pi):
        for i in range(12):
            x=(i-5.5)*1.232
            col=choose(["447c9b","ba554a","da8a39","317461"])
            rectall(b,x,-.549,1.117,1.427,.01,1.013,col,METAL)
            b.box([x,1.617,-.942],[1.104,1.482,.61],"333540",METAL,bevel=.04)
            b.box([x,1.67,-.617],[.938,.685,.038],"254d66",GLAZE)
            b.box([x,2.193,-.61],[1.117,.286,.075],col,NEON)
            b.label([x,2.177,-.568],.966,.171,['RALLY','NIGHT SKY','BATTING'][i%3],IVORY,ts='sans')
            b.label([x,1.68,-.591],.797,.198,'PLAY!','8adde1',ts='sans')
            b.box([x,1.041,-.227],[1.16,.103,.822],"d8dacf",METAL,bevel=.023)
            for j in range(6):
                b.rod([x+.119+j%3*.091,1.074,-.137-j//3*.109],[x+.119+j%3*.091,1.112,-.137-j//3*.109],
                      .034,["c24436","ffbf46","538290"][j%3],GLAZE,m=12,cap=True)
            b.rod([x-.274,1.083,-.133],[x-.274,1.247,-.133],.016,"63605f",METAL)
            b.ellipsoid([x-.274,1.246,-.133],[.053]*3,"cd5442",GLAZE)
        for x in [-10.138,10.344]:
            rectall(b,x,-.601,4.745,1.21,.01,1.049,"a96135",WOOD)
            b.box([x,1.033,.052],[4.897,.083,.517],"deb171",WOOD)
            b.box([x,2.642,-1.082],[4.794,.887,.223],"f9df85",WASHI)
            b.label([x,2.694,-.967],2.536,.432,"ＡＰＩＮＡ","5e3446",ts='sans')
            b.label([x,2.359,-.967],2.831,.144,"ＮＯＮＯＩＣＨＩ　ＳＴＡＤＩＵＭ","a23e2e",ts='sans')
    for x in [-12.176,8.01]:
        table(b,[x,0,6.028],1.883,.497,h=.796,c='9c5733')
        for i in [-1,1]:
            with b.at([x+i*.503,0,6.571]):
                stool(b,O,c='393743',seat='b06942')
    for x in [-13.341,13.341]:
        for z in [6.531,9.221]:
            with b.at([x,0,z],pi/2 if x<0 else -pi/2):
                rectall(b,0,-.17,1.662,.82,0,2.392,"e5e1d7",METAL)
                b.box([0,1.418,.317],[1.524,1.652,.234],"d88f54",METAL)
                b.box([0,1.414,.437],[1.405,1.536,.019],"eae0c4",WASHI)
                for j in range(3):
                    b.label([0,2.007-j*.196,.458],1.203,.132,["打席のご案内","バッティング","７０球　回数券"][j],"b73b27",ts="sans")
                for j in range(6):
                    b.box([0,.76+j*.127,.459],[1.251,.019,.008],"873b29",PLAIN)
    for x in [-11.194,-4.443,3.558,11.261]:
        b.rod([x,-.18,-19.51],[x,9.71,-19.51],.132,"657078",METAL)
        for j in range(3):
            b.box([x+(j-1)*.76,9.42,-19.51],[.718,.603,.309],"505969",METAL)
            b.box([x+(j-1)*.76,9.42,-19.317],[.653,.563,.088],"fffad5",LIT)
        b.light([x,9.219,-17.071],26,"ffeab2",2.8)
    for x in [-11.988,12.014]:
        for j in range(8):
            z=-29.2+U(-.831,1)
            h=U(5.226,9.129)
            b.box([x+3.7*j-13,h/2,z],[3.541,h,6.542],choose(["f3e3cf","d1cfca","acb8bd"]),WASHI)
            for r in [1.639,4.47]:
                b.box([x+3.7*j-13,r,z+3.28],[2.873,1.046,.045],"6592a3",WINDOW)
    bed(b,0,-2,123,94,"787679",PAVING,-.211)
    for x in [-21.63,19.64]:
        for z in [-23,2]:
            b.rod([x,0,z],[x,13.254,z],.154,'8a857f',STONE,s=.105,m=13)
            for v in [8,10,11]:
                b.box([x,v,z],[2.63,.067,.056],"6f7472",METAL)
                for p in [-1.186,1.186]:
                    b.tube([[x+p,v,z],[x+p,v-.695,z+7],[x+p,v-.817,z+16],[x+p,v,z+25]],.021,"393432",ROPE,5,fac=4)
    return b
