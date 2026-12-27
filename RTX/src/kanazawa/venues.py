"""Three visits from 104 #37. The skating floor is the local zero on level two."""
from fieldwork import *


def perforated(b,x,y,z,w,h,n,c):
    # Build actual cellular girders, including the rear web, cutouts and welded collars.
    with b.at([x,y,z],pi/2):
        for side in TWO:
            b.box([0,side*h*.5,0],[w,.035,.342],c,METAL,bevel=.006)
            b.box([0,side*(h*.5-.028),.003],[w,.045,.103],C(c)*.87,METAL)
        step=w/n; r=h*.304
        # Include the four exact corner rays so consecutive webs do not leak sky.
        corner=atan2(h,step)
        a=np.sort(np.r_[np.linspace(0,tau,41),corner,pi-corner,pi+corner,tau-corner])
        u=np.cos(a);v=np.sin(a)
        inner=np.stack([r*u,r*v,np.zeros_like(u)],-1)
        outer=inner/np.maximum(np.abs(u*r/(step*.5)),np.abs(v*r/(h*.5)))[:,None]
        # corners on both rails
        for j in range(n):
            with b.at([-w/2+(j+.5)*step,0,0]):
                for sign in TWO:
                    b.grid([outer+[0,0,sign*.023],inner+[0,0,sign*.023]],c,METAL,
                           n=np.broadcast_to(Z*sign,(2,len(u),3)))
                b.grid([inner-[0,0,.025],inner+[0,0,.025]],"538787",METAL)
                for sign in TWO:
                    b.ring([0,0,.032*sign],r*.984,.017,"628f8a",METAL,32,5,rx(pi/2))
                    if j%3==1:
                        x0=step*.5
                        b.box([x0,0,.035*sign],[.19,h-.111,.031],"417976",METAL)
                        for u0 in [-.055,.055]:
                            for v0 in [-.369,-.122,.122,.369]:
                                b.rod([x0+u0,v0,.048*sign],[x0+u0,v0,.064*sign],.016,
                                      "73978e",METAL,m=8,cap=True)


# Sports equipment shares only the small manufactured parts below. The library
# and the two halls retain their own layout, material choices and random stream.
def _button(b,x,y,z,r,c,metal='b9c2bd',m=24):
    """A recessed button with a separate escutcheon, gasket and raised cap (+Z)."""
    b.rod([x,y,z-.002],[x,y,z+.007],r*1.26,metal,METAL,s=r*1.19,m=m)
    b.rod([x,y,z+.007],[x,y,z+.01],r*1.19,"28333b",METAL,s=r,m=m)
    b.rod([x,y,z+.009],[x,y,z+.019],r,c,GLAZE,s=r*.94,m=m,cap=True)


def _led(b,p,h,text,c='ff8854'):
    """Recessed seven-segment digits. Two-tone bevels separate the lit strokes."""
    strokes=("abcdef","bc","abdeg","abcdg","bcfg","acdfg","acdefg","abc","abcdefg","abcdfg")
    width=sum(.37 if t==':' else .71 for t in text)
    u=-width/2
    with b.at(p):
        for t in text:
            if t==':':
                for y in [-.196,.196]:
                    b.box([(u+.185)*h,y*h,0],[.091*h,.091*h,.006],c,LIT)
                u+=.37
                continue
            digit=strokes[int(t)]
            for code,x,y,vertical in [('a',0,.45,0),('b',.245,.224,1),('c',.245,-.224,1),
                                      ('d',0,-.45,0),('e',-.245,-.224,1),('f',-.245,.224,1),('g',0,0,0)]:
                on=code in digit
                with b.at([(u+.355+x)*h,y*h,0],rz(pi/2) if vertical else 0):
                    w=.216 if vertical else .235
                    pts=[[-w,0,0],[-w+.046,-.048,0],[w-.046,-.048,0],[w,0,0],
                         [w-.046,.048,0],[-w+.046,.048,0]]
                    b.add(A(pts)*h+Z*.004,[[0,1,5],[1,2,5],[2,4,5],[2,3,4]],
                          c if on else '413439',LIT if on else METAL,Z)
            u+=.71


def _payment(b,p,scale=1.0):
    """Coin reader, return lever, keyhole and a scooped tray, all facing +Z."""
    s=scale
    with b.at(p):
        b.box(O,[.164*s,.291*s,.022],"29333a",METAL,bevel=.007)
        b.box([0,0,.013],[.15*s,.275*s,.012],"aab4b4",METAL,bevel=.004)
        b.box([0,.078*s,.024],[.129*s,.075*s,.018],"d9d8cd",METAL,bevel=.006)
        b.box([0,.081*s,.035],[.085*s,.013*s,.006],"303133",PLAIN)
        b.box([0,.063*s,.036],[.089*s,.005*s,.008],"87949a",METAL)
        _button(b,-.035*s,.001,.021,.016*s,'bd4841')
        b.box([.021*s,-.001,.026],[.044*s,.015*s,.019],"697277",METAL,bevel=.003)
        b.box([0,-.078*s,.023],[.105*s,.054*s,.017],"272f36",PLAIN)
        b.box([0,-.098*s,.047],[.112*s,.022*s,.053],"758486",METAL,bevel=.005)
        for side in TWO:
            b.box([side*.055*s,-.082*s,.044],[.006,.04*s,.05],"bbc1be",METAL)


def _locker_bank(b,count,rows,c,accent):
    """Staggered coin lockers. Wall side is at z=0, keys face +Z."""
    w=.378; h=.411; top=rows*h+.121
    b.box([0,top/2,.223],[count*w+.054,top,.441],"505759",METAL,bevel=.015)
    for s in TWO:
        b.box([s*(count*w/2+.017),top/2+.044,.221],[.034,top-.076,.465],c,METAL,bevel=.008)
    b.box([0,top,.237],[count*w+.068,.041,.479],c,METAL,bevel=.007)
    for i in range(count):
        for j in range(rows):
            u=(i+.5-count/2)*w
            col=C(accent if (i+j*3)%5==1 else c,1+.041*sin(i*4.3+j*.8))
            with b.at([u,(j+.5)*h+.099,.448]):
                b.box(O,[w-.009,h-.009,.036],col,METAL,bevel=.006)
                for k in range(3):
                    b.box([-.026,-.117-.019*k,.021],[.158,.009,.004],"637079",METAL)
                for k in TWO:
                    b.box([-.168,.123*k,.023],[.018,.046,.014],"9aa2a4",METAL)
                b.box([-.087,.134,.022],[.126,.049,.008],"f5edde",VARNISH)
                b.label([-.087,.134,.027],.069,.032,f'{(rows-1-j)*count+i+1:02d}',SUMI,ts='sans')
                b.box([.131,.021,.024],[.079,.195,.028],"68777d",METAL,bevel=.005)
                b.box([.131,.079,.039],[.049,.008,.009],"25282b",METAL)
                b.rod([.131,-.012,.033],[.131,-.012,.051],.023,'c0c9c7',METAL,m=24,cap=True)
                b.box([.131,-.012,.055],[.009,.03,.014],"38434a",METAL,a=rz(.75*(i%2)))
                if (i*3+j)%4==0:
                    b.ring([.131,-.032,.059],.018,.0027,"abb1a9",METAL,16,4,rx(pi/2))
                    b.box([.131,-.063,.059],[.026,.047,.007],accent,VARNISH,bevel=.003)
    b.barrier(0,.255,count*w+.23,.745)


def _vend(b,c,variant,samples=None):
    """Recessed sample bottles above a collection flap and illuminated selectors."""
    b.box([0,.081,.345],[1.038,.148,.584],"393d43",METAL,bevel=.012)
    b.box([0,1.005,.323],[1.139,1.815,.633],c,METAL,bevel=.029)
    b.box([0,1.327,.651],[1.024,1.067,.054],"263948",METAL,bevel=.016)
    b.box([0,1.328,.685],[.991,1.038,.028],"e9e7da",MILK,bevel=.008)
    for q in TWO:
        b.box([q*.506,1.325,.73],[.038,1.077,.139],c,METAL,bevel=.009)
    for j in range(4):
        b.box([0,.826+j*.335,.739],[1.022,.058,.151],"d4d1bc",METAL,bevel=.006)
        b.box([0,.826+j*.335,.817],[.968,.042,.008],["40758e","40758e","b95541",c][j],METAL)
        if j==3:break
        for i in range(7):
            t=(i+.5-3.5)*.136; y=.854+j*.335; k=(i*3+j+variant)%7
            tint=["c44834","e8bb50","668d57","e7d8ab","3277a0","593931","8babb5"][k]
            if samples is not None:
                tint=col(tint,samples[i*2+j*14],.54)
            bottle=(k+j)%3!=1
            ht=.197+.014*((k+i)%3) if bottle else .13+.01*(j%2)
            profile=[(0,.029),(.008,.035),(ht-.051,.035),(ht-.032,.019),(ht-.019,.015)] if bottle else [
                (0,.027),(.008,.034),(ht-.009,.034),(ht,.03)]
            b.lathe([t,y,.753],profile,tint,GLAZE,24)
            r=.018 if bottle else .031
            b.rod([t,y+ht-(.019 if bottle else 0),.753],[t,y+ht+.004,.753],r,
                  "f2e4d0" if k%2==0 else "b4c5bf",METAL,m=24,cap=True)
            b.rod([t,y+.034,.753],[t,y+.058+.005*(k%3),.753],.0365,
                  "f7ebcf" if k!=3 else "9d6541",PAPER,m=24)
            b.box([t,y+.046,.792],[.034,.014,.003],tint,PAPER)
            b.box([t,y-.028,.825],[.079,.027,.018],"ebe1ce",VARNISH,bevel=.006)
            b.box([t,y-.028,.835],[.044,.012,.003],"7bbd87" if k!=5 else 'e1a262',LIT)
    facing(b,[0,1.323,.81],.969,1.016,'d5edf0')
    b.box([-.135,.363,.665],[.711,.214,.067],"292f37",METAL,bevel=.03)
    b.box([-.135,.378,.702],[.658,.146,.027],"788892",GLAZE,bevel=.014,a=rx(.079))
    b.box([-.135,.289,.726],[.689,.025,.076],"b5bab7",METAL,bevel=.008)
    b.label([-.135,.587,.646],.557,.094,["ＲＥＦＲＥＳＨ","ＣＯＯＬ ＆ ＨＯＴ","ひとやすみ"][variant],'fff1d4',ts="sans")
    _payment(b,[.382,.597,.65],1.178)
    for j in range(4):
        b.box([.356,.238+j*.025,.643],[.235,.009,.012],"424d55",METAL)
    b.barrier(0,.412,1.308,1.056)


def _runner(b,x,z,w,d,h,c):
    """One continuous low mat. Rounded nosing avoids stacked floor planes."""
    b.box([x,h+.006,z],[w,.017,d],"30383d",SLATE,bevel=.006)
    b.box([x,h+.015,z],[w-.061,.008,d-.061],c,CLOTH,bevel=.003)
    for s in TWO:
        b.box([x+s*(w/2-.045),h+.02,z],[.013,.004,d-.092],"c5af71",PLAIN)
    for j in np.arange(-d*.5+.07,d*.5-.04,.048):
        b.box([x,h+.021,z+j],[w-.162,.005,.014],C(c,.86),SLATE)


def _sideline(b,w,upholstery=None):
    """Timber laths on enamelled trestles, plus a padded backrest when specified."""
    for s in TWO:
        u=s*(w*.5-.277)
        for z in TWO:
            b.box([u,.031,z*.166],[.128,.054,.112],"383c41",SLATE,bevel=.008)
            b.beam([u,.048,z*.166],[u,.378,z*.124],.044,.05,"557076",METAL,bevel=.007)
        b.box([u,.368,0],[.076,.044,.44],"596a68",METAL,bevel=.006)
        b.box([u,.188,0],[.045,.037,.28],"596a68",METAL,bevel=.006)
        if upholstery:
            b.beam([u,.19,-.131],[u,.769,-.259],.04,.051,"5c6c70",METAL,bevel=.006)
    b.box([0,.189,0],[w-.524,.052,.061],"63767c",METAL,bevel=.006)
    for k in range(4):
        z=(k-1.5)*.114
        b.box([0,.414,z],[w,.048,.108],["ba8152","cc935d","c28d5a","cb985d"][k],WOOD,bevel=.009)
        for s in TWO:
            u=s*(w*.5-.277)
            b.rod([u,.436,z],[u,.44,z],.007,'9a8267',METAL,m=12,cap=True)
    if upholstery:
        b.box([0,.691,-.204],[w,.238,.083],upholstery,SILK,a=rx(-.134),bevel=.027)
        b.box([0,.803,-.221],[w-.052,.015,.08],C(upholstery,.82),CLOTH,bevel=.005)
    b.barrier(0,0,w+.19,.667)


def rink_board(b,p,w,angle,glass=True,back=True):
    # Positive Z is always the ice side. Thin dark joints take up clearance
    # between adjacent rails, including the 4 m radius return at each corner.
    near=p[0]>20.5; rear=back or near
    tint=C("fafaf6",.982+.014*sin(p[0]*.773+p[2]*1.719))
    with b.at(p,angle):
        b.box([0,.576,0],[w-.004,1.149,.102],tint,86)
        b.box([-w*.5,.565,0],[.009,1.119,.096],"a8adb0",METAL)
        b.box([0,.082,.058],[w-.003,.166,.025],"d5ac38",GLAZE)
        b.box([0,.147,.073],[w-.005,.03,.009],"e1c55a",GLAZE)
        b.box([0,.013,.074],[w-.005,.027,.011],"b9993d",SLATE)
        for j in range(6):
            x=(j-2.5)*w*.158; seed=p[0]*2.77+p[2]*.67+j*3.317
            y=.078+.041*sin(seed); tilt=.008*sin(seed*6.124)
            span=w*(.038+.031*sin(seed*2.221))
            b.grid([[[x+u*span,y+u*tilt+v,.0719] for u in [-1,1]] for v in [.002,-.002]],
                   "c69b37" if j%2 else "e1bf57",GLAZE,n=Z)
        # A broad replaceable top cap sits on an aluminium channel.
        b.box([0,1.113,-.026],[w-.002,.071,.182],"788789",METAL)
        b.box([0,1.149,-.022],[w-.002,.034,.228],"e5b52b",GLAZE,bevel=.007)
        b.box([0,1.159,-.016],[w-.004,.017,.038],"b2934f",METAL)
        if rear:
            h=.413 if w<1 else .127
            b.box([0,h*.5+.067,-.068],[w-.015,h,.035],"c88438",METAL)
            b.box([0,.546,-.078],[w,.057,.061],"758185",METAL)
            b.box([0,.053,-.074],[w,.063,.074],"6a6b66",METAL)
            if h>.4:
                b.box([0,.157,-.087],[w-.009,.025,.01],"484342",SLATE)
            if near and w>1:
                for t in [-1,0,1]:
                    u=t*w*.371
                    b.box([u,.847,-.093],[.029,.544,.046],"8b9b9b",METAL,bevel=.004)
                    b.box([u,.59,-.106],[.068,.077,.069],"757579",METAL,bevel=.006)
                    b.rod([u,.592,-.123],[u,.592,-.149],.012,"c2c7ba",METAL,m=16,cap=True)
        b.box([-w*.489,.584,-.078],[.053,1.146,.071],"889194",METAL)
        for t in TWO:
            u=t*w*.419
            for h in [.214,.935]:
                b.rod([u,h,.05],[u,h,.056],.01,"b6b8b3",METAL,m=16 if near else 8,cap=True)
            if near:
                for z in [.056,-.09]:
                    b.rod([u,1.166,z],[u,1.17,z],.01,"989283",METAL,m=16,cap=True)
                b.rod([u,.095,-.084],[u,.095,-.091],.009,"898578",METAL,m=12,cap=True)
        if glass:
            facing(b,[0,1.94,-.017],w-.011,1.553,'d5efea')
            b.box([0,2.721,-.021],[w,.038,.063],"a7b2b0",METAL)
            b.box([0,2.705,-.023],[w,.009,.074],"627377",METAL)
            b.box([-w*.498,1.927,-.021],[.036,1.581,.06],"9caba9",METAL,bevel=.005 if near else 0)
            for h in [1.264,2.626]:
                x=-w*.457
                b.box([x,h,-.024],[w*.085,.081,.061],"768384",METAL,bevel=.005 if near else 0)
                b.rod([x,h,.008],[x,h,.014],.012,"cbd1cb",METAL,m=16 if near else 8,cap=True)
                if near:
                    b.rod([x,h,-.055],[x,h,-.063],.012,"c9cbc3",METAL,m=16,cap=True)


