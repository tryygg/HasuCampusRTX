"""Kitchen and teahouse visits on the 104 and 105 itineraries."""
from kitchen import *
from market import handbill,cafe_fixture
from workshops import gold_frame


def roast(b,p,gold=True):
    with b.at(p):
        don(b,O,.149,.095,"323038",True)
        for n in range(3):
            count=(15,11,6)[n]
            for j in range(count):
                with b.at(O,j*tau/count+n*.571):
                    ribbon(b,[0,.102+.009*n,.111-.043*n],.068-.009*n,.075,
                           C("d7514a")*U(.832,1.107),rz(.247)@rx(.237),False)
        b.ellipsoid([0,.136,0],[.027,.016,.027],"eea739",GLAZE,22,14)
        if gold:
            for i in range(24):
                b.box([U(-.024,.022),.154+U(-.006,.006),U(-.019,.014)],[.011,.0021,.008],"f2c660",BRASS,rot(i)@rx(i*.613))
        chop(b,[0,0,.188],URUSHI_RED)


URUSHI_RED="8f3026"


def teraoka():
    b=location("teraoka","うし重てらおか",[.07,3.814,-.054,-.152,0],fov=60,ambient=(.979,.938,.907))
    w,d,h=5.251,11.053,2.86
    interior(b,w,d,h,wall="786a5e",wood="4f3931",floor="tile",planks="8e877d",modern=True,lights="spot",
             ceiling="b7a894",front=False)
    # The narrow eleven-seat counter and serving window.
    with b.at([-2.576,0,-.681],pi*.5):
        rectall(b,0,1.461,8.176,.743,0,.957,"59362d",WOOD)
        over(b,[0,1.001,1.711],8.088,.812,"d4a16c",WOOD)
        b.box([0,1.091,1.256],[8.146,.161,.089],DARK,WOOD)
        b.box([0,1.177,1.259],[8.141,.042,.238],"cf9f69",WOOD)
        b.box([0,2.39,1.281],[8.045,.879,.114],"463331",WOOD)
        for x in [-3.973,3.973]:
            b.box([x,1.419,.676],[.148,2.865,1.296],"44302c",WOOD)
        for i in range(11):
            x=(i-5)*.711
            with b.at([x,0,2.47]):
                stool(b,O,.418,.431,.687,"4a3129","574036")
                b.box([0,1.008,-.728],[.622,.014,.563],"6e4033",URUSHI)
                if i in (1,4,7,8):
                    roast(b,[.023,1.017,-.697],i!=8)
                    cup(b,[-.223,1.017,-.914],"463731","9c6f39",handle=False)
                    matcha(b,[.225,1.017,-.819],"523c36",tea="b99a63")
                    plate(b,[-.229,1.017,-.673],.066,.012,"80735d")
                else:
                    menu(b,[-.227,1.017,-.994],words="能登牛",c="9d2d25",frame=IVORY)
                    chop(b,[.013,1.016,-.549],CINNABAR)
            b.box([x,.413,.349],[.705,.823,.698],"948779",METAL)
            b.box([x,.861,.373],[.709,.067,.78],"b9b3a6",METAL)
            b.box([x,1.632,.158],[.726,.041,.326],"6f5842",WOOD)
            for j in range(4):
                jar(b,[x+(j-1.5)*.144,1.658,.154],U(.155,.296),choose([SOY,DARK,IVORY]),"醤油" if not j else "")
            if i%2:
                for y in range(5):plate(b,[x,.901+y*.023,.438],.143,.038,"2d302f")
                litbar(b,x,1.929,1.361,1.373,.134)
            else:
                b.box([x,.911,.393],[.619,.046,.574],"262322",METAL)
                for j in range(16):b.box([x+(j-7.5)*.038,.951,.383],[.011,.023,.341],"74635b",METAL)
    with b.at([2.514,0,-.93],-pi/2):
        for j in range(4):
            x=(j-1.5)*2.071
            b.box([x,1.587,0],[1.973,1.519,.077],"dfdfd0",SHOJI)
            for v in np.linspace(-.932,.932,34):b.box([x+v,1.578,.083],[.024,1.563,.062],"614332",WOOD)
            b.box([x,.787,.149],[2.078,.061,.36],"362527",WOOD)
            if j%2:small_vase(b,[x,.826,.159],.077,"8b7547",.207)
        bench(b,[0,0,.402],8.093,.421,"4d3f38",.738)
    for z in [-3.8,-1.638,.53,2.659]:
        pedestal(b,[1.404,0,z],.839,1.383,"6e4032")
        menu(b,[1.699,.749,z-.39],words="葵　梅")
        if z>0:roast(b,[1.386,.749,z+.241])
        glass(b,[1.688,.749,z+.241],"ac9267",.118,.147)
    b.box([.121,1.607,-5.471],[4.932,2.377,.141],"412d28",WOOD)
    b.label([.386,1.519,-5.385],2.725,.537,"能登牛　てらおか","edd4a5",ts="brush")
    shopfront(b,w,d,h,"てらおか","39251a",None,1.613,shift=.619,glass=2,modern=True,lantern=False,sign=False)
    noren(b,[.351,2.347,d/2+.266],3.32,.631,"b82b2a","うし重　てらおか",5)
    for x in np.arange(-w*.5,-1.27,.095):
        b.box([x,1.621,d/2+.217],[.05,3.263,.062],"453328",WOOD)
    lane(b,w,d,h,24.17,5.25,"sumi",True)
    points(b,door=[-.653,9.288,-.161,.041,-.044],steak=[.469,.079,1.539,-.44,0],
           table=[.733,1.271,-.932,-.745,0],bar=[.572,-3.733,2.751,-.154,0])
    return b


def montblanc(b,p,c="aa6e43",sugar=True):
    with b.at(p):
        cakeplate(b,O,.289,.278,.027,"393636")
        b.ellipsoid([0,.079,0],[.061,.073,.062],c,PASTE,22,16,irreg=.059)
        # Piped strands, changing radius and a few broken strands around the foot.
        for j in range(94):
            a=U(0,tau)
            t=np.linspace(-1,1,37)
            r=np.sin(t*pi/2)*.0814*(1+.04*t**7)+.005*np.sin(t*9+j)
            x=r*np.sin(a)+.006*np.cos(t*18+j)+U(-.005,.005)
            z=r*np.cos(a)+.004*np.cos(18*t-j)+U(-.007,.007)
            y=.028+.144*np.cos(t*pi/2)+.006*np.sin(t*11+j)+U(-.009,.007)
            b.tube(np.stack([x,y,z],1),U(.00131,.00263),C(c)*U(.716,1.296),PASTE,6)
        for j in range(12):
            a=np.linspace(0,2.72,43)+j*.372
            b.tube(np.stack([.086*np.sin(a),.02+.006*np.sin(5*a+j),.079*np.cos(a)],1),.0021,c,PASTE,6)
        for j in range(112):
            a=U(0,tau);r=U(.084,.133)
            b.box([sin(a)*r,.011+.017*(r-.084)/.049,cos(a)*r],[U(.001,.004),.0014,.002],IVORY,PASTE,U(0,tau))
        if sugar:
            for j in range(11):b.box([U(-.018,.019),.176+U(-.003,.011),U(-.014,.014)],[.009,.001,.007],GILT,BRASS,rot(j)@rx(.71*j))


