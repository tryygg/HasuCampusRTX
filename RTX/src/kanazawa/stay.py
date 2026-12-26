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
                       ["c7ac6d","a39561","778254","426044"][i],WASHI,shade=np.repeat([1.067,.926],len(v)))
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
                    x=s*w*U(.302,.462)
                    z=h*U(-.294,.193)
                    b.ellipsoid([x,.026,z],[.186,.003,.059],"57603c",CLOTH,m=8,n=4,irreg=.147)
                    b.rod([x-.009,.027,z],[x+.025,.027,z+.281],.01,"75613c",WOOD,m=6)
                for i in range(9):
                    x=s*w*U(.275,.438)
                    z=U(-.013,.343)*h
                    for j in range(3):
                        a=U(-.824,.825)
                        with b.at([x,.042,z],a):
                            fine_petal(b,[0,0,-.129],.049,.518,.009,.0,choose(["526238","657844","879455"]))
                    iris(b,[x,.046,z],U(.081,.171),choose(["ba4735","cf6536","9d3938"]))
        for x in np.linspace(-w/2,w/2,max(4,int(w/.936))+1):
            b.box([x,0,.148],[.018,h,.012],"966638",WOOD)


def shellboat(b,p):
    with b.at(p):
        a,t=np.meshgrid(np.linspace(0,tau,61),np.linspace(0,1,11))
        r=.819+t*.176
        x=.406*r*np.sin(a)
        y=.041+.121*t+.083*np.abs(np.sin(a))**5
        z=.155*r*np.cos(a)
        b.grid(np.stack([x,y,z],2),"c18e59",WOOD,shade=.871+t*.114)
        for i in range(15):
            x=(i-7)*.0452
            b.box([x,.142,0],[.044,.014,.269*sqrt(1-(x/.385)**2)],PINE,WOOD)
        for s in TWO:
            b.box([s*.185,.058,0],[.051,.112,.196],"835638",WOOD)
            pts=[]
            for v in np.linspace(-pi/2,pi/2,29):
                pts.append([.407*sin(v),.169+.083*abs(sin(v))**5,s*.155*cos(v)])
            b.tube(pts,.008,URUSHI_RED,URUSHI,m=7)
        for x in [-.223,-.114,0,.101,.231]:
            for j in range(3):
                b.ellipsoid([x,.144,-.056+j*.045],[.082,.021,.038],"5a863d",FOOD,11,5,rot(x*21))
                ribbon(b,[x+j*.007,.175+j*.006,-.049+j*.043],.082,.082,choose(["f2c4aa","e68d72","cf5453","d16a5b"]),rx(.143)@rz(.241))
        for i in range(3):floret(b,[(i-1)*.206,.205,-.044],.054,choose(["f6de58","fbccad"]),9,.496,FOOD)


def crab(b,p,r=.072):
    with b.at(p):
        b.ellipsoid([0,.034,0],[r,.035,r*.792],"d3532a",FOOD,31,13,irreg=.046)
        for j in range(37):
            t=U(0,tau);d=U(0,.899)
            b.ellipsoid([r*d*cos(t),.031+.035*sqrt(1-d*d),r*.804*d*sin(t)],
                        [.005,.0036,.005],choose(["e46935","a93624","e78443"]),FOOD,8,4)
        for s in TWO:
            for j in range(5):
                z=(j-2)*r*.286
                points1=[[s*r*.731,.029,z],[s*r*1.679,.048,z*1.39],[s*r*2.01,.019,z*2.147],[s*r*1.813,.012,z*2.594]]
                for i in range(3):
                    b.rod(points1[i],points1[i+1],.012-i*.003,"df572f",FOOD,s=.011-.004*i,m=8,cap=True)
                    b.ellipsoid(points1[i],[.013,.011,.009],"f39463",FOOD,9,5)
            b.rod([s*.041,.031,.031],[s*.079,.053,.094],.019,"d2502c",FOOD,m=11)
            b.ellipsoid([s*.071,.057,.104],[.023,.019,.036],"ea713d",FOOD,14,7)
            for j in TWO:
                b.rod([s*.066+.014*j,.052,.122],[s*.058+.005*j,.041,.164],.011,"f29a6e",FOOD,s=.0036,m=8)
            b.ellipsoid([s*.024,.041,.046],[.006,.006,.006],SUMI,URUSHI,8,4)