def _rink_gate(b):
    # The hinge is on the dry side. The open leaf parks parallel to the fixed
    # panel without encroaching on either the ice or the 1.6 m through route.
    _runner(b,25.489,4.373,1.114,1.584,.043,"434644")
    bed(b,25.146,4.374,.586,1.773,'4b5356',SLATE,.028,.045)
    for z in [3.507,5.241]:
        b.barrier(25.037,z,.478,.346)
        b.box([25.021,.638,z],[.178,1.252,.111],"889699",METAL,bevel=.019)
        b.box([25.021,1.275,z],[.187,.044,.121],"ebce4f",GLAZE,bevel=.009)
        b.box([25.021,.112,z],[.203,.185,.129],"52656b",METAL,bevel=.011)
        b.rod([25.012,1.268,z],[25.012,2.742,z],.026,"829193",METAL,m=24,cap=True)
        for h in [.271,.872]:
            b.box([25.127,h,z],[.052,.152,.127],"b5c0b9",METAL,bevel=.007)
            for t in TWO:
                b.rod([25.142,h+.041*t,z],[25.163,h+.041*t,z],.013,"6a7577",METAL,m=24,cap=True)
    with b.at([25.223,0,2.683],pi/2):
        b.barrier(0,0,1.781,.448)
        b.box([0,.597,0],[1.572,1.037,.082],"e7e9e2",86,bevel=.011)
        b.box([0,.174,.049],[1.556,.185,.036],"cf9f42",METAL,bevel=.004)
        for t in TWO:
            b.box([t*.774,.605,.047],[.043,1.043,.071],"9aa6a4",METAL,bevel=.005)
            b.box([0,.603+t*.485,.052],[1.56,.054,.075],"818c8f",METAL,bevel=.006)
            for h in [.134,.306,.747,1.079]:
                b.rod([t*.77,h,.079],[t*.77,h,.093],.012,"bdc6bd",METAL,m=16,cap=True)
        b.box([0,1.137,0],[1.629,.049,.204],"deae38",GLAZE,bevel=.009)
        b.box([0,.711,.048],[1.179,.285,.034],"466d70",METAL,bevel=.008)
        b.label([0,.715,.07],.986,.119,"リンク出入口",IVORY,ts="sans")
        for h in [.271,.872]:
            b.box([-.706,h,.058],[.21,.117,.048],"7a8b89",METAL,bevel=.005)
            b.rod([-.806,h-.077,.034],[-.806,h+.077,.034],.032,"a0a9a6",METAL,m=24,cap=True)
            b.box([-.806,h,-.051],[.084,.077,.169],"7d8a8c",METAL,bevel=.007)
            b.rod([.664,h,.051],[.664,h,.136],.017,"a5afac",METAL,m=24)
        b.rod([.664,.263,.136],[.664,.886,.136],.019,"8d9da2",METAL,m=24,cap=True)
        b.box([.678,.988,.073],[.201,.08,.073],"5e686c",METAL,bevel=.008)
        b.rod([.576,.988,.123],[.764,.988,.123],.012,"aebcbd",METAL,m=24,cap=True)
    # Low steel drainage gratings in front of the kickboards.
    for z in [-6.483,-2.518,.721,6.287]:
        b.box([25.511,.047,z],[.149,.01,1.714],"272b30",PLAIN)
        for i in range(27):
            b.box([25.511,.054,z+(i-13)*.062],[.157,.007,.021],"616560",METAL)


def _skate_blade(b,hero,hockey):
    # The rocker is a polished continuous solid. The air between its two
    # stanchions and the sole remains open in side view.
    z=np.linspace(-.123,.148,27 if hero else 13)
    y=.009*(z/.145)**2+.016*np.clip((z-.111)/.037,0,1)**2
    if hockey:y+=.012*np.clip((-.092-z)/.031,0,1)**1.6
    for q in TWO:
        side=np.column_stack([z*0+q*.0025,y,z])
        b.grid([side,side+Y*.012],"a9bac4",METAL,n=q*X)
    edge=np.column_stack([z*0,y,z])
    for dy in [0,.012]:
        b.grid([edge+dy*Y-X*.0025,edge+dy*Y+X*.0025],
               "8d9fa4" if dy else "d8e0de",METAL,n=Y if dy else -Y)
    for q in TWO:
        i=0 if q<0 else -1
        b.box([0,y[i]+.006,z[i]],[.005,.012,.002],"9ba7ae",METAL)
        t=.082 if q==1 else -.077
        b.box([0,.038,t],[.059,.005,.066 if q==1 else .051],"afada1",METAL,bevel=.0015 if hero else 0)
        b.beam([0,.011,t+.014*q],[0,.037,t],.008,.023,"a6a99e",METAL,up=X)
        b.beam([0,.011,t-.024*q],[0,.037,t-.012*q],.006,.013,"c2bba7",METAL,up=X)
        if hero:
            for s in TWO:
                for u in TWO:
                    b.rod([.02*s,.034,t+.016*u],[.02*s,.037,t+.016*u],.0032,'626d70',METAL,m=12,cap=True)
    if not hockey:
        for i in range(4 if hero else 2):
            b.box([0,.012+i*.0038,.13+i*.004],[.007,.006,.006],"aeb8bf",METAL,a=rx(.79))


def skateboot(b,p,c,a,hero=False,hockey=False,size=1):
    """Cut leather upper with an open cuff, tongue, cross lacing and blade."""
    with b.at(p,rot(a)*size):
        _skate_blade(b,hero,hockey)
        m=32 if hero else 24
        t=np.linspace(0,tau,m+1)
        u=np.cos(t); v=np.sin(t)
        def loop(y,r,heel,toe):
            return np.column_stack([r*u*(1+.113*v),t*0+y,(heel+toe)/2+(toe-heel)*.5*v])
        sole=[loop(.04,.043,-.11,.133),loop(.046,.049,-.117,.144),loop(.059,.048,-.116,.144)]
        b.grid(sole,"483a35",URUSHI,smoothx=True)
        b.add(sole[0][:-1],[[0,j,j+1] for j in range(1,m-1)],"362f2c",SLATE,-Y)
        b.grid([sole[-1],sole[-1]+Y*.004],"c9b396",METAL,smoothx=True)
        # Horizontal boot sections are sculpted around the ball, instep and ankle.
        profile=[(.063,.048,-.117,.144),(.081,.049,-.115,.141),(.094,.046,-.114,.121),
                 (.109,.044,-.113,.086),(.131,.043,-.112,.054),(.155,.045,-.11,.034),
                 (.189,.048,-.105,.025),(.209,.046,-.101,.024),(.216,.043,-.1,.021)]
        surfaces=[loop(*q) for q in profile]
        b.grid(surfaces,c,SILK,smoothx=True)
        b.grid([surfaces[-1],loop(.217,.037,-.093,.015),loop(.183,.035,-.091,.012)],
               "493f42" if hockey else "76695e",CLOTH,smoothx=True)
        b.ellipsoid([0,.182,-.039],[.035,.003,.052],"372f32",CLOTH,m,4 if hero else 2)
        # A throat inset and slightly raised lace crossings follow the instep.
        widths=np.linspace(-1,1,7)
        centers=np.array([(.091,.129),(.103,.102),(.117,.078),(.134,.057),(.154,.04),(.179,.031),(.204,.028)])
        tongue=[]
        for j,(h,z) in enumerate(centers):
            tongue.append(np.stack([.025*widths,h+.004*(1-widths**2),z-.013*widths**2],1))
        tongue.append(np.stack([.021*widths,.221+.004*(1-widths**2),.026-.012*widths**2],1))
        b.grid(tongue,C(c,.73),CLOTH,n=Z)
        thread="e9dfd2" if hockey else "f3e7cb"
        for j in range(len(centers)-1):
            for s in TWO:
                i=0 if s==1 else -1
                start=tongue[j][i]+[0,.002,.003]; end=tongue[j+1][-1-i]+[0,.002,.003]
                mid=(start+end)*.5+[0,.006,.014+.003*s]
                if hero:
                    b.tube([start,mid,end],.0023,thread,ROPE,8,fac=2)
                    b.ring(start,.0043,.0015,"af9f79",METAL,16,4,rx(-.779+j*.105+pi/2))
                    b.rod(start-Z*.003,start+Z*.001,.0031,"655342",SLATE,m=12,cap=True)
                else:
                    b.grid([A([start,mid,end])-Y*.0022,A([start,mid,end])+Y*.0022],thread,ROPE,n=Z)
                    b.rod(start-Z*.003,start+Z*.001,.0038,"bda979",METAL,m=8,cap=True)
        if hero:
            for s in TWO:
                ridge=A([[.046*s,.108,-.067],[.04*s,.115,-.009],[.033*s,.084,.102]])
                b.tube(ridge,.0015,"e0c19f",ROPE,8,fac=4)
                b.tube(ridge+Y*.01,.0022,C(c,.67),SILK,8,fac=4)
                b.tube([[.006*s,.207,.031],[.032*s,.218,.051],[.044*s,.206,.048],[.024*s,.199,.037],
                        [.009*s,.207,.029],[.032*s,.176,.033],[.047*s,.155,.02]],.0024,thread,ROPE,8,fac=3)
            b.grid([surfaces[6]*[1.021,1,1.012],surfaces[7]*[1.025,1,1.012]],C(c,.79),SILK,smoothx=True)


def _mint_bench(b,z):
    # The rink-side benches in the 2023 and 2025 walk-throughs have pale
    # upholstered tops, steel tube legs and dark feet. Timber is on the dry side.
    with b.at([27.709,.043,z],-pi/2):
        b.barrier(0,0,2.716,.653)
        b.box([0,.333,0],[2.482,.041,.391],"474f59",METAL,bevel=.009)
        b.box([0,.383,0],[2.54,.077,.476],"b3d9c5",SILK,bevel=.024)
        b.box([0,.368,0],[2.548,.008,.481],"8fbbab",CLOTH,bevel=.003)
        for s in TWO:
            x=s*1.076
            for t in TWO:
                p=t*.158
                b.rod([x,.014,p],[x,.318,p],.017,"879798",METAL,m=24)
                b.rod([x,.002,p],[x,.026,p],.027,"41484e",SLATE,m=24,cap=True)
                b.rod([x,.281,p],[x,.329,p],.024,"74848a",METAL,m=24)
            b.rod([x,.267,-.16],[x,.267,.16],.015,"748388",METAL,m=24)
        b.rod([-1.077,.267,0],[1.077,.267,0],.013,"6e7a7c",METAL,m=24)
        b.box([-.98,.423,0],[.149,.004,.059],"a6cdba",PAPER)


def _seat_shell(b,p,c):
    # Pressed shell closed around the lip and the back, with a shallow bucket
    # across the seat and extra curvature around the user's shoulders.
    profile=[(-.163,.39),(-.161,.303),(-.155,.186),(-.145,.101),(-.117,.051),
             (-.068,.031),(.037,.021),(.134,.033),(.177,.029),(.194,.008),
             (.194,-.03),(.177,-.041),(.156,-.006),(.065,-.013),(-.089,-.028),
             (-.153,.006),(-.18,.048),(-.19,.164),(-.194,.328),(-.19,.383),(-.163,.39)]
    with b.at(p):
        row=[]
        for s in np.linspace(-1,1,9):
            q=[]
            for z,h in profile:
                taper=max(0,h-.24)
                q.append([s*(.202-taper*.096),h+.017*s*s-.33*taper*s*s,z+.036*s*s*(h>.066)])
            row.append(q)
        b.grid(row[::-1],c,GLAZE,smoothx=True)
        outline=[(z,h) for z,h in profile[:-1]]
        pts,faces=tria(floorplan(outline))
        for s in TWO:
            ring=[]
            for z,h in pts:
                taper=max(0,h-.24)
                ring.append([s*(.202-taper*.096),h+.017-.33*taper,z+.036*(h>.066)])
            b.add(ring,faces,C(c,.87),GLAZE,s*X)
        b.box([0,-.06,0],[.272,.049,.213],"5a6c71",METAL)
        for s in TWO:
            b.rod([s*.124,.159,-.153],[s*.124,.159,-.139],.013,"80928d",METAL,m=8,cap=True)


def _stands(b,variant):
    """Removable two-tier modules fit behind the boards, below the wall signs."""
    w=3.736
    for row in range(2):
        z=.818-.516*row; h=.47+.387*row
        b.box([0,h*.5,z],[w,h,.516],"777a78",SLATE)
        b.box([0,h+.012,z],[w+.016,.031,.506],"99988a",SLATE,bevel=.005)
        b.box([0,h+.018,z+.253],[w,.027,.027],"e5bb51",GLAZE)
        for t in TWO:
            b.box([0,h+.335,z+.079*t],[w-.125,.041,.049],"73888a",METAL)
        for j in range(7):
            x=(j-3)*.507
            tint=["478784","4b818b","73a6a3","5c8898"][(j*3+row+variant)%4]
            _seat_shell(b,[x,h+.411,z],C(tint,.975+.035*cos(j*1.78)))
            b.box([x,h+.181,z],[.083,.318,.108],"6a7b7b",METAL)
            b.box([x,h+.042,z],[.229,.044,.172],"849393",METAL)
    for t in TWO:
        x=t*(w*.5-.053)
        b.tube([[x,.47,1.01],[x,1.057,1.01],[x,1.126,.962],[x,1.526,.192],[x,1.496,.096],[x,.813,.096]],
               .023,"94a4a4",METAL,m=16,fac=3)
        b.rod([x,.967,.998],[x,1.337,.102],.013,"849b9d",METAL,m=12)