def hakuro():
    b=location("hakuro","和栗白露",[-.767,2.582,-.38,-.162,0],fov=55)
    w,d,h=7.613,9.11,2.769
    interior(b,w,d,h,wood="704632",wall="d7c59f",ceiling="9e7448",floor="mat",lights="pendant",garden=4.864)
    for side in TWO:
        with b.at([side*3.657,0,.118],-side*pi*.5):
            for j in range(5):
                x=(j-2)*1.691
                screen(b,[x,1.313,.021],1.657,2.247,"926142" if side>0 else "513730","f5e9cb",.319,.277)
            b.box([0,2.49,0],[8.673,.173,.292],DARK,WOOD)
        for j in range(3):
            x=side*2.113;z=-2.877+2.773*j
            table(b,[x,0,z],1.821,1.083,.408,"573831",URUSHI)
            for s in TWO:
                for i in TWO:
                    b.box([x+i*.44,.063,z+s*.981],[.686,.122,.584],"7f644e",SILK,bevel=.043)
            for i in TWO:
                with b.at([x+.409*i,.412,z+.035]):
                    if j!=1 or side>0:
                        montblanc(b,O,"b07948" if i>0 else "d3a053")
                        spoon(b,[0,0,.21],"a89e83")
                        matcha(b,[-.22,0,.116],"5e4231",.056,tea="bfa36f")
                    else:menu(b,O,words="和栗白露")
            small_vase(b,[x,.412,z-.17],.049,"b29c7a",.106)
    for s in TWO:
        with b.at([s*.814,0,4.311],pi):
            screen(b,[0,1.193,0],1.627,2.282,"543322","5a4036",.08,.523)
    b.barrier(0,4.351,3.616,.57)
    points(b,silk=[1.854,1.114,.197,-.828,0],shoji=[-1.117,-1.652,-1.368,-.117,0],
           rear=[-.263,-3.738,2.897,-.221,0])
    return b


def broth(b,p,ramen=False,i=0):
    with b.at(p):
        don(b,O,.132,.096,"f8f2ec" if ramen else "3d2d26",False)
        if ramen:
            for y,r in [(.093,.13),(.062,.114),(.029,.083)]:hoop(b,r,y,.0041,"334f76",PORCELAIN,44)
        if ramen:b.rod([0,.074,0],[0,.089,0],.118,"cb9956" if i%2 else "d3b57c",GLAZE,m=41,cap=True)
        for j in range(22):
            a=U(0,tau)+np.linspace(0,tau*1.288,58)
            s=U(.526,.873)
            r=(.079+.032*np.sin(2*a+j)+.011*np.cos(4*a))*s
            y=.092+.016*np.sin(4.24*a+j)+.006*np.sin(a*11+j*.1)+.002*r/.12
            b.tube(np.stack([np.cos(a)*r,y,np.sin(a)*r],1),.0025 if ramen else .0058,
                   C("f4dba2" if ramen else "f7e3bd")*U(.91,1.061),FOOD,7)
        if ramen:
            for j in range(30):
                b.box([U(-.071,.061),U(.102,.124),U(-.057,.033)],[U(.021,.069),.004,.016],
                      choose(["ceda87","97ae56","d8d290","f69936","7c9c52"]),FOOD,rot(j*.191)@rx(j*4.121),bevel=.0018)
            b.ellipsoid([.048,.124,.036],[.046,.009,.038],"dbb49a",PASTE,m=19,n=10,irreg=.087)
            b.ring([.048,.132,.036],.026,.003,"b58b6d",FOOD,m=17,minor=5)
            for j in range(14):
                b.ellipsoid([U(-.075,-.044),.126,U(-.042,-.008)],[.006,.005,.004],"f3bc39",FOOD,8,4)
            # Narutomaki with its double loop.
            with b.at([-.018,.148,.011],rx(.138)):
                b.rod([0,-.006,0],[0,.001,0],.031,"fff1dd",PASTE,m=29,cap=True)
                for s in TWO:b.ring([0,.002,s*.009],.0097,.00286,"e09a44",FOOD,m=19,minor=6)
        else:
            for j in range(18):b.ellipsoid([U(-.039,.04),.114,U(-.043,.04)],[.008,.007,.007],"986033",FOOD,m=8,n=5)
        chop(b,[0,0,.172],WALNUT)