def feast(b,p,mode=0):
    with b.at(p):
        tray(b,O,.941,.672,"49232a")
        with b.at([-.215,.018,-.121]):
            plate(b,O,.142,.026,"e9e1c7")
            if mode==1:crab(b,[0,.019,0],.068)
            else:
                for j in range(6):
                    ribbon(b,[(j-2.5)*.031,.036+.0021*j,0],.04,.114,choose(["f3e1c5","d55751","efa890"]),rx(-.17)@rz(-.39))
                floret(b,[-.089,.052,-.026],.037,"e5bd53",7,.438,FOOD)
        matcha(b,[.107,.017,.179],"522727",.084,"ad8c58")
        cup(b,[-.371,.017,.173],"af9297","927e52",.041,.083,False)
        chop(b,[-.031,.019,.264],PINE)
        plate(b,[-.139,.017,.139],.092,.024,"597178")
        for j in range(6):
            b.ellipsoid([-.139+.051*sin(j*1.047),.048,.139+.051*cos(j*1.047)],[.024,.016,.021],
                        choose(["b86947","a2934c","ecd273","7e9d4f"]),PASTE,11,6,irreg=.129)
        for j in [0,1]:
            x=.047+.148*j
            matcha(b,[x,.016,-.145],"7f8861" if j==0 else "2d4b5a",.062,"986b36")
            for i in range(8):
                b.box([x+U(-.024,.024),.089,U(-.183,-.113)],[.016,.015,.01],choose(["b5653c","b8c672","f5d2a3"]),FOOD,i*.288)
        don(b,[.352,.018,-.107],.081,.063,"4d2127")
        b.lathe([.318,.017,.163],[(0,.038),(.01,.065),(.093,.066),(.104,.075),(.109,.068),(.117,.032),(.139,.018),(.141,0)],"e5e7da",PORCELAIN,28)
        for y in [.046,.08,.119]:b.ring([.318,y,.163],.066,.0016,"4f6973",GLAZE,m=23,minor=5)


def chaya():
    b=location("chaya","料理旅館　金沢茶屋",[.864,2.738,.225,-.121,0],fov=54)
    w,d,h=12.061,11.927,3.186
    interior(b,w,d,h,wall="ac5140",wood="633d2b",floor="mat",lights="warm",ceiling="ba8961")
    gold_screen(b,[0,1.531,-5.714],5.086,2.389)
    for x in [-3.92,0,3.92]:
        for z in [-4.444,-2.223,0,2.223,4.444]:litbar(b,x,2.994,z,.526,2.191,h=.066)
    for s in TWO:
        with b.at([s*5.745,0,0],-s*pi/2):
            for i in range(9):
                screen(b,[(i-4)*1.233,1.249,0],1.239,2.473,"6d4335","ebdfcb",.291,.283)
        for i in range(3):
            x=s*(3.147+i*1.102)
            b.box([x,1.358,-5.674],[1.113,2.671,.116],DARK,WOOD)
            b.box([x,1.361,-5.609],[1.064,2.597,.051],"eddfc5",WASHI)
            b.rod([x+s*.398,1.077,-5.608],[x+s*.398,1.077,-5.554],.041,"3f2925",METAL,m=14,cap=True)
        for z in [-4.861,4.843]:
            b.box([s*5.309,.54,z],[.588,1.074,.584],"775138",WOOD)
            small_vase(b,[s*5.311,1.071,z],.164,"4f5647",.781)
    table(b,[0,0,-2.614],8.253,1.279,.626,"8c372a",URUSHI)
    for j in range(6):
        x=(j-2.5)*1.326
        with b.at([x,0,-3.691],pi):
            stool(b,O,.507,.469,.344,"543327","823938")
        feast(b,[x,.627,-2.589],j%2)
    for s in TWO:
        table(b,[s*3.762,0,2.733],1.826,2.183,.637,"92352e",URUSHI)
        for j in TWO:
            feast(b,[s*3.751,.641,2.747+j*.528])
            for i in TWO:stool(b,[s*3.762+1.211*i,0,2.722+j*.487],.486,.434,.344,DARK,WINE,False)
    with b.at([0,0,d*.476],pi):
        for j in range(5):
            x=(j-2)*1.972
            screen(b,[x,1.285,0],1.97,2.475,DARK,"dfcdb0",.342,.221)
    points(b,table=[-.434,-1.461,.196,-.624,0],iris=[-.667,-4.531,.752,-.163,0],
           banquet=[-4.618,-.894,-1.187,-.272,0])
    return b