def _wall_clock(b):
    b.rod([0,0,-.041],[0,0,.047],.389,"576970",METAL,m=48,cap=True)
    b.rod([0,0,.044],[0,0,.055],.35,"faf4e6",VARNISH,m=48,cap=True)
    b.ring([0,0,.061],.365,.021,"b6b7b1",METAL,48,5,rx(pi/2))
    for j in range(12):
        a=j*tau/12
        b.box([.298*sin(a),.298*cos(a),.059],[.016,.059,.009],"40505a",METAL,a=rz(-a))
    for angle,w,length in [(2.3*pi/6,.024,.181),(.6*pi,.017,.257)]:
        b.beam([0,0,.073],[length*sin(angle),length*cos(angle),.073],w,.01,"474f5b",METAL)
    b.rod([0,0,.065],[0,0,.084],.025,"974632",METAL,m=24,cap=True)


def _score_panel(b):
    """Frozen display snapshot, with cabinet vents and a second wall mount."""
    b.box(O,[7.455,1.201,.302],"325151",METAL,bevel=.033)
    b.box([0,.003,.16],[7.267,1.063,.064],"152633",GLAZE,bevel=.015)
    for t in TWO:
        b.box([2.318*t,.013,-.123],[.144,1.454,.174],"465954",METAL,bevel=.013)
        b.box([1.623*t,0,.201],[.021,.904,.01],"678386",METAL)
        for j in range(9):
            b.box([3.441*t,-.367+j*.091,.2],[.16,.035,.009],"4a5558",METAL)
        b.label([t*2.45,.323,.201],.928,.136,"ＨＯＭＥ" if t<0 else "ＧＵＥＳＴ","9fc9be",ts='sans')
        _led(b,[t*2.45,-.112,.201],.483,"00","84c7ae")
    _led(b,[-.427,-.102,.201],.48,"14:18","ffc067")
    b.label([-.427,.334,.201],1.412,.13,"ＴＩＭＥ",IVORY,ts="sans")
    b.label([.899,.33,.201],.829,.137,"室　温","a9d4d9",ts='sans')
    _led(b,[.823,-.103,.201],.364,"09","85d2cd")
    b.label([1.246,-.108,.207],.211,.196,"℃",IVORY,ts="sans")


def _resurfacer_door(b):
    b.box([0,1.752,.003],[4.773,3.499,.237],"55656d",METAL,bevel=.011)
    for side in TWO:
        u=side*1.097
        b.box([u,1.643,.136],[2.169,3.282,.098],"78918c",METAL,bevel=.019)
        for j in range(3):
            y=.559+1.034*j
            b.box([u,y,.201],[2.039,.981,.052],"98a8a2",METAL,bevel=.013)
            if j==2:
                b.box([u,y,.234],[1.517,.592,.034],"455963",METAL,bevel=.01)
                b.box([u,y,.254],[1.427,.51,.018],"77969c",WINDOW)
            else:
                for k in range(4):
                    b.box([u,y-.25+.15*k,.231],[1.851,.013,.018],"8c9994",METAL)
            b.box([side*2.177,y,.241],[.248,.14,.053],"485658",METAL,bevel=.009)
            b.rod([side*2.217,y-.121,.272],[side*2.217,y+.121,.272],.029,"adb3ac",METAL,m=16,cap=True)
        for y in [.954,1.52]:
            b.rod([side*.142,y,.218],[side*.142,y,.352],.021,"667b7b",METAL,m=16)
        b.rod([side*.142,.923,.352],[side*.142,1.552,.352],.024,"c6c9b9",METAL,m=16,cap=True)
        b.box([side*2.267,1.613,.177],[.147,3.149,.05],"ecc14f",VARNISH)
        for k in range(14):
            y=.143+.222*k
            b.grid([[[side*2.267-.072,y+dy,.204],[side*2.267+.072,y+dy+.105,.204]] for dy in [0,.108]],
                   "424549",METAL,n=Z)
        b.box([side*1.116,.336,.254],[2.123,.144,.034],"d2ac47",METAL)
    b.box([0,3.47,.159],[2.989,.369,.123],"e3d9b6",WASHI,bevel=.009)
    b.label([0,3.469,.226],2.564,.197,"整氷車出入口　注意","a54130",ts="sans")
    for side in TWO:
        b.lathe([side*1.927,3.466,.123],[(0,.093),(.114,.086),(.167,.046),(.17,.006)],"d67c34",LIT,24)


def _side_exit(b):
    b.box([0,1.105,0],[1.316,2.213,.104],"728287",METAL,bevel=.009)
    b.box([0,1.085,.061],[1.187,2.147,.034],"9ca49f",METAL,bevel=.007)
    b.box([0,1.559,.086],[.867,.722,.023],"445862",METAL,bevel=.008)
    b.box([0,1.559,.104],[.789,.642,.017],"98acb1",WINDOW)
    b.box([0,.183,.082],[1.154,.306,.018],"7a8a88",METAL)
    b.box([0,2.401,.027],[.781,.302,.126],"287c5e",LIT,bevel=.012)
    b.label([0,2.4,.097],.622,.164,"←　出口",IVORY,ts="sans")
    b.box([-.463,1.027,.112],[.096,.261,.061],"73817e",METAL,bevel=.008)
    b.rod([-.474,1.059,.13],[-.474,1.059,.212],.022,"8f9a95",METAL,m=16)
    b.rod([-.483,1.059,.209],[-.286,1.059,.209],.019,"c2c7be",METAL,m=16,cap=True)
    for h in [.284,1.041,1.892]:
        b.rod([.588,h-.074,.086],[.588,h+.074,.086],.017,"b6bfb8",METAL,m=12,cap=True)


def _fire_hose(b):
    b.box([0,.677,.122],[.819,1.291,.238],"a74637",METAL,bevel=.022)
    b.box([0,.678,.244],[.745,1.208,.036],"cf5643",METAL,bevel=.008)
    b.box([0,.841,.271],[.657,.689,.023],"b24133",METAL,bevel=.007)
    b.rod([0,1.024,.28],[0,1.024,.306],.069,"982c25",GLAZE,m=24,cap=True)
    b.ring([0,1.024,.302],.072,.014,"e1be89",METAL,24,4,rx(pi/2))
    b.label([0,.733,.289],.407,.141,"消火栓",IVORY,ts="sans")
    b.label([0,.349,.268],.514,.081,"ＦＩＲＥ",IVORY,ts="sans")
    b.box([.296,.689,.301],[.037,.128,.046],"d5c8a9",METAL,bevel=.006)
    for j in range(4):
        b.box([0,.144+j*.025,.264],[.432,.012,.008],"912b25",METAL)


def _fire_stand(b):
    # Extinguisher, hose, call point and two fire alarm bells match the return duct side.
    b.box([0,.064,.18],[.336,.072,.26],"ddd5bc",METAL,bevel=.009)
    b.lathe([0,.094,.191],[(0,.084),(.018,.086),(.325,.086),(.361,.071),(.383,.023)],
            "bc3d32",GLAZE,32)
    b.rod([0,.479,.191],[0,.535,.191],.018,"adb6ad",METAL,m=24,cap=True)
    b.box([.029,.544,.191],[.138,.027,.031],"323943",METAL,bevel=.005)
    b.box([.036,.52,.188],[.134,.016,.034],"96412f",METAL,a=rz(-.188),bevel=.005)
    b.tube([[-.019,.504,.173],[-.132,.494,.209],[-.126,.277,.266],[-.109,.173,.272]],
           .011,"292d2e",SLATE,m=16,fac=4,cap=True)
    b.box([0,.324,.277],[.1,.112,.008],"f6ddaf",PAPER)
    b.box([0,.759,.024],[.295,.154,.026],"b64037",METAL,bevel=.005)
    b.label([0,.762,.041],.239,.083,"消火器",IVORY,ts="sans")
    b.box([0,1.573,.085],[.269,.591,.167],"d8ddd4",METAL,bevel=.017)
    for j,r in enumerate([.087,.054]):
        y=1.444+j*.292
        b.rod([0,y,.17],[0,y,.212],r,"a22c32",METAL,m=24,cap=True)
        b.ring([0,y,.213],r*.893,.008,"b77465",METAL,24,5,rx(pi/2))
    b.barrier(0,.164,.505,.506)


def _ice_ventilation(b):
    for q in TWO:
        z=q*11.426
        b.rod([-26.8,4.658,z],[24.814,4.658,z],.232,"a7b5b4",METAL,m=24,cap=True)
        for i,x in enumerate(np.arange(-25.79,24.69,1.559)):
            b.rod([x-.016,4.658,z],[x+.016,4.658,z],.24,"7e908e",METAL,m=24)
            if i%3==1:
                b.ring([x,4.658,z],.244,.013,"7c8585",METAL,24,4,rz(pi/2))
                b.rod([x,4.901,z],[x,5.693,z],.014,"819390",METAL,m=12)
            if i%4==1:
                with b.at([x+.464,4.627,z-q*.213],0 if q<0 else pi):
                    b.box(O,[.845,.221,.126],"717f82",METAL,bevel=.009)
                    b.box([0,0,.067],[.777,.163,.016],"39464a",METAL)
                    for j in range(5):
                        b.box([0,.029*(j-2),.089],[.779,.014,.048],"b7c2be",METAL,a=rx(.377))
        if q==-1:
            b.rod([24.806,4.658,z],[33.914,4.658,z],.232,"a7b5b4",METAL,m=24)
    # The large elbow turns down precisely beside the far mint bench.
    bend=[[24.754,4.658,11.426],[25.736,4.658,11.426],[26.043,4.544,11.426],
          [26.219,4.316,11.426],[26.291,4.004,11.426],[26.291,3.719,11.426],
          [26.432,3.501,11.426],[26.765,3.332,11.426],[27.264,3.332,11.426],
          [27.522,3.198,11.426],[27.624,2.918,11.426],[27.624,2.265,11.426],
          [27.624,1.331,11.426],[27.624,.943,11.426],[27.776,.642,11.426],
          [28.058,.507,11.426],[28.652,.509,11.426]]
    b.tube(bend,.232,"a9b6b7",METAL,m=32,fac=4)
    for i,y in enumerate(np.arange(.982,2.906,.184)):
        b.ring([27.623,y,11.426],.232,.009 if i%3 else .016,"87989a",METAL,32,5)
    for i in [1,3,5,7,9,12,14,15]:
        v=A(bend[i+1])-A(bend[i-1])
        b.ring(bend[i],.235,.011,"758789",METAL,32,4,rz(atan2(-v[0],v[1])))
    for y in [1.129,2.733]:
        b.box([27.622,y,11.936],[.07,.075,.628],"849398",METAL,bevel=.005)
        b.ring([27.623,y,11.426],.238,.023,"7b8387",METAL,32,4)
    with b.at([29.39,.04,11.557],pi):
        b.box([0,.521,0],[1.732,1.014,.818],"aeb5b0",METAL,bevel=.019)
        for t in TWO:
            b.box([t*.419,.541,.417],[.814,.86,.033],"849293",METAL,bevel=.009)
            b.box([t*.419,.541,.44],[.769,.821,.029],"c3c7be",METAL,bevel=.009)
            b.box([t*.091,.533,.47],[.036,.149,.047],"647477",METAL,bevel=.005)
        b.box([-.569,.824,.462],[.303,.093,.014],"536e73",METAL)
        for i in range(8):
            b.box([.436,.281+.039*i,.46],[.53,.016,.017],"788383",METAL)
    b.barrier(28.731,11.711,3.342,1.495)


def _chilled_water(b):
    """A small bottle-fed cooler, downward spigots and separate drip tray."""
    b.box([0,.541,.265],[.579,1.076,.529],"c6cdcb",METAL,bevel=.034)
    b.box([0,.139,.244],[.594,.17,.528],"456478",METAL,bevel=.021)
    b.box([0,.747,.546],[.446,.44,.041],"426775",METAL,bevel=.016)
    b.box([0,.716,.57],[.398,.318,.029],"344950",METAL,bevel=.009)
    b.box([0,.538,.637],[.476,.054,.193],"657881",METAL,bevel=.009)
    for i in range(7):
        b.box([.051*(i-3),.568,.645],[.021,.007,.146],"c6ccc8",METAL)
    for q in TWO:
        u=.116*q
        b.rod([u,.853,.578],[u,.853,.664],.023,"9ca3a0",METAL,m=24)
        b.rod([u,.847,.664],[u,.803,.664],.018,"c6c9c1",METAL,m=24,cap=True)
        b.box([u,.88,.636],[.063,.043,.138],"4784b2" if q>0 else "bb5b43",GLAZE,bevel=.013)
    b.lathe([0,1.054,.251],[(0,.117),(.057,.119),(.071,.098),(.096,.098),(.147,.183),
                              (.191,.199),(.429,.199),(.472,.179),(.48,.033)],"75aaba",GLAZE,m=32)
    for h in [1.273,1.321,1.458,1.481]:
        b.ring([0,h,.251],.196,.013,"9ac4ca",GLAZE,32,5)
    b.rod([0,1.532,.251],[0,1.537,.251],.037,"98bdc3",METAL,m=24,cap=True)
    b.label([0,.411,.536],.378,.07,"飲　料　水","385a68",ts="sans")
    b.barrier(0,.37,.777,.959)


def _shoe_shelves(b,z,section):
    with b.at([31.73,.045,z],-pi/2):
        cubbies(b,O,12,6,.279,.251,.384,"b09b7d","6d5d4e")
        b.barrier(0,-.207,3.517,.718)
        for i in range(12):
            for j in range(6):
                x=(i-5.5)*.279;y=j*.251+.017
                if rnd()<.28:
                    color=choose(["364053","eae1d6","9e6344","514955"])
                    for side in TWO:
                        skateboot(b,[x+side*.058,y,-.162],color,U(-.17,.17)*.62,
                                  hockey=color in ["364053","514955"],size=.907+.022*((i+j*3)%4))
        for j in range(7):
            b.box([0,j*.251,.006],[3.381,.024,.017],"d5b47e",WOOD,bevel=.004)
            if j<6:
                for i in range(12):
                    x=(i-5.5)*.279
                    b.box([x,j*.251,.018],[.119,.02,.009],
                          ["efe7d2","d5decb","ebc891"][(j+section)%3],PAPER)
                    b.label([x,j*.251,.024],.048,.015,f"{(5-j)*12+i+1:02d}","514538",ts="sans")
        for t in TWO:
            b.box([t*1.687,.775,-.184],[.043,1.587,.408],"967756",WOOD,bevel=.006)
            for y in [.091,1.463]:
                b.rod([t*1.687,y,.018],[t*1.687,y,.025],.009,"655b51",METAL,m=12,cap=True)
        b.box([0,1.663,-.159],[3.459,.283,.341],"385864",METAL,bevel=.018)
        b.box([0,1.658,.024],[3.388,.235,.018],"4d7783",GLAZE,bevel=.005)
        b.label([0,1.659,.038],1.711,.143,"貸靴返却口" if z>5 else "下　足　箱",IVORY,ts="sans")
        for t in TWO:
            b.label([t*1.427,1.665,.038],.187,.133,"ＡＢＣ"[section],"f7dd9f",ts='sans')