def moromi():
    b=location("moromi","醤油の里　もろみ蔵",[-1.307,3.934,-.367,-.069,0],fov=59)
    w,d,h=9.861,12.416,5.318
    interior(b,w,d,h,wall="e0d1b0",wood="5a362c",floor="plank",planks="95623d",lights=None,ceiling="4c3027")
    # Exposed structural grid of a soy sauce storehouse.
    for s in TWO:
        for a,length,r in [(-s*pi/2,d,w),(pi if s>0 else 0,w,d)]:
            with b.at([s*r/2 if length==d else 0,0,0 if length==d else s*r/2],a):
                for x in np.linspace(-length*.5,length*.5,1+round(length/1.128)):
                    b.box([x,h/2,.123],[.087,h,.094],"72412d",WOOD)
                for y in np.linspace(.392,h-.164,6):
                    b.box([0,y,.126],[length,.079,.082],"603525",WOOD)
                screen(b,[0,3.569,.194],1.174,1.136,"40271e","e4eade",.181,1.276)
    for z in [-4.871,-1.757,1.352,4.58]:
        b.box([0,4.621,z],[w,.32,.223],"39231f",WOOD)
        for s in TWO:
            b.beam([s*w*.5,3.531,z],[s*3.215,4.705,z],.176,.195,DARK,WOOD)
            ceiling_lamp(b,[s*2.231,4.562,z],.231,2.463,"ffce89",True)
    for s in TWO:
        x=s*2.638
        for j in range(3):
            z=3.126-j*3.049
            with b.at([x,0,z]):
                b.lathe(O,[(0,.46),(.073,.462),(.108,.386),(.641,.438),(.652,.771),(.77,.764),(.775,0)],"945632",WOOD,61)
                for y,r in [(.117,.398),(.569,.442),(.68,.778)]:hoop(b,r,y,.011,"453127",METAL,51)
                b.barrier(0,0,1.569,1.572)
                for i in range(5):
                    with b.at(O,i*tau/5):
                        b.rod([0,0,1.059],[0,.409,1.059],.176,"946043",WOOD,s=.183,m=21,cap=True)
                        b.rod([0,.41,1.059],[0,.457,1.059],.197,"ac7142",WOOD,m=20,cap=True)
                        b.barrier(0,1.059,.471,.466)
                condiments(b,[0,.783,-.386])
                if j<2:
                    broth(b,[s*.274,.779,.133])
                    with b.at([-s*.251,.782,.114]):
                        tray(b,O,.347,.278,SUMI)
                        don(b,O,.108,.069,"7d3635",False)
                        b.rod([0,.044,0],[0,.063,0],.092,"773027",GLAZE,m=26,cap=True)
                        swirl(b,[0,.067,0],.064,.122,"efd7b8")
                        spoon(b,[.133,.025,0],"b0a28a",pi/2)
                else:menu(b,O,words="もろみ蔵")
    rectall(b,0,-5.327,7.47,.94,0,.846,"966342",WOOD)
    for i in range(27):
        x=(i-13)*.257
        jar(b,[x,.851,-5.346],U(.23,.38),choose(["532e29","645334","372b23"]),"醤油",.078)
    b.box([0,1.927,-6.022],[4.23,.723,.166],"633b2c",WOOD)
    b.label([0,1.962,-5.922],3.03,.462,"もろみ蔵",IVORY,ts='brush')
    points(b,meal=[1.348,.898,-1.036,-.566,0],beam=[1.173,2.427,.445,.261,0],
           lunch=[-.37,-3.467,-.068,-.128,0])
    return b


def pressed(b,p,stage=1):
    with b.at(p):
        b.box([0,.005,0],[.343,.01,.264],"a46a40",WOOD,bevel=.004)
        for s in TWO:
            b.box([s*.106,.016,0],[.03,.021,.248],"996342",WOOD)
        b.box([0,.033,0],[.267,.02,.159],PINE,WOOD)
        if stage!=0:
            b.box([0,.053,0],[.257,.019,.146],"f9efdb",PASTE,bevel=.003)
            b.box([0,.065,0],[.256,.009,.146],"c4866c",FOOD)
            b.box([0,.082,0],[.257,.028,.146],"f6eddb",PASTE,bevel=.002)
            for i in range(356):
                b.ellipsoid([U(-.127,.128),.095+U(-.002,.003),U(-.072,.072)],[.0042,.002,.0023],
                            C("ede0c9")*U(.957,1.094),PASTE,6,3,U(0,tau))
            for j in range(3):
                for k in range(38):
                    x=U(-.029,.029)+(j-1)*.085
                    b.ellipsoid([x,.1+U(-.001,.001),U(-.054,.054)],[.008,.0018,U(.001,.0029)],
                                choose(["d66543","dd9769","f0c88f","3e514c","e29f76"]),FOOD,6,3,U(0,tau))
        if stage!=2:
            for s in TWO:
                b.box([s*.134,.075,0],[.011,.103,.163],"dfb986",WOOD)
                b.box([0,.075,s*.078],[.271,.103,.009],"e1c18b",WOOD)
        if stage==0:
            for j in range(4):ribbon(b,[(j-1.5)*.06,.058,0],.067,.115,"dd9988",0)
        elif stage==2:
            for x in [-.043,.043]:b.box([x,.072,0],[.001,.059,.151],"bdb092",FOOD)


def bamboo_shade(b,p,w,h,c="a77448"):
    with b.at(p):
        for y in np.linspace(-h*.5,h*.5,round(h/.022)):
            b.rod([-w/2,y,0],[w/2,y,0],.0096,C(c)*U(.902,1.101),WOOD,m=6)
        for x in np.linspace(-w*.45,w*.45,max(3,int(w/.281))):
            b.rod([x,h*.5,.013],[x,-h*.5,.013],.0036,"624624",ROPE,m=6)
        b.rod([-w*.5,-h*.5,0],[w*.5,-h*.5,0],.028,OAK,WOOD,m=9)


def oshizushi():
    b=location("oshizushi","体験厨房　金澤寿し",[-.856,2.493,-.272,-.174,0],fov=58)
    w,d,h=9.081,8.342,2.901
    interior(b,w,d,h,wall="4d5d87",wood="552f27",planks="664234",lights=None,ceiling="713f2b",back=False)
    for x in [-2.61,.0,2.61]:
        for z in [-2.731,.0,2.73]:lightslot(b,[x,2.786,z],.897,.549,"fff1d4")
    b.box([0,1.466,-4.208],[w+.214,2.943,.193],"43557a",60)
    b.box([0,2.239,-4.108],[w,.094,.122],"70422d",WOOD)
    for i in range(4):
        x=-3.794+1.218*i
        screen(b,[x,1.193,-4.034],1.149,2.151,"613b28","f5e6ce",.241,.236)
        if i>0:bamboo_shade(b,[x,1.331,-3.929],1.168,1.948)
    b.box([1.097,1.332,-4.086],[.641,1.983,.095],"cab27d",WASHI)
    b.label([1.097,1.349,-4.026],.386,1.779,"金澤押し寿し","453026",vertical=True,ts='brush')
    for s in TWO:
        with b.at([4.421*s,0,0],-s*pi*.5):
            if s<0:
                for j in range(5):screen(b,[(j-2)*1.563,1.239,0],1.559,2.221,"664231","f4e9d8",.292,.249)
            else:
                for i in range(4):
                    hanging_art(b,[(i-1.5)*1.687,1.481,.078],1.587,1.273,choose(["ddb586","d6c9ae","eae1dc"]),"maple" if i%2 else "spring")
                table(b,[0,0,.498],6.741,.728,.738,"724437")
                for i in range(5):
                    x=(i-2)*1.211
                    jar(b,[x,.743,.562],.238,"865438","寿し酢",.064)
                    b.rod([x+.326,.742,.45],[x+.326,.882,.45],.169,PINE,WOOD,m=24,cap=True)
                    for y in [.763,.858]:b.ring([x+.326,y,.45],.169,.006,BRASS_DULL,BRASS,25,minor=5)
            for x in [-3.739,3.728]:
                sprig(b,[x,.016,.813],1.441);b.barrier(x,.813,.694,.717)
    for j in range(5):
        x=(j-2)*1.297
        with b.at([x,0,-1.049+(j-2)**2*.108],-(j-2)*.121):
            table(b,O,1.295,.954,.739,"6d382c")
            with b.at([0,0,-.799],pi):stool(b,O,.457,.431,.429,DARK,"5c443a")
            b.box([0,.742,0],[.92,.009,.623],"492125",URUSHI)
            pressed(b,[0,.748,.069],(j+1)%3)
            matcha(b,[.354,.75,-.07],"773328",.067,"c8b493")
            chop(b,[-.286,.751,.071],"312323",pi/2)
            b.box([.093,.758,-.214],[.243,.019,.068],IVORY,WASHI)
    for s in TWO:
        table(b,[s*2.703,0,2.459],1.563,1.071,.727,"733f2f")
        for j in TWO:stool(b,[s*2.691+.337*j,0,3.204],seat="675042")
        pressed(b,[s*2.71,.731,2.228],2)
        menu(b,[s*2.384,.731,2.562],words="金澤寿し")
    with b.at([0,0,4.056],pi):
        for j in range(6):
            screen(b,[(j-2.5)*1.334,1.186,0],1.321,2.332,"613522","bb9976",.461,.457)
    points(b,press=[.346,-.19,.345,-.775,0],bar=[-2.311,1.31,-.571,-.274,0],
           counter=[1.466,-2.834,2.724,-.193,0])
    return b


