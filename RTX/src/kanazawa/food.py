"""Kitchen and teahouse visits on the 104 and 105 itineraries."""
from kitchen import *
from market import handbill,cafe_fixture
from workshops import gold_frame
from confections import (cream_ridge,herb,cafe_plate,scale_and_cone,kettle,grinder,paper_fan,
                         roast_jar,kutani,coffee_cabinet,service_end,pair_blinds,cafe_chair,ikebana,
                         matcha_flute,anmitsu,soft_cream)


def roast(b,p,gold=True):
    with b.at(p):
        don(b,O,.149,.095,"323038",True)
        for n,count in enumerate((15,11,6)):
            for j in range(count):
                with b.at(O,j*tau/count+n*.571):
                    ribbon(b,[0,.102+.009*n,.108-.042*n],.068-.009*n,.076,
                           C("bf5541")*U(.881,1.117),rz(.22)@rx(.217),False,sear=True)
        b.lathe([0,.128,0],[(0,.027),(.003,.03),(.012,.026),(.018,.022),(.024,.012),(.026,0)],
                "ef9f28",GLAZE,36)
        b.ellipsoid([-.008,.151,.009],[.0053,.0012,.0031],"ffde8c",GLAZE,14,5,rz(.221))
        if gold:
            for i in range(24):
                x=U(-.02,.021)
                dy=U(-.001,.002)
                z=U(-.016,.014)
                y=.154-(x*x+z*z)*18+dy
                with b.at([x,y,z],rot(i)@rx(.521*cos(i))):
                    u,v=np.meshgrid(np.linspace(-1,1,5),np.linspace(-1,1,4))
                    b.grid(np.stack([.0057*u,.0011*np.sin(4*u+2*v+i),.0046*v],2),"f6d168",BRASS)
        for j in range(18):
            a=j*2.4
            r=.037+.005*sin(j)
            b.ring([r*cos(a),.133+.001*cos(a),r*sin(a)],.0054,.00135,
                   "83a655" if j%2 else "a5ba5f",FOOD,12,4,rx(.561*cos(j)))
        chop(b,[0,0,.188],URUSHI_RED)


def beef_sides(b,p):
    with b.at(p):
        b.ellipsoid([.018,.014,0],[.016,.01,.013],"8fa14e",PASTE,14,7)
        for j in range(5):
            with b.at([-.019,.009+j*.003,.012*sin(j*2)],rot(j*.179)@rx(.18*cos(j))):
                b.ellipsoid(O,[.021,.0049,.012],"d5b466" if j%2 else "a47b49",FOOD,m=16,n=5)
        b.ring([.019,.02,0],.008,.0012,"b1b357",PASTE,16,4)


def beef_grill(b):
    for i in range(4):
        x=(i-1.5)*1.713
        with b.at([x,2.346,1.383]):
            b.box(O,[1.297,.464,.086],"372826",WOOD,bevel=.012)
            b.box([0,0,.043],[1.261,.422,.018],"c39d6b",BRASS)
            b.box([0,0,.051],[1.241,.406,.013],"56332a",WOOD)
            b.label([0,0,.064],1.041,.231,["炙り","能登牛","うし重","おしながき"][i],IVORY,ts="brush")
    for i in range(3):
        with b.at([-2.613+i*2.843,.935,.594]):
            b.lathe(O,[(-.041,.027),(-.036,.076),(.049,.083),(.066,.067),(.069,.062),(.063,.059),(.015,0)],
                    "49352c",URUSHI,32)
            for j in range(8):
                a=j*2.399
                b.rod([.038*cos(a),.0,.038*sin(a)],[.097*cos(a),.274+.041*sin(j),.097*sin(a)],
                      .0045,"bb884c",WOOD,m=8,cap=True)
    for j in range(3):
        with b.at([(j-1)*2.273,1.576,.097]):
            b.box([0,.631,0],[1.933,.579,.17],"87786b",METAL,bevel=.014)
            for k in range(7):
                b.box([0,.481+k*.053,.094],[1.797,.026,.049],"393432",METAL,rx(-.411))
    for j in range(5):
        with b.at([(j-2)*1.707,1.181,1.265]):
            b.box([0,.008,0],[.469,.024,.175],"5d3728",WOOD,bevel=.005)
            jar(b,[-.126,.021,0],.171,"503122","たれ",.039,"a67448")
            jar(b,[-.016,.021,0],.138,"b89b75","塩",.028,"553c32")
            for i in range(3):
                plate(b,[.116,.022+i*.013,0],.071,.019,"4e5849")


URUSHI_RED="8f3026"


def teraoka():
    b=location("teraoka","うし重てらおか",[.07,3.814,-.054,-.152,0],fov=60,ambient=(.979,.938,.907))
    w,d,h=5.251,11.053,2.86
    interior(b,w,d,h,wall="786a5e",wood="4f3931",floor="tile",planks="8e877d",modern=True,lights="spot",
             ceiling="b7a894",front=False)
    # The narrow eleven-seat counter and serving window.
    with b.at([-2.576,0,-.681],pi*.5):
        rectall(b,0,1.461,8.176,.743,0,.957,"59362d",WOOD)
        b.barrier(0,.963,8.319,2.449)
        beef_grill(b)
        over(b,[0,1.001,1.711],8.088,.812,"d4a16c",WOOD)
        b.box([0,1.091,1.256],[8.146,.161,.089],DARK,WOOD)
        b.box([0,1.177,1.259],[8.141,.042,.238],"cf9f69",WOOD)
        b.box([0,2.39,1.281],[8.045,.879,.114],"463331",WOOD)
        for x in [-3.973,3.973]:
            b.box([x,1.419,.676],[.148,2.865,1.296],"44302c",WOOD)
        for i in range(11):
            x=(i-5)*.711
            with b.at([x,0,2.47]):
                # Tuck the seat under the overhang. Keep the dishes fixed on the counter.
                stool(b,[0,0,-.108],.418,.431,.687,"4a3129","574036",hit=False)
                b.barrier(0,-.076,.501,.643)
                tray(b,[0,1.001,-.728],.631,.563,"6e4033")
                if i in (1,4,7,8):
                    roast(b,[.023,1.017,-.697],i!=8)
                    cup(b,[-.223,1.017,-.914],"463731","9c6f39",handle=False)
                    matcha(b,[.225,1.017,-.819],"523c36",tea="b99a63")
                    plate(b,[-.229,1.017,-.673],.066,.012,"80735d")
                    beef_sides(b,[-.229,1.018,-.673])
                    with b.at([.239,1.017,-.62]):
                        b.lathe(O,[(.0,.066),(.005,.067),(.026,.046),(.033,.02),(.042,.021),(.046,0)],
                                "56352a",URUSHI,32)
                        hoop(b,.062,.009,.00136,GILT,BRASS,27)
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
        if z>0:
            tray(b,[1.319,.749,z+.211],.554,.467)
            roast(b,[1.306,.764,z+.218])
            plate(b,[1.509,.766,z+.194],.069,.02)
            beef_sides(b,[1.509,.766,z+.194])
        else:
            table_caddy(b,[1.316,.748,z-.346],"tea")
            with b.at([1.307,.748,z+.251],-pi/2):
                chop(b,O,DARK)
                plate(b,[.051,.001,.117],.081,.02)
        glass(b,[1.688,.749,z+.241],"ac9267",.118,.147,coaster=True)
    b.box([.121,1.607,-5.471],[4.932,2.377,.141],"412d28",WOOD)
    b.label([.386,1.519,-5.385],2.725,.537,"能登牛　てらおか","edd4a5",ts="brush")
    shopfront(b,w,d,h,"てらおか","39251a",None,1.613,shift=.619,glass=2,modern=True,lantern=False,sign=False)
    noren(b,[.351,2.564,d/2+.266],3.32,.566,"b82b2a","うし重　てらおか",5)
    for x in np.arange(-w*.5,-1.27,.095):
        b.box([x,1.621,d/2+.217],[.05,3.263,.062],"453328",WOOD)
    lane(b,w,d,h,24.17,5.25,"sumi",True)
    storefront_clearance(b,w,d,24.17,1.613,.619,1.416,.774)
    b.barrier(11.873,d/2+.617,.627,.67)  # Projecting planter of the last adjoining shop.
    # Warm timber service ledge, wall-mounted air conditioner and entrance checkout.
    with b.at([-1.484,0,4.421],-.017):
        cash_counter(b,O,1.701,.599,.972)
        b.barrier(0,-.058,1.888,.997)
        b.box([0,.481,.329],[1.072,.374,.047],"4a2d24",WOOD,bevel=.012)
        b.label([0,.488,.362],.912,.136,"うし重　てらおか","ecd5a2",ts="brush")
    with b.at([-2.485,0,4.173],pi/2):
        split_ac(b,[0,2.476,.142])
        gallery_print(b,[0,1.762,.113],.877,.647,3)
        b.barrier(0,.032,1.24,.438)
    with b.at([2.516,0,4.305],-pi/2):
        for j in range(3):
            x=(j-1)*.409
            b.box([x,1.683,.068],[.364,.887,.051],"5d3f32",WOOD,bevel=.008)
            b.box([x,1.683,.099],[.316,.834,.017],"d2b184",WASHI)
            b.label([x,1.683,.11],.218,.76,["能登牛","うし重","炙り"][j],SOY,ts="brush",vertical=True)
        b.box([0,.914,.113],[1.471,.071,.33],"53372b",WOOD,bevel=.006)
        with detail_scope(b,"entry-vase"):small_vase(b,[0,.953,.107],.071,"688773",.318)
        b.barrier(0,.115,1.693,.684)
    with b.at([0,0,-5.249]):
        split_ac(b,[0,2.511,.0])
        for s in TWO:
            b.box([s*2.073,1.584,.071],[.421,1.427,.056],"ae8758",BRASS,bevel=.007)
            b.box([s*2.073,1.584,.102],[.389,1.39,.021],"734134",WASHI)
            b.label([s*2.073,1.584,.12],.277,1.133,"加賀百万石" if s<0 else "石川県産",IVORY,ts="brush",vertical=True)
        b.barrier(0,0,w,.438)
    for z in [-3.523,-.618,2.158,4.347]:
        b.box([.397,h-.034,z],[.561,.058,.399],"978575",METAL,bevel=.008)
        for i in range(8):b.box([.397,h-.069,z+.041*(i-3.5)],[.517,.016,.016],"554943",METAL)
    points(b,door=[-.653,9.288,-.161,.041,-.044],steak=[.469,.079,1.539,-.44,0],
           table=[.733,1.271,-.932,-.745,0],bar=[.572,-3.733,2.751,-.154,0])
    return b


def montblanc(b,p,c="aa6e43",sugar=True,close=True,featured=False):
    """Fine chestnut paste combed down a dark, rounded centre. The loose ends rest on the plate."""
    with b.at(p):
        cakeplate(b,O,.289,.278,.027,"383635")
        rng=detail_rng(b,"harizuri")
        b.lathe(O,[(.009,.055),(.019,.066),(.047,.068),(.085,.061),
                   (.121,.045),(.143,.024),(.147,.008),(.148,0)],C(c)*.669,PASTE,36)
        b.ellipsoid([0,.065,0],[.058,.049,.061],"68422c",PASTE,28,13,irreg=.044)
        # Nearby courses get a full second layer of fine threads. Distant servings have
        # the same physical outline, with a more economical arc sampling density.
        m=7 if close else 5
        t=np.linspace(-1,1,63 if featured else 39 if close else 28)
        for j in range(94):
            a=pi*j/94+U(-.013,.013)
            sweep=U(-.006,.006)
            curl=U(-.0048,.0048)
            lift=U(-.0022,.0025)
            width=U(.00077,.00139)
            tint=C(c)*U(.797,1.183)
            for layer in range(3 if featured else 2 if close else 1):
                rr=.072+.0033*layer+.0029*sin(2.377*j)
                angle=a+.579*layer+.082*np.cos(9*t+.101*j)+.038*np.sin(19*t+.073*j+.527*layer)
                r=rr*np.sin(pi*t*.5)+.015*t**13+.0038*np.cos(17*t+.161*j+layer)
                x=r*np.sin(angle)+.62*sweep+.0022*np.sin(27*t-j*.271)
                z=r*np.cos(angle)+.71*curl+.0026*np.cos(22*t+j*.181)
                h=.141+.0041*sin(.42*j)+lift+.0039*layer
                y=.011+h*np.cos(t*pi*.5)+.0031*np.sin(t*12+j)*(1-t*t)
                b.tube(np.stack([x,y,z],1),width*(1 if close else 1.317),tint,PASTE,m=m,cap=True)
        for j in range(44 if close else 27):
            a=rng.random()*tau
            t=np.linspace(0,1,27)
            theta=a+1.114*t+.107*np.cos(11*t+j)
            r=.066+.023*np.sin(pi*t)+.0091*np.sin(17*t+a)
            curve=np.stack([r*np.sin(theta),.01+.009*t**5+.004*np.sin(12*t+a)**2,r*np.cos(theta)],1)
            b.tube(curve,rng.uniform(.0009,.00142),C(c)*rng.uniform(.83,1.144),PASTE,m=6)
        for j in range(112):
            a=U(0,tau)
            radius=U(.081,.127)
            x,z=sin(a)*radius,cos(a)*radius
            y=.008+.096*max(0,max(abs(x),abs(z))-.111)
            size=U(.00072,.0018)
            b.ellipsoid([x,y+.00042,z],[size,.00068,.00121],"f9e8bf",PASTE,6,3,a=U(0,tau))
        if featured:
            with b.at([0,.158,0],.297):
                for j in range(14):
                    with b.at(O,j*tau/14):
                        fine_petal(b,O,.0032,.022,.005+.004*sin(j),0,"e0b628",PASTE)
                b.ellipsoid([0,.004,0],[.008,.004,.008],"e99f23",PASTE,20,7)
        if sugar:
            for j in range(11):
                with b.at([U(-.012,.013),.153+U(-.002,.0027),U(-.012,.012)],j*.74):
                    u,v=np.meshgrid(np.linspace(-1,1,5),np.linspace(0,1,8))
                    shard=np.stack([u*.0036*np.sin(pi*v)**.47,.0021*u**2+.003*np.sin(pi*v*2),v*.0193],2)
                    b.grid(shard,"f5cd5c",BRASS)


def chestnut_tea(b,p):
    with b.at(p):
        tray(b,O,.357,.248,"ae8051",WOOD)
        with b.at([.059,.016,.022],-.43):
            b.lathe(O,[(0,.039),(.008,.046),(.029,.073),(.067,.079),(.089,.062),(.094,.056),
                       (.101,.063),(.105,.054),(.103,.04),(.094,.04)],"d7cebb",PORCELAIN,36)
            b.lathe(O,[(.104,.052),(.111,.053),(.121,.022),(.123,.013),(.131,.014),(.134,0)],
                    "e4d7be",PORCELAIN,34)
            b.tube([[-.056,.041,0],[-.081,.063,0],[-.097,.092,0],[-.112,.101,0]],
                   [.019,.016,.012,.012],"d7cebb",PORCELAIN,24,5)
            b.tube([[.059,.055,0],[.098,.07,0],[.145,.088,0]],.017,"e2d4b6",PORCELAIN,24,4)
            b.rod([.143,.087,0],[.146,.088,0],.012,"795e49",GLAZE,m=24,cap=True)
        cup(b,[-.107,.017,-.032],"d4c7a9","916139",.037,.071,False,False)