def _rental_counter(b):
    with b.at([31.729,.043,-3.47],-pi/2):
        b.barrier(0,-.741,4.527,2.042)
        b.box([0,.519,-.724],[4.374,.949,1.532],"ad794b",WOOD,bevel=.011)
        b.box([0,.076,-.703],[4.411,.079,1.557],"755737",WOOD,bevel=.007)
        b.box([0,.965,-.707],[4.427,.068,1.626],"745133",WOOD,bevel=.009)
        b.box([0,1.016,-.686],[4.509,.064,1.707],"e1c39b",WOOD,bevel=.014)
        b.box([0,1.052,-.707],[4.489,.023,1.651],"ead8b6",VARNISH,bevel=.006)
        for i in range(9):
            x=i*.454-1.816
            with b.at([x,.489,.05]):
                b.box(O,[.426,.731,.064],"855d3c",WOOD,bevel=.009)
                b.box([0,-.058,.039],[.383,.559,.022],"bd8e5d",WOOD,bevel=.008)
                b.box([0,.254,.041],[.394,.142,.026],"f8eddb",WASHI,bevel=.007)
                b.label([0,.254,.058],.222,.084,str(i+19)+" cm",SUMI,ts="sans")
                for q in TWO:
                    b.rod([q*.08,.094,.049],[q*.08,.094,.093],.009,"7c7361",METAL,m=16)
                    for h in [-.256,.113]:
                        b.box([q*.172,h,.056],[.021,.051,.013],"816945",METAL)
                b.rod([-.089,.094,.091],[.089,.094,.091],.011,"a99f8b",METAL,m=16,cap=True)
        b.box([0,2.247,-.167],[4.497,.482,.335],"804236",METAL,bevel=.014)
        b.box([0,2.247,.012],[4.414,.405,.03],"b85b4a",VARNISH,bevel=.009)
        b.label([0,2.247,.031],3.946,.228,"貸靴　フィギュア ・ ホッケー",IVORY,ts="sans")
        for x in [-1.836,0,1.836]:
            b.rod([x,2.459,-.167],[x,3.528,-.167],.021,"787c78",METAL,m=16)
        for q in TWO:
            x=q*1.515
            b.box([x,1.088,-.201],[.829,.041,.485],"457777",SLATE,bevel=.011)
            b.box([x,1.121,.042],[.647,.104,.025],"42636b",METAL,bevel=.005)
            b.label([x,1.121,.059],.537,.059,"フィギュア" if q<0 else "ホッケー",IVORY,ts="sans")
            for side in TWO:
                skateboot(b,[x+side*.136,1.109,-.191],"ede6cf" if q<0 else "26394e",
                          side*.179+q*.598,hero=True,hockey=q>0)
        b.box([0,1.081,-.358],[.511,.033,.309],"606568",METAL,bevel=.009)
        b.box([0,1.227,-.441],[.176,.282,.083],"757a79",METAL,bevel=.008)
        b.box([0,1.368,-.369],[.524,.304,.087],"3d474b",METAL,a=rx(-.11),bevel=.011)
        b.box([0,1.369,-.318],[.468,.253,.015],"335869",GLAZE,a=rx(-.11))
        b.label([0,1.372,-.304],.364,.062,"貸靴受付",IVORY,rx(-.11),ts="sans")
        b.box([.754,1.093,-.071],[.333,.046,.217],"3f6568",GLAZE,bevel=.012)
        b.box([.754,1.117,-.071],[.29,.006,.168],"688d8a",CLOTH)
        for i in range(5):
            b.box([-.71,1.074+i*.01,-.137],[.298,.01,.221],C("e9e2cc",.97+.009*i),PAPER,a=.026*(i-2))
        # Altered eye line behind the desk. Size cards and hooks stay visible
        # above the handed-out shoes even when approached from the dry aisle.
        for i in range(5):
            x=(i-2)*.851
            b.box([x,1.62,-1.81],[.847,1.114,.298],"6b6252",WOOD,bevel=.006)
            b.box([x,2.174,-1.619],[.829,.204,.101],"397077",METAL,bevel=.006)
            b.label([x,2.173,-1.562],.622,.119,f"{19+i*2} − {20+i*2} cm",IVORY,ts="sans")
            for j in range(3):
                y=1.111+.314*j
                b.box([x,y,-1.496],[.857,.031,.399],"ae9776",WOOD,bevel=.005)
                for k in range(3):
                    u=x+(k-1)*.278
                    if (i+k+2*j)%6==0:continue
                    h=.146+.009*((i+j)%4)
                    tint=["798e88","b28155","698394","a66746","93836b"][(i+2*j+k)%5]
                    b.box([u,y+.017+h*.5,-1.495],[.261,h,.343],tint,PAPER,bevel=.004)
                    b.box([u,y+h+.014,-1.495],[.269,.047,.356],C(tint,1.13),PAPER,bevel=.007)
                    b.box([u,y+.091,-1.319],[.181,.076,.009],"f0e7d4",PAPER)
                    b.label([u,y+.09,-1.309],.118,.043,f"{19+i*2+(k+j)%2} cm",SUMI,ts="sans")


def _skating_helmet(b,p,c,yaw,label):
    """A rounded shell and separate foam rim shaped around ears and brow."""
    with b.at(p,yaw):
        a=np.linspace(0,tau,25); u=np.cos(a); v=np.sin(a)
        brow=.043*np.maximum(0,v)**1.45-.019*np.maximum(0,1-v*v)
        rows=[]
        for h,r in [(0,.99),(.014,1),(.058,1),(.093,.916),(.124,.737),(.147,.405),(.154,.047)]:
            rows.append(np.column_stack([.113*r*u,h+brow*r,.126*r*v]))
        b.grid(rows,c,GLAZE,smoothx=True)
        b.grid([rows[0]*[.89,1,.89]+Y*.014,rows[0]-Y*.009,rows[1]],"242c32",SLATE,smoothx=True)
        b.ellipsoid([0,.061,0],[.091,.031,.104],"36393a",SLATE,16,4)
        b.rod([0,.151,0],[0,.155,0],.007,"343940",SLATE,m=16,cap=True)
        b.box([0,.084,.122],[.064,.034,.005],"e8e8dd",PAPER,a=rx(-.165))
        b.label([0,.084,.126],.044,.027,label,"35424a",rx(-.165),ts="sans")
        for q in TWO:
            with b.at([q*.109,.044,-.009],q*pi/2):
                b.rod([0,0,0],[0,0,.006],.014,"293138",SLATE,m=16,cap=True)
                b.rod([.05,.058,-.028],[.05,.058,-.011],.008,"232b30",SLATE,m=12,cap=True)
        for x in [-.038,0,.038]:
            b.ellipsoid([x,.145-.11*abs(x),.043],[.007,.005,.019],"344048",SLATE,m=12,n=4,a=rx(.289))


def _helmet_carts(b):
    """Returnable helmets are divided by size on two rolling wire baskets."""
    for k in range(2):
        with b.at([28.968+k*1.286,.044,-11.805],.019 if k else -.009):
            b.barrier(0,0,1.341,.928)
            b.box([0,.207,0],[1.209,.068,.684],"343940",SLATE,bevel=.014)
            b.box([0,.246,0],[1.197,.025,.673],"8c999b",METAL,bevel=.009)
            for q in TWO:
                for t in TWO:
                    x=.494*q;z=.253*t
                    b.rod([x,.082,z-.023],[x,.082,z+.023],.075,"2b2f35",SLATE,m=24,cap=True)
                    b.rod([x,.082,z-.029],[x,.082,z+.029],.041,"969d9c",METAL,m=24,cap=True)
                    b.rod([x,.079,z-.031],[x,.079,z+.031],.014,"414949",METAL,m=16,cap=True)
                    b.box([x,.144,z],[.031,.121,.074],"818e91",METAL,bevel=.005)
                    if t==1:
                        b.box([x,.018,z],[.134,.033,.089],"dfb44d",GLAZE,bevel=.006)
                        b.box([x+.068*q,.031,z],[.026,.048,.089],"d7a942",GLAZE,bevel=.006)
                u=.576*q
                b.tube([[u,.241,-.317],[u,.992,-.317],[u,1.119,-.239],
                        [u,1.119,.239],[u,.992,.317],[u,.241,.317]],.016,"999f99",METAL,m=16,fac=3)
                for j in range(10):
                    z=(j-4.5)*.061
                    b.rod([u,.243,z],[u,.962,z],.0037,"a3aaa7",METAL,m=6)
                for i in range(11):
                    y=.274+i*.068
                    b.rod([u,y,-.319],[u,y,.319],.0039,"979f99",METAL,m=6)
                    b.rod([-.581,y,q*.319],[.581,y,q*.319],.0043,"a7b2b0",METAL,m=6)
                for i in range(18):
                    x=(i-8.5)*.063
                    b.rod([x,.247,q*.319],[x,.955,q*.319],.0037,"96a29d",METAL,m=6)
                b.rod([-.59,.959,.318*q],[.59,.959,.318*q],.01,"a6afad",METAL,m=12,cap=True)
            for i in range(4):
                tag=2*k+i//2
                c=["d4a934","304e81","a93432","343639"][tag]
                name=["XS","S","M","L"][tag]
                for j in range(4):
                    yaw=.74*sin((j+1)*32.18+i*1.263+k*1.85)
                    with b.at([.274*(i-1.5),.297+j*.177,.137],rx(.095*sin(i+j))@rz(.126*cos(i+2*j))):
                        _skating_helmet(b,O,c,yaw,name)
                    b.ellipsoid([.274*(i-1.5),.357+j*.178,-.124],[.125,.098,.132],C(c,.91),GLAZE,16,6)
            b.box([0,.579,.341],[.645,.574,.025],"f2efdf",PAPER,bevel=.005)
            for j,text in enumerate(["ヘルメット","安全のためヘルメットの","着用をおすすめします","無料で貸し出しています"]):
                b.label([0,.724-j*.104,.359],.562,.095 if j==0 else .041,text,SUMI,ts="sans")
            for s in TWO:
                tag=2*k+(1 if s>0 else 0)
                tint=["d5a42f","304570","a83037","343130"][tag]
                for y,z,scale in [(.959,.341,.53),(1.648,-.561,1)]:
                    b.box([s*.296,y,z],[.419*scale,.294*scale,.026],"f4eee0",PAPER,bevel=.004)
                    b.label([s*.296,y,z+.017],.25*scale,.203*scale,["XS","S","M","L"][tag],tint,ts="sans")


def _ice_lobby(b):
    for z in [-5.36,-1.49,1.424,6.294]:
        _mint_bench(b,z)
    for i,z in enumerate([-4.848,-5.084]):
        skateboot(b,[27.733,.465,z],"eee1c8",-.991-i*.24,hero=True)
    # Complete the wall behind the interrupted line of counters. Narrow gaps
    # between the former shoe shelves used to lead into a dead strip behind.
    for left,right in [(-12.131,-5.832),(-1.183,12.131)]:
        b.box([32.169,1.76,(left+right)*.5],[.099,3.476,right-left],"d0c9b8",WASHI)
    for z in [-5.836,-1.183]:
        b.box([32.93,1.76,z],[1.625,3.476,.092],"b7ad93",WASHI)
    b.barrier(32.978,0,2.635,24.337)
    for t in np.arange(-11.811,12,.911):
        if -5.832<t<-1.183:continue
        b.box([32.092,1.782,t],[.044,3.339,.037],"b0a893",METAL)
    for j,z in enumerate([-8.07,1.19,8.04]):
        _shoe_shelves(b,z,j)
    _rental_counter(b)
    with b.at([32.197,.043,-6.061],-pi/2):
        _chilled_water(b)
    with b.at([32.159,.043,4.617],-pi/2):
        _locker_bank(b,7,5,"b3c6c0","739e98")
        b.box([0,2.437,.205],[2.746,.341,.38],"476674",METAL,bevel=.013)
        b.label([0,2.438,.399],2.234,.167,"コインロッカー",IVORY,ts="sans")
    for q in TWO:
        with b.at([29.219,.043,8.842*q],-pi/2):
            _runner(b,0,0,2.913,1.791,0,"4c5357")
            with b.at([0,.02,0]):
                _sideline(b,2.34)
            if q>0:
                for t in TWO:
                    skateboot(b,[.666+t*.116,.458,0],"344457",t*.211+.551,hero=True,hockey=True)
        # The old authoring stream drew 48 palette samples per end of the hall.
        colors=[choose(["d84545","c7bd89","4f8554","758fa7"]) for _ in range(48)]
        with b.at([32.046,.043,q*10.633],-pi/2):
            _vend(b,"a74842" if q<0 else "528591",2 if q<0 else 0,colors)
        with b.at([26.539,.043,q*12.045],0 if q<0 else pi):
            _fire_stand(b)
        b.barrier(26.608,q*12.163,.556,.513)
        b.barrier(22.158,q*12.163,.545,.506)
        with b.at([24.435,.042,q*12.342],0 if q<0 else pi):
            b.box([0,1.029,.176],[1.286,2.052,.363],"707c7e",METAL,bevel=.009)
            for i in range(3):
                x=(i-1)*.407
                b.box([x,1.059,.368],[.394,1.928,.039],"9da7a2",METAL,bevel=.007)
                b.box([x-.131,.951,.4],[.05,.253,.029],"404a4c",METAL,bevel=.006)
                b.box([x,1.636,.394],[.196,.069,.011],"eee8dc",PAPER)
                for j in range(5):
                    b.box([x,1.744+j*.033,.394],[.205,.009,.013],"667374",METAL)
            b.barrier(0,.22,1.457,.651)
    with b.at([27.609,.044,-12.337]):
        _fire_hose(b)
        b.barrier(0,.132,1.001,.505)
    _helmet_carts(b)
    # A service cupboard fills the narrow return behind the northern vendor.
    with b.at([31.368,.043,-11.849]):
        b.barrier(0,.029,1.01,1.183)
        b.box([0,1.046,0],[.873,2.087,.938],"768584",METAL,bevel=.009)
        for q in TWO:
            b.box([q*.212,1.061,.479],[.411,1.999,.042],"abb5b0",METAL,bevel=.007)
            b.box([q*.057,.978,.514],[.053,.222,.028],"445656",METAL,bevel=.005)
            for j in range(5):
                b.box([q*.212,1.706+j*.045,.5],[.253,.021,.021],"6d7777",METAL)
    with b.at([30.917,.044,12.329],pi):
        _lobby_bins(b)
    _runner(b,30.703,-3.452,1.332,4.976,.044,"485c60")
    _runner(b,30.362,4.59,1.949,1.521,.044,"455d5e")
    for x in (26.62,29.48,32.71):
        for z in np.arange(-10.14,11,3):
            litbar(b,x,3.453,z,.198,1.514)
            b.light([x,3.322,z],4.12,"fff4df",.493)
    # The air elbow descends just outside this soffit.
    b.box([29.68,3.61,-.749],[8.11,.248,23.354],"dedfce",WASHI)
    b.box([30.937,3.61,11.68],[5.552,.248,1.5],"dedfce",WASHI)
    b.box([26.891,3.61,12.121],[2.532,.248,.611],"dedfce",WASHI)
    b.box([25.657,3.526,-.749],[.101,.217,23.331],"9a9f97",METAL,bevel=.009)
    # Direction markings are flush to the actual plexiglass, on both faces.
    for z in [-6.122,-2.614,2.629,6.121]:
        with b.at([25.022,1.844,z],pi/2):
            b.label(O,1.355,.264,"←　滑走方向","ba5948",ts="sans")
            b.label([0,-.209,0],1.22,.076,"SKATING  DIRECTION","ad624e",ts="sans")
            b.label([0,.285,-.01],1.231,.134,"滑走方向　→","b65243",pi,ts="sans")
    with b.at([25.028,1.927,-4.32],pi/2):
        b.box(O,[.797,.835,.015],"efebdc",WASHI)
        for q in TWO:
            b.box([0,q*.396,.011],[.789,.032,.01],"568a86",METAL)
            for t in TWO:
                b.rod([t*.356,q*.392,.012],[t*.356,q*.392,.023],.009,"b1bcb7",METAL,m=16,cap=True)
        for i,t in enumerate(["リンク利用案内","滑走方向を守ってください","手袋を着用してください","休憩中はリンクの外へ"]):
            b.label([0,.301-.112*i,.011],.632,.079 if i==0 else .043,t,MINT if i==0 else SUMI,ts="sans")
        for j in range(3):
            u=(j-1)*.226
            b.rod([u,-.239,.009],[u,-.239,.021],.078,["dfab36","508798","c3654f"][j],GLAZE,m=24,cap=True)
            b.label([u,-.237,.024],.11,.068,["←","手袋","休憩"][j],IVORY,ts="sans")
        b.label([0,.097,-.013],.679,.096,"リンク利用案内",MINT,pi,ts="sans")
        b.label([0,-.077,-.013],.69,.064,"手袋を着用してください",SUMI,pi,ts="sans")