BRASS_DULL="937246"


def willow_tree(b,p,h=6.61,w=3.586):
    with b.at(p):
        b.tube([[0,0,0],[-.224,h*.308,.042],[-.455,h*.516,-.149],[.134,h*.816,-.107],[.29,h*.987,.187]],
               [.263,.229,.178,.092,.028],"675242",BARK,m=13,fac=5)
        for i in range(19):
            a=i*2.3996;s=U(.49,.968)*w
            top=V(s*sin(a),h*U(.812,1.142),s*cos(a))
            b.tube([[-.399,h*.511,0],top*[.269,.836,.294],top*[.752,1.013,.731],top],
                   [.096,.055,.038,.018],"624b34",BARK,8,4)
            for k in range(11):
                root=top+[U(-.443,.423),U(.022,.449),U(-.481,.439)]
                length=U(1.538,h*.771);t=np.linspace(0,1,29);bend=U(.116,.544)
                stem=root+np.stack([.097*np.sin(t*6+i)+t*bend*sin(a),-length*t,.154*np.cos(4*t+k)+t*bend*cos(a)],1)
                b.tube(np.vstack([top,stem]),.0081,"758443",BARK,4)
                for sign in TWO:
                    widths=U(.036,.105)*(np.sin(pi*t)**.633+.228)*(.546+.409*np.cos(t*pi*28))
                    q=stem+[.0,-.268,0]+sign*np.stack([widths*cos(a+k),t*0,widths*sin(a+k)],1)
                    colr=choose(["8fa64a","91ac4c","64893d","64833d","adc264","859b4e"])
                    b.grid([stem,q],colr,LEAF,extra=np.tile(.17+t*.836,2),shade=np.tile(.77+.271*t,2))


def upper_higashi(b,w,d,h,willow=True):
    # Interior level zero is upstairs. Street level and façades are a full floor below.
    z=-d/2
    b.box([0,-1.69,z],[w+.288,3.295,.313],"673e30",WOOD)
    b.box([0,h-.221,z],[w+.316,.548,.209],"4f312a",WOOD)
    for x in np.linspace(-w/2,w/2,max(4,round(w/1.809)+1)):
        b.box([x,h*.5,z],[.116,h,.162],"572e24",WOOD)
    b.box([0,.343,z],[w,.697,.114],"4f2c29",WOOD)
    b.box([0,.71,z],[w,.044,.262],"865043",WOOD)
    facing(b,[0,1.611,z],w,1.891,"b5d7dc")
    for s in TWO:
        lattice(b,[s*w*.398,1.562,z+.091],w*.197,1.732,"4e2e23",.074,.067,.024,2)
    rail(b,[-w/2,0,z-.023],[w/2,0,z-.023],.924,1.162,"44281f","7c4336")
    bed(b,0,z-13,110,42,"c9bcad",PAVING,-3.278)
    paver(b,0,z-4.061,45,8.601,-3.235,.672,"d4c3a9",brick=True)
    house(b,[.614,-3.227,z-9.327],7.293,7.91,2,"benigara",1,1,flowers=1)
    for s in TWO:
        house(b,[s*6.633,-3.226,z-9.238],5.918,6.408,2,"ginger" if s<0 else "sumi",1,2,flowers=1)
        house(b,[s*12.832,-3.226,z-8.741],6.291,7.006,2,"faded",1,3,flowers=1)
        with b.at([s*12.569,-3.227,z-.004],pi):
            house(b,O,12.677,7.21,2,"honey",1,4)
        with b.at([s*17.67,-3.205,z-4.21],-s*pi*.5):
            house(b,O,8.456,7.173,2,"rouge",1,2,flowers=1)
        for j in range(11):
            x=s*(19.121+j*.636)
            zz=z-U(1.276,19.71)
            bush_tree(b,[x,-3.239,zz],U(6.321,11.176),quality=.46)
        for j in range(5):
            house(b,[s*(j+.5)*6.536,-3.153,z-19.694],6.536,7.15,2,"ginger",1,j%5)
        b.box([s*14.617,1.792,z-23.837],[27.601,10.232,5.903],"ddceb0",60)
    if willow:willow_tree(b,[-1.634,-3.224,z-4.074],6.84,2.815)
    else:
        for s in TWO:bush_tree(b,[s*2.599,-3.24,z-4.847],7.462,kind=MAPLE if s>0 else LEAF,quality=1)
    b.metadata['sounds']['tree']=[[0,2,z-3.12]]


def parfait(b,p):
    with b.at(p):
        b.lathe(O,[(0,.052),(.006,.061),(.016,.014),(.047,.023),(.071,.117),(.15,.137),(.153,.129),(.081,.094),(.061,.014)],"cca67b",GLASS,35)
        hoop(b,.133,.151,.0022,"edd599",GLAZE,38)
        for i in range(29):
            a=U(0,tau);r=U(.018,.097)
            b.box([r*sin(a),.107+U(-.015,.023),r*cos(a)],[.034,.027,.03],
                  choose(["a07942","ead68c","d2c896","ce9956","e7d5a5"]),GLAZE,rot(a)@rx(U(-.6,.7)),.0041)
        for j,c in enumerate(["8c3643","a3a640","f4dfbd","fff4d9","804031"]):
            a=tau*j/5
            b.ellipsoid([.079*sin(a),.154,.079*cos(a)],[.044,.042,.041],c,PASTE,19,12,irreg=.095)
        swirl(b,[0,.152,0],.067,.132,"ffe3b8")
        # Gold leaf on a gently crumpled upright wafer.
        u,t=np.meshgrid(np.linspace(-.065,.065,21),np.linspace(.0,1,31))
        b.grid(np.stack([u-t*.061,.146+.172*t,.088-.043*t+.005*np.sin(u*137+t*16)+.012*np.cos(t*8)],2),
               "e8ba4f",BRASS,shade=(.863+.131*np.sin(u*181+t*23)))
        b.ellipsoid([.089,.227,.001],[.034,.039,.031],"c8382e",GLAZE,16,10)
        b.tube([[.089,.249,.001],[.099,.281,.001],[.127,.307,-.01]],.0028,"65562a",WOOD,6,5)