def hakuro():
    b=location("hakuro","和栗白露",[-.767,2.582,-.38,-.162,0],fov=55)
    w,d,h=7.613,9.11,2.769
    # The lime-coloured floor has the same two finish samples per bay as the original mats.
    # Preserve the generator state used for the garden behind the translucent sliding screens.
    nx,nz=round(w/1.8),round(d/1.81)
    for i in range(nx):
        for j in range(2*nz):
            bed(b,((i+.5)/nx-.5)*w,((j+.5)/(2*nz)-.5)*d,w/nx,d/(2*nz),
                C("c8bcab")*U(.992,1.007),PAVING)
    interior(b,w,d,h,wood="59392b",wall="b4a08b",ceiling="634433",floor=None,lights="spot",garden=4.864)
    for side in TWO:
        # Continuous timber rail along the wall, ash chairs in the central aisle.
        with b.at([side*3.661,0,-.303],-side*pi*.5):
            b.box([0,.221,.352],[7.361,.417,.547],"ac794a",WOOD,bevel=.011)
            b.box([0,.445,.369],[7.426,.061,.592],"c69459",WOOD,bevel=.012)
            b.box([0,.834,.127],[7.426,.194,.064],"c69c64",WOOD,a=rx(-.081),bevel=.008)
            for ix in range(6):
                x=(ix-2.5)*1.227
                b.box([x,.575,.081],[.053,.678,.062],"7c5132",WOOD,bevel=.005)
                b.rod([x,.825,.142],[x,.825,.172],.009,"906d45",BRASS,m=24,cap=True)
            b.barrier(0,.281,7.62,.984)
        for j in range(3):
            x=side*2.182;z=-2.877+2.773*j
            with b.at([x,0,z]):
                b.box([0,.716,0],[1.49,.041,1.156],"d0b88f",WOOD,bevel=.007)
                b.box([0,.689,0],[1.441,.021,1.098],"b99b73",WOOD,bevel=.005)
                b.box([0,.016,0],[.739,.032,.686],"443b36",METAL,bevel=.012)
                b.rod([0,.026,0],[0,.694,0],.067,"302f31",METAL,m=32,cap=True)
                for y in (.033,.674):
                    b.rod([0,y,0],[0,y+.018,0],.123,"463d35",METAL,m=32,cap=True)
                b.barrier(0,0,1.73,1.339)
                if side<0 and j==2:
                    cafe_chair(b,[0,0,-.908],pi,"c6a06b","4b4847")
                else:
                    for s in TWO:
                        cafe_chair(b,[-side*.978,0,s*.311],-side*pi/2,"c6a06b","4b4847")
                for i in TWO:
                    # Preserve the original 17° close-up after raising the pale wood tabletop.
                    if side>0 and j==1 and i<0:
                        with b.at([-.468,.7365,.441],.105):
                            montblanc(b,O,"bf8b4a",featured=True)
                            spoon(b,[.199,0,.017],"ad906f",pi/2)
                            matcha(b,[-.209,0,.021],"64554a",.047,tea="925724")
                            chestnut_tea(b,[.054,0,-.362])
                        continue
                    with b.at([.374*i,.7365,.108 if i<0 else -.086],0 if i<0 else .123):
                        if j!=1 or side>0:
                            montblanc(b,O,"996536" if i>0 else "c08b43",close=j==1 or (side>0 and j==2))
                            spoon(b,[0,0,.198],"b8a984")
                            if i<0:chestnut_tea(b,[.021,0,-.345])
                            else:matcha(b,[-.226,0,.106],"5e4231",.056,tea="bfa36f")
                        else:menu(b,O,words="和栗白露")
                small_vase(b,[0,.7365,-.301],.034,"61534a",.072)
        b.barrier(side*3.674,0,.345,d)
    with detail_scope(b,"machiya"):
        for s in TWO:
            with b.at([s*.814,0,4.311],pi):
                screen(b,[0,1.193,0],1.627,2.282,"543322","5a4036",.079,.523)
                b.rod([s*.671,.757,.072],[s*.671,1.179,.072],.017,"a0855c",BRASS,m=24,cap=True)
                for y in (.782,1.146):
                    b.rod([s*.671,y,0],[s*.671,y,.078],.013,"a78a61",BRASS,m=24,cap=True)
            with b.at([s*2.716,0,3.975],pi):
                b.box([0,.059,0],[1.693,.118,1.041],"704b36",WOOD,bevel=.009)
                b.box([0,.121,0],[1.667,.024,1.018],"a8977c",STONE,bevel=.006)
                if s<0:
                    ikebana(b,[0,.134,0],.947)
                else:
                    b.box([0,.414,.0],[1.233,.58,.663],"6d4831",WOOD,bevel=.014)
                    over(b,[0,.742,0],1.33,.754,"a77e54",WOOD,.048,.009)
                    with b.at([0,1.605,-.391]):
                        hanging_art(b,O,.754,1.383,"e5d5b4","autumn")
                        b.label([-.253,.361,.074],.122,.541,"和栗白露",DARK,vertical=True,ts="brush")
                    with b.at([.123,.742,.033]):
                        b.rod([0,0,0],[0,.201,0],.123,"715039",WOOD,m=32,cap=True)
                        for j in range(4):hoop(b,.124,.039+j*.045,.0027,DARK,ROPE,32)
                        b.lathe(O,[(.172,.064),(.196,.093),(.221,.134),(.246,.157),(.248,.138),(.223,.097),(.204,0)],
                                "9d7442",WOOD,32)
                        for j in range(24):
                            r=.039+.077*rnd();a=j*2.399
                            b.ellipsoid([r*cos(a),.234+.454*(.106-r),r*sin(a)],[.023,.024,.022],
                                        choose(["6a321d","865333","723725"]),GLAZE,16,8,irreg=.093)
                    menu(b,[-.343,.742,.157],.229,.167,"能登栗")
                b.barrier(0,0,1.941,1.288)
        for x in np.linspace(-2.962,2.962,4):
            pair_blinds(b,[x,2.262,-4.399],1.942,.34)
        b.barrier(0,-4.465,w,.44)
        for x in (-2.938,2.938):
            b.box([x,2.376,-4.262],[.106,.197,.577],"664533",WOOD,bevel=.007)
    b.barrier(0,4.351,3.69,.628)
    points(b,silk=[1.854,1.114,.197,-.828,0],shoji=[-1.117,-1.652,-1.368,-.117,0],
           rear=[-.263,-3.738,2.897,-.221,0])
    return b


def renge(b,p,a=0):
    with b.at(p,a):
        # A deep elliptical porcelain spoon rises out of the stock and clears the rim.
        b.lathe(O,[(0,0),(.002,.016),(.012,.023),(.022,.027),(.025,.026),(.024,.024),
                   (.015,.021),(.006,.015),(.004,0)],"faf0de",PORCELAIN,32,scale=(.926,1.598))
        t,v=np.meshgrid(np.linspace(0,tau,17),np.linspace(0,1,22))
        width=.011-.002*np.cos(v*4.2)+.003*v**4
        y=.02+.052*v+.009*np.sin(pi*v)-.008*v**8
        q=np.stack([width*np.cos(t),y+.004*np.sin(t),.031+.122*v],2)
        b.grid(q,"f7eddb",PORCELAIN,smoothx=True)
        b.ellipsoid([0,.064,.153],[.015,.004,.011],"f7eddb",PORCELAIN,20,7,rx(.348))


def ramen_vegetables(b,rng):
    for j in range(18):
        a=j*2.399
        d=.068*sqrt((j+1)/18)
        with b.at([d*cos(a),.119-.013*d/.07,d*sin(a)],rot(a+.518)@rx(rng.uniform(-.337,.568))):
            u,v=np.meshgrid(np.linspace(-1,1,6),np.linspace(-1,1,9))
            x=.021*u*(1-.264*v**4+.119*np.cos(12*v+a))
            y=.006*(u*u+.591*np.sin(4*v+a)+.371*np.cos(8*u+a)*v**2)
            points=np.stack([x,y,.033*v],2)
            tint=["9fbd65","ccce74","83ad52","f0dca4","bdd483"][j%5]
            b.grid(points,tint,FOOD,shade=.946+.111*np.cos(2*u+v))
            b.tube(points[:,2]+[0,.0008,0],np.linspace(.0021,.0006,9),col(IVORY,tint,.44),PASTE,5)
    for j in range(27):
        a=rng.uniform(.0,tau)
        x,z=.063*cos(a),.053*sin(a)
        with b.at([x,.114+rng.uniform(.001,.012),z],rot(a+.492)@rx(rng.uniform(-.639,.512))):
            t=np.linspace(-1,1,11)
            q=np.stack([.004*np.sin(4*t+a),.005*np.sin(3*t),t*.035],1)
            if j%3:
                b.tube(q,np.linspace(.0023,.00115,len(q)),"f6e1ad",PASTE,6,cap=True)
                b.ellipsoid(q[0],[.0033,.0021,.0043],"d4b557",FOOD,7,4)
            else:
                b.grid([q+[-.003,0,0],q+[.003,.001,0],q+[.002,-.002,0],q+[-.003,0,0]],"ee853e",FOOD)
    for j in range(21):
        t=j*2.4;a=.03*sqrt((j+1)/21)
        b.ellipsoid([-.057+a*cos(t),.121+.007*cos(a*45),-.023+a*sin(t)],[.0063,.0052,.0049],
                    ["ffdb66","edb433","f9c443"][j%3],GLAZE,8,5,t)
    with b.at([.052,.119,.027],rot(-.212)@rx(.201)):
        u,t=np.meshgrid(np.linspace(0,tau,37),np.linspace(.001,1,10))
        q=np.stack([t*.044*np.cos(u),.011-.004*t**2+.0016*np.sin(3*u)*t,t*.038*np.sin(u)],2)
        b.grid(q[:,::-1],"ce9370",FOOD,shade=.982+.081*np.cos(u*3+t*20))
        b.grid([q[-1],q[-1]-[0,.009,0]],"924826",FOOD)
        t=np.linspace(0,1,61)
        r=.004+.033*t
        b.tube(np.stack([np.cos(t*11)*r,.012-.004*t*t,r*.849*np.sin(t*11)],1),
               .00223,"e9bd8b",PASTE,7)
    with b.at([-.017,.141,.014],rx(.149)@rz(.081)):
        a=np.linspace(0,tau,65)
        r=.032+.00111*np.cos(21*a)
        disk=np.stack((r*np.cos(a),0*a,r*np.sin(a)),1)
        b.grid([disk-[0,.008,0],disk,disk*.946+[0,.0012,0],disk*.003+[0,.0014,0]],
               "fff0df",PASTE,smoothx=True)
        for s in TWO:b.ring([0,.0029,s*.0097],.0099,.00277,"e3923b",FOOD,27,7)
    for i in range(14):
        x=rng.uniform(-.052,.022)
        z=rng.uniform(-.059,-.007)
        b.ring([x,.128+.003*sin(i),z],rng.uniform(.0036,.0061),.00129,
               "77a44d" if i%2 else "a2bf66",FOOD,12,4,rx(.417*cos(i)))


def broth(b,p,ramen=False,i=0):
    with b.at(p):
        don(b,O,.132,.096,"f8f2ec" if ramen else "3d2d26",False)
        table_vapour(b,[0,.092 if ramen else .083,0],.118,.277 if ramen else .223)
        if ramen:
            rng=detail_rng(b,"noodles")
            for y,r in [(.093,.132),(.062,.115),(.029,.083)]:
                hoop(b,r,y,.0033,"334f76",PORCELAIN,48)
            beverage(b,.089,.121,"c68b42" if i%2 else "d3b079",m=48)
            noodle_nest(b,[0,.09,0],.121,.012,"f8d88f")
            ramen_vegetables(b,rng)
            for j in range(23):
                a=j*2.37
                rad=rng.uniform(.087,.116)
                b.ellipsoid([rad*cos(a),.0895,rad*sin(a)],[.0021,.0007,.0017],"edc462",GLAZE,7,3)
            renge(b,[-.08,.087,-.012],-2.516)
        else:
            beverage(b,.081,.116,"925024",m=40)
            for j in range(22):
                a=U(0,tau)+np.linspace(0,tau*1.288,58)
                s=U(.526,.873)
                r=(.079+.032*np.sin(2*a+j)+.011*np.cos(4*a))*s
                y=.092+.016*np.sin(4.24*a+j)+.006*np.sin(a*11+j*.1)+.002*r/.12
                b.tube(np.stack([np.cos(a)*r,y,np.sin(a)*r],1),.0058,C("f7e3bd")*U(.91,1.061),FOOD,7)
            for j in range(18):
                b.ellipsoid([U(-.039,.04),.114,U(-.043,.04)],[.008,.007,.007],"986033",FOOD,m=8,n=5)
                b.ring([.038*cos(j*2.399),.121,.032*sin(j*2.399)],.0052,.00169,"698e41",FOOD,10,4,rx(.266*j))
        chop(b,[0,0,.172],WALNUT)


def cooperage(b,p,r,h,c="966037",brew=False,open_top=False):
    """Staves, scarf seams, double-wound bamboo lashings and a plank lid."""
    with b.at(p):
        n=38 if brew else (23 if r>.259 else 16)
        rng=detail_rng(b,"cedar")
        k=CEDAR if brew else WOOD
        b.lathe(O,[(0,0),(0,r*.872),(.991*h,r*.981),(.992*h,r*.911),(.071*h,r*.803),(.063*h,0)],C(c)*.694,k,2*n)
        for j in range(n):
            a=(j+np.linspace(.014,.986,4 if brew else 3))*tau/n
            x=np.sin(a);z=np.cos(a)
            rows=[]
            for y,rho in ((0,.896),(.021,.902),(.961,.997),(1,.988),(1,.912),(.96,.908)):
                rows.append(np.stack([r*rho*x,h*y+0*x,r*rho*z],1))
            # Order around +Z is reversed to present the outside face.
            b.grid(A(rows)[:,::-1],C(c)*rng.uniform(.886,1.123),k)
        for j,f in enumerate((.079,.289,.743,.933) if brew else (.114,.898)):
            radius=r*(.906+.097*f)
            if brew:
                hoop(b,radius,f*h,.039,"88633b",ROPE,72)
                for side in TWO:
                    t=np.linspace(0,tau,236)
                    rr=radius+.029+.0044*side*np.cos(47*t)
                    b.tube(np.stack([rr*np.sin(t),f*h+.021*side*np.sin(47*t),rr*np.cos(t)],1),
                           .0167,"c8a370" if side>0 else "b68b5d",ROPE,6)
                with b.at([0,f*h,0],.314+j*1.143):
                    for dx in np.linspace(-.042,.041,7):
                        b.rod([dx,-.046,radius+.048],[dx+.02,.046,radius+.047],.0063,"e5bf82",ROPE,m=7)
            else:
                b.lathe(O,[(h*f-.012,radius),(h*f-.01,radius+.007),(h*f+.01,radius+.007),
                           (h*f+.012,radius)],"ba915c" if r>.21 else "a4885e",BRASS,32)
        if open_top:return
        b.rod([0,h*.968,0],[0,h*.995,0],.925*r,c,WOOD,m=40,cap=True)
        if brew:
            for i in range(-5,6):
                x=i*r*.163
                d=2*sqrt((r*.91)**2-(abs(x)+.055*r)**2)
                b.box([x,h+.006,0],[r*.161,.042,d],C(c)*rng.uniform(.876,1.137),WOOD,bevel=.005)
            for s in TWO:
                b.box([0,h+.057,s*.428*r],[1.55*r,.071,.111],OAK,WOOD,bevel=.009)


def brewing_vat(b,p,s):
    with b.at(p):
        r,h=.854,1.923
        cooperage(b,O,r,h,"ab794c",True)
        # Mount the ladder radially on the aisle side of the stave wall.
        with b.at([.896*sin(s*.512),0,.896*cos(.512)],s*.512):
            b.barrier(0,.202,.729,.744)
            for side in TWO:
                b.beam([side*.237,.008,.467],[side*.237,h+.266,-.166],.069,.06,
                       "77442e",WOOD,bevel=.008)
            for j in range(8):
                y=.197+.236*j
                b.box([0,y,.469-.289*y],[.529,.041,.113],"bc8250",WOOD,bevel=.006)
        b.rod([.508*s,h+.083,.05],[.456*s,h+.843,-.736],.022,"ddaf6c",WOOD,m=24,cap=True)
        with b.at([.507*s,h+.102,.106],rx(.163)):
            b.lathe(O,[(0,0),(0,.108),(.143,.117),(.144,.102),(.018,.091),(.014,0)],PINE,WOOD,32)
            hoop(b,.116,.115,.006,"8d6741",ROPE,32)
        b.barrier(.049*s,.056,2.044,2.046)