def _rink_end_walls(b):
    for x in [-27.02,33.92]:
        b.box([x,3.33,0],[.167,6.66,25.02],"b6afa1",WASHI)
        for z in np.arange(-12,12.21,1.5):
            b.box([x+(.133 if x<0 else -.133),3.14,z],[.24,6.28,.089],"8b9597",METAL)
    with b.at([-26.656,0,-9.294],pi/2):
        _resurfacer_door(b)
    with b.at([-26.659,0,9.294],pi/2):
        b.box([0,1.687,0],[4.921,3.371,.276],"6c7d81",METAL)
        for y in np.arange(.25,3.4,.13):
            b.box([0,y,.14],[4.8,.029,.044],"91a4a6",METAL)
        for t in TWO:
            b.box([t*2.437,1.708,.182],[.137,3.44,.161],"43585b",METAL,bevel=.009)
        b.box([0,3.487,.107],[5.135,.327,.492],"698383",METAL,bevel=.013)
        b.box([0,.217,.172],[4.811,.071,.094],"5d7075",METAL,bevel=.009)
    with b.at([-26.579,2.879,0],pi/2):
        b.box(O,[11.381,1.426,.166],"627e7a",METAL,bevel=.018)
        b.box([0,0,.088],[11.253,1.317,.037],"fcfaf1",WASHI)
        b.label([0,.184,.113],9.97,.546,"健民スポレクプラザ","256e72",ts="sans")
        b.label([0,-.342,.113],6.194,.281,"ISHIKAWA   ICE   SKATING   RINK","508a92",ts="sans")
    with b.at([-26.544,4.404,0],pi/2):
        _score_panel(b)
    for t in TWO:
        with b.at([-26.637,0,t*2.564],pi/2):
            _stands(b,0 if t<0 else 1)
        with b.at([-26.635,0,t*5.831],pi/2):
            _fire_hose(b)
        with b.at([-26.521,3.896,t*6.134],pi/2):
            _wall_clock(b)
        with b.at([32.24,4.762,t*5.443],-pi/2):
            b.box(O,[7.346,1.461,.343],"a5afa6",METAL,bevel=.01)
            for j in range(6):
                x=(j-2.5)*1.184
                b.box([x,0,.181],[1.09,1.317,.057],"667f83",METAL)
                b.box([x,0,.227],[1.038,1.269,.041],"82a2a5",WINDOW)
                b.box([x,.31,.26],[1.094,.036,.037],"c2cbbf",METAL)
    for j in range(5):
        b.box([-25.391-.247*j,.086+j*.085,0],[.249,.172+j*.17,1.232],"808b86",SLATE)
        b.box([-25.393-.247*j,.174+j*.17,0],[.197,.009,1.228],"acafa3",SLATE)
    # Two short side modules in otherwise empty spans. The ice-facing
    # silhouette stays low and keeps the existing exit bays unobstructed.
    for i,(x,z) in enumerate([(-15.648,-12.291),(-15.648,12.291),(2.141,-12.291),(2.141,12.291)]):
        with b.at([x,0,z],0 if z<0 else pi):
            _stands(b,i)
    for t in TWO:
        for j in range(6):
            x=-19.9+7.89*j
            b.box([x,3.197,t*12.106],[2.142,.62,.144],"55726d",METAL,bevel=.009)
            with b.at([x,3.197,t*12.026],pi if t==1 else 0):
                b.box(O,[2.077,.555,.039],"e9ece5",VARNISH)
                b.label([0,0,.026],1.894,.211,["←　滑走方向","健民スポレクプラザ","ＩＣＥ　ＲＩＮＫ"][j%3],"487470",ts="sans")
        for x in [-11.04,11.04]:
            with b.at([x,3.967,t*12.073],0 if t<0 else pi):
                _wall_clock(b)


# The steel cellular roof, mint benches and return duct follow the visitor
# photos at celeron1ghz.hatenablog.com/entry/2023/10/15/211533. Small portable
# stands, scoreboard and the service-side layout are inferred furnishings.
def ice():
    b=location("ice","健民スポレクプラザ · アイスリンク",[9.27,7.22,1.231,.071,0],fov=56,shadow=[3,0,41],mist=.00079,ambient=[1.066,1.09,1.11])
    m=b.metadata
    m.update(water=0,sounds={"shop":[[31,1.4,-3],[25,1.1,7]],"wild":0})
    points(b,boards=[26.84,-6.52,2.536,-.113,.047],rink=[15.9,.32,1.564,.086,0],
           shoes=[26.451,5.424,-1.142,-.13,.047],entry=[30.95,5.125,1.35,-.065,.047])
    shelter(b,3,0,62,27,7.37,wood=False)
    m["routes"]=[[0,[[9.27,7.22],[22.832,4.382],[26.505,4.382],[26.451,5.424]],.047],
                 [.047,[[26.84,-6.52],[26.61,-7.533],[28.154,-7.599],[28.461,-3.819],[30.27,-3.516]],.047],
                 [.047,[[30.95,5.125],[28.317,4.406],[26.582,4.406],[20.2,4.406],[15.9,.32]],0],
                 [0,[[-19.4,-9.53],[19.4,-9.53],[23.381,-6.912],[23.381,6.912],[19.4,9.53],
                      [-19.4,9.53],[-23.381,6.912],[-23.381,-6.912],[-19.4,-9.53]],0],
                 [.047,[[26.611,-9.739],[26.611,9.743],[28.174,9.743],[28.174,4.591],[30.301,4.591]],.047]]
    # Perimeter with 4 metre corner arcs. Keep a real gap from the bench to the rink.
    ice=rect(-21,-7,21,7).buffer(4,quad_segs=24)
    b.polygon(ice,0,"dae4f2",ICE,group="water")
    b.polygon(rect(-27,-12.8,34,12.8).difference(ice),-.009,'6b6864',69)
    b.walk(ice.buffer(-.33))
    b.walk(unary_union([rect(25.27,-10.84,33.5,10.84),rect(20.65,-12.11,32.8,12.14).difference(ice.buffer(.34))]),.047)
    b.walk(rect(24.46,3.56,26.17,5.28),.019)
    paver(b,29.43,0,8.45,24.62,.043,.55,'615e63',SLATE)
    b.polygon(rect(20.65,-12.11,25.205,12.14).difference(ice.buffer(.127)),.043,"5c6166",SLATE)
    for s in TWO:
        for x in np.arange(-20.25,21,1.5):
            rink_board(b,[x,0,s*11],1.5,0 if s<0 else pi,abs(x)>13.45,False)
        for z in np.arange(-6.125,7,1.75):
            if s>0 and 3.5<z<5.25:continue
            rink_board(b,[s*25,0,z],1.75,-s*pi/2,True,True)
        for t in TWO:
            for i in range(10):
                a=pi*(i+.5)/20
                x=s*(21+3.995*cos(a));z=t*(7+3.995*sin(a))
                rink_board(b,[x,0,z],.628,atan2(-s*cos(a),-t*sin(a)),True,False)
    for s in TWO:
        for x in [-8.47,0,8.47]:
            b.box([x,.642,s*10.945],[.127,.946,.008],"3977ae" if x else "af4b43",GLAZE)
    _rink_gate(b)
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
                    _side_exit(b)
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
    _rink_end_walls(b)
    _ice_ventilation(b)
    _ice_lobby(b)
    # Preserve the light order, including the hall's tie-breaks at equal distance.
    for t in TWO:
        for j in range(6):
            b.light([-19.9+7.89*j,4.29,t*10.61],6.73,"fdfff7",.61)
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
                b.box([s*w*.5,h*.5,0],[.067,h,.067],"277345",METAL,bevel=.007)
                b.box([0,h*.5*(1+s),0],[w,.079,.079],"23674d",METAL,bevel=.008)
        # Knotted cord, not a grid painted onto the scenery.
        for i in np.linspace(0,w,int(w/.066)+1):
            b.rod([i-w*.5,0,0],[i-w*.5,h,0],.0025,"165a3a",ROPE,m=4)
        for i in np.linspace(.012,h,int(h/.066)+1):
            b.rod([-w*.5,i,.001],[w*.5,i,.001],.0022,"277147",ROPE,m=4)


def _helmet(b,p,shade,highlight,yaw):
    """One-piece protective shell, a bill curved both ways and two ear guards."""
    with b.at(p,yaw):
        ring=np.linspace(0,tau,33)
        u=np.cos(ring); v=np.sin(ring)
        rows=[]
        for h,r in [(0,.975),(.011,1),(.047,.973),(.078,.85),(.101,.63),(.117,.34),(.124,.055)]:
            rows.append(np.column_stack([.113*r*u,h+.015*v,.134*r*v-.009*h]))
        b.grid(rows,shade,VARNISH,smoothx=True)
        b.rod([0,.12,0],[0,.126,0],.008,highlight,METAL,m=24,cap=True)
        b.grid([rows[0]*[.935,1,.935]-Y*.009,rows[0],rows[1]],highlight,GLAZE,smoothx=True)
        b.ellipsoid([0,.024,0],[.104,.032,.124],"313037",CLOTH,24,7)
        for side in TWO:
            with b.at([side*.105,-.021,.027],side*pi/2):
                b.ellipsoid(O,[.058,.057,.014],shade,VARNISH,24,8,rz(side*.21))
                b.rod([0,-.013,.01],[0,-.013,.015],.017,"16232b",PLAIN,m=24,cap=True)
                b.ring([0,-.013,.014],.016,.0038,highlight,METAL,24,4,rx(pi/2))
                for k in [-.03,.03]:
                    b.rod([k,.008,.009],[k,.008,.015],.004,"bad0cd",METAL,m=12,cap=True)
            for dz in [-.048,-.014,.02]:
                b.ellipsoid([side*.045,.107+.106*dz,dz],[.005,.003,.014],"202932",SLATE,12,4,rz(-side*.48))
        brim=[]
        x=np.linspace(-1,1,25)
        for d in [0,.83,1]:
            brim.append(np.column_stack([.098*x,.021-.019*x*x-.009*d*d,
                                         .123-.055*x*x+.082*d*(1-.62*x*x)]))
        b.grid(brim,shade,VARNISH)
        b.grid([brim[2],brim[2]-Y*.007],highlight,METAL)
        b.grid(A(brim[::-1])-Y*.007,"303631",CLOTH)
        for side in [0,-1]:
            edge=A(brim)[:,side]
            b.grid([edge,edge-Y*.007],shade,VARNISH)


def _bat_rack(b,idx):
    """Barrels sit in rubber-lined cups. Each handle rests in a separate fork."""
    with b.at([-1.327,0,4.384]):
        b.barrier(0,.029,.976,.56)
        b.box([0,.064,0],[.844,.079,.366],"38594e",METAL,bevel=.013)
        b.box([0,.107,0],[.821,.016,.34],"333639",SLATE,bevel=.006)
        for side in TWO:
            for t in TWO:
                b.rod([side*.359,.002,.139*t],[side*.359,.035,.139*t],.032,"364043",SLATE,m=24)
            u=side*.382
            b.rod([u,.083,-.128],[u,1.438,-.128],.017,"738681",METAL,m=24,cap=True)
            b.rod([u,.121,-.126],[u,.511,-.126],.02,"385e56",METAL,m=24)
            b.rod([u,.023,.114],[u,.495,-.124],.012,"527b72",METAL,m=24)
        for y in [.449,.677,1.251,1.436]:
            b.rod([-.398,y,-.129],[.398,y,-.129],.017,"76978f",METAL,m=24,cap=True)
        b.box([0,.65,-.052],[.816,.064,.128],"b97d49",WOOD,bevel=.011)
        for j in range(3):
            u=(j-1)*.239
            barrel=choose(["364059","c8bba2","4a4942"])
            grip=['883e38','2d3545','594741'][(idx+j)%3]
            badge=['edba51','74bfbb','e88a69'][j]
            h=[.798,.824,.848][j]; r=.031+j*.0013
            b.ring([u,.121,.077],.054,.009,"65716e",SLATE,24,5)
            for side in TWO:
                b.rod([u+side*.052,.654,-.044],[u+side*.052,.654,.091],.012,"86603b",WOOD,m=24,cap=True)
                b.rod([u+side*.052,.647,.086],[u+side*.052,.681,.086],.014,"395055",SLATE,m=24,cap=True)
            tilt=.044*sin(j*1.5+idx+1)
            with b.at([u,.115,.077],rz(tilt)@rx(-.092)):
                b.lathe(O,[(0,.029),(.006,r),(.153,r),(.244,r*.894),(.393,.018),(.478,.014),(h-.021,.0135)],
                        barrel,METAL if j!=1 else WOOD,m=32)
                b.rod([0,.022,0],[0,.042,0],r+.001,badge,GLAZE,m=32)
                b.rod([0,.058,0],[0,.063,0],r+.001,IVORY,GLAZE,m=32)
                b.rod([0,.144,0],[0,.172,0],r+.001,"d9d0b2",METAL,s=r,m=32)
                b.label([0,.106,r+.0018],.032,.018,['79','82','85'][j],IVORY,ts="sans")
                y0=h-.292
                b.lathe(O,[(y0,.014),(y0+.006,.0165),(h-.025,.016),(h-.018,.015)],grip,SILK,m=32)
                # Continuous diagonal grip tape. The raised edge also catches the hall lights.
                a=np.linspace(0,tau*12,253); cy=y0+.007+a*(.249/(tau*12))
                b.grid([np.column_stack([.0172*np.cos(a),cy+v,.0172*np.sin(a)]) for v in [0,.004]],
                       col(grip,"f1e2c6",.26),CLOTH,n=np.tile(np.column_stack([np.cos(a),a*0,np.sin(a)]),(2,1,1)))
                b.lathe(O,[(h-.024,.015),(h-.019,.021),(h-.015,.026),(h-.004,.0265),(h,.021)],grip,SLATE,m=32)
                b.rod([0,h-.002,0],[0,h+.002,0],.021,badge,GLAZE,m=32,cap=True)
        for j in TWO:
            u=j*.179
            b.tube([[u,1.259,-.14],[u,1.194,-.104],[u,1.204,.053],[u,1.267,.054]],
                   .011,"8b9594",METAL,m=16,fac=2,cap=True)
            _helmet(b,[u,1.247,.046],["304468","aa3935","4c6c92"][(idx+j)%3],
                    "deb878" if j<0 else "d1dedd",j*.275)
        for j in TWO:
            b.rod([j*.303,1.435,-.129],[j*.303,1.55,-.129],.011,"76978f",METAL,m=16)
        b.box([0,1.544,-.108],[.79,.15,.029],"344c48",METAL,bevel=.009)
        b.label([0,1.541,-.09],.654,.077,"ヘルメット着用",IVORY,ts="sans")