def yanagi():
    b=location("yanagi","茶房やなぎ庵",[1.264,2.291,.403,-.066,0],fov=59,ambient=(.914,.858,.818))
    w,d,h=8.914,9.223,2.852
    interior(b,w,d,h,wall="884741",wood="482829",planks="603426",lights=None,ceiling="4e2b21",back=False)
    upper_higashi(b,w,d,h)
    for j in range(5):
        x=(j-2)*1.65
        ceiling_lamp(b,[x,h,-3.638],.201,.709,"ffc66d")
        b.box([x,h-.071,0],[.109,.157,d],"4b2c28",WOOD)
    for s in TWO:
        with b.at([s*4.228,0,.326],-s*pi/2):
            bench(b,[0,0,.461],7.331,.45,"857261",1.031)
            for i in range(3):
                x=(i-1)*2.207
                ceiling_lamp(b,[x,2.74,1.357],.137,.712,"ffcb95",True)
                pedestal(b,[x,0,1.258],1.361,.918,"63382a")
                for j in TWO:stool(b,[x+j*.353,0,1.931],.467,.452,.438,"572e29","736452")
                if i%2==0:
                    parfait(b,[x-.292,.751,1.271])
                    glass(b,[x+.061,.749,1.516],"daa354",.168,.193,True)
                    cakeplate(b,[x+.381,.75,1.332],.302,.253,.017,"cab799",WOOD,18)
                    with b.at([x+.386,.762,1.325]):
                        b.slab(Polygon([(-.07,.046),(-.029,-.063),(.072,.043)]),0,.068,"553632",FOOD)
                        b.slab(Polygon([(-.07,.046),(-.029,-.063),(.072,.043)]),.068,.071,"d7a449",BRASS)
                        swirl(b,[.072,.0,-.046],.034,.062)
                    spoon(b,[x-.271,.751,1.539])
                else:
                    menu(b,[x,.752,1.123],words="やなぎ庵")
                    matcha(b,[x+.363,.752,1.395],"6a3b29")
            for i in range(4):
                screen(b,[(i-1.5)*1.739,1.657,.102],1.697,1.351,"462b22","78402d",.149,.619)
    for i in range(4):
        screen(b,[(i-1.5)*2.188,1.239,4.419],2.164,2.27,"59352a","dcc7ab",.333,.266)
    points(b,willow=[1.916,-3.467,.882,-.179,0],sweets=[-1.751,-1.698,1.663,-.546,0],
           windows=[-3.17,-3.957,-1.232,-.056,0],tea=[1.605,2.622,-1.149,-.477,0])
    return b


def dango(b,p,kind=0):
    with b.at(p):
        c=["c57528","723728","dfce9b","d8c18b"][kind%4]
        b.rod([0,.012,-.053],[0,.012,.074],.00238,PINE,WOOD,m=7)
        for i in range(2):
            b.ellipsoid([0,.018,-.029+i*.035],[.021,.02,.021],"f5e6c1" if kind%2==0 else "98a862",PASTE,16,9)
            if kind==0:
                b.ellipsoid([0,.025,-.029+i*.035],[.021,.0147,.021],c,GLAZE,15,7)
            elif kind==1:
                b.ellipsoid([0,.036,-.029+i*.035],[.021,.013,.019],c,PASTE,13,6,irreg=.123)
            else:
                for j in range(76):
                    b.ellipsoid([U(-.018,.018),.035+U(-.004,.004),-.029+i*.035+U(-.017,.017)],
                                [.003,.002,.002],C(c)*U(.77,1.1),PASTE,5,3)


def wagashi(b,p):
    with b.at(p):
        cakeplate(b,O,.346,.257,.026,"efd8ce",PORCELAIN,8)
        for i in range(3):dango(b,[(i-1)*.086,.012,.002],i)
        for i in TWO:b.box([i*.014,.026,-.084],[.026,.026,.031],"4e3429",PASTE,.126*i,bevel=.002)
        cup(b,[.249,0,.041],CINNABAR,"97b643",.043,.061,False)
        glass(b,[-.247,.0,-.082],"9fa969",.111,.138,True)
        swirl(b,[-.247,.131,-.082],.042,.083,"f1e7d3")
        spoon(b,[-.002,.0,.177],"736052")