def gallery_print(b,p,w,h,i):
    """Individual small landscape prints on spaced mounts, all local geometry."""
    with b.at(p):
        wood="765038"
        b.box(O,[w,h,.048],wood,WOOD,bevel=.007)
        b.box([0,0,.025],[w-.027,h-.028,.011],"eee5cf",WASHI)
        with b.at([0,.009,.032]):
            width=w*.778;height=h*.654
            b.box(O,[width,height,.004],["a5c4c1","c7c9bd","b6cdd5","dfbe98"][i%4],WASHI)
            b.ellipsoid([width*.259*cos(i),height*.193,.004],[height*.124,height*.124,.0018],"f6dcab",PAPER,24,6)
            for j,c in enumerate(("889f98","677d79","5a5d4f")):
                t=np.linspace(-.5,.5,23)
                y=height*(-.127*j+.113*np.cos(8*t+i+j*2.178)+.024*np.sin(33*t-i*j))
                z=0*t+.007+.003*j
                b.grid([np.stack((t*width,y,z),1),np.stack((t*width,y*0-height*.5,z),1)],c,WASHI)
            motif=i%4
            if motif==0:
                for n in range(4):
                    x=width*(.328*sin(n*1.726+i))
                    y=height*(-.328+.064*sin(n))
                    b.box([x,y,.017],[w*.109,h*.088,.005],"d6bc98",PAPER)
                    b.box([x,y+h*.046,.018],[w*.139,h*.023,.005],"473f37",PAPER)
            elif motif==1:
                for j in range(4):
                    x=width*(j-1.5)*.207;y=height*(-.315+.124*cos(i+j))
                    b.box([x,y,.019],[.005,h*.329,.002],"564635",PAPER)
                    for k in range(3):
                        b.ellipsoid([x,y+h*(.05+.083*k),.02+k*.001],[w*(.116-.021*k),h*.079,.002],
                                    ("afa071","80594a","bd7957")[(i+k+j)%3],WASHI,11,4)
            elif motif==2:
                for j in range(4):
                    y=height*(-.247+j*.153)
                    width1=width*(.616-j*.112)
                    b.box([-.011,y,.018],[width1*.588,h*.1,.002],"eedab6",WASHI)
                    b.box([-.011,y+h*.047,.021],[width1,h*.048,.003],"5c4441",WASHI)
                b.box([-.011,height*.31,.018],[.005,h*.144,.001],"69523c",PAPER)
            else:
                b.box([0,-.288*height,.018],[width,.407*height,.002],"698f97",WASHI)
                for j in range(2):
                    x=width*(j-.5)*.381
                    b.box([x,-.244*height,.02],[w*.183,h*.042,.002],"633b2c",PAPER)
                    b.box([x,-.044*height,.02],[.006,h*.293,.002],"633b2c",PAPER)
                    b.grid([[[x+.008,-.176*height,.022],[x+.116*w,-.176*height,.022]],
                            [[x+.008,.118*height,.022],[x+.016*w,.118*height,.022]]],"efe5d2",PAPER)

        for s in TWO:b.rod([s*w*.42,h*.5,-.004],[s*w*.42,h*.5+.315,-.04],.0029,"654334",ROPE,m=6)
        b.box([0,-h*.5-.092,-.003],[.185,.086,.009],IVORY,WASHI)
        for y in [-.079,-.104]:b.box([0,-h*.5+y,.002],[.12,.007,.003],"6a5744",PAPER)