def hamazuru():
    b=location("hamazuru","和倉温泉　はまづる",[1.576,3.416,.287,-.114,0],fov=55,
               sun="dusk",ambient=(1.054,.981,.898))
    w,d,h=11.047,13.74,3.011
    interior(b,w,d,h,wall="ccae82",wood="73422f",floor="mat",lights="warm",ceiling="c8a176")
    # The black-edged shoji, yellow sun and sea scroll, and a low stage at the head of the room.
    for s in TWO:
        for j in range(5):
            with b.at([s*5.342,0,(j-2)*2.638],-s*pi/2):
                screen(b,[0,1.296,0],2.591,2.497,DARK,"ebe2ca",.476,.296)
                if s==1 or j==0 or j==4:
                    b.box([0,1.29,.028],[2.485,2.382,.094],"ede1c7",WASHI)
                    b.rod([-.981,1.086,.074],[-.981,1.086,.111],.041,"34231e",METAL,m=14)
    b.box([0,1.352,-6.401],[w-.31,2.713,.265],"d7b771",WASHI)
    for x in np.arange(-5.264,5.44,.318):
        b.box([x,1.439,-6.253],[.004,2.645,.006],"c29e62",WOOD)
    for y in np.arange(.031,2.659,.319):
        b.box([0,y,-6.25],[10.864,.004,.009],"c6a163",WOOD)
    with b.at([.137,1.438,-6.173]):
        b.box(O,[1.222,2.243,.049],"bb9a61",WOOD)
        b.box([0,.013,.032],[1.178,2.133,.026],"ebc579",WASHI)
        with b.at([0,0,.055],rx(pi/2)):
            b.rod([0,0,-.514],[0,.008,-.514],.226,"ce572c",FOOD,m=45,cap=True)
            for i in range(18):
                x=np.linspace(-.553,.556,35)
                z=.131+i*.041+.034*np.cos(x*(5+i%3)+i+.378)
                b.tube(np.stack([x,x*0+.013,z],1),.023 if i%3==1 else .012,
                       choose(["4a816b","679084","e4b971","d0b078"]),CLOTH,m=7)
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
            with b.at([x1,0,-3.761],pi):stool(b,O,.489,.43,.424,DARK,"603531")
            feast(b,[x1,.718,-2.528],1)
            shellboat(b,[x1,.718,-3.17])
    for s in TWO:
        x=s*3.509
        table(b,[x,0,1.726],1.561,4.779,.699,"3a2524")
        for j in [-1,0,1]:
            z=1.761+j*1.496
            with b.at([x,0,z],-s*pi/2):
                feast(b,[0,.703,.271],1)
                shellboat(b,[0,.701,-.368])
                with b.at([0,0,-1.131],pi):stool(b,O,.444,.438,.417,DARK,"7b4d36")
    # Karaoke corner, wireless microphones and the controller used after the meal.
    with b.at([0,0,5.969],pi):
        rectall(b,0,0,1.786,.66,0,.531,SUMI,METAL)
        for x in [-1.441,1.441]:
            rectall(b,x,0,.581,.581,0,1.196,SUMI,METAL)
            for y in [.316,.878]:
                b.rod([x,y,.29],[x,y,.331],.205,"261f1f",METAL,m=24,cap=True)
                b.ring([x,y,.327],.184,.009,"775f57",METAL,m=24,ori=rx(pi/2))
                b.ellipsoid([x,y,.338],[.084,.084,.021],"4f4744",GLAZE,14,8)
        b.box([0,1.347,0],[1.839,1.044,.116],"302a29",METAL,bevel=.022)
        b.box([0,1.347,.063],[1.779,.991,.017],"455970",GLAZE)
        b.label([0,1.394,.084],1.166,.214,"和倉温泉",IVORY,ts="brush")
        b.box([0,.771,-.018],[.131,.521,.122],"443937",METAL)
        for x in [-.51,.193]:
            b.rod([x,.564,.212],[x+.186,.568,.165],.019,SUMI,METAL,m=12,cap=True)
            b.ellipsoid([x,.572,.218],[.041,.032,.038],"756e68",METAL,16,9)
        menu(b,[.683,.538,.13],words="能登")
    points(b,boat=[-.911,-1.921,-.248,-.653,0],sashimi=[2.579,-1.401,.195,-.609,0],
           room=[-1.438,-4.646,2.835,-.162,0],stage=[1.517,3.884,2.632,-.12,0])
    return b