def murakami():
    b=location("murakami","和菓子村上　長町店",[-1.019,1.655,-.313,-.179,0],fov=57)
    w,d,h=9.627,11.461,3.231
    interior(b,w,d,h,wall="eadebd",wood="926348",floor="tile",planks="d7c8b3",modern=True,lights="spot",
             ceiling="f1e3cf",front=False)
    b.box([0,1.523,-5.616],[w,2.911,.135],"e5ddc9",60)
    for i in range(4):
        hanging_art(b,[(i-1.5)*2.103,1.463,-5.503],1.935,1.214,["e4d7c6","d8d2bd","e9d3ac","d1cda5"][i])
    for j in range(2):
        for s in TWO:
            x=2.214*s;z=-3.731+j*2.911
            with b.at([x,0,z],.117 if j else -.11):
                b.lathe(O,[(0,.354),(.024,.362),(.054,.063),(.695,.063),(.71,.921),(.751,.933),(.756,0)],
                         "b48057",WOOD,m=48,scale=(1.162,.69))
                b.barrier(0,0,2.212,1.389)
                for a in [-2.736,-.548,.548,2.736]:
                    with b.at([1.292*sin(a),0,.946*cos(a)],a):stool(b,O,c="7a4e3d",seat="816645")
                if j:
                    with b.at([-.416,.759,.035]):wagashi(b,O)
                    with b.at([.425,.759,-.017],pi):wagashi(b,O)
                else:
                    glass(b,[-.244,.759,.0],"c3ad7c",.127,.159,True)
                    menu(b,[.203,.76,.013],words="白玉")
                ceiling_lamp(b,[0,3.228,0],.216,1.179,"ffe9be",True)
    # Wagashi cabinet and a row of gift boxes in the front retail zone.
    giftwall(b,[-4.278,0,2.924],pi/2,4.845,6,"gift","b98658")
    giftwall(b,[4.299,0,2.95],-pi/2,4.76,5,"gift","aa8159")
    for s in TWO:
        x=s*2.512
        rectall(b,x,2.37,2.652,1.109,.0,.634,"b18a67",WOOD)
        for y in [.649,.862]:
            b.box([x,y,2.37],[2.582,.022,1.012],"f7eee3",GLAZE)
            for i in range(9):
                for j in range(3):
                    with b.at([x+(i-4)*.27,y+.016,2.37+(j-1)*.294]):
                        b.box(O,[.204,.009,.172],"f2e9de",WASHI)
                        col1=choose(["7ca35f","eab1a6","fcdbad","b9794e","d9a263","73492d"])
                        b.ellipsoid([0,.027,0],[.046,.034,.05],col1,PASTE,17,9,irreg=.039)
                        medallion(b,[0,.061,0],.022,col(col1,IVORY,.49),6,FOOD)
                        b.box([0,.011,.098],[.101,.037,.006],"f6e6bf",PAPER,rx(-.296))
        for y in [.652,1.093]:
            b.box([x,y,2.37],[2.692,.018,1.152],"cae2ee",GLASS)
        for j in TWO:
            facing(b,[x,.859,2.37+.556*j],2.571,.452,"b9e4e7")
            for k in TWO:
                b.box([x+j*1.31,.874,2.37+k*.557],[.024,.464,.037],OAK,WOOD)
        b.barrier(x,2.372,2.792,1.264)
    shopfront(b,w,d,h,"和菓子　村上","764937",None,1.737,glass=2,modern=True,lantern=False)
    lane(b,w,d,h,24.621,5.357,'faded',True)
    points(b,tea=[-.829,.132,.922,-.58,0],case=[1.542,3.503,-.366,-.494,0],
           salon=[.071,-4.491,2.76,-.156,0],door=[-1.212,9.641,-.263,-.006,-.044])
    return b


def dumplings(b,p):
    with b.at(p):
        cakeplate(b,O,.29,.149,.017,"f6f3e9",PORCELAIN,22)
        for j in range(6):
            with b.at([(j-2.5)*.038,.018,0],-.15):
                b.ellipsoid([0,.011,0],[.022,.018,.046],"ecd3a4",PASTE,16,7)
                b.ellipsoid([0,.024,.002],[.018,.004,.037],"b0642b",FOOD,11,5,irreg=.145)
                for i in range(6):
                    b.ellipsoid([-.017,.017,(i-2.5)*.013],[.006,.008,.009],"f1d2a0",FOOD,8,4,.427)