def moromi_room(b,w,d,h):
    # White plaster panels between blackened beams, a pitched cedar roof and brick floor.
    eave=h-.819
    ridge=6.19
    shelter(b,0,0,w+.05,d+.057,ridge+.18)
    b.walk(rect(-w/2+.328,-d/2+.29,w/2-.328,d/2-.312))
    paver(b,0,0,w,d,step=.345,c="896e5a",brick=True)
    b.metadata["sounds"]={"shop":[[0,1.21,d*.482]],"wild":.041}
    beam="482e24"
    for s in TWO:
        for side in [True,False]:
            length=d if side else w
            n=11 if side else 9
            with b.at([s*w/2,0,0] if side else [0,0,s*d/2],-s*pi/2 if side else (pi if s>0 else 0)):
                b.box([0,eave*.5,-.096],[length+.174,eave,.196],"e1d6bf",60)
                if not side:
                    b.grid([[[-w/2,eave,0],[w/2,eave,0]],[[0,ridge,0],[0,ridge,0]]],"d9c8ab",60)
                    for x in np.linspace(-w*.443,w*.443,9):
                        b.box([x,(ridge+eave)*.5-abs(x)*.168,.042],[.106,ridge-eave-.336*abs(x),.108],beam,WOOD)
                for i in range(n+1):
                    x=length*(i/n-.5)
                    b.box([x,eave*.5,.047],[.123,eave,.121],beam,WOOD,bevel=.004)
                for y in [.178,.806,2.132,3.293,4.402]:
                    b.box([0,y,.061],[length,.116 if y>.3 else .293,.119],"5c3929",WOOD,bevel=.005)
                for j in ([-2,2] if side else [0]):
                    x=length*j/n
                    screen(b,[x,3.821,.141],.896,.992,beam,"cbdce2",.219,.947)
                    b.box([x-.922,3.826,.132],[.914,.969,.072],"69472e",WOOD,bevel=.009)
                    for k in range(7):
                        b.box([x-.922+(k-3)*.123,3.823,.179],[.102,.862,.031],
                              C("704627")*(.897+.11*sin(k+1)),WOOD)
                if side or s>0:
                    for j in range(-n//2+2,n//2):
                        if not side and abs(j)<2:continue
                        gallery_print(b,[length*j/n,1.507,.157],.701+.055*cos(j),.49+.041*sin(j),j+11*s+(4 if side else 0))
                if side:
                    b.box([0,2.489,.277],[length,.041,.054],"352e28",METAL)
                    for i in range(-4,5):
                        x=length*i/11
                        b.beam([x,2.482,.281],[x,2.412,.493],.024,.031,"392827",METAL)
                        with b.at([x,2.414,.489],rx(.371)):
                            b.rod([0,-.131,0],O,.067,"48382b",METAL,m=24,cap=True)
                            b.rod([0,-.134,0],[0,-.129,0],.058,"fff1ca",MILK,m=24,cap=True)
                        if i%3==0:b.light([x,2.218,.583],2.54,"ffe2b3",.336)
                elif s>0:
                    for dx in TWO:
                        screen(b,[dx*.574,1.164,.184],1.145,2.293,beam,"aa9984",.187,.419)
                        b.rod([dx*.129,.916,.251],[dx*.129,1.275,.251],.016,GILT,BRASS,m=16,cap=True)
                    b.box([0,2.606,.166],[2.413,.794,.054],beam,WOOD,bevel=.012)
                    b.label([0,2.601,.203],1.757,.429,"もろみ蔵",IVORY,ts="brush")
        for i in range(29):
            a=i/29;b1=(i+1)/29
            b.grid([[[s*w*.5*t,ridge+(eave-ridge)*t,z] for t in (a,b1)]
                    for z in [-d*.511,d*.511]],C("684632")*(.941+.087*cos(i*2.15)),CEDAR)
        for z in np.linspace(-d/2,d/2,19):
            b.beam([0,ridge-.053,z],[s*w*.501,eave-.056,z],.104,.119,beam,WOOD)
    b.box([0,ridge-.153,0],[.271,.234,d+.051],beam,WOOD)
    for z in [-4.871,-1.757,1.352,4.58]:
        b.box([0,4.292,z],[w,.312,.214],"39231f",WOOD,bevel=.009)
        for s in TWO:
            b.beam([s*w*.5,3.391,z],[s*3.215,4.261,z],.161,.184,DARK,WOOD)
            ceiling_lamp(b,[s*2.231,4.211,z],.219,2.012,"ffce89",True)
            b.rod([s*2.231,2.186,z],[s*2.231,2.346,z],.037,"453832",METAL,m=24,cap=True)
        b.box([0,5.187,z],[.163,1.816,.168],beam,WOOD)
    b.box([.073,2.172,1.352],[.225,4.354,.224],beam,WOOD,bevel=.013)
    b.box([.073,.136,1.352],[.292,.273,.29],"83776c",GRANITE,bevel=.023)
    b.barrier(.073,1.352,.545,.553)


def soy_bottle(b,p,i,h=.276,r=.053):
    with b.at(p):
        names=["醤油","大野","もろみ","木桶仕込","生醤油","淡口","杉樽"]
        hue=["593425","493629","372624","453226","784527"]
        jar(b,O,h,hue[i%5],names[i%7],r,["b4412f","854522","412a23","a37e49"][i%4])
        if i%3==0:
            hoop(b,r*.541,h*.863,.0033,"cba66f",ROPE,22)
            for s in TWO:
                b.tube([[0,h*.863,r*.523],[s*.023,h*.881,r*.594],[s*.024,h*.853,r*.631],
                        [0,h*.856,r*.541],[s*.011,h*.749,r*.887]],.0019,"d2b67e",ROPE,6,4)


def moromi_service(b):
    for s in TWO:
        brewing_vat(b,[s*3.482,0,-5.071],s)
    # Close the service zone right up to the wall so it cannot trap a visitor.
    b.barrier(0,-5.593,9.559,1.542)
    cash_counter(b,[0,0,-5.313],4.967,.77,.876)
    with b.at([0,0,-5.994]):
        b.box([0,2.887,.022],[3.007,.692,.11],"58331f",CEDAR,bevel=.016)
        b.label([0,2.909,.093],2.212,.419,"もろみ蔵",IVORY,ts='brush')
        for s in TWO:b.rod([s*1.167,3.111,.091],[s*1.167,3.523,.004],.007,"91683a",ROPE,m=8)
        b.box([0,1.288,.081],[4.702,2.45,.13],"493021",WOOD)
        for i in range(5):
            b.box([(i-2)*1.151,1.308,.243],[.077,2.45,.397],"765035",WOOD,bevel=.008)
        for row in range(4):
            y=.975+row*.511
            b.box([0,y,.275],[4.72,.048,.431],"8d5938",WOOD,bevel=.006)
            if row==3:continue
            for colno in range(4):
                x=(colno-1.5)*1.151
                with b.at([x,y+.024,.294]):
                    kind=(row*3+colno)%4
                    if kind<2:
                        for j in range(5):
                            i=j+row*5+colno*3
                            soy_bottle(b,[(j-2)*.186,0,.024*cos(i)],i,.31+.061*sin(i*2.348),.052+.011*cos(i))
                    elif kind==2:
                        for j in range(3):
                            with b.at([(j-1)*.337,0,.037]):
                                h=.241+.033*sin(row+j)
                                earthenware(b,O,.139,h,["4f3935","693f2a","957452"][(row+j)%3],3)
                                b.rod([0,h-.007,0],[0,h+.018,0],.105,"bf9561",WOOD,m=28,cap=True)
                                b.rod([0,h+.018,0],[0,h+.042,0],.026,"a8865d",WOOD,m=24,cap=True)
                                b.label([0,h*.518,.144],.117,.073,"味噌",IVORY,ts="brush")
                    else:
                        for j in TWO:
                            with b.at([j*.252,0,.0]):
                                for t in TWO:
                                    for y1 in (.043,.13):
                                        b.box([0,y1,t*.159],[.471,.078,.019],PINE,WOOD,bevel=.004)
                                    b.box([t*.223,.1,0],[.022,.201,.327],OAK,WOOD,bevel=.006)
                                for k in range(3):soy_bottle(b,[(k-1)*.127,.022,.021],j+row+k,.281,.046)
                                b.label([0,.098,.173],.239,.078,"大野醤油",DARK,ts="brush")
                    b.box([0,-.027,.212],[.245,.073,.014],"e8d7b3",WASHI,bevel=.003)
                    b.label([0,-.024,.221],.2,.052,["杉樽仕込","濃口醤油","加賀味噌","詰合せ"][kind],DARK)
    for i in range(4):
        soy_bottle(b,[-1.94+i*.209,.878,-5.379],i,.252+.029*cos(i),.056)
        plate(b,[-1.94+i*.209,.878,-5.092],.082,.026,IVORY)
        with b.at([-1.94+i*.209,.881,-5.092]):beverage(b,.011,.047,"633c24")
    menu(b,[.871,.88,-5.341],.328,.409,"醤油ソフト")
    for s in TWO:
        with b.at([s*2.632,2.446,-5.772],-.218*s):
            b.box(O,[.442,1.459,.024],"e4cc99",WASHI)
            b.label([0,0,.016],.317,1.26,"大豆と小麦" if s<0 else "発酵と熟成","622e1d",ts="brush",vertical=True)
            for j in TWO:b.rod([-.256,j*.729,0],[.256,j*.729,0],.021,DARK,WOOD,m=24,cap=True)
    # A narrow gallery table with folios, pottery and a small crate of sauces.
    for s in TWO:
        with b.at([s*4.526,0,.276],-s*pi/2):
            table(b,O,5.881,.497,.774,"75442d")
            for i in range(9):
                with b.at([(i-4)*.649,.775,0],.128*sin(3*i)):
                    if (i+s)%4==0:earthenware(b,O,.134,.286,"4c6258",4)
                    elif (i+s)%4==1:
                        for j in range(2):soy_bottle(b,[(j-.5)*.153,0,0],i+j)
                    else:
                        for k in range(3):b.box([0,.011+.022*k,.033],[.401,.021,.251],C(PINE)*(.891+k*.081),WASHI,cos(k+i)*.11,bevel=.003)
                        b.box([0,.069,.033],[.331,.002,.207],["76423a","384c4a","674c39"][i%3],PAPER)
                        with b.at([0,.074,.033],rx(-pi/2)):
                            b.label(O,.237,.098,"大野町",IVORY,ts="brush")
    with b.at([0,0,5.368],pi):
        shop_props(b,O,text="醤油の里")
    b.barrier(0,5.992,9.741,.381)
    for s in TWO:
        b.barrier(4.598*s,.295,.717,6.06)
        b.barrier(s*4.66,0,.34,12.434)


def moromi_table(b,p,s,j):
    with b.at(p):
        cooperage(b,O,.453,.668,"8e603d")
        b.lathe(O,[(.643,.431),(.661,.751),(.674,.771),(.733,.772),(.768,.753),
                   (.775,.708),(.776,0)],"96603d",WOOD,64)
        hoop(b,.771,.683,.009,"62402e",BRASS,56)
        # Subtle board joins and dark, inset plugs.
        for i in range(-4,5):
            x=i*.151
            dz=sqrt(.708**2-x*x)
            b.box([x,.776,0],[.0019,.0018,dz*2],"6d4327",WOOD)
            for side in TWO:b.rod([x,.774,dz*.931*side],[x,.777,dz*.931*side],.0064,"61432f",WOOD,m=10,cap=True)
        b.barrier(0,0,1.569,1.572)
        # Leave the two rear places free where the ladder reaches the floor.
        for i in ((0,1,4) if j==2 else range(5)):
            with b.at(O,i*tau/5):
                # Backless stools on the two aisle corners leave the original approaches clear.
                aisle=(j==0 and i==1 and s<0) or (j==1 and i==4 and s>0)
                backed=(i==1 or (i==4 and j%2)) and not aisle
                with b.at([0,0,1.059],0 if aisle else .043*sin(j*4+i+s)):
                    seat=["924f3f","a67a54","7c5146","a76d51"][(i+j+s)%4]
                    if backed:stool(b,O,.406,.382,.44,"63402a",seat,True,False)
                    elif (i+j)%3:round_stool(b,O,.414,.185,"8f5b39",False,seat)
                    else:
                        cooperage(b,O,.191,.416,"956b47")
                        b.lathe(O,[(.405,.164),(.412,.196),(.434,.199),(.448,.186),(.454,0)],seat,SILK,32)
                        hoop(b,.199,.43,.0027,C(seat)*.777,SILK,32)
                    if backed:b.barrier(0,.027,.512,.542)
                    else:b.barrier(0,0,.471,.466)
        condiments(b,[0,.779,-.386])
        if j<2:
            with b.at([s*.282,.778,.125],s*.183):
                tray(b,O,.394,.446,"754735",WOOD)
                broth(b,[0,.015,-.036])
                plate(b,[s*.126,.015,.107],.053,.016,"b1a689")
                with b.at([s*.126,.015,.107]):beverage(b,.008,.031,"61362a")
            with b.at([-s*.244,.778,.127],-.056*s):
                tray(b,O,.363,.319,SUMI)
                if (s<0)==(j==1):
                    don(b,[0,.014,0],.108,.069,"7d3635",False)
                    b.rod([0,.063,0],[0,.077,0],.092,"773027",GLAZE,m=32,cap=True)
                    soft_cream(b,[0,.076,0],.064,.122,"efd7b8")
                else:
                    cone(b,[0,.014,0])
                spoon(b,[.134,.015,0],"b0a28a",pi/2)
            glass(b,[s*.463,.779,-.193],"cda262",.086,.124,coaster=True)
        else:
            menu(b,[0,.778,.041],.201,.282,words="もろみ蔵")
            for t in TWO:
                plate(b,[t*.314,.778,.127],.083,.027)
                soy_bottle(b,[t*.31,.778,-.106],t+j,.187,.043)
                with b.at([t*.314,.778,.127]):beverage(b,.013,.053,"754631")


def moromi():
    b=location("moromi","醤油の里　もろみ蔵",[-1.307,3.934,-.367,-.069,0],fov=59)
    w,d,h=9.861,12.416,5.318
    moromi_room(b,w,d,h)
    for s in TWO:
        for j in range(3):
            moromi_table(b,[s*2.638,0,(3.126,.077,-2.813)[j]],s,j)
    moromi_service(b)
    points(b,meal=[1.348,.898,-1.036,-.566,0],beam=[1.173,2.427,.445,.261,0],
           lunch=[-.37,-3.467,-.068,-.128,0])
    return b


def sushi_toppings(b,p,stage):
    with b.at(p):
        # Three sections under the removable lid: striped mackerel, prawn and salmon.
        for j in (-1,0,1):
            with b.at([j*.082,0,0],j*.053):
                u,v=np.meshgrid(np.linspace(-1,1,15),np.linspace(-1,1,23))
                shape=1-.114*v**6
                y=.004+.0031*np.cos(1.444*u)+.0011*np.sin(7*v+u)
                skin=np.stack([.04*u*shape,y,.067*v],2)
                tint=["a9ada7","efa37f","e58157"][j+1]
                b.grid(skin,tint,FOOD,shade=.94+.051*np.cos(23*v+11*u))
                for edge in (skin[0],skin[-1],skin[:,0],skin[:,-1]):
                    b.grid([edge,edge*[1,0,1]-[0,.001,0]],C(tint)*.799,FOOD)
                if j:
                    for k in range(5):
                        t=np.linspace(-.034,.034,15)
                        z=(k-2)*.023+.22*t+.0024*np.sin(103*t)
                        line=np.stack([t,.00861-.0029*(t/.038)**2+.001*np.sin(z*103+t*23),z],1)
                        b.tube(line,.0011,"f6d6b9",PASTE,6)
                else:
                    for k in range(8):
                        x=.015+.007*cos(k*1.159)
                        z=.014*(k-3.5)
                        b.ellipsoid([x,.0088,z],[.0099,.0018,.0063],"fff2d4",PASTE,10,5,-.23)
                if j==-1:
                    b.grid(skin[:,:6]+[0,.00075,0],"506168",GLAZE)
                    for k in range(7):
                        b.ellipsoid([-.028,.007,.016*(k-3)],[.006,.0013,.0025],"364f57",FOOD,8,4,.57)
        with b.at([-.003,.009,.001],-.16):
            for i in range(7):
                a=.341*i-.706
                with b.at([.027*cos(a)-.033,.004,.038*sin(a)],-a*.96):
                    b.ellipsoid(O,[.015-.00064*i,.0087-.00069*i,.0093],
                                "dc724d" if i%2==0 else "f9af80",FOOD,15,6)
                    b.ellipsoid([0,.005,-.002],[.012-.0006*i,.0031,.0035],"fee0b4",FOOD,11,5)
            for s in TWO:
                b.ellipsoid([-.026+s*.007,.004,.046],[.0073,.003,.013],"c95434",GLAZE,12,6,s*.671)
        rng=detail_rng(b,"kinshi")
        for i in range(16):
            j=i%2*2-1
            x=j*rng.uniform(.059,.104)
            z=rng.uniform(-.04,.04)
            with b.at([x,.009+i*.00039,z],rng.uniform(-.968,.98)):
                t=np.linspace(-1,1,9)
                b.tube(np.stack((t*.018,.0019*np.cos(t*4+i),.003*np.sin(4*t)),1),
                       .00151,"f7c745" if i%3 else "ffe6a3",FOOD,6)
        for j in range(6):
            a=.942*j
            b.ellipsoid([.068+.013*sin(a),.017+.003*sin(j),.046+.011*cos(a)],
                        [.0046,.004,.0046],"ec7732",GLAZE,9,5)


def pressed(b,p,stage=1):
    with b.at(p):
        b.box([0,.005,0],[.343,.01,.264],"a46a40",WOOD,bevel=.004)
        for s in TWO:
            b.box([s*.106,.016,0],[.03,.021,.248],"996342",WOOD,bevel=.004)
        b.box([0,.033,0],[.267,.02,.159],PINE,WOOD,bevel=.004)
        if stage!=0:
            b.box([0,.053,0],[.257,.019,.146],"f9efdb",PASTE,bevel=.003)
            b.box([0,.065,0],[.256,.009,.146],"c4866c",FOOD,bevel=.002)
            b.box([0,.082,0],[.257,.028,.146],"f6eddb",PASTE,bevel=.003)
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
                b.box([s*.134,.075,0],[.011,.103,.163],"dfb986",WOOD,bevel=.003)
                b.box([0,.075,s*.078],[.271,.103,.009],"e1c18b",WOOD,bevel=.003)
                for t in TWO:
                    for i in range(4):
                        y=.036+i*.026
                        b.box([s*.135,y,t*.077],[.011,.013,.013],"bb8654",WOOD,bevel=.001)
                        b.rod([s*.114,y,t*.08],[s*.114,y,t*.083],.0026,"9b673a",WOOD,m=10,cap=True)
        if stage==2:
            for x in [-.043,.043]:b.box([x,.072,0],[.001,.059,.151],"bdb092",FOOD)
        else:
            for s in TWO:
                b.box([s*.143,.084,0],[.007,.023,.047],"be8f59",WOOD,bevel=.003)
        u,v=np.meshgrid(np.linspace(-1,1,9),np.linspace(0,1,30))
        leaf=np.stack([-.15+.303*v,.044+.0016*np.cos(u*2)+.002*v*v,
                       .071*u*np.sin(v*pi)**.64+.008*np.sin(v*5)],2)
        if stage==2:
            leaf[:,:,1]=.04351+.001*np.cos(u*2)
            leaf[:,:,2]*=1.571
        b.grid(leaf,"53834c",FOOD,shade=.945+.097*np.cos(v*34+u))
        b.tube(leaf[:,4]+[0,.00074,0],.0011,"91a961",FOOD,m=6)
        sushi_toppings(b,[0,.101 if stage else .052,0],stage)


def mold_lid(b,p):
    with b.at(p):
        b.box([0,.012,0],[.251,.024,.14],"e1bd88",WOOD,bevel=.004)
        for s in TWO:
            b.box([s*.068,.042,0],[.031,.046,.043],"ca985f",WOOD,bevel=.004)
            b.rod([s*.13,.012,0],[s*.121,.012,0],.0041,"886038",WOOD,m=16,cap=True)
        b.box([0,.067,0],[.186,.027,.038],"cf9959",WOOD,bevel=.006)
        for s in TWO:
            b.rod([s*.068,.079,0],[s*.068,.081,0],.0058,"a17142",WOOD,m=16,cap=True)


def makisu(b,p,w=.281,d=.217):
    with b.at(p):
        for i in range(32):
            z=d*((i+.5)/32-.5)
            b.rod([-w/2,.004,z],[w/2,.004,z],d*.0148,C("d3b073")*(1+.086*cos(i*1.836)),WOOD,m=9,cap=True)
        for x in np.linspace(-.428*w,.428*w,5):
            t=np.linspace(-.5,.5,65)
            z=t*d;y=.0066+.0012*np.cos(64*pi*t)
            b.tube(np.stack((0*t+x,y,z),1),.00122,"ede0bf",ROPE,m=5)
            b.ellipsoid([x,.005,d*.507],[.0038,.003,.0041],"dacdaf",ROPE,8,4)


def rice_tub(b,p,r=.144,full=True):
    with b.at(p):
        h=.121
        cooperage(b,O,r,h,"d7ac73",False,True)
        if full:
            b.ellipsoid([0,.082,0],[r*.906,.033,r*.906],"f4e5c9",PASTE,32,8)
            rng=detail_rng(b,"shari")
            for i in range(124):
                t=i*2.399;d=r*.899*sqrt((i+1)/124)
                y=.083+.033*sqrt(1-(d/(r*.923))**2)
                b.ellipsoid([d*cos(t),y,d*sin(t)],[.0046,.002,.0021],IVORY,PASTE,6,3,rng.random()*tau)
        with b.at([0,.127 if full else .11,0],rot(-.047)@rx(.089)):
            b.ellipsoid([.063,.0,0],[.066,.007,.042],"dcb681",WOOD,28,8)
            b.box([-.095,.0,0],[.223,.014,.03],"bf8f5a",WOOD,bevel=.005)


def sushi_tools(b,p):
    with b.at(p):
        b.box([0,.012,0],[.398,.024,.186],"d3a16d",WOOD,bevel=.009)
        with b.at([0,.028,.019],-.079):
            b.box([.106,.009,0],[.137,.017,.021],"412d25",WOOD,bevel=.006)
            b.box([.043,.009,0],[.018,.018,.023],"bcaa7e",BRASS,bevel=.005)
            b.grid([[[-.182,.01,.021],[.041,.01,.021]],[[-.123,.01,-.026],[.041,.01,-.026]]],
                   "aaada8",METAL)
            b.box([-.041,.008,.021],[.187,.004,.003],"656769",METAL)
            b.rod([.143,.016,0],[.143,.019,0],.0025,"e5ba71",BRASS,m=12,cap=True)
        for i in range(4):b.box([.04,.029+i*.008,-.062],[.25,.01,.045],"f8eddf",CLOTH,bevel=.003)
        for s in TWO:
            b.box([s*.151,.004,-.171],[.017,.011,.092],"774d39",WOOD,bevel=.004)
            b.box([s*.151,.043,-.171],[.011,.078,.017],"774d39",WOOD,bevel=.004)
        for j in range(3):
            b.box([.031,.045,-.201+.029*j],[.249,.089,.019],C(PINE)*(1-.036*j),WOOD,bevel=.004)


def wash_station(b,p):
    with b.at(p):
        rectall(b,0,0,1.698,.533,.056,.734,"8e8b80",METAL,.015)
        for s in TWO:
            b.box([s*.421,.421,.274],[.828,.551,.027],"aaaaa3",METAL,bevel=.009)
            b.box([s*.209,.611,.294],[.23,.022,.031],"5e605d",METAL,bevel=.006)
            b.box([s*.612,.798,0],[.513,.093,.582],"bfbdb6",METAL,bevel=.014)
            b.box([0,.804,s*.233],[.729,.081,.118],"b3b5b0",METAL,bevel=.014)
            b.box([s*.354,.784,0],[.024,.102,.346],"818580",METAL)
            b.box([0,.784,s*.171],[.693,.105,.027],"858c89",METAL)
        b.box([0,1.129,-.298],[1.723,.574,.014],"838c89",TILE)
        b.box([0,.732,0],[.684,.009,.323],"69777a",METAL)
        b.rod([.028,.735,.0],[.028,.738,.0],.039,"494d47",METAL,m=32,cap=True)
        for i in range(12):
            for j in range(4):
                b.box([(i-5.5)*.143,.916+j*.143,-.278],[.14,.141,.019],
                      C("c2d1ce")*(.977+.022*sin(3*i+5*j)),TILE,bevel=.003)
        b.tube([[0,.833,-.232],[0,1.016,-.232],[0,1.154,-.182],[0,1.186,-.065],[0,1.147,.02],
                [0,1.069,.04]],.014,"b9c2bf",METAL,m=24,fac=6,cap=True)
        b.rod([0,.837,-.232],[0,.937,-.232],.039,"838d90",METAL,m=24,cap=True)
        b.rod([0,.92,-.232],[.113,.944,-.194],.009,"b9c3c3",METAL,m=18,cap=True)
        with b.at([-.572,.846,-.127]):
            jar(b,O,.191,"e6e1c9",r=.048,top="58706c")
            b.rod([0,.191,0],[0,.237,0],.009,"79766d",METAL,m=18)
            b.box([.047,.233,0],[.123,.017,.029],"e8e6d7",PLAIN,bevel=.006)
        for i in range(7):
            plate(b,[.589,.845+i*.013,.014],.161,.028,"e8d9bf",m=32)
        b.box([0,1.689,-.263],[1.723,.054,.191],"634129",WOOD,bevel=.008)
        for i in range(8):
            jar(b,[(i-3.5)*.187,1.719,-.227],.173+.027*cos(i),["73472b","456d61","dad5c1"][i%3],r=.059)
        b.box([0,2.188,-.279],[1.638,.271,.098],"b88d5b",WOOD,bevel=.009)
        b.label([0,2.191,-.221],1.407,.201,"体験厨房　金澤寿し","413427",ts="brush")


def apron_rail(b,p):
    with b.at(p):
        b.box([0,1.82,.0],[2.185,.105,.089],"915c35",WOOD,bevel=.008)
        for i in range(4):
            with b.at([(i-1.5)*.508,1.845,.077]):
                tint=["254352","304953","355953","76322b"][i]
                b.rod([0,0,-.062],[0,.032,.071],.013,"af8b50",BRASS,m=18,cap=True)
                b.tube([[-.101,-.216,.014],[-.031,-.015,.024],[0,.021,.036],[.047,-.056,.027],
                        [.106,-.218,.013]],.0113,tint,CLOTH,m=8,fac=4)
                u,t=np.meshgrid(np.linspace(-1,1,17),np.linspace(0,1,21))
                def surface(x,y):
                    w=.119+.087*np.minimum(y*3.26,1)
                    return np.stack([w*x,-.191-y*(.814+.043*cos(i))+.012*np.cos(4*x)*y,
                                     .022+.015*np.sin(10*x+y*3+i)*(.367+y)+.017*y],2)
                b.grid(surface(u,t),tint,CLOTH,shade=.97+.061*np.sin(10*u+3*t+i))
                b.grid(surface(u*.663,.522+.18*t)+[0,0,.006],C(tint)*1.134,CLOTH)
                for side in TWO:
                    b.tube(surface(np.full((1,12),side),np.linspace(0,1,12)[None,:])[0],
                           .0029,C(tint)*.794,CLOTH,m=6)
                b.label([0,-.377,.049],.146,.053,"金澤寿し",IVORY,ts="brush")
                with b.at([0,-1.198,.047],.085*sin(i)):
                    b.box([0,0,0],[.334,.081,.213],"a36238",WOOD,bevel=.008)
                    for j in range(3):
                        b.box([0,.058+.023*j,0],[.264,.022,.177],C(tint)*(1+.214*j),CLOTH,.043*sin(i+j),bevel=.009)
        b.box([0,.576,.011],[2.175,.074,.238],"70432b",WOOD,bevel=.007)


def sushi_gallery(b):
    wash_station(b,[2.607,0,-3.783])
    b.barrier(0,-4.024,9.086,.514)
    b.barrier(0,4.058,9.086,.742)
    for s in TWO:
        b.barrier(s*4.42,0,.403,8.362)
        b.barrier(s*3.792,-3.661,1.318,1.236)
        b.barrier(s*3.702,3.625,1.393,1.03)
        b.barrier(s*2.628,3.47,1.723,.82)
    with b.at([0,0,3.966],pi):
        apron_rail(b,[0,0,.063])
        b.barrier(0,.093,2.411,.499)
        for s in TWO:
            x=2.637*s
            b.box([x,1.611,.057],[1.993,.948,.069],"663927",WOOD,bevel=.008)
            b.box([x,1.614,.104],[1.916,.873,.041],"e2cba3",WASHI)
            b.label([x,1.878,.131],1.345,.186,"祭りの押し寿し" if s>0 else "金沢の食文化",DARK,ts="brush")
            for j in range(4):
                with b.at([x+(j-1.5)*.442,1.479,.129]):
                    b.box(O,[.398,.41,.017],"f7ebcf",WASHI,bevel=.004)
                    b.label([0,-.104,.011],.311,.076,["木枠","酢飯","笹の葉","押し蓋"][j] if s>0 else
                            ["加賀の米","甘えび","しめ鯖","錦糸卵"][j],"563227")
                    with b.at([0,.058,.009],rx(.327)):
                        b.box(O,[.243,.025,.153],"936345",WOOD,bevel=.004)
                        b.box([0,.01,0],[.203,.034,.118],["ddb47a","f5ead2","607549","be8750"][j] if s>0 else
                              ["fff2d9","e79d7f","6b8085","edca58"][j],FOOD,bevel=.006)
    with b.at([-4.187,0,.097],pi/2):
        table(b,O,3.548,.422,.63,"794731")
        for j in range(4):
            with b.at([(j-1.5)*.843,.631,.0],-.061*cos(j)):
                if j%2:
                    tray(b,O,.618,.361,"663722",WOOD)
                    for i in range(3):earthenware(b,[(i-1)*.178,.013,0],.076,.203+.041*i,
                                                   ["728274","757985","875648"][(j+i)%3],i+3)
                else:
                    rice_tub(b,[-.164,0,0])
                    menu(b,[.137,0,.051],.208,.247,"酢飯" if j==0 else "押し寿し")
        b.barrier(0,-.134,3.834,.911)
    # Small lacquer cabinet beside the blue wall with staged moulds and dishes.
    with b.at([-2.138,0,-3.593]):
        rectall(b,0,0,2.793,.518,0,.46,"663822",WOOD)
        for s in TWO:b.box([s*1.357,.72,0],[.058,.512,.485],"835933",WOOD,bevel=.007)
        b.box([0,.948,0],[2.813,.064,.553],"966039",WOOD,bevel=.007)
        b.box([0,.693,.216],[2.649,.443,.015],"b9d3d4",GLASS)
        for j in range(6):
            x=(j-2.5)*.429
            if j%2:
                for i in range(4):plate(b,[x,.462+i*.016,.0],.149,.033,IVORY)
                mold_lid(b,[x,.981,0])
            else:
                rice_tub(b,[x,.462,0],.14,False)
                earthenware(b,[x,.982,0],.092,.17+.018*j,"618078",j)
        b.barrier(0,-.133,3.013,.986)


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
                    jar(b,[x,.743,.537],.238+.026*cos(i),"865438","寿し酢",.058)
                    rice_tub(b,[x+.326,.742,.45],.161,i%2==0)
                    sushi_tools(b,[x-.311,.739,.531])
                    makisu(b,[x+.332,.739,.741],.261,.152)

            for x in [-3.739,3.728]:
                sprig(b,[x,.016,.813],.892);b.barrier(x,.813,.869,.866)
    for j in range(5):
        x=(j-2)*1.297
        with b.at([x,0,-1.049+(j-2)**2*.108],-(j-2)*.121):
            table(b,O,1.207,.954,.739,"6d382c")
            with b.at([0,0,-.799],pi):
                stool(b,O,.457,.431,.429,DARK,"5c443a",hit=False)
                b.barrier(0,.017,.548,.599)
            b.box([0,.742,0],[1.159,.009,.77],"492125",URUSHI,bevel=.004)
            pressed(b,[0,.748,.069],(j+1)%3)
            matcha(b,[.354,.75,-.07],"773328",.067,"c8b493")
            chop(b,[-.286,.751,.071],"312323",pi/2)
            mold_lid(b,[.111,.747,-.236])
            makisu(b,[-.261,.748,-.246],.249,.159)
            if j%2==0:
                rice_tub(b,[-.463,.747,.059],.104)
            else:
                soy_bottle(b,[-.446,.749,.072],j,.139,.036)
            for i in range(3):
                b.box([.407,.755+i*.016,.194],[.224,.018,.091],C("eadeca")*(1+.028*i),CLOTH,.034*i,bevel=.007)
            b.box([.407,.796,.194],[.04,.003,.092],WINE,WASHI)
    for s in TWO:
        table(b,[s*2.703,0,2.459],1.563,1.071,.727,"733f2f")
        for j in TWO:stool(b,[s*2.691+.337*j,0,3.204],seat="675042")
        pressed(b,[s*2.71,.731,2.228],2)
        menu(b,[s*2.384,.731,2.562],words="金澤寿し")
        makisu(b,[s*2.409,.729,2.191],.192,.272)
        mold_lid(b,[s*2.71,.729,2.556])
        rice_tub(b,[s*3.124,.729,2.213])
        sushi_tools(b,[s*3.154,.73,2.697])
    with b.at([0,0,4.056],pi):
        for j in range(6):
            screen(b,[(j-2.5)*1.334,1.186,0],1.321,2.332,"613522","bb9976",.461,.457)
    sushi_gallery(b)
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
    # The matcha parfait and the gold-foil anmitsu are separate courses in the shop.
    with b.at(p),detail_scope(b,"tea-salon"):
        tray(b,O,1.161,.638,"352422")
        matcha_flute(b,[-.322,.014,-.041])
        anmitsu(b,[.278,.014,-.021])
        spoon(b,[-.311,.014,.158],"918578")
        spoon(b,[.292,.014,.203],"a63829",.073)
        glass(b,[.01,.014,-.188],"a04c22",.121,.16,ice=True,r=.046,coaster=True)
        b.lathe([.01,.018,-.188],[(.014,.028),(.019,.034),(.109,.039),(.112,.038),(.113,0)],
                "9d5328",GLAZE,36)
        with b.at([.01,.018,-.188]):beverage(b,.113,.039,"98542e")
        with b.at([-.019,.014,.122],-.122):
            plate(b,O,.093,.019,"d5b575")
            b.slab(Polygon([(-.057,.04),(-.018,-.058),(.067,.039)]),.006,.015,"8a5830",PASTE)
            b.slab(Polygon([(-.057,.04),(-.018,-.058),(.067,.039)]),.015,.045,"583531",FOOD)
            b.slab(Polygon([(-.057,.04),(-.018,-.058),(.067,.039)]),.045,.055,"ac754a",PASTE)
            b.slab(Polygon([(-.057,.04),(-.018,-.058),(.067,.039)]),.055,.058,"d6a451",BRASS)
            cream_ridge(b,[.047,.006,-.032],.022,.038)


def yanagi_case(b,p,w):
    with b.at(p,pi),detail_scope(b,"salon-case"):
        b.box([0,1.356,0],[w,2.748,.288],"422822",WOOD,bevel=.007)
        b.box([0,1.556,.161],[w-.136,1.86,.063],"46362d",WOOD,bevel=.005)
        for s in TWO:
            b.box([s*(w/2-.037),1.533,.311],[.072,1.923,.338],"341e1b",WOOD,bevel=.006)
            b.box([s*w*.232,.321,.255],[w*.45,.539,.317],"503127",WOOD,bevel=.007)
            b.rod([s*.116,.36,.409],[s*.116,.36,.441],.024,"bf975a",BRASS,m=24,cap=True)
        for j in range(4):
            y=.611+j*.621
            b.box([0,y-.017,.307],[w-.071,.034,.335],"39241f",WOOD,bevel=.005)
            b.box([0,y-.043,.399],[w-.204,.017,.038],"ffe09a",MILK,bevel=.004)
            if j==3:continue
            for i in TWO:
                x=.218*w*i
                if i==(-1 if j==1 else 1):
                    with b.at([x,y+.246,.312],rx(pi*.396)):
                        plate(b,O,.245,.042,("855c2b","2d514c","7d3b27")[j])
                        hoop(b,.182,.021,.0043,GILT,BRASS,36)
                        for k in range(7):
                            with b.at(O,k*tau/7):
                                with b.at([0,.024,.107]):
                                    b.ellipsoid(O,[.028,.004,.064],("d7a244","f4dfaa","d7995f")[j],
                                                GLAZE,18,6,rx(-.052))
                        b.ellipsoid([0,.024,0],[.034,.007,.034],GILT,BRASS,20,6)
                    for q in TWO:
                        b.beam([x+q*.139,y,.422],[x+q*.087,y+.151,.259],.021,.021,"a48649",BRASS,bevel=.003)
                else:
                    for k in TWO:
                        roast_jar(b,[x+.138*k,y,.316],(j*7+k+12)%18)
        b.box([0,1.524,.469],[w-.145,1.821,.007],"afc4c9",GLASS)
        b.barrier(0,.203,w+.163,.824)


def yanagi():
    b=location("yanagi","茶房やなぎ庵",[1.264,2.291,.403,-.066,0],fov=59,ambient=(.914,.858,.818))
    w,d,h=8.914,9.223,2.852
    interior(b,w,d,h,wall="9d483d",wood="382321",planks="674132",lights=None,ceiling="684932",back=False)
    # Recess the sash beyond the sill, with solid reveals at both ends.
    upper_higashi(b,w,d+.248,h)
    b.box([0,.018,-d/2-.061],[w,.058,.181],"603a2d",WOOD,bevel=.005)
    b.box([0,h-.039,-d/2-.061],[w,.106,.183],"4f3025",WOOD)
    for side in TWO:
        b.box([side*(w/2-.046),h/2,-d/2-.047],[.116,h,.236],"532a20",WOOD,bevel=.006)
    for j in range(5):
        x=(j-2)*1.65
        ceiling_lamp(b,[x,h,-3.638],.201,.709,"ffc66d")
        b.box([x,h-.071,0],[.109,.157,d],"392622",WOOD)
    # Indigo runner and a low-contrast overlapping wave stitch under the side chairs.
    for s in TWO:
        with b.at([s*2.904,0,.237]):
            b.box([0,.007,0],[2.158,.012,7.199],"414553",CLOTH,bevel=.004)
            for q in TWO:
                b.box([q*1.028,.013,0],[.035,.002,7.131],"b39e84",SILK)
                b.box([q*.991,.013,0],[.007,.002,7.131],"9e8e75",SILK)
            for j in range(19):
                for i in range(5):
                    with b.at([(i-2)*.388+(.046 if j%2 else -.042),.014,(j-9)*.363],pi*(j%2)):
                        a=np.linspace(-1.328,1.328,17)
                        for r in (.13,.161):
                            b.tube(np.stack([r*np.sin(a),a*0,r*np.cos(a)-.111],1),.0031,
                                   "786d62" if i%2 else "76747c",SILK,m=4)
        with b.at([s*4.228,.013,.326],-s*pi/2):
            bench(b,[0,0,.461],7.331,.45,"71614e",.996)
            b.barrier(0,.221,7.626,1.251)
            for i in range(3):
                x=(i-1)*2.207
                ceiling_lamp(b,[x,2.74,1.357],.137,.712,"ffcb95",True)
                pedestal(b,[x,0,1.258],1.361,.918,"543630")
                for j in TWO:cafe_chair(b,[x+j*.353,0,1.811],0,"39231f","937d62","cross")
                if i%2==0:
                    parfait(b,[x,.748,1.266])
                else:
                    menu(b,[x,.748,1.123],words="やなぎ庵")
                    with b.at([x+.316,.748,1.399]):
                        tray(b,O,.438,.281,"3d211c")
                        matcha(b,[.084,.014,0],"6a3b29")
                        plate(b,[-.103,.014,0],.077,.016,"e5d7b8")
                        with detail_scope(b,"tea-small"):
                            floret(b,[-.1,.035,0],.043,"e5a89b",k=PASTE)
                    with detail_scope(b,"tea-vase"):small_vase(b,[x-.371,.748,1.136],.039,"6f6751",.177)
            # Red plaster divided by lacquered posts, transom and dark slats.
            for i in range(4):
                left=(i-1.5)*1.766
                b.box([left,1.732,.078],[1.75,1.428,.066],"a13e31",60)
                for q in range(18):
                    b.box([left+(q-8.5)*.092,1.983,.132],[.023,1.069,.04],"492621",WOOD)
                b.box([left,1.453,.143],[1.739,.047,.066],"351f1c",WOOD)
            for i in range(5):
                b.box([(i-2)*1.766,1.39,.148],[.091,2.78,.129],"392623",WOOD,bevel=.005)
    with detail_scope(b,"return-wall"):
        yanagi_case(b,[0,0,4.427],2.011)
        for s in TWO:
            with b.at([s*2.649,0,4.402],pi):
                for j in TWO:
                    x=.802*j
                    screen(b,[x,1.194,.036],1.589,2.393,"432c28","b78460",.092,.59)
                    for k in range(16):
                        b.box([x+(k-7.5)*.092,1.163,.093],[.037,2.215,.044],"39201c",WOOD)
                    b.rod([x-.676*j,.871,.132],[x-.676*j,1.241,.132],
                          .014,"b7a179",BRASS,m=24,cap=True)
            b.barrier(s*2.724,4.409,3.642,.522)
        b.barrier(0,-4.639,w,.322)
        for sign in TWO:
            with b.at([sign*4.207,1.469,-3.746],-sign*pi/2):
                hanging_art(b,O,.543,1.261,"bda16d","autumn")
            b.barrier(sign*4.196,-3.853,.378,1.066)
    points(b,willow=[1.916,-3.467,.882,-.179,0],sweets=[-1.751,-1.698,1.663,-.546,0],
           windows=[-3.17,-3.957,-1.232,-.056,0],tea=[1.605,2.622,-1.149,-.477,0])
    return b


def dango(b,p,kind=0):
    """Small skewers of rice dumplings, red bean paste, toasted flour and matcha."""
    with b.at(p):
        rng=detail_rng(b,"mitarashi")
        b.rod([0,.018,-.055],[0,.018,.089],.00284,PINE,WOOD,m=12,cap=True)
        b.rod([0,.018,.066],[0,.018,.091],.00309,"d6a575",WOOD,m=12,cap=True)
        for i in range(2):
            center=-.028+i*.038
            with b.at([0,0,center]):
                b.lathe(O,[(.001,.011),(.004,.017),(.011,.021),(.021,.022),(.029,.02),
                           (.035,.016),(.038,.009),(.039,0)],"f3e2b9" if kind!=1 else "91a44b",PASTE,28)
                if kind==0:
                    # Gloss flows down the same flattened dumpling profile.
                    a,u=np.meshgrid(np.linspace(0,tau,37),np.linspace(0,1,11))
                    t=u*(pi*.617+.331*np.sin(4*a+1)+.193*np.cos(7*a))
                    r=.0227*np.sin(t)
                    y=.02+.0208*np.cos(t)
                    b.grid(np.stack([r*np.sin(a),y,r*np.cos(a)],2),"ca7828",GLAZE,
                           smoothx=True,shade=.95+.061*np.sin(5*a+t*6))
                    b.ellipsoid([.003,.002,.006],[.023,.002,.023],"b5621f",GLAZE,24,6)
                    for j in range(14):
                        a=rng.random()*tau;v=rng.uniform(.091,1.241)
                        b.ellipsoid([.0226*cos(a)*sin(v),.02+.0206*cos(v),.0226*sin(a)*sin(v)],
                                    [.00088,.00077,.0014],"f5bf68",GLAZE,7,4,a)
                elif kind==1:
                    b.ellipsoid([0,.039,0],[.022,.012,.022],"65322a",PASTE,24,11,irreg=.089)
                    for j in range(33):
                        a=j*2.399;t=rng.random()**.5
                        x,z=.0192*t*cos(a),.0187*t*sin(a)
                        y=.039+.0115*sqrt(1-t*t)
                        b.ellipsoid([x,y,z],[.0038,.0023,.0048],rng.choice(["733428","622922","512221","813e2c"]),
                                    PASTE,8,5,a)
                elif kind==2:
                    for j in range(76):
                        a=U(0,tau);v=U(.064,1.383);size=U(.0013,.0029)
                        b.ellipsoid([.0218*cos(a)*sin(v),.021+.0189*cos(v),.0217*sin(a)*sin(v)],
                                    [size,.00142,.0021],C("dab377")*U(.751,1.12),PASTE,6,4,a)
                else:
                    b.ellipsoid([0,.034,0],[.021,.011,.021],"697832",PASTE,24,10)
                    for j in range(28):
                        a=rng.random()*tau;r=rng.uniform(.001,.019)
                        b.ellipsoid([r*cos(a),.034+.011*sqrt(1-(r/.021)**2),r*sin(a)],
                                    [.0033,.00131,.0027],rng.choice(["80903e","647431","a4a14c"]),PASTE,8,4)


def wagashi(b,p):
    with b.at(p):
        # Octagonal Nagamachi tasting plate, blue striped tea cup and the full row of skewers.
        cakeplate(b,O,.361,.286,.026,"eed9cd",PORCELAIN,8)
        for i in range(4):
            with b.at([(i-1.5)*.07,.008,.029+.0034*sin(i*2.113)],.083*(-1)**i):
                dango(b,O,i)
        cup(b,[-.014,.008,-.078],"f2ede1","6e9d36",.041,.066,False,False)
        with b.at([-.014,.008,-.078]):
            for y,r in ((.021,.039),(.038,.0406),(.055,.0413)):
                b.lathe(O,[(y-.004,r*.997),(y+.004,r*1.026)],"2c425c",GLAZE,36)
        spoon(b,[-.002,0,.178],"8b6a48")
        glass(b,[-.257,.0,-.072],"82934e",.119,.138,straw=False)
        b.lathe([-.257,0,-.072],[(.014,.027),(.029,.032),(.107,.036),(.119,.036),(.119,0)],
                "899637",PASTE,32)
        cream_ridge(b,[-.257,.112,-.072],.041,.084,"faf1db")
        with detail_scope(b,"sakura"):
            plate(b,[.267,0,.049],.078,.021,"f7e7d8")
            nerikiri(b,[.267,.007,.049],1,"edb1b1")


def nerikiri(b,p,kind,c):
    """Radial mould grooves and incisions, a domed centre and a coloured stamen."""
    with b.at(p,.463*kind):
        n=(5,6,8,10,9,4)[kind%6]
        a,v=np.meshgrid(np.linspace(0,tau,33),np.linspace(-pi/2,pi/2,12))
        ridge=(.844+.14*np.abs(np.sin(n*a*.5))**.69)
        r=.047*np.cos(v)*(1+(ridge-1)*np.cos(v)**.57)
        y=.028+.029*np.sin(v)+.009*np.sin(v)*np.cos(v)*ridge
        points=np.stack([r*np.cos(a),y,r*np.sin(a)],2)
        b.grid(points,c,PASTE,shade=.887+.079*np.sin(v)+.061*ridge,smoothx=True)
        for j in range(n):
            with b.at(O,j*tau/n):
                t=np.linspace(.08,1.424,12)
                x=.047*np.cos(t)*(1-.156*np.cos(t)**.57)
                y=.028+.029*np.sin(t)+.0076*np.sin(t)*np.cos(t)
                b.tube(np.stack([x,y,0*x],1),.00091,col(c,SOY,.18),PASTE,5)
        if kind%3==2:
            with b.at([0,.053,.0],-.394):
                fine_petal(b,O,.014,.041,.007,.617,"709143",PASTE)
                b.tube([[0,.001,0],[.01,.004,.016],[.019,.008,.027]],.001,"9ab65c",PASTE,5)
        else:
            b.ellipsoid([0,.056,0],[.011,.005,.011],"e4b65b",PASTE,14,5)
            for j in range(6):
                a=tau*j/6
                b.ellipsoid([.007*sin(a),.058,.007*cos(a)],[.003,.003,.003],
                            "f1d675" if j%2 else "f5db99",PASTE,7,4)


def confection_mural(b,p,w,h):
    """Original watercourse and flowers, built on separate coloured glass panel mounts."""
    with b.at(p),detail_scope(b,"murakami"):
        b.box(O,[w+.078,h+.074,.094],"4b4036",WOOD,bevel=.009)
        for i in range(4):
            x=(i-1.5)*w*.25
            b.box([x,0,.063],[w*.25-.009,h,.033],
                  ("f0c45a","e7ae43","eb9536","d57b28")[i],GLAZE,bevel=.003)
        for j in range(6):
            t=np.linspace(-.484,.484,109)
            x=w*(-.176+.211*np.sin(15*t-.469)+.0181*j)
            y=h*t
            z=t*0+.089+j*.0018
            b.tube(np.stack([x,y,z],1),.033 if j%3==0 else .017,
                   ("587f76","e8d17f","f0daba","4d8b86","799b89","e8c065")[j],GLAZE,8)
        for q in (1,-1):
            for j in range(21):
                x=U(.021,.421)*w*q;y=U(-.419,.411)*h
                with b.at([x,y,.117+.0031*j],rx(pi/2)@rot(U(0,pi))):
                    floret(b,O,U(.059,.131),choose(["d55d41","e0e0c3","8876a0","f7dba3","9aa265"]),5,.16,k=WASHI)
                    for z in (-.113,.114):fine_petal(b,[0,0,z],.04,.093,.024,U(-2.53,1.11),"58765e",WASHI)
        for x in (-.25*w,0,.25*w):
            b.box([x,0,.212],[.009,h,.015],"84643c",METAL)
        b.box([0,0,.225],[w,h,.006],"d7dfcd",GLASS)


def nagamachi_shop(b,w,d,h):
    """Waiting bench, painted return, shop fittings and blue split curtain at the street."""
    with detail_scope(b,"nagaya-mon"):
        b.barrier(0,-5.553,w,.384)
        for s in TWO:
            b.barrier(s*4.521,2.925,.869,5.11)
            b.barrier(s*2.512,2.429 if s<0 else 2.292,2.812,1.38)
            with b.at([s*2.512,0,2.371 if s<0 else 2.236]):
                for i in range(3):
                    x=(i-1)*.862
                    b.box([x,.319,.566],[.816,.493,.042],"ae7143",WOOD,bevel=.006)
                    b.box([x,.32,.592],[.752,.418,.022],"c48f64",WOOD,bevel=.004)
                    b.rod([x-.113,.486,.633],[x+.113,.486,.633],.009,"b08a54",BRASS,m=18,cap=True)
                    for q in TWO:
                        b.rod([x+q*.102,.486,.592],[x+q*.102,.486,.633],.007,"ab8049",BRASS,m=12)
                for t in TWO:
                    b.box([t*1.31,.869,0],[.006,.433,1.064],"cfdee5",GLASS)
                    for y in (.624,1.094):
                        b.box([0,y,.569*t],[2.671,.036,.032],"866747",METAL,bevel=.005)
                    for y in (.832,1.067):
                        b.box([0,y,.509*t],[2.511,.014,.021],"fff5c6",MILK,bevel=.003)
                b.box([0,.087,0],[2.696,.161,1.16],"5c524b",STONE,bevel=.008)
                b.label([0,.082,.584],1.503,.089,"和 菓 子　村 上","f7dcaa",ts="brush")
            b.barrier(s*(w/2-.071),-.369,.395,d-.889)
            with b.at([s*(w/2-.037),0,-2.463],-s*pi/2):
                if s<0:
                    confection_mural(b,[0,1.561,.051],3.489,2.573)
                    # The low slatted bench along the side wall is visible behind the counter.
                    for j in range(13):
                        b.box([(j-6)*.141,.41,.581],[.113,.078,.412],"352c2a",WOOD,bevel=.01)
                    for q in TWO:
                        b.box([q*.678,.196,.581],[.082,.387,.384],"332924",WOOD,bevel=.011)
                        b.box([0,.36,.581+.153*q],[1.856,.051,.048],"483029",WOOD,bevel=.005)
                    b.barrier(0,.58,2.046,.659)
                    b.barrier(0,.159,3.938,.606)
                else:
                    for x in np.linspace(-2.466,2.466,15):
                        b.box([x,1.334,.036],[.349,2.668,.086],"393333",SLATE)
                    b.box([-.461,1.694,.112],[1.664,.568,.092],"c78944",WOOD,bevel=.011)
                    b.label([-.461,1.706,.161],1.137,.301,"村　上","482d1b",ts="brush")
                    with b.at([0,0,.59]):
                        cash_counter(b,O,2.284,.61,.953)
                        b.barrier(0,-.048,2.533,1.164)
                        for i in range(3):
                            b.box([-.84,.962+.018*i,.102],[.341,.017,.313],"f1deba",WASHI,bevel=.003)
                        b.box([-.836,1.007,.102],[.229,.003,.279],"b47055",PAPER)
            b.box([s*3.976,2.732,2.929],[.082,.056,4.69],"433837",METAL,bevel=.004)
            for i in range(6):
                z=.972+i*.796
                b.rod([s*3.976,2.758,z],[s*3.976,3.223,z],.006,DARK,METAL,m=9)
                b.rod([s*3.976,2.73,z],[s*4.018,2.571,z],.057,"52433a",METAL,m=24,cap=True)
                b.rod([s*4.017,2.574,z],[s*4.019,2.561,z],.052,"fff3c3",MILK,m=24,cap=True)
        for s in TWO:
            with b.at([s*3.572,0,-.109]):
                b.box([0,1.596,0],[.149,3.19,.163],"513c33",WOOD,bevel=.009)
                b.box([.525*s,2.309,0],[1.132,.051,.099],"553b33",WOOD,bevel=.004)
                noren(b,[.536*s,2.295,0],.984,.679,"e1c396","村上",2,"503225",breeze=0)
                b.barrier(.517*s,0,1.287,.502)
                b.barrier(0,0,.722,.495)
        with b.at([0,0,d/2]):
            # Offset retail frontage leaves the actual passage open.
            b.box([0,2.691,.204],[w,.68,.406],"936842",WOOD,bevel=.01)
            b.box([0,2.704,.446],[2.69,.476,.073],"ab7742",WOOD,bevel=.007)
            b.label([0,2.712,.488],1.631,.259,"和菓子　村上","492e1e",ts="brush")
            noren(b,[-2.104,2.361,.284],2.407,.691,"314769","菓ふぇ",3,IVORY,breeze=.164)
            noren(b,[.032,2.361,.284],1.823,.347,"314769",None,2,IVORY,breeze=.164)
            for x in (1.202,2.917):
                b.box([x,1.356,.227],[.112,2.669,.103],"966747",WOOD,bevel=.007)
            b.box([2.052,1.395,.206],[1.609,1.742,.107],"ab814e",WOOD,bevel=.008)
            b.box([2.042,1.372,.266],[1.51,1.656,.026],"e9dcbd",PAPER)
            for i in range(2):
                handbill(b,[1.691+.706*i,1.63,.307],.584,.854,("お茶","季節の菓子")[i],("776738","b86749")[i])
            b.label([2.021,.933,.296],1.216,.192,"菓ふぇ 村上",WINE,ts="brush")
            shop_props(b,[.214,-.043,.827],text="本日のお菓子",umbrellas=False,board_x=1.671)
    storefront_clearance(b,w,d,24.621,1.737,0,1.834,.954)
    b.barrier(-6.17,d/2+4.534,.375,.223)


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
            x=2.214*s;z=-.834 if j else -3.921
            with b.at([x,0,z],.117 if j else -.11):
                b.lathe(O,[(0,.334),(.014,.354),(.031,.315),(.049,.09),(.078,.062),(.669,.062),
                           (.697,.161),(.702,.294),(.709,.298),(.709,0)],"453932",METAL,m=36)
                b.box([0,.732,0],[2.015,.048,1.124],"b48455",WOOD,bevel=.015)
                b.box([0,.691,0],[1.93,.044,1.023],"956638",WOOD,bevel=.007)
                b.barrier(0,0,2.205,1.303)
                # Do not leave slivers between adjacent seats and the rear wall.
                b.barrier(0,-.821,.763,.484 if j else 1.251)
                for a in [-2.736,-.548,.548,2.736]:
                    # Keep the two chairs facing the service aisle clear of the display.
                    aisle=j and cos(a)>0
                    if aisle:
                        side=1 if a>0 else -1
                        u,v,a=side*.436,.752,side*.342
                    else:
                        u,v=1.292*sin(a),1.023*cos(a)
                    cafe_chair(b,[u,0,v],a,"b17d4a","a38364","spindle")
                if j:
                    with b.at([-.416,.756,.035]):wagashi(b,O)
                    with b.at([.425,.756,-.017],pi):wagashi(b,O)
                else:
                    glass(b,[-.244,.759,.0],"c3ad7c",.127,.159,True)
                    menu(b,[.203,.76,.013],words="白玉")
                ceiling_lamp(b,[0,3.228,0],.216,1.179,"ffe9be",True)
    # Wagashi cabinet and a row of gift boxes in the front retail zone.
    giftwall(b,[-4.278,0,2.924],pi/2,4.845,6,"confection","b98658")
    giftwall(b,[4.299,0,2.95],-pi/2,4.76,5,"confection","aa8159")
    for s in TWO:
        x=s*2.512
        z=2.37 if s<0 else 2.235
        rectall(b,x,z,2.652,1.109,.0,.634,"b18a67",WOOD)
        for y in [.649,.862]:
            b.box([x,y,z],[2.582,.022,1.012],"f7eee3",GLAZE)
            for i in range(9):
                for j in range(3):
                    with b.at([x+(i-4)*.27,y+.016,z+(j-1)*.294]):
                        b.box(O,[.204,.009,.172],"f2e9de",WASHI)
                        col1=choose(["7ca35f","eab1a6","fcdbad","b9794e","d9a263","73492d"])
                        with b.at([0,.005,0],U(-.7,.7)):
                            nerikiri(b,O,i+j*5+(1 if y>.8 else 0),col1)
                        with b.at([0,.02,.098],rx(-.296)):
                            b.box(O,[.149,.041,.007],"f6e6bf",PAPER,bevel=.003)
                            b.label([0,0,.005],.12,.028,("桜","菊","加賀の春","小豆","抹茶","手毬")[(i+j)%6],SOY)
        for y in [.652,1.093]:
            b.box([x,y,z],[2.692,.018,1.152],"cae2ee",GLASS)
        for j in TWO:
            facing(b,[x,.859,z+.556*j],2.571,.452,"b9e4e7")
            for k in TWO:
                b.box([x+j*1.31,.874,z+k*.557],[.024,.464,.037],OAK,WOOD)
        b.barrier(x,z+.002,2.792,1.264)
    shopfront(b,w,d,h,"和菓子　村上","764937",None,1.737,glass=2,modern=True,lantern=False,sign=False)
    lane(b,w,d,h,24.621,5.357,'faded',True)
    nagamachi_shop(b,w,d,h)
    points(b,tea=[-.829,.132,.922,-.58,0],case=[1.542,3.503,-.366,-.494,0],
           salon=[.071,-4.491,2.76,-.156,0],door=[-1.212,9.641,-.263,-.006,-.044])
    return b


def dumplings(b,p):
    with b.at(p):
        cakeplate(b,O,.291,.147,.019,"faf2e5",PORCELAIN,40)
        gyoza(b,[0,.013,0])
        plate(b,[.006,.001,-.161],.062,.017,"faf0de",m=32)
        with b.at([.006,.002,-.161]):
            beverage(b,.0095,.044,"663724",m=32)
            for j in range(8):
                r=.029*sqrt((j+1)/8)
                b.ellipsoid([r*cos(j*2.4),.01,r*sin(j*2.4)],[.007,.0007,.005],"b83f22",GLAZE,10,4,j)


def dining_order(b,p,w=.269):
    with b.at(p):
        b.box([0,.009,0],[w*.691,.018,.123],"39332e",PLAIN,bevel=.006)
        b.beam([0,.009,-.044],[0,.113,.01],.041,.023,"5d5550",METAL,bevel=.006)
        with b.at([0,.131,0],rx(-.342)):
            b.box(O,[w,.182,.022],"373636",PLAIN,bevel=.008)
            b.box([0,0,.012],[w-.022,.16,.004],"fff1cf",GLAZE,bevel=.002)
            b.box([0,.057,.015],[w-.03,.037,.003],CINNABAR,PAPER)
            b.label([0,.059,.018],w*.692,.026,"ご注文",IVORY,ts="sans")
            for i in range(3):
                x=(i-1)*w*.282
                b.box([x,-.003,.015],[w*.236,.059,.003],["f1ce7d","e4a953","cb9255"][i],PAPER)
                b.label([x,-.051,.018],w*.226,.019,["塩","味噌","醤油"][i],SOY,ts="sans")


def split_ac(b,p,width=1.114):
    with b.at(p):
        b.box(O,[width,.327,.232],"c9c5b5",PLAIN,bevel=.026)
        b.box([0,.038,.109],[width-.038,.191,.041],"e3dfcf",PLAIN,bevel=.009)
        b.box([0,-.099,.116],[width-.103,.064,.032],"655f55",METAL,bevel=.007)
        for j in range(3):
            b.box([0,-.123+j*.022,.143],[width-.119,.006,.047],"c5c2b6",METAL,rx(.288))
        b.box([width*.362,.012,.132],[.037,.008,.004],"88b479",MILK)


def serving_window(b,p,s):
    with b.at(p,-s*pi/2):
        b.box([0,.521,0],[2.769,1.042,.179],"835039",WOOD,bevel=.008)
        b.box([0,2.754,0],[2.774,.772,.177],"a77853",WOOD,bevel=.006)
        b.box([0,1.067,.0],[2.797,.079,.347],"b88859",WOOD,bevel=.009)
        b.box([0,1.731,0],[2.667,1.27,.023],"b4ccce",GLASS)
        for j in (-1,0,1):
            b.box([j*1.326,1.735,0],[.082,1.323,.132],"674838",WOOD,bevel=.006)
            b.box([j*.77,.566,.095],[.614,.707,.036],"684738",WOOD,bevel=.006)
            for i in range(7):
                b.box([j*.77,.326+.077*i,.117],[.551,.055,.029],"906046",WOOD,rx(.297),bevel=.004)
        b.label([0,2.623,.094],1.153,.251,"厨房","f7e5c8",0,ts="brush")
        b.label([0,2.623,-.094],1.153,.251,"厨房","f7e5c8",pi,ts="brush")
        for j in TWO:
            with b.at([.672*j,1.109,-.101]):
                for i in range(4):plate(b,[0,.013*i,0],.126,.024,IVORY)
        b.barrier(0,0,2.89,.557)


def hachiban_wall(b,w,d,h):
    with b.at([0,0,d*.5-.061],pi):
        b.box([0,.533,.0],[w,1.061,.123],"885433",WOOD)
        for i in range(45):
            b.box([(i-22)*.238,.541,.061],[.019,1.031,.026],"693c29",WOOD)
        b.box([0,1.066,.043],[w,.081,.086],"9c663f",WOOD,bevel=.009)
        split_ac(b,[-.154,2.703,.096],1.322)
        with b.at([2.493,.0,.107]):
            b.box([0,1.143,0],[1.529,2.293,.163],"563f37",WOOD,bevel=.012)
            for s in TWO:
                b.box([s*.353,1.126,.069],[.69,2.221,.06],"c09d67",WOOD,bevel=.006)
                screen(b,[s*.353,1.551,.11],.582,1.093,"694539","aac6c6",.395,1.251)
                b.rod([s*.168,.783,.186],[s*.168,1.162,.186],.019,"94856b",METAL,m=24,cap=True)
            b.box([0,2.421,0],[.556,.177,.099],"67956e",MILK,bevel=.007)
            b.label([0,2.419,.054],.463,.108,"出口 →",IVORY,ts="sans")
        for i in range(3):
            with b.at([-3.781+i*1.305,1.696,.079]):
                handbill(b,O,.894,1.035,["野菜らーめん","８番餃子","季節のおすすめ"][i],
                         ["ddaf63","ac4d31","85995d"][i])
        b.barrier(0,0,w,.879)
        with b.at([4.254,0,.472]):
            cash_counter(b,O,1.612,.697,.961,True)
            b.barrier(0,.076,1.759,.921)
        with b.at([.044,.0,.198]):
            b.box([0,1.758,0],[.749,.862,.081],"875237",WOOD,bevel=.011)
            b.box([0,1.751,.053],[.68,.793,.026],"f1e5c5",WASHI)
            for j,title in enumerate(["塩","味噌","醤油","野菜","餃子"]):
                b.label([-.156,2.032-j*.144,.071],.201,.098,title,SOY,ts="brush")
                b.box([.127,2.021-j*.144,.069],[.227,.016,.006],"98623f",PAPER)
    with b.at([-5.319,0,5.969],pi*.5):
        handbill(b,[0,1.467,.031],.69,.986,"八番餃子","b76144")
        b.box([0,.474,.166],[.721,.936,.351],"925631",WOOD,bevel=.016)
        b.box([0,.961,.152],[.799,.054,.384],OAK,WOOD,bevel=.006)
        table_caddy(b,[0,.989,.134])
        water_pitcher(b,[.273,.99,.155])
        b.barrier(0,.183,.916,.724)
    # Low pendant shades over the booths, vents and a row of menu cards at the pass.
    for i in range(4):
        z=(i-1.5)*3.209
        with b.at([3.217,h,z]):
            b.rod(O,[0,-.556,0],.008,"534c44",METAL,m=12)
            b.lathe(O,[(-.736,.286),(-.719,.288),(-.542,.125),(-.531,.097),(-.531,0)],"f4ecd6",PORCELAIN,36)
            b.rod([0,-.735,0],[0,-.729,0],.272,"fff7de",MILK,m=32,cap=True)
        with b.at([-.464,h-.041,z]):
            b.box(O,[.749,.071,.454],"c1bdae",METAL,bevel=.012)
            for j in range(11):
                b.box([0,-.04,(j-5)*.037],[.684,.011,.019],"766c61",METAL,rx(.217))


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
        b.barrier(0,1.582,10.841,3.474)
        b.box([0,.08,3.196],[10.738,.159,.065],"744324",WOOD,bevel=.009)
        over(b,[0,.984,2.784],10.763,.912,"dca265",WOOD,.094)
        b.box([0,1.164,2.341],[10.616,.398,.14],"865935",WOOD)
        b.box([0,2.79,2.089],[10.816,.743,1.612],"ddc791",60)
        for s in TWO:
            serving_window(b,[s*5.32,0,1.194],s)
        for i in range(13):
            x=(i-6)*.782
            with b.at([x,0,3.558]):
                b.lathe(O,[(.001,0),(.001,.16),(.021,.176),(.044,.169),(.054,.076),(.083,.048),
                           (.464,.046),(.491,.089),(.496,.16)],"8c8273",METAL,m=32)
                b.lathe(O,[(.488,0),(.488,.184),(.506,.205),(.542,.213),(.578,.201),(.587,.166),(.59,0)],
                        "a3af8d",SILK,36)
                hoop(b,.21,.557,.0039,"7f9072",SILK,32)
                hoop(b,.156,.189,.0101,"a9a18f",METAL,28)
                for t in TWO:b.rod([t*.032,.188,0],[t*.155,.188,0],.009,"968a79",METAL,m=12)

                b.barrier(0,0,.506,.506)
                if i%2:broth(b,[0,.986,-.741],True,i//2)
                else:
                    condiments(b,[.01,.985,-1.018])
                    if i%4==0:table_caddy(b,[-.061,.985,-.736])
                    else:water_pitcher(b,[-.031,.985,-.753])
            b.box([x,.436,.494],[.772,.869,.979],"999d98",METAL)
            b.box([x,.903,.505],[.784,.079,1.017],"b2afa0",METAL)
            if i%3==0:
                for j in range(4):plate(b,[x,.946+j*.016,.481],.149,.034,IVORY)
            else:
                b.lathe([x,.948,.51],[(0,.178),(.023,.211),(.209,.221),(.223,.232),
                        (.228,.212),(.071,.198),(.048,0)],"a3a29c",METAL,28)
                for t in TWO:
                    b.tube([[x+t*.201,1.11,.436],[x+t*.281,1.11,.444],[x+t*.281,1.11,.576],[x+t*.201,1.11,.586]],
                           .013,"78736d",METAL,9,3)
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
                b.barrier(0,-.298,3.413,.218)
        pedestal(b,[x,0,z],3.279,1.136,"c8915d")
        condiments(b,[x+1.426,.751,z])
        menu(b,[x+1.452,.752,z+.284],words="８番餃子")
        table_caddy(b,[x+1.421,.749,z-.344])
        water_pitcher(b,[x-1.412,.749,z+.317])
        with b.at([x-1.419,.749,z-.29],pi*.5):
            dining_order(b,O)
        if i in [0,3]:
            jar(b,[x-.461,.749,z],.154,"8a331f","辣油",.041,"ae2b24")
            jar(b,[x-.321,.749,z],.155,"d6bf7f","酢",.038,"92542b")
            for j in (-1,0,1):
                b.box([x+.11+j*.73,.752,z+.159],[.423,.005,.307],"f8eacb",WASHI,bevel=.001)
                chop(b,[x+.128+j*.73,.756,z+.244],DARK)
        if i in [1,2]:
            for j in [-1,0,1]:
                with b.at([x+j*.888,.749,z],0 if i==2 else pi):
                    broth(b,O,True,i+j)
                    dumplings(b,[.303,0,.065])
                    jar(b,[.244,.0,-.241],.127,"993525","辣油",.03,CINNABAR)
                    jar(b,[.352,.0,-.239],.133,"d4b368","酢",.029,"75442f")
                    glass(b,[-.218,0,-.113],"d7d0b5",.112,.127)
    for i in range(4):
        with b.at([5.307,1.993,(i-1.5)*3.209],-pi/2):
            handbill(b,O,1.115,1.261,["野菜らーめん","８番餃子","８番らーめん","季節限定"][i],["dea85d","bb5438","d89938","86a571"][i])
    with detail_scope(b,"diner-entry"):hachiban_wall(b,w,d,h)
    points(b,corn=[.871,1.262,-1.879,-.605,0],bar=[-.925,2.459,1.147,-.243,0],
           menu=[.782,-4.763,2.718,-.108,0],front=[.422,-4.517,.017,-.012,0])
    return b


def coffee(b,p,style=1,hero=False):
    if hero:return cafe_plate(b,p,style)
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


def dripper(b,p,hero=False):
    if hero:return scale_and_cone(b,p)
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
            with b.at([x+.262,.734,z+.109]):
                coffee(b,O,1 if j==0 else 0,hero=True)
            menu(b,[x-.46,.735,z-.226],words="百万石")
            ceiling_lamp(b,[x,h,z],.151,.929,"fbd39b",True)
    # Fine cedar partitions in the second-floor salon.
    for s in TWO:
        b.box([s*1.276,1.401,-1.627],[.066,2.821,2.497],"cbad7e",GLASS)
        for z in np.arange(-2.899,-.39,.063):
            b.box([s*1.291,1.408,z],[.043,2.821,.017],"a07748",WOOD)
        b.barrier(s*1.29,-1.655,.201,2.556)
    # Looking back from the castle windows, the far wall is the service side of the room.
    # The service aisle is occupied by working cabinets, not an isolated strip of walkable floor.
    bar_z=3.252
    rectall(b,0,bar_z,7.414,.795,0,1.024,DARK,WOOD)
    over(b,[0,1.073,bar_z],7.561,.847,"9a633e",WOOD,.066,.012)
    b.barrier(0,3.596,w,1.866)  # Front edge of the brass foot rest.
    with b.at([0,0,4.319],pi):
        coffee_cabinet(b,7.851,h)
        over(b,[0,1.107,.464],7.854,.483,"613e2c",WOOD,.052,.009)
    for s in TWO:
        b.box([s*3.937,.543,3.674],[.478,1.094,1.802],"553927",WOOD,bevel=.008)
        b.box([s*3.937,1.093,3.674],[.492,.049,1.818],"91613a",WOOD,bevel=.008)
        b.box([s*3.946,2.065,4.279],[.392,2.026,.628],"493027",WOOD,bevel=.008)
    for i in range(7):
        x=(i-3)*.989
        stool(b,[x,0,bar_z-.961],.413,.401,.693,DARK,WINE,False)
        with b.at([x,1.073,bar_z]):
            if i in (1,3,5):
                coffee(b,[-.132,0,-.119],i!=1,hero=True)
            if i in (1,4):
                dripper(b,[.193,0,.053],hero=True)
                kettle(b,[.498,0,.105],"b8a589" if i==1 else "a7a9a7")
            if i in (0,6):
                grinder(b,[-.114,0,.118])
                paper_fan(b,[.223,0,-.022])
                with b.at([-.431,0,-.06],pi):
                    roast_jar(b,O,i+1)
            if i==2:
                with b.at([.03,0,.027],pi):
                    menu(b,O,.281,.229,"自家焙煎")
                for j in range(3):
                    plate(b,[.299,.027*j,.089],.104,.033,IVORY)
            if i==3:
                paper_fan(b,[.283,0,.203])
                with b.at([.296,0,-.123],pi+.062):
                    kutani(b,O,.058,.101,"7b3d34","d9b36a")
    # Back panels, coffee bags and the rail for guests' feet.
    for x in np.arange(-3.657,3.68,.092):
        b.box([x,.554,2.829],[.071,.913,.054],"77503b",WOOD,bevel=.004)
    b.rod([-3.612,.236,2.707],[3.612,.236,2.707],.017,"b7975b",BRASS,m=24,cap=True)
    for x in np.linspace(-3.544,3.544,7):
        b.rod([x,.236,2.703],[x,.236,2.909],.014,"917340",BRASS,m=24)
        b.rod([x,.236,2.801],[x,.236,2.824],.044,"a58a61",BRASS,m=24,cap=True)
    # Side elevation and balcony doors, visible from the window seats and counter ends.
    with detail_scope(b,"salon"):
        for s in TWO:
            with b.at([s*w/2,0,0],-s*pi/2):
                b.box([0,.436,.011],[d,.826,.046],"664432",WOOD)
                for x in np.linspace(-4.455,4.455,11):
                    b.box([x,.461,.041],[.022,.817,.024],"4e372a",WOOD)
                b.box([0,.879,.053],[d,.042,.091],"402f26",WOOD,bevel=.006)
                b.box([0,h-.098,.052],[d,.196,.136],"53342b",WOOD,bevel=.009)
                for iz,z in enumerate((-3.21,-.483,1.936)):
                    x=s*z
                    if iz==2 and s<0:
                        service_end(b,[x,0,0],1.313)
                        b.barrier(x,.131,1.523,.506)
                    elif iz==2:
                        hanging_art(b,[x,1.794,.037],.714,1.479,"dfd6b2","autumn")
                    else:
                        gallery_print(b,[x,1.763,.039],1.206,.811,iz+(2 if s>0 else 0))
                        b.box([x,2.303,.091],[.976,.047,.197],"775136",WOOD,bevel=.006)
                        b.box([x,2.277,.154],[.874,.019,.05],"ffe595",MILK)
                for x in (-4.538,-1.918,.74,2.854,4.543):
                    b.box([s*x,h*.5,.081],[.127,h,.17],"482c22",WOOD,bevel=.006)
                b.barrier(0,.049,d,.383)
        for q in range(-2,3):
            pair_blinds(b,[q*1.668,2.671,-4.523],1.638,.398 if q else .32)
        b.box([0,.618,-4.542],[w,.064,.237],"896345",WOOD,bevel=.008)
        b.barrier(0,-4.56,w,.469)
        for z in (-4.482,-1.942,.798,2.775):
            b.box([0,h-.083,z],[w,.164,.131],"4d3326",WOOD,bevel=.011)
        for s in TWO:
            for z in (-3.198,-.564):
                with b.at([s*2.369,0,z]):
                    for side in TWO:
                        for ix in (-.325,.325):
                            b.barrier(ix,side*.741,.554,.597)
                    with b.at([.521,.734,-.208],-.173):
                        menu(b,O,.145,.164,"本日の豆")
                    with b.at([-.562,.734,.108],-.572):
                        table_caddy(b,O,"tea")
            b.barrier(s*1.295,-1.648,.254,2.838)
            for z in (-2.913,-.366):
                b.box([s*1.291,1.488,z],[.081,2.976,.061],DARK,WOOD,bevel=.006)
            b.box([s*1.291,2.856,-1.646],[.097,.111,2.646],DARK,WOOD,bevel=.006)


    points(b,window=[-.47,-3.749,-.381,.086,0],latte=[.344,2.186,2.639,-.538,0],
           handbrew=[-1.371,2.084,2.824,-.379,0],rear=[.731,-3.427,2.843,-.057,0])
    return b


def cone(b,p,metal=False,foil_direction=pi/2):
    """Tapered wafer, cross-ribs and open-sided metal stand. The cone seats on the ring."""
    with b.at(p):
        b.lathe(O,[(.0,0),(.0,.045),(.002,.051),(.006,.052),(.008,.046),
                   (.012,.031),(.014,.026),(.014,0)],"52423a",URUSHI,42)
        hoop(b,.05,.005,.0013,"c19d61",BRASS,40)
        # The cradle stands on a three-legged bent wire frame. The point is above the base.
        for j in range(3):
            with b.at(O,.281+j*tau/3):
                b.tube([[0,.007,.038],[0,.016,.041],[0,.022,.04],[0,.039,.033],
                        [0,.078,.033],[0,.108,.042],[0,.114,.042]],.0022,"b19261",BRASS,10,4)
                b.rod([0,.009,.038],[0,.015,.038],.0034,"d4bd82",BRASS,m=16,cap=True)
        hoop(b,.042,.114,.00235,"c6aa6f",BRASS,40)
        with b.at([0,.027,0]):
            b.lathe(O,[(0,0),(.001,.004),(.007,.0068),(.09,.0394),(.096,.0461),
                       (.102,.0464),(.148,.0513),(.152,.0527),(.158,.0527),(.159,.0481),
                       (.148,.0465),(.117,.043)],"c58844",PASTE,m=48)
            for x,y,r in [(.0457,.097,.0022),(.0471,.104,.0015),(.0523,.154,.0022)]:
                hoop(b,x,y,r,"e4ad5f",PASTE,48)
            for s in TWO:
                for j in range(14):
                    y=np.linspace(.009,.091,21)
                    a=j*tau/14+s*1.193*np.log((y+.0105)/.02)
                    r=.00405+.39277*y+.00041
                    b.tube(np.stack([r*np.cos(a),y,r*np.sin(a)],1),np.linspace(.00064,.00132,21),
                           "efb568" if s>0 else "e4a456",FOOD,6)
                for j in range(18):
                    y=np.linspace(.104,.152,10)
                    a=j*tau/18+s*(y-.104)*19.84
                    r=.0466+.1065*(y-.102)
                    b.tube(np.stack([r*np.cos(a),y,r*np.sin(a)],1),.00106,"ecb260",FOOD,6)
            soft_cream(b,[0,.153,0],.054,.114,"ffebb8" if metal else "f8deae",foil_direction if metal else None)


def castella(b,p,kind,seed):
    """Open samples have top and bottom crusts and pores on the exposed end grain."""
    with b.at(p):
        crumb=("e9ae4e","ffcf6c","c39c4c","d78840","bb733c")[kind]
        b.box([0,.004,0],[.23,.008,.075],"86512f",FOOD,bevel=.0035)
        b.box([0,.046,0],[.232,.081,.077],crumb,PASTE,bevel=.0052)
        b.box([0,.087,0],[.233,.012,.078],"934621",FOOD,bevel=.0052)
        b.box([0,.093,0],[.217,.002,.075],"ad5627",PASTE)
        rng=detail_rng(b,"bubbles"+str(seed))
        for s in TWO:
            # Shallow recesses, each with a tiny lighter lip on the lower edge.
            for i in range(11):
                z=rng.uniform(-.031,.031);y=rng.uniform(.016,.077)
                r=rng.uniform(.00082,.0033)
                b.ellipsoid([s*.116,y,z],[r*.223,r*.766,r],C(crumb)*.68,PASTE,7,3)
                b.ellipsoid([s*.116,y-.738*r,z],[r*.136,r*.151,r*.714],C(crumb)*1.17,FOOD,6,3)
        if kind==1:
            u,v=np.meshgrid(np.linspace(-.111,.111,17),np.linspace(-.034,.034,8))
            y=.09484+.00066*np.sin(u*113+v*287)*np.sin(u*644+v*19)
            b.grid(np.stack([u+.0017*np.sin(182*v),y,v+.0015*np.sin(173*u)],2),
                   "e2b854",BRASS,shade=.914+.136*np.sin(u*1440+v*713))
        elif kind==2:
            for i in range(14):
                x=rng.uniform(-.106,.106);z=rng.uniform(-.033,.033)
                b.ellipsoid([x,.094,z],[.004,.0018,.003],"c79243",FOOD,7,4)


def castella_island(b,p,back):
    with b.at(p):
        b.barrier(0,0,2.056,1.492)
        b.box([0,.086,0],[1.738,.172,1.132],"35221f",WOOD,bevel=.01)
        b.box([0,.413,0],[1.804,.618,1.224],"42302a",WOOD,bevel=.009)
        b.box([0,.745,0],[1.864,.064,1.304],"382523",WOOD,bevel=.012)
        for s in TWO:
            for i in range(3):
                x=(i-1)*.585
                b.box([x,.405,s*.614],[.561,.557,.018],"4c3731",WOOD,bevel=.007)
                b.rod([x,.597,s*.619],[x,.597,s*.637],.016,"b98e52",BRASS,m=24,cap=True)
            b.box([s*.903,.397,0],[.015,.526,1.116],"51362f",WOOD,bevel=.006)
            for y in (.154,.707):
                b.box([s*.912,y,0],[.01,.012,1.222],"b7985c",BRASS)
                b.box([0,y,s*.624],[1.792,.012,.012],"b7985c",BRASS)
        b.box([0,.836,0],[1.785,.117,.173],"624632",WOOD,bevel=.008)
        for i in range(5):
            x=(i-2)*.35
            for s in TWO:
                kind=(i+(1 if s>0 else 0)+back)%5
                with b.at([x,.778,s*.344],0 if s>0 else pi):
                    tray(b,O,.331,.457,"50342d")
                    for t in range(4):
                        with b.at([0,.014,(t-1.5)*.095],.01*sin(t*6+3*kind+i)):
                            if back and i%2==0 or (t==0 and kind%3):
                                c=("8b2921","e8c779","e4d4bb","ad2a24","982e29")[kind]
                                b.box([0,.045,0],[.271,.09,.084],c,WASHI,bevel=.006)
                                b.box([0,.046,0],[.068,.092,.086],"f4e0b3",WASHI,bevel=.003)
                                b.box([0,.093,0],[.038,.002,.031],"aa3d2c",PAPER)
                                b.label([0,.0947,0],.029,.024,"庵","feedc7",rx(-pi/2),ts="brush")
                            else:
                                castella(b,O,kind,i*12+s*4+t)
                    with b.at([0,.035,.26],rx(-.321)):
                        b.box(O,[.232,.074,.01],"795836",WOOD,bevel=.004)
                        b.box([0,0,.006],[.223,.068,.004],"f2e6c9",WASHI)
                        b.label([0,.001,.009],.186,.043,("かすていら","金箔","烏骨鶏","たまご","焼菓子")[kind],
                                "523421",ts="serif")
            for j in range(2):
                b.box([x,.931+.076*j,0],[.331,.073,.166],"9f2a24" if i!=2 else "cc9c57",WASHI,bevel=.006)
                b.box([x,.94+.076*j,0],[.335,.005,.169],"c99757",BRASS)
                b.box([x+.047,.931+.076*j,0],[.085,.075,.168],"e7c996",WASHI)
                for s in TWO:
                    b.label([x+.047,.931+.076*j,.085*s],.067,.029,"烏鶏庵","5c2920",
                            0 if s>0 else pi,ts="brush")

def gelato_counter(b,p):
    """Two chilled hoppers with draw levers, drainage, controls and rear ventilation."""
    with b.at(p):
        b.barrier(0,0,4.367,1.02)
        b.box([0,.083,0],[4.003,.165,.578],"362622",WOOD,bevel=.012)
        b.box([0,.512,0],[4.121,.812,.657],"492e26",WOOD,bevel=.008)
        b.box([0,.939,0],[4.209,.072,.785],"665043",WOOD,bevel=.012)
        b.box([0,.524,.349],[1.674,.432,.067],"352521",WOOD,bevel=.009)
        b.label([0,.525,.387],1.239,.217,"烏骨鶏ソフト","d9b873",ts="brush")
        for i in range(6):
            x=(i-2.5)*.671
            if i in (0,1,4,5):
                for j in range(9):
                    b.box([x+(j-4)*.07,.503,.329],[.041,.684,.031],"694633",WOOD,bevel=.004)
            b.box([x,.519,-.335],[.646,.727,.034],"57382d",WOOD,bevel=.006)
            b.rod([x-.091,.78,-.38],[x+.091,.78,-.38],.009,"997b50",BRASS,m=14,cap=True)
            for s in TWO:b.rod([x+s*.08,.78,-.38],[x+s*.08,.78,-.35],.008,"957452",BRASS,m=12)
        register(b,[-1.422,.976,0],True)
        small_vase(b,[1.696,.976,-.039],.071,"99442c",.368)
        for s in TWO:
            for i in range(5):
                plate(b,[s*.754,.975+i*.023,.102],.121,.034,"e4d8ba" if i%2 else "f5e9d6")
        silver="aca798"
        with b.at([0,.976,0]):
            b.box([0,.055,-.01],[1.037,.107,.69],silver,METAL,bevel=.012)
            b.box([0,.229,-.145],[1.003,.267,.286],"9d9785",METAL,bevel=.016)
            b.box([0,.112,.174],[.939,.018,.278],"574d46",METAL,bevel=.008)
            for i in range(41):
                b.box([.0225*(i-20),.124,.173],[.013,.009,.268],"c4bdb1",METAL,bevel=.003)
            for s in TWO:
                with b.at([s*.245,0,-.008]):
                    b.box([0,.677,-.042],[.485,.715,.557],silver,METAL,bevel=.03)
                    b.box([0,1.043,-.042],[.457,.047,.513],"655d53",METAL,bevel=.015)
                    b.box([0,1.072,-.056],[.133,.032,.088],"4a4443",METAL,bevel=.01)
                    b.box([0,.898,.234],[.422,.161,.047],"544943",METAL,bevel=.009)
                    b.box([-.069,.901,.26],[.18,.099,.014],"466c70",GLAZE,bevel=.003)
                    b.label([-.071,.899,.269],.112,.061,"−5 °C","bde9df")
                    for i in range(2):
                        b.rod([.097+i*.061,.894,.257],[.097+i*.061,.894,.281],.021,
                              "9bc582" if i==0 else "d68157",GLAZE,m=24,cap=True)
                    for i in range(16):
                        y=.402+.035*i
                        b.box([0,y,-.325],[.365,.012,.018],"575350",METAL,bevel=.003)
                        b.box([s*.244,y,-.117],[.01,.014,.263],"70685c",METAL,bevel=.003)
                    b.rod([0,.49,.198],[0,.49,.316],.103,"514a42",METAL,m=36,cap=True)
                    b.rod([0,.49,.305],[0,.49,.329],.078,"d1c9b8",METAL,m=36,cap=True)
                    b.rod([0,.486,.326],[0,.486,.357],.029,"473931",URUSHI,m=28,cap=True)
                    b.rod([0,.49,.348],[0,.682,.441],.012,"5f5348",METAL,m=24)
                    b.rod([0,.627,.414],[0,.772,.485],.023,"302825",URUSHI,m=24,cap=True)
                    b.lathe([0,0,.269],[(.283,.019),(.283,.028),(.326,.031),(.332,.044),
                            (.341,.044),(.346,.038),(.419,.041)],"ddd3c5",METAL,m=32)
                    for q in TWO:
                        b.rod([q*.141,.399,.215],[q*.141,.399,.261],.009,"735e50",BRASS,m=12,cap=True)
                    for i in range(4):
                        b.box([.153,.66+i*.027,.238],[.085,.013,.013],"504643",METAL,bevel=.003)


def higashi_sweets(b,w,d,h):
    """Dark plaster, recessed display behind glass, linen awning and an offset sign."""
    z=d/2
    with b.at([0,0,z]):
        b.box([0,3.386,.217],[w,2.226,.359],"4e4c4c",SLATE,bevel=.008)
        b.box([0,3.989,-.289],[w,1.874,1.201],"4a4642",SLATE,bevel=.013)
        b.box([-.347,3.769,.428],[3.631,.981,.077],"292424",WOOD,bevel=.007)
        for i in range(49):
            x=-.347+(i-24)*.074
            b.box([x,3.769,.512],[.043,.996,.116],C("4d3228")*(.964+.094*sin(i*11.3)),WOOD,bevel=.0035)
        for y in (3.296,4.219):
            b.box([-.346,y,.503],[3.688,.052,.122],"49342c",WOOD,bevel=.005)
        kawara(b,0,4.617,0,w+.081,.846,.139,near=True)
        b.box([0,4.489,.302],[w,.118,.751],"413331",WOOD,bevel=.007)
        b.box([.987,2.658,.437],[1.892,.539,.112],"a88251",WOOD,bevel=.015)
        b.label([.986,2.651,.499],1.497,.321,"烏 鶏 庵","3e2e22",ts="brush")
        b.box([-1.659,.542,.289],[2.677,1.109,.77],"342c29",WOOD,bevel=.01)
        b.box([-1.659,.67,.684],[2.51,.647,.032],"5a4334",WOOD,bevel=.006)
        b.label([-1.66,.677,.706],1.739,.261,"烏骨鶏かすていら","e6c692",ts="brush")
        b.box([-1.656,1.137,.319],[2.743,.086,.792],"997451",WOOD,bevel=.009)
        b.box([-1.648,1.19,.364],[2.658,.022,.676],"bb9464",WOOD,bevel=.004)
        b.box([-1.659,1.582,.139],[2.633,.767,.022],"9e6a43",WOOD,bevel=.005)
        # Timber returns around an open serving shelf, with the glass behind the samples.
        for j in range(24):
            b.box([-1.659+.106*(j-11.5),1.574,.167],[.029,.722,.029],"62503f",WOOD,bevel=.003)
        for x in (-2.948,-2.509,-2.09,-1.66,-1.234,-.805,-.366):
            b.box([x,1.797,.208],[.15,.233,.033],"e4c396",WASHI,bevel=.004)
        for s in TWO:
            b.box([-1.659+s*1.349,1.735,.332],[.052,1.153,.793],"463127",WOOD,bevel=.005)
            for t in TWO:
                b.box([-1.659+s*1.305,1.686,.369+t*.343],[.024,1.012,.024],"d2bb86",BRASS)
        for y in [1.188,1.932]:
            b.box([-1.66,y,.727],[2.676,.03,.033],"b39969",BRASS,bevel=.004)
        facing(b,[-1.657,1.571,.266],2.628,.74,"e6f4f6")
        b.box([-1.655,1.953,.407],[2.642,.019,.644],"e6d3ac",WOOD)
        b.box([-1.656,1.928,.559],[2.54,.016,.047],"fff2c9",MILK,bevel=.005)
        for j in range(5):
            x=-1.664+(j-2)*.424
            cone(b,[x,1.201,.527],j%2==1,pi/2+.29*sin(j*4))
            with b.at([x+.023,1.253,.654],rx(-.232)):
                b.box(O,[.203,.088,.015],"795738",WOOD,bevel=.004)
                b.box([0,0,.009],[.19,.073,.006],"f5e4bd",WASHI)
                b.label([0,0,.013],.168,.037,"金箔ソフト" if j%2 else "烏骨鶏","5c3421",ts="serif")
        noren(b,[-1.633,2.397,.776],2.793,.644,"f3efdf","烏鶏庵",3,"292322",breeze=.138)
        b.barrier(-1.646,.336,3.078,1.172)
        for j in range(3):
            b.box([-3.201+.068*j,1.356,.497],[.04,1.919,.139],"43302a",WOOD,bevel=.004)
        for j in range(17):
            b.box([1.879+j*.078,1.333,.067],[.029,1.856,.104],"523c30",WOOD,bevel=.004)
        shop_props(b,[.918,-.043,.739],text="金箔ソフト",umbrellas=False,board_x=1.206)
        # A projecting black wood sleeve supports the vertical calligraphy panel.
        b.box([1.811,1.719,.213],[.165,1.142,.157],"d5b984",WOOD,bevel=.005)
        b.label([1.811,1.716,.297],.128,.912,"烏骨鶏",DARK,ts="brush",vertical=True)
    storefront_clearance(b,w,d,28.635,1.683,.862,1.766,.922)
    # Side planters and projecting eaves along the return past the shop.
    b.barrier(-3.837,z+.792,1.01,1.188)
    b.barrier(9.061,z+.529,1.964,.804)
    b.barrier(-3.781,z+3.754,.527,.284)


def ukeian():
    b=location("ukeian","金澤烏鶏庵　東山店",[-.225,7.204,-.004,.062,-.044],fov=59)
    w,d,h=6.429,8.353,3.058
    interior(b,w,d,h,wall="eee2c9",wood="644638",planks="8f6e53",lights="spot",front=False)
    shopfront(b,w,d,h,"烏 鶏 庵","493328",None,1.683,.862,2,False,True,False)
    lane(b,w,d,h,28.635,4.631,"tea",planters=(-3.475,2.836))
    for s in TWO:
        with b.at([s*2.664,0,-.692],-s*pi/2):
            giftwall(b,O,0,6.369,6,"castella","432d26")
            for y in (.704,1.398,2.092):
                b.box([0,y,.012],[6.419,.013,.039],"ab814b",BRASS,bevel=.004)
            b.box([0,2.188,-.161],[6.408,.192,.453],"392d27",WOOD,bevel=.007)
            b.box([0,2.113,.049],[6.321,.015,.024],"ffe8a5",MILK)
            for i in range(3):
                b.label([(i-1)*1.826,2.19,.07],1.01,.123,("かすていら","烏骨鶏","金澤みやげ")[i],
                        "edd8a6",ts="brush")
    with b.at([0,0,-2.596]):
        gelato_counter(b,O)
        b.box([0,1.629,-1.37],[4.762,1.986,.118],"59443a",WOOD,bevel=.017)
        for i in range(5):
            x=(i-2)*.926
            b.box([x,1.633,-1.302],[.914,1.919,.033],"7b3c33" if i==2 else "e9ddc1",WASHI,bevel=.004)
            if i!=2:
                handbill(b,[x,1.706,-1.254],.786,1.033,("金箔","かすていら","烏骨鶏","焼菓子","お茶")[i],
                         "a14f3a" if i%2 else "8b704a")
        b.label([0,2.376,-1.264],.574,.182,"烏鶏庵","f2d59c",ts="brush")
        b.barrier(0,-1.374,w,.496)
    for j in range(2):
        castella_island(b,[-1.371,0,.013+2.267*j],1-j)
    with b.at([1.721,0,1.391]):
        table(b,O,1.237,1.921,.759,"835337")
        for j in range(4):
            with b.at([0,.759,(j-1.5)*.436]):
                tray(b,[-.13,0,0],.78,.355,"5b362c")
                cone(b,[.093,.015,0],j%2==0,pi+.119*sin(j*2))
                glass(b,[-.339,.014,0],("c78037","deab58","e4ae66","af724d")[j],.143,.156,False,False,r=.055)
                soft_cream(b,[-.339,.156,0],.05,.074,"fee4a4")
                spoon(b,[-.153,.014,.109],"bca777",.716)
        for j in range(4):
            with b.at([.409,.76,(j-1.5)*.436-.144],-pi/2):
                b.box([0,.014,0],[.231,.028,.126],"573623",WOOD,bevel=.006)
                with b.at([0,.084,0],rx(-.218)):
                    b.box(O,[.218,.131,.016],"775335",WOOD,bevel=.006)
                    b.box([0,0,.01],[.204,.113,.007],"f5e8ce",WASHI,bevel=.003)
                    b.label([0,.006,.015],.176,.051,"金箔ソフト" if j%2==0 else "烏骨鶏ソフト",
                            "563826",ts="serif")
                    b.box([0,-.037,.014],[.155,.003,.002],"c79343",BRASS)

    higashi_sweets(b,w,d,h)
    points(b,soft=[.724,1.537,-1.624,-.579,0],cakes=[.423,1.827,1.906,-.484,0],
           counter=[.374,-.738,.184,-.137,0],case=[-1.341,5.481,.25,-.165,-.044])
    return b