def armchair(b,p,a=0,c="8e5745"):
    with b.at(p,a):
        b.box([0,.171,0],[.726,.317,.768],"684437",WOOD,bevel=.069)
        b.box([0,.364,0],[.779,.194,.751],c,SILK,bevel=.073)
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


def bath(b,x,z,w=1.168):
    with b.at([x,0,z]):
        b.lathe(O,[(0,w*.939),(.588,w*.982),(.597,w),(.619,w),(.619,w*.895),(.311,w*.892),(.276,0)],
                "ad7251",WOOD,80)
        for i in range(56):
            a=i*tau/56
            b.box([w*.969*sin(a),.286,w*.969*cos(a)],[w*.108,.569,.082],C("c8915c")*U(.916,1.061),WOOD,a,bevel=.006)
        for y in [.082,.491,.582]:hoop(b,w*1.012,y,.012,"856746",METAL,99)
        hoop(b,w*.944,.607,.067,"dcaa73",WOOD,88)
        b.polygon(Point(0,0).buffer(w*.894,resolution=36),.524,"86a39e",WATER)
        b.barrier(0,0,2*w+.201,2*w+.201)
        for i in range(6):
            with b.at([U(-.525,.532),.513,U(-.516,.504)],i*.739):
                t,y=np.meshgrid(np.linspace(-.613,.613,5),np.linspace(0,1.435,9))
                b.grid(np.stack([t,y,t*.111+y*y*.079],2),"fff8e8",88,group="glass")
        b.box([0,.443,-1.288],[.243,.958,.264],"995f3e",WOOD)
        b.box([0,.761,-1.094],[.235,.081,.607],"c5945a",WOOD)
        for s in TWO:b.box([s*.096,.827,-1.093],[.041,.088,.608],"ad7e53",WOOD)
        for i in range(14):
            x=(i-6.5)*.01
            b.tube([[x,.804,-1.208],[x,.809,-.817],[x,.786,-.73],[x,.621,-.656],[x,.52,-.624]],.0073,"a6ccc7",57,5,3)
        b.light([0,.927,-.361],3.42,"ffd993",.773)