def _pitch_selector(b,speed):
    """Folded enamel pedestal, inclined display and controls at a player's right."""
    with b.at([1.728,.009,2.817],-pi/2):
        b.barrier(0,.054,.699,.659)
        for q in TWO:
            b.box([q*.222,.036,.028],[.079,.062,.421],"596064",METAL,bevel=.009)
            for z in [-.134,.182]:
                b.rod([q*.222,.062,z],[q*.222,.078,z],.017,"8a9995",METAL,m=12,cap=True)
        b.box([0,.489,.016],[.423,.874,.328],"56636a",METAL,bevel=.024)
        b.box([0,.501,.035],[.442,.761,.342],"bec6c0",METAL,bevel=.015)
        b.box([0,.458,.216],[.369,.573,.026],"68737b",METAL,bevel=.008)
        b.box([0,.458,.229],[.349,.553,.017],"d1d2bf",METAL,bevel=.006)
        for j in range(5):
            b.box([-.039,.234+j*.024,.239],[.203,.009,.006],"57606a",PLAIN)
        _payment(b,[0,.573,.239])
        for side in TWO:
            with b.at([side*.225,.601,.02],side*pi/2):
                b.box(O,[.237,.246,.008],"f3ebd8",PAPER)
                b.box([0,.084,.006],[.229,.065,.005],"c45135",GLAZE)
                b.label([0,.085,.01],.135,.043,"注　意",IVORY,ts="sans")
                for j,t in enumerate(["一人ずつ","ご利用ください"]):
                    b.label([0,.009-j*.061,.006],.195,.034,t,SUMI,ts="sans")
        b.box([0,.887,.034],[.517,.082,.424],"313d46",METAL,bevel=.015)
        b.box([0,1.083,-.002],[.491,.44,.291],"cd952e",METAL,bevel=.026)
        with b.at([0,1.116,.147],rx(-.289)):
            b.box(O,[.535,.498,.175],"efb52f",METAL,bevel=.028)
            b.box([0,.016,.09],[.49,.438,.02],"facb4a",GLAZE,bevel=.008)
            b.box([0,.117,.106],[.421,.181,.025],"64492f",METAL,bevel=.013)
            b.box([0,.117,.118],[.406,.168,.013],"1d2930",GLAZE,bevel=.008)
            _led(b,[-.046,.117,.125],.118,str(speed))
            b.label([.139,.088,.128],.083,.03,"km/h","e8c787",ts="sans")
            for q in TWO:
                b.rod([q*.226,.207,.096],[q*.226,.207,.107],.009,"918c76",METAL,m=16,cap=True)
                b.rod([q*.226,-.181,.096],[q*.226,-.181,.107],.009,"918c76",METAL,m=16,cap=True)
            for j,name in enumerate(["高め","開始","低め"]):
                x=(j-1)*.135
                b.label([x,-.015,.103],.084,.036,name,"523f31",ts='sans')
                _button(b,x,-.09,.1,.039 if j==1 else .032,["d95a40","489b74","5685b1"][j],m=32)
                b.box([x,-.165,.104],[.038,.011,.007],"f4fcd8" if j==1 else "9a6628",LIT if j==1 else METAL)
        for x in TWO:
            b.tube([[x*.132,.771,-.115],[x*.163,.69,-.174],[x*.156,.271,-.201],
                    [x*.166,.114,-.217],[x*.219,.081,-.264]],.013,"343c43",SLATE,m=12,fac=3)
        b.box([0,.115,-.211],[.497,.076,.069],"6d7772",METAL,bevel=.009)


def _home_plate(b):
    bed(b,0,2.113,3.982,4.07,"48795d",PLAIN)
    b.box([0,.004,4.148],[1.246,.011,.039],"a79468",METAL,bevel=.003)
    bed(b,0,1.979,3.216,2.842,"3e4841",SLATE,.005)
    for s in TWO:
        b.box([s*1.022,.009,1.994],[1.146,.021,2.729],"944e41",SLATE,bevel=.006)
        b.box([s*1.022,.017,1.994],[1.088,.009,2.666],"b76450",PLAIN,bevel=.003)
        for q in TWO:
            b.box([s*1.022+q*.493,.024,1.994],[.03,.005,2.028],"eadccc",VARNISH)
            b.box([s*1.022,.024,1.994+q*.998],[.96,.005,.03],"eadccc",VARNISH)
        # Recessed dots on the rubber standing panels, low enough to leave
        # the original flat walking plane and white linework undisturbed.
        x,z=np.meshgrid(np.arange(11),np.arange(25))
        x=x.ravel(); z=z.ravel()
        x=(x-5+.46*(z%2))* .078+s*1.022; z=1.994+(z-12)*.077
        a=np.linspace(0,tau,13)
        points=np.stack([x[:,None]+np.cos(a)*.014,np.full((len(x),13),.0235),
                         z[:,None]+np.sin(a)*.014],axis=-1)
        f=np.array([[0,j+1,j] for j in range(1,11)])
        b.add(points,(np.arange(len(x))[:,None,None]*13+f).reshape(-1,3),"965348",SLATE,Y)
    plate=floorplan([[-.216,1.71],[.216,1.71],[.216,1.929],[0,2.145],[-.216,1.929]])
    b.slab(plate.buffer(.027,quad_segs=3),.002,.019,"272e2c",SLATE)
    b.slab(plate.buffer(.005,quad_segs=3),.018,.029,"d5c9b6",GLAZE)
    b.slab(plate,.029,.033,"fff0d8",VARNISH)


def _bay_front(b,idx,speed):
    """Sliding panel parked at the right. Keep every lane open to the concourse."""
    yellow="e0aa2f"
    for s in TWO:
        b.box([s*1.854,2.04,4.056],[.105,4.121,.24],yellow,METAL,bevel=.009)
        b.box([s*.695,1.383,4.142],[.087,2.741,.147],yellow,METAL,bevel=.009)
        pitching_net(b,s*1.286,.035,4.107,1.064,2.679,light=True)
        for h in [.078,.77,2.618]:
            b.box([s*1.284,h,4.163],[1.142,.089,.117],yellow,METAL,bevel=.005)
        b.box([s*.63,1.384,4.148],[.034,2.686,.136],"f4c649",GLAZE,bevel=.005)
        b.box([s*.633,.417,4.176],[.054,.822,.16],"a77129",SILK,bevel=.014)
        for h in [.133,.747]:
            b.box([s*.634,h,4.176],[.059,.043,.166],"d79731",CLOTH,bevel=.005)
        for h in [.339,.584]:
            b.rod([s*.633,h,4.248],[s*.633,h,4.264],.009,"d8b377",METAL,m=16,cap=True)
        # Interior return face, as seen from the back of the batting box.
        b.box([s*1.278,.615,4.041],[1.092,1.166,.046],"305748",SILK,bevel=.018)
        for y in [.117,1.118]:
            b.box([s*1.278,y,4.015],[1.065,.031,.011],"517967",CLOTH)
    for h in [2.745,3.981]:
        b.box([0,h,4.15],[3.83,.148,.188],yellow,METAL,bevel=.012)
        b.box([0,h+.049,4.249],[3.822,.021,.028],"f5c84e",GLAZE,bevel=.005)
    b.box([0,2.694,4.023],[3.711,.084,.064],"926e28",METAL,bevel=.007)
    pitching_net(b,0,2.796,4.144,3.713,1.123,light=True)
    for s in TWO:
        b.box([s*.695,3.354,4.157],[.067,1.166,.116],yellow,METAL,bevel=.004)
    with b.at([1.237,0,4.216]):
        for side in TWO:
            b.box([side*.53,1.343,.024],[.047,2.613,.063],yellow,METAL,bevel=.005)
            b.rod([-.487,1.03+side*.103,.047],[-.487,1.03+side*.103,.142],.016,"8e928c",METAL,m=24)
        b.rod([-.487,.926,.142],[-.487,1.134,.142],.017,"b7b9ac",METAL,m=24,cap=True)
        b.box([0,1.893,.083],[.635,.964,.046],"ddd6bf",METAL,bevel=.008)
        b.box([0,2.149,.109],[.615,.417,.013],"ad352b",VARNISH)
        b.label([-.187,2.155,.118],.186,.313,str(idx+1),'ffe09e',ts="sans")
        b.label([.095,2.221,.118],.265,.09,"軟　式",IVORY,ts="sans")
        b.label([.098,2.062,.118],.314,.127,f"{speed} km/h",IVORY,ts="sans")
        b.label([0,1.883,.113],.523,.066,"両打席" if idx>=2 else "右打席",'993730',ts='sans')
        b.box([0,1.616,.109],[.615,.369,.013],"235278",VARNISH)
        b.label([0,1.704,.118],.499,.069,"ストレート",'fbc04a',ts="sans")
        b.label([0,1.566,.118],.482,.05,"一人ずつご利用ください",IVORY,ts="sans")
        b.box([0,1.861,.054],[.606,.921,.013],"f8efd6",PAPER)
        b.label([0,1.918,.044],.5,.092,"軟式野球",MINT,pi,ts="sans")
        b.label([0,1.737,.044],.417,.087,f"{speed} km/h","a23c32",pi,ts="sans")
    # Double-sided suspended speed flags are legible along either approach.
    with b.at([-.712,2.865,4.715],pi/2):
        b.box([0,.274,0],[1.073,.039,.044],"918c6c",METAL,bevel=.007)
        b.box([0,0,0],[.864,.526,.025],"238054",METAL,bevel=.006)
        for side in TWO:
            with b.at([0,0,side*.015],0 if side==1 else pi):
                b.label([0,.124,.003],.546,.143,"軟　式",IVORY,ts="sans")
                b.box([0,-.107,0],[.712,.239,.005],"f7ce56" if idx==2 else "216046",VARNISH)
                b.label([0,-.106,.004],.54,.174,f"{speed}K",'ac3d2e' if idx==2 else IVORY,ts="sans")
    b.box([.074,2.85,4.29],[.996,.326,.07],"f7eace",VARNISH,bevel=.009)
    b.label([.074,2.85,4.329],.793,.163,f"{idx+1} 番打席","994634",ts="sans")
    b.box([.074,2.851,4.014],[.849,.31,.048],"374c46",METAL,bevel=.006)
    b.label([.074,2.854,3.985],.711,.148,f"{idx+1}　{speed} km/h",IVORY,pi,ts="sans")


def _pitch_window(b,speed):
    """Blue pitching carriage behind a knotted safety curtain and warm target."""
    with b.at([0,0,-17.97]):
        b.box([0,1.81,-1.218],[4.002,3.035,.209],"1b3531",METAL)
        b.box([0,3.361,-.55],[4.002,.129,1.68],"436965",METAL,bevel=.008)
        b.box([0,.57,-.529],[4.002,.158,1.376],"26534b",METAL)
        b.box([0,.745,0],[3.995,.359,.095],"347968",METAL,bevel=.009)
        b.box([0,.534,.071],[4.002,.057,.097],"50a48b",METAL)
        litbar(b,0,3.219,-.291,1.655,.106)
        for s in TWO:
            b.box([s*1.917,1.646,0],[.153,3.297,.167],"326d5c",METAL,bevel=.008)
            b.beam([s*.139,1.431,-.434],[s*.348,.634,-.359],.085,.129,"4285a7",METAL)
            b.box([s*.36,.729,-.375],[.151,.179,.638],"2d6177",METAL)
            b.rod([s*.261,1.647,-.764],[s*.261,1.647,-.291],.192,"242732",SLATE,m=24,cap=True)
            b.rod([s*.261,1.647,-.292],[s*.261,1.647,-.254],.121,"8c979c",METAL,m=24,cap=True)
            b.rod([s*.261,1.647,-.254],[s*.261,1.647,-.218],.061,"498599",METAL,m=24,cap=True)
            pitching_net(b,s*1.062,.911,.057,1.721,2.363,light=True)
        for y,h in [ (1.112,.46),(2.639,1.235) ]:
            pitching_net(b,0,y-h*.5,.057,.407,h,light=True)
        b.box([0,1.115,-.409],[.267,.928,.375],"2b728c",METAL,bevel=.01)
        b.rod([0,1.65,-.891],[0,1.65,-.213],.103,"243831",SLATE,m=32,cap=True)
        b.rod([0,1.65,-.213],[0,1.65,-.156],.088,"141e27",PLAIN,m=32,cap=True)
        b.ring([0,1.679,.061],.196,.018,"355545",ROPE,32,6,rx(pi/2))
        for k in range(2):
            b.tube([[0,2.704,-1],[0,2.282,-.882],[(k-.5)*.407,1.923,-.673],[0,1.624,-.649]],
                   .032,"afa78a",METAL,m=12,fac=3)
        b.box([-.99,2.681,.059],[1.072,.494,.106],"385853",METAL,bevel=.017)
        b.box([-.99,2.681,.118],[.998,.434,.027],"14232a",GLAZE,bevel=.008)
        _led(b,[-1.092,2.681,.132],.296,str(speed),"f6bc56")
        b.label([-.629,2.58,.139],.178,.065,"km/h",IVORY,ts='sans')
        with b.at([1.044,2.239,-.178]):
            b.rod([0,0,-.168],[0,0,.034],.531,"bd512b",METAL,m=48,cap=True)
            b.rod([0,0,.029],[0,0,.043],.416,"f5e1c5",MILK,m=48,cap=True)
            b.ring([0,0,.043],.494,.022,"f9bd51",LIT,48,5,rx(pi/2))
            for j in range(16):
                x=.455*cos(tau*j/16); y=.455*sin(tau*j/16)
                b.rod([x,y,.032],[x,y,.062],.021,"ffda73",LIT,m=10,cap=True)
            b.label([0,.009,.047],.681,.173,"ホームラン","ab462e",ts="sans")