def hachiban():
    b=location("hachiban","８番らーめん　駅西本町店",[.737,4.827,.138,-.099,0],fov=59)
    w,d,h=10.767,13.827,3.125
    interior(b,w,d,h,wall="e3d5bb",wood="88583b",floor="tile",planks="ccaf90",modern=True,lights="white",ceiling="e9e4d4",back=False)
    # Modern storefront and street.
    b.box([0,.354,-6.959],[w,.707,.189],"805638",WOOD)
    b.box([0,2.787,-6.952],[w,.71,.229],"cfbd98",60)
    for i in range(7):
        screen(b,[(i-3)*1.52,1.578,-6.959],1.513,1.878,"79533c","c9dfe6",2.21,2.624,True)
    bed(b,0,-24,159,62,"847e76",SLATE,-.139)
    for i in range(20):
        x=(i-9.51)*4.867;y=R.randint(2,4)
        b.box([x,y*1.658,-31.925],[4.889,y*3.331,7.731],
               choose(["d7c1a0","b78b7b","bdafa1","ccc1b5","a39488"]),60)
        for j in range(y):
            b.box([x,1.831+j*3.316,-28.016],[4.344,1.784,.098],"65808c",WINDOW)
            for t in TWO:b.box([x+t*.84,1.89+j*3.316,-27.955],[.057,1.851,.074],"9d9896",METAL)
        b.box([x,-.001,-22.41],[1.958,.016,.131],"edeae4",PAPER)
    for x in [-8,-3,4,9]:
        bush_tree(b,[x,-.108,-17.456],5.71,quality=1)
    for i in range(12):
        x=(i-5.52)*2.507
        b.box([x,-.111,-11.342],[.101,.016,5.381],IVORY,PAPER)
        b.box([x+.81,-.063,-8.954],[.712,.148,.186],"827b6a",STONE)
    with b.at([-5.275,0,.046],pi/2):
        rectall(b,0,2.698,10.575,.68,.001,.897,"855036",WOOD)
        over(b,[0,.984,2.784],10.763,.912,"dca265",WOOD,.094)
        b.box([0,1.164,2.341],[10.616,.398,.14],"865935",WOOD)
        b.box([0,2.79,2.089],[10.816,.743,1.612],"ddc791",60)
        for s in TWO:
            rectall(b,s*5.32,1.194,.198,2.781,0,h,"9e6a46",WOOD)
        for i in range(13):
            x=(i-6)*.782
            with b.at([x,0,3.558]):
                b.rod(O,[0,.531,0],.047,"a9a7a1",METAL,m=14)
                b.rod([0,.021,0],[0,.077,0],.169,"736959",METAL,m=17,cap=True)
                b.rod([0,.486,0],[0,.587,0],.214,"a3af8d",SILK,m=27,cap=True)
                b.barrier(0,0,.506,.506)
                if i%2:broth(b,[0,.991,-.741],True,i//2)
                else:condiments(b,[.01,.992,-1.018])
            b.box([x,.436,.494],[.772,.869,.979],"999d98",METAL)
            b.box([x,.903,.505],[.784,.079,1.017],"b2afa0",METAL)
            b.rod([x,.95,.497],[x,1.151,.494],.224,"a3a29c",METAL,m=17,cap=True)
            if i%2==0:
                litbar(b,x,2.384,2.11,1.37,.152)
                b.box([x,2.773,2.933],[1.155,.51,.061],"fff4db",MILK)
                b.label([x,2.768,2.981],1.011,.244,
                    ["野菜","塩","味噌","８番","餃子","炒飯","醤油"][i//2],CINNABAR,ts="brush")
        for x in [-4,-2,0,2,4]:
            b.box([x,1.686,.078],[1.982,1.451,.166],"bcb8a8",METAL)
            b.box([x,1.396,.253],[1.967,.054,.342],"a39d90",METAL)
            for j in range(8):
                jar(b,[x+(j-3.5)*.232,1.426,.331],U(.182,.289),choose(["f5eee0","af483c","724d33","d3994b"]),r=.061)
            for t in TWO:
                b.box([x+t*.51,2.132,.222],[.991,.614,.261],"c8bcae",METAL)
                for i in range(7):b.box([x+t*.509,1.962+i*.058,.367],[.809,.02,.036],"6e6458",METAL)
    for i in range(4):
        z=(i-1.5)*3.209
        x=2.916
        for s in TWO:
            with b.at([x,0,z+s*.917],pi if s>0 else 0):
                bench(b,O,3.285,.43,"91956c",1.106)
        pedestal(b,[x,0,z],3.279,1.136,"c8915d")
        condiments(b,[x+1.426,.751,z])
        menu(b,[x+1.452,.752,z+.284],words="８番餃子")
        if i in [1,2]:
            for j in [-1,0,1]:
                with b.at([x+j*.971,.751,z],0 if i==2 else pi):
                    broth(b,O,True,i+j)
                    dumplings(b,[.311,0,.065])
                    glass(b,[-.218,0,-.113],"d7d0b5",.112,.127)
    for i in range(4):
        with b.at([5.307,1.993,(i-1.5)*3.209],-pi/2):
            handbill(b,O,1.115,1.261,"８番らーめん","dea85d")
    points(b,corn=[.871,1.262,-1.879,-.605,0],bar=[-.925,2.459,1.147,-.243,0],
           menu=[.782,-4.763,2.718,-.108,0],front=[.422,-4.517,.017,-.012,0])
    return b


def coffee(b,p,style=1):
    with b.at(p):
        plate(b,O,.119,.016,"ede9df")
        cup(b,[0,.006,0],"f9eade","9f6841" if style else "492f24",.056,.092,True)
        if style:
            for j in range(7):
                x=np.linspace(-.031+.003*j,.031-.003*j,18)
                r=(.031-.003*j)
                z=(j-3)*.008+.012*(1-np.sqrt(np.maximum(0,1-(x/r)**2)))
                b.tube(np.stack([x,.085+x*0,z],1),.0019,"fbdeb0",PASTE,m=6)
            b.tube([[0,.086,-.027],[.001,.086,.012],[0,.086,.038]],.0019,"fbdeb0",PASTE,m=6)
        spoon(b,[0,.016,.08])
        plate(b,[-.26,.002,.0],.123,.027,"f3ece7")
        with b.at([-.259,.014,-.021]):
            b.slab(Polygon([(-.061,-.073),(.082,-.058),(-.019,.089)]),0,.046,"b6763e",PASTE)
            for j in range(8):
                b.ellipsoid([.068-j*.018,.051,-.051+.028*sin(j*.524)],[.016,.014,.041],
                            choose(["c48133","d69950","dcad62"]),GLAZE,11,6,rot(.09*j)@rz(.376))
            swirl(b,[-.057,.037,.041],.029,.038)
        glass(b,[.145,0,-.102],"c2bbb2",.101,.136)


def dripper(b,p):
    with b.at(p):
        b.lathe(O,[(0,.053),(.01,.066),(.076,.06),(.096,.049),(.138,.041),(.144,.043)],"d2e3e8",GLASS,m=31)
        b.lathe([0,.004,0],[(0,.053),(.011,.063),(.066,.053),(.067,0)],"613825",GLAZE,25)
        b.tube([[.03,.124,0],[.103,.134,0],[.108,.058,0],[.049,.046,0]],.008,DARK,WOOD,8,4)
        b.rod([0,.145,0],[0,.164,0],.108,"865331",WOOD,m=22,cap=True)
        b.lathe([0,.164,0],[(0,.03),(.017,.035),(.126,.097),(.127,.091),(.014,.028)],"a96535",BRASS,m=31)
        for i in range(22):
            x,z=cos(i*tau/22),sin(i*tau/22)
            b.rod([.035*x,.18,.035*z],[.098*x,.285,.098*z],.0029,"e79854",BRASS,m=5)
        b.rod([0,.211,0],[0,.265,0],.047,"45281e",PASTE,s=.081,m=21,cap=True)


def kanazawaya():
    b=location("kanazawaya","金澤屋珈琲店　本店",[.866,1.627,.291,-.077,0],fov=59)
    w,d,h=8.362,9.321,3.095
    interior(b,w,d,h,wall="eee2c5",wood="5b3928",floor="plank",planks="5d4439",modern=True,
             lights="spot",ceiling="d7c7ae",back=False)
    # Castle garden and rough ashlar of the castle embankment.
    b.box([0,.301,-4.715],[w+.086,.653,.163],"6e4531",WOOD)
    b.box([0,2.779,-4.717],[w+.083,.756,.176],"e7d8bf",60)
    for i in range(5):
        screen(b,[(i-2)*1.668,1.511,-4.659],1.668,1.896,"503425","b9ded2",1.737,2.021,True)
    with b.at([0,0,-4.761]):
        bed(b,0,-7.33,55,17,"698137",MOSS,-1.276)
        for j in range(6):
            for i in range(22):
                x=(i-11)*1.11+j%2*.559
                z=-6.163-j*.171
                rock(b,[x,-1.009+j*.563,z],[U(.838,1.04),U(.521,.742),.786],c=choose(["878573","9a9884","aba185"]),detail=1,moss=U(.066,.368))
        b.box([0,.214,-7.39],[25,3.864,1.409],"827d71",GRANITE)
        for i in range(17):
            x=(i-8)*1.109
            bush_tree(b,[x,2.191,-8.223],U(4.66,7.797),kind=CHERRY if i%2 else MAPLE,quality=.747)
        for i in [-6,-2,1,5]:
            bush_tree(b,[i,-1.151,-3.983],U(4.921,7.122),kind=MAPLE,quality=.746)
        for i in range(28):
            hedge(b,[U(-9,9),-.795,U(-4.73,-1.073)],[.912,U(.619,1.151),.983],quality=.636)
        for s in TWO:
            b.box([s*6.197,1.731,-4.419],[.517,6.327,10.09],"9a8062",WOOD)
    for side in TWO:
        for j in range(2):
            x=side*2.369;z=-3.198+j*2.634
            diner(b,[x,0,z],1.647,.93,"c99568",.734,"635047")
            with b.at([x+.262,.74,z+.109]):
                coffee(b,O,1 if j==0 else 0)
            menu(b,[x-.46,.735,z-.226],words="百万石")
            ceiling_lamp(b,[x,h,z],.151,.929,"fbd39b",True)
    # Fine cedar partitions in the second-floor salon.
    for s in TWO:
        b.box([s*1.276,1.401,-1.627],[.066,2.821,2.497],"cbad7e",GLASS)
        for z in np.arange(-2.899,-.39,.063):
            b.box([s*1.291,1.408,z],[.043,2.821,.017],"a07748",WOOD)
        b.barrier(s*1.29,-1.655,.201,2.556)
    bar_z=3.114
    rectall(b,0,bar_z,7.213,.754,0,1.023,DARK,WOOD)
    over(b,[0,1.073,bar_z],7.561,.896,"a36d43",WOOD)
    for i in range(7):
        x=(i-3)*.989
        stool(b,[x,0,bar_z-.823],.413,.401,.693,DARK,WINE,False)
        dripper(b,[x+.207,1.078,bar_z+.013])
        coffee(b,[x-.132,1.078,bar_z-.119],i%2)
    with b.at([0,0,4.186],pi):
        giftwall(b,O,0,7.907,6,"craft","583829")
    points(b,window=[-.47,-3.749,-.381,.086,0],latte=[.344,2.186,2.639,-.538,0],
           handbrew=[-1.371,2.084,2.824,-.379,0],rear=[.731,-3.427,2.843,-.057,0])
    return b


def cone(b,p,metal=False):
    with b.at(p):
        b.lathe(O,[(0,.004),(.116,.039),(.123,.048),(.169,.052),(.176,.049),(.162,.045)],"d18a3e",PASTE,m=27)
        for s in TWO:
            for j in range(12):
                a=j*tau/12+s*np.linspace(0,1.794,18)
                h=np.linspace(.016,.165,18);r=np.minimum(h*.293+.004,.05)+.001
                b.tube(np.stack([np.sin(a)*r,h,np.cos(a)*r],1),.00144,"edbb74",FOOD,5)
        swirl(b,[0,.171,0],.056,.114,"ffebb8")
        if metal:
            a,t=np.meshgrid(np.linspace(-1.74,1.74,34),np.linspace(0,1,39))
            r=.063*(1-t**2.88)+.0024*np.sin(a*16+t*31)+.003*np.sin(9*a-t*53)
            b.grid(np.stack([np.sin(a)*r,.172+.118*t,np.cos(a)*r],2),"edbf57",BRASS,shade=.798+.218*np.sin(a*18+t*43))
        b.rod([0,0,0],[0,.142,0],.014,"745348",METAL,m=17)
        b.rod([0,0,0],[0,.011,0],.059,"4b3935",URUSHI,m=22,cap=True)
        hoop(b,.045,.118,.003,"cba560",BRASS,22)


def ukeian():
    b=location("ukeian","金澤烏鶏庵　東山店",[-.225,7.204,-.004,.062,-.044],fov=59)
    w,d,h=6.429,8.353,3.058
    interior(b,w,d,h,wall="eee2c9",wood="644638",planks="8f6e53",lights="spot",front=False)
    shopfront(b,w,d,h,"烏 鶏 庵","493328",None,1.683,.862,2,False,False,False)
    lane(b,w,d,h,28.635,4.631,"tea")
    for s in TWO:
        with b.at([s*2.664,.027,-.692],-s*pi/2):
            giftwall(b,O,0,6.369,6,"gift","68432e")
    with b.at([0,0,-2.596]):
        cafe_fixture(b,O,4.146,"6c4026","烏骨鶏")
        for s in TWO:
            for y in range(5):plate(b,[.884*s,.976+.025*y,.052],.121,.031)
            for j in range(4):
                b.rod([s*(1.782+j*.207),.011,-1.177],[s*(1.782+j*.207),2.834,-1.177],.04,DARK,WOOD,m=13)
        b.box([0,1.012,-.02],[.985,.078,.687],"a49781",METAL,bevel=.014)
        b.box([0,1.184,-.176],[.943,.331,.211],"a5a197",METAL,bevel=.012)
        for x in (-.428,.0,.428):
            b.box([x,1.163,.118],[.031,.292,.19],"b4ab99",METAL)
        for i in range(28):
            b.box([(i-13.5)*.031,1.054,.207],[.014,.008,.19],"635e54",METAL)
        for j in range(2):
            x=.231*(1-2*j)
            b.box([x,1.651,-.021],[.427,.711,.489],"b6b3a0",METAL,bevel=.039)
            b.box([x,1.912,.225],[.395,.076,.084],"554a46",METAL)
            b.rod([x,1.431,.274],[x,1.661,.277],.031,"403333",METAL,m=11)
            b.rod([x,1.544,.294],[x,1.751,.438],.014,"4b4742",METAL,m=9)
    for j in range(2):
        with b.at([-1.371,0,.013+2.267*j]):
            rectall(b,0,0,1.793,1.211,0,.737,"a8754c",WOOD)
            b.box([0,.748,0],[1.861,.057,1.301],DARK,WOOD)
            for k in range(5):
                x=(k-2)*.352
                for i in TWO:
                    tray(b,[x,.784,i*.342],.324,.461,SOY)
                    for t in range(4):
                        z=i*.342+(t-1.5)*.092
                        b.box([x,.835,z],[.236,.091,.082],"edb856",PASTE,bevel=.004)
                        b.box([x,.886,z],[.236,.014,.083],"914722",FOOD,bevel=.004)
    with b.at([1.721,0,1.391]):
        table(b,O,1.237,1.921,.759,"c69965")
        for j in range(4):
            cone(b,[.093,.762,(j-1.5)*.436],j%2==0)
            glass(b,[-.398,.763,(j-1.5)*.436],"e4ae66",.126,.159,False,False)
            swirl(b,[-.398,.89,(j-1.5)*.436],.051,.076,"fee4a4")
    with b.at([0,0,d/2]):
        b.box([0,2.624,.177],[w,.654,.411],"4f382a",WOOD)
        b.box([0,2.612,.391],[2.973,.434,.057],"e8c58e",WOOD)
        b.label([0,2.618,.431],2.267,.374,"金澤烏鶏庵","443026",ts="brush")
        noren(b,[-.763,2.305,.233],3.633,.612,"f6f1dd","烏 鶏 庵",5,"362c28",breeze=.247)
        b.box([-1.653,.704,.494],[2.561,1.395,.832],"3e3029",WOOD)
        b.barrier(-1.653,.486,2.754,.996)
        b.box([-1.653,.917,.911],[2.333,.668,.054],"c99962",WOOD)
        b.label([-1.638,.977,.946],1.641,.324,"烏骨鶏かすていら","593622",ts="brush")
        for j in range(5):cone(b,[-1.653+(j-2)*.363,1.403,.576],j%2==1)
    points(b,soft=[.724,1.537,-1.624,-.579,0],cakes=[.423,1.827,1.906,-.484,0],
           counter=[.374,-.738,.184,-.137,0],case=[-1.341,5.481,.25,-.165,-.044])
    return b