def yunokuni():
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
        b.barrier(s*1.506,-19.321,1.225,.298)
    b.box([0,2.715,-19.332],[4.071,.46,.181],"744333",WOOD)
    b.box([-1.376,1.318,-19.205],[.439,1.816,.083],"845331",WOOD)
    b.label([-1.376,1.288,-19.152],.373,.251,"366","fff2c4",ts="sans",glow=True)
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
        table(b,[-1.909,0,-1.517],3.717,1.468,.471,"8d4629",URUSHI)
        for j in range(3):
            x=-1.959+(j-1)*1.117
            feast(b,[x,.476,-1.517],j%2)
            for s in TWO:b.box([x,.073,-1.517+s*1.228],[.681,.136,.62],"70403e",SILK,bevel=.064)
        for i in TWO:
            armchair(b,[3.466,0,-2.251+i*1.372],0 if i==-1 else pi,"776553")
        table(b,[3.453,0,-2.272],1.151,1.177,.473,"846049")
        matcha(b,[3.316,.48,-2.267])
        for i in TWO:
            x=i*3.496
            rectall(b,x,2.735,2.212,2.387,.032,.381,"cfba9d",SILK,.093)
            b.box([x,.43,2.066],[2.237,.147,.879],WINE,SILK,bevel=.063)
            for j in TWO:b.box([x+j*.476,.467,3.359],[.827,.174,.402],"efe6d7",SILK,bevel=.074)
    b.walk(rect(-.924,-30.461,.912,-29.414))
    b.walk(rect(-5.743,-34.738,5.789,-30.062))
    paneled(b,0,-32.387,12.127,5.101,c="9a6a42")
    bath(b,1.846,-32.891)
    b.box([0,-.132,-36.117],[24,.118,7.231],"85865e",MOSS)
    for x in [-6.557,-4.192,-.374,4.338,6.544]:
        pine(b,[x,-.081,-37.184],U(4.38,8.17),detail=.718)
        rock(b,[x,-.018,-35.356],[1.223,1.117,.831],moss=.433)
        hedge(b,[x+.703,.457,-35.957],[1.333,.783,.989],quality=.727)
    for s in TWO:
        with b.at([6.013*s,.001,-33.735],-s*pi/2):
            b.box([0,.91,-.096],[7.72,2.209,.101],"866245",WOOD)
            for j in range(119):
                x=(j-59)*.062
                b.rod([x,.0,0],[x,U(1.864,2.258),0],.031,C("be9865")*U(.891,1.079),WOOD,m=7,cap=True)
            for y in [.268,1.761]:b.box([0,y,.034],[7.434,.064,.05],DARK,WOOD)
        if s<0:b.box([0,.831,-39.314],[29,2.48,.33],"957252",WOOD)
        armchair(b,[-3.362,0,-32.373+s*1.191],pi if s>0 else 0,"926146")
    for i in range(11):
        bush_tree(b,[(i-5)*1.881,-1.034,-40.706],U(4.419,8.942),kind=MAPLE,quality=.82)
    for x in np.linspace(-11.71,11.71,124):
        b.rod([x,-.132,-39.088],[x,2.081,-39.088],.093,"aa8153",WOOD,m=8,cap=True)
    for x in [-5.376,-.344,4.696]:
        pathlamp(b,[x,.0,-35.126],.798)
    table(b,[-3.392,0,-32.37],1.082,.771,.459,"ab7347")
    small_vase(b,[-3.453,.467,-32.416],.088,"a57649",.267)
    points(b,lobby=[-3.237,-8.196,2.716,.202,0],upstairs=[-6.936,5.808,-1.138,-.321,3.715],
           room=[0,-20.069,.263,-.162,0],bath=[-.717,-31.223,-.986,-.279,0],door=[.563,-16.656,.26,-.104,0])
    b.metadata["routes"]=[
      [0,[[4.294,-3.752],[4.294,-10.991],[7.705,-10.991],[7.826,12.884],[-7.442,12.885]],3.715],
      [0,[[0,-11.034],[0,-16.786],[0,-20.618],[.397,-21.141],[.397,-32.16]],0]]
    return b