def _divider(b,x,i):
    pitching_net(b,x,.066,1.086,5.851,3.524,pi/2)
    b.box([x,2.071,0],[.145,4.202,.155],"e0b739",METAL,bevel=.014)
    b.box([x,.698,0],[.217,1.414,.228],"2e654e",SILK,bevel=.048)
    for h in [.121,.647,1.277]:
        b.box([x,h,0],[.225,.062,.236],"397d63",CLOTH,bevel=.02)
        b.box([x,h,.115],[.054,.041,.017],"4b8e7c",METAL,bevel=.005)
    b.rod([x-.545,3.457,.18],[x+.545,3.457,.18],.028,'606852',METAL,m=24,cap=True)
    b.rod([x,3.718,4.051],[x,3.745,-18.391],.012,'365c50',METAL,m=12)
    for t in np.linspace(-1.779,3.868,12):
        b.rod([x,3.604,t],[x,3.669,t],.009,"4b7564",ROPE,m=8)
        b.ring([x,3.695,t],.044,.006,"779384",METAL,16,4,rx(pi/2))
    b.box([x,2.056,4.237],[.338,4.124,.461],"e4d6ba",WASHI,bevel=.016)
    b.box([x,.052,4.238],[.358,.119,.485],"938f80",METAL,bevel=.008)
    if i in [1,3,5,7]:
        b.beam([x,3.85,4.019],[x-.947,2.732,4.019],.112,.094,"d9d0ba",METAL,bevel=.008)
    if 0<i<7:
        b.box([x,1.703,4.482],[.318,.52,.036],"8c795f",METAL,bevel=.005)
        b.box([x,1.703,4.504],[.299,.498,.012],"f7e6b9",PAPER)
        b.label([x,1.875,4.513],.26,.059,"お願い","b04d32",ts='sans')
        for j,t in enumerate(["打席は一人ずつ","ヘルメットを","着用してください"]):
            b.label([x,1.748-j*.081,4.513],.27,.036,t,SUMI,ts='sans')


def _arcade(b,idx,c):
    """Original cabinet, with a sloped monitor and one of three inset game motifs."""
    mode=idx%3
    b.barrier(0,-.46,1.323,1.51)
    b.box([0,.067,-.439],[1.026,.124,.918],"25292e",SLATE,bevel=.019)
    b.box([0,.553,-.508],[1.071,.916,.982],c,METAL,bevel=.024)
    b.box([0,.555,.001],[.921,.787,.046],"252934",METAL,bevel=.014)
    b.box([-.127,.547,.034],[.531,.69,.029],C(c,.82),METAL,bevel=.012)
    _payment(b,[.293,.683,.031])
    for j in range(8):
        b.box([-.127,.317+j*.026,.052],[.342,.009,.007],"323436",METAL)
    b.box([0,1.573,-.858],[1.075,1.476,.615],"282b35",METAL,bevel=.044)
    for q in TWO:
        x=q*.516
        with b.at([x,1.564,-.813],q*pi/2):
            b.box(O,[.683,1.521,.048],c,METAL,bevel=.016)
            b.box([-.005,.093,.027],[.107,1.256,.009],"e0e7d4",GLAZE,a=rz(q*.297))
            b.box([-.12*q,.096,.027],[.038,1.251,.01],C(c,1.25),VARNISH,a=rz(q*.297))
        b.box([q*.513,1.615,-.477],[.048,1.143,.071],c,METAL,a=rx(-.158),bevel=.009)
        b.box([q*.511,1.598,-.437],[.013,1.039,.009],["9ceac8","98c7f6","ffe6a3"][mode],LIT,a=rx(-.158))
    with b.at([0,1.611,-.494],rx(-.15)):
        b.box(O,[1.022,.959,.107],"191f2a",METAL,bevel=.03)
        b.box([0,.009,.06],[.947,.716,.024],"3c5062",GLAZE,bevel=.009)
        b.box([0,.009,.075],[.912,.684,.016],["254758","293856","305b58"][mode],GLAZE,bevel=.005)
        if mode==0:
            for j in range(9):
                b.box([0,-.247+j*.046,.086],[.801-j*.066,.008,.004],"4d8694",PLAIN)
            for t in TWO:
                b.beam([t*.391,-.262,.089],[t*.08,.135,.089],.023,.004,"f4bb52",VARNISH)
            for j in range(3):
                b.box([.02,-.203+j*.102,.09],[.024-j*.005,.059-j*.01,.005],"e4dbba",VARNISH)
        elif mode==1:
            for j in range(22):
                h=.009+.005*(j%3)
                b.box([.384*sin(17*j+idx),.087+.163*cos(j*3.78),.088],[h,h,.004],"c6d7d7",MILK,a=rz(j*.871))
            b.ring([-.119,.041,.099],.146,.006,'dfcb82',METAL,32,4,rx(pi/2))
            b.rod([-.119,.041,.088],[-.119,.041,.097],.093,"de8473",GLAZE,m=32,cap=True)
        else:
            with b.at([0,.013,.093],rz(pi/4)):
                for s in TWO:
                    b.box([s*.153,0,0],[.016,.317,.008],"e2cb99",PLAIN)
                    b.box([0,s*.153,0],[.317,.016,.008],"e2cb99",PLAIN)
                    for t in TWO:
                        b.box([s*.153,t*.153,.006],[.043,.043,.008],"f7e7c2",VARNISH)
            b.rod([.06,.046,.089],[.06,.046,.102],.044,"f9eccd",GLAZE,m=24,cap=True)
        b.label([0,-.216,.111],.585,.078,"ＰＲＥＳＳ　ＳＴＡＲＴ","bfeadb",ts='sans')
        for s in TWO:
            for k in range(4):
                b.box([s*.338,.389+k*.014,.057],[.201,.006,.006],"58616a",METAL)
    b.box([0,2.282,-.546],[1.139,.314,.239],"33343e",METAL,bevel=.026)
    b.box([0,2.282,-.422],[1.074,.245,.023],c,NEON,bevel=.007)
    b.label([0,2.282,-.406],.912,.141,['RALLY','NIGHT SKY','BATTING'][mode],IVORY,ts='sans')
    b.box([0,1.045,-.174],[1.129,.125,.766],"d4d2c5",METAL,bevel=.027)
    b.box([0,1.11,-.111],[1.074,.02,.514],"333845",METAL,bevel=.007)
    b.box([0,1.046,.208],[1.016,.02,.009],c,LIT)
    with b.at([0,1.119,0],rx(-pi/2)):
        for j in range(6):
            _button(b,.119+j%3*.094,-.094+j//3*.11,0,.031,
                    ["d25d49","e0b040","618593"][(j+idx)%3],"9eaaa9")
    for q in TWO:
        with b.at([q*.541,.577,-.521],q*pi/2):
            b.box(O,[.597,.462,.022],"303742",METAL,bevel=.008)
            for k in range(5):
                b.box([0,.072-k*.047,.016],[.423,.016,.015],"67767d",METAL)
            for t in TWO:
                b.rod([t*.249,.162,.009],[t*.249,.162,.024],.011,"95a4a3",METAL,m=16,cap=True)
    b.rod([-.28,1.115,-.057],[-.28,1.138,-.057],.064,"22252b",SLATE,m=24,cap=True)
    b.rod([-.28,1.128,-.057],[-.28,1.248,-.057],.014,"a1a6a2",METAL,m=24)
    b.ellipsoid([-.28,1.248,-.057],[.046]*3,["c44937","385d85","e2b767"][mode],GLAZE,m=24,n=12)


def _ticket_counter(b):
    b.barrier(0,-.496,4.967,1.495)
    b.box([0,.059,-.56],[4.641,.127,1.049],"433c38",SLATE,bevel=.009)
    b.box([0,.567,-.573],[4.74,.935,1.166],"a36443",WOOD,bevel=.01)
    for j in range(6):
        x=(j-2.5)*.779
        b.box([x,.534,.018],[.755,.733,.031],C("a26039",.96+.065*cos(j*1.742)),WOOD,bevel=.009)
        b.box([x,.763,.038],[.711,.044,.019],"bf824e",WOOD,bevel=.005)
    b.box([0,1.023,-.557],[4.855,.082,1.318],"cf965f",WOOD,bevel=.016)
    b.box([0,1.066,-.556],[4.799,.019,1.278],"e2b57f",VARNISH,bevel=.006)
    b.box([0,1.008,.113],[4.794,.017,.023],"ead4ac",METAL,bevel=.005)
    b.box([0,2.701,-1.148],[4.774,.882,.213],"644631",WOOD,bevel=.013)
    b.box([0,2.701,-1.036],[4.701,.811,.047],"f9df85",WASHI,bevel=.008)
    b.label([0,2.781,-1.007],2.536,.423,"ＡＰＩＮＡ","5e3446",ts='sans')
    b.label([0,2.445,-1.007],2.83,.144,"ＮＯＮＯＩＣＨＩ　ＳＴＡＤＩＵＭ","a23e2e",ts='sans')
    for i in range(3):
        x=-1.512+i*1.512
        b.box([x,1.825,-1.23],[1.383,.704,.041],"9c613e",WOOD,bevel=.009)
        b.box([x,1.825,-1.203],[1.296,.629,.017],"fff2d0",PAPER)
        b.label([x,1.997,-1.19],1.068,.117,["バッティング","回 数 券","ご利用案内"][i],"af4234",ts='sans')
        for j in range(4):
            b.box([x,1.636+j*.064,-1.189],[.969-.072*((i+j)%4),.019,.005],"948067",PLAIN)
    with b.at([-.884,1.073,-.274],.133):
        b.box([0,.031,0],[.51,.069,.36],"49484a",METAL,bevel=.012)
        b.box([0,.219,0],[.128,.362,.087],"576067",METAL,bevel=.007)
        b.box([0,.402,0],[.591,.341,.088],"30343d",METAL,a=rx(-.112),bevel=.014)
        b.box([0,.41,.05],[.537,.269,.019],"29485c",GLAZE,a=rx(-.112),bevel=.006)
        b.label([0,.422,.065],.38,.056,"いらっしゃいませ","e7dcad",ts='sans')
        b.tube([[.016,.064,-.033],[.097,.047,-.172],[.292,.024,-.335],[.447,.008,-.559]],.008,"424648",SLATE,10,fac=3)
    b.box([-.121,1.084,-.116],[.329,.027,.22],"365d56",GLAZE,bevel=.008)
    b.box([-.121,1.098,-.116],[.279,.006,.176],"67867d",SILK)
    for i in range(3):
        x=.803+i*.41
        b.box([x,1.146,-.257],[.355,.136,.184],"b37843",WOOD,bevel=.008)
        for j in range(4):
            b.box([x,1.239+j*.041,-.181-j*.045],[.316,.258,.02],['b7513a','418591','dabc63'][i],
                  PAPER,a=rx(-.154),bevel=.004)
        b.label([x,1.298,-.177],.244,.059,['ホームラン','回数券','打席案内'][i],IVORY,rx(-.154),ts="sans")


def _exchange(b):
    b.barrier(0,.268,.933,.796)
    b.box([0,.769,.256],[.731,1.521,.509],"c6c5b9",METAL,bevel=.017)
    b.box([0,1.036,.52],[.703,.916,.072],"586065",METAL,bevel=.008)
    b.box([0,1.034,.561],[.658,.88,.039],"e7e1d5",VARNISH,bevel=.007)
    b.box([0,1.686,.341],[.781,.343,.175],"f6d070",METAL,bevel=.021)
    b.label([0,1.692,.434],.633,.114,"メダル両替",SUMI,ts='sans')
    _payment(b,[-.17,1.253,.581])
    for j,t in enumerate(["メダル","両替","返却"]):
        b.box([.166,1.354-j*.153,.587],[.255,.137,.022],"4784a3",METAL,bevel=.005)
        b.label([.166,1.355-j*.153,.603],.197,.071,t,IVORY,ts="sans")
        _button(b,-.002,1.355-j*.153,.59,.026,["edbd5f","ce7335","96605e"][j])
    b.box([.104,.818,.61],[.34,.177,.064],"1d2730",METAL,bevel=.009)
    b.box([.104,.844,.647],[.303,.021,.018],"657279",METAL)
    b.box([0,.391,.531],[.571,.215,.065],"2e3436",METAL,bevel=.011)
    b.box([0,.407,.572],[.503,.145,.036],"62717c",GLAZE,bevel=.011)
    b.box([0,.314,.585],[.55,.043,.124],"b8beb4",METAL,bevel=.008)


def _lobby_bins(b):
    b.barrier(0,.229,1.109,.697)
    for j in TWO:
        tint="597e72" if j==1 else "54849c"
        with b.at([j*.247,0,.235]):
            b.box([0,.364,0],[.46,.709,.409],"c5c6bf",METAL,bevel=.017)
            b.box([0,.744,.009],[.481,.173,.442],tint,SLATE,bevel=.029)
            b.rod([0,.823,0],[0,.834,0],.112,"293234",SLATE,m=32,cap=True)
            b.ring([0,.838,0],.109,.011,"8d9f9a",METAL,32,5)
            b.box([0,.498,.216],[.361,.166,.023],tint,METAL,bevel=.007)
            b.label([0,.495,.23],.292,.064,"缶 ・ ビン" if j==1 else "ペットボトル",IVORY,ts="sans")
            b.box([0,.095,.21],[.292,.067,.039],"53606a",SLATE,bevel=.009)


def _waiting_table(b,x,variant):
    """Low stools and side tables against the yellow frames in the public photos."""
    with b.at([x,0,4.717]):
        for s in TWO:
            b.box([s*.366,.046,0],[.048,.044,.442],"333637",METAL,bevel=.008)
            b.rod([s*.366,.052,0],[s*.366,.875,0],.021,"333637",METAL,m=24)
            b.rod([s*.367,.616,-.013],[-s*.367,.177,-.013],.007,"475458",METAL,m=12)
        b.box([0,.893,0],[1.061,.047,.435],"85634c",WOOD,bevel=.017)
        b.box([0,.921,0],[1.044,.013,.412],"c1ac86",VARNISH,bevel=.005)
        b.box([.21,.931,.018],[.321,.007,.206],"f2e0c3",PAPER,a=.053)
        b.lathe([-.309,.926,-.023],[(0,.043),(.016,.051),(.13,.049),(.149,.019),(.182,.017)],
                "b6d8d5",GLAZE,24)
        b.rod([-.309,1.098,-.023],[-.309,1.144,-.023],.022,"d6dad1",METAL,m=24,cap=True)
        b.box([-.28,1.147,-.023],[.082,.015,.022],"dfded1",METAL,bevel=.004)
        b.barrier(0,.006,1.221,.586)
    with b.at([x-.045,0,5.257],.035*(variant-1)):
        b.barrier(0,0,1.083,.537)
        for s in TWO:
            u=s*.306
            b.box([u,.037,0],[.048,.044,.382],"788689",METAL,bevel=.008)
            b.rod([u,.043,0],[u,.49,0],.028,"acb7b4",METAL,m=24)
        b.rod([-.326,.181,0],[.326,.181,0],.018,"8a9794",METAL,m=24)
        b.box([0,.481,0],[.878,.033,.297],"463c38",METAL,bevel=.009)
        b.box([0,.535,0],[.927,.098,.339],["893835","49575b","603633"][variant],SILK,bevel=.034)


def _stadium_lobby(b):
    # Fixed seed consumption keeps the neighbouring townscape unchanged if
    # a different cabinet arrangement is used inside the hall.
    paints=[choose(["447c9b","ba554a","da8a39","317461"]) for _ in range(12)]
    with b.at([0,0,11.166],pi):
        for i in range(2,10):
            with b.at([(i-5.5)*1.232,0,.041*(i%3)]):
                _arcade(b,i,paints[i])
        with b.at([10.115,0,0]):
            _ticket_counter(b)
        for i,x in enumerate([-6.402,-8.932]):
            with b.at([x,0,-.777]):
                _sideline(b,2.246,["81423a","39665a"][i])
        with b.at([-11.744,0,-1.295]):
            _locker_bank(b,6,4,"dcd5bc","81a9a0")
        with b.at([6.068,.001,-1.237]):
            _exchange(b)
        for i,x in enumerate([-11.643,-7.637,5.989]):
            b.box([x,2.57,-1.298],[2.564,.597,.069],"673c34",WOOD,bevel=.009)
            b.box([x,2.57,-1.259],[2.492,.531,.018],["347269","ad473e","316780"][i],VARNISH)
            b.label([x,2.567,-1.244],2.169,.224,["コインロッカー","休憩スペース","メダル交換"][i],IVORY,ts="sans")
        b.box([0,3.046,-1.282],[7.18,.686,.113],"fece6a",VARNISH,bevel=.013)
        b.label([0,3.042,-1.218],6.576,.371,"ＧＡＭＥ　ＣＯＲＮＥＲ","663e40",ts="sans")
    for i,x in enumerate([-11.204,-6.782,1.221,5.225,9.229]):
        _waiting_table(b,x,i%3)
    for x in [-10.32,6.389]:
        table(b,[x,0,6.588],1.842,.498,h=.796,c='9c5733')
        for i in TWO:
            with b.at([x+i*.493,0,7.107]):
                stool(b,O,c='393743',seat='b06942',hit=False)
                b.barrier(0,.024,.576,.616)
        b.box([x+.32,.802,6.58],[.337,.006,.219],"f3d5aa",PAPER,a=.072)
        b.box([x-.42,.822,6.566],[.258,.053,.123],"c0ab8d",WOOD,bevel=.009)
        b.box([x-.42,.85,6.566],[.201,.018,.082],"fff4e1",PAPER,bevel=.006)
    # Drink machines and bins sit against the short wall, clear of lane 1.
    with b.at([-14.362,.003,7.662],pi/2):
        for i,c in enumerate(["b63c35","3e779a"]):
            with b.at([(i-.5)*1.23,0,0]):
                _vend(b,c,i)
        with b.at([-1.882,0,0]):
            _lobby_bins(b)
        b.box([0,2.334,-.012],[2.507,.382,.091],"b95739",METAL,bevel=.009)
        b.label([0,2.338,.039],1.963,.164,"ＤＲＩＮＫＳ",IVORY,ts="sans")
    with b.at([14.371,0,8.697],-pi/2):
        b.box([0,1.213,0],[2.441,2.451,.121],"806956",METAL,bevel=.012)
        for q in TWO:
            b.box([q*.569,1.186,.071],[1.102,2.32,.054],"d4c5a8",METAL,bevel=.009)
            b.box([q*.569,1.465,.103],[.925,1.416,.019],"51463e",METAL,bevel=.006)
            b.box([q*.569,1.468,.117],[.859,1.353,.014],"91b5bb",WINDOW)
            for y in [.838,1.234]:
                b.rod([q*.126,y,.11],[q*.126,y,.212],.014,"b0b7ac",METAL,m=24)
            b.rod([q*.126,.815,.211],[q*.126,1.256,.211],.021,"bcc5b7",METAL,m=24,cap=True)
            b.box([q*.569,.365,.107],[.986,.51,.029],"9b927e",METAL,bevel=.007)
        b.box([0,2.692,.018],[.818,.323,.129],"328764",MILK,bevel=.008)
        b.label([0,2.691,.088],.576,.166,"出入口",IVORY,ts='sans')
        b.barrier(0,.071,2.576,.541)
        _runner(b,0,.951,2.428,1.414,.001,"3d5651")
        with b.at([-2.314,0,.095]):
            _exchange(b)
        with b.at([2.449,0,.337],-.193):
            b.barrier(0,0,1.107,.888)
            for q in TWO:
                with b.at([0,.669,q*.187],rx(-q*.269)):
                    for t in TWO:
                        b.box([t*.409,0,0],[.047,1.369,.041],"908771",METAL,bevel=.006)
                    b.box([0,.121,0],[.801,1.109,.034],"bf6a33",METAL,bevel=.009)
                    with b.at([0,.125,q*.023],0 if q==1 else pi):
                        b.box(O,[.746,1.048,.015],"f1e4be",PAPER)
                        b.label([0,.395,.011],.628,.111,"打席のご案内","a84532",ts='sans')
                        for j,t in enumerate(["１　９５","２　１２０","３　１３５","４　１１０","５　９５","６　７５","７　６５"]):
                            b.label([0,.253-j*.101,.011],.495,.061,t+"  km/h",MINT if j!=3 else "a94231",ts='sans')
            b.rod([-.472,1.338,.002],[.472,1.338,.002],.022,"a6aca5",METAL,m=24,cap=True)
    for q in TWO:
        b.box([q*14.411,.095,8.507],[.085,.19,8.211],"885a3b",WOOD,bevel=.005)
        for z in [5.216,11.691]:
            b.box([q*14.393,2.083,z],[.119,4.151,.132],"d6b46e",WOOD,bevel=.008)
    b.box([0,.097,12.49],[28.84,.193,.093],"94593a",WOOD,bevel=.006)


def _stadium_ceiling(b):
    b.box([0,2.142,12.629],[29,4.384,.193],"e4ba57",WASHI)
    b.box([0,4.205,6],[29,.169,13.405],"e2ded5",WASHI)
    for x in np.arange(-13.822,14.2,3.962):
        for z in [2.176,6.388,10.193]:
            litbar(b,x,3.998,z,1.667,.129)
            b.light([x,3.912,z],5.61,"fff8dc",.77)
            for q in TWO:
                b.box([x+q*.612,4.068,z],[.042,.119,.072],"74766a",METAL)
                b.box([x,3.941,z+q*.069],[1.654,.023,.013],"9c9989",METAL)
        b.box([x,3.877,9.265],[.123,.209,6.921],"a67555",METAL,bevel=.009)
        b.box([x,3.784,9.265],[.19,.034,6.921],"866046",METAL,bevel=.005)
        for z in [4.616,8.327]:
            b.rod([x,3.771,z],[x,4.168,z],.017,"92978b",METAL,m=12)
    for z,h,r in [(4.681,3.841,.047),(8.376,3.666,.056),(8.616,3.679,.032),(12.269,3.817,.142)]:
        b.rod([-14.42,h,z],[14.42,h,z],r,"b5ae98",METAL,m=24,cap=True)
        for x in np.arange(-12,12.62,3.945):
            b.rod([x-.035,h,z],[x+.035,h,z],r+.013,"787d73",METAL,m=24)
            b.rod([x,h,z],[x,4.175,z],.012,"8b918b",METAL,m=12)
    for x in [-11.65,-3.771,4.108,11.613]:
        b.box([x,4.089,8.109],[.947,.063,.601],"aba693",METAL,bevel=.007)
        for k in range(10):
            b.box([x-.387+.086*k,4.055,8.109],[.047,.018,.493],"605f58",METAL,a=rz(.224))
    # Slack upper web on a set of catenary-like strands, with a dark edge rope.
    for j in range(36):
        z=-1.081-.468*j
        pts=[[u,3.738+.014*(z+1.1)**2-.211*cos((u+2)*pi/2)**2,z] for u in np.linspace(-14,14,29)]
        b.tube(pts,.0036,"347258",ROPE,m=4)
    for x in np.arange(-14,14.12,.338):
        pts=[[x,3.738+.014*(z+1.1)**2-.211*cos((x+2)*pi/2)**2,z] for z in np.linspace(-1.081,-17.461,12)]
        b.tube(pts,.0033,"365f4e",ROPE,m=4)
    for z in [-1.081,-17.461]:
        b.rod([-14.718,3.736+.014*(z+1.1)**2,z],[14.718,3.736+.014*(z+1.1)**2,z],.026,"2c6058",ROPE,m=12)


# Yellow-framed bays, red seats, exchange machine and green-striped outfield:
# loveliveforever.blog.jp/archives/43706277.html; kimamanidance.hatenablog.com/entry/2026/04/17/180000
# The reverse side uses original cabinet fronts, not reproduced game imagery.
def apina(bat_speed=(95,120,135,110,95,75,65)):
    b=location('apina','アピナ野々市 · 4番打席',[.025,2.514,-.044,-.09,0],fov=56,shadow=[0,-1,32])
    points(b,gate=[-1.46,7.516,-.39,-.14,0],hall=[10.12,7.22,1.611,-.105,0],counter=[-10.281,8.194,-2.406,-.091,0])
    shelter(b,0,8.51,29,9.176,4.291,wood=False)
    shelter(b,0,1.884,28.8,4.45,3.89,wood=False)
    b.metadata["sounds"]={"wild":.034,"transit":[[-15.53,1,-12.721],[10,1,-25]],"shop":[[-12,1,9.19]]}
    b.walk(unary_union([rect(-13.841,4.53,13.881,11.925)]+[unary_union([
        rect(i*4-1.732,.71,i*4+1.732,3.857),rect(i*4-.54,3.07,i*4+.54,5.239)]) for i in range(-3,4)]))
    b.metadata["routes"]=[[0,[[x,1.388],[x,5.657],[x,8.286],[0,8.286]],0] for x in range(-12,13,4)]
    b.metadata["routes"] += [[0,[[-1.46,7.516],[1,8.456],[10.12,8.456],[10.12,7.22]],0],
                             [0,[[-10.281,8.194],[-7.103,8.492],[-7.103,10.367]],0]]
    # The grout is just below the surface. Wide cavities would create black
    # ambient-occlusion stripes between the red and ivory vinyl tiles.
    bed(b,0,8.25,29.42,8.5,"b4a397",SLATE,-.003)
    for i in range(-24,24):
        for j in range(14):
            tint=C("bd554b" if (i+j)%2 else "e4dacf")*U(.949,1.024)
            bed(b,(i+.5)*.6,4.15+(j+.5)*.6,.596,.596,tint,VARNISH,h=.018)
    bed(b,0,-9.1,30,26.8,"396244",MOSS,-.041)
    for j in range(19):
        bed(b,0,-20.61+j*1.194,28.778,1.194,"40856e" if j%2==0 else "8bc1b5",MOSS,-.016)
    for i,speed in enumerate(bat_speed):
        x=(i-3)*4.002
        with b.at([x,0,0]):
            _home_plate(b)
            for j in range(7):
                xx=U(-1.88,1.903);zz=U(-14.184,-.126)
                b.ellipsoid([xx,.022,zz],[.0365]*3,'efe3ce',SILK,24 if zz>-2 else 14,10)
                b.ring([xx,.022,zz],.0353,.0018,'b15d51',ROPE,24 if zz>-2 else 16,4,rx(U(-1.44,1.44)))
            _bay_front(b,i,speed)
            _bat_rack(b,i)
            _pitch_selector(b,speed)
            _pitch_window(b,speed)
            b.light([0,3.387,2.376],4.22,"f3ffec",.652)
    for i,x in enumerate(np.arange(-14.015,14.41,4.003)):
        _divider(b,x,i)
    for s in TWO:
        pitching_net(b,14.546*s,.032,-9.112,20.515,10.26,pi/2)
        for z in [-19.11,-14.07,-7.677,-1.081]:
            b.rod([14.746*s,0,z],[14.746*s,11.13,z],.126,"4d795f",METAL,m=24)
        b.box([s*14.54,2.037,8.382],[.195,4.163,8.86],"ebb831",WASHI)
    pitching_net(b,0,3.422,-18.73,29.7,7.696)
    for r in [-14,-7,0,7,14]:b.rod([r,0,-18.695],[r,11.237,-18.695],.109,"379768",METAL,m=12)
    _stadium_ceiling(b)
    _stadium_lobby(b)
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
            u=x+3.7*j-13
            b.box([u,h+.036,z],[3.69,.133,6.791],"7e7771",METAL)
            b.box([u,h+.283,z-.684],[1.855,.516,2.267],"cbc4b1",METAL)
            if j%3==0:
                for s in TWO:
                    b.box([u+s*.356,h+.531,z+1.624],[.061,1.124,.062],"687070",METAL)
                b.lathe([u,h+.877,z+1.624],[(0,.39),(.028,.454),(.919,.454),(.98,.33),(.98,.009)],"9ea7a2",METAL,m=24)
                for yy in [.099,.477,.788]:
                    b.ring([u,h+.877+yy,z+1.624],.449,.019,"8d8c84",METAL,24,4)
            for r in [1.639,4.47]:
                b.box([x+3.7*j-13,r,z+3.28],[2.873,1.046,.045],"6592a3",WINDOW)
                b.box([u,r-.566,z+3.365],[2.997,.096,.208],"999e95",METAL)
                for k in [-1,0,1]:
                    b.box([u+k*.751,r,z+3.31],[.047,1.047,.039],"acaeac",METAL)
    for q in TWO:
        for j in range(3):
            x=q*(17.4+j*4.74)
            z=-23.1+4.56*j
            h=4.73+.848*(j%2)
            b.box([x,h/2,z],[4.95,h,6.21],["c5c2b3","ece0c8","c4beb4"][j],WASHI)
            b.box([x,h+.09,z],[5.21,.188,6.47],"774b44" if j==0 else "626c78",METAL)
            for row in [1.414,3.623]:
                for s in TWO:
                    b.box([x+s*1.016,row,z+3.132],[1.339,.891,.063],"749098",WINDOW)
                    b.box([x-q*2.48,row,z+s*1.433],[.069,.911,1.693],"728992",WINDOW)
        for z in [-12,-7,-2]:
            b.rod([q*16.4,0,z],[q*16.4,2.11,z],.073,"b6b9a9",METAL,m=16)
            b.box([q*16.4,1.113,z-2.5],[.09,1.806,4.914],"d6d5c1",METAL)
    bed(b,0,-2,123,94,"787679",PAVING,-.211)
    for x in [-21.63,19.64]:
        for z in [-23,2]:
            b.rod([x,0,z],[x,13.254,z],.154,'8a857f',STONE,s=.105,m=13)
            for v in [8,10,11]:
                b.box([x,v,z],[2.63,.067,.056],"6f7472",METAL)
                for p in [-1.186,1.186]:
                    b.tube([[x+p,v,z],[x+p,v-.695,z+7],[x+p,v-.817,z+16],[x+p,v,z+25]],.021,"393432",ROPE,5,fac=4)
    return b
